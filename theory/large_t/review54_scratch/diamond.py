"""Sharp denominator for the specified frequency weight at R=10."""
from fractions import Fraction as Q
from math import factorial
# Archimedean rational brackets from Machin's identity and alternating series.
def atan(x):
    p=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(12))
    return p,p+x**25/25
a,b=atan(Q(1,5)); c,d=atan(Q(1,239))
pl,pu=16*a-4*d,16*b-4*c
def sine(x):
    return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(10))
bounds={}
for n in range(11,22):
    t=Q(n-11,11); x=t*pl
    l=sine(x); u=l+x**21/factorial(21)
    # |sin(tx)-sin(ty)| <= t|x-y|
    l=max(Q(0),l-t*(pu-pl));u+=t*(pu-pl)
    bounds[n]=((11*l/(n*pu))**2,(11*u/(n*pl))**2)
l,u=bounds[16]
assert l>max(v[1] for n,v in bounds.items() if n!=16)
assert l>1/(2*pl)**2
assert Q('1.04923002') < 1/(1-l) <= 1/(1-u) < Q('1.04923004')
print('R=10 maximum attained at rotated coordinates (16,0), sharp factor in (1.04923002,1.04923004)')
