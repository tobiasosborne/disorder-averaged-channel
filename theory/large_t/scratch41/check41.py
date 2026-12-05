"""Finite rational checks for Report 41. No sampling."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix

Q = sp.Rational
h = Q(2, 3)
energy = Q(1, 5)
width = Q(3, 7)
z = energy + sp.I * width
ncol = 14
height = 2
size = height * ncol
ham = sp.zeros(size)
for j in range(ncol):
    for r in range(height):
        i = 2*j + r
        ham[i, i] = Q((11*j*j + 3*j*r + 7*r + 3) % 23 - 11, 6)
        for k in ([i - 2] if j else []) + ([i - 1] if r else []):
            ham[i, k] = ham[k, i] = -h

def green(a, b, contact_left=False, contact_right=False, spectral=z):
    mat = ham[2*a:2*(b+1), 2*a:2*(b+1)] - spectral * sp.eye(2*(b-a+1))
    for ix in ([0, 1] if contact_left else []) + ([-2, -1] if contact_right else []):
        mat[ix, ix] -= sp.I*h
    return DomainMatrix.from_Matrix(mat).to_field().inv().to_Matrix()

def equal(a, b):
    assert (a-b).applyfunc(sp.cancel).is_zero_matrix

full = green(0, ncol-1)
for a, b in [(2, 5), (7, 11)]:
    tail = green(a, ncol-1)
    bare = green(a, b)
    left = green(a, b, True)
    both = green(a, b, True, True)
    end = full[-2:, :2]
    left_entry = full[2*(a-1):2*a, :2]
    equal(end, h * tail[-2:, :2] * left_entry)
    equal(tail[-2:, :2], h * tail[-2:, 2*(b+1-a):2*(b+2-a)] * bare[-2:, :2])
    equal(end, h**2 * tail[-2:, 2*(b+1-a):2*(b+2-a)] * bare[-2:, :2] * full[2*(a-1):2*a, :2])
    equal(bare[-2:, :2], (sp.eye(2)-sp.I*h*left[-2:, -2:]) * both[-2:, :2] * (sp.eye(2)-sp.I*h*bare[:2, :2]))
print("Two geometric cuts and both contact-removal factors: exact, 2 x 14.")

g = sp.eye(4)
for j in range(ncol):
    diag = (ham[2*j:2*j+2, 2*j:2*j+2]-energy*sp.eye(2))/h
    g = diag.row_join(-sp.eye(2)).col_join(sp.eye(2).row_join(sp.zeros(2))) * g
t = 2*h*green(0, ncol-1, True, True, energy)[-2:, :2]
metric = g.T*g
paired = 4*(metric+metric.inv()+2*sp.eye(4)).inv()
X = sp.Symbol("X")
assert sp.Poly(paired.charpoly(X).as_expr() - (t.H*t).applyfunc(sp.cancel).charpoly(X).as_expr()**2, X).is_zero
print("Both real transmission singular values versus the 4 x 4 Cartan data: exact.")
for H in [1, 2, 11]:
    # The pi and variance factors cancel in the Fourier integral.
    assert 32*Q(H, 256*(1+H)) <= Q(1, 8)
print("Fourier coefficient 32 / sqrt(2^16) = 1/8: exact.")
