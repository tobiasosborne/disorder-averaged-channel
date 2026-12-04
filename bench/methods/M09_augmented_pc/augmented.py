"""Reachable-state polynomial chaos for the 2D Anderson model."""
from __future__ import annotations

from array import array
from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from functools import lru_cache
from math import ceil, factorial
from time import perf_counter

from flint import arb, ctx
import numpy as np
from scipy.sparse import csr_matrix

ctx.prec = 100
UNIT = 2.0 ** -53
TINY = arb("1e-280")
MAX_STATES = 450_000
MAX_FLUX_CELLS = 44_000_000


@dataclass
class Graph:
    interior: tuple
    boundary: tuple
    radii: np.ndarray
    states: list
    transforms: tuple
    orbit_sizes: np.ndarray
    degrees: np.ndarray
    depth_counts: list
    cut_counts: tuple

    @property
    def size(self):
        return len(self.radii)


class BudgetExceeded(Exception):
    pass


def build_graph(p, depth, dist, active=True, dimer=False, symmetry=True):
    """Build the compressed Hamiltonian and its coupling to all omitted neighbours."""
    stride = 2 * depth + 3
    origin = (depth + 1) * (stride + 1)
    if dimer or not symmetry:
        transforms = (tuple(range(stride * stride)),)
    else:
        def transformed(swap, sx, sy):
            output = []
            for site in range(stride * stride):
                x, y = divmod(site, stride)
                x, y = x - depth - 1, y - depth - 1
                if swap:
                    x, y = y, x
                output.append(origin + sx * x * stride + sy * y)
            return tuple(output)

        transforms = tuple(transformed(swap, sx, sy) for swap in (False, True)
                           for sx in (1, -1) for sy in (1, -1))
    site_images = [tuple(transform[site] for transform in transforms)
                   for site in range(stride * stride)]
    min_images = [min(images) for images in site_images]
    minimizing = [tuple(transforms[i] for i, image in enumerate(images) if image == min_image)
                  for images, min_image in zip(site_images, min_images, strict=True)]

    def canonical(site, config):
        if not config:
            return min_images[site], ()
        options = minimizing[site]
        if len(options) == 1:
            transform = options[0]
            best = (config if transform is transforms[0] else
                    tuple(sorted(transform[position] for position in config)))
        else:
            best = min(config if transform is transforms[0] else
                       tuple(sorted(transform[position] for position in config))
                       for transform in options)
        return min_images[site], best

    def orbit_size(state):
        site, config = state
        options = minimizing[site]
        if not config or len(options) == 1:
            return len(transforms) // len(options)
        stabilizer = sum(transform is transforms[0] or
                         tuple(sorted(transform[position] for position in config)) == config
                         for transform in options)
        return len(transforms) // stabilizer

    def transitions(state):
        site, config = state
        if dimer:
            yield (2 * origin + 1 - site, config), 0
        else:
            for neighbour in (site - stride, site + stride, site - 1, site + 1):
                yield canonical(neighbour, config), 0
        if active:
            start = bisect_left(config, site)
            degree = bisect_right(config, site) - start
            if degree:
                yield canonical(site, config[:start] + config[start + 1:]), degree
            if dist == "uniform" or degree == 0:
                yield canonical(site, config[:start] + (site,) + config[start:]), degree + 1

    states = [(origin, ())]
    index = {states[0]: 0}
    end = 0
    depth_counts = [1]
    for _ in range(depth):
        stop = len(states)
        for i in range(end, stop):
            for target, _ in transitions(states[i]):
                if len(target[1]) <= p and target not in index:
                    if len(states) >= MAX_STATES:
                        raise BudgetExceeded(f"basis exceeded {MAX_STATES:,} states")
                    index[target] = len(states)
                    states.append(target)
        end = stop
        depth_counts.append(len(states))

    interior = (array("i", [0]), array("i"), array("b"), array("b"))
    boundary = (array("i", [0]), array("i"), array("b"), array("b"))
    orbit_sizes = np.array([orbit_size(state) for state in states], dtype=np.int8)
    omitted_sizes = array("b")
    omitted = {}
    cut_counts = [0, 0]
    for state in states:
        edges = {}
        for edge in transitions(state):
            edges[edge] = edges.get(edge, 0) + 1
        source_size = orbit_sizes[index[state]]
        for (target, order), multiplicity in edges.items():
            neighbour = index.get(target)
            if neighbour is None:
                if target not in omitted:
                    omitted[target] = len(omitted)
                    omitted_sizes.append(orbit_size(target))
                cut_counts[int(len(target[1]) > p)] += 1
                matrices = boundary
                neighbour = omitted[target]
                target_size = omitted_sizes[neighbour]
            else:
                matrices = interior
                target_size = orbit_sizes[neighbour]
            _, indices, orders, factors = matrices
            indices.append(neighbour)
            orders.append(order)
            # Encode multiplicity and log2 orbit-size ratio into a small lookup table index.
            shift = int(source_size).bit_length() - int(target_size).bit_length()
            factors.append(7 * (multiplicity - 1) + shift + 3)
        for pointers, indices, _, _ in (interior, boundary):
            pointers.append(len(indices))
    n_omitted = len(omitted)
    del omitted, index

    degrees = np.empty(len(states), dtype=np.int8)
    radii = np.empty(len(states), dtype=np.int16)
    for i, (site, config) in enumerate(states):
        x, y = divmod(site, stride)
        radii[i] = max(abs(x - depth - 1), abs(y - depth - 1))
        degrees[i] = len(config)

    def buffered(matrix, columns):
        return (*[np.asarray(part) for part in matrix], columns)

    return Graph(buffered(interior, len(states)), buffered(boundary, n_omitted),
                 radii, states, transforms, orbit_sizes, degrees, depth_counts,
                 tuple(cut_counts))


