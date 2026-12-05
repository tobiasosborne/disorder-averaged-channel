"""Exact L^k vacuum via two site indices and unnormalised Gaussian Hermites."""
import argparse, json
from collections import defaultdict, Counter
from fractions import Fraction as F
from math import factorial,prod
from pathlib import Path
import sympy as sp

HERE = Path(__file__).parent
def moments(depth):
    # encode sites x+64y, injective on the reached box for depth <=15
    assert depth <= 15
    vec = {(0,0,()):1}
    vals = [1]
    for k in range(1,depth+1):
        nv = defaultdict(int)
        for (x,y,occ),c in vec.items():
            for d in (1,-1,64,-64):
                nv[x+d,y,occ] -= 1000*c
                nv[x,y+d,occ] += 1000*c
            if x!=y:
                for t,s in ((x,2309),(y,-2309)):
                    nv[x,y,tuple(sorted((*occ,t)))] += s*c
                    if t in occ:
                        i=occ.index(t)
                        nv[x,y,occ[:i]+occ[i+1:]] += s*c*occ.count(t)
        vec={key:c for key,c in nv.items() if c}
        del nv
        val=sum(c*c*prod(factorial(i) for i in Counter(occ).values()) for (x,y,occ),c in vec.items())
        vals.append(str(F(val,1000**(2*k))))
        (HERE/'moments.json').write_text(json.dumps(vals))
        print(k,len(vec),flush=True)

def bounds():
    m=list(map(sp.Rational,json.loads((HERE/'moments.json').read_text())))
    assert m[1]==8 and m[2]==168+16*sp.Rational(2309,1000)**2
    exact={}
    for n in range(1,len(m)//2+1):
        for rate in ('1','0.3','0.1'):
            s=sp.Rational(rate)**2
            def gauss(n,offset):
                b=sp.Matrix(m[offset:offset+n])
                M=sp.Matrix(n,n,lambda i,j:s*m[i+j+offset]+m[i+j+offset+1])
                return (b.T*M.inv()*b)[0] if n else 0
            lo=s*gauss(n,0)
            r=min(n,(len(m)-1)//2)
            hi=1-gauss(r,1)
            exact[f'{n},{rate}']=[str(lo),str(hi)]
            print(n,r,rate,sp.floor(10**6*lo),sp.ceiling(10**6*hi))
    (HERE/'bounds.json').write_text(json.dumps(exact,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--depth',type=int)
    args=p.parse_args()
    if args.depth: moments(args.depth)
    bounds()
