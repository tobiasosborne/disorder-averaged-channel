"""Outward integer lower sums for the complex projected pivot. All coordinates fixed point.
Derived from scratch42/pivot42.py (outward integer verifier).
Usage in run.sh. Lower covers 0 to .25 and upper covers .25 to infinity.
"""
import sys,time
import numpy as np
from functools import lru_cache
from mpmath import iv
from fractions import Fraction
from gaussian import gamma_small
start=time.monotonic()
sig,li,ui,m,N=map(int,sys.argv[1:6])
iv.dps=35
I=iv.mpf
unit=10**9
zu=10**5
par=10**6
radial_step = int(sys.argv[8]) if len(sys.argv)>8 else 100
assert radial_step in (25, 100)
cap_step = radial_step // 2
def down(x):return int((x*unit).a)-1
def up(x):return int((x*unit).b)+1
s=1-1/I(m)
U=I(ui)/100
D=2*U/(m+1)
lam=I(li)/10**6
cs=2**(-s/2)*gamma_small(Fraction(1, 2*m))/iv.sqrt(iv.pi)
M=1/iv.sqrt(2*iv.pi)
if len(sys.argv)>7:
 assert sys.argv[7]=="mean"
 D*=M*m*U**(1-s)/(cs*(1-lam))
q=I(sys.argv[6] if len(sys.argv)>6 else '2.693851')*cs*(1000/I(sig))**s*lam
assert q<1 and 1-lam<s/(2-s)
coef=[I(1)]
for j in range(180):coef.append(coef[-1]*((1-s)/2+j)/((I(1)/2+j)*(j+1)))
# Even binomial coefficients times the centered Gaussian even moments.
central=[I(1)]
for j in range(7):
 central.append(central[-1]*(s+2*j)*(s+2*j+1)/(2*j+2))
@lru_cache(1024)
def dup(z):
 x=I(z)/zu
 if z>12*zu:
  # On |v| <= 4x/5 the even binomial remainder from order 16 is geometric;
  # use 15!! for the sixteenth moment and the doubled variance on the tail.
  inv=1/(x*x)
  p=I(2027025)*25/9
  for c in reversed(central):p=p*inv+c
  return x**(-s)*p/cs+2**((1-s)/2)*iv.exp(-4*x*x/25)
 t=x*x/2;p=coef[-1]
 for a in reversed(coef[:-1]):p=p*t+a
 return iv.exp(-t)*(p+2*t**181/iv.factorial(181))
