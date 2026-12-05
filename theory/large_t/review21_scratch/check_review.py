"""Deterministic algebra and scalar checks for REVIEW21."""

from fractions import Fraction

import mpmath as mp
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def gaussian_rational_inverse(matrix):
    domain_matrix = DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ_I)
    return domain_matrix.inv().to_Matrix()


def check_loaded_transmission_and_flux():
    """Compare the Riccati product with the direct inverse and flux loss."""
    h, eta = sp.Rational(3, 5), sp.Rational(2, 7)
    z = sp.Rational(1, 3) + sp.I * eta
    identity = sp.eye(2)
    diagonals = [
        sp.Matrix([[sp.Rational(3, 11), -h], [-h, sp.Rational(4, 9)]]),
        sp.Matrix([[sp.Rational(5, 6), -h], [-h, sp.Rational(-7, 4)]]),
        sp.Matrix([[sp.Rational(2, 9), -h], [-h, sp.Rational(5, 7)]]),
    ]
    load = sp.Matrix([[2 * sp.I / 3, sp.Rational(1, 5)],
                      [sp.Rational(1, 5), sp.I / 4]])
    slab = sp.diag(*(block - z * identity for block in diagonals))
    for j in range(len(diagonals) - 1):
        left, right = slice(2 * j, 2 * j + 2), slice(2 * j + 2, 2 * j + 4)
        slab[left, right] = slab[right, left] = -h * identity
    loaded = slab.copy()
    loaded[-2:, -2:] -= h * load
    riccati, product = load, identity
    for block in reversed(diagonals):
        riccati = gaussian_rational_inverse((block - z * identity) / h - riccati)
        product = (product * riccati).applyfunc(sp.expand)
    direct = h * gaussian_rational_inverse(loaded)[-2:, :2]
    assert (product - direct).applyfunc(sp.simplify) == sp.zeros(2)

    # Launch from the left contact and put zero incidence at the right.
    incident = sp.Matrix([1 + sp.I, -2 * sp.I])
    contacts = slab.copy()
    contacts[:2, :2] -= sp.I * h * identity
    contacts[-2:, -2:] -= sp.I * h * identity
    source = (-sp.I * sp.sqrt(2) * h * incident).col_join(sp.zeros(4, 1))
    physical = (gaussian_rational_inverse(contacts) * source).applyfunc(sp.expand)
    reflected = sp.sqrt(2) * physical[:2, :] - incident
    transmitted = sp.I * sp.sqrt(2) * physical[-2:, :]

    def squared(vector):
        return sp.simplify((vector.H * vector)[0])

    assert sp.simplify(squared(incident) - squared(reflected)
                       - squared(transmitted) - 2 * eta * squared(physical) / h) == 0


def check_signed_remainder():
    gap, width = sp.symbols("gap width", positive=True)
    l = sp.Matrix([1, 1, 0, 0]) / sp.sqrt(2)
    r = sp.Matrix([0, 0, 1, 1]) / sp.sqrt(2)
    w = sp.Matrix([1, -1, 1, -1]) / 2
    z = sp.Matrix([1, -1, -1, 1]) / 2
    basis = sp.Matrix.hstack((l + r) / sp.sqrt(2), (l - r) / sp.sqrt(2), w, z)
    assert (basis.T * basis).applyfunc(sp.simplify) == sp.eye(4)
    hamiltonian = basis * sp.diag(0, gap, 2 * gap, 1) * basis.T
    split = l * l.T + r * r.T
    complement = sp.eye(4) - split
    abel = basis * sp.diag(*(width**2 / (x**2 + width**2)
                             for x in (0, gap, 2 * gap, 1))) * basis.T
    entry = (complement * abel * complement)[3, 0]
    assert sp.simplify(entry - (width**2 / (1 + width**2)
                                - width**2 / (4 * gap**2 + width**2)) / 4) == 0
    assert sp.simplify((hamiltonian * l).dot(hamiltonian * l)) == gap**2 / 2
    assert sp.limit(entry.subs(gap, width**2), width, 0) == -sp.Rational(1, 4)


def check_constants():
    # Rational and high-precision spot checks. The analytic inequalities are
    # established in REVIEW21, and the walk certificate is inherited.
    assert Fraction(100, 1185) == Fraction(20, 237)
    assert Fraction(6, 7) - (2 - Fraction(6, 7)) * (1 - Fraction(5464, 10000)) > 0
    assert Fraction(4)**4 < Fraction(96, 100)**4 * 12**3
    mp.mp.dps = 60
    s = mp.mpf(6) / 7
    h0 = mp.mpf(20) / 237
    c = 2 ** (-s / 2) * mp.gamma((1 - s) / 2) / mp.sqrt(mp.pi)
    nu = mp.mpf("2.693851") * c * h0**s * mp.mpf(".5464")
    assert mp.mpf(".999886") < nu < mp.mpf(".999887")
    q = 4 / (mp.mpf(".96") * 12 ** (mp.mpf(3) / 4))
    assert q < mp.mpf(".647")
    assert 17**4 < mp.exp(16)
    assert 8**4 * mp.exp(-mp.mpf(7) / 2) < 8**4
    assert 32 / mp.sqrt(2**16) < mp.mpf(".5")
    v = mp.mpf(100)
    for bound in (1616 * mp.sqrt(v) * mp.exp(-v), 68 * mp.exp(-v**2),
                  5 * mp.exp(-8 * v), 8 * mp.exp(-v / 2),
                  36 * mp.exp(-5 * v**2 / 2)):
        assert bound < 1 / v
    print(f"nu(h0) = {mp.nstr(nu, 24)}, q = {mp.nstr(q, 24)}")


if __name__ == "__main__":
    check_loaded_transmission_and_flux()
    check_signed_remainder()
    check_constants()
    print("Loaded Riccati product, contact flux and signed complement checked exactly.")
