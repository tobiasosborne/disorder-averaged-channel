"""Rational checks for notes/second-moment.md, including the independent annuli."""
from fractions import Fraction as F


def comparisons():
    assert 5*65 < 4096
    assert 17 * 81**2 * 2048 * F(22, 7) < 2**30
    assert 30 - 1200 + 2*168 == -834
    assert -834 + 3*160 + 2 == -352
    assert -834 + 4*10 + 2 == -792
    assert 2**(168-160) == 256
    assert 3 * 1024 < 2**(168-3)
    eps = F(1, 2**120)
    assert 3 * F(1, 2**352) < eps**2
    assert 3 * eps < F(1, 2**(2*59))
    assert 8*59 == 472 and (68 * 1024 + 1)**2 < 2**34
    assert 3 * (F(1, 2**438) + F(1, 2**792)) < eps**2
    annuli = [(8*k+1, 8*k+23) for k in range(1, 30, 4)]
    assert len(annuli) == 8 and annuli[0] == (9, 31)
    assert all(a[1] < b[0] for a, b in zip(annuli, annuli[1:]))
    assert annuli[-1][1] < 8*32
    assert 65 < 2**7 and 1024-30*33 == 34
    ratio = F(8, 5)
    assert 1 - ratio/2 == F(1, 5)
    assert 30*(1-ratio/2) - ratio/2 - ratio == F(18, 5)
    assert 18*30 == 540 < 160*F(18, 5) == 576
    assert 31*10 < 576*(ratio-1)
    for j in (1, 2, 3, 7, 25):
        M = 1024**(j-1)
        assert 1024**(2*j+2) == 1024**4 * M**2
        assert 540 + 310*(j-1) < 576*ratio**(j-1)
    assert F(324, 2**42) + eps < F(1, 10**8)
    assert 53-80 == -27 < -10


def ladder(ell):
    # Test r = 2**ell and the literal stopping inequality in (1).
    j, a = 0, F(160)
    while a < 80 + 2*(168 + 10*j + ell):
        a *= F(8, 5)
        j += 1
    assert a == 160 * F(8, 5)**j
    assert a >= 80 + 2*(168 + 10*j + ell)
    assert a * F(5, 8) < 80 + 2*(168 + 10*(j-1) + ell)
    assert 168 + 10*j + ell > 20


if __name__ == "__main__":
    comparisons()
    for ell in (0, 1, 5, 64, 128, 256, 4096, 10**6):
        ladder(ell)
    print("Second moment, disjoint annuli, probability induction and stopping rule passed.")
