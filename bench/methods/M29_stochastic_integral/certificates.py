"""Directed analytic enclosures. Probability near one is printed as an exact decimal."""
import math,csv,time
from flint import arb,ctx
ctx.prec=256
times=[.25,.5,1,2,4,8,16,32,64,128,256]
def down(x):
    return int(x.lower().floor().unique_fmpz())
def up(x):
    return int(x.upper().ceil().unique_fmpz())
def grid(x,lower):
    s=10**14
    k=(down if lower else up)(x*s)
    k=min(s,max(0,k))
    return f'{k//s}.{k%s:014d}'
def exponent(x):
    # x is a certified lower bound on log(probability). Return 10^(-k) <= probability.
    return max(1,up(-x/arb(10).log()))
def analytic(W,r,t):
    t=arb(t);B=4+arb(W)/2;d=r+1
    # Search deterministic candidate imaginary energies. The maximum of proved lower bounds is valid.
    best=None
    for g in range(5,1+max(1200,int(float(t)*32))):
        gamma=arb(g)
        if gamma<=B:continue
        # Integral on a truncated Gamma(d) waiting-time law
        term=arb(1);poisson=term
        for j in range(1,d):term*=gamma*t/j;poisson+=term
        frac=2-4*t/gamma-(-gamma*t).exp()*poisson-(1-B/gamma)**(-(d+1))
        if frac<=0:continue
        ell=2*arb.pi()*(gamma**2+arb(W)**2/4)/(W*gamma)*(frac.log()-d*gamma.log())
        k=exponent(ell)
        if best is None or k<best:best=k
    inside=exponent(-8*arb.pi()*t/W)
    hi='0.'+'9'*inside
    # Independent one-coordinate cone bound, optimized via a rational grid of weights.
    for j in range(1,80):
        mu=arb(j)/16
        cap=4*(4*t*mu.sinh()-2*(r+1)*mu).exp()
        if cap<1:
            val=grid(cap,False)
            if arb(val)<arb(hi):hi=val
    return f'1e-{best}',hi,inside
def rare(W,r,time_):
    t=arb(time_);s=sum((2 if j else 1)*(2*t).bessel_j(j)**2 for j in range(r+1))
    p=s*s;a=min(p,1-p).sqrt()
    eps=a/(4*t)
    L=up(2*t*arb(1).sinh()+(32*t/a).log())+1
    mass=min(arb(1),2*eps/W)
    k=exponent(2*(a/2).log()+(2*L+1)**2*mass.log())
    return k,L
def poisson_tail(b,n):
    if b==0:return arb(0)
    return 1-(-b).exp()*sum(b**j/math.factorial(j) for j in range(n+1))
def short(W,r,time_,n):
    t=arb(time_);b=(W*t)**2/12
    free=1-sum((2 if j else 1)*(2*t).bessel_j(j)**2 for j in range(r+1))**2
    total=(4*t).bessel_i(0)**2
    inside=sum((2 if j else 1)*(2*t).bessel_i(j)**2 for j in range(r+1))**2
    outside=total-inside
    if r:
        # All freely propagated pairs kept; bound the entire influence change in the exterior.
        err=outside*(1-(-b).exp())
        return free,err,0
    M=48
    integral=arb(0)
    for j in range(n+1):
        for k in range(M+1):
            integral+=(-b)**k*b**j*math.factorial(k+j)*(j+1)/(math.factorial(k)*math.factorial(k+2*j+2))
    # centre includes all free paths and exact two-hop cumulants through n bridge pairs.
    p=free+8*t*t*(integral-arb(1)/2)
    numeric=4*t*t*(b/4).exp()*b**(M+1)/math.factorial(M+1)
    higher=(outside-4*t*t)*(1-(-b).exp())
    err=higher+4*t*t*poisson_tail(b/4,n)+numeric
    return p,err,numeric
def global_pairs(W,t,r,tol):
    t=arb(t);b=(W*t)**2/12;Z=(4*t).bessel_i(0)**2
    pin=sum((2 if k else 1)*(2*t).bessel_i(k)**2 for k in range(r+1))**2
    # Outside needs high precision for tiny times/r>0; zero within radius here is harmless with upper().
    z=min(pin.upper(),(Z-pin).upper())
    target=arb(tol)
    def enough(n):
        k=arb(n+1)
        if z<target:return True
        if k<=b:return False
        return z.log()-b+k*(1+(b/k).log())<target.log()
    lo=-1;hi=1
    while not enough(hi):hi=2*hi+1
    while hi-lo>1:
        m=(lo+hi)//2
        if enough(m):hi=m
        else:lo=m
    return hi
def main():
    with open('data/cert.csv','w') as f,open('data/tail.csv','w') as h:
        wr=csv.writer(f);wt=csv.writer(h)
        wr.writerow(['variant','dist','W','R','t','P','lo','hi','note','wall'])
        wt.writerow(['W','R','t','pairs_1e-2','pairs_1e-3'])
        for W in [1,2,4,8,16]:
            for t in times:
                for r in [0,3,10]:
                    wt.writerow([W,r,t,global_pairs(W,t,r,'.01'),global_pairs(W,t,r,'.001')])
                    if t in [4,8,16,32,64]:
                        start=time.monotonic();lo,hi,inside=analytic(W,r,t)
                        wr.writerow(['onsite-analyticity','uniform',W,r,t,'',lo,hi,f'inside >= 1e-{inside}; understand endpoints as exact decimals',time.monotonic()-start])
                    if t in [4,64] and W in [4,8,16]:
                        start=time.monotonic();k,L=rare(W,r,t)
                        # Avoid million-digit strings; stronger same-cell rigorous upper endpoint is supplied above.
                        wr.writerow(['rare-clean-block','uniform',W,r,t,'',f'1e-{k}',hi,f'both probabilities >= 1e-{k}; L={L}; hi also uses onsite/cone',time.monotonic()-start])
                    if t<=1 and (W*t)**2<=48:
                        for n in ([0,1,2] if not r else [0]):
                            start=time.monotonic();p,err,_=short(W,r,t,n)
                            wr.writerow([f'free-plus-two-hop-pairs{n}','gaussian',W,r,t,float(p),grid(p-err,True),grid(p+err,False),'Arb 256-bit; encloses infinite lattice and all bridge orders',time.monotonic()-start])
if __name__=='__main__':main()
