"""Deterministic floating-point check of the displayed single-history counts."""

from scipy.stats import poisson


if __name__ == "__main__":
    sigma = 2.309
    expected = [(15, 13, 7), (607, 521, 171), (54031, 45960, 13688)]
    for time, counts in zip((1, 10, 100), expected):
        means = [(sigma*time*scale)**2 for scale in (1, 0.9217720862874706, 0.5)]
        for mean, count in zip(means, counts):
            assert poisson.sf(count-1, mean) < 0.001 < poisson.sf(count-2, mean)
        print(time, *counts)
