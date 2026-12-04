"""Deterministic algebra and threshold checks for the Report 19 review."""

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def exact_inverse(matrix):
    return DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ_I).to_dense().inv().to_Matrix()


def patch(width, height, hopping, potentials):
    sites = [(i, j) for i in range(width) for j in range(height)]
    matrix = sp.diag(*potentials)
    for row, (i, j) in enumerate(sites):
        for col, (k, l) in enumerate(sites):
            if abs(i - k) + abs(j - l) == 1:
                matrix[row, col] = -hopping
    return matrix


def quadrature_against_liouville():
    hopping, eta = sp.Rational(2, 5), sp.Rational(3, 7)
    matrix = patch(3, 2, hopping, [1, 4, -2, 6, 0, 3])
    n = matrix.rows
    source, landing = 0, 5
    identity = sp.eye(n)
    commutator = sp.kronecker_product(matrix, identity) - sp.kronecker_product(
        identity, matrix.T
    )
    initial = sp.zeros(n * n, 1)
    initial[source * n + source] = 2 * eta
    evolved = exact_inverse(2 * eta * sp.eye(n * n) + sp.I * commutator) * initial
    time_mass = sp.simplify(evolved[landing * n + landing])

    z = sp.Symbol("z", real=True)
    resolvent_matrix = z * identity - matrix
    q = resolvent_matrix.det(method="domain-ge")
    p = (-1) ** (source + landing) * resolvent_matrix.minor_submatrix(
        source, landing
    ).det(method="domain-ge")
    reduced = sp.cancel(p / q)
    p, q = map(sp.Poly, sp.fraction(reduced))
    degree = q.degree()
    plus = sp.expand(q.as_expr().subs(z, z + sp.I * eta))
    minus = sp.conjugate(plus)
    real = sp.Poly((plus + minus) / 2, z).monic()
    imag = sp.Poly((plus - minus) / (2 * sp.I), z)
    assert real.gcd(real.diff()).degree() == 0
    assert real.gcd(imag).degree() == 0

    # Multiplication by z on the quotient has every quadrature node as an
    # eigenvalue. Its trace evaluates the sum without root approximations.
    companion = sp.zeros(degree)
    for index in range(degree - 1):
        companion[index + 1, index] = 1
    for index in range(degree):
        companion[index, degree - 1] = -real.nth(index)

    def evaluate(poly):
        result = sp.zeros(degree)
        for coefficient in poly.all_coeffs():
            result = result * companion + coefficient * sp.eye(degree)
        return result

    shifted = sp.expand(p.as_expr().subs(z, z + sp.I * eta))
    numerator = sp.Poly(shifted * sp.conjugate(shifted), z)
    denominator = q.LC() * imag * real.diff()
    mass = eta * sp.trace(evaluate(numerator) * exact_inverse(evaluate(denominator)))
    assert mass == time_mass and time_mass > 0
    print("Rational 3 by 2 patch: quadrature minus Liouville mass =", mass - time_mass)


def wronskian():
    hopping, width = sp.Rational(3, 8), sp.Rational(7, 9)
    matrix = patch(5, 3, hopping, [i % 7 - 3 for i in range(15)])
    source = sp.eye(15)[:, 1]
    green = exact_inverse(matrix - sp.I * width * sp.eye(15)) * source
    previous, current = sp.zeros(3, 1), sp.eye(3)[:, 1]
    for column in range(1, 4):
        block = matrix[3 * column : 3 * column + 3, 3 * column : 3 * column + 3]
        following = (block + sp.I * width * sp.eye(3)) * current / hopping - previous
        pairing = following.conjugate().T * green[3 * column : 3 * column + 3, :]
        pairing -= current.conjugate().T * green[3 * column + 3 : 3 * column + 6, :]
        assert sp.simplify(pairing[0] - green[1]) == 0
        previous, current = current, following
    print("Rational 5 by 3 patch: all three column Wronskians agree with the source")


def tile_residual_and_thresholds():
    hopping, delta, energy = sp.Rational(7, 5), sp.Rational(1, 16), -sp.Rational(4, 3)
    detuning = 1 + 8 * hopping**2 / delta
    sites = [(i, j) for i in range(5) for j in range(5)]
    center = sites.index((2, 2))
    neighbours = [sites.index(site) for site in ((1, 2), (3, 2), (2, 1), (2, 3))]
    potentials = [0] * 25
    vector = sp.zeros(25, 1)
    vector[center] = 1
    potentials[center] = energy + 4 * hopping**2 / detuning
    for index in neighbours:
        vector[index] = hopping / detuning
        potentials[index] = energy + detuning
    matrix = patch(5, 5, hopping, potentials)
    residual = (matrix - energy * sp.eye(25)) * vector
    assert all(residual[index] == 0 for index in [center, *neighbours])
    assert residual.dot(residual) == 20 * hopping**4 / detuning**2
    assert residual.dot(residual) <= delta**2

    for radius in range(3, 8):
        # Incrementing the radius by five increases the floor by two.
        assert 5 * ((2 * radius + 1) // 5) >= radius
    x = 10_000
    assert 2 ** (x // 2) > 10 * x**2
    assert 2 ** (x // 2) > 2700 * x
    assert 2 ** (3 * x // 8) > 200 * x
    assert sp.Rational(12, 16) * x < 2 ** (x // 2)
    # e > 1+1+1/2+1/6+1/24 = 65/24 > 8/3.
    assert sp.Rational(65, 24) > sp.Rational(8, 3)
    # Positive Taylor terms give e > 163/60 and exp(1/4) > 41/32.
    assert sp.Rational(163, 60)**6 * sp.Rational(41, 32) > 500
    print("Rational tile residual, integer box count and endpoint inequalities verified")


if __name__ == "__main__":
    quadrature_against_liouville()
    wronskian()
    tile_residual_and_thresholds()
