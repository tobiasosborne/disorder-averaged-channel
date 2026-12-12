"""Referee check for R1(v) (EXACT, clean): single-row packets in the PLANE versus at the WALL.
Original gauge A(x+e1,x)=1, A(x+e2,x)=omega^{x1}, omega=exp(sign*2 pi i/3); numbers p+q*sqrt(-3), p,q rational.
d0(u) = sum_k (R_k + S_k sqrt3) u^k for psi = (c0*delta_(0,0) + c1*delta_(1,0))/norm on row 0."""
from fractions import Fraction as Q
from math import factorial
def mul(a,b): return (a[0]*b[0]-3*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cj(a): return (a[0],-a[1])
def coeffs(sign,wall,c1,N=9):
    OM=[(Q(1),Q(0)),(Q(-1,2),Q(sign,2)),(Q(-1,2),Q(-sign,2))]
    psi={(0,0):(Q(1),Q(0)),(1,0):c1}
    n2=1+c1[0]*c1[0]+3*c1[1]*c1[1]
    a=[psi]
    for _ in range(N):
        out={}
        for (x,y),z in a[-1].items():
            for (i,j,ph) in [(x+1,y,OM[0]),(x-1,y,OM[0]),(x,y+1,OM[x%3]),(x,y-1,OM[(-x)%3])]:
                if wall and j<0: continue
                t=mul(z,ph); w=out.get((i,j),(Q(0),Q(0))); out[(i,j)]=(w[0]+t[0],w[1]+t[1])
        a.append(out)
    Rr=[Q(0)]*(N+1); Sr=[Q(0)]*(N+1)
    for m in range(N+1):
        for n in range(N+1-m):
            p=q=Q(0)
            for key,val in a[m].items():
                if key in a[n]:
                    t=mul(cj(val),a[n][key]); p+=key[0]*t[0]; q+=key[0]*t[1]
            den=Q(1,factorial(m)*factorial(n))/n2
            e=(n-m)%4
            if e==0: Rr[m+n]+=p*den
            elif e==1: Sr[m+n]+=-q*den
            elif e==2: Rr[m+n]+=-p*den
            else: Sr[m+n]+=q*den
    Rr[0]-=Q(0) if False else (c1[0]*c1[0]+3*c1[1]*c1[1])/n2   # subtract <X>_0
    return [str(x) for x in Rr],[str(x) for x in Sr]
one=(Q(1),Q(0)); im=(Q(0),Q(1,1))   # im = sqrt(-3): coherence purely imaginary
for name,c1 in [("real coherence, psi=(d0+d1)/sqrt2",one),("imaginary coherence, psi=(d0+i sqrt3 d1)/2",im)]:
    for wall in (True,False):
        for sign in (1,-1):
            R,S=coeffs(sign,wall,c1)
            print(f"{name:45s} {'WALL ' if wall else 'PLANE'} alpha={sign:+d}/3  R={R}  S={S}")
