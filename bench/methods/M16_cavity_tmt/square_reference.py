"""Independent square-lattice R=0 comparison using a local Chebyshev recurrence."""
import argparse
import csv
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from numba import njit
from scipy.special import jv

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "common"))
from anderson import cheb_box_moments, empirical_bernstein_halfwidth


def tail_bound(K, z):
    # Cauchy's coefficient bound on exp[z(r-r^-1)/2] optimized over r>1.
    # Convexity of k*acosh(k/z)-sqrt(k^2-z^2) bounds the remaining sum.
    k = K + 1
    alpha = np.arccosh(k / z)
    return 2 * np.exp(np.sqrt(k*k - z*z) - k * alpha) / -np.expm1(-alpha)


def order(z, eps=1e-11):
    K = int(np.ceil(z))
    while tail_bound(K, z) > eps:
        K += 1
    return K


@njit
def moments(v, K, a):
    """Discard points whose contribution could not reach the root by order K."""
    center = len(v) // 2
    previous = np.zeros_like(v)
    current = np.zeros_like(v)
    future = np.zeros_like(v)
    output = np.empty(K + 1)
    previous[center, center] = 1
    current[center, center] = v[center, center] / a
    current[center - 1, center] = -1 / a
    current[center + 1, center] = -1 / a
    current[center, center - 1] = -1 / a
    current[center, center + 1] = -1 / a
    output[0] = 1
    output[1] = current[center, center]
    for k in range(2, K + 1):
        radius = min(k, K - k)
        for i in range(center - radius, center + radius + 1):
            width = radius - abs(i - center)
            for j in range(center - width, center + width + 1):
                hopping = current[i - 1, j] + current[i + 1, j]
                hopping += current[i, j - 1] + current[i, j + 1]
                future[i, j] = (2 / a) * (v[i, j] * current[i, j] - hopping) - previous[i, j]
        previous, current, future = current, future, previous
        output[k] = current[center, center]
    return output


def compare(W, times, samples, seed):
    start = perf_counter()
    a = 4 + W / 2
    z = times.max() * a
    K = order(z)
    side = 2 * (K // 2 + 1) + 1
    rng = np.random.default_rng(seed)
    k = np.arange(K + 1)
    kernel = 2 * jv(k[:, None], a * times) * ((-1j) ** (k % 4))[:, None]
    kernel[0] *= .5
    output = np.empty((samples, len(times)))
    for i in range(samples):
        onsite = rng.uniform(-W / 2, W / 2, (side, side))
        root_moments = moments(onsite, K, a)
        if i == 0:
            shared = cheb_box_moments(onsite, np.ones((1, 1)), 0, K, a)[:, 0, 0]
            max_error = np.max(np.abs(root_moments - shared))
            assert max_error < 1e-12
        output[i] = np.clip(1 - np.abs(root_moments @ kernel) ** 2, 0, 1)
    wall = perf_counter() - start
    eps = tail_bound(K, z)
    print(f"square W={W:g} samples={samples} max_t={times.max():g} K={K} "
          f"wall={wall:.2f}s tail={eps:.2g} shared_moments_error={max_error:.2g}", flush=True)
    for t, vals in zip(times, output.T):
        eb = empirical_bernstein_halfwidth(vals, .01) + 2 * eps + eps**2
        yield [f"{W:g}", f"{t:g}", f"{vals.mean():.12g}",
               f"{vals.std(ddof=1) / np.sqrt(samples):.6g}", f"{eb:.6g}",
               samples, K, f"{eps:.4g}", f"{wall:.4f}"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--W", type=float, nargs="+", required=True)
    parser.add_argument("--samples", type=int, required=True)
    parser.add_argument("--times", type=float, nargs="+", required=True)
    parser.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()
    with open(args.out, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["W", "t", "P_esc", "iid_se", "delta_0.01_halfwidth_before_roundoff",
                         "samples", "K", "amplitude_tail_bound", "wall_s"])
        for W in args.W:
            writer.writerows(compare(W, np.array(args.times), args.samples, args.seed))
            file.flush()


if __name__ == "__main__":
    main()
