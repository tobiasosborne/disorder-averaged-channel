"""Independent exact checks of REPORT41. No sampling."""

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def check_marked_abel_row():
    # A 2-by-5 rectangle with independent longitudinal and transverse
    # eigenbases. Check the ordinary Abel population by a Liouville solve.
    h, rate = sp.Integer(2), sp.Rational(5, 7)
    columns = 5
    longitudinal = sp.zeros(columns)
    for i in range(columns - 1):
        longitudinal[i, i + 1] = longitudinal[i + 1, i] = -h
    transverse = sp.Matrix([[3, -h], [-h, 0]])
    ham = sp.kronecker_product(longitudinal, sp.eye(2))
    ham += sp.kronecker_product(sp.eye(columns), transverse)
    size = ham.rows
    launch, landing = 0, size - 1
    density = sp.zeros(size * size, 1)
    density[launch * size + launch] = rate
    liouville = rate * sp.eye(size * size) + sp.I * (
        sp.kronecker_product(ham, sp.eye(size)) -
        sp.kronecker_product(sp.eye(size), ham)
    )
    inverse = DomainMatrix.from_Matrix(liouville).to_field().inv().to_Matrix()
    abel = (inverse * density)[landing * size + landing]

    row_sum = 0
    for harmonic in range(1, columns + 1):
        angle = sp.pi * harmonic / (columns + 1)
        longitudinal_mark = sp.sin(angle) * sp.sin(columns * angle) / 3
        for energy, transverse_mark in [(4, -sp.Rational(2, 5)),
                                         (-1, sp.Rational(2, 5))]:
            marked_energy = energy - 2 * h * sp.cos(angle)
            green = ham - (marked_energy + sp.I * rate) * sp.eye(size)
            field = sp.QQ.algebraic_field(sp.sqrt(3), sp.I)
            green_inverse = DomainMatrix.from_Matrix(green).convert_to(field).inv().to_Matrix()
            row_sum += longitudinal_mark * transverse_mark * rate * sp.im(
                sp.expand_complex(green_inverse[landing, launch])
            )
    assert sp.simplify(abel - row_sum) == 0
    print("Signed marked row at the exponential time rate: exact, 2 by 5.")


def check_angular_measure_and_kernels():
    r, x, scale, cell = sp.symbols("r x scale cell", positive=True)
    norm_squared = (r**2 + r**(-2) * x**2) / (1 + x**2)
    outgoing_slope = x / r**2
    jacobian = sp.diff(outgoing_slope, x) * (1 + x**2) / (1 + outgoing_slope**2)
    inverse_norm_squared = (r**(-2) + r**2 * outgoing_slope**2) / (
        1 + outgoing_slope**2
    )
    assert sp.cancel(jacobian * norm_squared) == 1
    assert sp.cancel(inverse_norm_squared * norm_squared) == 1
    assert sum(sp.Rational(25, 4)**k / sp.factorial(k) for k in range(13)) > 500
    assert 4 * (1 - sp.Rational(1, 24))**2 > 1
    assert 2 * sp.integrate(4 * scale * (1 - 4 * scale * x),
                            (x, 0, 1 / (4 * scale))) == 1
    assert sp.integrate(1, (x, 0, 2 / cell)) + sp.integrate(
        4 / (cell * x)**2, (x, 2 / cell, sp.oo)
    ) == 4 / cell
    assert sp.integrate(x**2 * sp.exp(-scale * x),
                        (x, 0, sp.oo)) == 2 / scale**3
    print("Angular involution, Fourier majorant and time kernel constants: exact.")


def check_physical_ladder():
    symmetric = sp.Matrix([[1, -1], [1, 0]])
    antisymmetric = sp.Matrix([[3, -1], [1, 0]])
    y = sp.Matrix([1, 1])
    passive = sp.Matrix([3, 1])
    initial_projection_squared = sp.Rational(5, 3)
    r = (3 + sp.sqrt(5)) / 2
    assert symmetric**6 == sp.eye(2)
    assert antisymmetric.T * sp.Matrix([1, -1/r]) == sp.Matrix(
        [3 - 1/r, -1]
    )
    assert sp.simplify(3 - 1/r - r) == 0
    for step in range(121):
        sym_squared, anti_squared = y.dot(y), passive.dot(passive)
        quotient_squared = sym_squared * anti_squared / (sym_squared + anti_squared)
        relative_squared = quotient_squared / initial_projection_squared
        assert sp.Rational(1, 2) <= relative_squared <= sp.Rational(6, 5)
        if step % 6 == 0:
            assert y == sp.Matrix([1, 1])
            assert relative_squared >= 1
            assert sp.det(passive.row_join(sp.Matrix([1, 3]))) > 0
        y = symmetric * y
        passive = antisymmetric * passive
    print("Physical passive-line projections and terminal transversality: exact.")


if __name__ == "__main__":
    check_marked_abel_row()
    check_angular_measure_and_kernels()
    check_physical_ladder()
