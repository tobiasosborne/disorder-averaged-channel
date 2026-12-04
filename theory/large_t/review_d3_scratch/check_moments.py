"""Deterministic Dirichlet moment bounds and clean front checks."""
from fractions import Fraction
from math import comb, factorial
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext

import mpmath as mp
import numpy as np
from scipy.special import jv


def simplex_integral_interval(sites, b, order):
    """Bound the normalized physical simplex integral by adjacent Taylor sums."""
    # The coefficient at (n, k) gives the polynomial numerator after the
    # (2n)-degree multinomial expansion and the two Dirichlet integrations.
    coefficients = {(0, 0): 1}
    for _ in range(sites):
        updated = {}
        for (total, power), value in coefficients.items():
            for n in range(order + 1 - total):
                for k in range(2 * n + 1):
                    index = total + n, power + k
                    updated[index] = updated.get(index, 0) + (
                        value * (1 - 2 * (k % 2)) * (factorial(2 * n) // factorial(n))
                    )
        coefficients = updated

    total = Fraction()
    partials = []
    for n in range(order + 1):
        moment_over_factorial = factorial(sites - 1) ** 2 * sum(
            Fraction(
                coefficients[n, power],
                factorial(sites - 1 + power) * factorial(sites - 1 + 2 * n - power),
            )
            for power in range(2 * n + 1)
        )
        total += (-b / 2) ** n * moment_over_factorial
        partials.append(total)
    return sorted(partials[-2:])


def arctan_interval(inverse_argument):
    partials = []
    total = Fraction()
    for n in range(32):
        total += Fraction((-1) ** n, (2 * n + 1) * inverse_argument ** (2 * n + 1))
        partials.append(total)
    return sorted(partials[-2:])


def poisson_intervals(deltas, sigma, order, max_jumps):
    """Bound the variance factor using moments at fixed Poisson count, J=1."""
    choices = [
        (r, 2 * s, comb(r + 2 * s, r) * comb(2 * (r + s), r + s))
        for r in range(order + 1)
        for s in range(order + 1 - r)
    ]
    conditional_moments = []
    coefficients = {(0, 0): 1}
    for sites in range(1, max_jumps + 2):
        updated = {}
        for (degree_a, degree_b), value in coefficients.items():
            for r, s, factor in choices:
                if degree_a + r + (degree_b + s) // 2 <= order:
                    index = degree_a + r, degree_b + s
                    updated[index] = updated.get(index, 0) + value * factor
        coefficients = updated
        conditional_moments.append([
            sum(
                Fraction(
                    (-1) ** r * comb(n, r) * factorial(n - r) * factorial(2 * r)
                    * factorial(sites - 1) * coefficients[n - r, 2 * r],
                    factorial(sites - 1 + n + r),
                )
                for r in range(n + 1)
            )
            for n in range(order + 1)
        ])

    assert order % 2 == 0
    for delta in deltas:
        lam = sigma ** 2 * delta
        lower = Fraction()
        upper = Fraction()
        for jumps, moments in enumerate(conditional_moments):
            weight = lam ** jumps / factorial(jumps)
            lower_jumps = sum(
                (-delta) ** n * moments[n] / factorial(n) for n in range(order)
            )
            upper_jumps = lower_jumps + delta ** order * moments[order] / factorial(order)
            lower += weight * lower_jumps
            upper += weight * upper_jumps
        first_omitted = max_jumps + 1
        upper += (lam ** first_omitted / factorial(first_omitted)) / (
            1 - lam / (first_omitted + 1)
        )
        with localcontext() as ctx:
            ctx.prec = 30
            exponential = -(2 * delta + 2 * lam)
            normalization = (Decimal(exponential.numerator) / Decimal(exponential.denominator)).exp()
            # Widen the rounded exponential by one ulp before outward division
            # and multiplication of the rational bounds.
            ctx.rounding = ROUND_FLOOR
            low_value = normalization.next_minus() * (Decimal(lower.numerator) / Decimal(lower.denominator))
            ctx.rounding = ROUND_CEILING
            high_value = normalization.next_plus() * (Decimal(upper.numerator) / Decimal(upper.denominator))
            print("Psi interval", float(delta), low_value, high_value)


def main():
    mp.mp.dps = 40
    sites, b = 9, Fraction(3)
    leading = mp.factorial(sites - 1) * (2 * mp.pi / 3) ** 4 / 3
    print("Nine-site slope", 8 * mp.sqrt(72 / (2 * mp.pi)))
    print("Nine-site leading normalized cone value at b=3", leading)
    atan5_lo, atan5_hi = arctan_interval(5)
    atan239_lo, atan239_hi = arctan_interval(239)
    pi_lo = 16 * atan5_lo - 4 * atan239_hi
    pi_hi = 16 * atan5_hi - 4 * atan239_lo
    integral_lo, integral_hi = simplex_integral_interval(sites, b, 20)
    leading_lo = Fraction(factorial(sites - 1), 3) * (2 * pi_lo / 3) ** 4
    leading_hi = Fraction(factorial(sites - 1), 3) * (2 * pi_hi / 3) ** 4
    lower, upper = integral_lo / leading_hi, integral_hi / leading_lo
    assert Fraction("0.00000298990131692931") < lower < upper < Fraction("0.00000298990131692932")
    print("Nine-site ratio interval", *(
        mp.mpf(bound.numerator) / bound.denominator for bound in (lower, upper)
    ))
    print("Nine-site plain tangent integrand upper bound at b=3",
          mp.mpf('1') / leading)

    correlation = -mp.mpf(1) / 8
    abs_cross_moment = (mp.mpf(8) / 9) * (2 / mp.pi) * (
        mp.sqrt(1 - correlation ** 2) + correlation * mp.asin(correlation)
    )
    second_moment = (8 + 72 * abs_cross_moment) / 4
    third_moment_bound = ((mp.mpf(3) / 2) ** 3 * mp.power(2, mp.mpf(3) / 2)
                          * mp.gamma(mp.mpf(11) / 2) / mp.gamma(4))
    b_large = 10 ** 8
    slope_lower = 8 * mp.sqrt(72 / (2 * mp.pi)) - 28 * second_moment / mp.sqrt(b_large)
    print("Nine-site slope at b=1e8, analytic bounds", slope_lower,
          slope_lower + 56 * third_moment_bound / b_large)

    print("Column limit from Poisson and transverse energy moments:")
    poisson_intervals(
        [Fraction('0.008'), Fraction('0.04'), Fraction('0.15'), Fraction('0.4')],
        Fraction('2.309'), 16, 18,
    )
    airy = 1 / (mp.power(3, mp.mpf(2) / 3) * mp.gamma(mp.mpf(2) / 3))
    integral = 1 / (mp.power(3, mp.mpf(2) / 3) * mp.gamma(mp.mpf(1) / 3) ** 2)
    print("I(0), Airy second coefficient", integral, 2 * airy ** 2 - 4 * integral ** 2)
    for t in (32, 256, 8192):
        indices = np.arange(2 * t, 2 * t + int(40 * t ** (1 / 3)) + 20)
        tail = np.sum(jv(indices, 2 * t) ** 2)
        print("Scaled clean Bessel coefficient", t,
              t ** (2 / 3) * (4 * tail * (1 - tail) - 4 * float(integral) / t ** (1 / 3)))


if __name__ == "__main__":
    main()
