"""Deterministic rational checks of identities and scalar bounds in REPORT26."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb


def check_simplex_and_distance():
    for distance in range(1, 25):
        # Integrate each marginal Beta(1,D) density against x**2.
        one_spacing = distance * sum(
            (F((-1)**k * comb(distance - 1, k), k + 3)
             for k in range(distance)), F(0)
        )
        assert (distance + 1) * one_spacing == F(2, distance + 2)

    scale = 65536
    # Bound sqrt(2/scale) by 1/128 using only rational arithmetic.
    assert F(2, scale) < F(1, 128)**2
    assert F(3, scale) + F(1, 128) < F(1, 64)
    ratio_overhead = F(65, 63)**2 / ((2 * scale)**2 - 1)
    assert ratio_overhead < F(1, 30)
    assert F(31, 32) / (1 + ratio_overhead) > F(15, 16)
    success_upper = F(65, 64)**2 * F(3, 2 * scale)**2
    assert success_upper / (1 - F(1, 2 * scale)**2) < F(1, 2)


def check_supported_swap_sectors():
    # Reference sites 0,1. The receiver has those sites plus an erasure flag 2.
    triples = list(product(range(2), range(3), range(3)))
    components = {word: {word} for word in triples}
    for r, b, b_other in triples:
        word = (r, b, b_other)
        swaps = []
        if b < 2:
            swaps.append((b, r, b_other))
        if b_other < 2:
            swaps.append((b_other, b, r))
        for swapped in swaps:
            merged = components[word] | components[swapped]
            for member in merged:
                components[member] = merged
    orbits = {frozenset(orbit) for orbit in components.values()}
    assert len(orbits) == 12
    fixed = sum(orbit == {(r, y, x) for r, x, y in orbit} for orbit in orbits)
    odd = (len(orbits) - fixed) // 2
    assert (len(orbits) - odd, odd) == (9, 3)
    # An antisymmetric receiver vector in the allowed support has equal marginals.
    vector = {(0, 0, 2): 1, (0, 2, 0): -1}
    assert all(components[word] == {word} for word in vector)
    for traced in (1, 2):
        marginal = defaultdict(F)
        for ket, bra in product(vector, repeat=2):
            if ket[traced] == bra[traced]:
                indices = (ket[0], ket[3-traced]), (bra[0], bra[3-traced])
                marginal[indices] += F(vector[ket] * vector[bra], 2)
        assert marginal == {((0, 0), (0, 0)): F(1, 2),
                            ((0, 2), (0, 2)): F(1, 2)}


def check_rate_constants():
    a_star = 100 * 32**7
    alpha = F(1, 4 * a_star + 10)
    delta = F(1, 16 * (a_star + 10))
    assert (4 * a_star + 9) * alpha - 1 == -alpha
    assert alpha > delta / 2
    assert 2 * (8 + F(3, 2)) == 19
    assert 2 * 2 + F(1, 2) + 1 == F(11, 2)
    assert 1000 * 8**2 * 6**4 == 64000 * 6**4
    # The bond entropy estimate uses log(2) in (1/2,1) and e > 8/3.
    assert 1 + F(3, 97) + F(1, 96) < 2
    assert F(8, 3)**7 > 800
    assert 49 * 512 * F(1, 2) > 209


if __name__ == "__main__":
    check_simplex_and_distance()
    check_supported_swap_sectors()
    check_rate_constants()
    print("Exact checks passed: simplex and distance constants, swap sectors, rate arithmetic.")
