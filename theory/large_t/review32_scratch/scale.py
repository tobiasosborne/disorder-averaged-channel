"""Finite-distance identifiability diagnostic. Re-anchor each alternative at measured median."""
from pathlib import Path
import math
from scipy.optimize import brentq
import numpy as np
def F(x):
    return math.sqrt(2*math.pi)*math.pi**2*x**-3*sum(j*j*math.exp(-.5*(math.pi*j/x)**2) for j in range(1,20))
def read(label):
    D={}
    for l in (Path(__file__).resolve().parents[1]/'scratch32'/label).read_text().splitlines():
        if l.startswith('#') or not l.strip():continue
        row=list(map(float,l.split()))
        D[int(row[4]),row[5]]=row[6]
    return D
for label,s in [('benchmark',1.308637871050),('strong',3.3765064448847295)]:
    D=read(label+'-fine.txt'); C=read(label+'-coarse.txt')
    for d in (48,192,1000):
        xs=sorted(x for n,x in D if n==d and .5<x<2)
        obs=np.exp([D[d,x]-D[d,0] for x in xs])
        c=np.exp([C[d,x]-C[d,0] for x in xs])
        y=brentq(lambda z:F(z)-obs[1],1.,2.)
        for k in (.998,1.,1.002,1.01):
            b=s*math.sqrt(d)*(k*y-xs[1])
            err=[F(y+(x-xs[1])/k)-o for x,o in zip(xs,obs)]
            print(label,d,k,'b',round(b,4),'residual .8,1.6',np.round(np.array(err)[[0,2]],6),'mesh',np.round((c-obs)[[0,2]],6))
