"""Deterministic rational checks for REVIEW28, using only the standard library."""

from fractions import Fraction as F
from itertools import product


def solve(matrix, rhs):
    rows = [list(row) + [entry] for row, entry in zip(matrix, rhs)]
    for column in range(len(rows)):
        pivot = next(index for index in range(column, len(rows)) if rows[index][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        divisor = rows[column][column]
        rows[column] = [entry / divisor for entry in rows[column]]
        for index, row in enumerate(rows):
            if index != column:
                multiplier = row[column]
                rows[index] = [
                    entry - multiplier * reduced
                    for entry, reduced in zip(row, rows[column])
                ]
    return [row[-1] for row in rows]


def adjacent(first, second):
    return abs(first[0] - second[0]) + abs(first[1] - second[1]) == 1


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def check_cancellation(n, h, energy, passive_multipliers, top_right_after_elimination):
    u, v, c, d = (n - 1, 0), (n, 0), (n - 1, 1), (n, 1)
    outside = [i for i in product(range(2 * n), range(2)) if i not in (u, v, c, d)]
    onsite = {site: energy + h * multiplier
              for site, multiplier in zip(outside, passive_multipliers, strict=True)}

    def deleted_matrix(sites):
        return [
            [onsite[i] - energy if i == j else -h if adjacent(i, j) else F(0)
             for j in sites]
            for i in sites
        ]

    def hops(port, sites):
        return [h if adjacent(port, site) else F(0) for site in sites]

    outside_matrix = deleted_matrix(outside)

    def correction(port_a, port_b):
        return dot(hops(port_a, outside), solve(outside_matrix, hops(port_b, outside)))

    t_left = h + correction(u, c)
    t_right = h + correction(v, d)
    target_right = top_right_after_elimination
    target_left = (h * h - t_left * t_right) / target_right
    onsite[c] = energy + correction(c, c) + target_left
    onsite[d] = energy + correction(d, d) + target_right

    deleted = outside + [c, d]

    def coupling():
        return h + dot(hops(u, deleted), solve(deleted_matrix(deleted), hops(v, deleted)))

    assert coupling() == 0
    prescribed = (onsite[c], onsite[d])
    onsite[c] += h / 20
    perturbed = coupling()
    assert perturbed != 0
    return t_left, t_right, prescribed, perturbed


def check_shell_counts():
    for width, distance, radius in product(range(1, 7), range(1, 7), range(1, 5)):
        for row in range(width):
            counts = [0] * (2 * radius + 1)
            for x, y in product(range(-2 * radius, distance + 2 * radius + 1), range(width)):
                separation = abs(y - row) + max(0, -x, x - distance)
                if separation <= 2 * radius:
                    counts[separation] += 1
            assert counts[0] == distance + 1
            assert all(counts[k] <= 2 * distance + 4 * k for k in range(1, len(counts)))
            assert sum(counts[1:]) <= 4 * radius * distance + 8 * radius**2 + 4 * radius


if __name__ == "__main__":
    for n in (2, 3, 4, 6):
        h = F(2, 5)
        print("Author", 2 * n, check_cancellation(n, h, F(0), [8] * (4 * n - 4), h))
    h = F(3, 7)
    print("Independent", 4, check_cancellation(2, h, F(2, 9), [4, 5, 6, 7], 2 * h))
    check_shell_counts()
    assert 1 - F(4, 15) - F(1, 8) == F(73, 120) > F(1, 2)
    assert max(2 * 4 ** (2 * mult - 1) for mult in (2, 3)) == 2048
    assert 144 * 8 == 1152
    assert 4 * 3**2 * 2**3 == 288
    assert 2 * (1 + F(2 * 4, 3) * F(4, 7)) < 6
    print("All rational calculations and shell-count checks passed.")
