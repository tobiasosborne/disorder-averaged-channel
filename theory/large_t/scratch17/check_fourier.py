"""Exact Fourier blocks for a nonuniform momentum marginal on a square torus."""
from collections import defaultdict
from itertools import product
import sympy as sp

side = 4
sites = list(product(range(side), repeat=2))
zero = (0, 0)
steps = [(1, 0), (0, 1)]
c, p, k, q = -2, 5, 3, 2

def add(i, j):
    return tuple((a+b) % side for a, b in zip(i, j))

def diff(i, j):
    return tuple((a-b) % side for a, b in zip(i, j))

def dot(i, j):
    return sum(a*b for a, b in zip(i, j))

def internal(i):
    return sp.Matrix([sp.Rational(3,5), (-1)**i[0] * sp.Rational(4,5)])

def lift(action):
    vector = sp.zeros(2*len(sites), 1)
    for i, j, value in action:
        row = 2*sites.index(i)
        vector[row:row+2, :] += value*internal(j)/side
    return vector

terms = defaultdict(int)
full = sp.zeros(2*len(sites))

def add_local(left, right, weight):
    global full
    full += weight * lift(left) * lift(right).H
    for i, a, lval in left:
        if i != zero:
            continue
        for j, b, rval in right:
            terms[a,diff(b,j),j] += weight*lval*rval.conjugate()

ident = [(i,i,1) for i in sites]
full += q*lift(ident)*lift(ident).H
for i in sites:
    add_local([(i,i,1)], [(i,i,1)], -q)
    for step in steps:
        j = add(i,step)
        support, sign = [(i,i,1),(j,j,1)], [(i,i,1),(j,j,-1)]
        exchange = [(i,j,1),(j,i,1)]
        for left, right, weight in [(support,support,c),(sign,sign,-c-p),
                                    (exchange,exchange,p),(exchange,support,sp.I*k),
                                    (support,exchange,-sp.I*k)]:
            add_local(left,right,weight)

parity = sp.diag(*[entry for i in sites for entry in (1,(-1)**i[0])])
spatial = sp.Matrix([[sp.I**dot(i,j)/side for j in sites] for i in sites])
transform = parity*sp.kronecker_product(spatial,sp.eye(2))
actual = sp.simplify(transform.H * full * transform)
expected = sp.zeros(2*len(sites))
for m, momentum in enumerate(sites):
    block = sp.zeros(2)
    for (u,v,j), value in terms.items():
        block += value * sp.I**dot(momentum,j) * internal(u)*internal(v).H/len(sites)
    if momentum == zero:
        block += q*internal(zero)*internal(zero).H
    expected[2*m:2*m+2,2*m:2*m+2] = block
assert actual == expected
assert full.trace() == 0
print('4x4 torus, 2 reference flags, 16 Fourier blocks, special zero mode: exact')
