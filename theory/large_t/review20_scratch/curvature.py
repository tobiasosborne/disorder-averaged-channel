"""Differentiate the Bessel transfer and solve the finite Schur derivative equation."""
import math

import mpmath as mp
import numpy as np
from scipy.linalg import eig

mp.mp.dps = 40


def bessel_jets(z, order):
    """Value and first two derivatives with respect to the tilt."""
    return [float(mp.diff(lambda t: mp.besselk(order + t / 2, z), 0, j))
            for j in range(3)]


def scaled_jets(z, length):
    cols = np.empty((length, 3))
    cols[0] = bessel_jets(z, 0)
    cols[1] = float(z) / math.sqrt(2) * np.array(bessel_jets(z, 1))
    z2 = float(z)**2
    for k in range(1, length - 1):
        a = 1 / math.sqrt((2 * k + 1) * (2 * k + 2))
        b = z2 / math.sqrt(2 * k * (2 * k - 1))
        f0, f1, f2 = cols[k]
        g0, g1, g2 = cols[k - 1]
        cols[k + 1] = (
            a * (2 * k * f0 + b * g0),
            a * (2 * k * f1 + b * g1 + f0),
            a * (2 * k * f2 + b * g2 + 2 * f1),
        )
    return cols


def tail_gram(tail, end):
    col0, col1, col2 = tail[:, :end, :].transpose(2, 0, 1)
    g0 = col0 @ col0.T
    cross = col1 @ col0.T
    g1 = cross - cross.T
    cross = col2 @ col0.T
    g2 = cross + cross.T - 2 * col1 @ col1.T
    return np.array([g0, g1, g2])


def differentiated_pressure(h, head, cutoff):
    z = h * h
    width = float(z)
    jets = scaled_jets(z, cutoff)
    a = np.empty((3, head, head))
    tail = np.empty((head, cutoff - head, 3))
    n = np.arange(head, cutoff, dtype=float)
    for i in range(head):
        for j in range(head):
            k = abs(i - j)
            scale = width**(2 * min(i, j))
            for r in range(2 * min(i, j)):
                scale /= math.sqrt((2 * k + 1 + r) * (1 + r))
            a[:, i, j] = scale * jets[k] * np.array([1, 1 if i >= j else -1, 1])
        scale = np.full(n.shape, width**(2 * i))
        for r in range(2 * i):
            scale /= np.sqrt((2 * (n - i) + 1 + r) * (1 + r))
        tail[i, :, :] = scale[:, None] * jets[head-i:cutoff-i] * [1, -1, 1]

    # Extrapolate the full Gram jets at once using their descending tail powers.
    sizes = [cutoff // 2**k for k in range(5)]
    values = np.array([tail_gram(tail, end - head) for end in sizes])
    # At G_ij only one large index occurs. The two opposite order shifts
    # cancel in its leading power, including after differentiation.
    factors = np.add.outer(np.arange(head), np.arange(head)) + 0.5
    for k in range(4):
        weights = 2**(factors + k)
        values = (weights * values[:-1] - values[1:]) / (weights - 1)
    g = values[0]

    unit = np.eye(head)
    zero = np.zeros_like(unit)
    mat = np.block([[a[0], g[0]], [unit, zero]])
    deriv1 = np.block([[a[1], g[1]], [zero, zero]])
    deriv2 = np.block([[a[2], g[2]], [zero, zero]])
    lam, left, right = eig(mat, left=True, right=True)
    top = np.argmax(lam.real)
    lam, lvec, rvec = lam[top].real, left[:, top].real, right[:, top].real
    lvec /= lvec @ rvec
    assert abs(lvec @ deriv1 @ rvec) < 1e-12
    response = np.linalg.solve(lam * np.eye(2 * head) - mat + np.outer(rvec, lvec),
                               deriv1 @ rvec)
    var = lvec @ (deriv2 @ rvec + 2 * deriv1 @ response) / lam
    return 2 * float(h) * lam / math.sqrt(2 * math.pi), var, 2 * math.sqrt(var)


def main():
    for disorder in ("2.309", "6", "12"):
        h = 1 / mp.mpf(disorder)
        for head, cutoff in [(7, 8192), (10, 65536), (12, 262144)]:
            out = differentiated_pressure(h, head, cutoff)
            print(disorder, head, cutoff, *(f"{v:.12f}" for v in out), flush=True)


if __name__ == "__main__":
    main()
