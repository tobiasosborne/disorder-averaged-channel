"""Reproduce the matched-realization oracle, solver sweeps, and comparisons."""

import argparse
import csv
import json
import resource
from collections import defaultdict
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.special import jv
from scipy.sparse import diags
from scipy.sparse.linalg import splu

import solvers as s
from anderson import escape_samples, hoeffding_halfwidth

METHOD = "M03_propagators_spectral"
CELLS = {2: (3, 16, 29), 4: (3, 4, 25), 8: (3, 64, 29), 16: (0, 64, 23)}
PARTS = Path("runs")
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
DIAGNOSTICS = (
    "W,R,t,variant,n,work,work_unit,mean,max_local_err,mean_local_err,"
    "max_global_err,max_local_bound,max_global_bound,mean_local_bound,"
    "max_secondary_bound,wall_s,domain_L,reference_mean,local_mean,max_domain_err,paired_se,details"
).split(",")


def specification(w):
    radius, time, domain = CELLS[w]
    a = 4 + w / 2
    degree = s.order(a * time)
    halfwidth = (degree + radius) // 2
    return radius, time, domain, a, degree, halfwidth


def realization(w, trial, halfwidth):
    rng = np.random.default_rng(np.random.SeedSequence([20261204, w, trial]))
    # Explicit base uniform draws permit an ideal continuous-uniform coupling.
    unit = rng.random((2 * halfwidth + 1, 2 * halfwidth + 1))
    return w * (unit - 0.5)


def measurement(state, radius, error):
    amplitude = s.box(state, radius)
    return s.escape(amplitude), s.probability_error(amplitude, error)


def add(store, variant, time, value, local, global_ref, wall, count, unit, domain,
        error, space=0.0, secondary=0.0, details=""):
    store[(variant, time)].append({
        "value": value,
        "local": local,
        "global_ref": global_ref,
        "wall": wall,
        "work": count,
        "unit": unit,
        "domain": domain,
        "error": error,
        "space": space,
        "secondary": secondary,
        "details": details,
    })


def dump(part, data):
    PARTS.mkdir(exist_ok=True)
    file = PARTS / f"{part}.json"
    temp = file.with_suffix(".tmp")
    temp.write_text(json.dumps(data, allow_nan=False, indent=1) + "\n")
    temp.replace(file)


def save(part, w, radius, store, **extra):
    rows = []
    for (variant, time), values in store.items():
        first = values[0]
        estimates = np.asarray([row["value"] for row in values])
        global_ref = np.asarray([row["global_ref"] for row in values])
        local_ref = np.asarray([row["local"] for row in values])
        local_diff = abs(estimates - local_ref)
        bias = estimates - global_ref
        row = dict(W=w, R=radius, t=time, variant=variant, n=len(values),
                   work=first["work"], work_unit=first["unit"], mean=estimates.mean(),
                   max_local_err=local_diff.max(), mean_local_err=local_diff.mean(),
                   max_global_err=abs(bias).max(),
                   max_local_bound=max(v["error"] for v in values),
                   max_global_bound=max(v["error"] + v["space"] for v in values),
                   mean_local_bound=np.mean([v["error"] for v in values]),
                   max_secondary_bound=max(v["secondary"] for v in values),
                   wall_s=np.mean([v["wall"] for v in values]), domain_L=first["domain"],
                   reference_mean=global_ref.mean(), local_mean=local_ref.mean(),
                   max_domain_err=abs(local_ref - global_ref).max(),
                   paired_se=bias.std(ddof=1) / np.sqrt(len(values)) if len(values) > 1 else 0,
                   details=first["details"])
        rows.append(row)
    dump(part, {"rows": rows, **extra})


def resume(part, samples):
    path = PARTS / f"{part}_partial.json"
    if not path.exists():
        return 0, defaultdict(list), {}, 0., 0.
    data = json.loads(path.read_text())
    if data["target"] != samples:
        raise ValueError(f"{path} belongs to a run with {data['target']} samples")
    store = defaultdict(list, {(v, t): entries for v, t, entries in data["store"]})
    return data["completed"], store, data["metadata"], data["cpu_s"], data["rss_mib"]


