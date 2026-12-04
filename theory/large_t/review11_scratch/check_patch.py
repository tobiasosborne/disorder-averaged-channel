"""Exact rational and complex-rational identities on an induced 5 by 3 patch."""

import sympy as sp
from sympy.polys.matrices import DomainMatrix


def inverse(matrix):
    return DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ_I).inv().to_Matrix()


def determinant(matrix):
    rational = DomainMatrix.from_Matrix(matrix).convert_to(sp.QQ_I)
    return rational.domain.to_sympy(rational.det())


points = [(x, 1) for x in range(5)] + [(x, y) for y in (0, 2) for x in range(5)]
indices = range(len(points))
segment = list(range(5))
sea = list(range(5, len(points)))
h = sp.Rational(1, 23)
eta = sp.Rational(1, 391)

def adjacent(i, j):
    return sum(abs(x - y) for x, y in zip(points[i], points[j])) == 1

real = sp.diag(*(sp.Rational(2 * i + 5, 17) for i in indices))
for i in indices:
    for j in indices:
        if adjacent(i, j):
            real[i, j] = -h
zmatrix = real - sp.I * eta * sp.eye(len(points))
resolvent = inverse(zmatrix)
sea_real = real.extract(sea, sea)
mix = real.extract(segment, sea)
sea_elimination = sp.eye(len(points))
sea_elimination[5:, :5] = -inverse(sea_real) * mix.T
block = sea_elimination.T * real * sea_elimination
assert block[:5, 5:] == sp.zeros(5, 10)

congruence = sea_elimination
for i in range(3):
    shear = sp.eye(len(points))
    for j in range(i + 2, 5):
        shear[i + 1, j] = -block[i, j] / block[i, i + 1]
    block = shear.T * block * shear
    congruence = congruence * shear
link_scaling = [sp.S.One]
for i in range(4):
    link_scaling.append(-h / (link_scaling[-1] * block[i, i + 1]))
scaling = sp.diag(*link_scaling, *(sp.S.One for _ in sea))
congruence = congruence * scaling
block = scaling.T * block * scaling
assert congruence.T * real * congruence == block
assert block.extract(sea, sea) == sea_real
assert all(block[i, j] == (-h if abs(i - j) == 1 else 0)
           for i in segment for j in segment if i != j)
assert (congruence.T * zmatrix * congruence ==
        block - sp.I * eta * congruence.T * congruence)

sea_complex = zmatrix.extract(sea, sea)
schur = zmatrix.extract(segment, segment) - mix * inverse(sea_complex) * mix.T
cofactor = determinant(schur.extract(segment[:-1], segment[1:]))
assert sp.expand((cofactor / determinant(schur)).expand(complex=True)
                 - resolvent[0, 4]) == 0
assert sp.expand(determinant(zmatrix) -
                 determinant(sea_complex) * determinant(schur)) == 0
print("5x3 patch: sea elimination, real chain congruence, complex metric, "
      "Schur determinant and endpoint minor identities all hold exactly.")

source, target = 0, 4
inner = [i for i in indices if points[i][0] <= 1]
shell = [i for i in indices if points[i][0] == 2]
exterior = [i for i in indices if points[i][0] >= 3]
left = inverse(zmatrix.extract(inner, inner))
right = inverse(zmatrix.extract(exterior, exterior))
value = sum(h**2 * left[inner.index(source), inner.index(u)] *
            resolvent[v, w] * right[exterior.index(t), exterior.index(target)]
            for u in inner for v in shell if adjacent(u, v)
            for w in shell for t in exterior if adjacent(w, t))
assert sp.expand(value - resolvent[source, target]) == 0
print("5x3 patch: the two-cut resolvent identity with the full intermediate-layer factor holds exactly.")
