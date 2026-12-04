"""Finite-volume plateaux, local slopes are not fitted."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
fig,ax=plt.subplots(figsize=(6.3,3.8),layout='constrained')
for sig,color in [(21,'#485a9b'),(12,'#b55d22')]:
    rr=[5,7,9,10,13]
    v=[]; se=[]
    for r in rr:
        filename=f'two_16_{sig}.out' if r==10 else f'profile_{sig}_{r}.out'
        a=np.loadtxt(p/filename)[-1]
        v.append(a[4]);se.append(a[5])
    ax.errorbar(rr,v,yerr=se,fmt='o-',color=color,capsize=3,lw=1.4,label=f'σ/J = {sig}')
ax.set_yscale('log')
ax.set_xlabel('Observation square radius R')
ax.set_ylabel('Cesàro escape on the finite patch')
ax.set_xticks(rr)
ax.legend(frameon=False)
ax.grid(axis='y',alpha=.18)
fig.savefig(p/'decay.png',dpi=180)
