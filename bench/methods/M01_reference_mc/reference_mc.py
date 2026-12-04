"""Chebyshev Monte Carlo for init A, with finite-volume and sampling diagnostics."""

import argparse
import csv
import json
import math
from pathlib import Path
import sys
import time

import numba as nb
import numpy as np
from scipy.fft import dct
from scipy.linalg import blas
from scipy.special import jv, roots_legendre

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
import anderson
import arithmetic

RADII = np.array([0, 3, 10])
DISORDERS = [1, 2, 4, 8, 16]
CORE = [(0.25, 0.5, 1, 2), (4, 8), (16,), (32,), (64,)]
EXTENDED = (32, 64, 128, 256)
FIRST_N = [4096, 2048, 1024, 512, 256]
FINAL_N = [32768, 12288, 4096, 2048, 1024]
DELTA = 1e-3
TAIL_TARGET = 1e-13
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def tail_bound(z, degree):
    """Cauchy bound from the Bessel Laurent generating function."""
    if z == 0:
        return 0.0
    m = degree + 1
    if m <= z:
        return math.inf
    u = math.acosh(m / z)
    return 2 * math.exp(z * math.sinh(u) - m * u) / (-math.expm1(-u))


def choose_degree(z):
    degree = math.ceil(z)
    while tail_bound(z, degree) > TAIL_TARGET:
        degree += 1
    return degree


def coefficients(times, a, degree):
    k = np.arange(degree + 1)
    values = 2 * jv(k, a * np.asarray(times)[:, None]) * ((-1j) ** (k % 4))
    values[:, 0] *= 0.5
    return values


