"""Exact rational step-envelope sums and a small seeded rectangular Weyl disc."""
import argparse
from fractions import Fraction as F
import math
import re
from pathlib import Path
import numpy as np
import sympy as sp
from sympy.polys.matrices import DomainMatrix

def inverse(matrix):
    return DomainMatrix.from_Matrix(matrix.applyfunc(sp.expand_complex)).convert_to(sp.QQ_I).inv().to_Matrix()

root = Path(__file__).resolve().parents[3]

def envelope():
    node = (root/'nodes/tn-endpoints.tex').read_text()
    table = node.split(r'\begin{center}', 1)[1].split(r'\end{center}', 1)[0]
    table = table.replace(r'2.28\cdot10^{-15}', '2.28e-15').replace(
        r'6.92711118\cdot10^{-9}', '6.92711118e-9')
    entries = sorted((int(i),F(t),F(u)) for i,t,u in
                     re.findall(r'\$(\d+)\$\s*&\s*\$([^$]+)\$\s*&\s*\$([^$]+)\$',table))
    assert [i for i,t,u in entries] == list(range(1,18))
    ceilings = [u for _,_,u in entries] + [F('.999944565749')]
    for rate in map(F,['1','.3','.1','.03']):
        down = up = ceilings[0]
        for j, (_,t,_) in enumerate(entries):
            jump = ceilings[j+1]-ceilings[j]
            x = rate*t/32
            assert jump > 0 and x < 1
            poly = sum((-x)**k/math.factorial(k) for k in range(24))
            down += jump * poly**32
            up += jump * (poly + x**24/math.factorial(24))**32
        assert math.ceil(10**9*down)==math.ceil(10**9*up)
        print(f'envelope rate {rate} upper-billionth {math.ceil(10**9*up)}')

def disk():
    # Real binary64 fields, first three rings of one seed. Exact radius-one
    # diamond root ball with an eight-dimensional terminal.
    rng = np.random.default_rng(510000)
    shell = [[(x,y) for x in range(-j,j+1) for y in range(-j,j+1) if abs(x)+abs(y)==j]
             for j in range(3)]
    p = sum(shell[:2],[])
    q = shell[2]
    values = [sp.Rational(float(v)) for j in range(3)
              for v in 2.309*rng.standard_normal(len(shell[j]))]
    def edge(x,y):
        return int(abs(x[0]-y[0])+abs(x[1]-y[1])==1)
    H = sp.diag(*values[:5])-sp.Matrix([[edge(x,y) for y in p] for x in p])
    T = sp.Matrix([[edge(x,y) for y in q] for x in p])
    z = (1+sp.I)/2
    b = sp.Rational(1,2)
    G = inverse(H-z*sp.eye(5))
    B = b*sp.eye(8) + (T.T*G*T).applyfunc(sp.im)
    w = (G*T)[0,:]
    U = inverse(B)
    offset = sp.simplify(sp.I*(w*U*w.T)[0]/2)
    center = sp.simplify(G[0,0]+offset)
    rad = sp.simplify((w*U*w.conjugate().T)[0]/2)
    assert rad.is_positive
    # Compare exact two-step Schur to direct inverse with an 8-site last ring.
    g = sp.diag(*(1/(v-z) for v in values[5:]))
    ring = inverse(H[1:,1:]-z*sp.eye(4)-T[1:,:]*g*T[1:,:].T)
    schur = 1/(values[0]-z-(H[0,1:]*ring*H[1:,0])[0])
    direct = inverse(H-z*sp.eye(5)-T*g*T.T)[0,0]
    assert sp.simplify(direct-schur)==0
    assert sp.simplify(rad**2-sp.re(direct-center)**2-sp.im(direct-center)**2).is_nonnegative
    # The author plaquette uses one terminal scalar, hence its loaded value
    # has exactly the full radius.
    P = sp.Matrix([[1,-1,-1],[-1,2,0],[-1,0,-1]])
    C = sp.Matrix([0,1,1])
    R = inverse(P-z*sp.eye(3))
    q = (R*C)[0]
    m = b+sp.im((C.T*R*C)[0])
    c = sp.simplify(R[0,0]+sp.I*q*q/(2*m))
    r = sp.simplify(q*q.conjugate()/(2*m))
    val = inverse(P-z*sp.eye(3)-C*C.T/(3-z))[0,0]
    assert c == sp.Rational(5,9)+sp.I*sp.Rational(73,81)
    assert r == sp.Rational(8,81)
    assert sp.simplify(val) == sp.Rational(131,255)+sp.I*sp.Rational(69,85)
    assert sp.simplify(sp.re(val-c)**2+sp.im(val-c)**2-r*r)==0
    print('seed 510000, diamond radius 1, exact centre/radius/loaded (display rounded)')
    print(center.evalf(16), rad.evalf(16), direct.evalf(16))
    print('exact plaquette centre/radius/loaded', c,r,sp.simplify(val))

if __name__ == '__main__':
    envelope()
    disk()
