"""Exact rational endpoints derived from the forward Hermite certificate."""
from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt, ceil, floor, hypot
from pathlib import Path
import csv
import sys
S=2**48
SC=10**9
P=Path(__file__).parent
GRID=[(i,0) for i in [1,2,4,8,16]]+[(i,i) for i in [1,2,4,8,16]]
NEW=[
(654812071405,1405620890971),(604790253706,1814193224320),
(599582692342,1967752802075),(534242511654,2397832777687),
(573211285579,2362108308037),(580929625278,2372752816117)]
PAIRS=[('1','12'),('1.45216313','6'),('1.20533761','7'),('1.09711576','8'),
       ('1.04318122','9'),('1.01586169','10'),('1.00343005','11'),
       ('1.00086053','11.5'),('1.00027030','11.75')]
def lines():
    data=[tuple(map(Q,l.split())) for l in
          (P.parent/'scratch30/currentpoly.out').read_text().splitlines()]
    data += [(Q(a,10**12),Q(b,10**12)) for a,b in NEW]
    return [(Q(A)*a,Q(B)*b/12) for A,B in PAIRS for a,b in data]+[(Q(2),Q(0))]
def moment(z):
    return min(a*z*z+b for a,b in lines())
def csqrt(n):
    r=isqrt(n)
    return r+int(r*r!=n)

# Nested half-angle intervals for cos(pi/16), then exact Chebyshev.
D=10**130
lo=hi=Q(0)
for _ in range(3):
    a,b=(1+lo)/2,(1+hi)/2
    lo=Q(isqrt(floor(a*D*D)),D)
    hi=Q(isqrt(floor(b*D*D))+1,D)
def mul(iv,jv):
    pts=[a*b for a in iv for b in jv]
    return min(pts),max(pts)
COS=[(Q(1),Q(1)),(lo,hi)]
for _ in range(2,17):
    a,b=mul(COS[1],COS[-1])
    c,d=COS[-2]
    COS.append((2*a-d,2*b-c))
COS[8]=(Q(0),Q(0)); COS[16]=(Q(-1),Q(-1))
def cos(q):
    i=q%32
    return COS[min(i,32-i)]

def read(name):
    p=defaultdict(dict); B={}; Dct={}; last=-1
    for line in open(name):
        if not line.endswith("\n"):
            continue
        a=line.split()
        if a[0]=='GRAPH':
            n,_,mx,s,c,k,d,steps=map(int,a[1:]); assert s==S and c==2**30
        if a[0]=='P':
            s,x,y,l,u=map(int,a[1:])
            p[s][x,y]=(Q(l,SC),Q(u,SC))
        if a[0]=='B':
            B[int(a[1])]=list(map(int,a[2:]))
        if a[0]=='D':
            i,s,f=map(int,a[1:])
            Dct[i]=(s,f)
        if a[0]=='U':
            last=int(a[1])
    E={0:Q(0)}
    h=Q(1,k)
    for i in range(last):
        s,f=Dct[i]
        e=(isqrt(8*n)+1)*d*(d+1)/(2*S*h)+Q(2*s,2**30*S)+(4+5*(isqrt(mx)+1))*Q(f,S)
        E[i+1]=E[i]+h*(e+Q(csqrt(sum(b*b for b in B[i])),S))
    return k, {Q(i,k):(p[i],E[i]) for i in range(last+1)}

def report(times,trial,writer):
    for z in times:
        m=moment(z)
        mass,e=trial.get(z,({},Q(1)))
        # Signed trial expectations computed unnormalized. For a normalized exact
        # wave, the difference to the normalized trial is bounded by the TV E.
        Nlo=sum(x[0] for x in mass.values()); Nhi=sum(x[1] for x in mass.values())
        def norm(iv):
            if Nlo<=0:
                return Q(-1),Q(1)
            vals=[a/b for a in iv for b in (Nlo,Nhi)]
            return min(vals),max(vals)
        def bound(tag,lo,hi):
            l=floor(lo*10**5); u=ceil(hi*10**5)
            writer.writerow([str(z),tag,l,u,u-l])
        for i,j in GRID:
            lo=max(Q(-1),1-(2-cos(i)[0]-cos(j)[0])*m)
            hi=Q(1)
            if mass:
                terms=[mul(mul(cos(i*x),cos(j*y)),p) for (x,y),p in mass.items()]
                l,u=norm((sum(k[0] for k in terms),sum(k[1] for k in terms)))
                lo,hi=max(lo,l-2*e),min(hi,u+2*e)
            bound(f'{i}:{j}',lo,hi)
        rlo=max(Q("7e-16"),1-m*2)
        rhi=Q(1)
        if mass:
            l,u=norm(mass.get((0,0),(Q(0),Q(0))))
            rlo,rhi=max(rlo,l-e),min(rhi,u+e)
        # Uniform square retention from the strongest conveniently tabulated horizon.
        square=1-Q('0.009961368')
        clo=max(rlo*rlo,square*square/441)
        for a in [4,8,16,24,32,48,64,96,128]:
            weights=sum(max(Q(0), 1-Q(x*x+y*y,a))**2 for x in range(-isqrt(a),isqrt(a)+1)
                        for y in range(-isqrt(a),isqrt(a)+1))
            clo=max(clo,max(Q(0),1-2*m/a)**2/weights)
        chi=max(r*r+(1-r)**2/4 for r in (rlo,rhi))
        if mass:
            L=U=Q(0)
            for (x,y),p in mass.items():
                a,b=norm(p)
                n=(1 if x==0 else 2)*(1 if y==0 else 2)
                L+=max(0,a)**2/n
                U+=min(1,b)**2/n
            clo,chi=max(clo,L-2*e),min(chi,U+2*e)
        bound('ret',rlo,rhi)
        bound('C',clo,chi)

if __name__=='__main__':
    _,trial=read(sys.argv[1])
    w=csv.writer(sys.stdout); w.writerow(['z','q_in_pi_over_16','low_1e5','high_1e5','width_1e5'])
    ts=list(map(Q,['0','.25','.5','.625','.75','.875','1','1.25','1.5','1.75','2','2.125','2.5','3','3.5','4','4.5','4.7']))
    report(ts,trial,w)
    for z in map(Q,['.25','.5','1','2','3','4','4.7','6','10']):
        print(str(z),float(moment(z)),*[f'{(2*e/float(moment(z)))**.5:.7g}' for e in (.01,.1)],file=sys.stderr)
