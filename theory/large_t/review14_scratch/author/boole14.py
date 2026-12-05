"""Finite cavity moments, tail-majorizing polynomials, energy-length and norm bounds."""
from collections import defaultdict
from functools import lru_cache
from fractions import Fraction as F
from math import factorial,prod,comb
from time import monotonic
from mpmath import iv
from pathlib import Path
import json
start=monotonic();iv.dps=35;I=iv.mpf
rows=json.loads(Path(__file__).with_name('bands14.json').read_text())
def cv(x):return I(x.numerator)/x.denominator
def moments(w,full=False):
 # vector u=h*1_N; sigma units. Reversal of H + parity preserves its mean spectral law.
 raw={((1,0),()):1,((-1,0),()):1,((0,1),()):1,((0,-1),()):1}
 if full:raw={((0,0),()):1}
 mu=[];p,q=w.numerator,w.denominator
 for n in range(10):
  mu.append(F((1 if full else q*q)*sum(c*c*prod(factorial(k) for _,k in m) for (x,m),c in raw.items()),p**(2*n+(0 if full else 2))))
  if n==9:break
  tmp=defaultdict(int)
  for ((x,y),m),c in raw.items():
   for site in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
    if full or site!=(0,0):tmp[site,m]-=q*c
   md=dict(m);site=x,y;k=md.get(site,0)
   for dif,fac in ((1,1),(-1,k)):
    if not fac:continue
    md[site]=k+dif;mon=tuple(sorted((pos,k) for pos,k in md.items() if k))
    tmp[site,mon]+=p*fac*c
  raw=tmp
 return mu
def inverse(A):
 a=[list(r)+[F(j==i) for j in range(len(A))] for i,r in enumerate(A)]
 for i in range(len(a)):
  p=a[i][i];a[i]=[x/p for x in a[i]]
  for j in range(len(a)):
   if j!=i:
    p=a[j][i];a[j]=[x-p*y for x,y in zip(a[j],a[i])]
 return [r[len(a):] for r in a]
def run(w):
 w=F(w);h=cv(1/w);mu=moments(w);invs=[inverse([mu[i:i+d+1] for i in range(d+1)]) for d in range(5)]
 @lru_cache(None)
 def mas(q20):
  x=F(q20,20)**2;best=mu[0]
  for d,mat in enumerate(invs):
   c=[sum(row[j]*x**j for j in range(d+1)) for row in mat]
   if all(sum(comb(j,k)*c[j]*x**(j-k) for j in range(k,d+1))>=0 for k in range(d+1)):
    best=min(best,1/sum(v*x**j for j,v in enumerate(c)))
  return cv(best/2)
 # Energy slices: admissible old rows plus certified scan.
 ext=[(e,m,k) for e,m,k in rows]
 if w==F('2.309'):ext+= [(70,8,'1.925'),(80,8,'2.25')]
 if w>=4:ext+=[(51,6,'1.263'),(60,6,'1.50')]
 if w>=6:ext+=[(42,5,'.956'),(50,5,'1.26')]
 def interval(i,n):
  e=I(i)/20;K=I(i+n)/20;length=I(n)/20
  cand=[(4*h**(1-1/I(m))/I(k),m) for j,m,k in ext if j<=i]
  if not cand:return [I(0)]*3
  q,m=min(cand,key=lambda p:float(p[0].b))
  if q>=1:return [I(0)]*3
  s=1-1/I(m);v=iv.sqrt(1-q);t=(1-v)/(1+v)
  # Green diagonal lower = finite partial return series of full lattice walks
  diag=sum(I(comb(2*j,j))**2*(q/4)**(2*j) for j in range(31))
  full=1/((1-q)*diag)-1
  out=4*t**11/((1-t)*v*diag)
  b0=[(mas(i-j),4*h*h/(I(j)/20)) for j in range(2,min(22,i),2)]
  best=[I(0)]*3
  for ia in range(1,21):
   a=I(ia)/50
   neg=min(v0/(2*e+a-offset) for v0,offset in b0 if 2*e+a>offset)
   good=length-mas(i)/a-neg
   if good<=0:continue
   rho=iv.exp(-(K+a)**2/2)/iv.sqrt(2*iv.pi)
   for l,raw in enumerate((full,out)):
    avg=length*raw/good;p=2/s
    # convex envelope of 1/(1+y^p), tangent from zero at y=(p-1)^(1/p)
    cross=(p-1)**(1/p)
    y=1/(1+avg**p) if avg>=cross else 1-(p-1)/p*avg/cross
    best[l]=max(best[l],2*rho*good*y)
   # Outside norm z bounds the dynamic retained fraction by (1-z)_+^2 times p_E.
   for iz in range(1,20):
    z=I(iz)/20
    best[2]=max(best[2],2*rho*(good-length*out/z**s)*(1-z)**2)
  return best
 # Use a fixed stagger of quarter-width intervals, also trying lengths 0.5 and 1.
 # Exact maximum-weight disjoint-interval choice independently for each observable.
 scores=[[I(0)]*3 for _ in range(145)]
 for i in range(30,140):
  for j in range(3):scores[i+1][j]=max(scores[i+1][j],scores[i][j])
  for n in [2,5,10,20]:
   if i+n>140:continue
   val=interval(i,n)
   for j in range(3):scores[i+n][j]=max(scores[i+n][j],scores[i][j]+val[j])
 return [int((b*10**12).a)-1 for b in scores[140]]
if __name__=='__main__':
 for w in ('2.309','4','6','8','10'):
  print(w,'ret keep uniform, times 1e12',run(w),flush=True)
 print('seconds',round(monotonic()-start,2))
