"""Exact check of the pole and quadrature sums on a 4 by 3 open rectangle."""
import sympy as sp

t = sp.symbols("t", real=True)
sites = [(i, j) for i in range(4) for j in range(3)]
v = [2, -1, 3, 0, 4, 1, -3, 2, 5, 1, -2, 0]
n = len(sites)
h = sp.Rational(1, 2)
eta = sp.Rational(2, 3)
H = sp.diag(*v)
for a, (i, j) in enumerate(sites):
    for b, (k, l) in enumerate(sites):
        if abs(i-k) + abs(j-l) == 1:
            H[a,b] = -h
matrix = t * sp.eye(n) - H
# Origin (0,0), landing (3,1).  The inverse uses the transposed cofactor.
a, b = 0, sites.index((3,1))
q = sp.Poly(H.charpoly().as_expr().subs(H.charpoly().gen, t), t, domain=sp.QQ)
p = sp.Poly((-1)**(a+b) * matrix.minor_submatrix(a,b).det(method="domain-ge"), t,
            domain=sp.QQ)
common = p.gcd(q)
p, q = p.exquo(common), q.exquo(common)
assert q.gcd(q.diff()).degree() == 0

def shifted(poly, displacement):
    return sp.Poly(poly.as_expr().subs(t, t+displacement), t, domain=sp.QQ_I)

def residue_sum(numerator, divisor, monic):
    """Sum numerator(root)/(divisor(root)*monic'(root)) over the simple roots."""
    rem = (numerator * divisor.invert(monic)).rem(monic)
    return rem.nth(monic.degree()-1)

qc, pc = q.set_domain(sp.QQ_I), p.set_domain(sp.QQ_I)
time_sum = 2*sp.I*eta*residue_sum(pc*shifted(p, 2*sp.I*eta),
                                  shifted(q, 2*sp.I*eta), qc)
assert sp.im(time_sum) == 0
plus, minus = shifted(q, sp.I*eta), shifted(q, -sp.I*eta)
real_q = ((plus + minus)*sp.Rational(1, 2)).set_domain(sp.QQ_I)
imag_q = ((plus - minus)*(-sp.I/2)).set_domain(sp.QQ_I)
assert real_q.gcd(real_q.diff()).degree() == 0
squared_p = shifted(p, sp.I*eta) * shifted(p, -sp.I*eta)
quadrature = eta*residue_sum(squared_p, imag_q, real_q)
assert time_sum == quadrature and quadrature > 0
print("Pole count:", q.degree())
print("Exact quadrature minus time-kernel sum:", quadrature - time_sum)
print("Positive mass, numerator and denominator digits:",
      len(str(quadrature.p)), len(str(quadrature.q)))
