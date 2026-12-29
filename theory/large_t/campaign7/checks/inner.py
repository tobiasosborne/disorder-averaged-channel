"""Small exact comparisons for notes/inner.md using REVIEW58 A4 as input."""
from fractions import Fraction as F
from math import comb, factorial, isqrt

from sympy import Poly, Rational, expand, symbols

k, eps, w = F(".0078"), F(".032"), F(".00005")
a, b, t = F(".149"), F(".575"), F(".09")
a1, g0, gap = F(".16241"), F(".00075"), F(".00625")
theta = k - 3*w/2


def exp_lower(x, n):
    return sum(x**j / factorial(j) for j in range(n+1))


def basic():
    assert F("2.73205")**2 - 2*F("2.73205") < 2
    assert (F("2.73206")-1)**2 > 3
    assert F(".63397") == (4-F("2.73206"))/2
    assert F(".633975")**2 < F(".402")
    assert a*(1+t) == a1 and 2*F("2.73206")*a1 < 1
    assert eps + F("2.73206")*(k+k**2/(2*(1-k))) < F(".0534")
    assert F(".63397")**2 - (1+t)*(b*b+F(".0534")**2/t) > g0+gap
    assert F(".399")**3 * F(".2")**2 * F("2.49")**3 / (
        F(23, 8) * exp_lower(F(23, 8)**2/2, 16)**3) < F(".00386")**3
    assert F(".00386") * F(".02614") < F(".000101")


def diagonal():
    r, x, c, d = symbols("r x c d")
    # Polynomial product divided by r and its logarithmic derivative.
    prod = expand(((r+c*d)**3-6*c**2*(r+c*d)-(4-r)*c**3)
                  - c**3 * (d**3-6*d-4))
    den = r**2+3*d*c*r+(3*d**2-6)*c**2+c**3
    assert expand(prod-r*den) == 0
    assert expand(den.diff(c) - (3*d*r+2*(3*d**2-6)*c+3*c*c)) == 0
    lo, hi = Rational("2.73205"), Rational("2.73206")
    v, z = 3*lo**2-6, 3*hi**2-6
    A, B = Rational(a1), Rational(g0)
    Y = (v*B**2+B**3 + (3*lo*B-2*z*A*B-3*A*B**2)*r
         + (1-3*hi*A+v*A**2+3*B*A**2)*r**2-A**3*r**3)
    X = (Rational(".402")-B+A*r)*(Rational(2, 3)*z*B+B**2
        + (hi-Rational(2, 3)*v*A-2*B*A)*r + A**2*r**2)
    P = (4+(Rational("1.55")+Rational(".225")*r)*(r+Rational(".01")))*Y
    P -= (r+Rational(".01"))*X
    for expr, deg in ((Y, 3), (P, 5)):
        poly = Poly(expr, r)
        for l, h in ((0, 1), (1, 4), (4, 8)):
            q = Poly(sum(poly.nth(i)*(l+h*x)**i*(1+x)**(deg-i)
                         for i in range(deg+1)), x)
            assert all(y > 0 for y in q.all_coeffs())
    ratio = 16/F("4.01")**2
    assert 1/(1-ratio) < exp_lower(F("5.31"), 20)
    sub = sum((F(1, 3*i)-F(comb(2*i, i)**2, 16**i))*ratio**i for i in range(1, 21))
    assert (1+F("5.31")/3-sub) / F("4.01") < F(".650")
    assert 4*F(".650")+F("1.55")+4*F(".225") == F("5.05")


def reserve():
    # The percentage list for levels 18/8 through 22/8.
    mass = [4, 4, 3, 3, 11]
    bounds = [F(x) for x in ("1", ".405", ".327", ".290", ".267")]
    for j in range(1, 5):
        def height(i):
            y = gap/(gap+(1+t)*F(j, 4)*(b**2-F(i, 40)**2))
            top = F(isqrt(y.numerator*10**12//y.denominator)+1, 10**6)
            assert (top-F(1, 10**6))**2 <= y <= top**2
            return top

        def line(u):
            return height(0)+(height(18)-height(0))*u/F(18, 8)**2
        excess = F(0)
        cost = line(3)
        for i, p in zip(range(19, 24), mass):
            excess = max(excess, height(i)-line(F(i, 8)**2))
            cost += F(p, 100)*excess
        assert cost < bounds[j]

    probabilities = [F(0)]*5
    for pattern in range(256):
        flags = [bool(pattern & (1 << i)) for i in range(8)]
        free = sum(not(flags[2*i-1] or flags[2*i] or flags[2*i+1]) for i in range(4))
        high = sum(flags)
        probabilities[free] += F(".08")**high * F(".92")**(8-high)
    assert sum(probabilities) == 1
    loss = 1-F(".92")**4 * sum(x*(1-y) for x, y in zip(probabilities, bounds))
    assert loss < F(".503")
    assert loss + 61*theta**2/4 < F(".505")
    assert F("5.05") * F(".505")**2 / gap * (1+2/theta)**4 < 9810**3
    assert 9810 / (1-9810*F(".000101")) < 1200000


if __name__ == "__main__":
    basic()
    diagonal()
    reserve()
    print("Inner strip, fibre trace, unused shares and conditional moment bounds passed.")