zs=list(range(0,12*zu+1,radial_step))
while zs[-1]<10**17:zs.append(zs[-1]*101//100)
g=[]
for i,x in enumerate(zs):
 v=I(zs[min(i+1,len(zs)-1)])/zu
 off=(1-lam)*iv.exp(-v*v/2-D*v) if i+1<len(zs) else 0
 g.append(max(0,down(1-(dup(x)-off)/lam)))
for j in reversed(range(len(g)-1)):g[j]=min(g[j],g[j+1])
assert 0<=min(g)<=max(g)<=unit
grid=np.array(zs,dtype=np.int64);gv=np.array(g,dtype=np.int64)
def lookup(x):return gv[np.searchsorted(grid,x,side="right")-1]
need=up(1-lam)
for j in range(0,4*zu,cap_step):
 x=dup(j)-lam
 if x.b<0:break
 b=I(j+cap_step)/zu
 need=max(need,up(x*iv.exp(b*b/2+D*b)))
else:raise ArithmeticError("cap")
mass0=M*U**(1-s)*m/cs
assert mass0<I(need)/unit
N0=N
N=next(j for j in range(N0,2*N0) if ui*j**m>=55*N0**m)
assert ui*N**m<70*N0**m
weights=[down(mass0/N0*iv.exp(-(U*(I(i)/N0)**m)**2/2)) for i in range(1,N+1)]
assert min(weights)>0
weights=np.array(weights,dtype=np.int64)
assert int(sum(map(int,weights)))*2*unit<2**63
utop=np.array([(unit*ui*i**m+100*N0**m-1)//(100*N0**m) for i in range(1,N+1)],dtype=np.int64)
budget=down(D*(1-lam))
cap=10**15
@lru_cache(1024)
def H(K):return max(0,down(2*(1-max(I('.5'),((I(K)/par)**(s/2)).b))))
@lru_cache(1024)
def small(K):
 return down((1-(I(K)/par)**(s/2))*(2*I(int(sum(weights[:N0])))/unit-mass0*iv.exp(-s)))
# x_i=zu*(k*h)^2/u_i. Use both rounded endpoints for differences.
@lru_cache(1024)
def xt(k):
 a=zu*(k*1000)**2*100*N0**m
 b=par**2*sig**2*ui
 return np.array([min(cap,a//(b*i**m)) for i in range(1,N+1)],dtype=np.int64)
# Parameter Y indexes resonance quantile. See shift in good().
# A common scale k^2 may be lowered first in BOTH arguments of g.
@lru_cache(1024)
def powerK(K):return up((I(K)/par)**(s/2))
@lru_cache(1024)
def slope(y,Y):
 # y=quantile of |B|u=1 on scale N
 return np.array([min(unit, unit*i**(m-1)//y**(m-1)+1 if y else unit,
             unit*Y//(i-1)+1 if i>1 and Y is not None else unit) for i in range(1,N+1)],dtype=np.int64)
def good(k,K,y,Y):
 if small(K)>=need:return small(K)
 if K-k>250000:return 0
 xx=xt(k);h=H(K)
 # extended lookup for y above N and for finer partition uses rational quantiles
 def shift(n):
  return zu*(k*1000)**2*100*(N0*yscale)**m//(par**2*sig**2*ui*n**m)
 lo=0 if Y is None else min(cap,shift(Y))
 hi=cap if y==0 else min(cap,shift(y)+1)
 tops=np.r_[cap,np.minimum(cap,xx[:-1]+1)]
 dist=np.maximum(0,np.maximum(xx-hi,lo-tops))
 a=lookup(xx+lo);b=lookup(dist)
 def loss(hh):
  val=a+b+(hh*(unit-a)+np.maximum(0,hh-unit)*(a-b))//unit
  # Greedily take lower mass at small u first. First test the core alone.
  core=int(weights[:N0]@val[:N0])//unit
  if core>=need:return core
  if int(weights@val)//unit<need:return core
  pay=val*weights//unit
  if int(np.sum(pay))<need:return core
  j=int(np.searchsorted(np.cumsum(pay),need))
  if int(utop[:j+1]@pay[:j+1])<=budget*unit:return int(np.sum(pay[:j+1]))
  return core
 base=loss(h)
 if base>=need or K==par or k>=250000 or K-k>80000:return base
 power=powerK(K)
 def byslope(y,Y):
  ms=slope(y,Y)
  # y<=1: if both positive use radius triangle, otherwise subadditivity
  # y>1: both positive gives <= 2K/(y-K)^(2-s) <= y^(s-1)
  kp=(power*power+unit-1)//unit
  ysmall=np.arange(1,N+1)<=Y if Y is not None else np.ones(N,dtype=bool)
  both=np.where(ysmall, np.minimum(2*power,2*(kp+ms)),ms)
  value=loss(np.maximum(h,2*unit-np.maximum(both,kp+ms)))
  if value>=need or Y is not None and Y-y<=max(1,N//1024):return value
  mid=max(N,2*y) if Y is None else (y+Y)//2
  if mid>8*N:return value
  a=byslope(y,mid)
  return min(a,byslope(mid,Y)) if a>=need else base
 return max(base,byslope(0,None))
leaves=0;worst=10**15;extension=0
yscale=128
def check(k,K,y,Y,depth=0):
 global leaves,worst
 c=good(k,K,y,Y)
 if c>=need:
  leaves+=1;worst=min(worst,c)
  if leaves%2000==0:print("progress",leaves,k,K,y,Y,flush=True)
  return
 if depth>58:raise ArithmeticError((k,K,y,Y,c,need))
 if Y is None and y>=2*N*yscale:
  mid=(k+K)//2
  if mid==k:raise ArithmeticError(("infinity",k,K,y,c,need))
  check(k,mid,y,Y,depth+1);check(mid,K,y,Y,depth+1)
 elif Y is None:
  mid=max(N*yscale,2*y)
  check(k,K,y,mid,depth+1);check(k,K,mid,None,depth+1)
 elif (K-k)*N*yscale>(Y-y)*par and K-k>=2 or Y-y<2:
  mid=(k+K)//2
  if mid==k:raise ArithmeticError((k,K,y,Y,c,need))
  check(k,mid,y,Y,depth+1);check(mid,K,y,Y,depth+1)
 else:
  mid=(y+Y)//2
  check(k,K,y,mid,depth+1);check(k,K,mid,Y,depth+1)
assert sys.argv[9] in ("upper","lower","both")
for lo,hi in ([(500000,par),(250000,500000)] if sys.argv[9]!="lower" else [])+([(0,250000)] if sys.argv[9]!="upper" else []):
 check(lo,hi,0,None)
 print("covered",lo,hi,"leaves",leaves,"lower",worst,"required",need,flush=True)
print('parameters',sig,li,ui,m,N,'unit',unit,'required_upper',need,'loss_lower',worst,'leaves',leaves,'q_upper',up(q),'radial_step',radial_step,'seconds',round(time.monotonic()-start,2))
