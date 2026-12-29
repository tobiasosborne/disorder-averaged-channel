"""Exact margins and local identities in notes/positive-energy.md. No sampling."""
from fractions import Fraction as F
from math import isqrt

from sympy import I, Matrix, Rational, diag, eye, simplify, sqrt, zeros


def uniform_checks():
    # alpha = (9 + sqrt(17))/4, mu = (sqrt(17) - 1)/4.
    a, u = (9 + sqrt(17)) / 4, (sqrt(17) - 1) / 4
    assert (u * (a-2)).expand() == 1
    assert (2 * (1-u) * (a-1)).expand() == 1
    assert Rational(3, 4) < u < Rational(4, 5)
    assert a + u > Rational(81, 20) and a > Rational(13, 4)
    assert (F(7, 8))**4 > F(1, 2)
    assert 20 * 128**2 * 162 < 2**26
    assert 26 + 92 - 650 + 64 + 3 + 223 == -242
    assert 3 + 10 - 32 + 18 == -1
    assert 7 + 92 - 650 + 64 + 80 == -407
    assert 7 + 92 - 650 + 320 + 1 == -230
    assert (128**2)**20 < (2**8)**20 * 2**128
    assert 2 * F(1, 128) < F(1, 40)  # log(2) > 1/2
    assert 4 * 3 * 3 * 2**90 < 2**198
    assert (130 + 2048) * 256 < 2**20
    assert 800 * 2**16 * 2**14 < 2**40
    assert 2 * 2 * 7**2 < 2**8
    assert 54 + F(25 * 4, 128) < 56
    assert 2 * (56 * 48 + 1) < 2**13
    assert 384 * 2**13 <= 2**23 and 5 * 384 <= 2**23
    assert 40 + 24 + 23 - 108 == -21


def at_scale(ell):
    root17 = isqrt(17 * ell**2)
    m_exp = (root17 - ell) // 4
    m, R = 2**m_exp, 2**ell
    k = (R // m)**2
    assert k <= m and k**2 >= m
    d = F(1, 2**40 * ell**4 * m**2)
    L = 2**30 * ell**2 * R
    h = 2**12 * ell**2 * L
    N, M = 16 * ell * h, h // (256 * ell)
    eps2 = F(1, 2**220 * ell**18 * m)
    zeta2 = F(m, 2**320 * ell**24 * R**2)
    alpha2 = zeta2 / (d * L)**2
    assert N <= 2**(3 * ell) and 45 * N * d <= 1
    assert 2 * ell / d <= 2**(4 * ell)
    assert F(1, 2**(6 * ell)) <= eps2 and 16 * zeta2 <= eps2
    assert d * L**2 == 2**20 * k and d * L <= 1
    assert alpha2 == F(m, 2**300 * ell**20 * k**2) <= F(1, 2**146)
    assert alpha2 * k**2 / L**2 == zeta2 / 2**40
    assert N // 4 - m > R and 3 * R < L
    spread = 112 * ell**2 * m + 1
    assert (1 + 14 * ell) * (M + R) + spread <= h // 8
    assert (1 + 14 * ell) * (L + R) + spread <= 16 * ell * L
    assert (4 * ell + 4) * m < min(8 * ell * m, h // 16)
    assert N == M * 2**12 * ell**2 and 12 * ell * h < N
    assert eps2 * zeta2 * M**2 == F(1, 2**472 * ell**36)
    assert 4**(2 * ell) >= 1024 * N

    def tail(s):
        power = (9 * s + isqrt(17 * s**2)) // 4
        return F(1, 2**(650 + power) * s**32)

    diameter = F(0)
    for s in range(2 * (ell - m_exp), ell):
        r = 2**s
        factor = F(r**2, k**2) + (F(r**2, m**2) / eps2 if r >= m else 0)
        diameter += 20 * ell * r * (128*ell)**2 * factor * 162 * N**2 * tail(s)
    assert diameter <= F(R, 2**200)
    assert 81 * N**2 * tail(m_exp) * 2**80 <= F(1, 2**407)
    assert 81 * N**2 * tail(ell) / zeta2 <= F(1, 2**215)


def magnetic_strip():
    # Horizontal bonds are real. The vertical phase advances by 2*pi/3.
    omega = (-1 + I * sqrt(3)) / 2
    v = [1, omega, omega.conjugate()]
    blocks = [Matrix([[x % 2, -v[-x % 3]], [-v[x % 3], (x+1) % 2]])
              for x in range(9)]
    D = diag(*blocks)
    for x in range(8):
        D[2*x:2*x+2, 2*x+2:2*x+4] = -eye(2)
        D[2*x+2:2*x+4, 2*x:2*x+2] = -eye(2)
    assert D == D.H

    def solution(left, right):
        z = [Matrix(left), Matrix(right)]
        for x in range(1, 8):
            z.append((blocks[x] * z[-1] - z[-2]).applyfunc(lambda q: q.expand()))
        z = Matrix.vstack(*z)
        assert (D*z)[2:-2, :].applyfunc(simplify) == zeros(14, 1)
        return z

    f = solution([1, 0], [1, 1])
    w = solution([0, 1], [2, 1])
    cuts = [diag(*(int(x <= i) for x in range(9) for _ in range(2)))
            for i in range(7)]
    a, b = cuts[4] - cuts[2], cuts[5] - cuts[3]
    flux = simplify((w.H * (D*cuts[3] - cuts[3]*D) * f)[0])
    assert flux != 0
    assert simplify(((a*w).H * D * (b*f))[0] + flux) == 0
    F0 = (cuts[6] - cuts[1]) * f
    for c in (a, b):
        assert (c * D * F0).applyfunc(simplify) == zeros(18, 1)
        B = D*c - c*D
        assert 2*c*B == D*c**2 - c**2*D + c*B - B*c

    # An exact spectral sign with a non-real matrix and c D F = 0.
    D = Matrix([[0, -I, 0], [I, 0, -1], [0, -1, 0]])
    S = D / sqrt(2) + eye(3) - D**2 / 2
    assert S * S == eye(3) and S.H == S and S*D == D*S
    F0, c = Matrix([1, I, I]), diag(0, 1, 0)
    assert c * D * F0 == zeros(3, 1)
    B = D*c - c*D
    lhs = (c*F0).H * S * D * c*F0
    rhs = ((S*D*F0).H * c**2 * F0 + (S*F0).H * (c*B-B*c) * F0)/2
    rhs += ((S*c - c*S)*F0).H * B*F0
    assert simplify((lhs-rhs)[0]) == 0


if __name__ == "__main__":
    uniform_checks()
    for exponent in (128, 129, 165, 256, 511):
        at_scale(exponent)
    magnetic_strip()
    print("Positive-form constants and magnetic-strip flux checks passed.")
