"""Finite exact identity checks, independent of the window estimates."""
from fractions import Fraction
from itertools import product


def neighbors(site):
    for axis, step in product(range(len(site)), (-1, 1)):
        yield tuple(coordinate + (step if index == axis else 0)
                    for index, coordinate in enumerate(site))


def coefficient(departure, arrival, length, sea_detunings):
    """The coefficient of -h**length from a sea walk, in rational arithmetic."""
    frontier = {site: Fraction(1, sea_detunings[site])
                for site in neighbors(departure) if site in sea_detunings}
    for _ in range(length - 2):
        next_frontier = {}
        for site, weight in frontier.items():
            for new_site in neighbors(site):
                if new_site in sea_detunings:
                    next_frontier[new_site] = (
                        next_frontier.get(new_site, 0)
                        + weight / sea_detunings[new_site]
                    )
        frontier = next_frontier
    return sum(frontier.get(site, 0) for site in neighbors(arrival))


def main():
    segment = [(index, 0, 0) for index in range(4)]
    sea = {site: 1 for site in product(range(-1, 5), range(-1, 2), range(-1, 2))
           if site not in segment}
    assert [coefficient(site, site, 2, sea) for site in segment] == [5, 4, 4, 5]
    for first in range(4):
        for last in range(first + 1, 4):
            span = last - first
            for length in range(2, span + 2):
                assert coefficient(segment[first], segment[last], length, sea) == 0
            assert coefficient(segment[first], segment[last], span + 2, sea) == 4
    sea_twice = {site: 2 for site in sea}
    assert coefficient(segment[0], segment[3], 5, sea_twice) == Fraction(1, 4)
    for site in ((1, 1, 0), (1, -1, 0)):
        sea[site] = -1
    assert coefficient(segment[0], segment[1], 3, sea) == 0
    print("Z^3 incidence, first sea powers, weighted and canceling coefficients passed.")


if __name__ == "__main__":
    main()
