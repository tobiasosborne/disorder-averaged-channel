"""Combine independent telescoping levels and compute bounded-IID intervals."""
import numpy as np
from pathlib import Path
from scipy.special import xlogy
from scipy.optimize import brentq
here=Path(__file__).parent
def level(path):
    s=(here/path).read_text().splitlines()[-1].split()
    return int(s[2]),np.array(s[3:7],float),np.array(s[7:11],float)
def aggregate(levels):
    return sum(x[1] for x in levels),np.sqrt(sum(x[2]**2 for x in levels))
for sigma in ['21','12','6','4','2.309']:
    if sigma=='21':
        levels=[level('cavity_%d.out'%L) for L in (12,32,224)]
    else:levels=[level('grouped_%s_%d.out'%(sigma,L)) for L in (12,32,45)]
    if sigma in ["12","21"]:
        for idx,file in enumerate([f"two_16_{sigma}.out", f"paired_32_{sigma}.out"]):
            row=np.loadtxt(here/file)[-1]
            levels[idx][1][-1],levels[idx][2][-1]=row[4:6]
    mu,se=aggregate(levels)
    print(sigma,mu,se)
reps=[level('direct_%d.out'%seed) for seed in [81221,81222]]
n=sum(r[0] for r in reps)
p=sum(r[0]*r[1] for r in reps)/n
print('iid samples',n,'raw means',p)
# Each sample lies in [0,B], including the average over the four neighbours.
# First two events use one-sided errors .025 each; 95% pointwise.
for i,bi in enumerate([4,1,4,4]):
    e=p[i]/bi
    t=np.log(40)/n
    def fn(x):
        return xlogy(e,e/x)+xlogy(1-e,(1-e)/(1-x))-t
    lo=0. if e<1e-12 else brentq(fn,1e-210,e)
    hi=brentq(fn,max(e,1e-15),1-1e-14)
    print('CI',i,max(0,bi*lo-.001162),min(1,bi*hi+.001162))
