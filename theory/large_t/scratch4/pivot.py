"""Finite lower sums for the signed two-site transfer, with integer lookups.
Run from any directory. mp.iv bounds are rounded further onto integer grids.
"""
from bisect import bisect_right
from functools import lru_cache
from mpmath import iv
import sys
iv.dps=35
I=iv.mpf
S=I(6)/7
u_num=int(sys.argv[4]) if len(sys.argv)>4 else 70
U=I(u_num)/100
D=U/8
unit=10**9
zunit=10**5
param=10**5
N=int(sys.argv[3]) if len(sys.argv)>3 else 1024
sig=int(sys.argv[1]) if len(sys.argv)>1 else 12000  # times 1000
li=int(sys.argv[2]) if len(sys.argv)>2 else 5522    # times 10000
lam=I(li)/10000
def down(x): return int((x*unit).a)-1
def up(x): return int((x*unit).b)+1
cs=2**(-S/2)*iv.gamma((1-S)/2)/iv.sqrt(iv.pi)
mu=I(2693851)/1000000
walk=mu*cs*lam*(1000/I(sig))**S
assert walk<1
# Monotone Gaussian convolution d_s. The positive Kummer polynomial and
# Poisson tail give an upper enclosure through z=12. Larger z uses a split
# of |v| at z/2 and the Gaussian with doubled variance.
coef=[I(1)]
for j in range(180):coef.append(coef[-1]*((1-S)/2+j)/((I(1)/2+j)*(j+1)))
@lru_cache(None)
def dupper(iz):
 z=I(iz)/zunit;t=z*z/2
 if iz>12*zunit:return min((z*(1-r))**(-S)/cs+2**((1-S)/2)*iv.exp(-(z*r)**2/4) for r in (I(1)/2,I(1)/3,I(1)/5,I(1)/10))
 p=coef[-1]
 for c in reversed(coef[:-1]):p=p*t+c
 return iv.exp(-t)*(p+2*t**181/iv.factorial(181))
# Monotone lower envelope of 1-f on all half-lines.
zs=list(range(0,12*zunit+1,400)); j=zs[-1]
while j<10**13:
 j=j*11//10;zs.append(j)
g=[]
for i,j in enumerate(zs):
 v=I(zs[min(i+1,len(zs)-1)])/zunit
 sub=(1-lam)*iv.exp(-v*v/2-D*v) if i+1<len(zs) else 0
 g.append(max(0,down(1-(dupper(j)-sub)/lam)))
for j in range(len(g)-2,-1,-1):g[j]=min(g[j],g[j+1])
def lookup(z):return g[bisect_right(zs,z)-1]
# cap f<=1 needs c(b)-loss*exp(-b*b/2-D*b)<=lambda. A finer
# grid here costs little. The shifted moment is monotone, so stop at d<=lambda.
clip=0
for j in range(0,4*zunit,100):
 v=I(j+100)/zunit
 u=dupper(j)-lam
 if u<0:break
 clip=max(clip,up(u*iv.exp(v*v/2+D*v)))
else:raise ArithmeticError('cap tail')
need=max(clip,up(1-lam))+2
assert I(need)/unit<S/(2-S)
scale=7*U**(1-S)/(N*cs*iv.sqrt(2*iv.pi))
mass=[down(scale*iv.exp(-(U*(I(i)/N)**7)**2/2)) for i in range(1,N+1)]
assert min(mass)>0
@lru_cache(None)
def shifts(k):
 # floor(zunit*(k/param/(sig/1000))**2/u_i) exactly
 return [zunit*k*k*1000**2*100*N**7//(param**2*sig**2*u_num*i**7) for i in range(1,N+1)]
@lru_cache(None)
def cancellation(k):return max(0,down(2*(1-max(I('.5'),(I(k)/param)**S))))
def good(k,K,a,A):
 v=cancellation(K); total=0
 for w,t in zip(mass,shifts(k)):
  second=0 if A is None else lookup(max(0,t-A))
  total+=w*max(v,lookup(t+a)+second)
 return total//unit
# Adaptive partition is purely a proof shortcut. k>=1 is included in the
# terminal k-cell ending at 1, since its cancellation bound is zero.
accepted=[]
def check(k,K,a,A,depth=0):
 val=good(k,K,a,A)
 if val>=need:accepted.append(val);return
 if depth>40:raise ArithmeticError((k,K,a,A,val,need))
 if A is None:
  if a==0:mid=zunit
  else:mid=2*a
  check(k,K,a,mid,depth+1);check(k,K,mid,None,depth+1);return
 if (K-k)*5>(A-a) and K-k>=2 or A-a<2:
  mid=(k+K)//2
  if mid==k:raise ArithmeticError((k,a,val,need))
  check(k,mid,a,A,depth+1);check(mid,K,a,A,depth+1)
 else:
  mid=(a+A)//2;check(k,K,a,mid,depth+1);check(k,K,mid,A,depth+1)
check(0,param,0,None)
print('sigma,lambda,N',sig/1000,li/10000,N,'U',u_num/100,'c_s',cs,'mu*a',walk,'needed loss <=',need/unit,'certified loss >=',min(accepted)/unit,'rectangles',len(accepted))
