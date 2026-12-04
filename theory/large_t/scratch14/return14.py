"""Sparse polynomial trials for the HS projection bound; write an exact witness.
Numerical selection is dispensable: --check evaluates the frozen witness only.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scratch4'))
sys.dont_write_bytecode=True
from commutator import O,nb,power,images
from collections import defaultdict
from functools import lru_cache
from math import factorial,prod,sqrt
import json
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import lsmr
P,Q=map(int,sys.argv[1:3])
file=Path(__file__).with_name(f'return_{P}_{Q}.json')
scale=10**14
@lru_cache(None)
def rot(i,r):return images(i)[r]
@lru_cache(None)
def orbit(row):
 i,j,m=row;out=defaultdict(int)
 for r in range(8):
  p,q=rot(i,r),rot(j,r);mm=tuple(sorted((rot(v,r),k) for v,k in m));out[p,q,mm]+=1;out[q,p,mm]-=1
 terms=sorted((r,c) for r,c in out.items() if c)
 if not terms:return ()
 c0=terms[0][1];return tuple((r,c//c0) for r,c in terms)
@lru_cache(None)
def weight(m):return prod(factorial(k) for _,k in m)
def act(rows):
 out=defaultdict(float if any(isinstance(c,float) for c in rows.values()) else int)
 for (i,j,m),c in rows.items():
  for v in nb(i):out[v,j,m]-=c*Q
  for v in nb(j):out[i,v,m]+=c*Q
  if i!=j:
   for v,sg in [(i,c),(j,-c)]:
    for r,f in power((i,j,m),v):out[r]+=P*f*sg
 return {r:c for r,c in out.items() if c}
@lru_cache(None)
def column(row):return act(dict(orbit(row)))
def verify(rows):
 res=defaultdict(int);res[O,O,()]=Q*scale
 for row,n in rows:
  for r,c in column(row).items():res[r]-=n*c
 obj=sum(weight(r[2])*c*c for r,c in res.items());den=(Q*scale)**2;return (10**8*obj+den-1)//den
if '--refit' in sys.argv:
 source=Path(__file__).with_name('return_2309_1000.json')
 selected=[(tuple(i),tuple(j),tuple((tuple(p),k) for p,k in m)) for (i,j,m),_ in json.loads(source.read_text())]
 index={(O,O,()):0};ri=[];ci=[];dat=[]
 for j,row in enumerate(selected):
  for r,c in column(row).items():
   if r not in index:index[r]=len(index)
   ri.append(index[r]);ci.append(j);dat.append(c/Q*sqrt(weight(r[2])))
 A=coo_matrix((dat,(ri,ci)),shape=(len(index),len(selected))).tocsr()
 norm=np.asarray(A.power(2).sum(axis=0)).ravel()**.5;rhs=np.zeros(A.shape[0]);rhs[0]=1
 x=lsmr(A.multiply(1/norm).tocsr(),rhs,atol=1.e-10,btol=1.e-10,maxiter=500)[0]/norm
 rows=list(zip(selected,[int(round(t*scale)) for t in x]))
 file.write_text(json.dumps(rows,separators=(',',':'))+'\n')
 print('exact',P,Q,verify(rows));sys.exit()
if '--check' in sys.argv:
 rows=[((tuple(i),tuple(j),tuple((tuple(p),k) for p,k in m)),c) for (i,j,m),c in json.loads(file.read_text())];print('exact witness, terms',len(rows),'return upper in units 1e-8',verify(rows));sys.exit()
selected=[];seen=set();res={(O,O,()):1.0}
for level in range(21):
 grad=act(res);proposals=[];keys=set()
 # All raw entries in a symmetry orbit agree up to sign and roundoff.
 options=sorted(grad,key=lambda r:-abs(grad[r])*sqrt(weight(r[2])/(1+sum(k for _,k in r[2]))))
 for r in options:
  if len(proposals)>=160:break
  i,j,m=r
  if i==j or max(sum(map(abs,i)),sum(map(abs,j)))>6 or sum(k for _,k in m)>14:continue
  o=orbit(r)
  if not o:continue
  key=o[0][0]
  if key in seen or key in keys:continue
  keys.add(key);proposals.append(key)
 if not proposals:break
 selected.extend(proposals);seen.update(keys);index={(O,O,()):0};ri=[];ci=[];dat=[]
 for j,row in enumerate(selected):
  for r,c in column(row).items():
   if r not in index:index[r]=len(index)
   ri.append(index[r]);ci.append(j);dat.append(c/Q*sqrt(weight(r[2])))
 A=coo_matrix((dat,(ri,ci)),shape=(len(index),len(selected))).tocsr();norm=np.asarray(A.power(2).sum(axis=0)).ravel()**.5; rhs=np.zeros(A.shape[0]);rhs[0]=1; x=lsmr(A.multiply(1/norm).tocsr(),rhs,atol=1.e-9,btol=1.e-9,maxiter=300)[0]/norm;y=[int(round(v*scale)) for v in x];rows=list(zip(selected,y));val=verify(rows);print(level,len(selected),val/10**8,flush=True)
 arr=-(A@x);arr[0]+=1.;res={r:float(arr[j])/sqrt(weight(r[2])) for r,j in index.items() if abs(arr[j])>1e-12};file.write_text(json.dumps(rows,separators=(',',':'))+'\n')
