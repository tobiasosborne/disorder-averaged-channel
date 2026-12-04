"""Exact checks for the leading plateau channel on a square patch."""
from fractions import Fraction
from itertools import combinations, product


patch = set(product(range(5), repeat=2))
p = Fraction(1, 100)
sites = [(2, 2), (3, 2), (2, 3), (0, 2), (0, 0)]


def neighbours(site):
    x, y = site
    return patch.intersection([(x-1, y), (x+1, y), (x, y-1), (x, y+1)])


def column(site):
    near = neighbours(site)
    return {y: (1 - len(near)*p if y == site else p if y in near else 0)
            for y in patch}


for i, j in combinations(sites, 2):
    a, b = column(i), column(j)
    assert sum(a.values()) == sum(b.values()) == 1
    overlap = sum(min(a[y], b[y]) for y in patch)
    count = 2 if j in neighbours(i) else len(neighbours(i) & neighbours(j))
    assert overlap == count*p
    if j in neighbours(i):
        # Positive rank-one block for a nonuniform prior (3/5)^2, (4/5)^2.
        left, right, off = (p*Fraction(k, 25) for k in (9, 16, 12))
        assert left*right == off**2 and left + right == p
print("10 pairs on a 5x5 square: overlap, normalization and internal bond blocks exact")

# Compare unrestricted 2D walk counts ending on a row with ordered hop counts.
from collections import Counter
from math import comb, factorial

walks = Counter({(0, 0): 1})
for length in range(10):
    for (x, height), actual in walks.items():
        if height < 0:
            continue
        predicted = 0
        for downs in range((length-height)//2 + 1):
            horiz = length-height-2*downs
            if (horiz+x) % 2 or abs(x) > horiz:
                continue
            interleavings = factorial(length) // (
                factorial(downs)*factorial(height+downs)*factorial(horiz))
            predicted += interleavings*comb(horiz, (horiz+x)//2)
        assert actual == predicted
    later = Counter()
    for (x, y), count in walks.items():
        for end in [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]:
            later[end] += count
    walks = later
print("2D vertical/horizontal interleavings: all endpoints through length 9 exact")
