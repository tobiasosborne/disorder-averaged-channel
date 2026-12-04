"""Periodic-strip transfer matrices for the uniform square-lattice model."""
import numpy as np
from numba import njit
from scipy.optimize import least_squares


@njit
def lyapunov_sample(potential, energy, skip, interval, basis):
    """Propagate the leading M columns of the 2M-dimensional transfer product."""
    width = potential.shape[1]
    incoming = np.empty_like(basis)
    logs = np.zeros(width)
    for start in range(0, len(potential), interval):
        for n in range(start, start + interval):
            for j in range(width):
                left = (j - 1) % width
                right = (j + 1) % width
                diagonal = potential[n, j] - energy
                for c in range(width):
                    incoming[j, c] = (diagonal * basis[j, c] - basis[left, c]
                                      - basis[right, c] - basis[width + j, c])
                    incoming[width + j, c] = basis[j, c]
            basis, incoming = incoming, basis
        basis, upper = np.linalg.qr(basis)
        if start >= skip:
            logs += np.log(np.abs(np.diag(upper)))
    return logs / (len(potential) - skip)


def crossover_fit(widths, gamma, stderr, form, min_width):
    """Fit lambda_M/M with log metallic and constant lambda_M insulating limits."""
    include = widths >= min_width
    m = widths[include]
    observed = -np.log(gamma[include] * m)
    sigma = np.maximum(stderr[include] / gamma[include], 0.015)

    def prediction(log_params):
        log_xi, log_b = log_params
        b = np.exp(log_b)
        ratio = np.exp(log_xi + log_b) / m
        if form == "asinh":
            return np.log(np.arcsinh(ratio) / b)
        return np.log(np.log1p(ratio) / b)

    start = [np.log(1 / gamma[-1]), 0]
    fit = least_squares(lambda p: (prediction(p) - observed) / sigma, start,
                        bounds=([-4, -4], [50, 5]))
    xi, b = np.exp(fit.x)
    rms = np.sqrt(np.mean((prediction(fit.x) - observed)**2))
    return xi, b, rms
