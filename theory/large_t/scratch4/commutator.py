"""Finite trial family for the Hilbert-Schmidt distance to stationary operators.
Float coefficients only select a rational trial vector. The reported objective
is re-evaluated by integer arithmetic, with no numerical inversion assumption.
"""
from collections import defaultdict, Counter
from math import factorial,prod
from itertools import combinations
from fractions import Fraction
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import solve
O=(0,0);sites=sorted((x,y) for x in range(-2,3) for y in range(-2,3) if abs(x)+abs(y)<=2)
def images(i):
 x,y=i
 return [(a*x,b*y) for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]]+[(a*y,b*x) for a,b in [(1,1),(1,-1),(-1,1),(-1,-1)]]
def nb(i):
 x,y=i;return [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]
def power(row,site):
 i,j,m=row;d=dict(m);n=d.get(site,0)
 for deg,c in [(n+1,1),(n-1,n)]:
  if c:
   v=d.copy();v[site]=deg;yield (i,j,tuple(sorted((p,k) for p,k in v.items() if k))),c

def run(degree):
 cols=[];keys=set();rowids={(O,O,()):0};weights=[1]
 for i,j in combinations(sites,2):
  for a in range(degree+1):
   for b in range(degree+1-a):
    if (sum(i)+sum(j)+a+b)%2==0:continue
    raw=Counter()
    for p,q in zip(images(i),images(j)):
     m=tuple(sorted((v,k) for v,k in [(p,a),(q,b)] if k));raw[p,q,m]+=1;raw[q,p,m]-=1
    tmp=sorted((r,c) for r,c in raw.items() if c)
    if not tmp:continue
    sig=tuple((r,c//tmp[0][1]) for r,c in tmp) if all(c%tmp[0][1]==0 for _,c in tmp) else tuple(tmp)
    if sig in keys:continue
    keys.add(sig);terms=defaultdict(lambda:[0,0])
    for (p,q,m),c in tmp:
     for v in nb(p):terms[v,q,m][0]-=c
     for v in nb(q):terms[p,v,m][0]+=c
     for v,sg in [(p,c),(q,-c)]:
      for r,f in power((p,q,m),v):terms[r][1]+=sg*f
    col=[]
    for r,(hop,pot) in terms.items():
     if hop or pot:
      if r not in rowids:rowids[r]=len(weights);weights.append(prod(factorial(k) for _,k in r[2]))
      col.append((rowids[r],hop,pot))
    cols.append(col)
 for numer,denom in [(21,1),(12,1),(6,1),(4,1),(2309,1000)]:
  rr=[];cc=[];data=[]; sw=np.sqrt(weights)
  for idx,col in enumerate(cols):
   for r,hop,pot in col:rr.append(r);cc.append(idx);data.append(sw[r]*(hop+pot*numer/denom))
  mat=coo_matrix((data,(rr,cc)),shape=(len(weights),len(cols))).tocsr(); gram=(mat.T@mat).toarray();norm=gram.diagonal()**.5; rhs=mat[0,:].toarray().ravel()
  x=solve((gram/norm[:,None])/norm[None,:],rhs/norm,assume_a='pos')/norm
  scale=10**14;y=[int(round(v*scale)) for v in x];res=[0]*len(weights);res[0]=scale*denom
  for col,v in zip(cols,y):
   for r,hop,pot in col:res[r]-=v*(denom*hop+numer*pot)
  obj=Fraction(sum(w*v*v for w,v in zip(weights,res)),(scale*denom)**2);print('degree',degree,'columns',len(cols),'sigma',numer/denom,'return <=',-(-obj*10**7//1)/10**7,flush=True)
if __name__=='__main__':
 for degree in (2,4,8):run(degree)
