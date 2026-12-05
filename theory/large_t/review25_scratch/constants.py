"""Exact integers/rationals plus independent interval threshold postprocessing."""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from mpmath import iv

iv.dps = 85
I = iv.mpf

def gamma_reciprocal_integer(m):
    # Taylor integration on [0,64], one-sided remainder, analytic tail.
    a = I(1) / m
    cutoff, degree = 64, 320
    polynomial = sum(
        Fraction((-cutoff)**j, factorial(j) * (m*j + 1))
        for j in range(degree + 1)
    )
    next_term = Fraction(cutoff**(degree + 1), factorial(degree + 1) * (m*(degree + 1) + 1))
    scale = m * I(cutoff)**a
    main = scale * I(polynomial.numerator) / polynomial.denominator
    error = scale * I(next_term.numerator) / next_term.denominator
    tail = I(cutoff)**(a - 1) * iv.exp(-cutoff)
    return main - I([0, error.b]) + I([0, tail.b])

def bounds(m, mu, transfer, ratio):
    s = 1 - I(1)/m
    moment = 2**(-s/2) * gamma_reciprocal_integer(2*m) / iv.sqrt(iv.pi)
    open_threshold = (I(mu)*I(transfer)*moment)**(1/s)
    nu = (open_threshold/I(ratio))**s
    return open_threshold, nu

iv.dps = 85
cubic, nu = bounds(9, '4.7114', '.5420', '26.644219')
assert cubic > I('26.64421833921420313294665')
assert cubic < I('26.64421833921420313294672')
assert nu < I('.999999978')
_, nu2 = bounds(13, '2.683139', '.333664', '11.249903')
assert nu2 < I('.999999945852')
_, prev_grid = bounds(13, '2.683139', '.333664', '11.249902')
assert prev_grid > 1
print("cubic row", cubic)
print("cubic closed endpoint nu", nu)
print("planar REPORT14 endpoints nu", nu2, prev_grid)
a_local = 120 * 48**12
assert 64*(a_local+10) == 1148830794993313807073920
print("A_0, rate denominator:", a_local, 64*(a_local+10))
print("first five excursion volumes:", [
    Fraction(sum((-1)**j*comb(d,j)*(d-2*j)**(d-1) for j in range(d//2+1)), factorial(d))
    for d in range(1,6)
])
rows = Path(__file__).with_name("walks.out").read_text().splitlines()
c14 = int(rows[14].split()[-1])
print("finite-count growth bound at depth 14", I(c14)**(I(1)/14))
