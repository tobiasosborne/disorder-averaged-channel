"""Intersections of simultaneous shell-norm envelopes, certified after candidate selection."""
from fractions import Fraction as F
from barrier import sqrtup,up
from math import isqrt
from pathlib import Path
import json
def prec(x):return F(up(x*10**13),10**13)
def nm(w,a,S):return sqrtup(sum(z*F(v,S)**2 for z,v in zip(w,a)))
def get(fn,metrics,N,h,U,B,D,S,dr,replay):
 if not replay:
  import numpy as np
  from scipy.optimize import linprog
 path=Path(fn+".mix.json");choices=json.loads(path.read_text()) if replay else []
 M=len(metrics);E=[F(0)]*M;cross=0;h=F(1,h)
 for i in range(N):
  top=[ws[i] for _,ws in metrics];bot=[ws[i+1] for _,ws in metrics];idx=2*N-1-i
  rp=[prec(nm(w,B[i],S)+sqrtup(max(w))*D[i]) for w in top]
  avg=[v+F(708,1000)*h*r for v,r in zip(E,rp)];raw=[prec(v+h*r) for v,r in zip(E,rp)]
  if not replay:
   w=np.array([list(map(float,z)) for z in bot]);ar=np.array(list(map(float,avg)));b=np.array(B[idx])/S
   V=w/ar[:,None]**2;single=(b**2/V).sum(1);ids=single.argsort()[:20]
   best=1e90;pair=None
   for num in range(9):
    den=(num*V[ids,None,:]+(8-num)*V[None,ids,:])/8
    costs=(b**2/den).sum(2);k,j=np.unravel_index(costs.argmin(),costs.shape)
    if costs[k,j]<best:best=costs[k,j];pair=[int(ids[k]),int(ids[j]),num]
   rr=np.array(list(map(float,raw)));V=w/rr[:,None]**2
   rows=[]
   for k in range(M):
    # In normalized units x_j is fraction of the raw squared bound for metric k.
    mat=V/V[k]
    r=linprog(np.ones(M),A_ub=-mat.T,b_ub=-np.ones(12),bounds=(0,None),method="highs",options={"threads":1,"parallel":False})
    row=[] if not r.success or r.fun>.9999999 else [[j,max(0,int(round(a*1e8)))] for j,a in enumerate(r.x) if a>1e-8]
    rows.append(row)
   choices.append([pair,rows])
  pair,rows=choices[i];k,l,num=pair;assert 0<=num<=8 and len(rows)==M
  frac=F(num,8)
  Z=[frac*x/avg[k]**2+(1-frac)*y/avg[l]**2 for x,y in zip(bot[k],bot[l])]
  cross+=prec(h*(4*D[i]+avg[0]*D[idx]+nm([1/z for z in Z],B[idx],S)))
  for k,row in enumerate(rows):
   E[k]=raw[k]
   if not row:continue
   coeff=[(j,F(v,10**8)*raw[k]**2/raw[j]**2) for j,v in row];assert all(c>=0 for j,c in coeff)
   extra=max(F(0),max(z-sum(c*bot[j][a] for j,c in coeff) for a,z in enumerate(bot[k])))
   sq=extra*raw[0]**2+sum(c*raw[j]**2 for j,c in coeff)
   E[k]=min(raw[k],prec(sqrtup(sq)))
 if not replay:path.write_text(json.dumps(choices,separators=(',',':'))+"\n")
 return [(name,W[-1],e) for (name,W),e in zip(metrics,E)],cross+dr*E[0]