def checkpoint(part, samples, done, store, cpu, rss, metadata):
    dump(f"{part}_partial", {
        "target": samples, "completed": done,
        "store": [[v, t, values] for (v, t), values in store.items()],
        "cpu_s": cpu, "rss_mib": rss, "metadata": metadata,
    })


def peak_memory():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024


def certified_coefficients(z, degree):
    """Use Arb for Bessel values and independently bound coefficient rounding."""
    from flint import arb, ctx

    # Arb's Bessel evaluation at large arguments needs extra cancellation bits.
    with ctx.workprec(max(128, int(2 * z) + 128)):
        argument = arb(z)
        coefficients = np.empty(degree + 1, complex)
        roundoff = []
        for k in range(degree + 1):
            value = (1 if k == 0 else 2) * argument.bessel_j(k)
            mid = float(value.mid())
            coefficients[k] = mid * (-1j) ** (k % 4)
            radius = np.nextafter(float(abs(value - arb(mid)).upper()), np.inf)
            if radius > 1e-14 or not np.isfinite(radius):
                raise ArithmeticError(f"Bessel enclosure too wide at z={z}, k={k}: {radius}")
            roundoff.append(radius)
        first = degree + 1
        shift = (first / argument).acosh()
        upper = 2 * (argument * shift.sinh() - first * shift).exp() / (1 - (-shift).exp())
        analytic_tail = np.nextafter(float(upper.upper()), np.inf)
    # The reference's numerical padding is justified in REPORT.md.
    indices = np.arange(degree + 1, dtype=float)
    u = 2.0**-53
    recurrence = 128 * u * indices * (indices + 1) / 2
    pad = 2 * np.sum(np.abs(coefficients) * recurrence)
    pad += 2 * sum(roundoff) + 64 * u * (degree + 1)**2 * (2 * degree + 1) * u
    pad += 64 * u * (degree + 1) * (np.sum(np.abs(coefficients)) + 1) + 1e-12
    return coefficients, analytic_tail, float(pad)


