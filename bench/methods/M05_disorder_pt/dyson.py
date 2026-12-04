"""Uniform-disorder Dyson coefficients for the infinite square lattice."""
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import ceil, factorial
from time import perf_counter

import numpy as np
from flint import arb
from numba import njit
from scipy.special import jv, roots_jacobi, roots_legendre


RADII = (0, 3, 10)
PAIRINGS = ((0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 0))
UNIT_ROUNDOFF = arb(2) ** -53


def gamma(operations):
    ku = operations * UNIT_ROUNDOFF
    return ku / (1 - ku)


def legendre(q):
    nodes, weights = roots_legendre(q)
    return 0.5 * (1 + nodes), 0.5 * weights


def second(t, q=None, lattice=None):
    """Fast order two. Returns P0, positive self-energy and vertex integrals, D."""
    q = q or max(16, ceil(5 * t) + 10)
    rmax = max(RADII)
    lattice = lattice or max(rmax, ceil(2 * t + 10 * (2 * t + 1) ** (1 / 3) + 12))
    x = np.arange(-rmax, rmax + 1)
    z = np.arange(-lattice, lattice + 1)
    u, w = legendre(q)
    w *= t
    u *= t
    base = jv(x, 2 * t)
    gap_kernel = (t - u) * jv(0, 2 * u) ** 2
    overlap = jv(x, 2 * (t - u[:, None])) * base
    self_energy = [
        2 * np.dot(w * gap_kernel, overlap[:, abs(x) <= r].sum(axis=1) ** 2)
        for r in RADII
    ]
    incoming = jv(z, 2 * u[:, None])
    outgoing = jv(np.arange(-lattice, lattice + rmax + 1), 2 * (t - u[:, None]))
    vertex = np.zeros(len(RADII))
    endpoint_sum = np.zeros((q, q))
    for endpoint in range(rmax + 1):
        block = incoming * outgoing[:, endpoint + lattice - z]
        endpoint_sum += (1 if endpoint == 0 else 2) * (block @ block.T)
        if endpoint in RADII:
            vertex[RADII.index(endpoint)] = w @ (endpoint_sum ** 2) @ w
    free = np.asarray([np.sum(base[abs(x) <= r] ** 2) ** 2 for r in RADII])
    return free, np.asarray(self_energy), vertex, np.dot(w, gap_kernel)


@lru_cache(maxsize=None)
def simplex_rule(q, j, t):
    """Probability rule for j*u**(j-1) du on [0,1], with a verified defect."""
    nodes, weights = roots_jacobi(q, 0, j - 1)
    nodes = (1 + nodes) / 2
    weights = weights * (j / 2**j)
    fs = [2 * Fraction(float(x)) - 1 for x in nodes]
    ws = list(map(Fraction, map(float, weights)))
    mass = sum(ws)
    assert all(0 <= x <= 1 for x in nodes) and min(ws) > 0
    assert mass < 1 + Fraction(1, 10**12)
    deviations = []
    for k in range(2 * q):
        # Integrate s^k times j*(1+s)^(j-1)/2^j on [-1,1].
        exact = sum(
            (Fraction(j * factorial(j - 1), 2**j * factorial(l) * factorial(j - 1 - l))
             * Fraction(2, k + l + 1))
            for l in range(j) if (k + l) % 2 == 0
        )
        residual = abs(exact - sum(w * s**k for s, w in zip(fs, ws)))
        deviations.append(arb(residual.numerator) / residual.denominator)
    a = 4 * arb(t)
    degree = 2 * q
    defect = sum(d * a**k / factorial(k) for k, d in enumerate(deviations))
    defect += (1 + arb(mass.numerator) / mass.denominator) * a**degree / factorial(degree)
    return nodes, weights, defect


def lattice_error(t, cutoff, order):
    """Loss from projections at the disorder vertices, per normalized graph."""
    distance = arb(cutoff + 1)
    if distance <= 2 * arb(t):
        return arb(2 * order)
    tilt = (distance / (2 * arb(t))).acosh()
    return 2 * order * (2 * arb(t) * tilt.sinh() - distance * tilt).exp()


def configure(t, level):
    goal = arb("2e-8") if level == "standard" else arb("1e-9")
    q = 3
    while not sum(simplex_rule(q, j, t)[2] for j in range(1, 5)) <= goal:
        q += 1
    cutoff = 2
    while not lattice_error(t, cutoff, 4) <= goal:
        cutoff += 1
    return q, cutoff


