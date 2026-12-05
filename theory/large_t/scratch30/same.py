"""Diagnostic propagation and barrier intersection (binary floating point)."""
from graph import *
from pathlib import Path
import json
from scipy.special import comb
from fractions import Fraction
def barrier(u,t):
 f=min((p for p in Path("../scratch14").glob("barrier_*.json") if float(Fraction(*map(int,p.stem.split("_")[1:3])))>=t-1e-12),key=lambda p:float(Fraction(*map(int,p.stem.split("_")[1:3]))))
 _,a,b,N,D=f.stem.split("_");T=int(a)/int(b);N=int(N);D=int(D);p=max(0,min(N,u*N/T));k=min(int(p),N-1);v=p-k
 data=np.array(json.loads(f.read_text()))[k*D:k*D+D+1,:]/1e11
 return np.maximum(0,(np.array([comb(D,l)*v**l*(1-v)**(D-l) for l in range(D+1)])@data))+1e-7
if __name__=="__main__":
 A,B,x,y=build(int(sys.argv[1]));m=len(x)
 T=np.arange(4.25,5.51,.05);acc=T*0;best=T*0+1
 u=np.zeros(m);u[0]=1;dt=.05
 for i in range(61):
  s=i*dt
  a=np.bincount(np.minimum(11,x),u*u,minlength=12);v=B@u;b=np.bincount(np.minimum(11,y),v*v,minlength=12)
  g=np.array([barrier(t-s,t) for t in T]);r=np.sqrt(g@b);z=np.sqrt(g@a)
  if i:acc+=dt*(prev+r)/2
  best=np.minimum(best,2*(z+acc)**2)
  if i%5==0:print("s",round(s,2),"best",best[::3].round(5),flush=True)
  prev=r;u=expm_multiply(dt*A,u)
 print(list(zip(T,best)))
