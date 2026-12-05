"""Exact finite-rectangle checks for REPORT28. Run from the project root."""

from sympy import Matrix, Rational as R, eye, zeros
from sympy.polys.matrices import DomainMatrix


def inverse(matrix):
    return DomainMatrix.from_Matrix(matrix).to_field().inv().to_Matrix()


def rectangle(width, height, h, onsite):
    sites = [(x, y) for x in range(width) for y in range(height)]
    matrix = zeros(len(sites))
    for i, site in enumerate(sites):
        matrix[i, i] = onsite(*site)
        for j, neighbor in enumerate(sites[:i]):
            if sum(abs(a - b) for a, b in zip(site, neighbor)) == 1:
                matrix[i, j] = matrix[j, i] = -h
    return matrix, sites


def eliminate(matrix, kept):
    rest = [index for index in range(matrix.rows) if index not in kept]
    links = matrix.extract(kept, rest)
    return matrix.extract(kept, kept) - links * inverse(matrix.extract(rest, rest)) * links.T


def check_cancellation(n):
    h = R(2, 5)
    matrix, sites = rectangle(2 * n, 2, h, lambda x, y: 8 * h)
    u, v, c, d = [sites.index(site) for site in
                  [(n - 1, 0), (n, 0), (n - 1, 1), (n, 1)]]
    central = eliminate(matrix, [u, v, c, d])
    t_left, t_right = -central[0, 2], -central[1, 3]
    assert t_left >= h and t_right >= h
    matrix[d, d] += h - central[3, 3]
    matrix[c, c] += (h ** 2 - t_left * t_right) / h - central[2, 2]
    assert eliminate(matrix, [u, v])[0, 1] == 0
    matrix[c, c] += h / 20
    assert eliminate(matrix, [u, v])[0, 1] != 0


def check_jacobian():
    h, energy, ratio = R(3, 7), R(2, 9), R(-3, 2)
    matrix, sites = rectangle(4, 3, h, lambda x, y: 3 + R(x + 2 * y, 13))
    ports = [sites.index(site) for site in [(1, 1), (2, 1)]]
    rest = [i for i in range(matrix.rows) if i not in ports]
    shifted = matrix - energy * eye(matrix.rows)
    deleted = shifted.extract(rest, rest)
    bonds = -shifted.extract(rest, ports)
    response = inverse(deleted) * bonds
    # Differentiate (H_D-E)w=B before reconstructing the two potentials.
    derivative = inverse(deleted) * response
    ratios = Matrix([1, ratio])
    slopes = bonds.T * derivative * ratios
    coupling = h + (bonds.T * response)[0, 1]
    assert coupling != 0
    jac = Matrix([[1 + slopes[0], coupling],
                  [1 + slopes[1] / ratio, -coupling / ratio ** 2]])
    passive = response * ratios
    norm = 1 + ratio ** 2 + passive.dot(passive)
    assert jac.det() == -coupling * norm / ratio ** 2
    state = zeros(matrix.rows, 1)
    self_energy = bonds.T * response
    for i, index in enumerate(ports):
        state[index] = ratios[i]
        shifted[index, index] = self_energy[i, i] + coupling * ratios[1-i] / ratios[i]
    for i, index in enumerate(rest):
        state[index] = passive[i]
    assert shifted * state == zeros(matrix.rows, 1)


if __name__ == "__main__":
    for length in (2, 3, 4, 6):
        check_cancellation(length)
    check_jacobian()
    assert 1 - R(4, 15) - R(1, 8) == R(73, 120)
    assert max(2 * 4 ** (b - 1) * 4 ** b for b in (2, 3)) == 2048
    print("All rational checks passed (four cancellation rectangles and one Jacobian).")
