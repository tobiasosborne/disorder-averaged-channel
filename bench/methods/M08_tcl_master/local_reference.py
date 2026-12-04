"""Small fixed-seed Chebyshev Monte Carlo comparison, with no writes to common/."""
from __future__ import annotations

import argparse
import csv
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from scipy.special import jv

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import cheb_box_moments, cheb_order, initial_state, sample_potential

from lattice import RADII, TIMES


def samples(W, times, count):
    rng = np.random.default_rng(20261204 + int(W))
    a = 4 + W/2
    degree = cheb_order(a * max(times), 1e-10)
    coefficients = 2 * (-1j)**(np.arange(degree+1)%4) * jv(
        np.arange(degree+1)[None, :], a * times[:, None])
    coefficients[:, 0] *= 0.5
    Rmax = max(RADII)
    L = (degree+1)//2 + Rmax
    psi0 = initial_state(Rmax, "A")
    shape = (2*L+1, 2*L+1)
    result = np.empty((count, len(RADII), len(times)))
    for i in range(count):
        v = sample_potential(shape, W, rng)
        moments = cheb_box_moments(v, psi0, Rmax, degree, a)
        psi = (coefficients @ moments.reshape(degree+1, -1)).reshape(-1, *psi0.shape)
        density = abs(psi)**2
        for ri, r in enumerate(RADII):
            box = slice(Rmax-r, Rmax+r+1)
            result[i, ri] = 1 - density[:, box, box].sum(axis=(1, 2))
    return result, degree, L


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stop", type=float, required=True)
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--disorder", type=float, nargs="+", required=True)
    args = parser.parse_args()
    times = TIMES[TIMES <= args.stop]
    for W in args.disorder:
        start = perf_counter()
        values, degree, L = samples(W, times, args.count)
        mean = values.mean(axis=0)
        se = values.std(axis=0, ddof=1) / np.sqrt(args.count)
        wall = perf_counter() - start
        file = Path("runs") / f"reference_W{W:g}_t{max(times):g}_n{args.count}.csv"
        with file.open("w", newline="") as out:
            writer = csv.writer(out)
            writer.writerow(["W", "R", "t", "mean", "stderr", "N", "wall_s", "degree", "L"])
            for i, R in enumerate(RADII):
                for j, t in enumerate(times):
                    writer.writerow([W, R, t, mean[i, j], se[i, j], args.count, wall, degree, L])
        print(f"{file}: {wall:.3g} s", flush=True)


if __name__ == "__main__":
    main()
