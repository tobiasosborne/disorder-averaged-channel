"""Exact Gram entries for a rescaling of the accepted z-finite-time trial."""
from collections import defaultdict
from fractions import Fraction as F
from math import factorial,prod
from pathlib import Path
import json
def gram():
 p,q,S=2309,1000,10**14;Lb=defaultdict(int);norm=0
 def wt(m):return prod(factorial(k) for _,k in m)
 seen=set()
 for ((r,m),c) in json.loads(Path(__file__).with_name("current_witness.json").read_text()):
  x,y=r;m=tuple((tuple(u),n) for u,n in m);key=((x,y),m);assert key not in seen;seen.add(key);norm+=wt(m)*c*c
  for a,b in [(1,0),(-1,0),(0,1),(0,-1)]:
   Lb[(x+a,y+b),m]-=q*c;Lb[(x+a,y+b),tuple(((i+a,j+b),k) for (i,j),k in m)]+=q*c
  for site,sign in [((x,y),1),((0,0),-1)]:
   for delta in (1,-1):
    v=dict(m);k=v.get(site,0)
    if delta<0 and not k:continue
    v[site]=k+delta
    mon=tuple(sorted((pos,z) for pos,z in v.items() if z));Lb[(x,y),mon]+=sign*p*c*(1 if delta==1 else k)
 return F(Lb[(1,0),()]-Lb[(-1,0),()],q*S),F(sum(wt(m)*c*c for (r,m),c in Lb.items()),(q*S)**2),F(norm,S**2)
if __name__=="__main__":print(*gram(),sep="\n")
