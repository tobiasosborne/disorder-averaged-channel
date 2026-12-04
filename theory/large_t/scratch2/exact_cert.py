"""Exact rational checks behind the spatial truncation at sigma/J=21."""
from fractions import Fraction as F
from math import factorial
from pathlib import Path
import sympy as sy
here=Path(__file__).parent
rows=[tuple(map(int,l.split())) for l in (here/'blocks.dat').read_text().splitlines()]
a=F(3275,10000)
# e^(-y^6/2) is bounded by its even Taylor polynomial on [0,2].
# After 2, the exponent grows at least at slope 96.
I=sum(F((-1)**j*2**(5*j+1),factorial(j)*(6*j+1)) for j in range(129))+F(1,10**12)
C=3*F(797885,10**6)*I
assert C < F(24927,10000)
assert (F(2693851,10**6)*C)**3 < F(174,10)**2
assert F(131378,10**6)**3>F(1,21**2)
assert F(24927,10000)*F(131378,10**6)<a
def chi(t):
    M=[sy.zeros(4,4) for n in range(18)]
    powers={i:t**i for i in range(-18,19)}
    for n,x,y,d,c in rows:
        for i,k in enumerate([x,-y,-x,y]):
            M[n][i,(d+i)%4]+=a**n*c*powers[k]
    v=(sy.eye(4)-M[17]).inv()*sum((m*sy.ones(4,1) for m in M[:17]),sy.zeros(4,1))
    assert min(v)>0
    return 1+a*(sy.Matrix([[t,1,1/t,1]])*v)[0]
assert chi(F(1))<17 and chi(F(143,100))<205
for L in [128,160,192,224]:
    # rho<0.4, C_h<1.23, E-tail <4e-17 at K=9 on both boxes combined
    b2=(18*F(123,100))**2*F(131378,10**6)*2*4*205*F(100,143)**L*(8*L+4)*F(24927,10000)*17
    print(L,'sqrt rational plus 6e-17',float(b2)**.5+6e-17)
