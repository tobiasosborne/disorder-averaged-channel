"""Exact integer Bernstein positivity checks and rational evaluations."""
from pathlib import Path
import json
from fractions import Fraction as F
from math import comb,isqrt
from functools import lru_cache
def up(x):return -(-x.numerator//x.denominator)
def sqrtup(x):
 a=up(x*10**26);return F(isqrt(a)+1,10**13)
class Barrier:
 def __init__(self,path):
  _,a,b,N,d=path.stem.split("_");self.T=F(int(a),int(b));N=self.N=int(N);d=self.d=int(d);a=self.T.numerator;b=self.T.denominator
  raw=json.loads(path.read_text());self.name=path.name;S=self.S=10**11
  if path.name.startswith('dynamic_'):tab,self.lam=raw
  else:tab,self.lam=raw,[0]*N
  self.tab=tab;assert len(self.lam)==N and all(type(x)==int and x>=0 for x in self.lam)
  self.penalty=-tab[0][1];assert self.penalty>=0
  assert len(tab)==N*d+1 and all(len(r)==12 and all(type(v)==int for v in r) for r in tab) and tab[0]==[(S if j==11 else 0)-self.penalty*j*j for j in range(12)]
  self.prefix=[0]
  for k in range(N):
   ddi=[]
   for l in range(d+1):
    i=k*d+l;r=tab[i];p=tab[max(0,i-1)];n=tab[min(i+1,N*d)];dr=[N*b*((d-l)*(z-y)+l*(y-x)) for x,y,z in zip(p,r,n)]
    dr=[v+a*self.lam[k]*j*j for j,v in enumerate(dr)]
    ddi.append((dr,[(1+(j==1))*(a*(r[j]-r[j-1]))**2 for j in range(1,12)]))
   def legal(m):
    for dr,off in ddi:
     L=1;D=dr[0]+m
     if D<=0:return False
     for i,v in enumerate(off):
      L,D=D,(dr[i+1]+m)*D-v*L
      if D<=0:return False
    return True
   hi=1
   while not legal(hi):hi*=2
   lo=0
   while hi-lo>1:
    mid=(hi+lo)//2
    if legal(mid):hi=mid
    else:lo=mid
   assert legal(hi);self.prefix.append(self.prefix[-1]+hi)
 @lru_cache(maxsize=6000)
 def at(self,u):
  assert 0<=u<=self.T
  y=u*self.N/self.T;k=min(int(y),self.N-1);v=y-k
  weights=[comb(self.d,l)*v**l*(1-v)**(self.d-l) for l in range(self.d+1)]
  shift=F(self.prefix[k]+v*(self.prefix[k+1]-self.prefix[k]),self.N*self.T.denominator)
  return tuple((shift+sum(w*r for w,r in zip(weights,col)))/self.S for col in zip(*self.tab[k*self.d:(k+1)*self.d+1]))

@lru_cache(maxsize=1)
def moments():
 from moment import gram
 return gram()
@lru_cache(maxsize=20000)
def moment_cap(m):
 from currentpoly import forms
 a,b,c=moments()
 return min(2*m-m*m*a*a/(m*b+12*c),*(u*m+v for u,v in forms()))
def budget(g,T,duration):
 # Dynamics runs in absolute time T-tau, possibly frozen after the target.
 def mean(s,t):
  m=(s*s+s*t+t*t)/3
  return moment_cap(m)
 h=g.T/g.N
 value=F(g.penalty,g.S)*mean(T,T)
 for k,l in enumerate(g.lam):
  lo=k*h;hi=min((k+1)*h,duration)
  if hi>lo and l:value+=F(l,g.S)*(hi-lo)*mean(T-hi,T-lo)
 return value
