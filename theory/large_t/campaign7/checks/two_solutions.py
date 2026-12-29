"""Rational margins for notes/two-solutions.md. No disorder sampling."""
from fractions import Fraction as F
from math import isqrt


def uniform_checks():
    # Upper-bound log2(54) by 6. Thereafter log2(1+1/j) <= 2/j.
    j = 54
    assert 2 ** (j - 1) < 10**16 <= 2**j
    assert F(19, 2) * (j - 1) >= 370 + 21 * 6 and 42 < F(19, 2) * j
    assert 47 + 5 * 6 <= F(3 * j, 2) and 10 < F(3 * j, 2)
    assert 41 + 5 * 6 <= 2 * j
    assert 60 + 3 * 6 <= F(3 * j, 2)
    assert (45 * 2**7 * j) ** 2 <= 2 ** (j - 1)
    assert (j + 1) ** 2 < 2 * j**2
    # Input tail comparisons.
    assert 100 + 120 + 3 * 47 == 361 < 370
    assert 2**3 < (2 ** (372 - 370)) ** 2
    assert 100 + 2 * 47 == 194 and F(16, 3) < 2 ** (351 - 194)
    # Two shifted union bounds and the maximum. Use e<3 and e>2.
    assert 4 * 162 * 3 < (2**6 - 1) ** 2
    assert 162 * 2 ** (6 * j + 60) < 2 ** (12 * j**2)
    # Projection and local estimates.
    assert 27 + 2 < 32 and 8 + 4 * 4 * j <= 32 * j
    assert 2 + 4 * 32 == 130 and 2 * 32**2 == 2048
    assert F(130 + 2048, 2**20) < F(1, 256)
    assert F(1, 256) + F(1, 64) < F(1, 16)
    assert 4 * 8 + 3 <= 36 and F(36 * 4, 3) <= 64
    # Spectral and geometric bounds.
    assert 196 < 2**8
    assert F(6, 2**60) + F(66, 2**16) < F(1, 512)
    assert 2 * 25 * 16 == 800 < 2**10
    assert F(53**2, 2**14 * j) < F(1, 256)
    assert 7 + 6 * j - 8 * (4 * j - 1) < -60
    assert 26 * 4 + F(2 * (8 + 8 * j), j**2) <= 112
    # Recursions and the final two-vector estimate.
    assert F(3, 512) < F(1, 128)
    assert 1 + F(2, 1) / (1 - F(3, 512)) < 4
    assert 64 * 17 * 4 < 2**73
    assert F(2, 2 ** (5 * j)) + 64 * (F(64, 2**20) + F(36, 2**73)) < 1
    assert F(2, 2 ** (5 * j)) + F(4, 3) < 2
    assert 10 + 2 * 3 + 40 + 4 == 60 and 60 - 120 < -2
    assert 32 * j > 10 + 3 * j
    assert F(1, 2**44) + F(1, 2**60) + F(1, 2**32) < F(1, 10**8)


def lower_k(m):
    lo, hi = 0, m
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 < m**2:
            lo = mid
        else:
            hi = mid
    return hi


def at_radius(m, k):
    # Direct checks with squares of bounds containing roots.
    j = (m - 1).bit_length()
    d = F(1, 2**40 * m**2 * j**4)
    length = 2**30 * j**2 * m * (1 + isqrt(k - 1))
    h = 2**12 * j**2 * length
    n = 16 * j * h
    eps2 = F(1, 2**120 * n * j**6)
    assert k**3 >= m**2 and k <= m
    assert n <= 2 ** (3 * j) and 2 * j / d <= 2 ** (4 * j)
    assert 45 * n * d <= 1 and eps2 >= F(1, 2 ** (6 * j))
    assert length >= 112 * j * m
    assert 2**20 * k <= d * length**2 <= 2**22 * k
    assert d * length <= 1 and eps2 * 2**146 <= (d * length) ** 2
    assert eps2 * length**2 <= k**2
    bound = eps2 / (2**100 * n**2)
    if k == m:
        second = F(1, 2**740 * m**9 * j**42)
        assert F(1, m**28) <= second <= bound**2
    if k == lower_k(m):
        assert F(1, 2**372 * m**4 * j**21) <= bound
        assert F(1, 2**194 * j**10 * k**2) <= F(k**2, 2**100 * n**2)
    assert (1 + 14 * j) * h // (256 * j) + 112 * j**2 * m + 1 <= h // 8
    assert (1 + 14 * j) * length + 112 * j**2 * m + 1 <= 16 * j * length
    assert h // 8 + 64 * 4 * j**2 * length == 3 * h // 16
    assert (4 * j + 1) * m <= min(8 * j * m - 1, h // 16, 32 * j * length)
    assert F(1024 * j, h) * 64 * eps2 * 2**40 * n**2 <= F(1, 4)


if __name__ == "__main__":
    uniform_checks()
    for radius in (10**16, 2**54 - 1, 2**54, 2**54 + 1, 2**64, 10**80):
        small = lower_k(radius)
        assert (small - 1) ** 3 < radius**2 <= small**3
        for size in (small, small + 1, radius):
            at_radius(radius, size)
    print("Two-solution scalar checks passed.")
