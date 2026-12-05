"""Uniform positive lower endpoints, exact rationals with downward decimal display."""
from fractions import Fraction as F
from math import factorial
w=F(2309,1000)
for T,a in [(F(47,10),F(17,4)),(F(6),F(111,25))]:
 lo=F(0);winner=0
 for d in range(40,401):
  if d+1<=T*T:continue
  c=1-w*w*T*T/(d+2)-T*T/(d+1-T*T)
  v=2*(a**d/factorial(d))**2*max(0,c)**2
  if v>lo:lo=v;winner=d;coeff=c
 n=0
 while F(1,10**n)>lo:n+=1
 print("a,T,d,coefficient,downward decade",a,T,winner,coeff,n)
