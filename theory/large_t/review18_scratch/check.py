"""Independent exact checks of REPORT18 constants and chain geometry."""

from fractions import Fraction
from itertools import combinations

import sympy as sp


def neighbours(state):
    result = set()
    for site in state:
        for offset in (-1, 1):
            target = site + offset
            if target not in state:
                result.add(tuple(sorted((set(state) - {site}) | {target})))
    return result


def disorder_row(source, target):
    return sp.Matrix([[int(site in target) - int(site in source)
                       for site in range(-4, 8)]])


def interaction(state):
    return int(abs(state[0] - state[1]) == 1)


def check_shell():
    launch = (0, 1)
    first = neighbours(launch)
    second = set.union(*(neighbours(state) for state in first)) - first - {launch}
    expected = {(-2, 1): 1, (-1, 0): 1, (-1, 2): 2, (0, 3): 1, (1, 2): 1}
    assert second == set(expected)
    for landing, count in expected.items():
        common = first & neighbours(landing)
        assert len(common) == count
        for middle in common:
            rows = disorder_row(launch, landing).col_join(disorder_row(launch, middle))
            covariance = rows * rows.T
            shift = sp.Matrix([interaction(launch) - interaction(landing),
                               interaction(launch) - interaction(middle)])
            if count == 1:
                assert covariance.det() == 3
                assert (shift.T * covariance.inv() * shift)[0] / 2 == sp.Rational(1, 3)
            else:
                assert covariance.det() == 4
                assert (shift.T * covariance.inv() * shift)[0] / 2 == sp.Rational(1, 4)
            dependent = {state for state in combinations(range(-4, 8), 2)
                         if rows.col_join(disorder_row(launch, state)).rank() == 2}
            assert dependent == {launch, landing} | common
    print('Five chain shell landings, common charts, Gaussian determinants and shifts: exact')


def check_cancellation_and_integrals():
    p, delta, u = sp.symbols('p delta u', real=True)
    # From the initial state of the inward geometry the intermediate energies
    # are p and delta-u-p. Both hopping products have the same sign.
    assert sp.factor((1 / p + 1 / (delta - u - p)).subs(delta, 0)) == u / (p * (p + u))
    z = sp.symbols('z', real=True)
    assert sp.integrate(2 / (z**2 + 4), (z, -sp.oo, sp.oo)) == sp.pi
    assert sp.integrate(6 / (z**2 + 4)**2, (z, -sp.oo, sp.oo)) == 3 * sp.pi / 8
    print('Relative cancellation and both kernel integrals: exact')


def check_chain_constants():
    i, radius = 0, 25
    terms = {left: set(range(left - 1, left + 3)) for left in range(-radius - 4, radius + 4)}
    center = {-1, 0, 1}
    assert sum(bool(support & center) for support in terms.values()) == 6
    assert max(sum(bool(other & support) for other in terms.values())
               for support in terms.values()) == 7
    cut_bonds = (-radius - 1, radius)
    changed = {left for cut in cut_bonds for left in (cut - 1, cut, cut + 1)}
    assert len(changed) == 6
    assert min(abs(site - i) for left in changed for site in terms[left]) == radius - 2
    for active in (i - 1, i):
        support = terms[active]
        cut = {left for left in terms if left != active and {left, left + 1} & support}
        assert len(cut) == 4
        assert 2 * len(cut) == 8
        assert 2 * len(cut) * 5 + len(cut)**2 == 56
        assert 2 * 4 * 3**2 * 2 * 2 == 288

    w, delta = Fraction(2, 3), Fraction(3, 8)
    assert w + delta == Fraction(25, 24)
    assert w + 1 - delta == Fraction(31, 24)
    assert w + 2 - 2 * delta == Fraction(23, 12)
    assert (2 - w - 1) / 2 == Fraction(1, 6)
    print('Support overlaps, defect distances, cutting constants and time threshold: exact')


if __name__ == '__main__':
    check_shell()
    check_cancellation_and_integrals()
    check_chain_constants()
