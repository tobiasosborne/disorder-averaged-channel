"""Audit paired ratio errors, score mass and index count using summaries and obs members only."""
import csv
from pathlib import Path
from math import ceil, comb, log1p, log10
import numpy as np

src=Path(__file__).resolve().parents[1]/'scratch50'
for it,t in enumerate((1,2,4,4.7,6,8,16,32,64)):
    a,b=(np.concatenate([np.load(src/f'raw{s}/{j:02d}-t{it}.npz')['obs'][:50,0]
                         for j in range(4)]) for s in (25,33))
    d=b-a
    R=d.mean()/a.mean()
    print("relative change %, conditional-denominator SE, ratio delta SE",t,100*R,
          100*d.std(ddof=1)/(200**.5*a.mean()),100*(d-R*a).std(ddof=1)/(200**.5*a.mean()))

with (src/'spectrum.csv').open() as f:
    ns=np.array([np.longdouble(r['eigenvalue']) for r in csv.DictReader(f)
                 if r['time']=='4.7' and r['frame']=='squeezed' and float(r['eigenvalue'])>0])
q=ns/(1+ns)
w=np.ceil(np.log1p(1/ns)/np.longdouble('.05')).astype(int)
# Use the logarithmic derivative of the score generating function:
# j a_j = sum_{u=1}^j h_u a_{j-u}, h_(k*w) += w * q^k
cap=1658
h=np.zeros(cap+1,dtype=np.longdouble)
h_int=[0]*(cap+1)
for p,v in zip(q,w):
    for k in range(1,cap//v+1):
        h[k*v]+=v*p**k
        h_int[k*v]+=int(v)
mass=np.zeros_like(h)
mass[0]=np.exp(-np.log1p(ns).sum())
cnt=[1]+[0]*cap
for j in range(1,cap+1):
    mass[j]=np.dot(h[1:j+1],mass[j-1::-1])/j
    val=sum(h_int[u]*cnt[j-u] for u in range(1,j+1))
    cnt[j],rem=divmod(val,j)
    assert rem==0
for eps in (1e-4,1e-6):
    cum=np.cumsum(mass)
    j=int(np.searchsorted(cum,1-np.longdouble(str(eps))))
    m=next(i for i in range(len(ns)+1) if ns[i:].sum()<=eps/2)
    L=ceil(2*ns[:m].sum()/eps)-1
    print("eps, score, previous and current mass, key count, log count, moment m/L/log count",
          eps,j,cum[j-1],cum[j],sum(cnt[:j+1]),log10(sum(cnt[:j+1])),m,L,log10(comb(L+m,m)))
    # Delete one geometric factor known exactly to be vacuum. The score
    # generating functions multiply by (1-z^w) and (1-q*z^w)/(1-q).
    wu=int(w[-1])
    pu=q[-1]
    mass0=(cum[j]-pu*cum[j-wu])/(1-pu)
    prev0=(cum[j-1]-pu*cum[j-1-wu])/(1-pu)
    assert prev0 < 1-np.longdouble(str(eps)) <= mass0
    count0=sum(cnt[:j+1])-sum(cnt[:j-wu+1])
    print("uniform removed, score weight, count, log count, mass",wu,count0,log10(count0),mass0)
