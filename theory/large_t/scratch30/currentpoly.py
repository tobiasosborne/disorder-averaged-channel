"""Finite exact current trial space, with integer polynomial Krylov columns."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import factorial,prod
import json
@lru_cache(maxsize=60000)
def wt(m):return prod(factorial(k) for _,k in m)
def act(B):
 a=defaultdict(int)
 for ((x,y),m),v in B.items():
  for i,j in [(1,0),(-1,0),(0,1),(0,-1)]:
   a[(x+i,y+j),m]-=1000*v
   a[(x+i,y+j),tuple(((u+i,z+j),k) for (u,z),k in m)]+=1000*v
  if x or y:
   for site,s in [((x,y),2309),((0,0),-2309)]:
    md=dict(m);k=md.get(site,0)
    md[site]=k+1;a[(x,y),tuple(sorted(md.items()))]+=s*v
    if k:
     if k==1:del md[site]
     else:md[site]=k-1
     a[(x,y),tuple(sorted(md.items()))]+=k*s*v
 return {k:v for k,v in a.items() if v}
def dot(a,b):
 if len(a)>len(b):a,b=b,a
 return sum(v*b[k]*wt(k[1]) for k,v in a.items() if k in b)
def solve(mat,rhs):
 a=[list(row)+[r] for row,r in zip(mat,rhs)];n=len(a)
 for k in range(n):
  assert a[k][k]>0
  a[k]=[v/a[k][k] for v in a[k]]
  for j in range(n):
   if j!=k:a[j]=[v-a[j][k]*z for v,z in zip(a[j],a[k])]
 return [r[-1] for r in a]
@lru_cache(maxsize=1)
def forms():
 src={((1,0),()):1,((-1,0),()):-1};a=src
 old={((x,y),tuple((tuple(p),k) for p,k in m)):v for ((x,y),m),v in json.loads(Path("current_witness.json").read_text())}
 b=[old];lb=[act(old)];sc=[10**14]
 for i in range(1,7):
  a=act(a)
  if i%2:b.append(a);sc.append(1000**i)
  else:lb.append(a)
 n=len(b);a1=[F(dot(src,v),1000*z) for v,z in zip(lb,sc)]
 def gram(bb,k):return [[F(dot(x,y),k*k*sc[i]*sc[j]) for j,y in enumerate(bb)] for i,x in enumerate(bb)]
 M=gram(lb,1000);G=gram(b,1)
 from moment import gram as oldgram
 assert (a1[0],M[0][0],G[0][0])==oldgram()
 out=[]
 for m in map(F,("1/16","1/4","1/2","1","2","3","4","5","6","8","10","12","16","25","36","49","64","81")):
  coeff=solve([[m*x+12*y for x,y in zip(row,r)] for row,r in zip(M,G)],[m*z for z in a1])
  def quad(mat):return sum(u*v*z for u,row in zip(coeff,mat) for v,z in zip(coeff,row))
  # Quantize the two nonnegative costs upwards to reduce the size of the per-cell fractions.
  a=2-2*sum(u*v for u,v in zip(coeff,a1))+quad(M);b0=12*quad(G)
  assert a>=0 and b0>=0
  out.append((F((a*10**12).__ceil__(),10**12),F((b0*10**12).__ceil__(),10**12)))
 return out
if __name__=="__main__":
 for r in forms():print(*r)
