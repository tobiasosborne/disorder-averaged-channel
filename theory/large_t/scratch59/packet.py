"""Finite two-dimensional test: coefficients of unnormalized reflection-even launch.
The launch lives on two rows in the gauge of the brief. Integer arithmetic.
"""
from collections import defaultdict
from math import factorial
from fractions import Fraction as Q
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    x,y=a
    z,w=b
    return (x*z-y*w,x*w+y*z-y*w)
def phase(q):
    return [(1,0),(0,1),(-1,-1)][q%3]
def conj(a):
    x,y=a
    return (x-y,-y)
row0=[(k,0) for k in (43,21,-17,-37,-19,9,19,11,-1)]
row1=[(19,13),(-1,10),(5,-11),(-17,-11),(-3,-6),(-6,9),(11,7),(6,2),(3,-5)]
init={(x,y):row[abs(x)] for y,row in enumerate((row0,row1)) for x in range(-8,9)}
norm2=sum(mul(z,conj(z))[0] for z in init.values())
def powers(N,r):
    data=[init]
    for _ in range(N):
        line=defaultdict(lambda:(0,0))
        for (x,y),z in data[-1].items():
            for i,j in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
                if abs(i)<=r and 0<=j<=2*r:
                    line[i,j]=add(line[i,j],mul(z,phase(x*(j-y))))
        data.append(dict(line))
    return data
def coeffs(N,r):
    a=powers(N,r)
    out=[Q(0)]*(N+1)
    for k in range(N+1):
        for m in range(k//2+1):
            n=k-m
            v=(0,0)
            for (x,y),val in a[m].items():
                if x:
                    p=mul(conj(val),a[n].get((x,y),(0,0)))
                    v=add(v,(x*p[0],x*p[1]))
            # real part of i^(n-m) v. At odd degree divide by sqrt(3).
            term=[2*v[0]-v[1],-v[1],v[1]-2*v[0],v[1]][(n-m)%4]
            out[k]+=Q(term, factorial(n)*factorial(m)*norm2*(2 if n==m else 1))
    return out

from math import comb,isqrt,lcm
def lower(a,scale):
    # integer coefficients of q(x) proportional to p(scale*x)
    n=len(a)-1
    v=[b*scale**k/comb(n,k) for k,b in enumerate(a)]
    D=lcm(*(b.denominator for b in v))
    v=[int(b*D) for b in v]
    t=[sum(comb(j,k)*v[k] for k in range(j+1)) for j in range(n+1)]
    def test(b,depth):
        if min(b)>=0:return 1
        assert depth>0
        left=[];right=[]
        for i in range(n+1):
            left.append(b[0]<<(n-i))
            right.append(b[-1]<<(n-i))
            b=[x+y for x,y in zip(b,b[1:])]
        return test(left,depth-1)+test(right[::-1],depth-1)
    return test(t,15)
def check(N,r):
    a=coeffs(N,r)
    assert a[:4]==[0,0,Q(10329,19972),Q(1629,4993)]
    d=10**50
    z=isqrt(3*d*d)
    b=[c*(Q(z+(c<0),d) if k%2 else 1) for k,c in enumerate(a)]
    t=Q(16,5)
    tail=Q(2*8**N,factorial(N+1))*t**(N-1)/(1-8*t/(N+2))
    assert tail<Q(1,10**6)
    b[2]-=tail
    b[3]-=Q(4,75)
    for h,c in [(t,Q(1,25)),(Q(2),Q(1,3))]:
        print("radius",r,"end",h,"quadratic floor",c,"Bernstein leaves",lower([b[2]-c]+b[3:],h))
    x=sum(c*2**k for k,c in enumerate(b))
    print("radius",r,"lower at 2 in millionths",int(10**6*x),flush=True)
    assert x>Q(27,20)
if __name__=="__main__":
    assert norm2==9986
    for radius in (26,57):
        check(96,radius)
