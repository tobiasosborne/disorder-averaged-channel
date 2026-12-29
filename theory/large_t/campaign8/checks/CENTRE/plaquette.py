"""Exact four-vertex cofactor and Gaussian moment checks for CENTRE §7."""
from functools import lru_cache
from math import prod
from sympy import I, Matrix, Poly, Rational, binomial, conjugate, expand, sqrt, symbols


a, b, c, d, dp = symbols("a b c d dp", real=True)
omega = (-1 + I*sqrt(3))/2
one = Matrix([1, 1, 0])
M = Matrix([[a-I, 0, -omega], [0, b-I, -1],
            [-conjugate(omega), -1, c-I]])
F = Matrix.diag(1, -1, 0)
D = (a-I)*(b-I)*(c-I) - (a-I) - (b-I)
assert expand(M.det()-D) == 0
L = Matrix([[d, -1, -1, 0], [-1, a-I, 0, -omega],
            [-1, 0, b-I, -1], [0, -conjugate(omega), -1, c-I]])
Q = d*D - (c-I)*(a+b-2*I) + 3
assert expand(L.det()-Q) == 0
symmetric = (b-a)*((a+b)*(c*c+1)-3*c)
skew = sqrt(3)*(a+b+2*c)
h = M.adjugate()*one
k = M.adjugate().H*one
assert expand((h.H*F*h)[0] - symmetric + skew) == 0
assert expand((k.H*F*k)[0] - symmetric - skew) == 0
assert expand((M.H*one).norm()**2 - (3+a*a+b*b)) == 0
assert expand(D*conjugate(D) - ((1+a*a)*(1+b*b)*c*c -
    2*(a+b)*(1+a*b)*c + 4*(a+b)**2 + (3-a*b)**2)) == 0


E, z = symbols("E z", real=True)


@lru_cache(maxsize=None)
def moment(k):
    return sum(binomial(k, j)*(-E)**(k-j)*z**(j//2)*prod(range(1, j, 2))
               for j in range(0, k+1, 2))


def average(expr):
    return expand(sum(coef*prod(moment(k) for k in powers)
                      for powers, coef in Poly(expr, a, b, c, d, dp).terms()))


def upper(expr):
    terms = Poly(expand(expr), E, z).terms()
    assert all(i % 2 == 0 for (i, _), _ in terms)
    return sum(max(0, v)*Rational(1, 10)**i*Rational(1, 16)**j
               for (i, j), v in terms)


weight = (d-dp)**2 * skew**2
mass = average(weight)
cost = average(weight * expand(Q*conjugate(Q)))
loss = average((d-dp)**2 * symmetric**2 * (1+(a*a+b*b)/3)**2)
assert mass == 36*z**2 + 96*E**2*z
base = cost.subs(E, 0)
bounds = (upper(base/z**2), upper((cost-base)/(E**2*z)), upper(loss/z**2))
print("Polynomial upper bounds", *bounds)
assert bounds[0] < 956 and bounds[1] < 2427 and bounds[2] < Rational(7, 2)
assert 2*Rational(36, 27**2) - Rational(7, 256) > Rational(7, 100)

point = {E: 0, z: Rational(1, 25)}
print("Gaussian moments", *(p.subs(point) for p in (mass, cost, loss)))
lower = (2*mass**3 / cost**2 - 2*loss/256).subs(point)
print("Lower bound", lower)
assert lower > Rational(14, 100000)
