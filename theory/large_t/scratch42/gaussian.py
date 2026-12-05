"""Directed Gamma integral, using exact rational integration of a Taylor polynomial."""
from fractions import Fraction
from mpmath import iv


def gamma_small(z):
    """Enclose Gamma(z) for rational 0 < z <= 1."""
    assert isinstance(z, Fraction) and 0 < z <= 1
    cutoff, degree = 48, 256
    current = Fraction(1)
    total = current / z
    for j in range(1, degree + 1):
        current *= Fraction(-cutoff, j)
        total += current / (z + j)
    next_term = abs(current) * Fraction(cutoff, degree + 1) / (z + degree + 1)
    iq = lambda value: iv.mpf(value.numerator) / value.denominator
    radius = iv.mpf(cutoff) ** iq(z)
    polynomial = radius * iq(total)
    error = radius * iq(next_term)
    tail = radius / cutoff * iv.exp(-cutoff)
    return iv.mpf([(polynomial - error).a, (polynomial + tail).b])
