"""Paired finite-domain exact-diagonalization checks at strong disorder."""

from argparse import ArgumentParser
import csv
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from scipy.linalg import eigh

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import sample_potential

from ladder import RADII, TIMES


class Diagonalization:
    def __init__(self, half):
        self.n = n = 2 * half + 1
        sites = np.arange(n*n).reshape(n, n)
        self.hopping = np.zeros((n*n, n*n))
        for a, b in ((sites[1:, :], sites[:-1, :]), (sites[:, 1:], sites[:, :-1])):
            self.hopping[a.ravel(), b.ravel()] = -1
            self.hopping[b.ravel(), a.ravel()] = -1
        sl = slice(half - max(RADII), half + max(RADII) + 1)
        self.sites = sites[sl, sl].ravel()
        self.centre = sites[half, half]
        self.diagonal = np.diag_indices(n*n)

    def evaluate(self, potential, times):
        self.hopping[self.diagonal] = potential.ravel()
        eig, vec = eigh(self.hopping, check_finite=False, driver="evd", lower=True)
        pair = vec[self.sites] * vec[self.centre]
        density = abs(pair @ np.exp(-1j * eig[:, None] * times))**2
        rate = np.column_stack((density, np.sum(pair**2, axis=1)))
        width = 2 * max(RADII) + 1
        rate = rate.reshape(width, width, -1)
        out = []
        for r in RADII:
            box = slice(max(RADII) - r, max(RADII) + r + 1)
            out.append(1 - rate[box, box].sum(axis=(0, 1)))
        return np.array(out)


def sample_ed(w, samples, times):
    rng = np.random.default_rng(7864 + w)
    small, large = Diagonalization(13), Diagonalization(18)
    cut = (large.n - small.n) // 2
    out = np.empty((samples, len(RADII), times.size + 1))
    diff = np.empty_like(out)
    for s in range(samples):
        v = sample_potential((large.n, large.n), w, rng)
        out[s] = large.evaluate(v, times)
        diff[s] = out[s] - small.evaluate(v[cut:-cut, cut:-cut], times)
    return out, diff


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--w", type=int, nargs="+", required=True)
    parser.add_argument("--samples", type=int, required=True)
    parser.add_argument("--tmax", type=float, required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    times = TIMES[(TIMES >= 8) & (TIMES <= args.tmax)]
    rows = []
    for w in args.w:
        start = perf_counter()
        obs, diff = sample_ed(w, args.samples, times)
        report_times = np.r_[times, np.inf]
        elapsed = perf_counter() - start
        print(f"W={w} sampled escape: {elapsed:.2f} s", flush=True)
        for i, r in enumerate(RADII):
            for j, t in enumerate(report_times):
                obs_ij = obs[:, i, j]
                rows.append([w, r, t, obs_ij.mean(), obs_ij.std(ddof=1) / np.sqrt(args.samples),
                             args.samples, elapsed, diff[:, i, j].mean(),
                             np.abs(diff[:, i, j]).mean()])
    with open(args.out, "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["W", "R", "t", "sample_mean", "stderr", "samples", "wall_s",
                         "mean_ed_side37_minus_side27", "mean_abs_ed_side37_minus_side27"])
        writer.writerows(rows)


if __name__ == "__main__":
    main()
