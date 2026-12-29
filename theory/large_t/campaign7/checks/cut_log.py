"""Exact scalar, commutator and grid checks for cut-log.md and fermi-descent.md."""
from fractions import Fraction as F

import sympy as sp


def contour():
    # log(2) <= 1, pi < 22/7 and e < 3 suffice here.
    assert 1+8*2 <= 20
    assert 250*2**28 < 2**36
    assert 2*F(22, 7)**2 + 8 < 32
    assert 2**39 - 2**36 > 50 and 7*128 >= 50
    assert 6*F(22, 7)+24 < 2**10
    assert 4*2*512 == 4096 == 2**14//4
    assert 256//2 == 128 and 2*32 <= 128
    assert 2*(1+16)+4 < 64 and 1+16+16 < 64
    assert 2+2*24 < 64 and 2*64+64 < 2**8
    assert 24-16 == 8
    assert 2**8+1+6 < 2**12
    assert 625*2**12 < 2**(8*100)
    assert 27*65+2 <= 2**12


def identities():
    # D = tanh x. Check d^k f/dx^k and d^k g/dx^k after e^x=y.
    y = sp.symbols("y", positive=True)
    f = y/(1+y*y)
    g = 1/(1+y*y)
    D = (y*y-1)/(y*y+1)
    def derivative(h):
        return y*sp.diff(h, y)
    assert sp.cancel(derivative(f) + f*D) == 0
    assert sp.cancel(derivative(derivative(f)) - f*(2*D**2-1)) == 0
    assert sp.cancel(derivative(derivative(derivative(f))) - f*(5*D-6*D**3)) == 0
    assert sp.cancel(derivative(g)+2*f**2) == 0
    assert sp.cancel(derivative(derivative(derivative(g))) +
                     4*(derivative(f)**2+f*derivative(derivative(f)))) == 0
    assert max(2*(2+22), 2*(2+8)) < 6*16
    assert 33*2**12+6 < 2**50


def scales():
    # The proof of the real-variable comparisons uses monotone ratios x/2**x.
    assert 64*40 <= 2**40
    assert 64**2*F(40,2**40) < (F(1,128)-F(2,2**40))**2
    assert 100+4*41 <= 512*40 and 512>4
    assert F(24*45,4096*40)+F(49,512*40) < 1
    assert F(24*45,512*40)+F(45,2**40) < F(1,16)
    assert 4+2*F(2**40-1,128)+F(2**40,16) < F(2**40-1,5)
    assert F(2,128)+F(1,16)<F(1,5)
    assert 16*32 < 2**(2*100)
    assert 3+F(1,4*128) < 4 and 4+F(6,5)+1 < 8
    assert (18*32+1)**2+1 < 2**(4*100)
    assert 15*2**11*32 <= 2**20
    assert F(3,8)*100 > 20+16 and F(3,8)*4 > 1
    assert 2*4 < 16
    assert F(3,5)*(2**40-1)>63
    assert F(1,2**400)+F(324,2**42)<F(1,10**8)
    assert 512*2**40 == 2**49


if __name__ == "__main__":
    contour()
    identities()
    scales()
    print("Radial shift cost, logarithm contour, scalar derivatives and descent passed.")
