"""Exact identities on a 7-by-3 patch with both axial ends in its interior."""

from sympy import I, Matrix, Rational, eye, zeros
from sympy.polys.domains import QQ, QQ_I
from sympy.polys.matrices import DomainMatrix


def exact_inverse(matrix, domain=QQ):
    return DomainMatrix.from_Matrix(matrix).convert_to(domain).inv().to_Matrix()


def patch(sites, hopping):
    matrix = zeros(len(sites))
    for i, (x, y) in enumerate(sites):
        matrix[i, i] = 2 + Rational((3 * x + 5 * y) % 17, 7)
        for j in range(i):
            xx, yy = sites[j]
            if abs(x - xx) + abs(y - yy) == 1:
                matrix[i, j] = matrix[j, i] = -hopping
    return matrix


def segment_congruence(matrix, size, hopping):
    sea = matrix[size:, size:]
    transform = eye(matrix.rows)
    transform[size:, :size] = -exact_inverse(sea) * matrix[size:, :size]
    original_schur = (transform.T * matrix * transform)[:size, :size]
    reduced = original_schur
    for row in range(size - 2):
        shear = eye(matrix.rows)
        for col in range(row + 2, size):
            shear[row + 1, col] = -reduced[row, col] / reduced[row, row + 1]
        segment_shear = shear[:size, :size]
        reduced = segment_shear.T * reduced * segment_shear
        transform = transform * shear
    scaling = eye(matrix.rows)
    for col in range(1, size):
        scaling[col, col] = -hopping / (reduced[col - 1, col] * scaling[col - 1, col - 1])
    transform = transform * scaling
    transformed = transform.T * matrix * transform
    assert transformed[:size, size:] == zeros(size, matrix.rows - size)
    assert transformed[size:, size:] == sea
    for row in range(size):
        for col in range(row + 1, size):
            assert transformed[row, col] == (-hopping if col == row + 1 else 0)
    return transform, transformed


def mark_at_zero(matrix, last):
    others = [i for i in range(matrix.rows) if i != last]
    response = -exact_inverse(matrix.extract(others, others)) * matrix.extract(others, [last])
    vector = zeros(matrix.rows, 1)
    for i, value in zip(others, response):
        vector[i] = value
    vector[last] = 1
    matrix[last, last] -= (matrix * vector)[last]
    assert matrix * vector == zeros(matrix.rows, 1)
    # Derivative of the solved potential from the last-site Schur complement.
    derivative = 1 + response.dot(response)
    weight_after_averaging = vector[0] ** 2 / derivative
    return vector, weight_after_averaging


def main():
    hopping = Rational(1, 16)
    segment = [(x, 1) for x in range(1, 6)]
    sites = segment + [(x, y) for x in range(7) for y in range(3) if (x, y) not in segment]
    size = len(segment)
    physical = patch(sites, hopping)
    transform, reduced = segment_congruence(physical, size, hopping)
    for i in range(size):
        shifted = physical.copy()
        shifted[i, i] += 1
        _, updated = segment_congruence(shifted, size, hopping)
        assert updated.diagonal()[:, :i] == reduced.diagonal()[:, :i]
        assert updated[i, i] - reduced[i, i] == transform[i, i] ** 2
    assert transform[0, :size] == eye(size)[0, :]
    assert transform[size - 1, :size] == transform[size - 1, size - 1] * eye(size)[size - 1, :]
    physical_vector, physical_weight = mark_at_zero(physical, size - 1)
    transform, reduced = segment_congruence(physical, size, hopping)
    bare_vector, bare_weight = mark_at_zero(reduced[:size, :size], size - 1)
    extended = bare_vector.col_join(zeros(len(sites) - size, 1))
    transformed_vector = transform * extended
    assert transformed_vector == transform[size - 1, size - 1] * physical_vector
    assert physical_weight / bare_weight == extended.dot(extended) / transformed_vector.dot(
        transformed_vector
    )
    print("Exact congruence, triangular slopes and spectral-averaging ratio verified.")

    z = I * Rational(1, 7)
    operator = physical - z * eye(len(sites))
    j = sites.index((0, 1))
    others = [i for i in range(len(sites)) if i != j]
    deleted_resolvent = exact_inverse(operator.extract(others, others), QQ_I)
    coupling = operator.extract(others, [j])
    response = deleted_resolvent * coupling
    schur_pole = z + (coupling.T * response)[0]
    expected = deleted_resolvent[0, size - 1] + response[0] * response[size - 1] / (
        physical[j, j] - schur_pole
    )
    assert (exact_inverse(operator, QQ_I)[0, size - 1] - expected).expand(complex=True) == 0
    neighbours = {
        i for i in range(size, len(sites)) if any(physical[i, k] != 0 for k in range(size))
    }
    assert len(neighbours) == 2 * (size - 1) + 4
    remainder = [i for i in range(size, len(sites)) if i not in neighbours]
    assert physical.extract(list(range(size)), remainder) == zeros(size, len(remainder))
    print("Exact deletion identity and two-dimensional buffer count verified.")


if __name__ == "__main__":
    main()
