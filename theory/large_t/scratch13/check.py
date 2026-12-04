"""Exact algebra checks, with a deterministic 7-by-3 open lattice. No sampling."""
from fractions import Fraction as Fr
from math import cosh, exp, log, pi, sqrt

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def cyclic_check():
    ratios = [Fr(3, 5), Fr(7, 4), Fr(2, 5), Fr(8, 7), Fr(5, 3)]
    for steps in (ratios, [1 / r for r in ratios]):
        heights = [Fr(1)]
        for q in steps:
            heights.append(heights[-1] * q)
        endpoint = heights[-1]
        masses = [s * s / sum(t * t for t in heights[:-1]) for s in heights[:-1]]
        prev = Fr(0)
        total = Fr(0)
        for i, mass in enumerate(masses):
            seq = [Fr(1)]
            for q in steps[i:] + steps[:i]:
                seq.append(seq[-1] * q)
            weight = endpoint / sum(t * t for t in seq)
            a = endpoint**2
            assert weight == endpoint * mass / (1 + (a - 1) * prev + a * mass)
            total += weight
            prev += mass
        assert total >= endpoint / (1 + endpoint**2)


def chain_check():
    # An algebraic test, with several interior sites and signed resistances.
    u = [sp.Rational(v) for v in (1, "-2/7", "3/5", "-1/9", "-3/4", "5/3")]
    h = sp.Rational(1, 13)
    path = sp.zeros(len(u))
    accum = [sp.Integer(0)]
    for i in range(len(u) - 1):
        path[i, i + 1] = path[i + 1, i] = -h
        path[i, i] += h * u[i + 1] / u[i]
        path[i + 1, i + 1] += h * u[i] / u[i + 1]
        accum.append(accum[-1] + 1 / (h * u[i] * u[i + 1]))
    assert path * sp.Matrix(u) == sp.zeros(len(u), 1)
    g = path[1:-1, 1:-1].inv()
    for i in range(1, len(u) - 1):
        assert h * g[i - 1, 0] == u[i] * (1 - accum[i] / accum[-1])
        assert h * g[i - 1, -1] == u[i] * accum[i] / (u[-1] * accum[-1])
        for j in range(1, len(u) - 1):
            assert g[i - 1, j - 1] == (
                u[i] * u[j] * accum[min(i, j)] *
                (accum[-1] - accum[max(i, j)]) / accum[-1]
            )


def column_check():
    h = sp.Rational(1, 8)
    eta = sp.Rational(1, 3)
    z = sp.Rational(1, 5) + sp.I * eta
    blocks = []
    for i in range(7):
        a = sp.diag(*(sp.Rational((3*i + 5*j) % 13 - 6, 9) for j in range(3)))
        for j in range(2):
            a[j, j+1] = a[j+1, j] = -h
        blocks.append(a)
    M = sp.diag(*blocks) - z * sp.eye(21)
    for k in range(18):
        M[k, k + 3] = M[k + 3, k] = -h
    rhs = sp.zeros(21, 1)
    rhs[10] = 1
    col = DomainMatrix.from_Matrix(M).to_field().inv().to_Matrix() * rhs
    R = sp.zeros(3)
    for i in reversed(range(4, 7)):
        R = (blocks[i] - z * sp.eye(3) - h**2 * R).inv(method="GE")
        prev = col[3*(i-1):3*i, :]
        tail = col[3*i:, :]
        assert (h * R * prev - tail[:3, :]).applyfunc(sp.cancel) == sp.zeros(3, 1)
        err = eta * (tail.H * tail)[0] - h**2 * (prev.H * ((R-R.H)/(2*sp.I)) * prev)[0]
        assert sp.cancel(err) == 0


if __name__ == "__main__":
    cyclic_check()
    chain_check()
    column_check()
    print("Cyclic weights, signed Dirichlet inverse and two-dimensional column flux: exact checks passed.")
    for disorder in (6, 4, 3, 2.309):
        ell = log(disorder)
        h = 1 / disorder
        print(disorder, *(round(x, 4) for x in
              (ell, min(1, 1/ell), 8*sqrt(h), 4*h*ell/sqrt(2*pi),
               exp(-h*h*cosh(2*ell)))))
