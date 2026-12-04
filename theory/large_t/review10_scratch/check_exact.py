"""Exact identity checks on an open 7-by-5 square-lattice patch."""

from sympy import I, Matrix, Rational, diag, eye, ones, zeros
from sympy.polys.matrices import DomainMatrix


HOP = Rational(1, 13)
PATH = [(x, 0) for x in range(4)]
SITES = PATH + [
    (x, y)
    for x in range(-3, 4)
    for y in range(-2, 3)
    if (x, y) not in PATH
]
INDEX = {site: i for i, site in enumerate(SITES)}


def patch():
    matrix = diag(*(2 + Rational((3 * i + 2) % 17, 7) for i in range(len(SITES))))
    for i, (x, y) in enumerate(SITES):
        for neighbour in ((x + 1, y), (x, y + 1)):
            if neighbour in INDEX:
                j = INDEX[neighbour]
                matrix[i, j] = matrix[j, i] = -HOP
    return matrix


def inverse(matrix):
    return DomainMatrix.from_Matrix(matrix, extension=True).to_field().inv().to_Matrix()


def check_cuts(matrix):
    radius = [max(abs(x), abs(y)) for x, y in SITES]
    inner = [i for i, r in enumerate(radius) if r <= 1]
    outer = [i for i, r in enumerate(radius) if r > 2]
    inner_edges = [
        (i, j) for i in inner for j, r in enumerate(radius)
        if r == 2 and matrix[i, j] == -HOP
    ]
    outer_edges = [
        (i, j) for j in outer for i, r in enumerate(radius)
        if r == 2 and matrix[i, j] == -HOP
    ]
    full = inverse(matrix)
    left = inverse(matrix.extract(inner, inner))
    right = inverse(matrix.extract(outer, outer))
    assert any(v == w for _, v in inner_edges for w, _ in outer_edges)
    assert any(v != w for _, v in inner_edges for w, _ in outer_edges)
    for y in outer:
        value = sum(
            HOP**2 * left[inner.index(0), inner.index(u)] * full[v, w]
            * right[outer.index(t), outer.index(y)]
            for u, v in inner_edges for w, t in outer_edges
        )
        assert value == full[0, y]


def tridiagonalize(schur):
    n = schur.rows
    reduced, transform = schur, eye(n)
    for i in range(n - 2):
        shear = eye(n)
        for j in range(i + 2, n):
            shear[i + 1, j] = -reduced[i, j] / reduced[i, i + 1]
        reduced = shear.T * reduced * shear
        transform = transform * shear
    scales = [1]
    for i in range(n - 1):
        scales.append(-HOP / (reduced[i, i + 1] * scales[-1]))
    scale = diag(*scales)
    return scale * reduced * scale, transform * scale


def check_segment(matrix):
    n = len(PATH)
    coupling = matrix[:n, n:]
    sea = matrix[n:, n:]
    sea_extension = -inverse(sea) * coupling.T
    schur = matrix[:n, :n] + coupling * sea_extension
    reduced, transform = tridiagonalize(schur)
    assert transform.T * schur * transform == reduced
    for i in range(n):
        for j in range(n):
            if i != j:
                assert reduced[i, j] == (-HOP if abs(i - j) == 1 else 0)
        altered = schur.copy()
        altered[i, i] += Rational(1, 7)
        moved, _ = tridiagonalize(altered)
        assert moved.diagonal()[:i] == reduced.diagonal()[:i]
        assert moved[i, i] - reduced[i, i] == transform[i, i]**2 / 7
    assert schur.inv()[0, n - 1] == transform[-1, -1] * reduced.inv()[0, n - 1]

    amplitudes = Matrix([1, Rational(-3, 5), Rational(-7, 4), Rational(5, 6)])
    scaling = diag(*amplitudes)
    correction = diag(*[-value / u for value, u in zip(schur * amplitudes, amplitudes)])
    marked = schur + correction
    physical = matrix.copy()
    physical[:n, :n] += correction
    assert physical * amplitudes.col_join(sea_extension * amplitudes) == zeros(matrix.rows, 1)

    laplacian = scaling * marked * scaling
    assert laplacian * ones(n, 1) == zeros(n, 1)
    reduced_det = laplacian[1:, 1:].det()
    assert reduced_det != 0
    assert laplacian.adjugate() == reduced_det * ones(n)
    cofactor = marked.cofactor(n - 1, 0)
    assert reduced_det == scaling.det()**2 / amplitudes[-1] * cofactor
    derivatives = -scaling.inv() * marked[:, 1:] * diag(*amplitudes[1:])
    assert abs(derivatives[:-1, :].det()) == abs(amplitudes[-1] * cofactor)

    terminal = Rational(-11, 6)
    forced = marked.copy()
    forced[-1, -1] += HOP * terminal / amplitudes[-1]
    derivatives = -scaling.inv() * forced[:, 1:] * diag(*amplitudes[1:])
    last_column = zeros(n, 1)
    last_column[-1] = HOP * terminal / amplitudes[-1]
    assert abs(derivatives.row_join(last_column).det()) == abs(HOP * terminal * cofactor)
    gradient = eye(n)
    for i in range(n - 1):
        gradient[i, i + 1] = -1
    conductances = zeros(n)
    for i in range(n):
        for j in range(i + 1, n):
            interval = Matrix([int(i <= r < j) for r in range(n)])
            conductances -= forced[i, j] * amplitudes[i] * amplitudes[j] * interval * interval.T
    conductances[-1, -1] += HOP * amplitudes[-1] * terminal
    assert gradient.T * conductances * gradient == scaling * forced * scaling


def check_deletion(matrix):
    # Work in the one-site Schur complement at nonzero imaginary energy.
    n = matrix.rows
    j = INDEX[(1, 2)]
    remaining = [i for i in range(n) if i != j]
    eta = Rational(1, 19)
    shifted = matrix - I * eta * eye(n)
    depleted = inverse(shifted.extract(remaining, remaining))
    column = matrix.extract(remaining, [j])
    response = depleted * column
    denominator = shifted[j, j] - (column.T * response)[0].expand()
    x, y = remaining.index(0), remaining.index(3)
    value = depleted[x, y] + response[x] * response[y] / denominator
    assert (value - inverse(shifted)[0, 3]).expand(complex=True) == 0


if __name__ == "__main__":
    hamiltonian = patch()
    check_cuts(hamiltonian)
    check_segment(hamiltonian)
    check_deletion(hamiltonian)
    print("7-by-5 exact checks passed: cuts, congruence, Schur deletion, cofactors, Jacobians, gradient form.")
