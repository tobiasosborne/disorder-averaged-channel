"""Integer tests for the two patch formulas and a fixed-budget threshold example."""
from fractions import Fraction
from math import factorial

R=10
for T in (6,7,8):
    for name,prefactor,exponent in (
        ('ft-costs rational majorant',6,lambda L:L+1),
        ('two crossings',8,lambda L:2*L-R+2),
    ):
        def bound(L):
            k=exponent(L)
            return Fraction(prefactor*T**k,factorial(k))
        L=next(L for L in range(R,100) if bound(L)<=Fraction(1,1000))
        assert L==R or bound(L-1)>Fraction(1,1000)
        print(T,name,L,bound(L))

for T in (Fraction(47,10),Fraction(6),Fraction(8)):
    def ring(r):
        k=r+1
        b1=4*5**r*T**(2*k)/factorial(k)**2
        b2=5*(2*T)**(2*k)/factorial(k)**2
        return min(b1,b2) if r else b1
    r=next(r for r in range(150) if ring(r)<=Fraction(1,1024**2))
    w=Fraction(2309,1000)
    d=next(k for k in range(1,2000) if (w*T)**(2*k)/factorial(k)<=Fraction(1,1024**2))
    L=next(L for L in range(R,100) if Fraction(8*T**(2*L-8),factorial(2*L-8))<=Fraction(1,1000))
    K=(8*T.numerator+T.denominator-1)//T.denominator
    print(T,'diamond norm <= 1/1024',r,'sites',1+2*r*(r+1),'total degree cutoff',d,'square',L)
    print('  equal squared tail per ring per rounding',Fraction(1,1024**2*(5*K)**2*(2*L)))
    print('  equal squared tail per site cut per rounding',Fraction(1,1024**2*(5*K)**2*((2*L+1)**2-1)))
