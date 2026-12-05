"""Referee checks. Run with the rate replays present, from this directory."""
from collections import defaultdict
from decimal import Decimal as D
from fractions import Fraction as F
import csv
import hashlib
from pathlib import Path
import numpy as np
from sympy import I, Matrix, Rational, eye, simplify

base = Path(__file__).resolve().parent
author = base.parent / 'scratch52'
def rows(file):
    with open(file) as source:
        return list(csv.DictReader(source))

def geo():
    # List the cut independently in Cartesian coordinates.
    for r in range(1,45):
        dots = [(r-j,j) for j in range(-r,2*r+1)]
        cuts = [(x,y) for x in dots for y in [(x[0]-1,x[1]),(x[0],x[1]-1)] if sum(map(abs,y))>=r]
        for j in range(r+1):
            x=(r-j,j)
            for i,increment in ((0,0),(1,1)):
                d=min(abs(x[0]-e[i][0])+abs(x[1]-e[i][1]) for e in cuts)
                assert d==2*min(j,r-j)+increment
    print("Cartesian nearest cut distances attained, r=1..44.")

def identities():
    # Clean method of images on the normal line, choose rational decaying roots.
    for c in (F(1,2),F(2),F(3)):
        for y in (F(1,3),F(2,7)):
            t=I*Rational(y)
            z=-Rational(c)*(t+1/t)
            root=Rational(c)*(t-1/t)
            assert root.as_real_imag()[1]>0 and simplify(root**2-(z*z-4*c*c))==0
            assert simplify(-(1-t*t)/root + 2/(z+root))==0
    u=F(1,2**53)
    gamma=lambda n:n*u/(1-n*u)
    assert gamma(34900)<F(4,10**12) and 2*gamma(12)<F(27,10**16)
    # Singular, noncommuting two-channel check of both operator imaginary-part identities.
    T=Matrix([[1,1],[1,1]])
    g=Matrix([[I/2,Rational(1,4)],[0,I/2]])
    Y=(g-g.H)/(2*I)
    assert (Y-g.H*g).is_positive_definite
    W=(Matrix.diag(2,-1)-I*eye(2)-T*g*T.H).inv()
    B=eye(2)+T*Y*T.H
    for v in (W.H*B*W,W*B*W.H):
        assert (v-(W-W.H)/(2*I)).applyfunc(simplify)==Matrix.zeros(2)
    print("Exact rational clean-image, operator identities and rounding constants passed.")

def benchmarks():
    ref51=rows(base.parent/'review51_scratch/directed_all.csv')
    for f in ('rate01','rate003','rate001'):
        arch=rows(author/(f+'.csv'))
        paired=(f!='rate001')
        if paired:
            replay=rows(base/(f+'.csv'))
            assert len(replay)==len(arch)
        earlier=rows(base.parent/'scratch51'/(f+'.csv')) if paired else []
        ids=sorted({x['seed'] for x in arch})
        for seed in ids:
            saved=[x for x in arch if x['seed']==seed]
            end=saved[-1]
            assert D(end['high'])-D(end['low'])<=D('.001')
            assert all(D(x['high'])-D(x['low'])>D('.001') for x in saved[:-1])
            r=int(end['L'])
            gen=np.random.default_rng(int(seed))
            vals=np.concatenate([2.309*gen.standard_normal(4*k if k else 1) for k in range(r+1)])
            assert len(vals)==1+2*r*(r+1) and np.max(np.abs(vals))<16
            digest=hashlib.sha256(vals.astype('<f8').tobytes()).hexdigest()
            print(f,seed,r,'max |V|',round(np.max(np.abs(vals)),5),'sha256 lex shell little-endian',digest)
            if paired:
                run=[x for x in replay if x['seed']==seed]
                assert len(run)==len(saved)
                for x,y in zip(run,saved):
                    for key in ('L','sites','terms','low','high','defect','tail','refinements'):
                        assert x[key]==y[key]
                old=[x for x in earlier if x['seed']==seed][-1]
                directed=next(x for x in ref51 if x['seed']==seed and D(x['rate'])==D(end['rate']) and x['shape']=='diamond')
                assert int(old['L'])==int(directed['radius'])==r
                for box in (directed,old):
                    assert D(end['low'])<=D(box['low'])<=D(box['high'])<=D(end['high'])
                print('replay',sum(D(x['elapsed_seconds']) for x in run), 'seconds; REPORT51',old['low'],old['high'],'REVIEW51',directed['low'],directed['high'])
            print('author',sum(D(x['elapsed_seconds']) for x in saved),'seconds')
if __name__=='__main__':
    geo()
    identities()
    benchmarks()
