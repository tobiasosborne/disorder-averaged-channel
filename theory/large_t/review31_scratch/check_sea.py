"""Exact integer checks of sea-walk coefficients and landing multiplicities."""

from itertools import product
from math import comb, factorial


def neighbours(site):
    for axis in range(len(site)):
        for direction in (-1, 1):
            point = list(site)
            point[axis] += direction
            yield tuple(point)


def check_schur(dimension):
    segment = [(i,) + (0,) * (dimension - 1) for i in range(4)]
    patch = set(product(range(-1, 5), *([range(-1, 2)] * (dimension - 1))))
    sea = patch.difference(segment)
    sea_neighbours = {
        site: sea.intersection(neighbours(site)) for site in sea
    }
    incidence = [sea.intersection(neighbours(site)) for site in segment]
    diagonal = [2 * dimension - 1, 2 * dimension - 2,
                2 * dimension - 2, 2 * dimension - 1]
    for start, incident in enumerate(incidence):
        counts = dict.fromkeys(incident, 1)
        for power in range(len(segment)):
            for end, end_incident in enumerate(incidence):
                length_span = abs(start - end)
                count = sum(counts.get(site, 0) for site in end_incident)
                if power == 0:
                    assert count == (diagonal[start] if start == end else 0)
                if 0 < length_span and power <= length_span:
                    assert count == (2 * dimension - 2 if power == length_span else 0)
            next_counts = {}
            for site, count in counts.items():
                for other in sea_neighbours[site]:
                    next_counts[other] = next_counts.get(other, 0) + count
            counts = next_counts
    return diagonal


def signed_shell(dimension, distance):
    if dimension == 0:
        if distance == 0:
            yield ()
        return
    for first in range(-distance, distance + 1):
        for tail in signed_shell(dimension - 1, distance - abs(first)):
            yield (first,) + tail


def check_landings(dimension, distance):
    counts = [0, 0, 0, 0]
    for layer, length in enumerate((distance, distance + 1)):
        for site in signed_shell(dimension, length):
            paths = factorial(length)
            for coordinate in site:
                paths //= factorial(abs(coordinate))
            counts[2 * layer] += paths * (site[0] >= distance)
            counts[2 * layer + 1] += paths * (max(map(abs, site)) >= distance)
    extra_half_space = 1 + 2 * (dimension - 1) * (distance + 1)
    extra_cube = 2 * dimension * extra_half_space
    if distance == 1:
        extra_cube = 2 * dimension + 8 * comb(dimension, 2)
    assert counts == [1, 2 * dimension, extra_half_space, extra_cube]


def main():
    for dimension in range(1, 6):
        diagonal = check_schur(dimension)
        for distance in range(1, 5):
            check_landings(dimension, distance)
        print(f"D={dimension} incidence diagonal {diagonal}, "
              f"first off-diagonal sea-walk count {2 * dimension - 2}, "
              "landing counts verified at d=1..4")


if __name__ == "__main__":
    main()
