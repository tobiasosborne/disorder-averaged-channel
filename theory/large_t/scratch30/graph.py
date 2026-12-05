"""Diagnostic Galerkin graph, with reflected Gaussian configurations."""
import numpy as np
from bisect import bisect
from functools import lru_cache
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
import math,sys
def pack(x,y): return (x+32)*64+y+32
def unpack(p): return (p//64-32,p%64-32)
def trans(p,a,b):
 x,y=unpack(p)
 return pack(a*x,b*y)
@lru_cache(maxsize=60000)
def mirrored(l,a,b):
 return tuple(sorted(trans(q,a,b) for q in l))
def canon(p,l):
 x,y=unpack(p);px=abs(x);py=abs(y)
 lamps=min(mirrored(l,a,b) for a in (-1,1) if a*x==px for b in (-1,1) if b*y==py)
 return pack(px,py),lamps
def neighbors(key):
 p,l=key
 for delta in [-64,64,-1,1]:
  yield canon(p+delta,l),-1
 m=l.count(p);i=bisect(l,p)
 yield canon(p,l[:i]+(p,)+l[i:]),2.309*math.sqrt(m+1)
 if m:yield canon(p,l[:i-1]+l[i:]),2.309*math.sqrt(m)
def build(d):
 keys=[(pack(0,0),())];idx={keys[0]:0};start=0
 rows=[];cols=[];vals=[]
 for dep in range(d+1):
  end=len(keys)
  for i in range(start,end):
   p,l=keys[i]
   x,y=unpack(p);sign=1 if (x+y+len(l))%2 else -1
   for k,v in neighbors(keys[i]):
    j=idx.get(k)
    if j is None:
     j=idx[k]=len(keys);keys.append(k)
    rows.append(j);cols.append(i);vals.append(sign*v)
  start=end
 orbit=np.array([len({(trans(p,a,b),mirrored(l,a,b)) for a in (-1,1) for b in (-1,1)}) for p,l in keys])
 mat=coo_matrix((np.array(vals)*np.sqrt(orbit[cols]/orbit[rows]),(rows,cols)),shape=(len(keys),start)).tocsr()
 x=np.array([unpack(p)[0] for p,l in keys])
 print("graph",d,start,len(keys),flush=True)
 return mat[:start],mat[start:],x[:start],x[start:]
if __name__=="__main__":
 build(int(sys.argv[1]))
