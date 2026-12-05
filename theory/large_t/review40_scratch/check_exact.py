"""Independent exact formula and inequality checks for REVIEW40."""

from fractions import Fraction

import sympy as sp


def check_finite_identities():
    j = sp.Symbol("J", positive=True)
    v = sp.symbols("v0:4", real=True)
    adjacency = sp.Matrix([[0, 1, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1], [0, 1, 1, 0]])
    hamiltonian = sp.diag(*v) - j * adjacency
    diagonal_powers = sp.Matrix.hstack(
        *(sp.Matrix((hamiltonian**degree).diagonal()).T for degree in range(4))
    )
    scale = sp.Symbol("scale")
    scaled_det = diagonal_powers.det(method="domain-ge").subs({site: scale * site for site in v})
    vandermonde = sp.prod(v[right] - v[left] for right in range(4) for left in range(right))
    assert sp.expand(sp.Poly(scaled_det, scale).coeff_monomial(scale**6) - vandermonde) == 0

    # Compare zero-gap and diagonal-population detectors on an open square.
    coherence = sp.zeros(4)
    coherence[0, 1] = coherence[1, 0] = 1
    assert sp.trace(hamiltonian * coherence) == -2 * j
    assert sp.trace(hamiltonian**2) == sum(site**2 for site in v) + 8 * j**2


def check_walk_constants():
    u = sp.Symbol("u", real=True)
    primitive = sp.asin(u / sp.sqrt(2)) - u * sp.sqrt(2 - u**2)
    assert sp.simplify(sp.diff(primitive, u) - (2 * u**2 - 1) / sp.sqrt(2 - u**2)) == 0
    average = 2 * (primitive.subs(u, 1) - primitive.subs(u, 0)) / sp.pi
    assert sp.simplify(average - (sp.Rational(1, 2) - 2 / sp.pi)) == 0

    r = sp.Symbol("r", positive=True)
    scale = sp.Symbol("scale", positive=True)
    for degree in (1, 2, 3):
        radial = sp.integrate(r ** (2 * degree + 1) * sp.exp(-scale * r**2), (r, 0, sp.oo))
        assert sp.simplify(radial / (2 * sp.pi) - sp.factorial(degree) / (4 * sp.pi * scale ** (degree + 1))) == 0

    # Independent clean flight moment calculation, with lambda_i = 4 sin²(k_i/2).
    x, y = sp.symbols("x y", real=True)
    t = sp.symbols("t0:2", real=True)
    diff = 2 * t[0] * x + 2 * t[1] * y

    def sine_mean(poly):
        return sp.expand(sum(coef * sp.binomial(a, a // 2) * sp.binomial(b, b // 2) / 2 ** (a + b)
                             for (a, b), coef in sp.Poly(poly, x, y).terms() if a % 2 == b % 2 == 0))

    assert sine_mean(diff**2) == 2 * t[0]**2 + 2 * t[1]**2
    assert sine_mean(diff**4) == 6 * t[0]**4 + 24 * t[0]**2 * t[1]**2 + 6 * t[1]**4


def check_bound_margins():
    # Constants in the near-clean lattice cylinder proof.
    assert Fraction(1, 4) + 3 * Fraction(1, 8) == Fraction(5, 8)
    # Close-hop witness, using pi² < 10.
    assert Fraction(10, 2 * 10) == Fraction(1, 2)
    # Exact hopping mismatch, with pi² > 9, e < 3 and b <= 1/2.
    assert Fraction(1, 8) - Fraction(1, 27) > Fraction(1, 16)
    assert Fraction(1, 2) * (1 + Fraction(1, 9)) < 1
    assert 48 * 96 == 4608
    # The integrated residual discrepancies at order m are <= 8m² K_N.
    m = sp.Symbol("m", integer=True, nonnegative=True)
    assert sp.expand(8 * m**2 - (4 * m + 8 * m * (m - 1))) == 4 * m


check_finite_identities()
check_walk_constants()
check_bound_margins()
print("Exact open-square, lattice heat and clean-flight identities, and bound margins passed.")
