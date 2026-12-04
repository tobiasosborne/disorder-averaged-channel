"""Deterministic checks for REVIEW15, with no disorder samples."""

from itertools import product

import sympy as sp


def adjacent(a, b):
    return sum(abs(x - y) for x, y in zip(a, b)) == 1


def patch(vertices, diagonal, hopping):
    return sp.diag(*diagonal) - hopping * sp.Matrix(
        [[int(adjacent(a, b)) for b in vertices] for a in vertices]
    )


def check_two_potential_map():
    # Free potentials at opposite corners of the open square.
    a, b = sp.symbols("a b", real=True)
    energy = sp.Symbol("E")
    matrix = patch([(0, 0), (1, 1), (0, 1), (1, 0)], [a, b, 0, 0], 1)
    char = matrix.charpoly(energy).as_expr()
    first, second = [sp.expand(char.subs(energy, value)) for value in (1, 3)]
    resultant = sp.factor(sp.resultant(first, second, b))
    assert sp.simplify(resultant / (25 * a**2 - 60 * a + 15)).is_number
    assert resultant != 0
    points = sp.solve([first, second], [a, b])
    assert len(points) == 2
    for point in points:
        assignment = dict(zip([a, b], point))
        expected = energy * (energy - 1) * (energy - 3) * (energy + sp.Rational(8, 5))
        assert sp.expand(char.subs(assignment) - expected) == 0
        det_slopes = []
        projector_slopes = []
        for value in (1, 3):
            det_slopes.append([
                sp.simplify((-sp.diff(char, site) / sp.diff(char, energy)).subs(energy, value).subs(assignment))
                for site in (a, b)
            ])
            vector, = (matrix.subs(assignment) - value * sp.eye(4)).nullspace()
            projector_slopes.append([sp.simplify(vector[i] ** 2 / vector.dot(vector)) for i in (0, 1)])
        difference = sp.Matrix(det_slopes) - sp.Matrix(projector_slopes)
        assert difference.applyfunc(sp.simplify) == sp.zeros(2)
        assert sp.simplify(sp.Matrix(det_slopes).det()) != 0
    print("Open 2x2 square: two regular preimages for energies (1, 3); determinant and projector slopes agree.")


def check_boole_and_kernels():
    energy, height, time = sp.symbols("E y s", real=True, nonzero=True)
    poles, residues = [-2, 1, 4], [sp.Rational(1, 3), 2, sp.Rational(5, 2)]
    denominator = sp.prod(pole - energy for pole in poles)
    function = sum(residue / (pole - energy) for pole, residue in zip(poles, residues))
    for sign in (-1, 1):
        polynomial = sp.Poly(sp.cancel(denominator * (function - sign * height)), energy)
        root_sum = -polynomial.nth(2) / polynomial.nth(3)
        assert sp.simplify(sum(poles) - root_sum - sum(residues) / (sign * height)) == 0
    x = sp.symbols("x")
    geometric = 1 / (1 - x)
    dyadic = sp.diff(x * sp.diff(x * geometric, x), x)
    assert dyadic.subs(x, sp.Rational(1, 2)) == 12
    gamma = sp.EulerGamma
    log_term = sp.log(1 + time**2) / 2
    angle = sp.atan(time)
    primitive = 2 * (gamma + log_term) * angle
    kernel = 2 * (gamma + log_term + time * angle) / (1 + time**2)
    assert sp.simplify(sp.diff(primitive, time) - kernel) == 0
    assert primitive.subs(time, 0) == 0
    assert sp.limit(time * kernel, time, sp.oo) == sp.pi
    print("Boole coefficient sum, dyadic sum 12 and differentiated logarithmic primitive verified.")


def gaussian_mean(expression, variables):
    result = 0
    for degrees, coefficient in sp.Poly(expression, *variables).terms():
        if all(degree % 2 == 0 for degree in degrees):
            result += coefficient * sp.prod(sp.factorial2(degree - 1) for degree in degrees)
    return sp.expand(result)


def check_escape_moments():
    vertices = [p for p in product(range(-2, 3), repeat=2) if sum(map(abs, p)) <= 2]
    variables = sp.symbols(f"v:{len(vertices)}")
    hopping = sp.Symbol("h")
    matrix = patch(vertices, variables, hopping)
    root = vertices.index((0, 0))
    wave = sp.eye(len(vertices))[:, root]
    powers = [wave[root]]
    for _ in range(4):
        wave = (matrix * wave).applyfunc(sp.expand)
        powers.append(wave[root])
    for order, expected in [(2, -8 * hopping**2), (4, -16 * hopping**2 - 168 * hopping**4)]:
        moment = -sum((-1) ** i * sp.binomial(order, i) * powers[i] * powers[order - i] for i in range(order + 1))
        assert gaussian_mean(moment, variables) == expected
    print("Escape moments at R=0: -8 h^2 and -16 h^2 - 168 h^4, exactly.")


if __name__ == "__main__":
    check_two_potential_map()
    check_boole_and_kernels()
    check_escape_moments()
