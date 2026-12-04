"""Finite exact moments and square-polynomial witness for the two spectral tails."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial,prod
from time import monotonic
start=monotonic()
w=F(2309,1000);e=F(346,100)
state={((0,0),()):1};moment=[]
for n in range(7):
 moment.append(F(sum(c*c*prod(factorial(k) for _,k in m) for (x,m),c in state.items()),w.numerator**(2*n)))
 if n==6:break
 nxt=defaultdict(int)
 for ((x,y),m),c in state.items():
  for dest in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:nxt[dest,m]-=c*w.denominator
  p=(x,y);md=dict(m);k=md.get(p,0)
  for delta,b in [(1,1),(-1,k)]:
   if not b:continue
   md[p]=k+delta;mon=tuple(sorted((p,k) for p,k in md.items() if k))
   nxt[p,mon]+=w.numerator*b*c
 state=dict(nxt)
# Fixed degree-three witness in x=E^2. The odd powers of H never enter.
from math import comb
a=F(27,20);b=e*e
c=[F(comb(3,j))*(-a)**(3-j)/(b-a)**3 for j in range(4)]
val=sum(ci*cj*moment[i+j] for i,ci in enumerate(c) for j,cj in enumerate(c))
assert b>a
print("two-tail mass upper times 1e8",(val*10**8).__ceil__(),"seconds",round(monotonic()-start,3))
