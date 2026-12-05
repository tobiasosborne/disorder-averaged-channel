"""Pay all forward and backward residuals for the expanded list, using ft-certificate."""
import sys,json,os
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
here=Path(__file__).resolve().parent
old=here.parent/'scratch30'
sys.path.insert(0,str(old))
from socmix import splitdual
from barrier import Barrier
from metricmix import get
tag=os.environ.get('R38_TAG','closure' if os.environ.get('R38_CLOSURE')=='1' else 'large')
f=str(here/(tag+'.out'))
n,N,h,U,B,D=splitdual(f)
assert (n,N)=={'wide':(13681815,17),'closure':(8341067,17),'large':(3515612,16)}[tag] and h==8
s=Q(N,h);S=2**48
weights=list(map(int,((here/'wide.weights') if tag=='wide' else (old/'refined.weights')).read_text().split()))
assert all(0<u<64*S for u in weights)
q=[Q(v,S) for v in weights];delta=Q(isqrt(8*n)+4,S)
lo=[max(0,Q(v-1,S)-delta)/w for v,w in zip(U[N],q)]
hi=[(Q(v,S)+delta)/w for v,w in zip(U[N],q)]
metrics=[('I',[[Q(1)]*12]*(N+1))]
for p in sorted((old/'witness').glob('*.json')):
    g=Barrier(p)
    for shift in map(Q,('0','.5','1')):
        H=g.T-shift
        if H>s:metrics.append((p.name+':'+str(H),[g.at(H-Q(i,h)) for i in range(N+1)]))
if tag=='wide':
    if 'fit' in sys.argv and not Path(f+'.mix.json').exists():
        get(f,metrics,N,h,U,B,D,S,delta,False)
    from polar import get
end,cross=get(f,metrics,N,h,U,B,D,S,delta,'fit' not in sys.argv)
payload=dict(cross=cross,lower=lo,upper=hi,q=q,errors=[e for _,W,e in end],metrics=[W for _,W,e in end])
(here/('prefix_'+tag+'.json')).write_text(json.dumps(payload,default=str,separators=(',',':'))+'\n')
if 'fit' in sys.argv:
    data=dict(V=[[float(v/e**2) for v in W] for _,W,e in end],a=list(map(float,hi)),q=list(map(float,q)),C=float(cross),s=float(s))
    (here/(tag+'.out.fit.json')).write_text(json.dumps(data)+'\n')
