"""Comparison of measured absolute errors for the actual boundary-response test."""
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
D=Path(__file__).parent
ref=np.load(D/'ref.npy')[:,1,:]
mean=ref.mean(0)
rows=np.loadtxt(D/'pilot.log')
fig,axes=plt.subplots(1,3,figsize=(8,3.8),sharey=True)
for j,(ax,b) in enumerate(zip(axes,[.3,.1,.03])):
    sub=rows[np.isclose(rows[:,1],b)]
    n=sub[:,0]
    ax.plot(n,abs(sub[:,6]-mean[j]),'o-',color='#963522',label='Response tree')
    ax.plot(n,abs(sub[:,7]-mean[j]),'s--',color='#225f7a',label='Matched plain')
    ax.axhline(ref[:,j].std(ddof=1)/np.sqrt(len(ref)),color='#666',ls=':',label='Reference SE')
    ax.set(yscale='log',xticks=n,xlabel='Nodes per block (cap)',title=f'Height {b:g} J')
    ax.grid(axis='y',alpha=.2)
axes[0].set_ylabel('Absolute error vs. independent ED')
fig.legend(*axes[0].get_legend_handles_labels(),loc='lower center',ncol=3,frameon=False)
fig.tight_layout(rect=(0,.12,1,1))
fig.savefig(D/'comparison.png',dpi=180)
