"""Diagnostic choice of prefix and horizon from integer residual output."""
from pathlib import Path
import numpy as np
from math import comb
from fractions import Fraction
import sys,json
def read(name):
 lines=Path(name).read_text().splitlines();_,n,N,m,S,C,h,d,count=lines[0].split();S=int(S)
 lines=[l for l in lines if l.startswith('GRAPH') or len(l.split())==(4 if l.startswith('D') else 14)]
 vals={k:np.array([[int(v)/S for v in l.split()[2:]] for l in lines if l.startswith(k)]) for k in ("U","B","D")}
 return vals,int(h)
def get(P):
 _,a,b,n,d=P.stem.split("_");t=int(a)/int(b);n=int(n);d=int(d);raw=np.array(json.loads(P.read_text()))/1e11
 def g(u):
  p=np.clip(u*n/t,0,n);k=min(n-1,int(p));v=p-k
  return np.maximum(0,(np.array([comb(d,l)*v**l*(1-v)**(d-l) for l in range(d+1)])@raw[k*d:k*d+d+1,:]))+1e-6
 return t,g
def run():
 v,h=read(sys.argv[1]);gs=[get(p) for p in list(Path("../scratch14").glob("barrier_*.json"))+list(Path(".").glob("barrier_*.json"))];b=v["B"];a=v["U"]
 for T in (4.4,4.44,4.45,4.5,4.55,4.6,4.65,4.7,4.8,5,5.5,6):
  cost=0;best=1;ii=0
  for i in range(len(b)):
   u=T-i/h
   valid=[g(u) for t,g in gs if t>=u-1e-12]
   res=min(np.linalg.norm(np.sqrt(w)*a[i]) for w in valid)
   if 2*(res+cost)**2<best:best=2*(res+cost)**2;ii=i
   cost+=min(np.linalg.norm(np.sqrt(w)*b[i]) for w in valid)/h
  print(T,best,ii/h)
if __name__=="__main__":run()
