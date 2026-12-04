"""Chebyshev propagation of a tiled, finite-orbital molecular medium."""
import argparse
import csv
from pathlib import Path
import sys
import time

import numpy as np
from numba import njit
from scipy.special import jv, ndtri

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import cheb_order, cheb_tail_bound

TIMES = np.array([.25, .5, 1, 2, 4, 8, 16, 32, 64, 128, 256])
RADII = np.array([0, 3, 10])


def bounded_order(z, epsilon=1e-12):
    """Use the Bessel generating-function bound and its geometric tail."""
    lo, hi = int(z), cheb_order(z, epsilon)
    while hi-lo > 1:
        k = (lo+hi)//2
        n = k+1
        u = np.arccosh(n/z)
        log_tail = np.log(2) + z*np.sinh(u) - n*u - np.log(-np.expm1(-u))
        # A factorial bound far above the tolerance can overflow to infinity.
        with np.errstate(over="ignore"):
            factorial_tail = cheb_tail_bound(z, k)
        if log_tail <= np.log(epsilon) or factorial_tail <= epsilon:
            hi = k
        else:
            lo = k
    return hi


@njit(cache=True, fastmath=True)
def propagate(onsite, inv_scale, weights, halfwidth, orbitals, check_mass):
    side = 2 * halfwidth + 1
    # Keep a row of spatial coordinates contiguous for the dense onsite product.
    current = np.zeros((orbitals, side+2, side+2))
    previous = np.zeros_like(current)
    new = np.zeros_like(current)
    center = halfwidth + 1
    current[0, center, center] = 1
    box = np.zeros((weights.shape[1], orbitals, 21, 21), dtype=np.complex128)
    whole = np.zeros((orbitals, side+2, side+2), dtype=np.complex128)
    for degree in range(weights.shape[0]):
        if check_mass:
            whole += weights[degree, -1] * current
        for t in range(weights.shape[1]):
            coeff = weights[degree, t]
            if coeff != 0:
                box[t] += coeff * current[:, center-10:center+11, center-10:center+11]
        if degree + 1 == weights.shape[0]:
            break
        multiplier = inv_scale if degree == 0 else 2 * inv_scale
        for a in range(orbitals):
            for x in range(1, side+1):
                for y in range(1, side+1):
                    new[a, x, y] = (onsite[a, 0, x-1, y-1] * current[0, x, y]
                                    - current[a, x-1, y] - current[a, x+1, y]
                                    - current[a, x, y-1] - current[a, x, y+1])
                for b in range(1, orbitals):
                    for y in range(1, side+1):
                        new[a, x, y] += onsite[a, b, x-1, y-1] * current[b, x, y]
                for y in range(1, side+1):
                    new[a, x, y] = multiplier * new[a, x, y] - previous[a, x, y]
        previous, current, new = current, new, previous
    mass = (whole.real**2 + whole.imag**2).sum() if check_mass else 1.
    return (box.real**2 + box.imag**2).transpose((0, 2, 3, 1)), mass


