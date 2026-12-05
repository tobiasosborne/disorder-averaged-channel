"""Uniform real-axis remainder at a given even degree, using endpoint-restricted hopping words."""
from fractions import Fraction as Q
from math import comb,factorial
from functools import lru_cache
import sys
deg=int(sys.argv[1]) if __name__=='__main__' and len(sys.argv)>1 else 34
w=Q(2309,1000)
def walks(n,x,y):
    if (n+x+y)%2 or abs(x)+abs(y)>n:return 0
    return comb(n,(n+x+y)//2)*comb(n,(n+x-y)//2)
def poch(n,k):return factorial(n+k-1)//factorial(n-1)
def mom(n,D,k):
    if not k:return 1
    e=n-D
    # After removing all returns to a chosen site, at least D hops remain.
    limit=e//2+1
    # Convexity of rising factorials maximizes the sum by filling available bins.
    if limit==1:return Q((n+1)*poch(1,k+1),poch(n+1,k+1))
    u,v=divmod(e,limit-1)
    return Q(u*poch(limit,k+1)+(poch(v+1,k+1) if v else 0)+(D+1-u-bool(v))*poch(1,k+1),poch(n+1,k+1))
def assemble():
    # Bound contributions above the requested degree by complete unexpanded paths to total 60.
    co={}
    for s in range(22,61,2):
        k=max(0,(deg-s)//2+1);val=Q(0)
        for n in range(11,s//2+1):
            m=s-n
            for x in range(11,n+1):
                for y in range(n-x+1):
                    D=x+y;v=walks(n,x,y)*walks(m,x,y)
                    if not v:continue
                    # Two axes, signs of x, and nonzero y; overlaps may be counted twice.
                    mult=(1+(n!=m))*4*(1+(y!=0))
                    raw=sum(comb(k,i)*mom(n,D,i)*mom(m,D,k-i) for i in range(k+1))
                    val+=Q(mult*v,factorial(n)*factorial(m))*raw
        e=s+2*k;co[e]=co.get(e,Q(0))+val*(w*w/2)**k/factorial(k)
    return co
if __name__=='__main__':
    co=assemble()
    def bound(T):
        return sum(v*T**k for k,v in co.items())+(8*T)**61/factorial(61)/(1-8*T/62)
    for i in range(1,6000):
        z=Q(i,1000)
        if 2*bound(z)>Q(1,100):break
    print(f'degree {deg}, last passing thousandth',i-1,'next fails',i)
    for s in [1,2,Q(i-1,1000),Q(5,2),3]:
        r=bound(s);print(s,'symmetric radius in upward 1e-18 units',-(-r*10**18).__floor__())
