"""One-particle square-lattice effective media and the local Ward vertex."""

import numpy as np
from scipy.special import elliprf


def clean_green(z):
    """Infinite-lattice local resolvent, on the sheet with G(z) ~ 1/z."""
    return 2 * elliprf(0, 1 - (4 / z)**2, 1) / (np.pi * z)


def uniform_update(a, half_width):
    """a - 1/G_imp(a) for a uniform potential, avoiding high-energy cancellation."""
    u = half_width / a
    if abs(u) < 0.125:
        u2 = u * u
        # atanh(u)/u - 1
        tail = 0j
        for n in range(9, 0, -1):
            tail = u2 * (1 / (2 * n + 1) + tail)
        return a * tail / (1 + tail)
    return a - half_width / np.arctanh(u)


def solve(z, w, method="cpa", local=clean_green, start=0j):
    """Solve on the causal sheet by the impurity/bath fixed-point iteration."""
    variance = w * w / 12
    if w == 0:
        return 0j, local(z)
    if method == "born":
        sigma = variance * local(z)
        return sigma, local(z - sigma)
    if method not in ("cpa", "scba"):
        raise ValueError(method)
    def update(sigma):
        green = local(z - sigma)
        if method == "scba":
            return variance * green
        return uniform_update(sigma + 1 / green, w / 2)

    sigma = start
    for iteration in range(1000):
        new_sigma = update(sigma)
        residual = new_sigma - sigma
        if abs(residual) < 4e-13 * (1 + abs(new_sigma)):
            return new_sigma, local(z - new_sigma)
        if iteration >= 12 and iteration % 3 == 0:
            step = 1e-6 * (1 + abs(sigma))
            derivative = (update(sigma + step) - new_sigma) / step - 1
            trial = sigma - residual / derivative
            if trial.imag * z.imag <= 0 and abs(update(trial) - trial) < abs(residual):
                sigma = trial
                continue
        sigma += residual / 2
    raise RuntimeError(f"No {method} convergence at z={z}, W={w}, sigma={sigma}")


def dispersion(n):
    k = (2 * np.pi / n) * np.arange(n)
    e = -2 * np.cos(k)
    return e[:, None] + e, 2 * np.sin(k)


def uniform_vertex_diagonal(green, w):
    """d/dG [d*coth(d*G) - 1/G], d=W/2."""
    u = (w / 2) * green
    if abs(u) < 0.04:
        return (w / 2)**2 * (1/3 - u*u/15 + 2*u**4/189 - u**6/675)
    return 1 / green**2 - (w / (2 * np.sinh(u)))**2
