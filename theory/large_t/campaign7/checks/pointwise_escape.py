"""Exact scalar checks for notes/pointwise-escape.md. No disorder samples."""
from fractions import Fraction as F


def check():
    lam, a, theta = F(1, 5), F(1, 250), F(1, 1250)
    cost = a * a / (2 * lam * lam)
    assert 4 * cost == theta and cost / 16 < F(1, 2)
    # Squared row bound, then the bound on each shell column.
    assert (4 * theta / a) ** 2 * F(5, 4) < F(9, 10) ** 2
    assert 3 * theta < 1 and (20 * 2) ** 2 * 3 < 100**2
    assert 2 * 8 * 100**2 / a**2 == 10**10
    neighbor = F(1, 2)
    sigma_sq = lam**2 / (1 + 4 * neighbor**2)
    assert 4 / neighbor == 8
    assert sigma_sq == lam**2 - sigma_sq == F(1, 50)
    assert 1 / (2 * sigma_sq) == 25
    # The commutator test costs two times the height 8/r.
    assert 2 * 8 == 16
    # d*xi*n/(8W) for the band half-width pays for 2W/t.
    assert F(2, 8) == F(1, 4) and F(1, 2) + 2 * F(1, 4) == 1
    # 25(a^2+b^2) - a^2 - (b+4a)^2 = 8a^2 - 8ab + 24b^2.
    assert 25 - 1 - 4**2 == 8 and 25 - 1 == 24
    assert 8 * 24 - 4**2 > 0


if __name__ == "__main__":
    check()
    print("Pointwise escape, Gaussian shift, width and penalised column checks passed.")
