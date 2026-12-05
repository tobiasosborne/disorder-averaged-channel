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
 W=np.array([[float(z) for z in w] for _,w,E in end]);es=np.array([float(E) for _,w,E in end]);aa=np.array([float(z) for z in upper]);qq=np.array([float(z) for z in q])
 A=es[:,None]**2/W
 for T in map(F,sys.argv[5:]):
  import os
  record=Path(fn+".picks.json");key=str(T)
  if os.environ.get("REPLAY")=="1":
   nm,ce,mult,an,bn=json.loads(record.read_text())[key]
   g=next(g for g in targets if g.name==nm);assert 0<=T-s<=g.T
   ix={n:i for i,(n,w,E) in enumerate(end)}
   choice=(nm,g.at(T-s),budget(g,T,T-s),F(ce),F(mult),ix[an],ix[bn])
  else:
   best=2;choice=None
   for g in targets:
    if not 0<=T-s<=g.T:continue
    gt=g.at(T-s);cost=budget(g,T,T-s)
    gg=np.array([float(z) for z in gt]);cc=float(cost)
    # Search in scalar identity shifts and multipliers for the saved dual direction.
    for cent in (F(0),gt[0],min(gt),gt[1],gt[2]):
     gam=gg-float(cent);nom=float(cent)+np.dot(gam,aa**2)
     a=np.maximum(0,(A*gam).max(1));ia=a.argmin()
     ratio=max(0,gg[4]-float(cent))/max(qq[4],1e-30)
     ratios=np.linspace(0,2*max(ratio,.05),31);ratios=np.append(ratios,1.)
     cross2=np.sqrt(A@(((gam[None,:]-ratios[:,None]*qq)*aa)**2).T)
     cost2=2*(cross2+ratios*float(C));ib,il=np.unravel_index(cost2.argmin(),cost2.shape)
     val=2*(nom+cc+a[ia]+cost2[ib,il])
     if val<best:
      best=val;choice=(g.name,gt,cost,cent,F(round(ratios[il]*10**7),10**7),int(ia),int(ib))
   nm,_,_,ce,mult,ia,ib=choice
   data=json.loads(record.read_text()) if record.exists() else {}
   data[key]=[nm,str(ce),str(mult),end[ia][0],end[ib][0]]
   record.write_text(json.dumps(data,indent=2)+"\n")
  name,gt,cost,cent,lam,ia,ib=choice;gam=[z-cent for z in gt];wa=end[ia][1];wb=end[ib][1]
  nominal=cent+sum(z*(hi if z>=0 else lo)**2 for z,lo,hi in zip(gam,lower,upper))
  assert lam>=0
  off=lam*C+end[ib][2]*sqrtup(sum((z-lam*qi)**2*hi**2/w for z,qi,hi,w in zip(gam,q,upper,wb)))
  err=end[ia][2]**2*max(0,max(z/w for z,w in zip(gam,wa)))
  result=max(F(2956604256144,10**17),2*(nominal+err+2*off+cost))
  print("T",T,"units 1e-9",up(result*10**9),"target",name,"metricA",end[ia][0],"metricB",end[ib][0],"multiplier",lam,"centre",cent,"cross units 1e-12",up(C*10**12),flush=True)
if __name__=="__main__":main()
