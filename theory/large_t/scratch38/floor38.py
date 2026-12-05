"""Coherent test of the launch Gaussian. Rational walk counts and directed decimal integrals."""
from math import comb,factorial
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
import sys
d=11
w=Q(2309,1000)
def walks(N):
    root=[comb(n,n//2)**2 if n%2==0 else 0 for n in range(N+1)]
    land=[comb(n,(n+d)//2)**2 if n>=d and (n-d)%2==0 else 0 for n in range(N+1)]
    B=[0]*(N+1);L=[0]*(N+1)
    for n in range(N+1):
        B[n]=(root[n] if n else 0)-sum(B[i]*root[n-i] for i in range(1,n))
        L[n]=land[n]-sum(L[i]*root[n-i] for i in range(n))
    out={};col=L
    for k in range((N-d)//2+1):
        for n,c in enumerate(col):
            if c:out[n,k]=c
        col=[sum(B[i]*col[n-i] for i in range(2,n+1,2)) for n in range(N+1)]
    assert all(sum(out.get((n,k),0) for k in range(n+1))==v for n,v in enumerate(land))
    return out
def exponent(n,k,pos):
    q=n-k
    h=Q((q-d+1)*(q-d+2)+2*(d-1),q*(q+1)) if pos else Q(1,q)
    return w*w*(1+h)/2
def diagnostic(T,lam,N):
    from scipy.integrate import quad
    import math
    v=0
    for (n,k),num in walks(120).items():
        q=n-k;pos=(n-d)%4==0
        if n>N:
            if not pos:v-=num*T**k/factorial(k)/lam**q
            continue
        c=float(exponent(n,k,pos))
        mass=quad(lambda u:(T-u)**k*u**(q-1)*math.exp(-lam*u-c*u*u),0,T,epsabs=1e-80,epsrel=1e-9)[0]
        v+=(1 if pos else -1)*num/(factorial(k)*factorial(q-1))*mass
    return v, 2*math.log10(v)-lam**2/(float(w)**2*math.log(10)) if v>0 else None
if __name__=='__main__' and sys.argv[1]=='scan':
    for z in [4.6,6]:
        for lam in [5,7,9,11,13,15,17,19,21,24,28,32,36]:
            print(z,lam,diagnostic(z,float(lam),35))

S=10**64
def expbounds(x):
    """Integer enclosure at scale S for exp of a nonpositive rational."""
    with localcontext() as ctx:
        ctx.prec=80
        v=D(x.numerator)/D(x.denominator)
        l=v.next_minus().exp().next_minus();u=v.next_plus().exp().next_plus()
        return int((l*S).next_minus().to_integral_value(rounding=ROUND_FLOOR)),int((u*S).next_plus().to_integral_value(rounding=ROUND_CEILING))
def floorcurve(a,b,lam,g=512,N=35):
    assert a.denominator==1 and a>=1 and b>=a and b<=9
    A=int(a);coeff=[Q(0)]*((N-d)//2+1);tail=Q(0)
    count=walks(150)
    for (n,k),num in count.items():
        pos=(n-d)%4==0;q=n-k
        if n>N:
            if not pos:tail+=Q(num,factorial(k))*b**k/lam**q
            continue
        c=exponent(n,k,pos);L=A*g
        bands=[expbounds(-lam*Q(i,g)-c*Q(i*i,g*g)) for i in range(L+1)]
        if pos:
            factors=[i**(q-1)*max(0,bands[i+1][0]) for i in range(L)]
        else:
            factors=[(i+1)**(q-1)*bands[i][1] for i in range(L)]
            # Incomplete integer Gamma tail after A; discard the quadratic damping.
            su=sum((lam*a)**s/factorial(s) for s in range(q))
            tail+=Q(num,factorial(k))*b**k*Q(expbounds(-lam*a)[1],S)*su/lam**q
        for j in range(k+1):
            h=k-j
            isum=sum(f*(L-i-int(pos))**h for i,f in enumerate(factors))
            val=Q(num*comb(k,j)*isum,factorial(q-1)*factorial(k)*S*g**(q+h))
            coeff[j]+=val if pos else -val
    tail+=(4*b)**151/factorial(151)/(1-4*b/152)
    # Evaluate coefficient lower polynomial by interval arithmetic on u=t-a.
    low=None
    for i in range(256):
        x=(b-a)*i/256;y=(b-a)*(i+1)/256
        v=sum(z*(x if z>=0 else y)**j for j,z in enumerate(coeff))-tail
        low=v if low is None else min(low,v)
    print("scaled lower trial", int(low*10**21),flush=True)
    assert low>0
    # Probability in the four disjoint target sites.
    prob=4*low**2*Q(max(0,expbounds(-lam*lam/(w*w))[0]),S)
    assert prob>0
    dec=0
    while Q(1,10**dec)>prob:dec+=1
    print('floor',a,b,lam,g,N,'amplitude units 1e-21',int(low*10**21),'probability >= 10^-',dec,flush=True)
if __name__=='__main__' and sys.argv[1]=='check':
    floorcurve(*map(Q,sys.argv[2:5]),*map(int,sys.argv[5:]))