def upper(value):
    """Outward binary64 endpoint for a finite Arb ball."""
    return float(np.nextafter(float(value.upper()), np.inf))


def lower(value):
    return float(np.nextafter(float(value.lower()), -np.inf))


def relative_float(value):
    midpoint = float(value.mid())
    if not abs(arb(midpoint) - value) <= abs(value) * (2 * UNIT) + TINY:
        raise ArithmeticError("coefficient conversion exceeded its enclosure")
    return midpoint


def multipliers(W, dist, last_degree):
    result = [arb(-1)]
    for n in range(1, last_degree + 1):
        alpha = arb(W) * n / (2 * arb(4 * n * n - 1).sqrt())
        if dist == "bernoulli":
            assert n == 1
        result.append(alpha)
    return result


def make_matrices(graph, W, dist, a):
    last_degree = max(int(graph.interior[2].max(initial=0)),
                      int(graph.boundary[2].max(initial=0)))
    multipliers_exact = multipliers(W, dist, last_degree)

    def make(spec, divisor):
        pointers, indices, orders, factors, columns = spec
        orbit_factors = [multiplicity * (arb(2) ** shift).sqrt()
                         for multiplicity in range(1, 5) for shift in range(-3, 4)]
        values = np.array([[relative_float(coefficient * factor / divisor)
                            for factor in orbit_factors] for coefficient in multipliers_exact])
        return csr_matrix((values[orders, factors], indices, pointers), shape=(graph.size, columns))

    return make(graph.interior, a), make(graph.boundary, 1).T.tocsr()


def tail(z, order):
    """Chebyshev tail via the factorial envelope for integer-order Bessel J."""
    q = z / (2 * (order + 2))
    if not q < 1:
        raise ValueError("tail requires order + 2 > z/2")
    return 2 * (z / 2) ** (order + 1) / factorial(order + 1) / (1 - q)


def choose_order(a, t):
    for order in range(max(1, ceil(a * t / 2)), 513):
        if tail(arb(a) * t, order) < arb("1e-13"):
            return order
    raise BudgetExceeded("Chebyshev order exceeds 512")


def power_error(order):
    # Recurrence error from local residuals propagated by second-kind Chebyshev polynomials.
    return arb(200 * UNIT) * (order + 1) ** 2