def time_sweep(w, samples, batch):
    radius, t, domain, a, degree, large = specification(w)
    times = (4, 16, 64) if w == 16 else (t,)
    reference_coeffs = {}
    for tau in times:
        k = s.order(a * tau)
        reference_coeffs[tau] = certified_coefficients(a * tau, k)
    short_guard = s.boundary_error(a, t, domain, radius)
    short_k = s.order(a * t)
    short_coeff = s.coeffs(a * t, short_k)
    jackson_orders = sorted({max(32, int(a * t / 2)), max(64, int(2 * a * t))})
    small_matrix, identity = s.hopping_matrix(2 * domain + 1)
    part = f"time{w}"
    first, store, meta, earlier_cpu, earlier_rss = resume(part, samples)
    refs = meta.get("refs", {str(tau): [] for tau in times})
    round_trip = meta.get("jackson_density_check", 0.)
    reference_check = meta.get("arb_scipy_difference", 0.)
    done = min(first + batch, samples)
    for sample in range(first, done):
        v_big = realization(w, sample, large)
        v = s.box(v_big, domain)
        start = perf_counter()
        big_moments = s.small_moments(v_big, radius, degree, a)
        big_order_time = perf_counter() - start
        start = perf_counter()
        moments = s.small_moments(v, radius, max(short_k, *jackson_orders), a)
        local = s.escape(s.transform(moments[:short_k + 1], short_coeff))
        reference_work = perf_counter() - start
        for tau, (c, bound, pad) in reference_coeffs.items():
            start = perf_counter()
            psi = s.transform(big_moments[:len(c)], c)
            value = s.escape(psi)
            elapsed = big_order_time + perf_counter() - start
            # 4 times the amplitude padding covers conversion to probability.
            # The final term covers scalar probability arithmetic and coupling.
            guard_probability = 4 * (bound + pad) + 1e-11
            refs[str(tau)].append(value)
            add(store, "chebyshev_locality", tau, value, value, value, elapsed, degree,
                "H applications", large, guard_probability,
                details=f"Bessel bound {bound:.3g}, rounding pad {pad:.3g}; shared max degree")
            if tau == t:
                full = value
        if sample == 0:
            reference_check = abs(full - s.escape(s.transform(big_moments, s.coeffs(a * t, degree))))
        add(store, "chebyshev_cropped", t, local, local, full,
            reference_work * short_k / (len(moments) - 1), short_k, "H applications", domain,
            3 * s.tail(a * t, short_k), min(1., 2 * short_guard))
        for dim, h in ((12, 1.), (24, 1.), (32, 1.)):
            n = round(t / h)
            start = perf_counter()
            psi, prior, post = s.lanczos(v, t, n, dim, a)
            value, error = measurement(psi, radius, min(prior, post))
            add(store, f"lanczos_m{dim}_h{h:g}", t, value, local, full,
                perf_counter() - start, dim*n, "H applications", domain,
                min(1., error), min(1., 2 * short_guard), min(1., 2 * prior),
                "minimum of polynomial prior and defect theorem; secondary is prior")
        for p in (2, 4):
            for h in (0.25, 0.125):
                n = round(t / h)
                start = perf_counter()
                psi, state_bound = s.split(v, t, n, p, w)
                value, error = measurement(psi, radius, state_bound)
                add(store, f"split{p}_h{h:g}", t, value, local, full,
                    perf_counter() - start, (2 if p == 2 else 6)*n, "2D sine transforms",
                    domain, min(1., error), min(1., 2 * short_guard))
        for h in (0.25, 0.125):
            n = round(t / h)
            start = perf_counter()
            psi, state_bound = s.cayley(v, t, n, a, small_matrix, identity)
            value, error = measurement(psi, radius, state_bound)
            add(store, f"cayley_h{h:g}", t, value, local, full, perf_counter() - start,
                n, "triangular solves after one LU", domain, min(1., error),
                min(1., 2 * short_guard))
        for p, h in ((4, 0.25), (4, 0.125), (12, 0.25), (12, 0.125)):
            n = round(t / h)
            start = perf_counter()
            psi, state_bound = s.taylor(v, t, n, p, a)
            value, error = measurement(psi, radius, state_bound)
            family = "rk4" if p == 4 else "taylor12"
            # Approximate escape can be negative for an unstable method.
            physical_cap = max(abs(value), abs(1 - value))
            add(store, f"{family}_h{h:g}", t, value, local, full, perf_counter() - start,
                p*n, "H applications", domain, min(physical_cap, error), min(1., 2 * short_guard))
        for m in jackson_orders:
            start = perf_counter()
            weights = s.jackson(m)
            c = s.coeffs(a * t, m)
            psi = s.transform(moments[:m+1], c * weights)
            value = s.escape(psi)
            limit = s.jackson_bound(a * t, weights, c)
            elapsed = (perf_counter() - start) + reference_work * m / (len(moments) - 1)
            add(store, f"jackson_K{m}", t, value, local, full, elapsed, m,
                "H applications", domain, min(1., s.probability_error(psi, limit)),
                min(1., 2 * short_guard), details="analytic Fourier transform in Chebyshev modes")
            if sample == 0:
                nq = max(2048, 4 * m)
                angles = np.pi * (np.arange(nq) + 0.5) / nq
                central_modes = (moments[:m + 1, radius, radius] * weights)
                density = s.jackson_theta_density(np.pad(central_modes, (0, nq-m-1)))
                direct = np.mean(np.exp(-1j * a * t * np.cos(angles)) * density)
                round_trip = max(round_trip, abs(direct - psi[radius, radius]))
        if (sample + 1) % 10 == 0:
            print(f"W={w}: finished {sample + 1}/{samples}", flush=True)
    meta = dict(refs=refs, arb_scipy_difference=reference_check, jackson_density_check=round_trip)
    cpu = earlier_cpu + cpu_time()
    rss = max(earlier_rss, peak_memory())
    if done < samples:
        checkpoint(part, samples, done, store, cpu, rss, meta)
        print(f"W={w}: saved {done}/{samples} samples")
    else:
        save(part, w, radius, store, cpu_s=cpu, rss_mib=rss, **meta)
        (PARTS / f"{part}_partial.json").unlink(missing_ok=True)


def cpu_time():
    usage = resource.getrusage(resource.RUSAGE_SELF)
    return usage.ru_utime + usage.ru_stime


