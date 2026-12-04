"""Exact Gaussian column moments through order 14. Laurent constant terms
integrate the transverse momentum exactly. Jacobi/Hermite coefficients use
integers in energy units J/den; time bounds are rounded with interval exp.
"""
from collections import defaultdict
from math import comb,factorial
from mpmath import iv
iv.dps=35;I=iv.mpf;d=11;nmax=14

def moments(num,den):
 state={(0,()):1};mu=[]
 for n in range(nmax+1):
  mu.append({x:c for (x,m),c in state.items() if not m})
  if n==nmax:break
  new=defaultdict(int)
  for (x,m),c in state.items():
   if len(m)<=nmax-n-1:
    for y in (x-1,x+1):new[y,m]-=c*den
   if len(m)<nmax-n-1:new[x,tuple(sorted((*m,x)))]+=num*c
   k=m.count(x)
   if k:
    mm=list(m);mm.remove(x);new[x,tuple(mm)]+=num*k*c
  state=new
 center=[]
 for n in range(nmax+1):
  v=defaultdict(int)
  for j in range(n+1):
   diff=n-j
   for r in range(diff+1):
    a=comb(n,j)*den**diff*comb(diff,r)
    for x,c in mu[j].items():v[x+2*r-diff]+=a*c
  center.append({i:x for i,x in v.items() if x})
 power=[{0:1}]+[{} for _ in range(nmax)]
 for _ in range(d+1):
  nxt=[defaultdict(int) for _ in power]
  for n in range(nmax+1):
   for j in range(n+1):
    for i,c in center[j].items():
     for m,b in power[n-j].items():nxt[n][i+m]+=b*c
  power=nxt
 return [p.get(0,0) for p in power]
for num,den in [(21,1),(12,1),(6,1),(4,1),(2309,1000)]:
 co=moments(num,den);best=0;arg=None;by_degree={}
 for i in range(1,241):
  z=I(i)/100;mu=I(1);env=1-iv.exp(z*z/(d+1))
  for n in range(2,nmax+1,2):
   mu+=(-1)**(n//2)*I(co[n])*factorial(d)/factorial(n+d)*(z/den)**n
   if n%4==2 and mu+env>0:
    D=(mu+env)*z**d/factorial(d);p=2*D*D/(I(441)**(I(1)/3)+1)**3
    candidate=float(p.a)*.999999999
    if candidate>by_degree.get(n,(0,0))[0]:by_degree[n]=(candidate,i)
    if candidate>best:best=candidate;arg=(i,n)
 print('by degree (bound, hundredths of Jt)',sorted(by_degree.items()))
 print(num/den,'Jt hundredths, cosine degree',arg,'plateau lower',best,flush=True)
