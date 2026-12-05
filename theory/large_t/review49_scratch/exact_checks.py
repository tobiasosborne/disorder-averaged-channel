"""Exact-arithmetic diamond constants, leading words and tree telescoping."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial

STEPS = ((1, 0), (0, 1), (-1, 0), (0, -1))
for r in range(20):
    inward_degree = Counter()
    children = {}
    for x in range(-r, r + 1):
        for y in range(-r, r + 1):
            if abs(x) + abs(y) != r:
                continue
            q = [(x + i, y + j) for i, j in STEPS if abs(x + i) + abs(y + j) == r + 1]
            children[x, y] = q
            inward_degree.update(q)
    assert sum(map(len, children.values())) == 8 * r + 4
    assert max(sum(inward_degree[q] for q in ns) for ns in children.values()) == (4 if r == 0 else 5)
assert Q(5, 4)**7 < 5 < Q(5, 4)**8
for z in (Q(47, 10), Q(6), Q(8)):
    print("radii", z, end=" ")
    for use_earlier in (False, True):
        for tol in (Q(1, 100), Q(1, 1000)):
            for r in range(200):
                coefficient = min(4 * 5**r, 5 * 4**(r+1)) if use_earlier else 4 * 6**r
                if coefficient * z**(2*r+2) <= tol * factorial(r+1)**2:
                    print(r, end=" ")
                    break
    print()
square = Q(566, 100) * Q(16**53, factorial(53))
assert Q(566, 100)**2 > 32 and square < Q(9, 10**6)
print("square rational upper bound", square)

# H^k on the origin times the field vacuum in unnormalized Hermites,
# J=sigma=1. Each multiplication at a site raises or lowers its degree.
sites = ((0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1, 1))
origin, target = sites[:2]
vacuum = (0,) * len(sites)
one_y = (0, 1, 0, 0, 0, 0)
vec = Counter({(origin, vacuum): 1})
for order in range(1, 4):
    result = Counter()
    for (pos, levels), coeff in vec.items():
        x, y = pos
        for dx, dy in STEPS:
            dest = (x + dx, y + dy)
            if dest in sites:
                result[dest, levels] -= coeff
        local = sites.index(pos)
        levels = list(levels)
        up = levels.copy()
        up[local] += 1
        result[pos, tuple(up)] += coeff
        if levels[local]:
            down = levels.copy()
            down[local] -= 1
            result[pos, tuple(down)] += coeff * levels[local]
    vec = result
    assert vec[origin, one_y] == (1 if order == 3 else 0)
    if order == 2:
        assert vec[(1, 1), vacuum] == 2
    if order == 3:
        assert vec[(1, 1), one_y] == 1  # only the route via y can insert the field at y
        assert vec[(1, 1), (0, 0, 0, 0, 0, 1)] == 2
print("leading words checked")

# One numerical leaf rule reused twice. The exact product interaction
# distinguishes mixed tests from all-current-sibling tests.
p, n = Q(2, 3), Q(0)
f = lambda x, y: x * y
values = (f(p, p), f(n, p), f(n, n))
residuals = (values[0] - values[1], values[1] - values[2])
assert sum(residuals) == Q(4, 9) and f(1, n) == f(n, 1) == 0
# For an additive observable, both occurrences of a repeated law contribute.
f = lambda x, y: x + y
assert (f(p, p) - f(n, p), f(n, p) - f(n, n)) == (p, p)
print("mixed test residuals and repeated occurrences checked")
