"""Exact scalar checks for REPORT22. No lattice sampling."""
from fractions import Fraction as Q
from math import factorial


def exp_bounds(x):
    """Bound exp(x) for a nonnegative rational x using a geometric tail."""
    n = 120
    assert 0 <= x < n + 2
    partial = sum(x**k / factorial(k) for k in range(n + 1))
    first = x ** (n + 1) / factorial(n + 1)
    return partial, partial + first / (1 - x / (n + 2))


def log_bracket(value, lo, hi):
    assert exp_bounds(lo)[1] < value < exp_bounds(hi)[0]


# Threshold logarithms and the large-box length.
log_bracket(10**7, Q(161, 10), Q(162, 10))
log_bracket(1024, Q(69, 10), Q(70, 10))
assert 10**7 > 35100 * Q(162, 10)**2
assert Q(42, 1024) < Q(411, 10000)
assert 6 * Q(694, 100) < 1024 * Q(41, 1000)
log_bracket(1024, Q(690, 100), Q(694, 100))
assert (Q(162, 10) + 3) / 1024 < Q(20, 1000)
assert Q(41 + 20, 1000) < Q(1, 16)

# Bound the shear for the central energy and the compact disorder interval.
assert exp_bounds(Q(10))[0] > 16384
assert exp_bounds(Q(8))[0] > 1440
assert exp_bounds(Q(20))[0] > 40 * (10**7 + 1)
assert Q(1 + 3 * 10 + 2 * 8, 1024) < Q(3, 8)
assert Q(1 + 3 * 10 + 20, 1024) < Q(3, 8)

# Savings on a free pair and the outer-box exponent.
assert 1 - (1 - 1 / exp_bounds(Q(1, 2))[0]) * Q(95, 100) < Q(3, 4)
assert exp_bounds(Q(286, 1000))[1] < Q(4, 3)
assert 6 - Q(350, 8) < -25

# Abel constants at both lower thresholds.
assert Q(647, 32) + Q(201, 100) < Q(35, 10) * Q(69, 10)
log_bracket(128, Q(48, 10), Q(486, 100))
assert (8 * Q(486, 100) / 128) < Q(304, 1000)
assert (Q(647)**2 / 128**3) < Q(45, 100)**2
assert 1 / (1 - Q(304, 1000)) < exp_bounds(Q(37, 100))[0]

print("All exact rational checks passed.")
