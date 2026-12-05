"""Recompute the reported envelopes, then compare the four independently valid prefixes."""
from pathlib import Path
from fractions import Fraction as Q
import sys,os,subprocess
from math import ceil
from curve import cap
here=Path(__file__).resolve().parent
T=[Q(t) for t in (here/'horizons.txt').read_text().split()]
best={t:(ceil(2*cap(t*t)*10**9/121),'moment') for t in T}
for tag,prefix in [('base','row_'),('large','big_'),('closure','closed_'),('wide','wide_')]:
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','REPLAY':'1'}
    for v in ['R38_TAG','R38_CLOSURE','R38_LARGE']:env.pop(v,None)
    if tag=='large':env['R38_LARGE']='1'
    if tag=='closure':env['R38_CLOSURE']='1'
    if tag=='wide':env['R38_TAG']='wide'
    avail=[t for t in T if (here/(prefix+str(t).replace('/','_')+'.json')).exists()]
    if not avail:continue
    out=subprocess.check_output([sys.executable,'-S',str(here/'curve.py'),'check',*map(str,avail)],text=True,env=env)
    for line in out.splitlines():
        t,u,k=line.split();t=Q(t);best[t]=min(best[t],(int(u),tag))
for t in T:print(t,*best[t])
