from math import isqrt,factorial
from fractions import Fraction as F
for k in (32,42):
 den=10**14;r=isqrt(2*k*den**2)
 lo=2*(4+F(2309,1000)*F(r,den));hi=2*(4+F(2309,1000)*F(r+1,den))
 def test(t,c):return 2*441*(t*c)**k<=F(1,100)*factorial(k)
 q=0
 while test(F(q+1,1000),hi):q+=1
 assert not test(F(q+1,1000),lo)
 print("degree",k-2,"last thousandth passing moment-majorant width",q,"/ 1000")
