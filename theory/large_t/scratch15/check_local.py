"""Exact fixed-patch checks of the local marked-coordinate and gap identities."""

from itertools import product

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def rational_inverse(matrix):
    return DomainMatrix.from_Matrix(matrix).to_field().inv().to_Matrix()


def check_schur_chart():
    sites = list(product(range(5), repeat=2))
    h = sp.Rational(1, 7)
    energy = sp.Rational(2, 11)
    root = (2, 2)
    bond_end = (3, 2)
    retained = [root, bond_end, (2, 1), (3, 3)]
    exterior = [x for x in sites if x not in retained]
    indices = [sites.index(x) for x in retained]
    outside = [sites.index(x) for x in exterior]
    matrix = sp.zeros(len(sites))
    for i, (x, y) in enumerate(sites):
        matrix[i, i] = 4 + sp.Rational(i, 13)
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            if (x + dx, y + dy) in sites:
                matrix[i, sites.index((x + dx, y + dy))] = -h
    coupling = matrix.extract(outside, indices)
    exterior_matrix = matrix.extract(outside, outside) - energy * sp.eye(len(outside))
    response = -rational_inverse(exterior_matrix) * coupling
    effective = matrix.extract(indices, indices) + coupling.T * response
    for i, site_index in enumerate(indices):
        effective[i, i] -= matrix[site_index, site_index]
    variables = sp.symbols("r1:4")
    ratios = sp.Matrix([1, *variables])
    physical = sp.Matrix([energy - val / ratios[i] for i, val in enumerate(effective * ratios)])
    assignment = dict(zip(variables, [sp.Rational(2, 3), -sp.Rational(3, 8), sp.Rational(5, 6)]))
    physical_values = physical.subs(assignment)
    actual_jac = sp.Matrix(physical[1:]).jacobian(variables).subs(assignment).det()
    schur = effective + sp.diag(*physical_values) - energy * sp.eye(len(indices))
    assert abs(actual_jac) == abs(schur[1:, 1:].det() / sp.prod(assignment.values()))

    for i, value in zip(indices, physical_values):
        matrix[i, i] = value
    wave = sp.zeros(len(sites), 1)
    amplitudes = ratios.subs(assignment)
    for i, value in zip(indices, amplitudes):
        wave[i] = value
    for i, value in zip(outside, response * amplitudes):
        wave[i] = value
    assert matrix * wave == energy * wave
    deleted = [i for i in range(len(sites)) if i != indices[0]]
    root_column = matrix.extract(deleted, indices[:1])
    resolvent = rational_inverse(matrix.extract(deleted, deleted) - energy * sp.eye(len(deleted)))
    derivative = 1 + (resolvent * root_column).norm() ** 2
    assert derivative == wave.norm() ** 2


def check_critical_polynomial():
    ratio, left, right = sp.symbols("ratio left right", real=True)
    gap, hopping = sp.symbols("gap hopping", nonzero=True)
    first = gap - 2 * hopping * (ratio + left)
    second = gap * ratio - 2 * hopping * (1 + right)
    eliminated = sp.expand((second - ratio * first) / (2 * hopping))
    assert sp.Poly(eliminated, ratio).all_coeffs() == [1, left, -1 - right]


if __name__ == "__main__":
    check_schur_chart()
    check_critical_polynomial()
    print("Exact 5x5 Schur reconstruction, marked Jacobian, root derivative and bond polynomial passed.")
