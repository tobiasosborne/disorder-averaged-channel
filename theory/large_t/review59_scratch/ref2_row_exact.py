"""Exact part of ref2_row.py (referee)."""
from fractions import Fraction as Q
from math import factorial
def mul(a,b): return (a[0]*b[0]-3*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
def coeffs(sign,N=9,R=14):
    OM=[(Q(1),Q(0)),(Q(-1,2),Q(sign,2)),(Q(-1,2),Q(-sign,2))]   # omega^k, omega=exp(sign*2 pi i/3)
    psi={(0,0):(Q(1),Q(0)),(1,0):(Q(1),Q(0))}                  # unnormalised, norm^2 = 2
    a=[psi]
    for _ in range(N):
        out={}
        for (x,y),z in a[-1].items():
            for (i,j,ph) in [(x+1,y,OM[0]),(x-1,y,OM[0]),(x,y+1,OM[x%3]),(x,y-1,OM[(-x)%3])]:
                if j<0 or abs(i)>R or j>R: continue
                t=mul(z,ph); w=out.get((i,j),(Q(0),Q(0))); out[(i,j)]=(w[0]+t[0],w[1]+t[1])
        a.append(out)
    # d0(u) = sum_{m,n} i^{n-m} u^{m+n} <a_m, X a_n>/(m! n! 2)  - <X>_0, with exp(-iuK0)=exp(iuA)
    Rr=[Q(0)]*(N+1); Sr=[Q(0)]*(N+1)
    for m in range(N+1):
        for n in range(N+1-m):
            p=q=Q(0)
            for key,val in a[m].items():
                if key in a[n]:
                    t=mul(cj(val),a[n][key]); p+=key[0]*t[0]; q+=key[0]*t[1]
            den=Q(1,factorial(m)*factorial(n)*2)
            e=(n-m)%4
            if e==0: Rr[m+n]+=p*den
            elif e==1: Sr[m+n]+=-q*den
            elif e==2: Rr[m+n]+=-p*den
            else: Sr[m+n]+=q*den
    Rr[0]-=Q(1,2)   # <X>_0 = 1/2
    return Rr,Sr
