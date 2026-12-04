"""Finite-volume Gaussian lower bound at fixed times. Search exact LR radii;
use outward interval arithmetic for Gaussian event and output magnitude."""
from mpmath import iv
from fractions import Fraction as F
from math import factorial
from time import monotonic
start=monotonic();iv.dps=34;I=iv.mpf
for tt in ['4','4.25','5','6','7','8','9','16','32']:
 z=F(tt);keep=F(0)
 for n in range(11):
  term=z**n/factorial(n);cs=term
  for k in range(1,151):
   term*=-z*z/(k*(k+n));cs+=term
  b=abs(term)*z*z/(151*(151+n))
  keep+=(1+int(n!=0))*(abs(cs)+b)**2
 norm=iv.sqrt(1-I(keep.numerator**2)/keep.denominator**2)
 for wstr in ['2.309','4','6','8','10']:
  w=I(wstr);time=I(tt);best=None
  for L in range(11,121):
   rem=4*iv.sqrt(2)*time**(L+1)/factorial(L+1)
   margin=norm-rem
   if margin<=0:continue
   cells=(2*L+1)**2
   # trial field threshold selected near optimum for tiny interval probabilities
   used=margin*cells/(cells+2);a=used/(time*w)
   prob=2*a*iv.exp(-a*a/2)/iv.sqrt(2*iv.pi)
   logbound=(cells*iv.log(prob)+2*iv.log(margin-used))/iv.log(10)
   digits=int((-logbound).b)+1
   if best is None or digits<best[0]:best=(digits,L)
  print(tt,wstr,'lower >= 10^(-n), n,L',best,flush=True)
print('seconds',round(monotonic()-start,2))
