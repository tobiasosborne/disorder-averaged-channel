"""Small independent rational checks: clean lower obstruction; floor ceiling."""
from fractions import Fraction as F
from math import factorial
from time import monotonic
start=monotonic()
for t in ('4','4.2','4.24','4.25','4.3','4.4','4.44','4.45','4.5','5','6','8','9'):
 z=F(t);ret=F(0);err=F(0)
 for n in range(11):
  term=z**n/factorial(n);cs=term
  for k in range(1,90):
   term*=-z*z/(k*(k+n));cs+=term
  b=abs(term)*z*z/(90*(90+n))
  ret+=(1+(n!=0))*(abs(cs)+b)**2
 print('clean escape at',t,'lower units 1e-8',int((1-ret**2)*10**8))
for w in ('2.309','4','6','8','10'):
 a=F(1);b=F(2)+F(w)**2
 for j in range(2,12):a,b=b,(2+F(w)**2)*b-a
 print(w,'floor method upper times 1e28', (10**28/(1+a+b)).__ceil__())
print('seconds',round(monotonic()-start,2))
