"""Squared-gap moments for both polarization measures, from diagonal landings."""
import sympy as sp
from collections import defaultdict
from pathlib import Path
D=Path(__file__).parent
rows=defaultdict(dict)
rows[0][(0,0)]=sp.Integer(1)
for line in (D/'land.log').read_text().splitlines():
    k,x,y,raw=map(int,line.split())
    for i,j in [(x,y),(y,x)]:
        for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]:
            rows[k//2][i*a,j*b]=sp.Rational(raw,1000**k)
parts=[[],[]]
for k in range(8):
    land=rows[k]
    cross=sum(v for (x,y),v in land.items() if max(abs(x),abs(y))<=10)
    norm=sum(v*max(0,21-abs(x))*max(0,21-abs(y)) for (x,y),v in land.items())
    assert cross==int(k==0)
    for part,sgn in zip(parts,[1,-1]):
        part.append((norm/sp.Integer(21)+21*land[0,0]+2*sgn*cross)/4)
def Dn(n,m,s):
    b=sp.Matrix(m[:n])
    G=sp.Matrix(n,n,lambda i,j:s*m[i+j]+m[i+j+1])
    return (b.T*G.inv()*b)[0]
for rate in ['1','.3','.1']:
    s=sp.Rational(rate)**2
    lp,lm=[s*Dn(4,m,s) for m in parts]
    up,um=[m[0]-Dn(3,m[1:],s) for m in parts]
    print(rate,[round(float(a),6) for a in (lp,up,lm,um,1-up+lm,1-lp+um)])
