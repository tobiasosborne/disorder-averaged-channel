"""Independent, seeded Chebyshev Monte Carlo using the shared implementation."""

import argparse
import csv
import sys
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.special import jv, sici

from benchmark import DISORDERS, BOXES

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import cheb_box_moments, cheb_tail_bound, initial_state, sample_potential


def reference(samples):
    times = np.array([0.25, 0.5, 1, 2, 4])
    checked_box = 24
    local_coords = np.arange(-checked_box, checked_box + 1)
    radius = np.maximum(abs(local_coords[:, None]), abs(local_coords[None, :])).ravel()
    observables = np.array([radius > box for box in BOXES]).T.astype(float)
    with open("reference_check.csv", "w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(("W", "R", "t", "mean", "stderr", "N", "seed", "K", "wall_s"))
        for W in DISORDERS:
            start = perf_counter()
            a = 4 + W / 2
            order = 0
            while cheb_tail_bound(a * times[-1], order) > 1e-14:
                order += 1
            domain = checked_box + (order + 1) // 2
            size = 2 * domain + 1
            initial = initial_state(checked_box, "A")
            indices = np.arange(order + 1)
            weights = 2 * jv(indices, a * times[:, None]) * (-1j) ** (indices % 4)
            weights[:, 0] *= 0.5
            seed = 95931 + W
            random = np.random.default_rng(seed)
            data = np.empty((samples, len(times), len(BOXES)))
            for sample in range(samples):
                v = sample_potential((size, size), W, random)
                moments = cheb_box_moments(v, initial, checked_box, order, a)
                state = weights @ moments.reshape(order + 1, -1)
                data[sample] = (abs(state) ** 2) @ observables
            means = data.mean(axis=0)
            stderr = data.std(axis=0, ddof=1) / np.sqrt(samples)
            wall = perf_counter() - start
            for i, t in enumerate(times):
                for j, box in enumerate(BOXES):
                    writer.writerow((W, box, t, means[i, j], stderr[i, j], samples, seed, order, wall))
            handle.flush()
            print(f"reference W={W}: K={order}, {samples} samples in {wall:.3f}s", flush=True)


def compare_leading_hop():
    with open("strong_disorder.csv", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["hop_order"] != "2" or row["W"] == "0":
                continue
            W, t = float(row["W"]), float(row["t"])
            z = W * t
            si, ci = sici(z)
            exact = (16 / W ** 2) * (z * si - 2 * np.sin(z / 2) ** 2 - np.euler_gamma - np.log(z) + ci)
            np.testing.assert_allclose(float(row["term"]), exact, atol=6e-15, rtol=2e-13)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", default=1024, type=int)
    args = parser.parse_args()
    reference(args.samples)
    compare_leading_hop()
