"""Directed real Taylor remainder, separating the two path phases."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb,factorial
from remainder import walks,mom,w
scale=10**14
@lru_cache(maxsize=None)
def factor(n,m,d,k):
    total=sum(comb(k,i)*mom(n,d,i)*mom(m,d,k-i) for i in range(k+1))
    return (w*w/2)**k*total/factorial(k)
def terms(N):
    groups={}
    for s in range(22,61,2):
        k=max(0,(N-s)//2+1)
        for n in range(11,s//2+1):
            m=s-n
            for x in range(11,n+1):
                for y in range(n-x+1):
                    count=walks(n,x,y)*walks(m,x,y)
                    if count:
                        key=(s,n,x+y);groups[key]=groups.get(key,0)+count*4*(1+(n!=m))*(1+(y!=0))
    pairs=[]
    for (s,n,d),v in groups.items():
        m=s-n;k=max(0,(N-s)//2+1);weight=Q(v,factorial(n)*factorial(m))
        sign=(-1)**((m-n)//2+k)
        pairs.append((sign,s+2*k,weight*factor(n,m,d,k),weight*factor(n,m,d,k-1) if k else None))
    return pairs
def interval(pairs,t):
    power=[t**i for i in range(64)]
    bound={1:Q(0),-1:Q(0)}
    for side,e,c,b in pairs:
        u=c*power[e]
        if b is not None:u=min(u,b*power[e-2])
        bound[side]+=u
    tail=(8*t)**61/factorial(61)/(1-8*t/62)
    return bound[-1]+tail,bound[1]+tail
def up(x):return -(-x*scale).__floor__()
if __name__=='__main__':
    for N in range(22,40,2):
        pairs=terms(N);lo=0;hi=4000
        assert sum(interval(pairs,Q(hi,1000)))>Q(1,100)
        while hi-lo>1:
            mid=(lo+hi)//2
            if sum(interval(pairs,Q(mid,1000)))<=Q(1,100):lo=mid
            else:hi=mid
        a,b=interval(pairs,Q(lo,1000))
        print(N,lo,hi,up(a),up(b),flush=True)
