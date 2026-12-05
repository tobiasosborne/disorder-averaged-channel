"""Rebuild the current witnesses with repeated-site keys and rational elimination."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import json
from math import ceil, factorial, prod
from pathlib import Path

source = Path(__file__).resolve().parents[1] / "scratch30"
ORIGIN = (0, 0)
STEPS = ((1, 0), (0, 1), (-1, 0), (0, -1))
S = 10**14


def add(p, q):
    return p[0] + q[0], p[1] + q[1]


def commutator(column):
    """Apply 1000[H/J, .] to a covariant source column."""
    out = defaultdict(int)
    for (landing, sites), coeff in column.items():
        for hop in STEPS:
            dest = add(landing, hop)
            out[dest, sites] -= 1000 * coeff
            shifted = tuple(add(site, hop) for site in sites)
            out[dest, shifted] += 1000 * coeff
        for site, weight in ((landing, 2309), (ORIGIN, -2309)):
            inserted = tuple(sorted((*sites, site)))
            out[landing, inserted] += weight * coeff
            multiplicity = sites.count(site)
            if multiplicity:
                index = sites.index(site)
                removed = sites[:index] + sites[index+1:]
                out[landing, removed] += multiplicity * weight * coeff
    return {key: value for key, value in out.items() if value}


@lru_cache(maxsize=None)
def hermite_norm_squared(sites):
    return prod(factorial(k) for k in Counter(sites).values())


def inner(left, right):
    left_col, left_scale = left
    right_col, right_scale = right
    numerator = sum(x * right_col.get(key, 0) * hermite_norm_squared(key[1])
                    for key, x in left_col.items() if key in right_col)
    return Q(numerator, left_scale * right_scale)


def solve(matrix, vector):
    """Eliminate below the diagonal, then perform rational back substitution."""
    rows = [list(row) + [entry] for row, entry in zip(matrix, vector)]
    n = len(rows)
    for i in range(n):
        pivot = rows[i][i]
        assert pivot > 0
        for j in range(i + 1, n):
            factor = rows[j][i] / pivot
            for k in range(i, n + 1):
                rows[j][k] -= factor * rows[i][k]
    solution = [Q(0)] * n
    for i in reversed(range(n)):
        solution[i] = (rows[i][-1] - sum(rows[i][j]*solution[j] for j in range(i+1, n))) / rows[i][i]
    return solution


data = json.loads((source / "current_witness.json").read_text())
old = {}
for (site, powers), coeff in data:
    key = tuple(site), tuple(sorted(tuple(p) for p, k in powers for _ in range(k)))
    assert key not in old
    old[key] = coeff
target = ({((1, 0), ()): 1, ((-1, 0), ()): -1}, 1)
powers = [target]
for order in range(1, 7):
    powers.append((commutator(powers[-1][0]), 1000**order))
B = [(old, S)] + powers[1:6:2]
LB = [(commutator(old), 1000*S)] + powers[2:7:2]
linear = [inner(target, col) for col in LB]
derivative_gram = [[inner(left, right) for right in LB] for left in LB]
gram = [[inner(left, right) for right in B] for left in B]
assert [linear[0], derivative_gram[0][0], gram[0][0]] == list(
    map(Q, (source / "gram.out").read_text().split()))

witness_means = list(map(Q, "1/16 1/4 1/2 1 2 3 4 5 6 8 10 12 16 25 36 49 64 81".split()))
recomputed = []
for m in witness_means:
    matrix = [[m*a + 12*b for a, b in zip(row1, row2)] for row1, row2 in zip(derivative_gram, gram)]
    v = solve(matrix, [m*a for a in linear])
    slope = inner(target, target) - 2*sum(x*a for x, a in zip(v, linear))
    slope += sum(v[i]*v[j]*derivative_gram[i][j] for i in range(4) for j in range(4))
    intercept = 12*sum(v[i]*v[j]*gram[i][j] for i in range(4) for j in range(4))
    assert slope >= 0 and intercept >= 0
    recomputed.append((Q(ceil(slope*10**12), 10**12), Q(ceil(intercept*10**12), 10**12)))
assert recomputed == [tuple(map(Q, line.split()))
                      for line in (source / "currentpoly.out").read_text().splitlines()]
print("Reproduced three current Gram entries and all eighteen rounded affine budgets.")
