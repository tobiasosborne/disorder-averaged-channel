"""Directed rational endpoints for the two quadratures. Positive rational powers
are enclosed by integer roots. Exponentials use integer repeated squaring.
"""
from fractions import Fraction as Q
from math import factorial,isqrt
from functools import lru_cache
ceil=lambda x:-(-x.numerator//x.denominator)
floor=lambda x:x.numerator//x.denominator
W=10**80
T=10**33
def round_lo(x):
    return Q(floor(T*x),T)
def round_hi(x):
    return Q(ceil(T*x),T)
def root(x,p=1,q=2):
    assert isinstance(x,(int,Q)) and x>=0
    a=Q(x)**p*T**q
    a=floor(a)
    if q==2:
        n=isqrt(a)
    elif a==0:
        n=0
    else:
        n=1<<((a.bit_length()+q-1)//q)
        while True:
            d=((q-1)*n+a//n**(q-1))//q
            if d>=n:break
            n=d
    assert n**q<=a<(n+1)**q
    return Q(n,T),Q(n+1,T)
def atan_inv(n):
    v=sum(Q((-1)**j,n**(2*j+1)*(2*j+1)) for j in range(34))
    return v,v+Q(1,69*n**69)
a,b=atan_inv(5)
c,d=atan_inv(239)
pi0,pi1=round_lo(16*a-4*d),round_hi(16*b-4*c)
def expminus(x,upper):
    assert x>=0
    if x>=100:
        assert 27**100>10**140
        return Q(1,10**40) if upper else Q(0)
    k=2**112
    if upper:
        u=ceil(W*k/(k+Q(x)))
        for j in range(112): u=(u*u+W-1)//W
    else:
        u=W-ceil(W*Q(x)/k)
        for j in range(112):u=u*u//W
    return Q(u,W)
def gamma_bounds():
    z=Q(1,26)
    val=sum(Q((-48)**j,factorial(j))/(z+j) for j in range(257))
    err=Q(48**257,factorial(257))/(z+257)
    r0,r1=root(48,1,26)
    assert val>err
    return round_lo(r0*(val-err)),round_hi(r1*(val+expminus(48,True)/48))
g0,g1=gamma_bounds()
c0=round_lo(root(Q(1,2),6,13)[0]*g0/root(pi1)[1])
c1=round_hi(root(Q(1,2),6,13)[1]*g1/root(pi0)[0])
m0,m1=root(1/(2*pi1))[0],root(1/(2*pi0))[1]
s=Q(12,13)
lam=Q(333664,10**6)
U=Q(11,100)
mass0=round_lo(m0*13*root(U,1,13)[0]/c1)
mass1=round_hi(m1*13*root(U,1,13)[1]/c0)
D0=round_lo(mass0*2*U/(14*(1-lam)))
D1=round_hi(mass1*2*U/(14*(1-lam)))
assert 1-lam<s/(2-s)
end=Q(2683139,10**6)*c1*lam*root(Q(10**6,11249903),12,13)[1]
assert end<Q(999999945852,10**12)
zu=10**5
central=[Q(1)]
for j in range(7):
    central.append(central[-1]*(s+2*j)*(s+2*j+1)/(2*j+2))
@lru_cache(1024)
def dup(z):
    x=Q(z,zu)
    if z>12*zu:
        p=Q(2027025)*25/9
        for c in reversed(central):p=p/(x*x)+c
        return round_hi(root(1/x,12,13)[1]*p/c0+root(2,1,26)[1]*expminus(4*x*x/25,True))
    # Nested Horner upper bound using exact successive coefficient ratios
    w=W
    t=x*x/2
    h,l=t.numerator,t.denominator
    for j in range(179,-1,-1):
        den=l*13*(1+2*j)*(j+1)
        w=W+(h*(1+26*j)*w+den-1)//den
    w+=ceil(2*W*t**181/factorial(181))
    return round_hi(expminus(t,True)*Q(w,W))
def ebmin(z):
    x=Q(z,zu)
    return expminus(x*x/2+D1*x,False)
