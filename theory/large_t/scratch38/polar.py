"""Use simultaneous shell information inside the differential energy estimate."""
from fractions import Fraction as F
import json
from pathlib import Path
from metricmix import nm,prec
from barrier import sqrtup
def get(fn,metrics,N,h,U,B,D,S,dr,replay):
    from metricmix import get as previous
    old,cold=previous(fn,metrics,N,h,U,B,D,S,dr,True)
    prior=json.loads(Path(fn+'.mix.json').read_text())
    path=Path(fn+'.polar.json')
    choices=json.loads(path.read_text()) if replay else []
    if not replay:import numpy as np
    M=len(metrics);E=[F(0)]*M;cross=0;h=F(1,h)
    for i in range(N):
        top=[ws[i] for _,ws in metrics];bot=[ws[i+1] for _,ws in metrics];idx=2*N-1-i
        assert all(0 < lo <= hi for W,V in zip(top,bot) for hi,lo in zip(W,V))
        rp=[prec(nm(w,B[i],S)+sqrtup(max(w))*D[i]) for w in top]
        avg=[prec(sqrtup(e*e+F(4,3)*e*h*r+(h*r)**2/2)) for e,r in zip(E,rp)]
        raw=[prec(e+h*r) for e,r in zip(E,rp)]
        if not replay:
            Z=np.array([[float(w/a**2) for w in W] for W,a in zip(bot,avg)])
            # Choose convex dual metrics for the squared norm of each forcing direction.
            def select(direction):
                f=np.array([float(v)**2 for v in direction])
                v=(f/Z).sum(1);k=int(np.argmin(v));weights=np.zeros(M);weights[k]=1
                for _ in range(12):
                    den=weights@Z;g=-(Z@(f/den**2));k=int(np.argmin(g))
                    lo=0.;hi=1.;dz=Z[k]-den
                    for j in range(18):
                        t=(lo+hi)/2
                        if -(f*dz/(den+t*dz)**2).sum()<0:lo=t
                        else:hi=t
                    t=(lo+hi)/2;weights*=1-t;weights[k]+=t
                ii=np.rint(weights*10**7).astype(int);ii[int(np.argmax(ii))]+=10**7-ii.sum()
                return [[j,int(a)] for j,a in enumerate(ii) if a>0]
            rows=[select([w*v for w,v in zip(W,B[i])]) for W in top]
            rows.append(select(B[idx]));choices.append(rows)
        rows=choices[i];assert len(rows)==M+1
        def density(row):
            assert all(0<=j<M and v>0 for j,v in row) and sum(v for j,v in row)==10**7
            return [sum(F(v,10**7)*bot[j][k]/avg[j]**2 for j,v in row) for k in range(12)]
        z=density(rows[-1])
        cross+=prec(h*(4*D[i]+avg[0]*D[idx]+nm([1/t for t in z],B[idx],S)))
        for k in range(M):
            z=density(rows[k])
            ratio=[u*u/t for u,t in zip(top[k],z)]
            rate=nm(ratio,B[i],S)+D[i]*sqrtup(max(ratio))
            raw[k]=min(raw[k],prec(sqrtup(E[k]**2+2*h*rate)))
        E=raw.copy()
        for k,row in enumerate(prior[i][1]):
            if not row:continue
            co=[(j,F(v,10**8)*raw[k]**2/raw[j]**2) for j,v in row]
            assert min(c for _,c in co)>=0
            extra=max(F(0),max(t-sum(c*bot[j][a] for j,c in co) for a,t in enumerate(bot[k])))
            E[k]=min(raw[k],prec(sqrtup(extra*raw[0]**2+sum(c*raw[j]**2 for j,c in co))))
    if not replay:path.write_text(json.dumps(choices,separators=(',',':'))+'\n')
    return [(name,W[-1],min(e,v)) for (name,W),e,(_,_,v) in zip(metrics,E,old)],min(cold,cross+dr*E[0])
