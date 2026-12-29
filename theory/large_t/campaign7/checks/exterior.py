"""Rational comparisons for notes/exterior.md. Uses the A4 percentages as inputs."""
from fractions import Fraction as F
from math import comb, factorial, isqrt, prod


def exponential(x, n):
    return sum(x**j / factorial(j) for j in range(n + 1))


def clean():
    lo, hi = F("2.73205"), F("2.73206")
    assert (lo-1)**2 < 3 < (hi-1)**2
    k = F(".15")
    g = 1 + k**2 / 2 + k**4 / 24 + 2*k**6 / 720
    assert g < F("1.01128")
    assert F("3.24") - F(".46") - g*hi > F(".0171")
    assert F(".045") * (3 * hi**2 - 6) < 1
    assert F(".002") / g > F(".00197")
    u = F(".04451")
    assert F(".045") / (1 + k**2/2) < u
    x, y = lo + F(".00197"), hi + F(".00197")
    assert (x - 8*u)**2 > 2
    assert 3*y*y - 6 < F("16.43") and 6*x*u-24*u*u > F(".68")
    assert F(".00197") * (3*lo**2-6) > F(".0322")
    assert 1-u*(3*y*y-6) > F(".268") and 3*x*u*u-8*u**3 > F(".0155")
    A, B, a, b = map(F, ("62.6", "105.5", ".12", "17.2"))
    n, m, s, t, u = map(F, ("16.43", ".68", ".0322", ".268", ".0155"))
    v, z = A*b-B*a, A-B
    poly = (s*v-n*a*b, t*v+s*z-n*(a+b)+m*a*b,
            u*v+t*z-n+m*(a+b), u*z+m)
    assert all(c > F(low) for c, low in zip(poly, (".35", ".62", ".34", ".015")))
    assert 1/(1-16/(4+a)**2) < exponential(F("2.86"), 12)
    assert (A*(1+F("2.86")/3)/(4+a) - B/(4+b)) / (3*F("1.011")) < F("8.2")
    theta = k - F(3, 2) * F(".0002")
    H = 1 + 2/(exponential(theta, 4)-1)
    assert F("8.2")*H**4 / (4*F(".0151")) < F("163.4")**3


def gaussian():
    s, h, m = F(2, 3), F(".392"), F(".904")
    assert (s/exponential(F(1), 16))**2 < h**3
    assert (factorial(100)/prod(i+s for i in range(1, 101)))**3 * 101**2 < m**3
    assert F(5, 9) + m/(12*h) < F(3, 4)

    def slope(a):
        return F(14, 5)-a-1/(3*a)-3/(2*a**3)

    x, y, z = F("2.583"), F("2.585"), F("2.3")
    assert 1/(3*z*z) + 9/(2*z**4) < 1 and slope(x) > 0 > slope(y)
    q = 3*(3/(4*x**2) - (y-F(14, 5))**2/2)
    assert 0 < q < 1
    assert 27*(2*h)**2*m/x * (exponential(q, 16) + 2*q**17/factorial(17)) < F("1.966")**3
    assert F(1, 25) * (F(".399")*F("1.966")/
                        exponential(14*F(".46")-F(98, 25), 16))**3 < F(".02159")**3


def absorption():
    c, a, k, delta = map(F, (".46", ".045", ".15", ".0151"))
    p = [100, 93, 89, 85, 80, 76, 71, 66, 61, 55, 50, 45, 39, 34, 29, 25, 21, 17, 14, 11, 8]
    weights = [(F(i, 40), F(p[i-4]-p[i-3], 100)) for i in range(4, 24)]
    # Only the positive part of c-v is used, so 1 represents the tail bin.
    weights.append((F(1), F(8, 100)))
    assert sum(w for _, w in weights) == 1
    prob = sum(w for v, w in weights if v > c)
    assert prob == F(1, 4)

    def beta(j):
        return sum(w/exponential(14*a*u/(j*a+u), 6)
                   for v, w in weights for u in [max(0, c-v)*F(3, 4)])

    tilt = sum(comb(3, i)*prob**i*(1-prob)**(3-i)*beta(1+i)**4 for i in range(4))
    assert tilt < F(".3581")
    damping = 0
    for v, w in weights:
        r = delta/(delta + max(F(0), c-v)/4)
        top = F(isqrt(10**12 * r.numerator // r.denominator) + 1, 10**6)
        assert (top-F(1, 10**6))**2 <= r < top**2
        damping += w*top
    assert damping <= F(".65754")
    assert F(".65754") + (1-F(".65754")) * 13 * k**2 / 4 < F(".683")
    assert (F("163.4") * F(".02159") * F(".3581"))**3 * F(".683")**2 < F(".98")**3
    assert F("163.4")/F(".02") == 8170


def trial():
    a, b, f = F(".43"), F(".14"), F(".044")
    U = 1 + 4*a*a + 8*b*b + 4*f*f
    V = 1 + 4*a**4 + 8*b**4 + 4*f**4
    K = 8*a + 16*a*b + 8*b*f
    t = F("8.05")
    assert F("3.24")*U > K
    assert 64 < 25*(F("3.24")*U-K)**2/V < t*t
    assert 2*a*a + V-1 < F(".45")*V
    assert 64 / F("1.45") > 44
    assert 2*F(".398")*exponential(F("34.8")-t**2/2, 9)*t/(1+t**2) > F("1.06")
    assert 224 < F(".04")*exponential(F("9.2"), 16)
    assert exponential(F("2.7"), 4) > 10


if __name__ == "__main__":
    clean()
    gaussian()
    absorption()
    trial()
    print("Cubic diagonal, Gaussian overflow, retained diagonal and launch bound passed.")
