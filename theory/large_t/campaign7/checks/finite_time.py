"""Exact scalar and geometric checks for notes/finite-time.md."""
from fractions import Fraction as F


def comparisons():
    gamma = F(7, 4)
    assert 192**2 < gamma**19
    assert 98 + 18*13 < 4105 and 18*2 < 4105  # log(2) >= 1/2
    assert 2*4104 + 90 == 8298 and 2*F(19, 2)+2 == 21
    assert 2**(8304-8298) == 64
    assert 64*4105 >= 25006 and 64 > 2
    assert 2*(1+3)**2 == 32 and 33 < 2**6
    assert 21**2*2048*F(22, 7) < 2**30
    assert 30-25000+2*4104 == -16762
    assert -16762+2+3*4096 == -4472
    assert 2**(4104-4096) == 256
    assert 192 < 2**8 and 2+16-28 == -10 and 2-16762+16+28 == -16716
    assert 1*8+23 < 4*8+1 and 4*8+23 < 7*8
    assert F(5*15, 4096) < F(1, 4) and F(7, 2*16) < F(1, 2)
    assert 1-F(7, 8)*4472 < -120
    assert (18*192+1)**2 < 2**24
    assert 26-116*gamma == -177 and -4*gamma == -7
    assert 1-176*F(7, 8) < -120 and -7*F(7, 8) < -4
    assert 192-8*23 == 8 and 15 < 2**7
    assert 1-gamma/2 == F(1, 8)
    assert 23*F(1, 8)-3*gamma/2 == F(1, 4)
    assert 18*23 == 414 < 4096//4
    assert 14*24 == 336 < 1024*(gamma-1)
    assert 97**2 < 2**14 and 11+54-90 == -25
    assert 2**14*(F(1, 2**96)+F(324, 2**54)) < F(1, 10**8)
    assert 9 < 2**(25-21) and 21*4105 > 10+3*4105
    assert 16+5+1 < 3*16
    assert 4*F(1, 15) < F(1, 2)  # exp(1/16) <= 16/15
    assert 21*13+88 <= 2*4105 and 21*2 < 2*4105
    assert 3+8*4105-2**18*4105 < -12502-4105
    assert F(1, 2**2)+F(1, 2) < 1 and 48-1 > 32


def check_radius(r):
    # Compare stopping inequalities by rational powers for modest radii.
    L = 2**4104*r
    ell = (2*L-1).bit_length()
    j, a = 0, F(4096)
    while 2**a.numerator < (2**90*L*ell**2)**a.denominator:
        j += 1
        L *= 192
        a *= F(7, 4)
    assert j >= 1
    assert ell**2 <= 2**(24+4*j)
    assert 2**90*L**2*ell**2 <= 2**8298*r**2*ell**21
    assert 16*ell*L <= 2**(3*ell)


if __name__ == "__main__":
    comparisons()
    for r in (1, 3, 5, 2**10-1, 2**10, 2**12+1, 2**2900, 2**5200):
        check_radius(r)
    print("Finite time, stopping rule, probability, box cutoffs and counting passed.")
