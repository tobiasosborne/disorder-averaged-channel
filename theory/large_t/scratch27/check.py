"""Exact algebraic checks for REPORT27. Run from the project root."""
from fractions import Fraction as F

import sympy as sp


def step(a):
    return sp.Matrix([[a, -1], [1, 0]])


def transfer(coefficients):
    product = sp.eye(2)
    for a in coefficients:
        product = step(a) * product
    return product


a, b, c = sp.symbols("a b c", real=True)
X = transfer([a, b, c])
entries = sp.Matrix([X[1, 1], X[0, 1], X[1, 0]])
assert entries == sp.Matrix([-b, 1-b*c, a*b-1])
assert sp.expand(entries.jacobian([a, b, c]).det()**2 - b**4) == 0
assert X.det() == 1

# Test the whole-interval Schur determinant and every nontrivial
# endpoint cofactor against the two-vector transfer formula.
h = sp.Rational(5, 9)
onsite = [sp.Rational(19*((3*i+1) % 17)-61, 43) for i in range(13)]
E = sp.Rational(13, 37)
H = sp.diag(*onsite) - E * sp.eye(len(onsite))
for i in range(len(onsite)-1):
    H[i, i+1] = H[i+1, i] = -h
G = H.inv()
count = 0
for i in range(len(onsite)):
    for j in range(i+1, len(onsite)):
        left = h**2 * H[:i, :i].inv()[-1, -1] if i else 0
        right = h**2 * H[j+1:, j+1:].inv()[0, 0] if j+1 < len(onsite) else 0
        left_vec = sp.Matrix([(onsite[i]-E-left)/h, 1])
        right_row = sp.Matrix([[(onsite[j]-E-right)/h, -1]])
        interior = transfer([(v-E)/h for v in onsite[i+1:j]])
        assert h * G[i, j] * (right_row*interior*left_vec)[0] == 1
        count += 1

# The exact doubled denominator of (9), expressed in squared radii.
p = [F(1), F(7, 5)]
for j in range(1, 12):
    p.append(F(11*j-45, 37)*p[-1]-p[-2])
w_left, w_right = F(17, 7), F(23, 8)
r2 = [p[i]**2 + p[i-1]**2 for i in range(1, len(p))]
s0cos2, smsin2 = p[0]**2/r2[0], p[-1]**2/r2[-1]
total = sum(x*x for x in p) + w_left + w_right * p[-1]**2
reconstructed = (sum(r2)/r2[0] + (1+2*w_left)*s0cos2
                 + (1+2*w_right)*smsin2*r2[-1]/r2[0])
assert reconstructed == 2*total/r2[0]

# Vary the middle shear while keeping its mapped vector fixed.
z = sp.symbols("z", real=True)
rot = lambda p, q: sp.Matrix([[p, -q], [q, p]])
V = rot(sp.Rational(3, 5), sp.Rational(4, 5))
W = rot(sp.Rational(5, 13), sp.Rational(12, 13))
ell = sp.Rational(7, 11)
stretch = sp.Rational(5, 9)
left = V * sp.Matrix([[ell, sp.Rational(8, 3)], [0, 1/ell]])
middle = W * sp.Matrix([[stretch, z], [0, 1/stretch]]) * V.T
right = transfer([sp.Rational(3, 8), sp.Rational(-7, 2), sp.Rational(1, 3)])
T = right * middle * left
derivative = T.diff(z)
assert derivative.rank() == 1 and T.det().expand() == 1
expected = (right*W[:, 0]).dot(right*W[:, 0]) / ell**2
assert sp.expand(derivative.norm()**2 - expected) == 0
print(f"Passed: three-step chart and Jacobian, {count} Schur cofactors, "
      "two-lead radial denominator, and fixed-vector shear derivative.")
