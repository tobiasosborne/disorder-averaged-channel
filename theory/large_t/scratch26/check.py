"""Exact identity checks for REPORT26. Run from the project root."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial


def check_partial_transpose():
    # Use integer unnormalized Bell and antisymmetric vectors, both of norm sqrt(2).
    bell = {(0, 0): 1, (1, 1): 1}
    antisym = {(0, 1): 1, (1, 0): -1}
    for i, x, j, y in product(range(2), repeat=4):
        transposed_test = antisym.get((j, x), 0) * antisym.get((i, y), 0)
        trace = int((i, x) == (j, y))
        target_test = bell.get((i, x), 0) * bell.get((j, y), 0)
        assert transposed_test == trace - target_test


def check_hop_counts():
    walks = {0: 1}
    for length in range(25):
        for displacement in range(length + 1):
            if (length - displacement) % 2:
                assert walks.get(displacement, 0) == 0
                continue
            down = (length - displacement) // 2
            normalized = Fraction(walks[displacement] * factorial(displacement),
                                  factorial(length))
            expected = Fraction(factorial(displacement),
                                factorial(displacement + down) * factorial(down))
            assert normalized == expected
        next_walks = defaultdict(int)
        for position, multiplicity in walks.items():
            for step in (1, -1):
                next_walks[position + step] += multiplicity
        walks = next_walks


def check_window_moments():
    for layers in range(30):
        normalization = 2 * layers + 1
        for power in (1, 2):
            integral = sum(Fraction((-1)**j * comb(power, j), normalization + j)
                           for j in range(power + 1))
            mean = normalization * integral
            expected = (Fraction(1, normalization + 1) if power == 1
                        else Fraction(2, (normalization + 1) * (normalization + 2)))
            assert mean == expected


def check_erasure_extension():
    flag = 2
    for prob in (Fraction(1, 7), Fraction(1, 2)):
        for i, j in product(range(2), repeat=2):
            unit_trace = int(i == j)
            triple_terms = [
                ((i, flag), (j, flag), prob),
                ((flag, i), (flag, j), prob),
                ((flag, flag), (flag, flag), unit_trace * (1 - 2 * prob)),
            ]
            expected = {(i, j): prob, (flag, flag): unit_trace * (1 - prob)}
            for kept in (0, 1):
                marginal = defaultdict(Fraction)
                for ket, bra, weight in triple_terms:
                    if ket[1 - kept] == bra[1 - kept]:
                        marginal[ket[kept], bra[kept]] += weight
                for indices in product(range(3), repeat=2):
                    assert marginal[indices] == expected.get(indices, 0)


def check_mixed_bond_blocks():
    # Build the Choi test from the signed edge map on an open 5 by 5 patch.
    sites = list(product(range(5), repeat=2))
    bond = ((2, 2), (3, 2))
    edges = [(x, y) for x in sites for y in sites
             if x < y and sum(abs(a - b) for a, b in zip(x, y)) == 1]
    weight = Fraction(1, 100)
    kernel = defaultdict(Fraction)
    for i, x in enumerate(bond):
        for j, y in enumerate(bond):
            if i == j:
                kernel[(i, x), (i, x)] += Fraction(1, 2)
            for u, v in edges:
                swap = {u: v, v: u}
                if x in swap and y in swap:
                    kernel[(i, swap[x]), (j, swap[y])] += weight / 2
                    sign = 1 if x == y else -1
                    kernel[(i, x), (j, y)] -= sign * weight / 2
    expected = defaultdict(Fraction)
    for i, x in enumerate(bond):
        expected[(i, x), (i, x)] = (1 - 4 * weight) / 2
        for y in sites:
            if sum(abs(a - b) for a, b in zip(x, y)) == 1:
                expected[(i, y), (i, y)] = weight / 2
        j = 1 - i
        y = bond[j]
        expected[(i, x), (j, y)] = weight / 2
        expected[(i, y), (j, x)] = weight / 2
    assert {k: v for k, v in kernel.items() if v} == dict(expected)


if __name__ == "__main__":
    check_partial_transpose()
    check_hop_counts()
    check_window_moments()
    check_erasure_extension()
    check_mixed_bond_blocks()
    print("Verified partial transpose, vertical walks, window moments, broadcast marginals and mixed-bond blocks.")
