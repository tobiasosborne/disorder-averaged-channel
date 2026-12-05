"""Exact checks for Report 36. No random inputs."""

from fractions import Fraction as Q
from math import factorial

import sympy as sp


def exp_upper(x, n=24):
    """Truncate exp(x) and dominate the remaining positive terms geometrically."""
    assert 0 <= x < n + 2
    partial = sum(x**j / factorial(j) for j in range(n + 1))
    first_omitted = x ** (n + 1) / factorial(n + 1)
    return partial + first_omitted / (1 - x / (n + 2))


def exp_lower(x, n):
    return sum(x**j / factorial(j) for j in range(n + 1))


def check_constants():
    ell = 10**7
    assert exp_upper(Q(16), 64) < ell
    assert exp_lower(Q(18), 48) > 4 * ell
    assert exp_lower(Q(7, 5), 10) > 4
    assert Q(13, 40 * 3000) - Q(99, 30000) < -Q(1, 400)
    assert Q(18, ell) < Q(2, 10**6)
    assert Q(7, 5) + 24 * Q(1000002, 1000000) ** 2 + Q(4, ell) < 26
    assert Q(2002, 1000) * exp_upper(Q(26, 40)) < Q(39, 10)
    assert Q(24, 10) * Q(22, 7 * 8) * exp_upper(Q(24, 3000)) < 1
    assert Q(64, 144) == Q(4, 9) < Q(1, 2)
    assert Q(41, 40) * 40 + 9 == 50
    assert 8 * Q(18, ell) < Q(1, 50000)
    assert 8 / (1 - Q(1, 50000)) < Q(801, 100)
    assert Q(647, 3000) + Q(101, 100) + 1 < (9 - Q(801, 100)) * 16


def block(j):
    return {
        (x, y)
        for x in range(-j, j + 1)
        for y in range(-j, j + 1)
        if abs(x) + abs(y) <= j + 1
    }


def exit_edges(vertices):
    for x, y in vertices:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            target = x + dx, y + dy
            if target not in vertices:
                yield (x, y), target


def check_geometry():
    for m in range(2, 31):
        inner = block(m)
        outer = block(m + 1)
        short_exits = []
        for source, target in exit_edges(inner):
            assert target in outer
            distance = sum(map(abs, source))
            assert distance >= m
            if distance == m:
                short_exits.append(source)
        assert sorted(short_exits) == sorted([(m, 0), (-m, 0), (0, m), (0, -m)])
        second = list(exit_edges(outer))
        assert max(target[0] for _, target in second) == m + 2
        assert sum(target[0] == m + 2 for _, target in second) == 3


def check_rectangle():
    h, u, v = sp.symbols("h u v", positive=True)
    exterior = sp.Matrix([
        [1 + h**2 / u**2, -h, 0],
        [-h, u**2 + h**2 * u, -h],
        [0, -h, 1 / u],
    ])
    inverse = exterior.inv()
    assert inverse[:, 0] == sp.Matrix([1, h / u**2, h**2 / u])
    assert sp.cancel(inverse[2, 2] - (u + h**2 + h**4 / u**2)) == 0
    deleted = sp.diag(v, exterior)
    deleted[0, 1] = deleted[1, 0] = -h
    b1 = sp.Matrix([h, 0, 0, 0])
    b2 = sp.Matrix([0, h, 0, h])
    beta = h**2 * (1 + h**2 / u)
    lvar = beta / (v - h**2)
    s_ext = (b2[1:, :].T * inverse * b2[1:, :])[0]
    w1 = deleted.inv() * b1
    w2 = deleted.inv() * b2
    first = sp.Matrix([1]).col_join(h * inverse[:, 0]) * (h * lvar / beta)
    second = sp.Matrix([lvar]).col_join(inverse * b2[1:, :] + h * lvar * inverse[:, 0])
    for residual in list(w1 - first) + list(w2 - second):
        assert sp.cancel(residual) == 0
    assert sp.cancel(h + b1.dot(w2) - h * (1 + lvar)) == 0
    assert sp.cancel(b1.dot(w1) - h**2 * lvar / beta) == 0
    assert sp.cancel(b2.dot(w2) - s_ext - beta * lvar) == 0


if __name__ == "__main__":
    check_constants()
    check_geometry()
    check_rectangle()
    print("Exact rational constants, clipped exits, and symbolic rectangle identities passed.")
