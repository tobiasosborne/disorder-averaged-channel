"""Independent certificate. Uses no REPORT42 modules, data, or proposed leaves.
Dimensionless resonance and slope breakpoints are compactified by t=y/(1+y).
Run with OPENBLAS_NUM_THREADS=1 python3 -B independent.py [11110|11135].
"""
import sys
from fractions import Fraction
from functools import lru_cache
from math import factorial
import numpy as np
from mpmath import iv

iv.dps = 35
V = iv.mpf
ratio = int(sys.argv[1]) if len(sys.argv)>1 else 11135
assert ratio in (11110,11135)
w = V(ratio)/1000
lam = V(355084 if ratio==11135 else 354854)/10**6
mu = V('2.662343' if ratio==11135 else '2.6586513')
assert Fraction(105432502045487,39656386815908) < Fraction(26586513,10**7)
s = V(11)/12
h = 1/w
c = 2**(-s/2) * iv.gamma(V(1)/24)/iv.sqrt(iv.pi)
M = 1/iv.sqrt(2*iv.pi)
U = V(11)/100
P = 12*M*U**(1-s)/c
D = 2*P*U/(13*(1-lam))
delta = V(1)/20000
q = V(999975)/10**6
nu = mu*iv.exp(delta)*lam*c*h**s
log_pref = (iv.ln(4*M*(4*h+1)/lam) + 2*iv.ln(mu) + delta + 4/delta
            -iv.ln(1-iv.exp(-delta/2))-iv.ln(1-q))
assert nu < q and log_pref < 80027 and s > (2-s)*(1-lam)
print("tilted product",nu,"log main prefactor",log_pref,flush=True)

# The upper radial moment through radius 12 uses the positive Kummer series.
# Beyond 12 the even-binomial estimate of z-threshold applies.
@lru_cache(None)
def kummer_coeff(j):
    if j == 0:
        return V(1)
    return kummer_coeff(j-1)*((1-s)/2+j-1)/((V(1)/2+j-1)*j)

degree=192
coefs = [kummer_coeff(j) for j in range(degree+1)]
even=[V(1)]
for j in range(1,8):
    even.append(even[-1]*(s+2*j-2)*(s+2*j-1)/(2*j))

RAD=10**6
def radial(z):
    x=V(z)/RAD
    if z<=12*RAD:
        t=x*x/2
        a=V(2)/factorial(degree+1)
        for coeff in reversed(coefs):
            a=a*t+coeff
        return iv.exp(-t)*a
    t=1/(x*x)
    a=V(2027025)*25/9
    for coeff in reversed(even):
        a=a*t+coeff
    return x**(-s)*a/c+2**((1-s)/2)*iv.exp(-4*x*x/25)

LOSS=10**7
def below(x):
    return int(x.a)-1
def above(x):
    return int(x.b)+1

