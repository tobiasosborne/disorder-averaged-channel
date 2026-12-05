"""Exact finite-strip checks of the conditional Abel kernel and the ladder zero."""

import sympy as sp


def open_ladder(hopping, onsite):
    matrix = sp.diag(*onsite)
    for site in range(len(onsite)):
        if site % 2 == 0:
            matrix[site, site + 1] = matrix[site + 1, site] = -hopping
        if site + 2 < len(onsite):
            matrix[site, site + 2] = matrix[site + 2, site] = -hopping
    return matrix


def check_abel_kernel():
    source, landing = sp.symbols("source landing", real=True)
    h, energy, eta = sp.Rational(2, 3), sp.Rational(1, 3), sp.Rational(2, 5)
    z = energy + sp.I * eta
    ports = [0, 4]
    other = [1, 2, 3, 5]
    matrix = open_ladder(h, [source, 2, -1, 3, landing, sp.Rational(1, 7)])
    full = matrix - z * sp.eye(6)

    # Start with the full determinant and cofactor, with both port variables free.
    determinant = sp.Poly(full.det(method="berkowitz").expand(), landing)
    alpha, beta = determinant.all_coeffs()
    cofactor = sp.expand(full.cofactor(*ports))
    cofactor_sq = sp.simplify(cofactor * sp.conjugate(cofactor))
    assert cofactor_sq > 0 and not cofactor.free_symbols

    # The upper-half-plane root in the landing variable gives its Poisson kernel.
    root = -beta / alpha
    absorption = sp.Poly(sp.im(-beta * sp.conjugate(alpha)).expand(), source)
    quadratic, linear, constant = absorption.all_coeffs()
    discriminant = quadratic * constant - linear**2 / 4
    center = -linear / (2 * quadratic)
    width_sq = discriminant / quadratic**2
    flat_mass = sp.pi * eta * cofactor_sq / sp.sqrt(discriminant)
    assert quadratic > 0 and discriminant > 0

    # Compare with the report's independent deleted-graph construction.
    deleted_resolvent = (matrix.extract(other, other) - z * sp.eye(4)).inv()
    coupling = matrix.extract(other, ports)
    response = (z * sp.eye(2) + coupling.T * deleted_resolvent * coupling).applyfunc(sp.simplify)
    a_shift, b_shift, g = response[0, 0], response[1, 1], response[0, 1]
    a, b = sp.im(a_shift), sp.im(b_shift)
    p, c = sp.re(g), sp.im(g)
    lifted = sp.eye(2).col_join(-deleted_resolvent * coupling)
    gram_det = sp.simplify((lifted.H * lifted).det())
    current_sq = sp.simplify(g * sp.conjugate(g) / gram_det)
    assert sp.cancel(root - b_shift - g**2 / (source - a_shift)) == 0
    assert sp.simplify(center - sp.re(a_shift) + p * c / b) == 0
    assert sp.simplify(width_sq - (a*b-c**2)*(a*b+p**2)/b**2) == 0
    assert sp.simplify(flat_mass - sp.pi * current_sq / sp.sqrt(current_sq + eta**2)) == 0

    # The identity holds as a two-potential density, before multiplying by either Gaussian.
    port_density = eta / sp.pi * cofactor_sq / (
        determinant.as_expr() * sp.conjugate(determinant.as_expr())
    )
    cauchy = sp.sqrt(width_sq) / (sp.pi * ((source - center)**2 + width_sq))
    poisson = sp.im(root) / (sp.pi * ((landing - sp.re(root))**2 + sp.im(root)**2))
    assert sp.cancel(port_density - flat_mass * cauchy * poisson) == 0
    print("2 x 3 ladder: exact full-matrix Abel density equals Cauchy–Poisson density.")


def check_ladder_zero():
    h, eta = sp.symbols("h eta", positive=True)
    z = sp.Symbol("z")
    matrix = open_ladder(h, [0, 1, -1, 0])
    ports, other = [0, 3], [1, 2]
    resolvent = (matrix.extract(other, other) - z * sp.eye(2)).inv()
    coupling = matrix.extract(other, ports)
    g = sp.factor((coupling.T * resolvent * coupling)[0, 1])
    assert sp.cancel(g - 2 * h**2 * z / (1 - z**2)) == 0
    assert g.subs(z, 0) == 0
    assert sp.simplify(g.subs(z, sp.I * eta) - 2 * sp.I * h**2 * eta / (1 + eta**2)) == 0
    gram = sp.eye(2) + coupling.T * coupling / (1 + eta**2)
    assert sp.simplify(gram.det() - 1 - 4 * h**2 / (1 + eta**2)) == 0
    print("2 x 2 ladder: exact g(0) = 0, g(i eta) = 2 i h² eta/(1 + eta²).")


if __name__ == "__main__":
    check_abel_kernel()
    check_ladder_zero()
