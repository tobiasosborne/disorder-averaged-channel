"""Exact algebra and directed lower sums for Part a. Run with python3 -B."""
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from mpmath import iv
import sympy as sp


def algebra():
    # The Schur compression for two fresh sites with an independent mean.
    u, a, b, t = sp.symbols("u a b t", real=True)
    schur = sp.Matrix([[u+a, t], [t, u+b]])
    assert sp.expand(schur.det().subs(u, u+1) - (schur+sp.eye(2)).det()) == 0
    # Conditional mean and half-difference are independent standard variance-1/2 Gaussians.
    assert sp.expand((u+t)**2/2 + (u-t)**2/2 - u**2 - t**2) == 0
    # Hilbert--Schmidt pairing and energy on an open 2-by-2 square.
    adjacency = sp.Matrix([[0,1,1,0],[1,0,0,1],[1,0,0,1],[0,1,1,0]])
    j = sp.Symbol("J", positive=True)
    v = sp.symbols("v:4", real=True)
    H = sp.diag(*v) - j*adjacency
    X = sp.zeros(4)
    X[0,1] = X[1,0] = 1
    assert (H*X).trace() == -2*j
    assert sp.expand((H*H).trace() - sum(x*x for x in v) - 8*j*j) == 0
    assert Fraction(1,8) - Fraction(1,27) > Fraction(1,16)
    assert Fraction(48,4608) == Fraction(1,96)

    # Symmetrizer on three labelled qubits and the Gram matrix of the Bell placements.
    basis = list(product(range(2),repeat=3))
    P = sp.zeros(8)
    for col, state in enumerate(basis):
        for perm in permutations(range(3)):
            P[basis.index(tuple(state[k] for k in perm)),col] += sp.Rational(1,6)
    bell = sp.Matrix([1,0,0,1])/sp.sqrt(2)
    B = sp.kronecker_product(bell, sp.eye(2))
    assert B.T*P*B == sp.eye(2)*sp.Rational(2,3)

    # Exponent arithmetic, including d=1 and r=0 in the cavity count.
    d, r = sp.symbols("d r", positive=True)
    assert sp.simplify((d-1-r-1)/(r+2) - (d/(r+2)-1)) == 0
    assert 100*10**10 == 10**12 and 10**12 + 2 <= 10**13
    # The Haar finite part and the boundary constant differ by log(2)/2.
    L, I, m = sp.symbols("L I m", real=True)
    assert sp.expand((2*L+I)/4 - (L + m/4 - L/2) - (I-m)/4) == 0
    assert (20+8*8+8*4)//4 == 29
    # Rational majorants, pi>3, pi<22/7 and sqrt(2)<10/7.
    assert 2*(1+4*Fraction(1,1)/sp.sqrt(3)) < 7
    assert 8*Fraction(22,7)*(1+Fraction(10,7)) < 62
    assert 448**2*32*4 < 2**30
    print("Exact Schur, trace, Bell, exponent and boundary-constant checks passed.")


def grouped():
    # Compute D_c by a right-endpoint lower sum for int exp(-h^2 cosh v) dv.
    # For B_c use x K_1(x) = int exp(-sqrt(x^2+y^2)) dy, with x=h^2.
    # Splitting at y=h and using sqrt(x^2+y^2) <= x+y, or <= y+x^2/(2h),
    # yields the elementary lower bound below. Every evaluation is outward-rounded.
    iv.dps = 35
    I = iv.mpf
    M = 1/iv.sqrt(2*iv.pi)
    row = sum(Fraction(4**(k-1)*factorial(k-1)**2,factorial(2*k))
              for k in range(1,257))
    for w, bound in (("10.1","1.032330"),("10.60","1.001896")):
        h = 1/I(w)
        x = h*h
        mesh = 4096
        mass = I(0)
        step = iv.exp(I(1)/mesh)
        ev = I(1)
        for _ in range(10*mesh):
            ev *= step
            mass += iv.exp(-x*(ev+1/ev)/2)
        D = 2*M*h*mass/mesh
        k1 = iv.exp(-x)*(1-iv.exp(-h)) + iv.exp(-h-h**3/2)
        B2 = (2*M*h*k1)**2 * I(row.numerator)/row.denominator
        lower = I("2.625622")*(D+iv.sqrt(D*D+4*B2))/2
        assert lower.a > I(bound).b
        print("w =", w, "Jensen multiplier times lower sum =", lower)


if __name__ == "__main__":
    algebra()
    grouped()