def branch_rule(t, q, n):
    """Stick breaking: event time j equals t*u[j]*...*u[n-1]."""
    if n == 0:
        return np.array([[t]]), np.ones((1, 0))
    rules = [simplex_rule(q, j, t) for j in range(1, n + 1)]
    grid = np.indices((q,) * n).reshape(n, -1).T
    nodes = np.column_stack([rule[0][grid[:, k]] for k, rule in enumerate(rules)])
    weights = np.column_stack([rule[1][grid[:, k]] for k, rule in enumerate(rules)])
    times = t * np.cumprod(nodes[:, ::-1], axis=1)[:, ::-1]
    return np.diff(times, prepend=0, append=t), weights


@njit
def bessel_table(durations, max_distance):
    """Fixed series of 32 terms, certified for the short-time implementation."""
    out = np.empty((len(durations), 2 * max_distance + 1))
    for i, duration in enumerate(durations):
        leading = 1.0
        for distance in range(max_distance + 1):
            term = leading
            total = term
            for m in range(1, 32):
                term *= (-duration * duration) / (m * (m + distance))
                total += term
            out[i, max_distance + distance] = total
            out[i, max_distance - distance] = total if distance % 2 == 0 else -total
            leading *= duration / (distance + 1)
    return out


def edge_groups(a, b, partition):
    """Group Bessel factors by the two vertex coordinates they depend on."""
    groups = [[] for _ in range(4)]
    # 0: origin, 1: endpoint, 2/3: disorder vertices.
    # Loops and edges 0<->1 do not depend on either disorder coordinate.
    for branch, length, offset in ((0, a, 0), (1, b, a)):
        vertices = (0,) + tuple(2 + p for p in partition[offset:offset + length]) + (1,)
        for k, (src, dst) in enumerate(zip(vertices, vertices[1:])):
            if src == dst or max(src, dst) == 1:
                group = 0
            elif min(src, dst) <= 1:
                group = max(src, dst) - 1
            else:
                group = 3
            groups[group].append((branch, k, src, dst))
    return np.asarray(
        [(g, *edge) for g, edges in enumerate(groups) for edge in edges], dtype=np.int64
    ).reshape(-1, 5)


