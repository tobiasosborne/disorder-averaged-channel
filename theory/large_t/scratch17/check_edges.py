"""Exact checks on an open 3-by-3 patch. No disorder sampling."""
from itertools import product
import sympy as sp

sites = list(product(range(3), repeat=2))
size = len(sites)
identity = sp.eye(size)
edges = [(i, j) for i in range(size) for j in range(i)
         if sum(abs(x-y) for x, y in zip(sites[i], sites[j])) == 1]

def unit(i, j):
    return identity[:, i] * identity[:, j].T

# Integer coefficients exercise each independent tensor in the hopping-time formula.
c, p, k = -2, 5, 3
edge_matrices = []
for i, j in edges:
    edge_matrices.append((unit(i, i) + unit(j, j), unit(i, i) - unit(j, j),
                          unit(i, j) + unit(j, i)))

def apply(value):
    total = sp.zeros(size)
    static = sp.zeros(size)
    for support, sign, exchange in edge_matrices:
        total += (c * support * value * support - (p + c) * sign * value * sign
                  + p * exchange * value * exchange
                  + sp.I*k*(exchange * value * support - support * value * exchange))
        static += exchange * value * exchange - sign * value * sign
    return total, static

def neighbours(i):
    return [j for j in range(size) if (max(i, j), min(i, j)) in edges]

for i, j in product(range(size), repeat=2):
    response, plateau = apply(unit(i, j))
    expected = sp.zeros(size)
    current = sp.zeros(size)
    if i == j:
        for b in neighbours(i):
            expected += unit(b, b) - unit(i, i)
            current += unit(b, i) - unit(i, b)
        hopping = p * expected + sp.I*k * current
    elif j in neighbours(i):
        expected = unit(i, j) + unit(j, i)
        hopping = ((2*c+p)*unit(i, j) + p*unit(j, i)
                   + sp.I*k*(unit(j, j)-unit(i, i)))
    else:
        hopping = sp.zeros(size)
    assert response == hopping and plateau == expected
    assert response.trace() == plateau.trace() == 0

center = sites.index((1, 1))
_, output = apply(unit(center, center))
assert sum(abs(a) for a in output.diagonal()) == 8
for m in range(10):
    coeff = [1, 31, 90, 65, 15, 1]
    assert (m+1)**5 == sum(v*sp.ff(m,j) for j,v in enumerate(coeff))
print('81 matrix units, 12 edges, center trace norm 8, factorial identity through k=9: exact')
