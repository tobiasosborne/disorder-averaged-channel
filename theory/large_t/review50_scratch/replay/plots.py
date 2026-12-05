"""Static research figures from the saved numerical CSV tables."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
COLORS = {'raw':'#d07133', 'centered':'#2868a6', 'squeezed_raw':'#8545a6', 'squeezed':'#008576'}
LABEL = {'raw':'Raw','centered':'Centered','squeezed_raw':'Squeezed, no centering',
         'squeezed':'Centered and squeezed'}
TIMES = (1, 2, 4, 4.7, 6, 8, 16, 32, 64)

def rows(name):
    with (HERE/name).open() as handle:
        return list(csv.DictReader(handle))

def save(fig,name):
    for suffix in ('png','pdf'):
        fig.savefig(HERE/f'{name}.{suffix}', dpi=180, bbox_inches='tight')
    plt.close(fig)

def col(items, name):
    return np.array([float(i[name]) for i in items])

def spec_plot():
    data = rows('spectrum.csv')
    fig, grid = plt.subplots(3,3,figsize=(10,8),sharex=True,sharey=True,layout='constrained')
    for ax, t in zip(grid.flat,TIMES):
        for frame in COLORS:
            selected = [r for r in data if float(r['time'])==t and r['frame']==frame]
            x,y,se = (col(selected,k) for k in ('rank','eigenvalue','eigenvalue_se'))
            use = y>1.e-10
            ax.plot(x[use],y[use],color=COLORS[frame],lw=1.6,label=LABEL[frame],
                    ls='--' if frame=='squeezed_raw' else '-')
            ax.fill_between(x[use], np.maximum(y[use]-se[use],1.e-10), y[use]+se[use],
                            color=COLORS[frame], alpha=.18, linewidth=0)
        ax.set(xscale='log',yscale='log',title=f'$Jt = {t:g}$',xlim=(1,650),ylim=(1e-10,3e4))
        ax.grid(alpha=.22)
    grid[0,0].legend(frameon=False,fontsize=8)
    fig.supxlabel('Rank')
    fig.supylabel('Mean occupation per mode')
    fig.suptitle('Occupation spectra · 2,000 fields on a 25 × 25 square',fontsize=15)
    save(fig,'spectrum')

def hierarchy_plot():
    data = rows('hierarchy.csv')
    fig, grid = plt.subplots(2,3,figsize=(10,5.5),sharey='row',sharex=True,layout='constrained')
    for axs, frame in zip(grid,('raw','centered')):
        for ax, t in zip(axs,(4.7,8,64)):
            for basis, color, label in [('shell','#ae572f','Shell averages'),
                                         ('haar','#2868a6','Square Haar'),
                                         ('angular','#008576','Shell harmonics')]:
                subs = [r for r in data if r['frame']==frame and float(r['time'])==t
                        and r['basis']==basis and r['rank']==r['requested_rank']
                        and int(r['rank'])<=128]
                unique = {int(r['rank']):r for r in subs}
                subs = [unique[k] for k in sorted(unique)]
                x,y,se = (col(subs,k) for k in ('rank','fraction','se'))
                ax.errorbar(x,y,yerr=se,color=color,lw=1.5,marker='o',ms=2.8,label=label)
                if basis=='haar':
                    ax.plot(x,col(subs,'optimal_fraction'),'--',color='.2',lw=1.2,label='Optimal')
            ax.set(title=f'{LABEL[frame]} · $Jt={t:g}$',xscale='log',ylim=(0,1.04))
            ax.grid(alpha=.23)
    handles, labels = grid[1,2].get_legend_handles_labels()
    fig.legend(handles,labels,frameon=False,fontsize=8,loc='outside lower center',ncols=4)
    fig.supxlabel('Number of retained coordinate directions')
    fig.supylabel('Fraction of trace')
    fig.suptitle('Fixed spatial hierarchies',fontsize=15)
    save(fig,'hierarchy')

def modes_plot():
    data = rows('mode_fields.csv')
    fig, grid = plt.subplots(3,4,figsize=(9,7),layout='constrained')
    keys = [('raw',1),('centered',1),('centered',2),('centered',3)]
    for axes,t in zip(grid,(4.7,8,64)):
        for ax,(frame,k) in zip(axes,keys):
            subs = [r for r in data if float(r['time'])==t and r['frame']==frame and int(r['rank'])==k]
            coeff = col(subs,'coefficient')
            side = int(np.sqrt(len(coeff)))
            coeff = coeff.reshape(side,side)
            lim = np.max(abs(coeff))
            im = ax.imshow(coeff, origin='lower', cmap='RdBu_r',vmin=-lim,vmax=lim)
            ax.set(title=f'$Jt={t:g}$ · {frame} {k}',xlim=(side//2-8.5,side//2+8.5),
                   ylim=(side//2-8.5,side//2+8.5))
            ax.set_xticks([])
            ax.set_yticks([])
            fig.colorbar(im,ax=ax,shrink=.74,ticks=(-lim,0,lim),format='%.2f')
    fig.suptitle('Leading collective eigenvectors · signed site coefficients',fontsize=15)
    save(fig,'modes')

if __name__ == '__main__':
    spec_plot()
    hierarchy_plot()
    modes_plot()
