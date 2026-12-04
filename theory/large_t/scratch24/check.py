"""Exact arithmetic checks for Report 24."""
from fractions import Fraction as F
from math import factorial

def plateau_and_inverse(delta):
    p = F(2, delta**2 + 4)
    d, o = (1-p)/(1-2*p), -p/(1-2*p)
    assert (1-p)*d+p*o == 1
    assert (1-p)*o+p*d == 0
    return ((1-p, p), (p, 1-p)), ((d, o), (o, d))

def tensor(a, b):
    return [[a[i//2][j//2]*b[i%2][j%2] for j in range(4)]
            for i in range(4)]

px, ix = plateau_and_inverse(2)
py, iy = plateau_and_inverse(4)
p, inv = tensor(px, py), tensor(ix, iy)
assert all(sum(p[i][k]*inv[k][j] for k in range(4)) == int(i == j)
           for i in range(4) for j in range(4))
assert inv[0][3] == F(1, 16)
assert factorial(4)//factorial(2) == 12
assert factorial(2)//factorial(1) == 2
assert F(1, 8) - F(384, 100000) > F(1, 10)
print("Square inverse off-diagonal 1/16. Gaussian moments 2, 12. Lower margin verified.")
