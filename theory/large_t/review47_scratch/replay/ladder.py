"""Exact kernel residual for rational cardinal interpolation, and finite-difference bounds."""
from fractions import Fraction as F
from math import prod,comb
for m in (1,2,4,8):
    nodes=[F(5,4)**j for j in range(1-m,m+1)]
    s=F(11,10)
    def t(s,a):return (s-a)/(s+a)
    def B(s):return prod(t(s,a) for a in nodes)
    card=[2*a/(s+a)*prod(t(s,b)/t(a,b) for b in nodes if b!=a) for a in nodes]
    for x in (0,F(7,8),F(2),nodes[0],nodes[-1]):
        err=s/(s+x)-sum(w*a/(a+x) for w,a in zip(card,nodes))
        assert err==B(s)*(1-x*B(x)/(s+x))
for k in (3,7,15):
    for lam in (F(1,20),F(1,3),F(1),F(8)):
        diff=sum((-1)**j*comb(k,j)*lam**2/(lam**2+(1+F(j,2*k))**2) for j in range(k+1))/2**(k-1)
        assert abs(diff)<=F(4,2**k)
print("20 rational interpolation identities and 12 exact finite-difference inequalities passed")
