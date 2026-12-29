"""Exact arithmetic checks for the finite-square implications, with no sampling.

Run with Python 3 and assertions enabled. These checks do not bound p_n(0).
"""

from fractions import Fraction
from math import factorial


def exponential_bounds(x):
    """Enclose exp(x) by the Taylor series and a geometric tail."""
    assert 0 <= x < 61
    lower = sum(x**i / factorial(i) for i in range(60))
    return lower, lower + (x**60 / factorial(60)) / (1 - x / 61)


def central_interval(threshold):
    a, v = Fraction(23, 4), Fraction(21, 40)
    assert a**2 >= 1 + a * v and 6 * Fraction(41, 100)**2 > 1
    cosh_lo, cosh_hi = exponential_bounds(a * v)
    shift_lo, _ = exponential_bounds(v**2 / 2)
    tail_lo, _ = exponential_bounds(a**2 / 2)
    first = threshold / 10 * (cosh_hi + 1 / cosh_lo) / (2 * shift_lo)
    second = cosh_hi / shift_lo * Fraction(41, 100) / tail_lo * v / (a * (a - v))
    assert first < 9 * threshold / 10
    assert second < Fraction(85, 1000) * threshold
    assert first + second < threshold


def check_thresholds():
    enlargement = 1024
    centers_bound = 10**6
    threshold = Fraction(1, 10**7)
    smallest_radius = 4 * enlargement
    excluded = Fraction(400 * enlargement**2, smallest_radius**6)
    contraction = Fraction(1, enlargement)

    # Finite tests, section 3. Radii below are in units of the small square size n.
    midpoints = [1216 + 160 * j for j in range(16)]
    for j, middle in enumerate(midpoints):
        assert middle - 68 > enlargement
        assert middle + 68 < 4 * enlargement
        if j:
            assert midpoints[j - 1] + 68 < middle - 68
        grid_radii = range((middle - 64) // 2, (middle + 64) // 2 + 1)
        assert sum(8 * k for k in grid_radii) == 260 * middle <= centers_bound
    assert 2 + 4 * (16 - 1) < 64
    assert 4 * (16 * 9**2 + (9 * enlargement) ** 2) <= 400 * enlargement**2
    assert 9 * 2**16 * 8000 * 5**16 <= smallest_radius**7
    assert 16000 * 5**16 <= smallest_radius**5
    assert excluded <= min(threshold / 4, Fraction(1, smallest_radius**3))
    assert (centers_bound * 2 * threshold) ** 16 <= threshold / 4
    assert (centers_bound * threshold) ** 16 <= threshold / (4 * enlargement)
    assert 2 * (centers_bound * threshold) ** 16 <= 1
    assert 3 / (1 - contraction**3) < 6

    # Section 5. Bound x^(2/3) by x for x >= 1 and exp(2000) by 2^2000 below.
    n = 10**6
    assert Fraction(8 * enlargement * n * (4 * n + 3) ** 2 * 100000, 2**2000) < threshold
    assert Fraction(2, 3 * n) + Fraction(8, 4 * n + 3) < Fraction(2, 1000)

    # Campaign 7, PLAN. Exploit the symmetry of the event at zero.
    central_interval(threshold)
    first_step = (centers_bound * threshold) ** 16
    assert first_step == Fraction(1, 10**16)
    small_probability = Fraction(1, 10**12)
    coefficient = first_step + 2 * excluded
    assert coefficient < small_probability
    assert centers_bound**16 * small_probability**15 <= contraction**7
    assert coefficient * contraction + excluded <= coefficient
    print("Annuli, probability thresholds and conditional power-six constants passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the arithmetic assertions execute.")
    check_thresholds()