def local_half_width(degree):
    # A path from 0 to the exterior and back to the largest observation box
    # requires at least 2*(L+1)-Rmax steps.
    return max(int(RADII[-1]), (degree + int(RADII[-1])) // 2)


@nb.njit(cache=True)
def box_moments(v, degree, inv_a, box_radius, boundary, shrink):
    """Padded Dirichlet stencil restricted by forward and backward path lengths."""
    side = v.shape[0]
    centre = side // 2
    half_width = centre - 1
    present = np.zeros_like(v)
    previous = np.zeros_like(v)
    following = np.zeros_like(v)
    present[centre, centre] = 1.0

    box = np.empty((degree + 1, (2 * box_radius + 1) ** 2))
    edge = np.zeros((degree + 1, 8 * half_width if boundary else 0))
    for k in range(degree + 1):
        col = 0
        for x in range(-box_radius, box_radius + 1):
            for y in range(-box_radius, box_radius + 1):
                box[k, col] = present[centre + x, centre + y]
                col += 1
        if boundary and k >= half_width:
            # One entry per boundary site, with corners weighted by sqrt(2).
            col = 0
            start, end = 1, side - 2
            for y in range(start, end + 1):
                weight = math.sqrt(2.0) if y == start or y == end else 1.0
                edge[k, col] = weight * present[start, y]
                edge[k, col + 1] = weight * present[end, y]
                col += 2
            for x in range(start + 1, end):
                edge[k, col] = present[x, start]
                edge[k, col + 1] = present[x, end]
                col += 2
        if k == degree:
            break

        step = k + 1
        remaining = degree - step if shrink else 2 * half_width
        x_limit = min(half_width, step, box_radius + remaining)
        factor = inv_a if step == 1 else 2 * inv_a
        for dx in range(-x_limit, x_limit + 1):
            x = centre + dx
            y_limit = min(half_width, step - abs(dx),
                          box_radius + remaining - max(0, abs(dx) - box_radius))
            for y in range(centre - y_limit, centre + y_limit + 1):
                applied = (v[x, y] * present[x, y] - present[x - 1, y]
                           - present[x + 1, y] - present[x, y - 1] - present[x, y + 1])
                following[x, y] = factor * applied - previous[x, y]
        previous, present, following = present, following, previous
    return box, edge


def sample_potential(half_width, W, rng):
    v = np.zeros((2 * half_width + 3, 2 * half_width + 3))
    v[1:-1, 1:-1] = anderson.sample_potential((2 * half_width + 1,) * 2, W, rng)
    return v


def box_probabilities(moment, coeff):
    side = 2 * int(RADII[-1]) + 1
    power = squared_modulus(coeff @ moment)
    power = power.reshape((-1, side, side))
    centre = side // 2
    result = []
    for R in RADII:
        window = slice(centre - R, centre + R + 1)
        result.append(1.0 - power[:, window, window].sum(axis=(1, 2)))
    return np.clip(np.array(result).T, 0, 1)


def gauss_plan(times, a, degree, half_width):
    """Build parity-separated Gram matrices for positive Gauss quadrature."""
    grams = []
    remainders = []
    # Apply quadrature by time slab so extended-time Duhamel bounds share work.
    offset = 0.0
    first = half_width
    width = degree + 1 - first
    grid_size = 2 ** math.ceil(math.log2(degree + 1))
    # DCT coefficients equal the Chebyshev coefficients plus aliased higher orders.
    # Increase the grid until the absolute sum of aliased coefficients is tiny.
    while tail_bound(a * max(times), 2 * grid_size - degree - 1) > 1e-15:
        grid_size *= 2
    spectral_grid = np.cos(np.pi * (np.arange(grid_size) + 0.5) / grid_size)
    for endpoint in times:
        slab = endpoint - offset
        q = math.ceil(a * slab + 30)
        nodes, weights = roots_legendre(q)
        y = offset + (1 + nodes) * (slab / 2)
        weights *= slab / 2
        # The formula bounds the absolute quadrature error for ||Gamma psi_L||^2.
        remainder = gauss_remainder(slab, a, q)
        if remainder > 1e-15:
            raise ValueError(f"Gauss remainder too large at t={endpoint}")
        remainders.append(remainder)
        matrices = [np.zeros(((width + 1 - i) // 2,) * 2, order="F") for i in range(2)]
        for batch in range(0, q, 128):
            s = slice(batch, batch + 128)
            phase = np.exp(-1j * a * y[s, None] * spectral_grid)
            c = dct(phase, type=2, axis=1) / grid_size
            if first == 0:
                c[:, 0] *= 0.5
            for parity in range(2):
                block = c[:, first + parity:degree + 1:2]
                component = block.imag if (first + parity) % 2 else block.real
                weighted = np.asfortranarray((component * np.sqrt(weights[s, None])).T)
                matrices[parity] = blas.dsyrk(1.0, weighted, beta=1.0,
                                            c=matrices[parity], overwrite_c=1)
        grams.append(matrices)
        offset = endpoint
    alias = tail_bound(a * max(times), 2 * grid_size - degree - 1)
    return grams, np.asarray(remainders), alias, grid_size


def duhamel_bounds(edge, times, half_width, grams, remainders, amplitude_error):
    previous = 0.0
    state_bound = 0.0
    errors = []
    integrals = []
    inputs = [np.asfortranarray(edge[half_width + i::2]) for i in range(2)]
    for endpoint, matrices, remainder in zip(times, grams, remainders, strict=True):
        slab = endpoint - previous
        value = sum(float(np.sum(blas.dsymm(1.0, matrix, moment) * moment))
                    for matrix, moment in zip(matrices, inputs, strict=True))
        # Triangle in the weighted l2 space of quadrature nodes and then Cauchy–Schwarz.
        exact_flux_l2 = math.sqrt(max(value, 0)) + math.sqrt(2 * slab) * amplitude_error
        state_bound += math.sqrt(slab * (exact_flux_l2 ** 2 + remainder))
        integrals.append(value)
        errors.append(min(1.0, state_bound))
        previous = endpoint
    return errors, integrals


def numerical_allowance(degree):
    # Operational estimate, not an enclosure of vendor special functions.
    return 32 * np.finfo(float).eps * (degree + 1) ** 2


@nb.njit(cache=True)
def compact_step(v, initial, inv_a, final_coeff):
    """Complex Chebyshev recurrence over one finite-volume time step."""
    side = v.shape[0]
    degree = len(final_coeff) - 1
    half_width = side // 2 - 1
    present = initial.copy()
    previous = np.zeros_like(initial)
    following = np.zeros_like(initial)
    output = final_coeff[0] * initial
    edge = np.empty((degree + 1, 8 * half_width), dtype=np.complex128)
    start, end = 1, side - 2
    for k in range(degree + 1):
        col = 0
        for y in range(start, end + 1):
            weight = math.sqrt(2.0) if y == start or y == end else 1.0
            edge[k, col] = weight * present[start, y]
            edge[k, col + 1] = weight * present[end, y]
            col += 2
        for x in range(start + 1, end):
            edge[k, col] = present[x, start]
            edge[k, col + 1] = present[x, end]
            col += 2
        if k == degree:
            break
        factor = inv_a if k == 0 else 2 * inv_a
        for x in range(start, end + 1):
            for y in range(start, end + 1):
                applied = (v[x, y] * present[x, y] - present[x - 1, y]
                           - present[x + 1, y] - present[x, y - 1] - present[x, y + 1])
                value = factor * applied - previous[x, y]
                following[x, y] = value
                output[x, y] += final_coeff[k + 1] * value
        previous, present, following = present, following, previous
    return output, edge


def gauss_remainder(slab, a, nodes):
    q = nodes
    log_error = (math.log(2 * slab) + 2 * q * math.log(2 * a * slab)
                 + 4 * math.lgamma(q + 1) - math.log(2 * q + 1)
                 - 3 * math.lgamma(2 * q + 1))
    return max(math.exp(log_error), 1e-300)


def save_batch(name, data, domain, flux, info, **auxiliary):
    scratch = HERE / f".{name}"
    np.savez_compressed(scratch, samples=data, domain=domain, flux=flux,
                        meta=json.dumps(info), **auxiliary)
    scratch.replace(HERE / name)


def compact_plan(a, step, L):
    degree = choose_degree(a * step)
    q = max(1, math.ceil(a * step / 2))
    while gauss_remainder(step, a, q) > 1e-23:
        q += 1
    roots, weights = roots_legendre(q)
    weights *= step / 2
    nodes = (1 + roots) * (step / 2)
    coeff = coefficients(np.append(nodes, step), a, degree)
    audit = arithmetic.CompactAudit(a, step, nodes, weights, coeff, L)
    return degree, weights, coeff, audit


def squared_modulus(values):
    return values.real ** 2 + values.imag ** 2


def run_compact(W, times, count, label, L, step):
    if any(t % step for t in times):
        raise ValueError("Each requested time must be a multiple of the step")
    a = anderson.spectral_radius_bound(W)
    degree, weights, coeff, audit = compact_plan(a, step, L)
    gauss, last = coeff[:-1], coeff[-1]
    rng = np.random.default_rng(np.random.SeedSequence([20261204, W, label]))
    data = np.empty((count, len(times), len(RADII)))
    domain = np.zeros((count, len(times)))
    flux = np.zeros_like(domain)
    truncated = np.zeros(len(times))
    rounded = np.zeros(len(times))
    lookup = {int(t / step): i for i, t in enumerate(times)}
    for j, ti in lookup.items():
        truncated[ti], rounded[ti] = audit.endpoint_probability_errors(j, W)
    wall_start = time.perf_counter()
    cpu_start = time.process_time()
    for draw in range(count):
        v = sample_potential(L, W, rng)
        psi = np.zeros_like(v, dtype=np.complex128)
        centre = L + 1
        psi[centre, centre] = 1
        volume_error = arithmetic.arb(0)
        integrated_flux = 0.0
        for j in range(1, max(lookup) + 1):
            psi, edge = compact_step(v, psi, 1 / a, last)
            edge_power = squared_modulus(gauss @ edge)
            approximate_integral = float(weights @ edge_power.sum(axis=1))
            integrated_flux += approximate_integral
            volume_error += audit.slab_bound(approximate_integral, j)
            if j in lookup:
                ti = lookup[j]
                power = squared_modulus(psi)
                for ri, R in enumerate(RADII):
                    window = slice(centre - R, centre + R + 1)
                    data[draw, ti, ri] = np.clip(1 - power[window, window].sum(), 0, 1)
                domain[draw, ti] = min(1.0, arithmetic.upper_float(volume_error))
                flux[draw, ti] = integrated_flux
    info = dict(W=W, times=times, degree=degree, L=L, compact=True, step=step, label=label,
                wall_s=time.perf_counter() - wall_start, cpu_s=time.process_time() - cpu_start,
                alias=0, spectral_grid=0, tail_prob=truncated.tolist(), audited=True,
                round_prob=rounded.tolist(),
                quadrature_remainder=[arithmetic.upper_float(audit.remainder)])
    name = f"W{W}_t{max(times):g}_{label:03d}.npz"
    save_batch(name, data, domain, flux, info)
    print(name, f"N={count}, step={step}, K={degree}, L={L}, CPU={info['cpu_s']:.3f}s",
          f"wall={info['wall_s']:.3f}s, mean Duhamel={domain.mean(axis=0)}", flush=True)


def run_batch(W, times, count, label, half_width=None):
    a = anderson.spectral_radius_bound(W)
    degree = choose_degree(a * max(times))
    coeff = coefficients(times, a, degree)
    coeff[np.arange(degree + 1)[None, :] > np.array([choose_degree(a * t) for t in times])[:, None]] = 0
    compact = half_width is not None
    if compact:
        grams, quadrature, alias, grid_size = gauss_plan(times, a, degree, half_width)
    else:
        half_width = local_half_width(degree)
        alias = grid_size = 0
    rng = np.random.default_rng(np.random.SeedSequence([20261204, W, label]))
    data = np.empty((count, len(times), len(RADII)))
    domain = np.zeros((count, len(times)))
    flux = np.zeros_like(domain)
    detuning = np.empty(count) if W == 16 and max(times) == 64 else None
    wall_start = time.perf_counter()
    cpu_start = time.process_time()
    for draw in range(count):
        v = sample_potential(half_width, W, rng)
        if detuning is not None:
            c = half_width + 1
            detuning[draw] = min(abs(v[c, c] - v[c + dx, c + dy])
                                 for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
        moment, edge = box_moments(v, degree, 1 / a, int(RADII[-1]), compact, not compact)
        data[draw] = box_probabilities(moment, coeff)
        if compact:
            domain[draw], flux[draw] = duhamel_bounds(
                edge, times, half_width, grams, quadrature,
                tail_bound(a * max(times), degree) + alias + numerical_allowance(degree),
            )
    info = dict(W=W, times=times, degree=degree, L=half_width, compact=compact, label=label,
                wall_s=time.perf_counter() - wall_start, cpu_s=time.process_time() - cpu_start,
                audited=not compact,
                alias=alias, spectral_grid=grid_size,
                quadrature_remainder=quadrature.tolist() if compact else [])
    name = f"W{W}_t{max(times):g}_{label:03d}.npz"
    auxiliary = {"min_detuning": detuning} if detuning is not None else {}
    save_batch(name, data, domain, flux, info, **auxiliary)
    print(name, f"N={count}, K={degree}, L={half_width}, CPU={info['cpu_s']:.3f}s",
          f"wall={info['wall_s']:.3f}s, mean Duhamel={domain.mean(axis=0)}", flush=True)


def warmup():
    box_moments(np.zeros((23, 23)), 2, 0.25, 10, False, True)


def validate():
    warmup()
    comparisons = []
    for W in (0, 4, 16):
        a = anderson.spectral_radius_bound(W)
        times = (0.25, 1, 4, 16)
        degree = choose_degree(a * max(times))
        L = local_half_width(degree)
        v = sample_potential(L, W, np.random.default_rng(16))
        actual, _ = box_moments(v, degree, 1 / a, 10, False, True)
        unpruned, _ = box_moments(v, degree, 1 / a, 10, False, False)
        inverted, _ = box_moments(-v, degree, 1 / a, 10, False, True)
        coeff = coefficients(times, a, degree)
        p = box_probabilities(actual, coeff)
        if W == 0:
            checks = [[1 - np.sum(jv(np.arange(-R, R + 1), 2 * t) ** 2) ** 2
                       for R in RADII] for t in times]
        else:
            width = (degree + 1) // 2 + 11
            common_v = np.pad(v[1:-1, 1:-1], width - L)
            common_moments = anderson.cheb_box_moments(
                common_v, anderson.initial_state(10, "A"), 10, degree, a
            )
            checks = np.stack([
                1 - anderson.pin_from_moments(common_moments[:, w:21-w, w:21-w], times, a)
                for w in 10 - RADII
            ], axis=1)
        comparisons.append({
            "W": W, "probability_error": float(np.max(np.abs(p - checks))),
            "moment_pruning_error": float(np.max(np.abs(actual - unpruned))),
            "sign_symmetry_error": float(np.max(np.abs(p - box_probabilities(inverted, coeff)))),
        })
    # Cross-check DCT aliasing, block Gram and finite-domain coverage against a larger domain.
    W, L, times = 16, 12, (4, 8, 16)
    a = anderson.spectral_radius_bound(W)
    K = choose_degree(a * max(times))
    wide = local_half_width(K)
    v = sample_potential(wide, W, np.random.default_rng(32))
    crop = v[wide-L:wide+L+3, wide-L:wide+L+3].copy()
    crop[0, :] = crop[-1, :] = 0
    crop[:, 0] = crop[:, -1] = 0
    inner, edge = box_moments(crop, K, 1 / a, 10, True, False)
    outer, _ = box_moments(v, K, 1 / a, 10, False, True)
    grams, remainder, alias, _ = gauss_plan(times, a, K, L)
    bounds, flux = duhamel_bounds(edge, times, L, grams, remainder, TAIL_TARGET + alias)
    coeff = coefficients(times, a, K)
    change = np.max(np.abs(box_probabilities(inner, coeff) - box_probabilities(outer, coeff)), axis=1)
    dense_flux = []
    for start, end in zip((0, *times[:-1]), times, strict=True):
        nodes, weights = roots_legendre(math.ceil(a * (end - start) + 30))
        weights *= (end - start) / 2
        c = coefficients(start + (nodes + 1) * (end - start) / 2, a, K)
        dense_flux.append(float(weights @ (np.abs(c @ edge) ** 2).sum(axis=1)))
    data = dict(local=comparisons, duhamel_bounds=bounds, finite_domain_change=change.tolist(),
                gauss_gram_max_difference=float(np.max(np.abs(np.array(flux) - dense_flux))))
    initial = np.zeros_like(crop, dtype=np.complex128)
    initial[L + 1, L + 1] = 1
    step = 4
    _, weights, step_coeff, audit = compact_plan(a, step, L)
    walked = initial
    step_difference = []
    certified_bounds = []
    running_bound = arithmetic.arb(0)
    for j in range(1, 5):
        walked, slab_edge = compact_step(crop, walked, 1 / a, step_coeff[-1])
        flux_squared = float(weights @ squared_modulus(step_coeff[:-1] @ slab_edge).sum(axis=1))
        running_bound += audit.slab_bound(flux_squared, j)
        if j * step in times:
            target = coefficients([j * step], a, K) @ inner
            box = walked[L-9:L+12, L-9:L+12]
            step_difference.append(float(np.max(np.abs(target[0] - box.ravel()))))
            certified_bounds.append(arithmetic.upper_float(running_bound))
    data["step_wavefunction_max_difference"] = max(step_difference)
    data["certified_duhamel_bounds"] = certified_bounds
    assert max(max(d[k] for k in d if k != "W") for d in comparisons) < 1e-11
    assert np.all(change <= np.array(bounds) + 1e-12)
    assert data["gauss_gram_max_difference"] < 1e-11
    assert data["step_wavefunction_max_difference"] < 1e-11
    assert np.all(change <= np.array(certified_bounds))
    (HERE / "validation.json").write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(data, indent=2))


def support_upper(t, R):
    # Interaction-picture hopping has norm <= 4 and still moves at most one step.
    first = R + 1
    ratio = 4 * t / (first + 1)
    if ratio >= 1:
        return 1.0
    tail = (4 * t) ** first / math.factorial(first) / (1 - ratio)
    return min(1.0, tail ** 2)


def confidence(samples, error, lower=0.0, upper=1.0):
    """Bound the ideal-sample confidence radii using numerical sample estimates."""
    n = len(samples)
    span = upper - lower
    rms_error = float(np.linalg.norm(error)) / math.sqrt(n - 1)
    std = float(samples.std(ddof=1))
    mean_error = float(error.mean())
    # Split the failure probability before using the smaller of the two bounds.
    h = span * math.sqrt(math.log(4 / DELTA) / (2 * n))
    log = math.log(8 / DELTA)
    e = math.sqrt(2 * log / n) * (std + rms_error) + 7 * span * log / (3 * (n - 1))
    mean = float(samples.mean())
    radius = min(e, h) + mean_error
    return dict(mean=mean, stderr=std / math.sqrt(n), mean_error=mean_error,
                lo=max(lower, mean - radius), hi=min(upper, mean + radius),
                hoeffding=h, bernstein=e, radius=radius)


def read_batches():
    batches = []
    for path in sorted(HERE.glob("W*_t*_*.npz")):
        with np.load(path) as file:
            batches.append((json.loads(str(file["meta"])), file["samples"], file["domain"]))
    return batches


def write_csv(path, header, rows, atomic=False):
    if atomic:
        # Keep the temporary file in our own directory. The two directories share a filesystem.
        scratch = HERE / ".reference.csv.tmp"
    else:
        scratch = path
    with scratch.open("w", newline="") as file:
        writer = csv.DictWriter(file, header, lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    if atomic:
        scratch.replace(path)


def summarize(publish):
    batches = read_batches()
    grouped = {}
    for meta, x, d in batches:
        key = (meta["W"], tuple(meta["times"]), meta["compact"], meta["L"], meta.get("step", 0))
        grouped.setdefault(key, []).append((meta, x, d))
    rows = []
    diagnostics = []
    movements = []
    for (W, times, compact, L, step), group in sorted(grouped.items()):
        production = [g for g in group if 400 <= g[0].get("label", 0) < 500]
        if production:
            group = production
        audited = all(g[0].get("audited", False) for g in group)
        if not compact and any(g[0].get("audited", False) for g in group):
            group = [g for g in group if g[0].get("audited", False)]
            audited = True
        a = anderson.spectral_radius_bound(W)
        samples = np.concatenate([g[1] for g in group])
        domain = np.concatenate([g[2] for g in group])
        n = len(samples)
        wall = sum(g[0]["wall_s"] for g in group)
        cpu = sum(g[0]["cpu_s"] for g in group)
        variant = ("duhamel_step" if step else "duhamel_gauss") if compact else "cheb_local"
        local_errors = {}
        for ti, t in enumerate(times):
            degree = choose_degree(a * t)
            tail = tail_bound(a * t, degree)
            truncation = 2 * tail + tail ** 2
            rounding = numerical_allowance(degree)
            finite = domain[:, ti]
            if step:
                degree = group[0][0]["degree"]
                truncation = group[0][0]["tail_prob"][ti]
                rounding = group[0][0].get("round_prob", group[0][0].get("round_est"))[ti]
            elif audited:
                truncation, rounding, dft_alias = arithmetic.local_allowance(
                    a, W, t, coefficients([t], a, degree)[0]
                )
            local_errors[t] = math.nextafter(truncation + rounding, math.inf)
            for ri, R in enumerate(RADII):
                x = samples[:, ti, ri]
                if not audited:
                    intervals = confidence(x, truncation + rounding + finite, upper=support_upper(t, R))
                else:
                    allowance = (np.nextafter(local_errors[t] + finite, np.inf)
                                 if compact else local_errors[t])
                    intervals = arithmetic.confidence(
                        x, allowance, DELTA, 0.0, arithmetic.support_upper(t, int(R))
                    )
                notes = (f"delta={DELTA:g} per number (half per inequality)"
                         f" | K={degree} L={L} | tail_prob<={truncation:.3g}"
                         f" | volume_prob_avg<={finite.mean():.3g}"
                         f" | Hoeffding_hw={intervals['hoeffding']:.5g}"
                         f" | EmpBernstein_hw={intervals['bernstein']:.5g}")
                if compact:
                    max_quad = max(max(g[0]["quadrature_remainder"]) for g in group)
                    max_alias = max(g[0]["alias"] for g in group)
                    notes += f" | Gauss_remainder<={max_quad:.3g}"
                    if step:
                        notes += f" | step={step:g}"
                    else:
                        notes += f" | DCT_alias<={max_alias:.3g}"
                    status = "binary64_plus_grid<=" if audited else "float_est="
                    notes += f" | {status}{rounding:.3g}"
                elif audited:
                    notes += f" | binary64_plus_grid<={rounding:.3g} | Arb_DFT_alias<={dft_alias:.3g}"
                else:
                    notes += f" | float_est={rounding:.3g}"
                # Core compact runs are used for paired contrasts, not the reference rows.
                if max(times) <= CORE[-1][-1] or t > CORE[-1][-1]:
                    rows.append(dict(method="M01_reference_mc", variant=variant,
                                     dist="uniform", W=W, R=int(R), init="A", t=t,
                                     P_esc=f"{intervals['mean']:.12g}",
                                     lo=f"{intervals['lo']:.17g}", hi=f"{intervals['hi']:.17g}",
                                     bound_type=("rigorous-probabilistic" if audited
                                                 else "a-posteriori-estimate"), wall_s=f"{wall:.6g}",
                                     notes=notes, n_samples=n, stderr=f"{intervals['stderr']:.10g}"))
                q = np.quantile(x, [0.01, 0.1, 0.5, 0.9, 0.99])
                diagnostics.append(dict(W=W, R=int(R), t=t, L=L, compact=compact, N=n,
                                        sample_cpu_s=cpu / n, domain_mean=float(finite.mean()),
                                        domain_max=float(finite.max()), **intervals,
                                        q01=q[0], q10=q[1], q50=q[2], q90=q[3], q99=q[4]))
        for ti, (start, end) in enumerate(zip(times, times[1:])):
            for ri, R in enumerate(RADII):
                x = samples[:, ti+1, ri] - samples[:, ti, ri]
                error = math.nextafter(local_errors[start] + local_errors[end] + 2 ** -52,
                                       math.inf)
                if compact:
                    error = np.nextafter(error + domain[:, ti], np.inf)
                    error = np.nextafter(error + domain[:, ti+1], np.inf)
                if not audited:
                    intervals = confidence(x, np.broadcast_to(error, x.shape),
                                           -support_upper(start, R), support_upper(end, R))
                else:
                    intervals = arithmetic.confidence(
                        x, error, DELTA, -arithmetic.support_upper(start, int(R)),
                        arithmetic.support_upper(end, int(R))
                    )
                movements.append(dict(W=W, R=int(R), start=start, end=end, L=L, N=n, **intervals))
    rows.sort(key=lambda r: (r["W"], r["R"], r["t"], r["variant"]))
    write_csv(HERE / "results.csv", HEADER, rows)
    write_csv(HERE / "reference.csv", HEADER + ["n_samples", "stderr"], rows)
    write_csv(HERE / "diagnostics.csv", list(diagnostics[0]), diagnostics)
    write_csv(HERE / "paired.csv", list(movements[0]), movements)
    if publish:
        write_csv(HERE.parents[1] / "reference" / "reference.csv",
                  HEADER + ["n_samples", "stderr"], rows, atomic=True)
    print(f"Summarized {len(rows)} rows from {len(batches)} batches", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate")
    core = commands.add_parser("core")
    core.add_argument("--W", type=int, required=True, choices=DISORDERS)
    core.add_argument("--stage", choices=("first", "refine", "final"), required=True)
    core.add_argument("--tier", type=int, choices=range(len(CORE)))
    core.add_argument("--parts", type=int, default=1)
    core.add_argument("--part", type=int, default=0)
    extra = commands.add_parser("extended")
    extra.add_argument("--W", type=int, choices=DISORDERS, required=True)
    extra.add_argument("--L", type=int)
    extra.add_argument("--N", type=int, required=True)
    extra.add_argument("--label", type=int, required=True)
    extra.add_argument("--step", type=float)
    extra.add_argument("--times", type=float, nargs="+", default=EXTENDED)
    tabulate = commands.add_parser("summarize")
    tabulate.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    if args.command == "validate":
        validate()
    elif args.command == "core":
        warmup()
        first_sizes = [2048, 1024, 512, 192, 64] if args.W == 16 else FIRST_N
        final_sizes = FINAL_N[:-1] + [512] if args.W == 16 else FINAL_N
        sizes = {"first": first_sizes, "refine": [f-p for f, p in zip(final_sizes, first_sizes)],
                 "final": final_sizes}[args.stage]
        if not 0 <= args.part < args.parts:
            parser.error("--part must be in [0, --parts)")
        label = {"first": 1, "refine": 2, "final": 4}[args.stage]
        tiers = range(len(CORE)) if args.tier is None else [args.tier]
        for tier in tiers:
            n = sizes[tier] * (args.part + 1) // args.parts - sizes[tier] * args.part // args.parts
            run_batch(args.W, CORE[tier], n, 100 * label + tier + 10 * args.part)
    elif args.command == "extended":
        warmup()
        if args.step is not None:
            if args.L is None:
                parser.error("--step requires --L")
            run_compact(args.W, tuple(args.times), args.N, args.label, args.L, args.step)
        else:
            run_batch(args.W, tuple(args.times), args.N, args.label, args.L)
    else:
        summarize(args.publish)


if __name__ == "__main__":
    main()
