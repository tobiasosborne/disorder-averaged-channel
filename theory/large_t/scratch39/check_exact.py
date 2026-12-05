"""Deterministic checks for REPORT39. No disorder sampling or SDP solver."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial


SITES = ((0, 0), (1, 0))


def core_swap_orbit(triple):
    """The common kernel identifies coordinates in this orbit."""
    orbit = {triple}
    pending = [triple]
    while pending:
        item = pending.pop()
        for position in (1, 2):
            if item[position] not in SITES:
                continue
            swapped = list(item)
            swapped[0], swapped[position] = swapped[position], swapped[0]
            swapped = tuple(swapped)
            if swapped not in orbit:
                orbit.add(swapped)
                pending.append(swapped)
    return orbit


def orbit_label(triple):
    return min(core_swap_orbit(triple))


def transform(triple, horizontal, vertical, swap):
    result = tuple(
        (1 - x if horizontal else x, -y if vertical else y) for x, y in triple
    )
    if swap:
        result = (result[0], result[2], result[1])
    return result


def checkerboard(triple):
    return (-1) ** (sum(x + y for x, y in triple) % 2)


def verify_blocks(m):
    rectangle = list(product(range(-m, m + 2), range(-m, m + 1)))
    labels = {
        orbit_label(triple) for triple in product(SITES, rectangle, rectangle)
    }
    traces = Counter()
    for key in product((0, 1), repeat=3):
        traces[key] = sum(orbit_label(transform(label, *key)) == label for label in labels)
    for label in labels:
        assert {checkerboard(item) for item in core_swap_orbit(label)} == {
            checkerboard(label)
        }
        assert checkerboard(transform(label, 1, 0, 0)) == -checkerboard(label)
        for key in ((0, 1, 0), (0, 0, 1)):
            assert checkerboard(transform(label, *key)) == checkerboard(label)

    exterior = len(rectangle) - 2
    fixed_vertical = 2 * m
    dimensions = {}
    for vertical, swap in product((1, -1), repeat=2):
        dimension = Fraction(
            sum(vertical**key[1] * swap**key[2] * trace for key, trace in traces.items()),
            8,
        )
        predicted = (
            2 * (vertical == swap == 1)
            + Fraction(3 * (exterior + vertical * fixed_vertical), 4)
            + Fraction(
                exterior * (exterior + swap)
                + vertical * (fixed_vertical**2 + swap * exterior),
                4,
            )
        )
        assert dimension == predicted
        dimensions[vertical, swap] = int(dimension)
    assert 2 * sum(dimensions.values()) == len(labels)
    return dimensions


def simplex_monomial(*exponents):
    numerator = 1
    for exponent in exponents:
        numerator *= factorial(exponent)
    return Fraction(numerator, factorial(len(exponents) - 1 + sum(exponents)))


def verify_gaussian_moments():
    for j in range(9):
        # One hop on one branch against a stay at its launch on the other.
        one_hop = simplex_monomial(0, 2 * j)
        assert one_hop == Fraction(1, 2 * j + 1)
        window = one_hop * simplex_monomial(0, 2 * j + 1)
        assert window == Fraction(1, (2 * j + 1) * (2 * j + 2))

        # Both branches hop along the same edge, so d_pair=(u-v)^2.
        two_hops = sum(
            (-1) ** a
            * comb(2 * j, a)
            * simplex_monomial(0, 2 * j - a)
            * simplex_monomial(0, a)
            for a in range(2 * j + 1)
        )
        assert two_hops == Fraction(2, (2 * j + 1) * (2 * j + 2))
        assert two_hops * simplex_monomial(0, 2 * j + 2) == Fraction(
            2, (2 * j + 1) * (2 * j + 2) * (2 * j + 3)
        )


def verify_bell_and_frame():
    # Squared norm of the mean of the three placements of a free bit.
    for bit in (0, 1):
        placements = []
        for free_position in range(3):
            vector = Counter()
            for bell_bit in (0, 1):
                key = [bell_bit] * 3
                key[free_position] = bit
                vector[tuple(key)] += 1
            placements.append(vector)
        projected = sum(placements, Counter())
        assert Fraction(sum(value**2 for value in projected.values()), 18) == Fraction(2, 3)

    f0, f1 = (2, 1), (1, 2)  # Both have squared norm 5.
    assert Fraction(sum(a * b for a, b in zip(f0, f1)), 5) == Fraction(4, 5)
    frame_diagonal = Fraction(f0[0] ** 2 + f1[0] ** 2, 5)
    frame_off_diagonal = Fraction(f0[0] * f0[1] + f1[0] * f1[1], 5)
    eta = Fraction(1, 40)
    assert frame_diagonal - frame_off_diagonal - 4 * eta == Fraction(1, 10)
    assert Fraction(4, 5) - 2 * eta == Fraction(3, 4)
    for k in range(1, 9):
        assert Fraction(1, 2 * 2**k) * Fraction(9, 16) ** k / 100**k == (
            Fraction(1, 2) * Fraction(9, 3200) ** k
        )

    h = Fraction(1, 2**64)
    assert Fraction(3, 8) + 12 * h < 1 - 8 * h**2
    assert 1600 * h / 2 < Fraction(3, 4) ** 4


if __name__ == "__main__":
    for m in range(3):
        print(f"m={m} blocks (vertical, swap): {verify_blocks(m)}")
    verify_gaussian_moments()
    verify_bell_and_frame()
    print("Exact block, simplex, Bell and entropy-coefficient checks passed.")
