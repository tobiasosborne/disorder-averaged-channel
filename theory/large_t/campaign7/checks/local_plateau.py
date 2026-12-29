"""Exact comparisons in notes/local-plateau.md. No sampling."""
from fractions import Fraction as F


def comparison():
    b = F(8, 5)
    assert 80 < b**10 and b*32 < 128
    assert 136 + 10*7 <= 2*(128-1)
    assert F(20, 128) < 2     # derivative with log(2) >= 1/2
    assert 4**2 + 1 == 17
    assert 17 * 81 * 50 * F(22, 7) < 2**18
    assert 18 + 3*136 - 800 == -374
    assert 132 - 128 == 4 and 16 > 2*2
    assert -372 + 3*128 - 132 == -120
    assert F(80*80, 79) < 2**14
    assert 81 * F(22, 7) * 2 * 2048**2 < 2**31
    assert 2*2**31 < 2**(128*20 - 120)
    assert 3 * F(1, 2**120) < F(1, 2**110)
    assert 11 - 2 == 22 - 13 == 9
    assert 2 + 2 * 16 * 32 < 2**11
    assert 1 - b/2 == F(1, 5)
    assert 24*(1-b/2) - b/2 - b == F(12, 5)
    assert 24*11 == 264 < 128*F(12, 5)
    assert 80 - 24*3 == 8
    assert F(80, 79) < 2
    assert 2**11 * 2048 < 2**(128*61)
    assert 3 * F(1, 2**110) < F(1, 10**16)
    assert F(4, 3) * 3**2 == 12


def geometry(R):
    ell = (R-1).bit_length()
    N = 2**136 * ell**10 * R
    assert 2**(ell-1) < R <= 2**ell and N <= R**3
    L, a, total = 2**132 * R, F(128), 0
    while a < 32*ell:
        assert L % 8 == 0 and L//8 > R
        L *= 80
        total += L
        a *= F(8, 5)
    assert total < 2*L and L <= N//16
    assert 3*N <= 4*N-total and N+4*L < 3*N
    assert 32*ell <= a < F(8, 5)*32*ell
    assert F(5*(8*N-1), 100*N) < 1
    assert R//3 >= F(R, 4)


if __name__ == "__main__":
    comparison()
    for ell in (128, 129, 199, 512, 2048):
        for offset in (0, 1, 137):
            geometry(2**ell + offset)
    print("Inverse-square test, height descent, annuli and logarithmic costs passed.")
