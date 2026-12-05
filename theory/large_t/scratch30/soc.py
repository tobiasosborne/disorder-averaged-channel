"""Adjoint bounds for variable terminal payoffs. Float proposes choices, Fraction checks."""
from certify import *
import numpy as np
import json
from itertools import chain
def splitdual(fn):
 lines=Path(fn).read_text().splitlines();header=lines[0].split();n=int(header[1]);N=int(header[-1]);header[-1]=str(2*N);lines[0]=" ".join(header);lines[-1]="U "+str(2*N)+" "+" ".join(lines[-1].split()[2:]);path=Path(fn+".normalized");path.write_text("\n".join(lines)+"\n")
 return (n,N,*readgraph(path))
def metric_norm(g,a):
 return sqrtup(sum(w*F(v,S)**2 for w,v in zip(g,a)))
def prec(x):return F(up(x*10**13),10**13)
def main():
 fn,p0,H0,wfile=sys.argv[1:5];H0=F(H0);n,N,h,U,B,D=splitdual(fn);s=F(N,h);step=F(1,h)
 pure=[Barrier(p) for p in sorted(Path("witness").glob("*.json"))];targets=pure+[Barrier(p) for p in sorted(Path(".").glob("dynamic_*.json"))];orig=next(g for g in pure if g.name==p0)
 q=orig.at(H0-s);Q=[up(v*S) for v in q];assert all(v>0 for v in Q) and Q==list(map(int,Path(wfile).read_text().split()))
 dr=F(isqrt(8*n)+4,S);upper=[(F(v,S)+dr)*S/z for v,z in zip(U[N],Q)];lower=[max(0,F(v-1,S)-dr)*S/z for v,z in zip(U[N],Q)]
 metrics=[('I',[[F(1)]*12]*(N+1))]
 for g in pure:
  for sh in (F(0),F(1,2),F(1)):
   H=g.T-sh
   if H<=s:continue
   metrics.append((g.name+':'+str(H),[g.at(H-i*step) for i in range(N+1)]))
 end=[];cross=[None]*N
 for name,W in metrics:
  E=F(0)
  for i in range(N):
   top,bot=W[i:i+2];idx=2*N-1-i
   rp=prec(metric_norm(top,B[i])+sqrtup(max(top))*D[i])
   rq=prec(metric_norm([1/z for z in bot],B[idx])+sqrtup(1/min(bot))*D[idx])
   x=prec(step*(4*D[i]+(E+F(708,1000)*step*rp)*rq))
   cross[i]=x if cross[i] is None else min(cross[i],x);E=prec(E+step*rp)
  end.append((name,W[-1],E))
 C=sum(cross)+dr*end[0][2]
 import os
 if os.environ.get('REPLAY')!='1':
  W=np.array([[float(z) for z in w] for _,w,E in end]);es=np.array([float(E) for _,w,E in end]);aa=np.array([float(z) for z in upper]);qq=np.array([float(z) for z in q])
  A=es[:,None]**2/W
 for T in map(F,sys.argv[5:]):
  import os
  from complete import fit,check
  record=Path(fn+".soc.json");data=json.loads(record.read_text()) if record.exists() else {}
  if os.environ.get("REPLAY")=="1":
   nm,c,m,xx=data[str(T)]
   g=next(g for g in targets if g.name==nm);assert 0<=T-s<=g.T
   bound=budget(g,T,T-s)+check(g.at(T-s),q,upper,lower,C,end,(F(c),F(m),list(map(F,xx))))
  else:
   best=F(10)
   # Select candidates by a preliminary weighted-norm bound, then run conic minimization.
   candidates=[]
   for g in targets:
    if g.T<T-s:continue
    cost=budget(g,T,T-s);G=g.at(T-s);gg=np.array(list(map(float,G)))
    scale=max(0,gg[4])/max(qq[4],1e-30)
    ratios=np.append(np.linspace(0,2*max(scale,.05),12),1.)
    a=np.maximum(0,(A*gg).max(1));corr=np.sqrt(A@(((gg[None,:]-ratios[:,None]*qq)*aa)**2).T)
    val=float(cost)+np.dot(gg,aa**2)+a.min()+2*(corr+ratios*float(C)).min()
    candidates.append((val,g.name,g,G,cost))
   for _,nm0,g,G,cost in sorted(candidates)[:7]:
    pr=fit(G,q,upper,C,end);val=cost+check(G,q,upper,lower,C,end,pr)
    if val<best:best=val;nm=nm0;chosen=pr
   bound=best;c,m,xx=chosen;data[str(T)]=[nm,str(c),str(m),list(map(str,xx))]
   record.write_text(json.dumps(data,indent=2)+"\n")
  print("T",T,"units 1e-9",up(10**9*max(F(2956604256144,10**17),2*bound)),"target",nm,flush=True)
if __name__=="__main__":main()
