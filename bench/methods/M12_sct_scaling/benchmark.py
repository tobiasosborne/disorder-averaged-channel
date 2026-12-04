"""Reproduce the lattice SCT, transfer matrix and reference cross-checks."""
import argparse
import csv
import sys
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.special import ive, jv

from sct import (DiffusionLoop, box_mass, clean_resolvent, energy_grid, euler_nodes, gauss,
                 invert_inside, scba_edge, scba_parameters)


BENCH = Path(__file__).resolve().parents[2]
METHOD = "M12_sct_scaling"
DISORDERS = (1, 2, 4, 8, 16)
RADII = (0, 3, 10)
TIMES = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64, 128, 256])
WIDTHS = np.array([4, 8, 12, 16, 24, 32])
FIELDS = "method variant dist W R init t P_esc lo hi bound_type wall_s notes".split()
REFERENCE_FIELDS = "variant W R init t mean stderr n wall_s".split()


def write_csv(path, rows, fields=None):
    if fields is None:
        fields = list(rows[0])
    with open(path, "w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path):
    with open(path, newline="") as source:
        return list(csv.DictReader(source))


def number(value):
    return f"{value:.12g}"


def result(variant, w, r, time, value, wall, notes):
    return dict(method=METHOD, variant=variant, dist="uniform", W=w, R=r, init="A",
                t=number(time), P_esc=number(value), lo="", hi="", bound_type="none",
                wall_s=f"{wall:.6f}", notes=notes)


def bare_inside(times, weights, diffusion):
    weights = weights / weights.sum()
    z = 2 * times[:, None] * diffusion
    return np.stack([np.sum(weights * (ive(0, z) + 2 * sum(ive(j, z) for j in range(1, r + 1)))**2,
                            axis=1) for r in RADII], axis=1)


def weighted_quantile(values, weights, quantile):
    order = np.argsort(values)
    sorted_weights = weights[order]
    return np.interp(quantile, np.cumsum(sorted_weights) / sorted_weights.sum(), values[order])


def run_sct():
    rows, diagnostics, transport, stability = [], [], [], []
    for w in DISORDERS:
        start = perf_counter()
        data = energy_grid(w, 96, 64)
        setup = perf_counter() - start
        edge, energies, weights, density, diffusion, tau, ell = data
        start = perf_counter()
        bare = bare_inside(TIMES, weights, diffusion)
        bare_wall = (setup + perf_counter() - start) / bare.size
        for time, inside in zip(TIMES, bare):
            for r, value in zip(RADII, inside):
                rows.append(result("bare_diffusion", w, r, time, 1 - value, bare_wall,
                                   "SCBA D0 and lattice Markov kernel"))
        for scale, variant in ((1.0, "sct"), (0.5, "sct_cutoff_half"), (2.0, "sct_cutoff_double")):
            start = perf_counter()
            finite, stationary, log_lengths = invert_inside(TIMES, RADII, data, scale, (22, 23, 23))
            elapsed = perf_counter() - start
            wall = (elapsed + setup) / (finite.size + stationary.size)
            for time, inside in zip(np.r_[TIMES, np.inf], np.vstack([finite, stationary])):
                for r, value in zip(RADII, inside):
                    rows.append(result(variant, w, r, time, 1 - value, wall,
                                       f"lambda_c=min(2,({scale:g}/ell)^2); 96 positive energy nodes"))
            if scale == 1:
                base = np.vstack([finite, stationary])
                factor = 4 * np.pi**2 * density * diffusion
                t0 = 1 / (diffusion * np.minimum(2, ell**-2))
                log_cross = np.log10(t0) + factor / np.log(10)
                # Center quantities are evaluated at E=0 independently below.
                diagnostics.append(dict(W=w, cutoff_scale=scale, edge=edge, dos_mass=weights.sum(),
                                        mean_D0=np.average(diffusion, weights=weights),
                                        median_tau=weighted_quantile(tau, weights, 0.5),
                                        weight_t0_below_16=np.sum(weights[t0 < 16]) / weights.sum(),
                                        weight_t_cross_below_256=np.sum(weights[log_cross < np.log10(256)]) / weights.sum(),
                                        median_log10_t_cross=weighted_quantile(log_cross, weights, 0.5),
                                        median_log10_xi=weighted_quantile(log_lengths / np.log(10), weights, 0.5),
                                        sct_seconds=elapsed, setup_seconds=setup))
                for i, energy in enumerate(np.r_[0, energies]):
                    if i == 0:
                        nu0, d00, tau0, ell0 = (a[0] for a in scba_parameters(w, [0.0], 96))
                        cutoff0 = min(2, ell0**-2)
                        log_xi0 = -0.5 * DiffusionLoop(nu0, d00, cutoff0).log_mass()
                        c = (0, nu0, d00, tau0, ell0, cutoff0, log_xi0)
                    else:
                        j = i - 1
                        c = (weights[j] / weights.sum(), density[j], diffusion[j], tau[j], ell[j],
                             min(2, ell[j]**-2), log_lengths[j])
                    mass, nu, d0, lifetime, path, cutoff, log_xi = c
                    alpha = 1 / (4 * np.pi**2 * nu * d0)
                    onset = 1 / (d0 * cutoff)
                    transport.append(dict(W=w, E=energy, weight=mass, nu=nu, D0=d0, tau=lifetime,
                                          ell=path, lambda_c=cutoff, log10_xi=log_xi / np.log(10),
                                          wl_alpha=alpha, t0=onset,
                                          log10_t_wl=np.log10(onset) + 1 / (alpha * np.log(10))))
            print(f"W={w} {variant}: {elapsed:.2f} s", flush=True)

        refinements = [
            ("energy_192_transport_96", energy_grid(w, 192, 96), (22, 23, 23), 18, 32),
            ("inversion_shift_26_order_31", data, (26, 31, 31), 18, 32),
            ("box_32_loop_64", data, (22, 23, 23), 32, 64),
        ]
        for label, inputs, inversion, box_order, loop_order in refinements:
            start = perf_counter()
            finite, stationary, _ = invert_inside(TIMES, RADII, inputs, 1, inversion, box_order, loop_order)
            differences = np.abs(np.vstack([finite, stationary]) - base)
            for r, values in zip(RADII, differences.T):
                index = np.argmax(values)
                stability.append(dict(W=w, R=r, change=label, max_abs=values[index],
                                      t_at_max=number(np.r_[TIMES, np.inf][index]),
                                      stationary_abs=values[-1], seconds=perf_counter() - start))
            print(f"W={w} {label}: max {differences.max():.2g}", flush=True)

    write_csv("sct_results.csv", rows, FIELDS)
    write_csv("sct_diagnostics.csv", diagnostics)
    write_csv("transport.csv", transport)
    write_csv("numerical_stability.csv", stability)


def transfer_energies(w):
    extra = {8: (5, 6), 16: (5, 7, 9)}
    return (0, 2, 3.5) + extra.get(w, ())


def run_transfer():
    from transfer import crossover_fit, lyapunov_sample

    rows, fits = [], []
    repeat_length, skip, interval, replicates = 20000, 3000, 5, 5
    rng = np.random.default_rng(2026120412)
    warm_basis = np.linalg.qr(rng.normal(size=(8, 4)))[0]
    lyapunov_sample(np.zeros((10, 4)), 5.0, 0, interval, warm_basis)
    for w in DISORDERS:
        for energy in transfer_energies(w):
            gamma, errors = [], []
            for width in WIDTHS:
                start = perf_counter()
                values = []
                for _ in range(replicates):
                    v = rng.uniform(-w / 2, w / 2, size=(repeat_length + skip, width))
                    basis = np.linalg.qr(rng.normal(size=(2 * width, width)))[0]
                    values.append(lyapunov_sample(v, float(energy), skip, interval, basis)[-1])
                mean = np.mean(values)
                se = np.std(values, ddof=1) / np.sqrt(replicates)
                gamma.append(mean)
                errors.append(se)
                rows.append(dict(W=w, E=energy, M=width, gamma=mean, gamma_stderr=se,
                                 lambda_M=1 / mean, lambda_over_M=1 / (mean * width),
                                 slices_per_run=repeat_length, burn_in=skip, qr_interval=interval,
                                 replicates=replicates, wall_s=perf_counter() - start,
                                 gamma_replicates=" ".join(number(value) for value in values)))
            gamma, errors = np.array(gamma), np.array(errors)
            lengths = {}
            for form in ("asinh", "log1p"):
                for min_width in (4, 8, 12):
                    xi, coefficient, rms = crossover_fit(WIDTHS, gamma, errors, form, min_width)
                    lengths[form, min_width] = xi, coefficient, rms
            fit = lengths["asinh", 8]
            spread = np.ptp(np.log([value[0] for value in lengths.values()]))
            lam_last = 1 / gamma[-1]
            # Require visible approach to saturation and robustness to fit choice.
            saturated = lam_last / WIDTHS[-1] <= 0.8 and spread <= np.log(1.5)
            if energy < scba_edge(w**2 / 12):
                nu, d0, _, ell = (a[-1] for a in scba_parameters(w, np.linspace(0, energy, 65), 96))
                log_mass = DiffusionLoop(nu, d0, min(2, ell**-2)).log_mass()
                log_sct = -log_mass / (2 * np.log(10))
                log_sct_axis = log_sct
                if log_mass > -40:
                    log_sct_axis = -np.log10(2 * np.arcsinh(np.exp(log_mass / 2) / 2))
            else:
                log_sct = np.nan
                log_sct_axis = np.nan
            for (form, min_width), (xi, coefficient, rms) in lengths.items():
                fits.append(dict(W=w, E=energy, form=form, min_M=min_width, xi_fit=xi, b=coefficient,
                                 rms_log=rms, lambda_32=lam_last, width_ratio_32=lam_last / WIDTHS[-1],
                                 log10_xi_SCT=log_sct, log10_xi_axis_SCT=log_sct_axis,
                                 xi_fit_max_over_min=np.exp(spread),
                                 accepted=int(saturated)))
            print(f"W={w} E={energy}: lambda32={lam_last:.3g}, xi={fit[0]:.3g}, "
                  f"fit spread={np.exp(spread):.3g}, calibrated={saturated}", flush=True)
        write_csv("strip_lengths.csv", rows)
        write_csv("length_fits.csv", fits)


def common_reference():
    sys.path.insert(0, str(BENCH / "common"))
    import anderson
    return anderson


def reference_row(variant, w, r, t, values, runtime):
    return dict(variant=variant, W=w, R=r, init="A", t=number(t), mean=np.mean(values),
                stderr=np.std(values, ddof=1) / np.sqrt(len(values)), n=len(values), wall_s=runtime)


def cheb_cauchy_order(z, tolerance):
    """Use a circle bound on the Bessel generating function for the tail."""
    first = int(z) + 1
    log_tolerance = np.log(tolerance)
    while True:
        u = np.arccosh(first / z)
        log_tail = np.log(2) + z * np.sinh(u) - first * u - np.log(-np.expm1(-u))
        if log_tail <= log_tolerance:
            return first - 1
        first += 1


def shared_reference_keys():
    keys = set()
    for filename in ("reference_v0.csv", "reference.csv"):
        path = BENCH / "reference" / filename
        if path.exists():
            keys.update((int(float(row["W"])), int(row["R"]), float(row["t"]))
                        for row in read_csv(path)
                        if row["dist"] == "uniform" and row["init"] == "A" and row["P_esc"])
    return keys


def cheb_references(batch):
    ref = common_reference()
    rows = []
    times, n, seed = {
        "short": (TIMES[:7], 80, 2026120401),
        "long": (TIMES[7:9], 28, 2026120402),
    }[batch]
    max_radius = max(RADII)
    available = shared_reference_keys()
    for w in DISORDERS:
        covered = all((w, r, t) in available for r in RADII for t in times)
        if covered and (batch != "short" or w not in (8, 16)):
            continue
        start = perf_counter()
        a = ref.spectral_radius_bound(w)
        z = a * max(times)
        k = min(ref.cheb_order(z, 1e-11), cheb_cauchy_order(z, 1e-11))
        half_width = int(np.ceil((k - 1) / 2)) + max_radius + 1
        length = 2 * half_width + 1
        rng = np.random.default_rng(seed + 100 * w)
        samples = np.empty((n, len(times), len(RADII)))
        init = ref.initial_state(max_radius, "A")
        for sample in samples:
            v = ref.sample_potential((length, length), w, rng)
            moments = ref.cheb_box_moments(v, init, max_radius, k, a)
            for j, r in enumerate(RADII):
                window = slice(max_radius - r, max_radius + r + 1)
                sample[:, j] = 1 - ref.pin_from_moments(moments[:, window, window], times, a)
        elapsed = perf_counter() - start
        for i, t in enumerate(times):
            for j, r in enumerate(RADII):
                rows.append(reference_row(f"local_cheb_{batch}", w, r, t, samples[:, i, j], elapsed))
        print(f"Reference {batch} W={w}, K={k}, N={n}: {elapsed:.2f} s", flush=True)
        write_csv(f"reference_{batch}.csv", rows, REFERENCE_FIELDS)
    write_csv(f"reference_{batch}.csv", rows, REFERENCE_FIELDS)


def ed_samples(v, times, radii):
    from scipy.linalg import eigh

    half_width = len(v) // 2
    indices = np.arange(v.size).reshape(v.shape)
    h = np.diag(v.ravel())
    for i, j in ((indices[:-1], indices[1:]), (indices[:, :-1], indices[:, 1:])):
        h[i.ravel(), j.ravel()] = -1
        h[j.ravel(), i.ravel()] = -1
    energies, vectors = eigh(h, overwrite_a=True, driver="evd", check_finite=False)
    initial = vectors[indices[half_width, half_width]]
    phases = initial[:, None] * np.exp(-1j * energies[:, None] * times)
    rows = []
    for r in radii:
        small = slice(half_width - r, half_width + r + 1)
        local = vectors[indices[small, small].ravel()]
        finite = 1 - np.sum(abs(local @ phases)**2, axis=0)
        stationary = 1 - np.sum((local * initial)**2)
        rows.append(np.r_[finite, stationary])
    return np.stack(rows, axis=1)


def ed_references():
    rows = []
    ref = common_reference()
    sizes = [14, 20]
    n = 36
    times = np.r_[TIMES[7:], np.inf]
    for w in (8, 16):
        rng = np.random.default_rng(2026120403 + 100 * w)
        pair = np.empty((len(sizes), n, len(times), len(RADII)))
        start = perf_counter()
        for i in range(n):
            large = ref.sample_potential((2 * max(sizes) + 1,) * 2, w, rng)
            for j, size in enumerate(sizes):
                window = slice(max(sizes) - size, max(sizes) + size + 1)
                pair[j, i] = ed_samples(large[window, window], times[:-1], RADII)
        elapsed = perf_counter() - start
        for size, data in zip(sizes, pair):
            for i, t in enumerate(times):
                for j, r in enumerate(RADII):
                    rows.append(reference_row(f"local_ed_L{size}", w, r, t, data[:, i, j], elapsed))
        for i, t in enumerate(times):
            for j, r in enumerate(RADII):
                rows.append(reference_row("local_ed_paired_difference_L20_minus_L14", w, r, t,
                                          pair[1, :, i, j] - pair[0, :, i, j], elapsed))
        print(f"Finite ED W={w}, N={n}: {elapsed:.2f} s", flush=True)
    write_csv("reference_ed.csv", rows)


def validation_checks():
    from transfer import lyapunov_sample

    q = (2 * np.pi / 512) * np.arange(512)
    dispersion = -2 * (np.cos(q[:, None]) + np.cos(q))
    z = 3.1 + 0.57j
    analytic, derivative = clean_resolvent(z)
    grid = 1 / (z - dispersion)
    error = max(abs(analytic - grid.mean()), abs(derivative + (grid**2).mean()))
    print(f"Clean lattice Green function and derivative versus BZ sum: {error:.3g}")
    assert error < 2e-13

    nu, d0, tau, ell = (column[0] for column in scba_parameters(8, [0.0], 96))
    imaginary = (1 / (0.5j / tau - dispersion)).imag
    grid_d0 = np.mean(4 * np.sin(q[:, None])**2 * imaginary**2) / (np.pi * nu)
    error = abs(d0 - grid_d0)
    print(f"SCBA transport bubble versus independent BZ sum: {error:.3g}")
    assert error < 2e-10

    ref = common_reference()
    times = np.array([0.25, 0.5, 2.0, 4.0, 12.0, 40.0])
    a = 4
    for r in RADII:
        free = 1 - (np.sum(jv(np.arange(-r, r + 1)[:, None], 2 * times)**2, axis=0))**2
        common = ref.escape_samples(0, r, "A", times, 1, a=a, eps=1e-12)[0]
        err = max(abs(free - common))
        print(f"Free Bessel versus shared Chebyshev R={r}: {err:.3g}")
        assert err < 2e-12

    times = np.array([0.25, 4, 64, 256])
    s, coefficients = euler_nodes(times, 22, 23, 23)
    for constant_d in (0.032, 2.3, 97):
        numerical = box_mass(s.ravel() / constant_d, RADII).reshape(s.shape + (len(RADII),)) / s[:, :, None]
        inversion = np.einsum("tk,tkr->tr", coefficients, numerical.real)
        exact = bare_inside(times, np.ones(1), np.array([constant_d]))
        err = np.max(abs(exact - inversion))
        print(f"Laplace box inversion versus lattice heat kernel D0={constant_d}: {err:.3g}")
        assert err < 5e-8

    rng = np.random.default_rng(2026120404)
    for r in RADII[:2]:
        expected = ref.pinf_ed_samples(8, r, "A", 4, 3, seed=2026120404)
        rng = np.random.default_rng(2026120404)
        got = [ed_samples(ref.sample_potential((9, 9), 8, rng), np.array([]), (r,))[0, 0] for _ in expected]
        err = max(abs(expected - got))
        print(f"Finite ED versus shared diagonal ensemble R={r}: {err:.3g}")
        assert err < 3e-13

    width, length, skip = 8, 20000, 3000
    energy = 5.0
    basis = np.linalg.qr(rng.normal(size=(2 * width, width)))[0]
    gamma = lyapunov_sample(np.zeros((length + skip, width)), energy, skip, 5, basis)
    expected = np.sort(np.arccosh((energy + 2 * np.cos(2 * np.pi * np.arange(width) / width)) / 2))[::-1]
    err = max(abs(gamma - expected))
    print(f"Clean transfer spectrum versus transverse-mode dispersion: {err:.3g}")
    assert err < 1e-9

    # Along the positive real axis, test the Newton solution against a scalar bracket.
    from scipy.optimize import brentq
    loop = DiffusionLoop(nu, d0, min(2, ell**-2))
    freqs = np.logspace(-7, 3, 11)
    actual = loop.solve(freqs)
    target = np.array([brentq(lambda y: y * (d0 - loop.prefactor * loop.integral(y)) - s,
                               np.exp(loop.log_mass()), (s + 1) / d0, xtol=1e-16) for s in freqs])
    err = max(abs(actual - target) / target)
    print(f"SCT Newton versus scalar bracket: max relative {err:.3g}")
    assert err < 3e-10


def calibrate(rows):
    fits = read_csv("length_fits.csv")
    strips = read_csv("strip_lengths.csv")
    diagnostics = []
    for w in DISORDERS:
        start = perf_counter()
        selected = [f for f in fits if int(f["W"]) == w and f["form"] == "asinh"
                    and int(f["min_M"]) == 8]
        if len(selected) < 3 or any(f["accepted"] != "1" for f in selected):
            continue
        energy = np.array([float(f["E"]) for f in selected])
        length = np.array([float(f["xi_fit"]) for f in selected])
        edge = scba_edge(w**2 / 12)
        # Integrate each interpolation segment separately to resolve its slope changes.
        u, b = gauss(48)
        breaks = np.r_[0, energy[(energy > 0) & (energy < edge)], edge]
        theta = np.arcsin(breaks / edge)
        spans = np.diff(theta)
        nodes = (theta[:-1, None] + spans[:, None] * u).ravel()
        axis = edge * np.sin(nodes)
        density = scba_parameters(w, axis, 64)[0]
        weights = (spans[:, None] * b).ravel() * (2 * edge * np.cos(nodes)) * density
        weights /= weights.sum()
        xi = np.exp(np.interp(axis, energy, np.log(length)))
        outside = weights[axis > max(energy)].sum()
        for scale, variant in ((1, "tm_calibrated"), (0.5, "tm_calibrated_half_length")):
            lattice_mass = 4 * np.sinh(1 / (2 * scale * xi))**2
            inside = np.sum(weights[:, None] * box_mass(lattice_mass, RADII, 32), axis=0)
            strip_seconds = sum(float(strip["wall_s"]) for strip in strips if int(strip["W"]) == w)
            wall = strip_seconds / (2 * len(RADII)) + (perf_counter() - start) / len(RADII)
            for r, val in zip(RADII, inside):
                rows.append(result(variant, w, r, np.inf, 1 - val, wall,
                                   f"SCBA weights; log-interpolated strip fit; kernel length={scale:g}*xi_TM"))
        diagnostics.append(dict(W=w, scba_edge=edge, highest_transfer_E=max(energy),
                                weight_held_at_highest_E=outside))
    if diagnostics:
        write_csv("calibration_diagnostics.csv", diagnostics)


def reference_lookup():
    reference = {}
    for filename in ("reference_short.csv", "reference_long.csv", "reference_ed.csv"):
        for row in read_csv(filename):
            if "ed_L14" in row["variant"] or "difference" in row["variant"]:
                continue
            key = int(float(row["W"])), int(row["R"]), float(row["t"])
            reference[key] = row["variant"], float(row["mean"]), float(row["stderr"]), int(row["n"])

    for filename in ("reference_v0.csv", "reference.csv"):
        path = BENCH / "reference" / filename
        if not path.exists():
            continue
        for row in read_csv(path):
            if row["init"] != "A" or row["dist"] != "uniform" or not row["P_esc"]:
                continue
            key = int(float(row["W"])), int(row["R"]), float(row["t"])
            # Retain the explicitly size-labelled ED reference for the diagonal ensemble.
            if np.isinf(key[-1]):
                continue
            error = row.get("stderr") or row.get("se") or "nan"
            count = row.get("n_samples") or row.get("n") or "0"
            estimate = (filename, float(row["P_esc"]), float(error), int(float(count)))
            if np.isfinite(estimate[2]) or key not in reference:
                reference[key] = estimate
    return reference


def compare():
    rows = read_csv("sct_results.csv")
    for row in rows:
        value = float(row["P_esc"])
        if not 0 <= value <= 1:
            if not -1e-9 <= value <= 1 + 1e-9:
                raise ValueError(f"SCT produced an out-of-range probability: {row}")
            row["P_esc"] = number(np.clip(value, 0, 1))
            row["notes"] += f"; rounded raw {number(value)} within inversion precision"
    calibrate(rows)
    write_csv("results.csv", rows, FIELDS)
    reference = reference_lookup()
    comparisons = []
    for row in rows:
        key = int(row["W"]), int(row["R"]), float(row["t"])
        if key not in reference:
            continue
        source, mean, se, n = reference[key]
        error = float(row["P_esc"]) - mean
        comparisons.append(dict(variant=row["variant"], W=key[0], R=key[1], t=row["t"],
                                model=row["P_esc"], reference=mean, delta=error,
                                reference_stderr=se, reference_n=n, reference_source=source))
    write_csv("comparison.csv", comparisons)


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    results = read_csv("results.csv")
    comparisons = read_csv("comparison.csv")
    figure, axes = plt.subplots(3, 3, figsize=(10, 7), sharex=True, sharey=True,
                                layout="constrained")
    for i, w in enumerate((1, 8, 16)):
        for j, r in enumerate(RADII):
            ax = axes[i, j]
            data = {}
            for name in ("sct", "sct_cutoff_half", "sct_cutoff_double", "bare_diffusion"):
                data[name] = np.array([float(row["P_esc"]) for row in results
                                       if int(row["W"]) == w and int(row["R"]) == r
                                       and row["variant"] == name and row["t"] != "inf"])
            cutoffs = np.stack([data[name] for name in ("sct", "sct_cutoff_half", "sct_cutoff_double")])
            ax.fill_between(TIMES, cutoffs.min(axis=0), cutoffs.max(axis=0), color="#94c2e6",
                            alpha=0.55, label="SCT cutoff sensitivity")
            ax.plot(TIMES, data["sct"], color="#125b8f", lw=1.6, label="SCT")
            ax.plot(TIMES, data["bare_diffusion"], "--", color="#a04d00", lw=1.2, label="Bare diffusion")
            ref = [row for row in comparisons if row["variant"] == "sct" and int(row["W"]) == w
                   and int(row["R"]) == r and row["t"] != "inf"]
            ax.errorbar([float(row["t"]) for row in ref], [float(row["reference"]) for row in ref],
                        [float(row["reference_stderr"]) for row in ref], fmt="o", markersize=3,
                        color="#222222", lw=0.9, label="Reference ±1 SE")
            ax.set(xscale="log", ylim=(-0.035, 1.035), title=f"W = {w}, R = {r}")
            ax.grid(alpha=0.16)
    figure.supxlabel("Time")
    figure.supylabel("Escape probability")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="outside upper center", ncols=4, frameon=False)
    figure.savefig("escape.png", dpi=170)
    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("sct", "transfer", "reference", "checks", "compare", "plot"))
    parser.add_argument("batch", nargs="?", choices=("short", "long", "ed"))
    args = parser.parse_args()
    if args.phase == "reference":
        if args.batch == "ed":
            ed_references()
        elif args.batch:
            cheb_references(args.batch)
        else:
            parser.error("reference needs a batch")
    else:
        phases = dict(sct=run_sct, transfer=run_transfer, checks=validation_checks,
                      compare=compare, plot=plot)
        phases[args.phase]()


if __name__ == "__main__":
    main()
