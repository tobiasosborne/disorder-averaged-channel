"""20-state walk bound. All claimed inequalities here are integer/rational."""
from fractions import Fraction as F
from collections import defaultdict
from math import log
from mpmath import iv
iv.dps=35
I=iv.mpf;s=I(6)/7;h=1/I(21);cs=2**(-s/2)*iv.gamma((1-s)/2)/iv.sqrt(iv.pi);r=I('11.9')/21;L=1-(1-I('.5483'))*r**(2-2*s);weight=cs*h**s*L
print('weight',weight,'response overhead',1/L)
a=F(int((weight*10**6).b)+1,10**6);over=F(int((1/L*10**6).b)+1,10**6)
dx=[1,0,-1,0]
def nexts(d,t):
 for turn in (0,-1,1):
  u=turn+t if turn*t>0 else turn
  if abs(u)<3:yield (d+turn)%4,u
# Count exterior half-spaces, then apply union bound. n>110 uses NB tail.
paths={(d,0,dx[d]):1 for d in range(4)}; sums=[F(0)]*12
for n in range(1,111):
 hist=defaultdict(int)
 for (d,t,x),c in paths.items():hist[x]+=c
 for j in range(1,12):sums[j]+=a**n*sum(c for x,c in hist.items() if x>=j)
 if n<110:
  pp=defaultdict(int)
  for (d,t,x),c in paths.items():
   for e,u in nexts(d,t):pp[e,u,x+dx[e]]+=c
  paths=pp
D=[4*v+F(4,3)*(3*a)**111/(1-3*a) for v in sums]
# In plateau expectations the spectral bands add. Use all-energy path bound
# on [-1.8,1.8]. Beyond it improve with the uniform tilted tail criterion.
def fi(x):return I(x.numerator)/x.denominator
K=I(8); rho=1/iv.sqrt(2*iv.pi); gam=(s/2)**(s/2)*(1-s/2)**(1-s/2); st=I(3)/4; bandq=4*h**st/I('.78')
r0=2*(I(1)-bandq/2)/(bandq); rr=1/(r0+iv.sqrt(r0**2-1)); B=iv.sqrt((1-bandq/2)**2-(bandq/2)**2)
def tail(j):return 4*rr**j/(B*(1-rr))
G=(st/2)**(st/2)*(1-st/2)**(1-st/2)
for j in range(1,12):
 esc=2*rho*(I('1.8')*gam*fi(over*D[j])+(K-I('1.8'))*G*tail(j))+2*iv.exp(-(K-4*h)**2/2)
 print('d',j,'D',float(D[j]),'P upper',float(esc.b)+1.e-12)
 if j==11:assert esc<I('.003')
# positive vector check for a tilted 20 by 20 matrix; unweighted walk counts
# are relaxed only by forgetting polygons longer than four.
for tb in [F(22,10),F(225,100),F(226,100),F(227,100),F(23,10)]:
 v={(d,t):F(1) for d in range(4) for t in range(-2,3)}
 for i in range(35):
  v={k:1+sum(a*tb**dx[e]*v[e,u] for e,u in nexts(*k)) for k in v}
 quot=max(sum(a*tb**dx[e]*v[e,u] for e,u in nexts(*k))/v[k] for k in v)
 print('tilt',float(tb),'sup Mv/v upper',-(-quot*10**7//1)/10**7,'admissible',quot<1)