@njit
def pairwise_rows(values):
    """Sum a tensor rule with a fixed binary tree."""
    n = len(values)
    while n > 1:
        for i in range(n // 2):
            values[i] = values[2 * i] + values[2 * i + 1]
        if n % 2:
            values[n // 2] = values[n - 1]
        n = (n + 1) // 2
    return values[0]


@njit
def graph_integral(table, left, right, wa, wb, edges, blocks, cutoff, radii):
    """Contract the one-dimensional graph; square it for the square lattice."""
    offset = table.shape[1] // 2
    side = 2 * cutoff + 1
    maximum_r = radii[-1]
    values = np.empty((len(left) * len(right), len(radii)))
    couplings = np.empty(4 * cutoff + 1)
    factors = np.empty((2, side))
    coordinates = np.zeros(4, dtype=np.int64)
    row_idx = np.empty(len(edges), dtype=np.int64)
    for i in range(len(left)):
        left_weight = 1.0
        for weight in wa[i]:
            left_weight *= weight
        for j in range(len(right)):
            weight = left_weight
            for w in wb[j]:
                weight *= w
            for edge in range(len(edges)):
                _, branch, segment, _, _ = edges[edge]
                row_idx[edge] = left[i, segment] if branch == 0 else right[j, segment]
            if blocks == 2:
                for diff in range(-2 * cutoff, 2 * cutoff + 1):
                    coordinates[2] = 0
                    coordinates[3] = diff
                    coupling = 1.0
                    for edge in range(len(edges)):
                        group, _, _, src, dst = edges[edge]
                        if group == 3:
                            coupling *= table[row_idx[edge], offset + coordinates[dst] - coordinates[src]]
                    couplings[2 * cutoff + diff] = coupling
            endpoint_sum = 0.0
            radius_index = 0
            # Reflection symmetry makes the complete one-dimensional x sum even.
            for x in range(maximum_r + 1):
                coordinates[1] = x
                constant = 1.0
                for edge in range(len(edges)):
                    group, _, _, src, dst = edges[edge]
                    if group == 0:
                        constant *= table[row_idx[edge], offset + coordinates[dst] - coordinates[src]]
                for block in range(blocks):
                    for y in range(-cutoff, cutoff + 1):
                        coordinates[block + 2] = y
                        factor = 1.0
                        for edge in range(len(edges)):
                            group, _, _, src, dst = edges[edge]
                            if group == block + 1:
                                factor *= table[row_idx[edge], offset + coordinates[dst] - coordinates[src]]
                        factors[block, y + cutoff] = factor
                if blocks == 2:
                    total = 0.0
                    for y in range(side):
                        subtotal = 0.0
                        for z in range(side):
                            subtotal += factors[1, z] * couplings[2 * cutoff + z - y]
                        total += factors[0, y] * subtotal
                elif blocks == 1:
                    total = 0.0
                    for y in range(side):
                        total += factors[0, y]
                else:
                    total = 1.0
                endpoint_sum += (1 if x == 0 else 2) * constant * total
                if x == radii[radius_index]:
                    values[i * len(right) + j, radius_index] = weight * endpoint_sum**2
                    radius_index += 1
    return pairwise_rows(values)


@dataclass
class Graph:
    order: int
    left: int
    right: int
    name: str
    components: np.ndarray
    defect: arb
    wall: float


def arithmetic_error(t, q, cutoff, distance, order):
    """Bound the floating error of a normalized graph, prior to time prefactors."""
    t = arb(t)
    # Error in segment lengths via at most four products and one subtraction.
    duration_error = 16 * UNIT_ROUNDOFF * t + arb("1e-290")
    s = t + duration_error
    entry_error = (
        2 * duration_error
        + gamma(500 + 4 * distance) * (2 * s).exp()
        + s.exp() * (s**32 / factorial(32))**2 / (1 - (s / 33)**2)
        + arb("1e-290")
    )
    sites = 2 * max(cutoff, max(RADII)) + 1
    operator_error = sites * entry_error
    mass = arb("1.000000000001") ** order
    table_error = mass * ((1 + operator_error)**(2 * (order + 2)) - 1)
    # Each absolute kernel is dominated by exp(s*A_1D) plus its entry error.
    # Unfolded contraction has two dimensions and total exact duration 2*t.
    abs_sum = (8 * t).exp() * (1 + operator_error)**(2 * (order + 2))
    operations = 4 * (2 * cutoff + 1 + max(RADII)) + 80 + order * q.bit_length()
    sum_error = mass * gamma(operations) * abs_sum + arb("1e-270")
    return table_error + sum_error


def certified_graphs(t, order, q, cutoff):
    """Evaluate every time split up to branch interchange and enclose each graph."""
    if not 0 < t <= 2 or not 1 <= q <= 32 or not 1 <= cutoff <= 80:
        raise ValueError("certified implementation supports 0 < t <= 2, q <= 32, cutoff <= 80")
    distance = max(2 * cutoff, cutoff + max(RADII))
    raw = [branch_rule(t, q, n) for n in range(order + 1)]
    unique, inverse = np.unique(np.concatenate([s.ravel() for s, _ in raw]), return_inverse=True)
    table = bessel_table(unique, distance)
    data = []
    start = 0
    for durations, weights in raw:
        stop = start + durations.size
        data.append((inverse[start:stop].reshape(durations.shape), weights))
        start = stop
    output = []
    for n in range(0, order + 1, 2):
        floating = arithmetic_error(t, q, cutoff, distance, n)
        spatial = lattice_error(t, cutoff, n)
        for a in range((n + 1) // 2, n + 1):
            b = n - a
            la, wa = data[a]
            lb, wb = data[b]
            defect = floating + spatial
            defect += arb("1.000000000001")**n * sum(
                simplex_rule(q, j, t)[2] for length in (a, b) for j in range(1, length + 1)
            )
            if n == 0:
                graphs = [("free", ())]
            elif n == 2:
                graphs = [("self" if b == 0 else "vertex", (0, 0))]
            else:
                contour = tuple(range(a)) + tuple(reversed(range(a, n)))
                graphs = [("k4", (0,) * n)]
                for partition in PAIRINGS:
                    pattern = tuple(partition[slot] for slot in contour)
                    cross = pattern[0] == pattern[2] and pattern[1] == pattern[3]
                    graphs.append(("cross" if cross else "other", partition))
            for name, partition in graphs:
                start = perf_counter()
                components = graph_integral(
                    table, la, lb, wa, wb, edge_groups(a, b, partition),
                    len(set(partition)), cutoff, np.asarray(RADII),
                )
                output.append(Graph(n, a, b, name, components, defect, perf_counter() - start))
    return output


def graph_factor(graph, t):
    """Real Dyson phase and branch multiplicity, including simplex volumes."""
    n, a, b = graph.order, graph.left, graph.right
    sign = (-1)**(n // 2 + b)
    return sign * (1 if a == b else 2) * arb(t)**n / (factorial(a) * factorial(b))


def bounded_probability(center, numeric_error, W, t, order):
    """Outward binary64 endpoints for the centered-projector Taylor estimate."""
    remainder = (arb(W) * arb(t))**(order + 2) / (2 * factorial(order + 2))
    error = numeric_error + remainder
    low = np.nextafter(float((center - error).lower()), -np.inf)
    high = np.nextafter(float((center + error).upper()), np.inf)
    return max(0.0, low), min(1.0, high), float(remainder)
