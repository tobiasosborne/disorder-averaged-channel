"""Small exact checks for H1. No random field or quadrature."""
from fractions import Fraction
from sympy import I, Matrix, Rational, conjugate, eye, im, simplify, symbols

a, b, eta = symbols("a b eta", real=True)
m = 1 / ((a + I*eta)*(b - I*eta))
assert simplify(eta*(m-conjugate(m)) - 2*I*(a-b)*eta**2 /
                ((a**2+eta**2)*(b**2+eta**2))) == 0

# The angular update of the centred row in Lemma 8.1.
q, v = symbols("q v", real=True)
g = 1/(v-I*eta)
lp, lm = symbols("lp lm")
assert simplify((1+q*g)*(1+q*conjugate(g))*
                (lp/(1+q*conjugate(g))-lm/(1+q*g))
                - (1+q*conjugate(g))*(lp-lm)-2*I*q*im(g)*lp) == 0
assert simplify(im(g)*g/conjugate(g) - eta*g**2) == 0

# Non-real, non-reciprocal two-site data for Lemma 10.2. The imaginary
# part of the centre is a Gram matrix, as required in the argument.
basis = Matrix([[1, 1+I], [I, -1], [1, 0]])
zeta = Matrix([[2, 1-3*I], [1+3*I, 3]]) + I*basis.H*basis
C = Matrix([[1, I, -1], [-I, 0, I], [-1, -I, 2]])
assert C.H == C
values = Matrix.diag(Rational(1, 5), Rational(-3, 5))
G = (values-zeta).inv().applyfunc(simplify)
W = (basis*G).applyfunc(simplify)
D = ((G-G.H)/(2*I)).applyfunc(simplify)
assert (D-W.H*W).applyfunc(simplify) == 0*eye(2)
B = (W.H*C*W).applyfunc(simplify)
c, d = Rational(2, 3), Rational(-1, 3)
p, h = zeta[0, 1], zeta[1, 0]
assert p != conjugate(h)
z = simplify(1/(values[1,1]-zeta[1,1]))
V = im(zeta[1,1])
u, w = basis[:, 0], basis[:, 1]
L12 = (u.H*(C-c*eye(3))*w)[0]
L22 = (w.H*(C-d*eye(3))*w)[0]
err = z*p*(B[0,0]-c*D[0,0])+conjugate(G[0,0])*z*(
    L12-I*conjugate(h)*(d-c)/2+conjugate(z*h)*L22)
assert simplify(B[0,1]-(c*G[0,1]-d*conjugate(G[1,0]))/(2*I)-err) == 0
assert simplify(z*(I/2+conjugate(z)*V)-I*conjugate(z)/2) == 0

assert 4 * 33**20 < 10**34
assert Fraction(3,50)-Fraction(8,720)-Fraction(1,25) > Fraction(1,10000)
assert Fraction(87,50)**2 > 3
assert 1+50*(4+2*Fraction(87,50)) == 375
print("H1 symbolic and rational checks passed")