def independent_checks():
    from scipy.linalg import expm

    # Compare contour/Arb Chebyshev with the shared factorial-tail code and the analytic free walk.
    times = (0.25, 1., 4.)
    radius = 3
    k = s.order(4 * max(times))
    halfwidth = (k + radius) // 2
    moments = s.small_moments(np.zeros((2 * halfwidth + 1,) * 2), radius, k, 4)
    result = np.asarray([s.escape(s.transform(moments, s.coeffs(4 * t, k))) for t in times])
    true = 1 - np.asarray([np.sum(jv(np.arange(-radius, radius+1), 2*t)**2)**2 for t in times])
    shared = escape_samples(0., radius, "A", times, 1)[0]
    v = realization(8, 0, 2)
    a, t = 8, 1.
    hop, ident = s.hopping_matrix(5)
    exact = (expm(-1j * t * (hop.toarray() + np.diag(v.ravel()))) @ s.delta(5).ravel()).reshape(5, 5)
    recurrence = s.transform(s.small_moments(v, 2, s.order(a*t), a), s.coeffs(a*t, s.order(a*t)))
    krylov, _, defect = s.lanczos(v, t, 1, 12, a)
    split2, certificate2 = s.split(v, t, 16, 2, 8)
    split4, certificate4 = s.split(v, t, 16, 4, 8)
    cayley, certificate_cn = s.cayley(v, t, 16, a, hop, ident)
    eta, spacing, cutoff = 0.1, 0.025, 30.
    energies = s.frequency_grid(cutoff, spacing)
    scalar = 0.75
    resolvent = (1 / (energies + 1j * eta - scalar))[:, None]
    transform_times = np.asarray([1., 4., 16.])
    target = np.exp((-eta - 1j * scalar) * transform_times)
    green_density = s.density_fourier(resolvent, energies, spacing, eta, transform_times, 0)[:, 0]
    green_retarded = s.retarded_fourier(
        resolvent, energies, spacing, eta, transform_times,
        np.array([1.]), np.array([scalar]),
    )[:, 0]
    fused = s.fused_moments(v, 2, 20, a)
    stencil_check = float(np.max(abs(fused - s.unrestricted_moments(v, 2, 20, a))))
    check = {
        "free_exact_max_error": float(np.max(abs(result - true))),
        "free_shared_max_error": float(np.max(abs(result - shared))),
        "tiny_ed_cheb": np.linalg.norm(recurrence - exact),
        "tiny_ed_lanczos": [np.linalg.norm(krylov - exact), defect],
        "tiny_ed_split2": [np.linalg.norm(split2 - exact), certificate2],
        "tiny_ed_split4": [np.linalg.norm(split4 - exact), certificate4],
        "tiny_ed_cn": [np.linalg.norm(cayley - exact), certificate_cn],
        "single_pole_green_density_raw_amplitude": float(np.max(abs(target - green_density))),
        "single_pole_green_retarded_raw_amplitude": float(np.max(abs(target - green_retarded))),
        "fused_stencil_against_numpy": stencil_check,
    }
    assert max(check["free_exact_max_error"], check["free_shared_max_error"],
               check["tiny_ed_cheb"]) < 1e-11, check
    assert all(check[key][0] <= check[key][1] for key in
               ("tiny_ed_lanczos", "tiny_ed_split2", "tiny_ed_split4", "tiny_ed_cn")), check
    assert check["single_pole_green_density_raw_amplitude"] < 1e-5, check
    assert check["single_pole_green_retarded_raw_amplitude"] < 1e-5, check
    assert stencil_check < 3e-15, check
    print(json.dumps(check, indent=2))
    dump("checks", check)


