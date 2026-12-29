"""Exact margins for notes/adaptive-cutoffs.md, with no field sampling."""
from fractions import Fraction as F
from math import isqrt


def uniform_checks():
    ell = 64
    assert 46 + 5 * 6 + 5 * ell // 4 <= 3 * ell
    assert 45 * 2**6 * ell <= 2 ** (3 * ell // 4)
    assert 41 + 5 * 6 + 2 * ell <= 4 * ell
    assert 2 * 83 + 11 * 6 + 5 * ell // 4 <= 6 * ell
    assert (ell + 4) ** 11 < ell**11 * 2**2
    # Geometric series of r**(-1/2) and r**(-5/2).
    assert F(1, 2) < F(3, 4) ** 2 and F(1, 32) < F(1, 2) ** 2
    assert 20 * 128**2 * 162 < 2**26
    assert 4 + 2 * 2**166 <= 2**168
    assert 26 + 92 + 168 - 450 + 24 == -140
    assert 3 + 10 + 11 == 24
    assert 7 + 92 - 450 + 24 + 80 == -247
    assert 7 + 92 - 450 + 24 + 204 == -123
    assert F(1, 2**139) + F(1, 2**247) + F(1, 2**123) < F(1, 2**122)
    assert 4 * 3 * 2**90 < 2**122
    assert 27 + F(50, 128) < 32 and 2 * F(25, 128) + F(1, 2) < 2
    assert F(3, 2**39) + F(66, 2**16) < F(1, 512)
    assert 8 * ell > 4 * ell + 1
    # Bound the additions from all selected sets by L/16.
    assert (1 + 14 * ell + 112 * ell**2 + 1) * 16 < 2**30 * ell**2
    assert F(1 + 14 * ell, 256 * ell) + F(1, 16 * 2**12 * ell**2) < F(1, 8)
    assert 1 + 14 * ell + F(1, 16) < 16 * ell


def at_scale(j):
    ell, b = 4 * j, 2**j
    k, m, radius = b**2, b**4, b**5
    d = F(1, 2**40 * ell**4 * b**8)
    length = 2**30 * ell**2 * radius
    h = 2**12 * ell**2 * length
    n = 16 * ell * h
    eps2 = F(1, 2**120 * n * ell**6)
    zeta2 = F(1, 2**204 * ell**12 * b**7)
    assert n <= 2 ** (3 * ell) and 45 * n * d <= 1
    assert 2 * ell / d <= 2 ** (4 * ell)
    assert F(1, 2 ** (6 * ell)) <= eps2 and 16 * zeta2 <= eps2
    assert d * length**2 == 2**20 * k and d * length <= 1
    assert zeta2 / (d * length) ** 2 == F(1, 2**184 * ell**8 * b)
    # Bound the raw finite sum directly, rounding half powers upwards.
    def tail_bound(s):
        return F(1, 2**450 * isqrt(2 ** (7 * s)) * s**24)
    diameter = F(0)
    for s in range(2 * j, 5 * j):
        r = 2**s
        factor = F(r**2, k**2) + (1 / eps2 if r >= m else 0)
        diameter += 20 * ell * r * (128 * ell) ** 2 * factor * 162 * n**2 * tail_bound(s)
    assert diameter <= F(radius, 2**140)
    assert 81 * n**2 * tail_bound(4 * j) * 2**80 <= F(1, 2**247)
    assert 81 * n**2 * tail_bound(5 * j) / zeta2 <= F(1, 2**123)
    assert 3 * radius < length and n // 4 - m > radius
    spread = 112 * ell**2 * m + 1
    assert (1 + 14 * ell) * (h // (256 * ell) + radius) + spread <= h // 8
    assert (1 + 14 * ell) * (length + radius) + spread <= 16 * ell * length
    assert 2**60 * ell**2 * n * eps2 < F(1, 4)


if __name__ == "__main__":
    uniform_checks()
    for scale in (16, 17, 24, 32, 63, 128):
        at_scale(scale)
    print("Adaptive-cutoff scalar checks passed.")
