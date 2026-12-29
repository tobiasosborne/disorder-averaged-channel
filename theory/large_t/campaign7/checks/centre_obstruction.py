"""Exact checks for the spectral annulus and two Schur-column calculations.

Uses SymPy for small matrix identities. No inference about the plane from a box.
"""
from fractions import Fraction as F

from sympy import I, Matrix, Rational, eye, simplify, sqrt, symbols, zeros


def constants():
    # Normalized by d*b/pi and then d/pi.
    assert F(1, 2) - F(9 * 3, 108) == F(1, 4)
    assert F(1, 4) - F(4, 32) == F(1, 8)
    assert (F(1, 8) - F(1, 32) - F(2, 64)) / 6 == F(1, 96)
    for a in [F(1, 10), F(1, 3), F(2, 5), F(1, 2), F(7, 4)]:
        p = 1 + 2 / a
        k = p // 2 + 1
        assert 0 < k - p / 2 <= 1 and p * a == a + 2
    assert 1 + 2 / F(1, 3) == 7 and 1 + 2 / F(1, 2) == 5


def root_column():
    # One square with a magnetic phase on a single bond.
    omega = (-1 + I * sqrt(3)) / 2
    assert simplify(omega**3) == 1
    K = Matrix([[1, -omega, 0, -1],
                [-omega.conjugate(), -1, -1, 0],
                [0, -1, 2, -1],
                [-1, 0, -1, -2]])
    z = Rational(1, 3) + I / 2
    h = -K[1:, 0]
    v = (K[1:, 1:] - z * eye(3)).inv() * h
    minus = (K[1:, 1:] - z.conjugate() * eye(3)).inv() * h
    ctr = simplify(z + (h.H * v)[0])
    width = simplify((ctr - ctr.conjugate()) / (2 * I))
    assert simplify(width - (1 + (v.H * v)[0]) / 2) == 0
    G = (K - z * eye(4)).inv()
    Y = (G - G.H) / (2 * I)
    t = simplify((K[0, 0] - (ctr + ctr.conjugate()) / 2) / width)
    rhs = ((t + I) * v - (t - I) * minus) / (2 * I)
    assert (Y[1:, 0] / Y[0, 0] - rhs).applyfunc(simplify) == zeros(3, 1)
    # Positivity of the two-site compression, with each orientation retained.
    for i in (1, 2, 3):
        assert simplify(Y[0, 0] * Y[i, i] - Y[i, 0] * Y[0, i]) > 0


def resampling():
    # Rational, non-real hopping. Check the polynomial in a real increment.
    t = symbols("t", real=True)
    T = Matrix([[2, I], [-I, -1]])
    E = Matrix([[0, 0], [0, 1]])
    v = Matrix([I, 1 + I])
    G = (T - I * eye(2)).inv()
    Gt = (T + t * E - I * eye(2)).inv()
    D = 1 + t * G[1, 1]
    M = D * G - t * G * E * G
    for k in (1, 2, 3, 4):
        direct = D**k * (Gt**k * v)
        polynomial = (M**k * v).applyfunc(lambda q: q.expand())
        assert (direct - polynomial).applyfunc(simplify) == zeros(2, 1)
        assert all(q.as_poly(t).degree() <= k for q in polynomial)
    assert (G * v - Gt * v - t * (G*v)[1] * Gt[:, 1]).applyfunc(simplify) == zeros(2, 1)


if __name__ == "__main__":
    constants()
    root_column()
    resampling()
    print("Annulus constants, both Schur columns and rank-one powers passed.")
