"""Rational comparisons for REVIEW_T3. The review gives the analytic bounds."""
from fractions import Fraction
from math import factorial


def upper_exp(value: Fraction) -> Fraction:
    """Upper bound on exp(value) using a finite sum and a geometric tail."""
    degree = 48
    assert 0 <= value < degree + 2
    partial = sum(value**j / factorial(j) for j in range(degree + 1))
    first_omitted = value ** (degree + 1) / factorial(degree + 1)
    return partial + first_omitted / (1 - value / (degree + 2))


# A4 and A5. The algebraic bounds are sufficient for all h.
gaussian_density_upper = Fraction(2, 5)  # pi > 25/8
assert 4 * (2 * gaussian_density_upper) / 2**16 < Fraction(1, 64**2)
assert (5 * upper_exp(Fraction(1, 2))) < 100
assert 16 / (1 - Fraction(1, 8)) < 20

# B1 and B3.
assert 1 + 2 * gaussian_density_upper < 2
assert 2 - Fraction(1, 10) - Fraction(2 * 22, 7 * 10) / Fraction(2, 3) > 0

# B4. The estimates on log(1024), log(10**7) are bracketed in scratch22.
assert Fraction(1, 5) + 40 * Fraction(162, 10) / 10**7 < 1
assert 1152 * upper_exp(Fraction(1)) / (10**7)**21 < Fraction(1, 2)
assert Fraction(1152, 1024**10) < Fraction(1, 2)
assert Fraction(647, 32) + Fraction(201, 100) < Fraction(35, 10) * Fraction(69, 10)
assert Fraction(41 + 20, 1000) < Fraction(1, 16)

# C2. Raise positive powers to the ninth power for the closed endpoint.
row_threshold_upper = Fraction("26.64421833921420313294672")
closed_sigma_over_J = Fraction("26.644219")
ceiling = Fraction("0.999999978")
assert (row_threshold_upper / closed_sigma_over_J) ** 8 < ceiling**9
assert Fraction(8, 9) - Fraction(10, 9) * Fraction(229, 500) == Fraction(19, 50)
print("All rational comparisons passed.")
