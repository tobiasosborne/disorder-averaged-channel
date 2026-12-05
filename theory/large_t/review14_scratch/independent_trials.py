"""Evaluate the frozen HS trials by expanding B first, then commuting it."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from json import loads
from math import factorial, prod
from pathlib import Path

source_dir = Path(__file__).resolve().parents[1] / "scratch14"
origin = (0, 0)
target = (origin, origin, ())
scale = 10**14
directions = ((-1, 0), (1, 0), (0, -1), (0, 1))


def transform(point, exchange, sx, sy):
    x, y = point[::-1] if exchange else point
    return (sx*x, sy*y)


def shift(point, step):
    return tuple(a + b for a, b in zip(point, step))


def normalized_orbit(left, right, polynomial):
    orbit = defaultdict(int)
    for exchange, sx, sy in product((False, True), (1, -1), (1, -1)):
        a = transform(left, exchange, sx, sy)
        b = transform(right, exchange, sx, sy)
        factors = tuple(sorted((transform(p, exchange, sx, sy), n)
                               for p, n in polynomial))
        orbit[a, b, factors] += 1
        orbit[b, a, factors] -= 1
    nonzero = {key: value for key, value in orbit.items() if value}
    assert nonzero
    divisor = nonzero[min(nonzero)]
    assert all(value % divisor == 0 for value in nonzero.values())
    return {key: value // divisor for key, value in nonzero.items()}


def commutator(trial, p, q):
    out = defaultdict(int)
    for (left, right, factors), coeff in trial.items():
        for step in directions:
            out[shift(left, step), right, factors] -= q * coeff
            out[left, shift(right, step), factors] += q * coeff
        for site, sign in ((left, 1), (right, -1)):
            powers = dict(factors)
            n = powers.pop(site, 0)
            up = tuple(sorted([*powers.items(), (site, n + 1)]))
            out[left, right, up] += sign * p * coeff
            if n:
                down = tuple(sorted([*powers.items(), *((site, n - 1),) * (n > 1)]))
                out[left, right, down] += sign * p * coeff * n
    return out


for p, q, reported in [(2309, 1000, 43920983), (4, 1, 60942578),
                       (6, 1, 74339746), (8, 1, 82440525), (10, 1, 87449616)]:
    rows = loads((source_dir / f"return_{p}_{q}.json").read_text())
    trial = defaultdict(int)
    for (left, right, factors), value in rows:
        polynomial = tuple((tuple(site), n) for site, n in factors)
        assert len(dict(polynomial)) == len(polynomial)
        for key, multiplier in normalized_orbit(tuple(left), tuple(right), polynomial).items():
            trial[key] += value * multiplier
    trial = {key: value for key, value in trial.items() if value}
    comm = commutator(trial, p, q)
    comm[target] -= q * scale
    numerator = sum(value**2 * prod(factorial(n) for _, n in factors)
                    for (_, _, factors), value in comm.items())
    norm = Fraction(numerator, (q * scale)**2)
    assert (norm * 10**8).__ceil__() == reported
    assert (norm * 10**10).__floor__() < 100 * reported
    print(p, q, len(rows), len(trial), numerator, (q * scale)**2,
          (norm * 10**8).__ceil__())

# The current trial checker sums term squares separately. Verify its JSON has
# distinct orthogonal basis terms in every witness.
for p, q in [(2309, 1000), (4, 1), (6, 1), (8, 1), (10, 1)]:
    rows = loads((source_dir / f"current_{p}_{q}.json").read_text())
    keys = [(tuple(x), tuple((tuple(s), k) for s, k in m)) for (x, m), _ in rows]
    assert len(set(keys)) == len(keys)
    assert all(len(dict(m)) == len(m) and tuple(sorted(m)) == m for _, m in keys)
    print("current distinct basis", p, q, len(keys))
