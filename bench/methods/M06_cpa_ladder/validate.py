"""Small algebra checks independent of the production FFT contractions."""

import numpy as np
from numpy.polynomial.legendre import leggauss

from cpa import dispersion, solve
from ladder import Crossed, box_weights


def check_impurity():
    v, weight = leggauss(128)
    residual = 0.0
    for w in (1, 2, 4, 8, 16):
        for z in (0.5j, 1 + .5j, 4 + 0.5j):
            sigma, green = solve(z, w)
            potential = v * w / 2 - sigma
            res = (weight @ (potential / (1 - potential * green))) / 2
            residual = max(residual, abs(res))
    assert residual < 1e-10
    print(f"Uniform impurity equation, independent Gauss quadrature: {residual:.3g}")


def check_crossed():
    n = 6
    eps, _ = dispersion(n)
    g1 = 1 / (0.7 + 0.55j - eps)
    g2 = 1 / (-1.1 - 0.8j - eps)
    kx, ky = np.indices((n, n)).reshape(2, -1)
    q = np.indices((n, n)).reshape(2, -1).T
    bubble = np.array([(g1[(kx+x) % n, (ky+y) % n] * g2.ravel()).mean() for x, y in q])
    vertex = (.3**2 * bubble / (1 - .3*bubble)).reshape(n, n)
    box = np.stack([box_weights(n, r).ravel() for r in (0, 1, 2)])
    direct = []
    for vx, vy in q:
        legs = g1[(kx + vx) % n, (ky + vy) % n] * g2.ravel()
        total_x = (kx[:, None] + kx[None, :] + vx) % n
        total_y = (ky[:, None] + ky[None, :] + vy) % n
        direct.append((legs[:, None] * vertex[total_x, total_y] * legs[None, :]).mean())
    direct = np.array(direct)
    got = Crossed(n, box)(g1, g2, vertex)
    err = np.max(abs(got[:4] - np.r_[box @ direct, direct[0]]))
    assert err < 1e-13
    print(f"Maximally crossed FFT vs direct double momentum sum: {err:.3g}")


if __name__ == "__main__":
    check_impurity()
    check_crossed()
