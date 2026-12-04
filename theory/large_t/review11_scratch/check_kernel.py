"""Deterministic checks of the interval kernel and the two isolated wall constants."""

from inspect import signature
from math import log, pi

import numpy as np
from scipy.sparse.linalg import LinearOperator, cg, eigsh


def symmetric_band(start, stop, half_start, half_stop, grid):
    """Integrate pairs of grid cells cut by lines of slope +1 or -1."""
    n = len(start)
    start_safe = np.clip(start, 0, n - 1)
    stop_safe = np.clip(stop, 0, n - 1)
    intersects = (start <= stop) & (start < n) & (stop >= 0)
    half_start = half_start & intersects
    half_stop = half_stop & intersects
    both = half_start & half_stop & (start == stop)

    def apply(values):
        prefix = np.r_[0.0, np.cumsum(values)]
        low = values[start_safe]
        high = values[stop_safe]
        mass = intersects * (prefix[stop_safe + 1] - prefix[start_safe])
        mass -= 0.5 * (half_start * low + half_stop * high)
        mass += 0.25 * both * low
        return mass / (2 * grid)

    return apply


def top_eigenvalue(tau, grid, shift):
    height = min(tau, (tau + 1) / 2)
    size = int(round(grid * height))
    cutoff = int(round(grid * tau))
    i = np.arange(size)
    start = np.maximum(0, i - grid)
    difference_stop = i + grid
    sum_stop = cutoff - i - 1
    stop = np.minimum(size - 1, np.minimum(difference_stop, sum_stop))
    apply = symmetric_band(
        start,
        stop,
        i >= grid,
        (stop == difference_stop) ^ (stop == sum_stop),
        grid,
    )
    # At the upper-right intersection of the two cuts the cell has area 1/4.
    both_upper = (stop == difference_stop) & (stop == sum_stop) & (start <= stop)
    stop_safe = np.clip(stop, 0, size - 1)

    def matvec(values):
        return apply(values) - 0.75 * both_upper * values[stop_safe] / (2 * grid)

    # The flags coincide on the same pair only at the two intersections.
    # At the lower-left intersection start==stop and the product correction
    # inside symmetric_band gives area 1/4; the upper-right uses matvec.
    op = LinearOperator((size, size), matvec=matvec, dtype=float)
    y = (i + 0.5) / grid
    if tau <= 1:
        initial = np.cos(pi * y / (2 * tau))
    else:
        initial = np.sin(pi * (y + shift[0]) / (tau / 2 + sum(shift)))
    eigenvalues, vectors = eigsh(op, k=1, which="LA", v0=initial, tol=4e-14)
    vector = vectors[:, 0]
    residual = np.linalg.norm(matvec(vector) - eigenvalues[0] * vector)
    return eigenvalues[0], residual


def overshoot(wall, width, grid):
    origin = 0 if wall == 0 else -0.5
    i = np.arange(int(round((width - origin) * grid)))
    y = origin + (i + 0.5) / grid
    natural_start = i - grid
    midpoint_start = grid - i - 1
    start = np.maximum(0, natural_start)
    if wall == 1:
        start = np.maximum(start, midpoint_start)
    stop = np.minimum(len(i) - 1, i + grid)
    coincident = (wall == 1) & (start == natural_start) & (start == midpoint_start)
    lower_half = ((start == natural_start) |
                  ((wall == 1) & (start == midpoint_start))) & ~coincident
    apply = symmetric_band(start, stop, lower_half, stop == i + grid, grid)

    def killed_transition(values):
        # If both lower cuts cross one cell through its centre, keep one quarter.
        return apply(values) - 0.75 * coincident * values[start] / (2 * grid)

    holding_mass = np.maximum(0.0, y + 1 - width) / 2
    if wall == 0:
        reward = np.where(y < 1, -((y - 1)**2 + 1 / (12 * grid**2)) / 4, 0)
    else:
        reward = np.where(y < 0.5, (2 * y - 1) / 4, 0)

    def matvec(values):
        # Above width the missing mass holds the walk at its current position.
        return (1 - holding_mass) * values - killed_transition(values)

    op = LinearOperator((len(i), len(i)), matvec=matvec, dtype=float)
    tolerance = {"rtol" if "rtol" in signature(cg).parameters else "tol": 2e-10}
    values, status = cg(op, reward, maxiter=10000, **tolerance)
    if status != 0:
        raise RuntimeError(f"CG did not converge: {status}")
    tail = values[y > width - 1]
    return -np.mean(tail), np.ptp(tail)


if __name__ == "__main__":
    for wall in (0, 1):
        for width in (8, 16, 24):
            for grid in (64, 128, 256, 512):
                value, spread = overshoot(wall, width, grid)
                print(f"wall={wall}, width={width:2}, grid={grid:3}: "
                      f"a={value:.12f}, tail spread={spread:.2e}", flush=True)

    shift = []
    for wall in (0, 1):
        coarse = overshoot(wall, 24, 256)[0]
        fine = overshoot(wall, 24, 512)[0]
        shift.append((4 * fine - coarse) / 3)
    print(f"extrapolated wall constants {shift}", flush=True)
    for tau in (0.25, 0.5, 1, 1.5, 2, 4, 8, 16, 32, 64, 128, 256):
        coarse, _ = top_eigenvalue(tau, 64, shift)
        fine, residual = top_eigenvalue(tau, 128, shift)
        extrapolated = (4 * fine - coarse) / 3
        kappa = -log(extrapolated)
        bare = 2 * pi**2 / (3 * tau**2)
        corrected = pi**2 / (6 * (tau / 2 + sum(shift))**2)
        print(f"tau={tau:6g}, rho64={coarse:.12f}, rho128={fine:.12f}, "
              f"rho_extrap={extrapolated:.12f}, resid={residual:.2e}, "
              f"kappa={kappa:.12g}, bare={bare:.12g}, corrected={corrected:.12g}, "
              f"delta*L^4={(kappa - corrected) * (tau/2)**4:.6g}", flush=True)
