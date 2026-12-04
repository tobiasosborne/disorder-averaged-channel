"""Rigorous Gaussian leading/first-pair center on an enclosed Dirichlet square.
Exact integers propagate Taylor coefficients; Hadamard signs exactly contract the covariance.
"""
from fractions import Fraction
import math,csv,time,sys
import numpy as np
from scipy.linalg import hadamard
from flint import arb,ctx,fmpq
from certificates import grid,poisson_tail
ctx.prec=256
def ball(q):return arb(fmpq(q.numerator,q.denominator))
def run(W,t):
    start=time.monotonic();L=2 if t<=.5 else 3
    n=2*L+1;N=n*n;z=L*n+L
    t=Fraction(t);b=(W*t)**2/12;scale=math.lcm(t.denominator,b.denominator)
    it=int(scale*t);ib=int(scale*b);at,ab=ball(t),ball(b)
    bound=8*at+ab+max(2,3*ab);order=0
    while True:
        order+=1
        if order+2>bound:
            tail=2*bound**(order+1)/math.factorial(order+1)/(1-bound/(order+2))
            if tail<arb('1e-13'):break
    signs=hadamard(1<<(N-1).bit_length())[:,:N].astype(int)
    off=(1-np.eye(N,dtype=int)).reshape((n,)*4)
    def K(v):
        # The similarity i^(sum x - sum y) makes both axes on each leg real and skew.
        w=np.zeros_like(v)
        for ax in range(4):
            left=[slice(None)]*4;right=left.copy()
            left[ax]=slice(None,-1);right[ax]=slice(1,None)
            left,right=tuple(left),tuple(right)
            w[right]+=v[left];w[left]-=v[right]
        return it*w-ib*off*v
    base=np.zeros((n,)*4,dtype=object);origin=(L,)*4;base[origin]=1
    clean=[base]
    for k in range(order):clean.append(K(clean[-1]))
    accum=[0]*(order+1)
    for s in signs:
        C=(s[:,None]-s[None,:]).reshape((n,)*4)
        one=np.zeros_like(base);two=np.zeros_like(base)
        for k in range(order):
            new=K(two)+ib*(off*clean[k]-C*one)
            one=K(one)+scale*C*clean[k]
            two=new;accum[k+1]+=two[origin]
    den=1;s0=arb(0);s2=arb(0)
    for k in range(order+1):
        if k:den*=scale*k
        s0+=arb(fmpq(clean[k][origin],den))
        s2+=arb(fmpq(accum[k],den*len(signs)))
    # Absolute positive hopping return weight removed by either leg leaving the square.
    length=n+1
    oneD=sum((2*at*(arb.pi()*j/length).cos()).exp() for j in range(1,n+1,2))*2/length
    missing=(2*at).bessel_i(0)**4-oneD**4
    inside=(2*at).bessel_i(0)**4
    mass=min(inside,(4*at).bessel_i(0)**2-inside)
    with open(f'data/center_{W}_{float(t):g}.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['dist','W','R','t','n','P','lo','hi','finite_tail','volume','bridge_tail','order','wall'])
        for j,s in enumerate([s0,s0+s2]):
            p=1-s; bridge=mass*poisson_tail(ab,j);error=bridge+missing+tail
            for dist in ['gaussian','uniform']:
                law=0 if dist=='gaussian' else mass*min(2,ab**2/4,ab**2/10+ab**3/24)
                wr.writerow([dist,W,0,float(t),j,float(p),grid(p-error-law,True),grid(p+error+law,False),float(tail),float(missing),float(bridge+law),order,time.monotonic()-start])
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]))
