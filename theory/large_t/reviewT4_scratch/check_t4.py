"""Independent exact algebra and arithmetic for the supplemental referee report."""

from collections import defaultdict
from fractions import Fraction
from math import comb, factorial, isqrt, prod
from pathlib import Path
import json
import re

import sympy as sp

LARGE_T = Path(__file__).resolve().parents[1]
ROOT = LARGE_T.parents[1]
SOURCE = LARGE_T / 'scratch30'
STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))
ORIGIN = (0, 0)


def shifted(site, step):
    return site[0] + step[0], site[1] + step[1]


def change_power(powers, site, amount):
    result = dict(powers)
    exponent = result.get(site, 0) + amount
    if exponent:
        result[site] = exponent
    else:
        del result[site]
    return tuple(sorted(result.items()))


def current_norm():
    # The stored coefficients are scaled by 10**14. Work in the monic
    # probabilists' Hermites and multiply the commutator by 1000.
    output = defaultdict(int)
    witness = json.loads((SOURCE / 'current_witness.json').read_text())
    assert len({(tuple(x), tuple((tuple(q), n) for q, n in p))
                for (x, p), _ in witness}) == len(witness)
    for (landing, exponents), coefficient in witness:
        landing = tuple(landing)
        powers = tuple(sorted((tuple(site), n) for site, n in exponents))
        for step in STEPS:
            dest = shifted(landing, step)
            output[dest, powers] -= 1000 * coefficient
            translated = tuple((shifted(site, step), n) for site, n in powers)
            output[dest, translated] += 1000 * coefficient
        for site, sign in ((landing, 1), (ORIGIN, -1)):
            weight = 2309 * sign * coefficient
            output[landing, change_power(powers, site, 1)] += weight
            multiplicity = dict(powers).get(site, 0)
            if multiplicity:
                output[landing, change_power(powers, site, -1)] += multiplicity * weight
    numerator = sum(c * c * prod(factorial(n) for _, n in powers)
                    for (_, powers), c in output.items())
    answer = Fraction(numerator, 10**34)
    assert answer == Fraction((SOURCE / 'gram.out').read_text().split()[1])
    assert answer == Fraction(1588547253616681467450970544605799, 125 * 10**31)
    print(f'F1: {len(witness)} input keys, {sum(c != 0 for c in output.values())} nonzero output keys')
    print(f'F1: integer numerator at scale 10**34 = {numerator}; A_2 = {answer}')


def endpoint_check():
    scratch = LARGE_T / 'reviewT4_scratch'
    node = (ROOT / 'nodes' / 'ft-enclosure.tex').read_text()
    node_rows = re.findall(r'^\$([\d.]+)\$ & \$([\d.]+)\$', node, re.MULTILINE)
    expected = [(Fraction(t), Fraction(val)) for t, val in node_rows]
    assert len(expected) == 14
    for name in ('replay30.log', 'independent_row.log'):
        output = (scratch / name).read_text()
        rows = re.findall(r'^T (\S+) units 1e-9 (\d+) target ', output, re.MULTILINE)
        assert [(Fraction(t), Fraction(int(val), 10**9)) for t, val in rows] == expected
    print('F1: all fourteen scalar and independent endpoint integers match the node exactly')


def taylor_check():
    w = Fraction(2309, 1000)
    scale = 10**14
    for k, last in ((32, 199), (42, 250)):
        root = isqrt(2 * k * scale**2)
        lower, upper = Fraction(root, scale), Fraction(root + 1, scale)
        for t, bound, expected in ((last, upper, True), (last + 1, lower, False)):
            width = 882 * (2 * (4 + w * bound) * Fraction(t, 1000))**k / factorial(k)
            assert (width <= Fraction(1, 100)) == expected
        print(f'F2: degree {k-2}, pass at {last}/1000 and fail at {last+1}/1000')


def schur_check():
    # Root o -- i -- j, h=2/3. Fix the deleted complement and forcing,
    # and keep v_i as a variable.
    v = sp.Symbol('v', real=True)
    h, E, vj = map(sp.Rational, ('2/3', '-4/7', '3/2'))
    B = sp.Matrix([[vj - E]])
    b = sp.Matrix([h])
    q = sp.Matrix([0])
    pole = E + (b.T * B.inv() * b)[0]
    numerator = h + (b.T * B.inv() * q)[0]
    A = sp.Matrix([[v-E, -h], [-h, vj-E]])
    direct = A.inv() * sp.Matrix([h, 0])
    assert sp.cancel(direct[0] - numerator/(v-pole)) == 0
    assert sp.cancel(h + h * direct[1] - numerator) != 0
    print(f'C1: exact deleted-root Schur check, pole={pole}, numerator={numerator}')


def bond_symmetry_check():
    # Exact first nonconstant Taylor coefficients on two full concentric
    # lattice rectangles. Average a deterministic field's symmetry orbit.
    sites = [(x, y) for x in range(-1, 3) for y in range(-1, 2)]
    n = len(sites)
    site_index = {site: i for i, site in enumerate(sites)}
    bond = [site_index[0, 0], site_index[1, 0]]
    A = sp.Matrix(n, n, lambda i, j: int(
        abs(sites[i][0] - sites[j][0]) + abs(sites[i][1] - sites[j][1]) == 1))
    reflection = [site_index[1-x, y] for x, y in sites]
    Z = sp.diag(*(1 if (x+y) % 2 == 0 else -1 for x, y in sites))
    diagonal = [i*i-3*i for i in range(n)]
    for inside in (True, False):
        P = sp.diag(*(int((i in bond) == inside) for i in range(n)))
        commutators = [sp.zeros(2) for _ in range(5)]
        for field in (diagonal, [diagonal[i] for i in reflection]):
            H = -2*A + sp.diag(*field)
            opposite = -2*A - sp.diag(*field)
            assert opposite == -Z*H*Z
            for matrix in (H, opposite):
                term = P
                for order in range(len(commutators)):
                    commutators[order] += term.extract(bond, bond)
                    term = matrix*term - term*matrix
        for block in commutators:
            assert block == block[0, 0] * sp.eye(2)
        assert commutators[2][0, 0] != 0
    for k in range(13):
        assert sum(comb(k, n) * 4**n * 4**(k-n) for n in range(k+1)) == 8**k
    print('Q3/Q4: exact bond symmetry through order four and one-/two-branch count checks')


def transfer_checks():
    v = sp.Symbol('v', positive=True)
    E = sp.Symbol('E', real=True)
    r, u = sp.symbols('r u', positive=True)
    # The Laplace multiplier for a signed pair of boxed eigenvalues.
    assert sp.simplify(sp.re(r / (r - sp.I * E)) - r*r/(r*r+E*E)) == 0
    assert sp.simplify(sp.integrate(sp.exp(-r*u), (u, 0, sp.oo)) * r - 1) == 0
    # Position of the end of a k_s-block relative to its minimum.
    t, b, j, k = sp.symbols('t b j k', real=True)
    lo = -b - 2*(b-t+k*sp.log(v))
    assert sp.expand(lo - (2*t - (3*b+2*k*sp.log(v)))) == 0
    # The monotone finite-time comparison uses the lower kernel weight e^-1/S.
    S = sp.Symbol('S', positive=True)
    density_at_right_end = sp.exp(-u/S).subs(u, S) / S
    assert density_at_right_end == sp.exp(-1)/S
    print('T1/T2/T4: exact cutoff kernel, cap arithmetic, and normalized Laplace multiplier checks')


if __name__ == '__main__':
    current_norm()
    endpoint_check()
    taylor_check()
    schur_check()
    bond_symmetry_check()
    transfer_checks()
