"""Exact identities for F1--F4 and independent reduction of the F5 rerun."""
from math import exp, fsum, isclose
from pathlib import Path
import sympy as sp

out = Path(__file__).resolve().parent
u, A, B, mu = sp.symbols("u A B mu", positive=True)
assert sp.integrate(B * sp.exp(-A*u)/2, (u, 0, sp.oo)) == B/(2*A)
g0, g1, g2, gc, Z = sp.symbols("g0 g1 g2 gc Z", positive=True)
k1, k2 = sp.symbols("k1 k2", positive=True)
s1, s2 = k1*g1/(mu*g0), k2*g2/(mu*g1)
assert sp.cancel((g0/g2)*s1*s2-k1*k2/mu**2) == 0
assert sp.cancel(2*Z*(g0*gc/Z)/gc/g2*(B/(2*A))-g0*B/(g2*A)) == 0

t, x = sp.symbols("t x", real=True, nonzero=True)
stretch2 = (t*t+1)/(1+x*x)
assert sp.cancel(stretch2 - t*t*(1+t**-2)/(1+x*x)) == 0
h, v = sp.symbols("h v", real=True)
column = sp.Matrix([-h, v, -h])
assert column.dot(column) == 2*h*h+v*v
# b=exp(2 c0), asinh(1/b) + log b = log(1+sqrt(1+b^2)).
assert sp.limit(sp.log(1+sp.sqrt(1+u*u))/2, u, 0, dir="+") == sp.log(2)/2

s, D, xi, delta = sp.symbols("s D xi delta", positive=True)
length = (xi*s*sp.sqrt(D)+sp.log(2))/2 + delta
assert sp.simplify(2*length/(s*sp.sqrt(D))-xi-(sp.log(2)+2*delta)/(s*sp.sqrt(D))) == 0
beta = sp.symbols("beta", positive=True)
K, left, right = sp.Matrix([[1, 2],[3, 5]]), sp.Matrix([1, 4]), sp.Matrix([2, 1])
m = 3
Q = (K/beta)**m * right
for j in range(5):
    assert sp.simplify(beta**j*left.dot(Q) - left.dot(K**(m+j)*right)/beta**m) == 0
    Q = K*Q/beta
print("Exact common-height integral, Doob cancellation, slope stretch, root moment, finite part, shift and mesh-root powers verified.")

loglines = (out / "production.txt").read_text().splitlines()
nodes = [line.split() for line in loglines if line.startswith("energy ")]
assert len(nodes) == 18
def unpack(rows):
    return [float(r[1]) for r in rows], [float(r[3]) for r in rows]
es, den = unpack(nodes[:9])
assert es == unpack(nodes[9:])[0]
num = unpack(nodes[9:])[1]
ws = [1] + [2]*7 + [1]
scale = es[-1]/8
def mass(logs):
    return scale*fsum(w*exp(y) for w,y in zip(ws,logs))
point = exp(num[0]-den[0])
integrated = mass(num)/mass(den)
weighted = fsum(w*exp(y)*exp(z-y) for w,y,z in zip(ws,den,num))/fsum(w*exp(y) for w,y in zip(ws,den))
assert isclose(integrated, weighted, rel_tol=1e-14)
assert all(exp(n-d)<point for n,d in zip(num[1:],den[1:]))
assert f"{integrated:.8f}" == "0.06862132"
assert f"{point:.10f}" == "0.0693295143"
print(f"Production coarse E=0 {point:.12g}, integrated {integrated:.12g}, change {integrated-point:.12g}.")
print("Uncertified fractions at the nine quadrature energies:")
print(*(f"{exp(z-y):.10f}" for y,z in zip(den,num)))
