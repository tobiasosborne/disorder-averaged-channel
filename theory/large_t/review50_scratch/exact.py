"""Exact Gaussian-polynomial test at a plaquette launch, through t^6, J=sigma=1."""
from collections import defaultdict
from fractions import Fraction as Q
from math import factorial, prod, sqrt, sinh, exp, expm1, log
from itertools import product
from functools import lru_cache

order=6
zero=(0,)*4
# A vector term is (particle site, exponent tuple) with a real coefficient.
powers=[{(0,zero):1}]
for _ in range(order):
    result=defaultdict(int)
    for (x,e),c in powers[-1].items():
        for y in [x^1,x^2]:
            result[y,e]-=c
        f=list(e)
        f[x]+=1
        result[x,tuple(f)]+=c
    powers.append(result)

def diff(poly,x):
    res={}
    for (site,e),coef in poly.items():
        if e[x]:
            f=list(e)
            f[x]-=1
            res[site,tuple(f)]=e[x]*coef
    return res

@lru_cache(None)
def moment(e):
    return 0 if any(i%2 for i in e) else prod(prod(range(1,i,2)) for i in e)

def inner(a,b):
    return sum(c*d*moment(tuple(i+j for i,j in zip(e,f)))
               for (x,e),c in a.items() for (y,f),d in b.items() if x==y)

def series_inner(a,b,k):
    val=[Q(0),Q(0)]
    for l in range(k+1):
        m=k-l
        z=(l-m)%4
        val[z%2]+=([1,1,-1,-1][z]*
                   Q(inner(a[l],b[m]),factorial(l)*factorial(m)))
    return val

d=[[diff(poly,x) for poly in powers] for x in range(4)]
dd=[[[diff(poly,y) for poly in d[x]] for y in range(4)] for x in range(4)]
for k in range(order+1):
    g=[]
    for x,y in product(range(4),repeat=2):
        gram=series_inner(d[x],d[y],k)
        anom=series_inner(powers,dd[x][y],k)
        assert gram[1]==anom[1]==0 and gram[0]==-anom[0]
        g.append(gram[0])
    # sum over x,y gives the squared norm of the uniform derivative (unnormalized).
    assert sum(g)==int(k==2)
    if k==4:
        print("t^4 raw Gram, row at launch:", *g[:4])
print("every coefficient of G is real and B=-G through order 6, all 16 entries")
coef=Q(1,2)-Q(1,196)-Q(1,28)
assert coef>Q(1,4)
print("matrix element factor",coef,"square exceeds 1/16")
def bound(r,a,t):
    v=2*sinh(a)
    return 2*sqrt(2)*exp(-a*r)*expm1(v*t)/v
for r,a,t in [(12,log(12),1),(12,log(6),2),(180,1,64)]:
    v=bound(r,a,t)
    print("r,t,L,6(sigma t)^2 L",r,t,v,6*(2.309*t)**2*v)
