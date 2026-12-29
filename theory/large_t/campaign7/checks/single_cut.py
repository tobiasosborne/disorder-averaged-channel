"""Scalar margins for notes/single-cut.md, using integer/rational arithmetic."""
from fractions import Fraction as F
from math import isqrt


def uniform_checks():
    # Logarithmic bounds at ell=54. For the next step log2(1+1/ell)
    # is bounded by 2/ell, from log(2)>1/2.
    k = 54
    assert 2 ** (k - 1) < 10**16 <= 2**k
    assert 41 + 4 * 6 <= F(3 * k, 2) and 8 < F(3 * k, 2)
    assert 41 + 5 * 6 <= 2 * k and 10 < 2 * k
    assert 65 + 3 * 6 <= 2 * k and 6 < 2 * k
    assert k**22 < 2 ** (10 * (k - 1) - 400) and 44 < 10 * k
    # (3), incorporating N^4, eps and the two changes of measure.
    assert -400 + 4 * 41 + 2 * 65 == -106
    assert 162 * 2 ** (6 * k + 60) < 2 ** (12 * k**2)
    assert 2 * F(18, 2**53) + F(1, 2**60) < F(1, 2**45)
    # (4)-(7), including the eight from 2*4 in the time derivative.
    assert 9 * 3 <= 32
    assert 2 * (2 + 4 * 32 + 4) == 268
    assert F(268 + 2 * 32**2, 2**20) < F(1, 64)
    assert 17 / (1 - F(1, 64)) < 18
    assert F(1, 2 ** (19 * k)) + F(18, 2**25) < F(1, 8)
    assert 8 + 4 * 4 * k <= 32 * k
    assert F(40, 2**16) + F(2, 2**65) < F(1, 512)
    # Bad clusters, cutoffs and iteration.
    assert 4 * 9**2 < 2**9
    assert F(53**2, 2**15 * k) < F(1, 256)
    assert 7 + 6 * k - 8 * (4 * k - 1) < -60
    assert 4 * 26 + F(2 * (8 + 8 * k), k**2) < 112
    assert F(3, 512) < F(1, 128)
    assert 1 + F(5, 2) / (1 - F(3, 512)) < 4
    assert 4 * 128 * 4 == 2048
    assert 512**2 * 8**2 < 2**65 * k
    assert 40 + 12 + 4 - 65 == -9
    assert 32 * k > 10 + 3 * k
    assert F(1, 2**45) + F(1, 2**60) + F(1, 2**32) < F(1, 10**8)
    assert 196 < 2**8


def at_radius(m):
    # Test the original expressions, including integer rounding, at a handful
    # of endpoints. The uniform comparisons are justified in the proof.
    k = (m - 1).bit_length()
    d = F(1, 2**40 * m**2 * k**4)
    length = 2**30 * k**2 * (1 + isqrt(m**3 - 1))
    h = 64 * k * length
    n = 16 * k * h
    eps = F(1, 2**65 * n * k**3)
    threshold = F(1, 2**400 * m**6 * k**22)
    assert n <= 2 ** (3 * k)
    assert 2 * k / d <= 2 ** (4 * k)
    assert length**2 * d >= 2**20 * m and length > 4 * m
    assert 45 * n * d <= 1
    assert F(1, 2 ** (5 * k)) <= eps <= m * d / 2**25
    assert threshold >= F(1, m**16)
    assert n**2 * threshold / eps**2 <= F(1, 2**106)
    assert 112 * k**2 * m <= h // 8
    assert (4 * k + 1) * m <= 8 * k * m - 1
    assert 2 * n - h + h // 4 + 1 + (4 * k + 1) * m <= 5 * n // 2
    assert 32**2 * eps * 8**2 <= (h * d) ** 2
    assert 2**40 * n**2 * 4096 * k * eps / h <= F(1, 8)


if __name__ == "__main__":
    uniform_checks()
    for radius in (10**16, 2**54 - 1, 2**54, 2**54 + 1, 2**64, 10**80):
        at_radius(radius)
    print("Single-cut scalar checks passed.")
