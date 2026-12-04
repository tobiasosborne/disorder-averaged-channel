from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).parent
fourth=np.genfromtxt(root/'fourth_q12_r9.csv',delimiter=',',names=True)
fig,axes=plt.subplots(2,2,figsize=(8,5.7),sharex=True)
for j,d in enumerate([2,3]):
    data=np.genfromtxt(root/f'return_{d}d.csv',delimiter=',',names=True)
    for i,w in enumerate([0.35,1.5]):
        ax=axes[i,j]
        r=data[data['W_over_J']==w]
        t=r['Jt']
        keep=t>=0.875
        def plot(values,**kwargs): ax.plot(t[keep],values[keep],**kwargs)
        plot(r['order_W2'],color='#b46d19',ls='--',label='Through second order')
        plot(r['order_W2']+w**4*fourth[f'coefficient_{d}d'],color='#146959',label='Through fourth order')
        ax.errorbar(t[keep],r['chebyshev_mean'][keep],yerr=1.96*r['standard_error'][keep],
                    fmt='o',ms=3,color='#212c44',lw=1,capsize=2,label='Direct propagation (95% intervals)')
        ax.axhline(0,color='#9a9a9a',lw=.6)
        ax.set_title(f'{d}D  ·  W/J = {w:g}',loc='left',size=11,weight='bold')
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',color='#e4e6e5',lw=.7)
        if i==1: ax.set_xlabel('Time  Jt')
        if j==0: ax.set_ylabel('Return probability')
fig.legend(*axes[0,0].get_legend_handles_labels(),loc='lower center',ncols=3,frameon=False,fontsize=8)
fig.tight_layout(rect=(0,.06,1,1))
fig.savefig(root/'return_curves.pdf',bbox_inches='tight')
fig.savefig(root/'return_curves.png',dpi=180,bbox_inches='tight')
