"""Exact moments, principal quadrature and Chebyshev coordinates."""
from functools import lru_cache
import json
from math import comb, factorial
from pathlib import Path

from flint import arb, arb_mat, ctx, fmpq as Q, fmpq_mat, fmpq_poly

ctx.prec = 192
ctx.threads = 1
BENCH = Path(__file__).resolve().parents[2]
M04 = BENCH / "methods/M04_time_series"
TAYLOR = json.loads((M04 / "taylor.json").read_text())


def gap_moments(w, n=11):
    """Moments of y = gap² / (8+W)²."""
    lam = Q(w, 2)
    result = [Q(1)]
    for k in range(1, n + 1):
        escape = sum(
            Q(row["coefficients"][k - row["h"] // 2]) * lam ** (2*k - row["h"])
            for row in TAYLOR
            if row["R"] == 0 and 0 <= 2*k - row["h"] <= row["D"]
        )
        result.append((-1)**(k + 1)*factorial(2*k)*escape / (8+w)**(2*k))
    return result


@lru_cache(maxsize=None)
def cheb_y(n):
    """T_k(2y-1), k=0,...,n."""
    x = fmpq_poly([-1, 2])
    polys = [fmpq_poly([1])]
    if n:
        polys.append(x)
    for _ in range(2, n + 1):
        polys.append(2*x*polys[-1] - polys[-2])
    return polys


def integrate(poly, moments):
    return sum((c*m for c, m in zip(poly, moments)), Q(0))


def solve_weights(nodes, moments):
    """Exact-node Vandermonde solve, with ball enclosures for algebraic nodes."""
    n = len(nodes)
    coordinate = [2*x - 1 for x in nodes]
    rows = [[arb(1) for _ in nodes]]
    if n > 1:
        rows.append(coordinate)
    for _ in range(2, n):
        rows.append([2*x*a-b for x, a, b in zip(coordinate, rows[-1], rows[-2])])
    rhs = arb_mat([[arb(integrate(p, moments))] for p in cheb_y(n-1)])
    weights = arb_mat(rows).solve(rhs)
    return [weights[i, 0] for i in range(n)]


def principal(moments, plus):
    """Principal representations extremizing the next monomial."""
    n = len(moments)-1
    if n % 2:
        endpoints = [0, 1] if plus else []
    else:
        endpoints = [int(plus)]
    degree = (n+1-len(endpoints))//2
    weight = fmpq_poly([1])
    for end in endpoints:
        weight *= fmpq_poly([1, -1] if end else [0, 1])
    h = [integrate(fmpq_poly([0]*j+[1])*weight, moments) for j in range(2*degree)]
    if degree:
        a = fmpq_mat([[h[i+j] for j in range(degree)] for i in range(degree)])
        c = a.solve(fmpq_mat([[-h[i+degree]] for i in range(degree)]))
        p = fmpq_poly([c[i, 0] for i in range(degree)] + [Q(1)])
        roots = p.numer().complex_roots()
        assert len(roots) == degree
        assert all(multiplicity == 1 and x.imag.is_zero() and 0 < x.real < 1
                   for x, multiplicity in roots)
        nodes = [x.real for x, _ in roots]
    else:
        nodes = []
    nodes += [arb(end) for end in endpoints]
    weights = solve_weights(nodes, moments)
    assert all(w > 0 for w in weights)
    # Orthogonality to degrees < degree implies polynomial exactness by division.
    # Check every moment as an additional independent guard against indexing errors.
    assert all(sum(w*x**j if j else w for x, w in zip(nodes, weights)).contains(arb(mu))
               for j, mu in enumerate(moments))
    return nodes, weights


def qvalue(rule, z):
    return sum(w*(z*x.sqrt()).cos() for x, w in zip(*rule))


def atom_max(moments):
    """Sharp maximum endpoint mass via Christoffel function/localizing weight."""
    n = len(moments)-1
    m = n//2 + 1
    local = [moments[i] - moments[i+1] if n % 2 else moments[i] for i in range(2*m-1)]
    gram = fmpq_mat([[local[i+j] for j in range(m)] for i in range(m)])
    inv0 = gram.solve(fmpq_mat([[int(i == 0)] for i in range(m)]))[0, 0]
    return 1 / inv0


def bernstein_positive(poly, upper, depth=0):
    """Prove positivity on [0, upper] with exact Bernstein coefficients."""
    degree = len(poly)-1
    scaled = [c*upper**k for k, c in enumerate(poly)]
    coeffs = [sum(scaled[k]*Q(comb(j, k), comb(degree, k)) for k in range(j+1))
              for j in range(degree+1)]

    def check(values, level):
        if min(values) > 0:
            return True
        if min(values[0], values[-1]) <= 0 or level == 0:
            return False
        left, right = [values[0]], [values[-1]]
        while len(values) > 1:
            values = [(a+b)/2 for a, b in zip(values, values[1:])]
            left.append(values[0])
            right.append(values[-1])
        return check(left, level-1) and check(right[::-1], level-1)

    return check(coeffs, depth)


@lru_cache(maxsize=None)
def derivative_positive(m, z, time_derivative=False):
    """Prove (-1)^m d_y^m cos(z sqrt(y)) [or its z-derivative] is positive."""
    # Odd truncation of the alternating series is a pointwise lower bound
    # once its terms decrease, which the ratio check guarantees in the tail.
    degree = 31
    coeffs = [Q(1)]
    for k in range(1, degree+1):
        coeffs.append(-coeffs[-1] / (2*k*(2*m+2*k-1)))
    ratio = z*z / (2*(degree+2)*(2*m+2*degree+3))
    if time_derivative:
        coeffs = [c*(m+k) for k, c in enumerate(coeffs)]
        ratio *= Q(m+degree+2, m+degree+1)
    return ratio < 1 and bernstein_positive(coeffs, z*z, depth=7)


@lru_cache(maxsize=None)
def derivative_limit(m, time_derivative=False):
    """A proved sufficient normalized time, rounded down to .01."""
    lo, hi = 0, 100*(m+15)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if derivative_positive(m, Q(mid, 100), time_derivative):
            lo = mid
        else:
            hi = mid
    return Q(lo, 100)
