"""Exact joint-energy moments from the locality of product Legendre chaos."""
from collections import Counter, defaultdict
from functools import lru_cache
import json
from math import comb, factorial
from pathlib import Path

from flint import fmpq as Q, fmpq_mat, fmpq_poly, arb, arb_mat

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent.parent
TAYLOR = json.loads((BENCH / "methods/M04_time_series/taylor.json").read_text())


def escape_coeff(w, radius, degree):
    return sum((Q(row["coefficients"][(degree - row["h"]) // 2])
                * Q(w, 2)**(degree - row["h"]) for row in TAYLOR
                if row["R"] == radius and 0 <= degree - row["h"] <= row["D"]), Q(0))


def gap_moments(w, n=11):
    """Moments of the normalized, squared energy difference (M04)."""
    return [Q(1)] + [
        (-1)**(k + 1) * factorial(2*k) * escape_coeff(w, 0, 2*k) / (8+w)**(2*k)
        for k in range(1, n+1)
    ]


def orbit(x, y):
    return max(abs(x), abs(y)), min(abs(x), abs(y))


def box_pairs(radius):
    box = [(x, y) for x in range(-radius, radius+1) for y in range(-radius, radius+1)]
    return (Counter({(0, 0): 1}), Counter(orbit(*site) for site in box),
            Counter(orbit(x-u, y-v) for x, y in box for u, v in box))


class JointMoments:
    def __init__(self, path, w):
        self.w = w
        self.raw = defaultdict(Q)
        self.cost = {}
        with path.open() as stream:
            _, scale = next(stream).strip().split(",")
            scale = Q(scale)*(8+w)
            for line in stream:
                tag, *entries = line.strip().split(",")
                if tag == "cost":
                    level, count, elapsed = entries
                    self.cost[int(level)] = int(count), float(elapsed)
                    continue
                a, b, x, y, den = map(int, entries[:5])
                multiplicity = len({(i*x, j*y) for i in (-1, 1) for j in (-1, 1)}
                                   | {(i*y, j*x) for i in (-1, 1) for j in (-1, 1)})
                self.raw[a, b, x, y] += Q(entries[5]) / (den*multiplicity)
        self.max_degree = max(self.cost)
        self.raw = {key: value/scale**(key[0]+key[1]) for key, value in self.raw.items()}

    @lru_cache(maxsize=None)
    def local(self, a, b, dx, dy):
        """Moment of X^a Z^b, where X=(H_L-H_R)/(8+W), Z=(H_L+H_R)/(8+W)."""
        if a % 2 or b % 2:
            return Q(0)
        assert a + b <= self.max_degree
        return sum(((-1)**(a-i) * comb(a, i)*comb(b, j)
                    * self.raw.get((*sorted((i+j, a+b-i-j)), dx, dy), Q(0))
                    for i in range(a+1) for j in range(b+1)), Q(0))

    def matrix(self, radius):
        pairs = box_pairs(radius)

        @lru_cache(maxsize=None)
        def entry(a, b, i, j):
            return sum((count*self.local(a, b, dx, dy)
                        for (dx, dy), count in pairs[i+j].items()), Q(0))

        return entry

    def validate(self):
        for k, expected in enumerate(gap_moments(self.w, self.max_degree//2)):
            assert self.local(2*k, 0, 0, 0) == expected
        mixed_box = self.matrix(3)
        for degree in range(2, self.max_degree+1, 2):
            coefficient = ((-1)**(degree//2+1) * (8+self.w)**degree
                           * mixed_box(degree, 0, 0, 1) / factorial(degree))
            assert coefficient == escape_coeff(self.w, 3, degree)


def stationary_gram(entry, n, size, joint):
    """Exact Schur complement and independently checked polynomial matrix dual."""
    # The zero terms include all test monomials vanishing on X=0 in this parity sector.
    # Odd powers of X or Z are orthogonal to the retained constant block.
    monomials = [(a, b, i) for a in range(2, n+1, 2)
                 for b in range(0, n-a+1, 2) if joint or b == 0
                 for i in range(size)]
    constant = [(0, 0, i) for i in range(size)]
    tests = constant + monomials

    def gram(first, second):
        a, b, i = first
        c, d, j = second
        value = entry(a+c, b+d, i, j)
        if n % 2:
            value -= entry(a+c+2, b+d, i, j)
        return value

    full = fmpq_mat([[gram(first, second) for second in tests] for first in tests])
    base = fmpq_mat([[full[i, j] for j in range(size)] for i in range(size)])
    if not monomials:
        return base
    nonzero = range(size, len(tests))
    h = fmpq_mat([[full[i, j] for j in nonzero] for i in nonzero])
    b = fmpq_mat([[full[i, j] for j in range(size)] for i in nonzero])
    coefficients = h.solve(-b)
    assert h*coefficients + b == fmpq_mat(len(monomials), size)
    dual = fmpq_mat([[Q(i == j) if i < size else coefficients[i-size, j]
                      for j in range(size)] for i in range(len(tests))])
    result = dual.transpose()*full*dual
    assert result == base+b.transpose()*coefficients
    return result


def scalar_entry(moments):
    def entry(a, b, i, j):
        assert b == i == j == 0
        return moments[a//2]
    return entry


def filter_polynomial(moments, n):
    """Best scalar stationary filter h(y)=(1-y)^(n mod 2) p(y)^2."""
    d = n//2

    def local(k):
        return moments[k] - (moments[k+1] if n % 2 else Q(0))

    coefficients = []
    if d:
        h = fmpq_mat([[local(i+j) for j in range(1, d+1)] for i in range(1, d+1)])
        c = h.solve(fmpq_mat([[-local(i)] for i in range(1, d+1)]))
        coefficients = [c[i, 0] for i in range(d)]
    squared = fmpq_poly([Q(1), *coefficients])**2
    return squared*fmpq_poly([1, -1]) if n % 2 else squared


def integrate(poly, moments):
    return sum((c*m for c, m in zip(poly, moments)), Q(0))


def principal(moments, lobatto):
    """M17 principal rules for an odd number of moments (plus normalization)."""
    n = len(moments)-1
    assert n % 2
    endpoints = [0, 1] if lobatto else []
    degree = (n+1-len(endpoints))//2
    weight = fmpq_poly([0, 1, -1] if lobatto else [1])
    h = [integrate(fmpq_poly([0]*j+[1])*weight, moments) for j in range(2*degree)]
    matrix = fmpq_mat([[h[i+j] for j in range(degree)] for i in range(degree)])
    c = matrix.solve(fmpq_mat([[-h[i+degree]] for i in range(degree)]))
    p = fmpq_poly([c[i, 0] for i in range(degree)]+[Q(1)])
    roots = p.numer().complex_roots()
    assert len(roots) == degree
    assert all(m == 1 and x.imag.is_zero() and 0 < x.real < 1 for x, m in roots)
    nodes = [x.real for x, _ in roots] + [arb(x) for x in endpoints]
    values = arb_mat([[x**i if i else arb(1) for x in nodes] for i in range(len(nodes))])
    vector = values.solve(arb_mat([[arb(x)] for x in moments[:len(nodes)]]))
    weights = [vector[i, 0] for i in range(len(nodes))]
    assert all(w > 0 for w in weights)
    assert all(sum(w*x**j if j else w for x, w in zip(nodes, weights)).contains(arb(mu))
               for j, mu in enumerate(moments))
    return nodes, weights


def derivative_sign(n, z):
    """Certified sign of (-1)^n times the nth derivative of cos(z sqrt(y))."""
    degree = 31  # Odd truncation lower-bounds the decreasing alternating tail.
    scaled = [Q(1)]
    for k in range(1, degree+1):
        scaled.append(-scaled[-1]*z*z / (2*k*(2*n+2*k-1)))
    assert z*z < 2*(degree+2)*(2*n+2*degree+3)
    bernstein = [sum(scaled[k]*Q(comb(j, k), comb(degree, k)) for k in range(j+1))
                 for j in range(degree+1)]
    def positive(values, depth):
        if min(values) > 0:
            return True
        if depth == 0 or min(values[0], values[-1]) <= 0:
            return False
        left, right = [values[0]], [values[-1]]
        while len(values) > 1:
            values = [(a+b)/2 for a, b in zip(values, values[1:])]
            left.append(values[0])
            right.append(values[-1])
        return positive(left, depth-1) and positive(right[::-1], depth-1)

    return positive(bernstein, 7)
