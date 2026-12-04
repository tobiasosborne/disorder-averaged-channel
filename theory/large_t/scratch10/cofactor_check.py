"""Exact algebra check for REPORT10, sections 4 and 6, on a 6-by-3 patch."""

from sympy import Matrix, Rational, diag, eye, zeros


def main():
    sites = [(i, j) for i in range(6) for j in range(3)]
    path = [(i, 1) for i in range(1, 5)]
    order = path + [site for site in sites if site not in path]
    n = len(path)
    h = Rational(1, 17)
    matrix = zeros(len(sites))
    for i, (x, y) in enumerate(order):
        matrix[i, i] = 2 + Rational(i + 1, 19)
        for j, (xx, yy) in enumerate(order[:i]):
            if abs(x - xx) + abs(y - yy) == 1:
                matrix[i, j] = matrix[j, i] = -h
    a = matrix[:n, :n]
    coupling = matrix[:n, n:]
    sea = matrix[n:, n:]
    schur = a - coupling * sea.inv() * coupling.T
    u = Matrix([1, Rational(-3, 5), Rational(7, 3), Rational(2, 9)])
    change = zeros(n)
    for i in range(n):
        change[i, i] = -(schur * u)[i] / u[i]
    marked = schur + change
    marked_full = matrix.copy()
    marked_full[:n, :n] = a + change
    extended = u.col_join(-sea.inv() * coupling.T * u)
    assert marked_full * extended == zeros(len(sites), 1)
    cofactor = marked.cofactor(n - 1, 0)
    assert cofactor != 0
    amplitudes = diag(*u)
    laplacian = amplitudes * marked * amplitudes
    assert laplacian * Matrix.ones(n, 1) == zeros(n, 1)
    assert laplacian.cofactor(0, 0) == laplacian.cofactor(n - 1, 0)
    factor = amplitudes.det() ** 2 / (u[0] * u[-1])
    assert laplacian.cofactor(0, 0) == factor * cofactor

    terminal = Rational(-11, 6)
    forced = marked.copy()
    forced[-1, -1] += h * terminal / u[-1]
    deriv = -amplitudes.inv() * forced[:, 1:] * diag(*u[1:])
    last_column = zeros(n, 1)
    last_column[-1] = h * terminal / u[-1]
    assert abs(deriv.row_join(last_column).det()) == abs(h * terminal * cofactor)
    assert abs(deriv[:-1, :].det()) == abs(u[-1] * cofactor)

    gradient = eye(n)
    for i in range(n - 1):
        gradient[i, i + 1] = -1
    edge_form = zeros(n)
    for i in range(n):
        for j in range(i + 1, n):
            interval = Matrix([int(i <= r < j) for r in range(n)])
            edge_form -= forced[i, j] * u[i] * u[j] * interval * interval.T
    edge_form[-1, -1] += h * u[-1] * terminal
    assert gradient.T * edge_form * gradient == amplitudes * forced * amplitudes
    print("Exact Schur reconstruction, cofactor, both Jacobians, and gradient form verified.")


if __name__ == "__main__":
    main()
