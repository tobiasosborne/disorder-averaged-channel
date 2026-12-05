"""Finite-frequency current trial. Float selection, exact integer Gram norm check.
First run fit; "check" needs only the JSON. One common witness per disorder.
"""
from collections import defaultdict
from functools import lru_cache
from math import factorial,prod,sqrt
from pathlib import Path
from fractions import Fraction as F
import sys,json,time
start=time.monotonic();w=F(sys.argv[1]);p,q=w.numerator,w.denominator
O=(0,0);deltas=((1,0),(-1,0),(0,1),(0,-1));scale=10**14
file=Path(__file__).with_name(f'current_{p}_{q}.json')
@lru_cache(None)
def wt(m):return prod(factorial(k) for _,k in m)
def act(row):
 (x,y),m=row;out=defaultdict(int)
 for a,b in deltas:
  out[(x+a,y+b),m]-=q
  out[(x+a,y+b),tuple(((i+a,j+b),k) for (i,j),k in m)]+=q
 if x or y:
  for site,sign in [((x,y),1),(O,-1)]:
   md=dict(m);k=md.get(site,0)
   for dif,fac in ((1,1),(-1,k)):
    if fac:
     md[site]=k+dif;mon=tuple(sorted((pos,k) for pos,k in md.items() if k))
     out[(x,y),mon]+=sign*p*fac
 return {r:c for r,c in out.items() if c}
source={((1,0),()):1,((-1,0),()):-1}
def certify(rows):
 res={r:q*scale*c for r,c in source.items()};b2=0
 for row,val in rows:
  b2+=wt(row[1])*val**2
  for r,c in act(row).items():res[r]=res.get(r,0)-val*c
 a2=F(sum(c*c*wt(r[1]) for r,c in res.items()),(q*scale)**2)
 b2=F(b2,scale**2)
 print(str(w),'norms upper (millionths)',(a2*10**6).__ceil__(),(b2*10**6).__ceil__())
 for T in (6,7,8,9,10,11,12,16):
  out=2*(T*T*a2+12*b2)/121
  print(T,min(10**6,(10**6*out).__ceil__()),end=' ')
 print('seconds',round(time.monotonic()-start,2),flush=True)
def load(f):
 return [((tuple(pos),tuple((tuple(p),k) for p,k in m)),c) for (pos,m),c in json.loads(f.read_text())]
if 'check' in sys.argv:certify(load(file));sys.exit()
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsmr
T=12
cols={};res=source;seen=set()
levels=20 if w==F('2.309') else 1
for step in range(levels):
 if levels==1:proposals=[r for r,c in load(file.with_name('current_2309_1000.json'))]
 else:
  grad=defaultdict(float)
  for row,c in res.items():
   for rr,v in act(row).items():
    if rr not in cols:grad[rr]+=c*v
  proposals=sorted(grad,key=lambda r:-abs(grad[r])*sqrt(wt(r[1])/(1+sum(k for _,k in r[1]))))[:200]
 for r in proposals:cols[r]=act(r)
 idx={r:i for i,r in enumerate(source)};rows=list(cols);ri=[];ci=[];dat=[]
 for j,row in enumerate(rows):
  weight=wt(row[1])
  for r,c in cols[row].items():
   i=idx.setdefault(r,len(idx));ri.append(i);ci.append(j);dat.append(c/q*sqrt(wt(r[1])/weight))
 n=len(idx)
 A=coo_matrix((dat,(ri,ci)),shape=(n,len(rows))).tocsr()
 rhs=np.zeros(n);rhs[0]=1;rhs[1]=-1
 x=lsmr(A,rhs,damp=sqrt(12)/T,atol=1.e-9,btol=1.e-9,maxiter=300)[0]
 y=rhs-A@x;res={r:y[i]/sqrt(wt(r[1])) for r,i in idx.items() if abs(y[i])>1.e-10}
 coefficients=[int(round(scale*t/sqrt(wt(r[1])))) for r,t in zip(rows,x)]
out=list(zip(rows,coefficients));file.write_text(json.dumps(out,separators=(',',':'))+'\n');certify(out)
