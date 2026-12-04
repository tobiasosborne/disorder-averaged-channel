"""Exact checks for REPORT18. No disorder realizations."""
from itertools import combinations
from math import comb
import sympy as sp

sites = [(i, j) for i in range(-2, 5) for j in range(-3, 4)]
configs = list(combinations(sites, 2))
axis = lambda i: (i, 0)

def conf(i, j):
    return tuple(sorted((axis(i), axis(j))))

def move(a, b):
    removed = set(a) - set(b)
    added = set(b) - set(a)
    if len(removed) != 1:
        return False
    (x, y), = removed
    (v, w), = added
    return abs(x - v) + abs(y - w) == 1

def row(a, b):
    return {i: int(i in a) - int(i in b) for i in set(a) ^ set(b)}

def dot(a, b):
    return sum(v * b.get(i, 0) for i, v in a.items())

def gram3(a, b, c):
    aa, bb, cc = dot(a, a), dot(b, b), dot(c, c)
    ab, ac, bc = dot(a, b), dot(a, c), dot(b, c)
    return aa*bb*cc + 2*ab*bc*ac - aa*bc**2 - bb*ac**2 - cc*ab**2

def chart_check(x, y, expected):
    nx = [c for c in configs if move(x, c)]
    ny = [c for c in configs if move(y, c)]
    common = set(nx) & set(ny)
    assert common == set(expected)
    d = row(y, x)
    for c, base in [(c, x) for c in ny] + [(c, y) for c in nx]:
        p = row(c, base)
        assert dot(d, d)*dot(p, p) - dot(d, p)**2 >= 1
        if c in common:
            dependent = {v for v in configs if gram3(d, p, row(v, x)) == 0}
            assert dependent == {x, y, *expected}
        else:
            assert all(gram3(d, p, row(v, x)) > 0 for v in common)
    return len(nx) + len(ny), len(common)

print("7 x 7 open patch,",len(configs),"configurations")
for x, y, expected in [(conf(0,1), conf(1,2), [conf(0,2)]),
                       (conf(0,1), conf(0,3), [conf(0,2)]),
                       (conf(0,3), conf(1,2), [conf(1,3),conf(0,2)])]:
    print("first-neighbour chart entries, common intermediates:", chart_check(x,y,expected))
assert len(configs) == comb(49, 2)
z, v, t = sp.symbols("z v t",real=True)
matrix = sp.Matrix([[-z, -sp.sqrt(2), 0],[-sp.sqrt(2), v, -sp.sqrt(2)],[0,-sp.sqrt(2),z]])
p = sp.expand((t*sp.eye(3)-matrix).det())
assert sp.expand(p-(t**3-v*t**2-(z*z+4)*t+v*z*z)) == 0
assert (t*sp.eye(3)-matrix).cofactor(0,2) == 2
disc = sp.discriminant(p,t)
kernel = sp.factor((8*v*v+24*(z*z+4))/disc)
assert sp.simplify(kernel.subs(v,0)-6/(z*z+4)**2) == 0
assert sp.integrate(kernel.subs(v,0),(z,-sp.oo,sp.oo)) == 3*sp.pi/8
assert sp.integrate(2/(z*z+4),(z,-sp.oo,sp.oo)) == sp.pi
print("cubic, cofactor, discriminant kernel, integrals: exact")
a, u, delta = sp.symbols("a u delta")
assert sp.factor((1/a+1/(delta-u-a)).subs({delta:0,u:0})) == 0
print("two-path cancellation: exact")

# Exact discrete commutators for (13) and the deletion generator of section 9.
# The vector convention is least-significant bit at the left endpoint.
from fractions import Fraction

fields = (2, 11, 25, 45, 70, 100, 145)
interaction = 3
length = len(fields)
def occ(mask, k):
    return int(0 <= k < length and mask & (1 << k) != 0)

def energy(mask):
    return (sum(occ(mask,i) * fields[i] for i in range(length))
            + interaction * sum(occ(mask,i) * occ(mask,i+1) for i in range(length-1)))

transitions = 0
for mask in range(1 << length):
    for l in range(length-1):
        r = l+1
        if occ(mask,l) == occ(mask,r):
            continue
        moved = mask ^ (1 << l) ^ (1 << r)
        epsilon = occ(moved,l) - occ(mask,l)
        omega = fields[l] - fields[r] + interaction * (occ(mask,l-1)-occ(mask,r+1))
        gap = energy(moved)-energy(mask)
        assert gap == epsilon * omega
        # F=-(Gamma-Gamma*)/Omega, with the hopping entry -1.
        assert gap * Fraction(-epsilon,omega) == -1
        for site,sign in ((l,-1),(r,1)):
            comm_hop_n = occ(moved,site)-occ(mask,site)
            assert gap * Fraction(sign,omega) + comm_hop_n == 0
        transitions += 1
print("7-site spin commutators: exact on",transitions,"oriented transitions")
