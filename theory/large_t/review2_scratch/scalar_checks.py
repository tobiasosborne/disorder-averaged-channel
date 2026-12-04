"""Recompute the Gaussian thresholds and verify the rounded spatial allowances."""
from fractions import Fraction as F
from math import exp, factorial, log, pi, sqrt
from scipy.optimize import brentq
from scipy.special import digamma, gammaln, ndtr


def optimum(mu):
    def log_moment(s):
        return log(mu) - s * log(2) / 2 + gammaln((1 - s) / 2) - log(pi) / 2

    def derivative_sign(s):
        return -s * (log(2) + digamma((1 - s) / 2)) / 2 - log_moment(s)

    s = brentq(derivative_sign, 0, .999)
    return s, exp(log_moment(s) / s), exp(log_moment(2 / 3) * 1.5)


def exp_lower(x):
    return sum(x**n / factorial(n) for n in range(129))


def central_error_squared(radius, width):
    return ((width * F(123, 100))**2 * F(131378, 10**6) * 2 * 4 * 205
            * F(100, 143)**radius * (8 * radius + 4) * F(24927, 10000) * 17)


for mu in (2.693851, 1 + sqrt(2)):
    print("mu, optimal s, optimal ratio, ratio at s=2/3", mu, *optimum(mu))

tail9 = F(6, 10**17)
assert 4 / exp_lower((9 - F(4, 21))**2 / 2) < tail9
assert central_error_squared(224, 18) < (F(4, 10**13) - tail9)**2
print("radius 224 rounded remainder", sqrt(central_error_squared(224, 18)) + tail9)
assert 2 / exp_lower((5 - F(4, 21))**2 / 2) < F(19, 10**6)
assert central_error_squared(96, 10) < F(1143, 10**6)**2
print("radius 96 central error bound", sqrt(central_error_squared(96, 10)))

h = F(1000, 2309)
a, b = map(float, [5 + 16 * h, 6 + 16 * h])
normal_pdf = lambda x: exp(-x**2 / 2) / sqrt(2 * pi)
mass = .75 * (ndtr(-a) - ndtr(-b))
mass_lower = .75 * (a / (1 + a*a) * normal_pdf(a) - normal_pdf(b) / b)
q = 4 / (.96 * 12**.75)
q_upper = F(646254, 10**6)
assert q_upper**4 * F(96, 100)**4 * 12**3 > 4**4
assert (1 + 8*h) * F(2, 5) * q_upper**178 / (1 - q_upper) < F(31, 2 * 10**34)
assert F(31, 10**34)**2 / (4 * 355**2) > F(18, 10**72)
print("Q, mass, Mills lower bound", q, mass, mass_lower)
print("band spatial tail, return lower bound", float(1 + 8*h) / sqrt(2*pi) * q**178 / (1-q),
      mass**2 / (4 * 355**2))
