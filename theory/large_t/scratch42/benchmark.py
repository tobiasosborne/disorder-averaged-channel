"""Sample only the full-square term of the collar test, never its depletion maximum."""
import numpy as np
from scipy.special import gamma, hyp1f1
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from time import monotonic
import sys

HOP = 1000 / 2309
EXPONENTS = np.array([0.35, 0.5, 0.65, 0.8])
CS = 2 ** (-EXPONENTS / 2) * gamma((1 - EXPONENTS) / 2) / np.sqrt(np.pi)
COLLAR = 2 ** (1 - EXPONENTS / 2) * CS
SEED = 4202309
DRAWS = 128

def square(radius):
    side = 2 * radius + 1
    grid = np.arange(side ** 2).reshape(side, side)
    centre = grid[radius, radius]
    original = np.delete(grid.ravel(), centre)
    left = np.r_[grid[:-1, :].ravel(), grid[:, :-1].ravel()]
    right = np.r_[grid[1:, :].ravel(), grid[:, 1:].ravel()]
    keep = (left != centre) & (right != centre)
    i = left[keep] - (left[keep] > centre)
    j = right[keep] - (right[keep] > centre)
    rhs = np.zeros(len(original))
    rhs[np.abs(original - centre) == 1] = HOP
    rhs[np.abs(original - centre) == side] = HOP
    edges = np.r_[grid[0, :], grid[-1, :], grid[:, 0], grid[:, -1]]
    return len(original), np.r_[i, j], np.r_[j, i], rhs, edges - (edges > centre)

def run(radius, energy, rng):
    n, i, j, rhs, boundary = square(radius)
    index = np.arange(n)
    rows, cols = np.r_[i, index], np.r_[j, index]
    data = np.full(len(rows), -HOP)
    scores = []
    for _ in range(DRAWS):
        data[-n:] = rng.standard_normal(n) - energy
        mat = coo_matrix((data, (rows, cols)), shape=(n, n)).tocsc()
        response = spsolve(mat, rhs)
        shift = energy + rhs @ response
        # Kummer's transform avoids exp(-shift**2/2) times an exponentially large function.
        moment = CS * hyp1f1(EXPONENTS / 2, 0.5, -shift ** 2 / 2)
        scores.append((8 * radius + 12) * HOP ** (2 * EXPONENTS) * COLLAR * moment
                      * np.sum(np.abs(response[boundary, None]) ** EXPONENTS, axis=0))
    scores = np.asarray(scores)
    mean = np.mean(scores, axis=0)
    assert np.all(np.isfinite(mean))
    print(radius, energy, 'mean', mean, 'halves', scores[:DRAWS//2].mean(0),
          scores[DRAWS//2:].mean(0), 'max share', scores.max(0)/(DRAWS*mean), flush=True)

if __name__ == '__main__':
    np.set_printoptions(precision=5)
    begin = monotonic()
    rng = np.random.default_rng(SEED)
    print('sampled', SEED, DRAWS, EXPONENTS, flush=True)
    radii = tuple(map(int, sys.argv[1:])) or (2, 4, 8, 12, 16, 24, 32, 48, 64)
    for radius in radii:
        for energy in (0, 0.75):
            run(radius, energy, rng)
    print('seconds', monotonic() - begin, flush=True)