def disorder(w, halfwidth, cell, orbitals, seed, index):
    # Draw once on a fixed anchor box so changing the domain leaves the overlap unchanged.
    offset_draw = np.random.SeedSequence([seed, index, 519])
    offset = np.random.default_rng(offset_draw).integers(0, cell, size=2)
    if w == 0:
        return np.zeros((2*halfwidth+1, 2*halfwidth+1, orbitals, orbitals))
    # Row-wise independent streams give identical potentials on nested boxes.
    coords = np.arange(-halfwidth, halfwidth + 1)
    eigenvalues = np.empty((len(coords), len(coords), orbitals))
    anchor = 256
    for i, x in enumerate(coords):
        # Include the experiment seed and realization in the stream before assigning rows.
        rng = np.random.default_rng([seed, index, 183, int(x+anchor), orbitals])
        jitter = rng.random((2*anchor+1, orbitals))
        labels = rng.random(jitter.shape).argsort(axis=-1)
        vals = (labels+jitter)/orbitals - .5
        eigenvalues[i] = w * vals[coords+anchor]
    if orbitals == 1:
        return eigenvalues[..., None]
    cell_x = (coords + offset[0]) // cell
    cell_y = (coords + offset[1]) // cell
    extent = (cell_x[-1]-cell_x[0]+1, cell_y[-1]-cell_y[0]+1)
    q = np.empty((*extent, orbitals, orbitals))
    for i, x in enumerate(range(cell_x[0], cell_x[-1]+1)):
        rng = np.random.default_rng([seed, index, 985, cell, orbitals, x+anchor])
        # Advance to the same tile columns for a larger or smaller domain.
        # The integer-indexed rows avoid a global, domain-sized orbital array.
        rng.bit_generator.advance(int(cell_y[0]+anchor)*orbitals*orbitals)
        # Uniform-to-normal via inverse CDF has fixed consumption, allowing pairing.
        matrices = ndtri(rng.random((extent[1], orbitals, orbitals)))
        orthogonal, upper = np.linalg.qr(matrices)
        q[i] = orthogonal * np.sign(np.diagonal(upper, axis1=-2, axis2=-1))[:, None, :]
    u = q[(cell_x-cell_x[0])[:, None], (cell_y-cell_y[0])[None, :]]
    return (u * eigenvalues[..., None, :]) @ u.swapaxes(-1, -2)


def solve(w, halfwidth, cell, orbitals, times, samples, seed):
    start = time.perf_counter()
    a = 4 + w/2
    orders = [bounded_order(a*t) for t in times]
    order = np.arange(orders[-1] + 1)
    weights = np.zeros((len(order), len(times)), dtype=complex)
    for i, (t, degree) in enumerate(zip(times, orders)):
        n = order[:degree+1]
        weights[:degree+1, i] = 2 * (-1j)**(n % 4) * jv(n, a*t)
        weights[0, i] /= 2
    outputs = np.empty((samples, len(times), len(RADII)))
    norm_error = 0.
    for index in range(samples):
        onsite = np.ascontiguousarray(
            disorder(w, halfwidth, cell, orbitals, seed, index).transpose((2, 3, 0, 1))
        )
        prob, mass = propagate(onsite, 1/a, weights, halfwidth, orbitals, index < 4)
        for i, r in enumerate(RADII):
            outputs[index, :, i] = 1 - prob[:, 10-r:11+r, 10-r:11+r, :].sum(axis=(1, 2, 3))
        norm_error = max(norm_error, abs(mass-1))
    return outputs, norm_error, time.perf_counter() - start, orders[-1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--w", type=float, required=True)
    parser.add_argument("--cell", type=int, required=True)
    parser.add_argument("--orbitals", type=int, default=8)
    parser.add_argument("--halfwidth", type=int, required=True)
    parser.add_argument("--tmax", type=float, required=True)
    parser.add_argument("--tmin", type=float, default=0.25)
    parser.add_argument("--samples", type=int, required=True)
    parser.add_argument("--seed", type=int, default=210)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    times = TIMES[(TIMES >= args.tmin) & (TIMES <= args.tmax)]
    if not 10 <= args.halfwidth <= 256:
        parser.error("--halfwidth must lie between 10 and 256")
    if min(args.cell, args.orbitals, args.samples) < 1 or args.w < 0:
        parser.error("cell size, orbitals, and samples must be positive, and W must be nonnegative")
    if not len(times):
        parser.error("time range contains no benchmark times")
    outputs, norm, wall, degree = solve(
        args.w, args.halfwidth, args.cell, args.orbitals, times, args.samples, args.seed
    )
    np.save(args.out.with_suffix(".npy"), outputs)
    with args.out.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow("W cell orbitals L t R P_esc se samples seed mass_error wall_s degree".split())
        for i, t in enumerate(times):
            for j, r in enumerate(RADII):
                values = outputs[:, i, j]
                se = values.std(ddof=1)/np.sqrt(len(values)) if len(values) > 1 else ""
                writer.writerow([args.w, args.cell, args.orbitals, args.halfwidth, t, r,
                                 values.mean(), se, args.samples, args.seed, norm, wall, degree])
    print(f"{args.out.name}: {wall:.3g} s, degree {degree}, max mass defect {norm:.2g}", flush=True)


if __name__ == "__main__":
    main()
