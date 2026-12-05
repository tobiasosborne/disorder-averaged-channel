"""Deterministic referee checks for REPORT36."""

from fractions import Fraction as Q
from math import factorial

from sympy import Matrix, Rational, zeros


def exp_bounds(x, order):
    partial = sum(x**j / factorial(j) for j in range(order + 1))
    next_term = x ** (order + 1) / factorial(order + 1)
    return partial, partial + next_term / (1 - x / (order + 2))


def check_constants():
    ell = 10**7
    assert exp_bounds(Q(16), 64)[1] < ell
    assert exp_bounds(Q(17), 64)[0] > ell
    assert exp_bounds(Q(7, 5), 14)[0] > 4
    assert Q(13, 40 * 3000) - Q(99, 30000) < -Q(1, 400)
    ratio_bound = 1 + Q(17, ell) + Q(7, 5 * ell)
    assert ratio_bound < Q(500001, 500000)
    assert Q(7, 5) + 24 * ratio_bound**2 + Q(4, ell) < 26
    assert Q(1001, 500) * exp_bounds(Q(13, 20), 16)[1] < Q(39, 10)
    assert Q(12, 5) * Q(22, 56) * exp_bounds(Q(1, 125), 8)[1] < 1
    assert Q(99, 100) < 1 - Q(12, 3000 * ell)
    assert Q(8 * 17, ell) < Q(1, 50000)
    assert Q(8, 1) / (1 - Q(1, 50000)) < Q(801, 100)
    assert Q(647, 3000) + Q(201, 100) < Q(99, 100) * 16
    assert exp_bounds(Q(2), 8)[0] > Q(44, 7)
    assert exp_bounds(Q(4), 12)[0] > 16
    assert exp_bounds(Q(1), 8)[0] > Q(5, 2)


def adjacent(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def cut(inside, graph):
    return [(u, v) for u in inside for v in graph - inside if adjacent(u, v)]


def check_two_cuts():
    origin = (0, 0)
    target = (4, 1)
    graph = {(x, y) for x in range(-4, 5) for y in range(-2, 3)}
    graph -= {(-2, 0), (3, 0), (2, -1), (-1, 2)}

    def block(radius):
        return {p for p in graph if max(map(abs, p)) <= radius and sum(map(abs, p)) <= radius + 1}

    inner, outer = block(2), block(3)
    inner_edges, outer_edges = cut(inner, graph), cut(outer, graph)
    assert all(v in outer - inner for _, v in inner_edges)
    assert all(u in outer - inner for u, _ in outer_edges)
    assert {edge for edge in outer_edges if edge[1][0] == 4} == {
        ((3, -1), (4, -1)),
        ((3, 1), (4, 1)),
    }

    h = Q(1, 7)
    diagonals = {p: Q(13 + i, 11) for i, p in enumerate(sorted(graph))}

    def resolvent(sites):
        sites = sorted(sites)
        index = {p: i for i, p in enumerate(sites)}
        rows = [
            [diagonals[u] if u == v else -h if adjacent(u, v) else Q(0) for v in sites]
            + [Q(u == v) for v in sites]
            for u in sites
        ]
        for i, row in enumerate(rows):
            pivot = row[i]
            rows[i] = [entry / pivot for entry in row]
            for j, other in enumerate(rows):
                if j != i and other[i]:
                    scale = other[i]
                    rows[j] = [a - scale * b for a, b in zip(other, rows[i])]
        return lambda u, v: rows[index[u]][len(sites) + index[v]]

    inside = resolvent(inner)
    full = resolvent(graph)
    outside = resolvent(graph - outer)
    terms = [
        h**2 * inside(origin, u) * full(u_next, w) * outside(w_next, target)
        for u, u_next in inner_edges for w, w_next in outer_edges
    ]
    assert sum(terms) == full(origin, target) > 0


def check_perturbed_rectangle():
    h = Rational(1, 8)
    u = 16 / h**4
    # Change the last elimination pivot from 1 to 2/3 so G_yy is 3/2.
    exterior = Matrix([
        [Rational(2, 3) + h**2 / u**2, -h, 0],
        [-h, u**2 + h**2 * u, -h],
        [0, -h, 1/u],
    ])
    inverse = exterior.inv()
    y = Matrix([1, 0, 0])
    detector = Matrix([0, 0, 1])
    K = h**2 * inverse[0, 0]
    b = h**2 * (inverse[0, 0] + inverse[0, 2])
    shift = (h**2 * (y + detector).T * inverse * (y + detector))[0]
    l0 = -1 - 1/h
    slope = b * (shift + b*l0)
    assert h**2 / 2 < K < 2 * h**2
    assert (inverse * y).dot(inverse * y) < 4
    assert h**2 / 2 < b < 2 * h**2
    assert abs(inverse[2, 0]) < 1 and inverse[2, 2] > u / 2
    assert slope >= h**4 * u / 8

    l = l0 + 1 / slope
    v = K + b/l
    deleted = zeros(4)
    deleted[0, 0] = v
    deleted[1:, 1:] = exterior
    deleted[0, 1] = deleted[1, 0] = -h
    first, second = Matrix([h, 0, 0, 0]), Matrix([0, h, 0, h])
    w1, w2 = deleted.inv() * first, deleted.inv() * second
    assert w1[0] == h*l/b
    assert w2[0] == l
    assert w2[1:, 0] == h * inverse * ((1+l) * y + detector)
    assert abs(w2[1]) < 3 and abs(w2[3]) >= h*u/3
    assert (first.T * w1)[0] == h**2*l/b
    assert (second.T * w2)[0] == shift + b*l
    assert h + (first.T * w2)[0] == h*(1+l)


if __name__ == "__main__":
    check_constants()
    check_two_cuts()
    check_perturbed_rectangle()
    print("Independent rational constants, clipped two-cut identity, and perturbed rectangle passed.")
