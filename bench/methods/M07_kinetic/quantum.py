"""Independent lattice benchmarks for the transport outputs."""

import argparse
import sys
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit
from scipy.special import jv

from kinetic import (CORE_TIMES, DISORDERS, KINETIC_TIMES, RADII,
                     SCALED_RADII, SCALE_DISORDERS, write_csv)

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import (cheb_box_moments, empirical_bernstein_halfwidth,
                      initial_state, pin_from_moments, sample_potential)

REFERENCE_HEADER = ("family", "W", "R", "t", "N", "P_quantum", "stderr", "eb99",
                    "P_weighted_quantum", "stderr_weighted", "eb99_weighted", "K",
                    "Ldom", "tail_norm", "boundary_norm", "wall_s")


def contour_tail(z, order):
    """Bound 2 sum_{k > order}|J_k(z)| using the Bessel generating function."""
    alpha = np.arccosh((order + 1.0) / z)
    return 2.0 * np.exp(z * np.sinh(alpha) - (order + 1) * alpha) / -np.expm1(-alpha)


def coefficients(a, times, tolerance=1e-12):
    orders = []
    for t in times:
        z = a * t
        order = int(np.ceil(z))
        while contour_tail(z, order) > tolerance:
            order += 1
        orders.append(order)
    values = np.zeros((len(times), max(orders) + 1))
    for j, (t, order) in enumerate(zip(times, orders)):
        indices = np.arange(order + 1)
        values[j, :order + 1] = 2.0 * jv(indices, a * t) * (-1.0)**(indices // 2)
        values[j, 0] *= 0.5
    return values, np.asarray(orders)


def boundary_error(t, radius, domain_radius):
    """Weighted-propagator Duhamel bound for the box amplitude error."""
    distance = 2 * domain_radius + 1 - radius
    z = 2.0 * t
    if distance <= z:
        return np.inf
    mu = np.arccosh(distance / z)
    return 4.0 * t * np.exp(z * np.sinh(mu) - distance * mu)


def domain_size(t, radius, order, tolerance=1e-12):
    local_radius = max(radius, (order + radius) // 2)
    weighted_radius = max(radius, int(np.ceil(t + radius / 2.0)))
    while weighted_radius < local_radius and boundary_error(t, radius, weighted_radius) > tolerance:
        weighted_radius += 1
    return min(weighted_radius, local_radius)


@njit
def site_probabilities(v, a, boxes, coeffs, orders):
    """Chebyshev propagation with real recurrence and two real accumulators."""
    n = v.shape[0]
    centre = n // 2 + 1
    half_box = boxes[-1]
    box_size = 2 * half_box + 1
    domain_radius = n // 2
    past = np.zeros((n + 2, n + 2))
    current = np.zeros_like(past)
    future = np.zeros_like(past)
    current[centre, centre] = 1.0
    real = np.zeros((len(orders), box_size, box_size))
    imag = np.zeros_like(real)
    for it in range(len(orders)):
        real[it, half_box, half_box] = coeffs[it, 0]

    for degree in range(1, coeffs.shape[1]):
        scale = (1.0 if degree == 1 else 2.0) / a
        radius = min(degree, domain_radius)
        for i in range(centre - radius, centre + radius + 1):
            for j in range(centre - radius, centre + radius + 1):
                h_current = (v[i - 1, j - 1] * current[i, j]
                             - current[i - 1, j] - current[i + 1, j]
                             - current[i, j - 1] - current[i, j + 1])
                future[i, j] = scale * h_current - past[i, j]
        start = centre - half_box
        destination = imag if degree % 2 else real
        for it in range(len(orders)):
            if degree <= orders[it]:
                coefficient = coeffs[it, degree]
                for i in range(box_size):
                    for j in range(box_size):
                        destination[it, i, j] += coefficient * future[start + i, start + j]
        past, current, future = current, future, past

    return real**2 + imag**2


def run_batch(w, times, radii, n, seed, family):
    start = perf_counter()
    a = 4.0 + w / 2.0
    coeffs, orders = coefficients(a, times)
    rmax = max(radii)
    domain_radius = domain_size(max(times), rmax, max(orders))
    extent = 2 * domain_radius + 1
    rng = np.random.default_rng(seed)
    raw = np.empty((n, len(times), len(radii)))
    weighted = np.empty_like(raw) if family == "matched" else None
    windows = []
    for r in radii:
        axis_weight = np.ones(2 * r + 1)
        axis_weight[[0, -1]] = 0.5
        windows.append((slice(rmax - r, rmax + r + 1), np.outer(axis_weight, axis_weight)))
    for sample in range(n):
        v = sample_potential((extent, extent), w, rng)
        p = site_probabilities(v, a, np.asarray(radii), coeffs, orders)
        for k, (window, weight) in enumerate(windows):
            box = p[:, window, window]
            raw[sample, :, k] = np.clip(1.0 - box.sum(axis=(1, 2)), 0.0, 1.0)
            if weighted is not None:
                weighted[sample, :, k] = np.clip(
                    1.0 - (box * weight).sum(axis=(1, 2)), 0.0, 1.0
                )

    elapsed = perf_counter() - start
    rows = []
    for j, t in enumerate(times):
        tail = contour_tail(a * t, orders[j])
        for k, radius in enumerate(radii):
            reference = raw[:, j, k]
            ws = weighted[:, j, k] if weighted is not None else None
            if ws is None:
                weighted_stats = ["", "", ""]
            else:
                weighted_stats = [f"{ws.mean():.12g}", f"{ws.std(ddof=1) / np.sqrt(n):.6g}",
                                  f"{empirical_bernstein_halfwidth(ws, 0.01):.6g}"]
            boundary = (0.0 if orders[j] < 2 * (domain_radius + 1) - radius
                        else boundary_error(t, radius, domain_radius))
            rows.append([family, w, radius, t, n, f"{reference.mean():.12g}",
                         f"{reference.std(ddof=1) / np.sqrt(n):.6g}",
                         f"{empirical_bernstein_halfwidth(reference, 0.01):.6g}", *weighted_stats,
                         int(orders[j]), domain_radius, f"{tail:.5g}", f"{boundary:.5g}",
                         f"{elapsed:.6f}"])
    print(f"{family} W={w:g} t_max={times[-1]:g} R_max={rmax} N={n} "
          f"K={max(orders)} L={domain_radius} wall={elapsed:.3f}s", flush=True)
    return rows


def validate_quantum():
    times = (0.25, 1.0, 3.0, 12.0)
    radii = np.array([3, 10])
    rmax = radii[-1]
    for w in (0.0, 4.0, 16.0):
        a = 4.0 + w / 2.0
        coeff, orders = coefficients(a, times)
        kmax = max(orders)
        smaller_radius = domain_size(max(times), rmax, kmax)
        larger_radius = (kmax - 1) // 2 + rmax + 1
        margin = larger_radius - smaller_radius
        rng = np.random.default_rng(5500 + int(w))
        v = sample_potential((2 * larger_radius + 1,) * 2, w, rng)
        m = cheb_box_moments(v, initial_state(rmax, "A"), rmax, kmax, a)
        shared = pin_from_moments(m, times, a)
        ours = site_probabilities(v[margin:-margin, margin:-margin], a, radii, coeff, orders)
        difference = np.max(np.abs(ours.sum(axis=(1, 2)) - shared))
        assert difference < 2e-11
        print(f"W={w:g} L={smaller_radius} vs shared L={larger_radius}, "
              f"max |P_in accelerated - shared routine| {difference:.5g}")
        if w == 0.0:
            bessel = np.array([np.sum(jv(np.arange(-rmax, rmax + 1), 2 * t)**2)**2
                               for t in times])
            difference = np.max(np.abs(ours.sum(axis=(1, 2)) - bessel))
            assert difference < 2e-11
            print(f"W=0 max |P_in accelerated - Bessel| {difference:.5g}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=("validate", "grid", "matched"))
    parser.add_argument("w", nargs="?", type=float)
    args = parser.parse_args()
    w = args.w
    if args.family == "validate":
        validate_quantum()
        return
    if w not in (DISORDERS if args.family == "grid" else SCALE_DISORDERS):
        parser.error("select a valid W for this family")

    # Compile before measuring the propagation timings.
    site_probabilities(np.zeros((3, 3)), 4.0, np.array([0]),
                       np.array([[1.0, 0.1]]), np.array([1]))
    rows = []
    if args.family == "grid":
        groups = ((CORE_TIMES[:6], 512), (CORE_TIMES[6:8], 256),
                  (CORE_TIMES[8:], 128 if w <= 4 else 96))
        for group, (times, n) in enumerate(groups):
            rows.extend(run_batch(w, times, RADII, n, 6_370 + 200 * int(w) + group, "grid"))
    else:
        radii = tuple(int(scaled_r / w**2) for scaled_r in SCALED_RADII)
        times = tuple(12.0 * kinetic_time / w**2 for kinetic_time in KINETIC_TIMES)
        n = 256 if w == 0.5 else 512
        rows.extend(run_batch(w, times, radii, n, 8_280 + int(200 * w), "matched"))
    write_csv(f"quantum_{args.family}_{w:g}.csv", REFERENCE_HEADER, rows)


if __name__ == "__main__":
    main()
