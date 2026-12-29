"""Scalar comparisons in notes/energy-length.md, with rational arithmetic."""
from fractions import Fraction as F


def check():
    assert 4 * 2 * 16 < 7**2 * 3 and F(8, 3) < 3
    assert 2 * 7 + 3 == 17 and F(17, 128) < F(1, 4)
    assert 2**54 >= 10**16
    assert 8 * 28**5 < 10 * 27**5
    assert 10**10 < 2200**3
    assert 1 + 40 * 2200 / (1 - 2200 * F(3, 10)**240) < 10**5
    assert F(39, 200) - F(9, 200) == F(3, 20)
    assert F(71, 100) - F(21, 100) == F(1, 2)
    assert F(3, 2) * F(1, 10) == F(3, 20)
    for j in (27, 28, 54, 100):
        m = 2 ** (2 * j)
        n = 2**46 * (2 * j) ** 5 * 2 ** (3 * j)
        b = F(1, 2**370 * 2 ** (9 * j) * (2 * j) ** 21)
        t = 2**14 / b
        assert t.denominator == 1 and t > n > m
        assert n**2 == 2**92 * (2 * j)**10 * m**3
        assert b * b * 2**740 * m**9 * (2 * j)**42 == 1
        assert F(17**2, int(t)) < b / 16


if __name__ == "__main__":
    check()
    print("Finite Fermi column and energy-length comparisons passed.")
