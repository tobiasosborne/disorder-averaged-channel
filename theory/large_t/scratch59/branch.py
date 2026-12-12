"""Rigorous upper quadrature of the four branches. All operations are integer/rational."""
from fractions import Fraction as Q
from itertools import product
from math import prod,isqrt
from functools import lru_cache

tails=[100,93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8,0]
p=[j-k for j,k in zip(tails,tails[1:])]
assert sum(p)==100 and min(p)>0 and p[-1]==8
H=len(p)-1
S=10**7
a=149*S//1000
# fixed normalized units, b=23/40, lambda=1/5; the same bound works at scale 1.005
u=[((23**2-j*j)*S)//1600 for j in range(4,24)]+[0]
assert len(u)==H+1 and u[-2]==0
def transfer(x,n):
    return a*x//(n*a+x)
# exp(-x/(.08*S)), precomputed on a downward mesh in x using (1+y/2^20)^(-2^20)
@lru_cache(None)
def exponential(i):
    # i= floor(x/100). y=i/8000. ceil with integer reciprocals then squaring
    W=10**15
    den=8000*2**20
    z=(W*den+den+i-1)//(den+i)
    for it in range(20): z=(z*z+W-1)//W
    return (S*z+W-1)//W
@lru_cache(None)
def branch(active):
    # active of the 3 outer sites. Inactive ones can still be high.
    # Average the first neighbour with its original low probabilities; then square.
    # Accumulate over all three outer neighbours. Their probabilities sum to 1.
    n=0
    for tup in product(range(H+1),repeat=3):
        m=1+tup.count(H)
        extra=sum(transfer(u[j],4) for j,on in zip(tup,active) if on)
        val=sum(p[j]*exponential(transfer(u[j]+extra,m)//100) for j in range(H))
        n+=prod(p[j] for j in tup)*val**2
    return Q(n,100**5*S**2)
def upper_root(x):
    return Q(isqrt(S**2*x.numerator//x.denominator)+1,S)
D={}
for l,r in product(range(2),repeat=2):
    v=Q(0)
    for z in product(range(2),repeat=5):
        h=sum(z)
        ok=(z[0]+z[1]+z[2]==0, z[1]+z[3]+l==0, z[2]+z[4]+r==0)
        v+=Q(8**h*92**(5-h),100**5)*branch(tuple(sorted(ok)))
    D[l,r]=upper_root(v)
    print('branch',l,r,'<=',D[l,r])
total=sum(Q(8,100)**sum(hh)*prod(D[hh[j-1],hh[(j+1)%4]] for j in range(4) if not hh[j]) for hh in product(range(2),repeat=4))
print('four-branch upper',total, 'ceiling in units 1e-7',int(total*S)+1)
assert total<Q(2614,10**5)
