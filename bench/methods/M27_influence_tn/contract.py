"""Contract finite-support influence networks in the Gauss frequency basis."""

from functools import lru_cache
from math import ceil, comb, factorial

import numpy as np
from flint import acb, acb_mat, arb, arb_mat
from numba import njit

U = arb(2)**-53
BLOCK = 256


def gamma(depth):
    nu = depth * U
    return nu / (1 - nu)


@lru_cache(maxsize=None)
def gauss_rule(W, q):
    """Check the conversion of the exact uniform Gauss rule to binary64."""
    nodes = np.empty(q)
    weights = np.empty(q)
    for i in range(q):
        root, weight = arb.legendre_p_root(q, i, weight=True)
        value = root * W / 2
        weight /= 2
        nodes[i] = float(value)
        weights[i] = float(weight)
        for enclosure, stored in ((value, nodes[i]), (weight, weights[i])):
            if not (abs(enclosure - arb(stored)).upper() <= 2 * U * abs(enclosure).lower()):
                raise ArithmeticError("Gauss conversion exceeds its allowance")
    return nodes, weights


@lru_cache(maxsize=None)
def time_polynomial(W, t):
    norm = arb(4) + arb(W) / 2
    pieces = 1
    while norm * arb(t) / pieces > 4:
        pieces *= 2
    h = t / pieces
    x = norm * arb(h)
    order = 0
    tail = x
    while tail.upper() > arb("8e-15"):
        order += 1
        tail *= x / (order + 1)
    scales = h / np.arange(1, order + 1)
    one_step_error = tail + gamma(16 * (order + 1)) * x.exp() + arb(2)**-950
    state_error = (1 + one_step_error)**pieces - 1
    return pieces, scales, state_error


def adjacency(graph):
    rows, _ = graph
    return [[(row >> column) & 1 for column in range(len(rows))] for row in rows]


@lru_cache(maxsize=None)
def neighbor_table(graph):
    neighbors = np.full((len(graph[0]), 4), -1, dtype=np.int64)
    for i, row in enumerate(adjacency(graph)):
        adjacent = [j for j, entry in enumerate(row) if entry]
        neighbors[i, :len(adjacent)] = adjacent
    return neighbors


def checked_complex(value):
    real, imag = float(value.real), float(value.imag)
    if any(abs(part - arb(rounded)).upper() > 2 * U
           for part, rounded in ((value.real, real), (value.imag, imag))):
        raise ArithmeticError("complex coefficient conversion exceeds its allowance")
    return complex(real, imag)


def split_coefficients(graph, W, t, q, steps):
    h = arb(t) / steps
    kinetic = acb_mat(adjacency(graph)) * acb(0, h)
    half, full = [(kinetic * scale).exp() for scale in (arb(1)/2, arb(1))]
    n = len(graph[0])
    matrices = [
        np.array([[checked_complex(matrix[i, j]) for j in range(n)] for i in range(n)])
        for matrix in (half, full)
    ]
    phases = np.array([
        checked_complex(acb(0, -h * W * arb.legendre_p_root(q, i) / 2).exp())
        for i in range(q)
    ])
    kinetic_error = 2 * n * gamma(16*(n + 1)) + arb(2)**-950
    phase_error = 2 * gamma(32) + arb(2)**-950
    error = (1 + kinetic_error)**(steps + 1) * (1 + phase_error)**steps - 1
    return phases, *matrices, error


@njit
def time_action(state, onsite, neighbors, pieces, scales, term, work):
    for piece in range(pieces):
        term[:] = state
        for scale in scales:
            for site in range(len(state)):
                total = onsite[site] * term[site]
                for neighbor in neighbors[site]:
                    if neighbor < 0:
                        break
                    total -= term[neighbor]
                updated = complex(total.imag * scale, -total.real * scale)
                work[site] = updated
                state[site] += updated
            term, work = work, term


@njit
def dense_action(matrix, state, work):
    for i in range(len(state)):
        total = 0j
        for j in range(len(state)):
            total += matrix[i, j] * state[j]
        work[i] = total
    state[:] = work


