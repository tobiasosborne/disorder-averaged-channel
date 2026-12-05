"""Finite exact witnesses against positive Laplace and Stieltjes representations."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
lines=(Path(__file__).parent/'taylor34.out').read_text().splitlines()
c=[Q(s.split()[1]) for s in lines];c=[v/c[0] for v in c]
def test(m,p):
    return sum(a*b*m[i+j] for i,a in enumerate(p) for j,b in enumerate(p))
lap=[(-1)**k*factorial(k)*v for k,v in enumerate(c)]
u=test(lap,[Q(6,29),-Q(19,20),1])
st=[(-1)**k*v for k,v in enumerate(c)]
v=st[2]-st[1]**2
assert u<-Q(179,10**6) and v<-Q(136,1000)
print('Laplace quadratic square',u,'Stieltjes variance',v)