# Separate maxima for the cap and minima for the radial tail.
# This partition differs from the original in both regimes.
grid=list(range(0,12*RAD+1,250))
while grid[-1]<10**15:
    grid.append(grid[-1]+grid[-1]//125)
def weight_lookup():
    data=[]
    target=above(LOSS*(1-lam))
    for j,left in enumerate(grid):
        last=j+1==len(grid)
        right=V(grid[j+1] if not last else left)/RAD
        upper=radial(left)
        e=iv.exp(-right**2/2-D*right) if not last else V(0)
        data.append(max(0,below(LOSS*(1-(upper-(1-lam)*e)/lam))))
        if upper.b>=lam.a:
            assert not last
            target=max(target,above(LOSS*(upper.b-lam.a)/e))
    return np.minimum.accumulate(np.array(data,dtype=np.int64)[::-1])[::-1],target

deficit, target=weight_lookup()
radii=np.array(grid,dtype=np.int64)
print("required loss at scale",LOSS,target,flush=True)

N=32768
MASS=10**11
weights=np.array([below((MASS*P/N)*iv.exp(-(U*(V(j)/N)**12)**2/2))
                  for j in range(1,N+1)],dtype=np.int64)
assert min(weights)>0 and 2*LOSS*sum(map(int,weights))<2**63
# The compactified breakpoint is specified on a dyadic mesh.
RES=2**24
CLIP=10**15
@lru_cache(240)
def reciprocal_cells(k):
    # floor of RAD*(hk/RES)^2 / (U*(j/N)^12)
    num=RAD*(1000*k)**2*100*N**12
    den=(ratio*RES)**2*11
    floor=np.array([min(CLIP,num//(den*j**12)) for j in range(1,N+1)],dtype=np.int64)
    ceil=np.r_[CLIP,np.minimum(CLIP,floor[:-1]+1)]
    return floor,ceil

def reciprocal_value(k,t,round_up):
    if t==0:
        return CLIP
    num=RAD*(1000*k)**2*100*(RES-t)**12
    den=(ratio*RES)**2*11*t**12
    return min(CLIP,(num+den-1)//den if round_up else num//den)

@lru_cache(1200)
def slope_max(left,right):
    # rho-free omega at x=j/N is min((x/y)^11,y/x) with its peak one.
    yn=left
    yd=RES-left
    zn=right
    zd=RES-right
    return np.array([min(LOSS,
            LOSS*(j*yd)**11//(N*yn)**11+1 if yn else LOSS,
            LOSS*N*zn//((j-1)*zd)+1 if j>1 and zd else LOSS)
            for j in range(1,N+1)],dtype=np.int64)

@lru_cache(None)
def coupling(k):
    a=(V(k)/RES)**s
    # Integrated loss using the universal upper bound on the slope integral.
    small=(1-a)*(2*V(int(weights.sum()))/MASS-P*iv.exp(-s))
    return min(LOSS,above(LOSS*a)),below(LOSS*small)

def interval_loss(k,K,t,T):
    power,small=coupling(K)
    if small>=target:
        return small
    lo,hi=reciprocal_cells(k)
    alo=reciprocal_value(k,T,False)
    ahi=reciprocal_value(k,t,True)
    sum_arg=lo+alo
    diff_arg=np.maximum(0,np.maximum(lo-ahi,alo-hi))
    g1=deficit[radii.searchsorted(sum_arg,side='right')-1]
    g2=deficit[radii.searchsorted(diff_arg,side='right')-1]
    # Minimize over how the total multiplier deficit is distributed.
    def integrate(H):
        d1=np.minimum(H,LOSS)
        d2=np.maximum(0,H-LOSS)
        cell=g1+g2+(d1*(LOSS-g1)+d2*(LOSS-g2))//LOSS
        return int(weights @ cell)//MASS
    H=min(LOSS,2*(LOSS-power))
    baseline=integrate(H)
    if baseline>=target or K==RES:
        return baseline
    def slopes(left,right,depth):
        extra=2*LOSS-np.maximum(2*power,power+slope_max(left,right))
        bound=integrate(np.maximum(H,extra))
        if bound>=target or depth==7:
            return bound
        mid=(left+right)//2
        first=slopes(left,mid,depth+1)
        if first<target:
            return baseline
        return min(first,slopes(mid,right,depth+1))
    return max(baseline,slopes(0,RES,0))

stack=[(0,RES,0,RES)]
leaves=0
worst=2*LOSS
while stack:
    k,K,t,T=stack.pop()
    lower=interval_loss(k,K,t,T)
    if lower>=target:
        leaves+=1
        worst=min(worst,lower)
        continue
    if K-k>=T-t:
        mid=(K+k)//2
        assert k<mid<K,(k,K,t,T,lower)
        stack.extend([(k,mid,t,T),(mid,K,t,T)])
    else:
        mid=(T+t)//2
        assert t<mid<T,(k,K,t,T,lower)
        stack.extend([(k,K,t,mid),(k,K,mid,T)])
print("w",ratio,"/1000; required <=",target,"attained >=",worst,
      "at scale",LOSS,"independent rectangles",leaves,flush=True)