@njit
def split_action(state, digits, phases, half, full, steps, work):
    dense_action(half, state, work)
    for m in range(steps):
        for i in range(len(state)):
            state[i] *= phases[digits[i]]
        if m + 1 == steps:
            dense_action(half, state, work)
        else:
            dense_action(full, state, work)


@njit
def integrate(neighbors, outside3, values, weights, pieces, scales,
              steps, phases, half, full):
    n = len(neighbors)
    q = len(values)
    assignments = q**n
    half_count = (assignments + 1) // 2
    state = np.empty(n, dtype=np.complex128)
    term = np.empty_like(state)
    work = np.empty_like(state)
    onsite = np.empty(n)
    digits = np.empty(n, dtype=np.int64)
    outer0 = outer3 = inner0 = inner3 = 0.0
    for sample in range(half_count):
        index = sample
        weight = 1.0 if sample == assignments - 1 - sample else 2.0
        for i in range(n):
            digit = index % q
            index //= q
            digits[i] = digit
            onsite[i] = values[digit]
            weight *= weights[digit]
        state[:] = 0j
        state[0] = 1
        if steps == 0:
            time_action(state, onsite, neighbors, pieces, scales, term, work)
        else:
            split_action(state, digits, phases, half, full, steps, work)
        population0 = population3 = 0.0
        for i in range(1, n):
            population = state[i].real**2 + state[i].imag**2
            population0 += population
            if (outside3 >> i) & 1:
                population3 += population
        inner0 += weight * population0
        inner3 += weight * population3
        if (sample + 1) % BLOCK == 0 or sample + 1 == half_count:
            outer0 += inner0
            outer3 += inner3
            inner0 = inner3 = 0.0
    return outer0, outer3


def cluster_contraction(graph, W, t, q, steps=0):
    n = len(graph[0])
    if n == 1:
        return (0.0, 0.0), arb(0)
    nodes, weights = gauss_rule(W, q)
    pieces, scales, error = time_polynomial(W, t)
    phases = np.empty(0, dtype=np.complex128)
    half = full = np.empty((0, 0), dtype=np.complex128)
    if steps:
        phases, half, full, error = split_coefficients(graph, W, t, q, steps)
    numbers = integrate(neighbor_table(graph), graph[1], nodes, weights, pieces, scales,
                        steps, phases, half, full)
    assignments = (q**n + 1) // 2
    depth = 4 * n + 16 + min(assignments, BLOCK) + ceil(assignments / BLOCK)
    roundoff = (2 * error + error**2 + gamma(depth) * (1 + error)**2
                + arb(2)**-920)
    return numbers, roundoff


def clean_cluster(graph, t):
    """Clean real-time probabilities and unsigned Dyson masses, with balls."""
    rows = adjacency(graph)
    real_time = (acb_mat(rows) * acb(0, t)).exp()
    positive_time = (arb_mat(rows) * arb(t)).exp()
    probabilities = [abs(real_time[i, 0])**2 for i in range(len(rows))]
    positive = [positive_time[i, 0]**2 for i in range(len(rows))]
    outside3 = [i for i in range(len(rows)) if (graph[1] >> i) & 1]
    return (sum(probabilities[1:], arb(0)),
            sum((probabilities[i] for i in outside3), arb(0)),
            positive[0], sum(positive[1:], arb(0)),
            sum((positive[i] for i in outside3), arb(0)),
            sum((positive[i] for i in range(len(rows)) if i not in outside3), arb(0)))


def quadrature_unit(W, t, q):
    # Squared L2 norm of the monic Legendre polynomial under Uniform[-1,1].
    leading = arb(comb(2*q, q)) / 2**q
    return (arb(W) * arb(t) / 2)**(2*q) / (factorial(2*q) * (2*q + 1) * leading**2)


def split_bound(W, t, steps):
    return arb(t)**3 * (4*W + W**2) / (3*steps**2)