def coefficients(z, order):
    return tuple(((-1) ** (k // 2)) * (2 if k else 1) * z.bessel_j(k)
                 for k in range(order + 1))


@lru_cache(maxsize=32)
def coefficient_schedule(a, t, order):
    coeff = coefficients(arb(a) * t, order)
    rounded = np.array([float(c.mid()) for c in coeff])
    err = tail(arb(a) * t, order)
    for k, (ball, value) in enumerate(zip(coeff, rounded, strict=True)):
        err += abs(ball) * power_error(k) + 2 * abs(ball - arb(value))
    # Terms multiply vectors of norm <= 2 and are summed in index order.
    err += 2 * rounding(order + 1) * sum(abs(arb(c)) for c in rounded) + TINY
    return rounded, arb(err.upper())


def rounding(length):
    # Upper bound on gamma_(2 * length), for any reduction ordering.
    assert 4 * length * UNIT < 0.01
    return arb(4 * length * UNIT)


def flux_gram(moments):
    """Enclose all exact dot products of the computed flux vectors."""
    output = []
    gamma = rounding(moments.shape[1])
    for vectors in (moments[::2], moments[1::2]):
        gram = vectors @ vectors.T
        norms = [((arb(float(value)) + TINY) / (1 - gamma)).sqrt()
                 for value in gram.diagonal()]
        output.append([
            [(i, j, (1 if i == j else 2) *
              (arb(float(gram[i, j])) + arb(0, (gamma * norms[i] * norms[j] + TINY).upper())))
             for j in range(i + 1)]
            for i in range(len(gram))
        ])
    return tuple(output)


@lru_cache(maxsize=1)
def quadrature():
    return [arb.legendre_p_root(8, j, weight=True) for j in range(8)]


def flux_error(gram, a, t, order):
    """Upper bound on integrated boundary norm, including quadrature and roundoff."""
    panels = ceil(a * t / 2)
    h = arb(t) / panels
    remainder = h ** 17 * arb(factorial(8)) ** 4 / (17 * factorial(16) ** 3)
    remainder *= arb(a) ** 2 * (2 * arb(a)) ** 16
    max_tail = tail(arb(a) * t, order)
    if not gram:
        return arb(0)

    error = arb(0)
    for i in range(panels):
        # Minkowski on each panel: separate exact-flux quadrature samples and their errors.
        sample_sq = arb(0)
        sample_error_sq = arb(0)
        for node, weight in quadrature():
            time = h * (arb(i) + (1 + node) / 2)
            coef = coefficients(arb(a) * time, order)
            approx_sq = arb(0)
            for block, vals in zip(gram, (coef[::2], coef[1::2]), strict=True):
                for row in block[:len(vals)]:
                    for m, n, value in row:
                        approx_sq += vals[m] * vals[n] * value
            sample_sq += weight * approx_sq.upper()
            sample_error = arb(a) * (max_tail + sum(
                abs(c) * (power_error(k) + 64 * UNIT)
                for k, c in enumerate(coef)
            )) + TINY
            sample_error_sq += weight * sample_error ** 2
        panel_norm = (h / 2 * sample_sq).upper().sqrt()
        panel_error = (h / 2 * sample_error_sq).sqrt()
        error += h.sqrt() * ((panel_norm + panel_error) ** 2 + remainder).sqrt()
    return arb(error.upper())


def split_projection_error(W, a, t, p, depth):
    """Independent degree-crossing bound plus graph-polynomial locality."""
    time = arb(t)
    degree_error = (arb(W) * time / (2 * arb(3).sqrt())) ** (p + 1) / factorial(p + 1)
    if depth + 2 <= a * t / 2:
        return arb(2)
    return degree_error + 2 * tail(arb(a) * time, depth)


def propagate(graph, W, dist, times):
    a = 4 + W / 2
    orders = [choose_order(a, time) for time in times]
    order = max(orders)
    if graph.boundary[-1] * (order + 1) > MAX_FLUX_CELLS:
        raise BudgetExceeded("flux moments exceed the memory budget")

    started = perf_counter()
    H, B = make_matrices(graph, W, dist, a)
    if B.shape[0]:
        boundary_moments = np.empty((order + 1, B.shape[0]))
    else:
        boundary_moments = None
    schedules = [coefficient_schedule(a, t, k) for t, k in zip(times, orders, strict=True)]
    estimates = np.zeros((len(times), 2, graph.size))
    prev = np.zeros(graph.size)
    prev[0] = 1.0
    curr = H @ prev
    for k in range(order + 1):
        if boundary_moments is not None:
            boundary_moments[k] = B @ prev
        for i, (weights, _) in enumerate(schedules):
            if k < len(weights):
                estimates[i, k % 2] += weights[k] * prev
        if k != order:
            prev, curr = curr, 2 * (H @ curr) - prev
    recurrence_s = perf_counter() - started
    grams = flux_gram(boundary_moments) if boundary_moments is not None else ()
    del boundary_moments
    gram_s = perf_counter() - started - recurrence_s
    return a, orders, estimates, schedules, grams, recurrence_s, gram_s


def squared_norm(real, imag):
    nominal = float(real @ real + imag @ imag)
    gamma = rounding(len(real) + 1)
    value = arb(nominal)
    return nominal, value / arb(1, gamma.upper()) + arb(0, TINY)


def probability_interval(graph, estimate, R, err, eval_error):
    """Combine norm intervals for escape and its complement with trace distance."""
    outside = graph.radii > R
    escape, esc = squared_norm(*estimate[:, outside])
    _, inside = squared_norm(*estimate[:, ~outside])
    # The upper endpoint can be very slightly negative only for an invalid norm enclosure.
    e_hi, i_hi = esc.upper().sqrt(), inside.upper().sqrt()
    e_lo = esc.lower().sqrt() if esc.lower() > 0 else arb(0)
    i_lo = inside.lower().sqrt() if inside.lower() > 0 else arb(0)
    total = err + eval_error
    e_min = (e_lo - total).max(0) ** 2
    i_min = (i_lo - total).max(0) ** 2
    e_max = (e_hi + total) ** 2
    i_max = (i_hi + total) ** 2
    # Compare exact unit vectors through trace distance, and the approximation through
    # the operator norm of the probability projector.
    trace = err + eval_error * (2 + eval_error)
    lo = max(0.0, lower(e_min), lower(1 - i_max), lower(esc - trace))
    hi = min(1.0, upper(e_max), upper(1 - i_min), upper(esc + trace))
    return escape, lo, hi


def diagnostic_layout(graph):
    """Expand symmetry orbits only for the particle–disorder Schmidt experiment."""
    count = int(graph.orbit_sizes.sum())
    indices = np.empty((3, count), dtype=np.int32)
    sites, configs = {}, {}
    offset = 0
    for i, (site, config) in enumerate(graph.states):
        images = {(transform[site], tuple(sorted(transform[j] for j in config)))
                  for transform in graph.transforms}
        assert len(images) == graph.orbit_sizes[i]
        for x, occupation in sorted(images):
            indices[:, offset] = i, sites.setdefault(x, len(sites)), configs.setdefault(occupation, len(configs))
            offset += 1
    scales = 1 / np.sqrt(graph.orbit_sizes)
    return indices, scales


def configuration_diagnostics(graph, estimate, layout):
    weights = estimate[0] ** 2 + estimate[1] ** 2
    (orbits, sites, configs), scales = layout
    amp = (estimate[0] + 1j * estimate[1]) * scales
    amplitude = csr_matrix((amp[orbits], (sites, configs)))
    populations = np.bincount(configs, weights=weights[orbits] * scales[orbits] ** 2)
    populations = populations[populations > 0]
    populations /= populations.sum()
    shannon = -float(populations @ np.log(populations))
    degree_pops = np.bincount(graph.degrees, weights=weights)

    rho = (amplitude @ amplitude.conj().T).toarray()
    eigenvalues = np.linalg.eigvalsh(rho)[::-1]
    eigenvalues = eigenvalues[eigenvalues > 0]
    eigenvalues /= eigenvalues.sum()
    entropy = -float(eigenvalues @ np.log(eigenvalues))
    rank99 = int(np.searchsorted(np.cumsum(eigenvalues), 0.99) + 1)
    return dict(configs=amplitude.shape[1], config_entropy=shannon, effective_configs=float(np.exp(shannon)),
                schmidt_entropy=entropy, rank99=rank99, vacuum=float(degree_pops[0]),
                highest_degree=float(degree_pops[-1]))