def haydock_sweep(samples):
    w = 16
    radius, _, domain, a, degree, large = specification(w)
    refs = json.loads((PARTS / "time16.json").read_text())["refs"]
    times = np.asarray(sorted(map(int, refs)))
    if samples > len(refs[str(times[0])]):
        raise ValueError("Haydock needs a matching Chebyshev reference for each sample")
    count_choices = (32, 128, (degree + 2) // 2)
    eta, spacing, cutoff = 0.04, 0.025, 36.
    energies = s.frequency_grid(cutoff, spacing)
    store = defaultdict(list)
    for trial in range(samples):
        v = s.box(realization(w, trial, large), domain)
        mom = s.small_moments(v, radius, degree, a)
        local = [s.escape(s.transform(mom, s.coeffs(a*t, degree))) for t in times]
        start = perf_counter()
        diagonal, links, _ = s.tridiagonal(v, s.delta(v.shape[0]), count_choices[-1])
        recurrence_wall = perf_counter() - start
        for m in count_choices:
            if m > len(diagonal):
                continue
            start = perf_counter()
            psi = s.bare_recursion(diagonal[:m], links[:m], times)
            wall = (perf_counter() - start + recurrence_wall * m / len(diagonal)) / len(times)
            for i, t in enumerate(times):
                bnd = min(1., s.probability_error(psi[i], 2 * s.tail(a * t, 2*m - 1)))
                # Central moments are shared directly with the infinite lattice through degree 2L+1.
                space = min(1., 2 * s.boundary_error(a, t, domain, radius))
                add(store, f"haydock_bare_m{m}", int(t), s.escape(psi[i]), local[i],
                    refs[str(t)][trial], wall, m, "H applications", domain, bnd, space)
            if m == count_choices[-1]:
                continue
            start = perf_counter()
            values = s.terminated_recursion(diagonal[:m], links[:m], energies + 1j * eta, a / 2)
            psi = s.density_fourier(values[:, None], energies, spacing, eta, times, 0)[:, 0]
            psi *= np.exp(eta * times)
            wall = (perf_counter() - start + recurrence_wall * m / len(diagonal)) / len(times)
            scale = a + links[m - 1]
            for i, t in enumerate(times):
                model = 2 * s.tail(scale * t, 2*m - 1)
                quad = s.quadrature_bound(scale, cutoff, spacing, eta, t)
                bnd = s.probability_error(psi[i], model + quad)
                cap = max(abs(s.escape(psi[i])), abs(1 - s.escape(psi[i])))
                space = min(1., 2 * s.boundary_error(a, t, domain, radius))
                add(store, f"haydock_tail_m{m}", int(t), s.escape(psi[i]), local[i],
                    refs[str(t)][trial], wall, m, "H applications", domain, min(cap, bnd),
                    space, min(cap, s.probability_error(psi[i], quad)),
                    f"constant chain b={a/2:g}; {len(energies)} energy nodes; secondary is quadrature")
    save("haydock16", w, radius, store, cpu_s=cpu_time(),
         rss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)


def energy_sweep(w, samples, batch):
    radius, _, _, a, _, large = specification(w)
    refs = json.loads((PARTS / f"time{w}.json").read_text())["refs"]
    times = np.asarray(sorted(map(int, refs)))
    if samples > len(refs[str(times[0])]):
        raise ValueError("Green sweeps need a matching Chebyshev reference for each sample")
    domain = 6 if w == 16 else 7
    side = 2 * domain + 1
    hop, _ = s.hopping_matrix(side)
    selected = s.box(np.arange(side * side).reshape(side, side), radius).ravel()
    initial = s.delta(side).ravel()
    center = len(selected) // 2
    cutoff = 2 * a
    # Reuse the fine solve set for its nested coarser grids and cutoffs.
    groups = {0.06: (0.025, (0.2, 0.05, 0.025)), 0.02: (0.025, (0.025,)), 0.2: (0.05, (0.05,))}
    part = f"energy{w}"
    first, store, _, earlier_cpu, earlier_rss = resume(part, samples)
    done = min(first + batch, samples)
    for trial in range(first, done):
        v = s.box(realization(w, trial, large), domain)
        potential = v.ravel()
        h = (hop + diags(potential, format="csc")).astype(complex)
        shifted = (-h).tocsc()
        shifted.setdiag(-potential)
        shifted.sort_indices()
        columns = np.repeat(np.arange(side * side), np.diff(shifted.indptr))
        diagonal_positions = np.flatnonzero(shifted.indices == columns)
        h_initial = (h @ initial)[selected].real
        k = s.order(a * times[-1])
        moments = s.small_moments(v, radius, k, a)
        local = [s.escape(s.transform(moments, s.coeffs(a*t, k))) for t in times]
        for eta, (fine, spacings) in groups.items():
            energies = s.frequency_grid(cutoff, fine)
            resolvent = np.empty((len(energies), len(selected)), dtype=complex)
            rhs = initial.astype(complex)
            start = perf_counter()
            for j, energy in enumerate(energies):
                shifted.data[diagonal_positions] = (energy + 1j*eta) - potential
                column = splu(shifted).solve(rhs)
                resolvent[j] = column[selected]
                if trial == 0 and j in (0, len(energies)//2, len(energies)-1):
                    residual = (energy + 1j*eta)*column - h @ column - rhs
                    if np.linalg.norm(residual) > 1e-10:
                        raise ArithmeticError("Unexpected residual in shifted sparse LU")
            per_solve = (perf_counter() - start) / len(energies)
            for grid in spacings:
                stride = round(grid / fine)
                case_cutoffs = (cutoff, 1.5*a) if eta == 0.06 and grid == fine else (cutoff,)
                for limit in case_cutoffs:
                    indices = np.flatnonzero((abs(energies) <= limit + 1e-10)
                                            & ((np.arange(len(energies)) - len(energies)//2) % stride == 0))
                    omega, green = energies[indices], resolvent[indices]
                    actual_cutoff = omega[-1]
                    start = perf_counter()
                    density = s.density_fourier(green, omega, grid, eta, times, center)
                    direct = s.retarded_fourier(green, omega, grid, eta, times, initial[selected], h_initial)
                    elapsed = (per_solve * len(omega) + perf_counter() - start) / len(times)
                    for i, t in enumerate(times):
                        window = np.exp(eta * t)
                        tag = f"eta{eta:g}_dE{grid:g}_E{actual_cutoff:g}"
                        space = min(1., 2 * s.boundary_error(a, t, domain, radius))
                        quad = s.quadrature_bound(a, actual_cutoff, grid, eta, t)
                        direct_quad = s.retarded_quadrature_bound(a, actual_cutoff, grid, eta, t)
                        for family, psi, correction, qerr in (
                            ("green_density", density[i] * window, "corrected", quad),
                            ("green_RA", direct[i] * window, "corrected", direct_quad),
                            ("green_density", density[i], "raw", 1/window * quad + 1 - 1/window),
                        ):
                            value = s.escape(psi)
                            cap = max(abs(value), abs(1 - value))
                            bound = min(cap, s.probability_error(psi, qerr))
                            add(store, f"{family}_{tag}_{correction}", int(t), value, local[i],
                                refs[str(t)][trial], elapsed, len(omega), "shifted sparse LU solves",
                                domain, bound, space, details="one RHS per energy yields all box sites")
        if (trial + 1) % 10 == 0:
            print(f"Green W={w}: finished {trial+1}/{samples}", flush=True)
    cpu = earlier_cpu + cpu_time()
    rss = max(earlier_rss, peak_memory())
    if done < samples:
        checkpoint(part, samples, done, store, cpu, rss, {})
        print(f"Green W={w}: saved {done}/{samples} samples")
    else:
        save(part, w, radius, store, cpu_s=cpu, rss_mib=rss)
        (PARTS / f"{part}_partial.json").unlink(missing_ok=True)


def scale():
    profile = []
    for z in (80., 160., 320., 640.):
        a = 8.
        k = s.order(z)
        halfwidth = (k + 3) // 2
        v = realization(8, 0, halfwidth)
        start = perf_counter()
        s.small_moments(v, 3, k, a)
        profile.append(dict(z=z, degree=k, side=len(v), wall_s=perf_counter() - start))
    last = profile[-1]
    extrapolations = []
    for w in (8, 16):
        radius, _, _, a, _, _ = specification(w)
        for t in (64, 128, 256):
            degree = s.order(a*t)
            side = 2*((degree + radius)//2) + 1
            wall = last["wall_s"] * degree * side**2 / (last["degree"] * last["side"]**2)
            extrapolations.append(dict(W=w, R=radius, t=t, degree=degree, side=side,
                                       wall_s_one_sample=wall, wall_s_fifty_samples=50*wall))
    dump("scale", {"measured": profile, "extrapolations": extrapolations})
    print({"measured": profile, "extrapolations": extrapolations})


def merge():
    files = sorted(PARTS.glob("time[0-9]*.json")) + sorted(PARTS.glob("haydock*.json"))
    files += sorted(PARTS.glob("energy*.json"))
    rows = [row for path in files if not path.stem.endswith("_partial")
            for row in json.loads(path.read_text())["rows"]]
    with Path("results.csv").open("w", newline="") as out, Path("diagnostics.csv").open("w", newline="") as diag:
        writer = csv.DictWriter(out, HEADER)
        writer.writeheader()
        diagnostics = csv.DictWriter(diag, DIAGNOSTICS)
        diagnostics.writeheader()
        for row in rows:
            diagnostics.writerow(row)
            lo, hi, kind = "", "", "none"
            if row["variant"] == "chebyshev_locality" and row["n"] > 1:
                margin = row["max_global_bound"] + hoeffding_halfwidth(row["n"], 0.05)
                lo, hi = max(0., row["mean"] - margin), min(1., row["mean"] + margin)
                kind = "rigorous-probabilistic"
            notes = (f"N={row['n']} | L={row['domain_L']} | {row['work']} {row['work_unit']} per sample | "
                     f"max paired local error={row['max_local_err']:.4g} | {row['details']}")
            if kind == "rigorous-probabilistic":
                notes += " delta=0.05 pointwise under iid uniform model with rounding and tail debited"
            writer.writerow(dict(method=METHOD, variant=row["variant"], dist="uniform",
                                 W=row["W"], R=row["R"], init="A", t=row["t"],
                                 P_esc=f"{row['mean']:.12g}", lo=lo, hi=hi, bound_type=kind,
                                 wall_s=f"{row['n'] * row['wall_s']:.7g}", notes=notes.strip(" |")))


def plot_errors():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    families = [
        ("lanczos_", "Lanczos", "#0072B2", "o"),
        ("split2_", "Split 2", "#D55E00", "s"),
        ("split4_", "Split 4", "#E69F00", "D"),
        ("cayley_", "Cayley", "#CC79A7", "v"),
        ("rk4_", "RK4", "#767676", "P"),
        ("taylor12_", "Taylor 12", "#009E73", "^"),
        ("jackson_", "Jackson KPM", "#3C4C61", "X"),
    ]
    fig, panels = plt.subplots(1, 3, figsize=(11, 4), sharey=True)
    for ax, w in zip(panels, (2, 8, 16)):
        r, t, _, _, _, _ = specification(w)
        path = PARTS / f"time{w}.json"
        rows = json.loads(path.read_text())["rows"]
        for prefix, label, colour, marker in families:
            data = [row for row in rows if row["variant"].startswith(prefix)]
            data.sort(key=lambda row: row["wall_s"])
            ax.loglog([row["wall_s"] for row in data],
                      [max(row["max_local_err"], 1e-16) for row in data],
                      marker=marker, markersize=5, label=label, color=colour, linewidth=1)
        ax.set_title(f"W = {w}, R = {r}, t = {t}")
        ax.set_xlabel("Seconds per realization")
        ax.grid(axis="y", alpha=0.25, which="major")
    panels[0].set_ylabel("Maximum paired escape-probability error\nRelative to the same Dirichlet box")
    handles, labels = panels[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=7, frameon=False, fontsize=9)
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.23, top=0.88, wspace=0.10)
    fig.savefig("error_vs_cost.png", dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", choices=("checks", "time", "haydock", "energy", "scale", "merge", "plot"))
    parser.add_argument("--w", type=int, choices=CELLS)
    parser.add_argument("--samples", type=int, default=50)
    parser.add_argument("--batch", type=int, default=50)
    args = parser.parse_args()
    if args.samples < 1 or args.batch < 1:
        parser.error("--samples and --batch must be positive")
    if args.task == "time" and args.w is None:
        parser.error("time requires --w")
    if args.task == "energy" and args.w not in (4, 16):
        parser.error("energy requires --w 4 or --w 16")
    if args.task == "time":
        time_sweep(args.w, args.samples, args.batch)
    elif args.task == "haydock":
        haydock_sweep(args.samples)
    elif args.task == "energy":
        energy_sweep(args.w, args.samples, args.batch)
    else:
        {"checks": independent_checks, "scale": scale, "merge": merge, "plot": plot_errors}[args.task]()
