"""Paired finite-square late-time and diagonal-ensemble diagnostics at W=16."""
import csv
from time import perf_counter

import numpy as np
from scipy.linalg import eigh


def return_probabilities(v, times):
    n = len(v)
    index = np.arange(n*n).reshape(n, n)
    H = np.diag(v.ravel())
    for i, j in [(index[1:, :], index[:-1, :]), (index[:, 1:], index[:, :-1])]:
        H[i, j] = H[j, i] = -1
    energies, vectors = eigh(H, driver="evd", overwrite_a=True, check_finite=False)
    weights = vectors[n*n//2, :]**2
    amplitude = weights @ np.exp(-1j * np.outer(energies, times))
    return np.append(abs(amplitude)**2, weights @ weights)


if __name__ == "__main__":
    start = perf_counter()
    times = np.array([32, 64, 128, 256])
    W = 16
    samples = 128
    outer = 16
    crop = 6
    rng = np.random.default_rng(12896)
    escapes = np.empty((samples, 2, len(times) + 1))
    for sample in escapes:
        v = rng.uniform(-W/2, W/2, size=(2*outer + 1, 2*outer + 1))
        sample[0] = 1 - return_probabilities(v[crop:-crop, crop:-crop], times)
        sample[1] = 1 - return_probabilities(v, times)
    with open("diagnostics/square_plateau.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["W", "t", "N", "P_L10", "iid_se_L10", "P_L16", "iid_se_L16",
                         "L16_minus_L10", "paired_se", "wall_s"])
        wall = perf_counter() - start
        for t, estimates in zip([*times, "inf"], escapes.transpose(2, 0, 1)):
            p10, p16 = estimates.mean(axis=0)
            se10, se16 = estimates.std(ddof=1, axis=0) / np.sqrt(samples)
            paired = np.diff(estimates, axis=1)
            paired_se = paired.std(ddof=1) / np.sqrt(samples)
            writer.writerow([W, t, samples, p10, se10, p16, se16, p16-p10, paired_se, wall])
    print(f"Paired square ED W={W} N={samples} wall={wall:.2f}s", flush=True)
