"""Midpoint SVDs with uniform counter weights and with word multiplicities."""

import csv
from time import perf_counter

import numpy as np
from scipy.linalg import eigvalsh
from scipy.signal import convolve

DT = 1 / 32
TIMES = (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64)
STRENGTHS = (1, 4, 16)


def diagnostics(matrix):
    sv = np.maximum(0, eigvalsh(matrix, overwrite_a=True, check_finite=False))
    scaled = sv / sv[-1]
    probabilities = scaled**2
    probabilities /= probabilities.sum()
    nonzero = probabilities[probabilities > 0]
    entropy = -np.dot(nonzero, np.log(nonzero))
    discarded = np.r_[0, np.cumsum(probabilities)]
    rank = len(scaled) - np.searchsorted(discarded, 1e-6, side="right") + 1
    return (np.count_nonzero(scaled > 1e-3), np.count_nonzero(scaled > 1e-6),
            rank, entropy)


def main():
    with open("spectrum.csv", "w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("W", "t", "dt", "weights", "exact_rank", "shannon",
                         "op_rank_1e-3", "op_rank_1e-6", "frob_rank_1e-3",
                         "entropy_nats", "wall_s"))
        word_weights = np.ones(1)
        previous_half_steps = 0
        for t in TIMES:
            half_steps = round(t / (2 * DT))
            for _ in range(previous_half_steps, half_steps):
                word_weights = convolve(word_weights, np.array([0.25, 0.5, 0.25]),
                                        method="direct")
            previous_half_steps = half_steps
            absolute_counter = np.arange(-half_steps, half_steps + 1)
            differences = absolute_counter[:, None] - absolute_counter
            square_root_weights = np.sqrt(word_weights)
            for W in STRENGTHS:
                kernel = np.sinc(W * DT * differences / (2 * np.pi))
                for label in ("uniform counters", "four occupation letters"):
                    start = perf_counter()
                    matrix = np.array(kernel, order="F")
                    if label != "uniform counters":
                        matrix *= square_root_weights[:, None]
                        matrix *= square_root_weights
                    stats = diagnostics(matrix)
                    writer.writerow((W, t, DT, label, len(absolute_counter),
                                     len(absolute_counter) * W * DT / (2 * np.pi),
                                     *stats, perf_counter() - start))


if __name__ == "__main__":
    main()
