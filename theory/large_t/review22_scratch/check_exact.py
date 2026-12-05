"""Rational endpoint and spectral-kernel checks for REVIEW22. No sampling."""
from fractions import Fraction as Q
from math import factorial


def exp_enclosure(x):
    terms = [x**j / factorial(j) for j in range(81)]
    partial = sum(terms)
    assert 0 <= x < 82
    return partial, partial + terms[-1] * x / (81 * (1 - x / 82))


def check_log(x, lo, hi):
    assert exp_enclosure(lo)[1] < x < exp_enclosure(hi)[0]


log128 = Q(486, 100)
log1024 = Q(694, 100)
log10m = Q(162, 10)
check_log(128, Q(48, 10), log128)
check_log(1024, Q(69, 10), log1024)
check_log(10**7, Q(161, 10), log10m)
check_log(4096, Q(83, 10), Q(84, 10))
check_log(Q(237, 20), Q(24, 10), Q(25, 10))
e_hi = exp_enclosure(Q(1))[1]

# Use 0.398 < M < 0.4, from 25/8 < pi < 22/7.
assert Q(398, 1000)**2 * 2 * Q(22, 7) < 1
assert Q(2, 5)**2 * 2 * Q(25, 8) == 1
assert 2 * e_hi / Q(398, 1000) < 14
assert 16 * exp_enclosure(Q(1, 1024))[1] < 1024
assert 4 * exp_enclosure(Q(1, 1024))[1] / Q(398, 1000) < 20

# Bounds for (5) after replacing exponents by -ell/100.
assert 16 + Q(27, 10) < 20
assert exp_enclosure(Q(27, 10))[0] > 14
assert Q(40, 1024) + Q(1, 1000) + Q(1, 100) < Q(1, 16)
assert 20 * log10m + 100 < Q(10**7, 1000)
assert 12**2 * 8 < 1024**10 / 2

# Central and outer log integrals, and compact-interval exceptions.
assert 6 * log1024 < Q(41, 1000) * 1024
assert (log10m + 3) / 1024 < Q(20, 1000)
assert Q(41, 1000) + Q(20, 1000) < Q(1, 16)
assert (Q(1) - Q(2, 10**7)) / (1 + (log10m + 2) / 10**7) > Q(999, 1000)
assert exp_enclosure(4 * (10**7 + log10m + 2) / 10**14)[1] < Q(1001, 1000)
assert Q(999, 1000)**2 / Q(1001, 1000) > Q(95, 100)
assert Q(16) * Q(4, 3)**2 < 32
assert exp_enclosure(Q(286, 1000))[1] < Q(4, 3)
assert 10**7 > 35100 * log10m**2

# Abel shell and the comparison tolerances.
assert 2 * log128 + Q(14, 10) < Q(1, 10) * 128
assert 647**2 < Q(45, 100)**2 * 128**3
assert 16 * Q(2, 5) * 101 < 647
assert 8 * log128 < Q(304, 1000) * 128
assert Q(1, 1) / (1 - Q(304, 1000)) < exp_enclosure(Q(37, 100))[0]
assert 8 / Q(1) / (1 - Q(55, 1000)) < Q(85, 10)
assert 647 / Q(32) + Q(201, 100) < Q(35, 10) * Q(69, 10)
assert 20492 * Q(48, 10) / 128 > 2 * 128 + 4
assert 20492 * Q(69, 10) / 1024 > 1 + Q(27, 10)

# Dirichlet gap uses sin(3z) sin(z) >= 3/(n+1)^2 by chords.
# Check the perturbation inequality after clearing the denominator.
for n in (2, 3, 10, 100):
    k = n + 1
    delta = Q(1, 100 * k**6)
    gap_floor = Q(12, k**2)
    assert 2 * delta / (gap_floor - delta) < Q(1, k**3)
    assert Q(15)**-1 / (1 - Q(4, 15)) == Q(1, 11)
    assert (Q(7, k**3))**4 > Q(1, k**12)

# Spectral-kernel check with arbitrary rational gap and Abel width.
for gap, width in ((Q(1, 23), Q(2, 7)), (Q(4, 5), Q(1, 2))):
    same_phase = Q(1)
    cross_phase = 4 * width**2 / (4 * width**2 + gap**2)
    assert same_phase - cross_phase == gap**2 / (gap**2 + 4 * width**2)

print("Independent exact rational checks passed.")
