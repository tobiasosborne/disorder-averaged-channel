"""Generate float tables/plots from raw trajectory, spectrum and sampling outputs."""
import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

HERE=Path(__file__).resolve().parent
ORBIT=[
    (1.875,2115612,8341067,4.629085,'ft-enclosure'),
    (2,3515612,13681815,4.700,'REPORT38'),
    (2.125,8341067,26373694,None,'REPORT38 extension'),
    (2.125,13681815,43216443,None,'REPORT38 extension'),
]
FT=list(zip((4.25,4.44,4.5,4.6,4.629085,4.75,4.85,5,5.5,6),
            (.002902765,.005559749,.006673598,.009113702,.009999983,.014569692,
             .019650379,.030186561,.102032213,.244507900)))
R38=list(zip((4.25,4.5,4.63,4.65,4.69,4.7,5,5.5,5.5915,6),
             (.002259666,.005243724,.007975348,.008522385,.009651514,.009961368,
              .024268878,.082920867,.099949184,.198652972)))
RUNS={
    'radial4_quick':(4,.01,'radial, fixed',True),
    'radial4_quick_adapt':(4,.001,'radial, adapted',True),
    'radial4_tight':(4,.001,'radial, fixed (tight)',False),
    'radial5_loose':(5,.01,'radial, fixed (larger patch)',False),
    'radial5_adapt_tight':(5,.001,'radial, adapted (larger patch)',False),
    'radial15_stable':(15,.01,'radial, streamed, cap 8',True),
    'radial15_normalized':(15,.01,'radial, coarse step',False),
    'plane21_filter':(21,.01,'snake, streamed, cap 12',True),
}


def csvrows(stem):
    with (HERE/(stem+'.csv')).open() as f:
        return [r for r in csv.DictReader(f) if None not in r and all(v is not None for v in r.values())]


def sink(name,rows):
    keys=list(dict.fromkeys(k for row in rows for k in row))
    with (HERE/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,keys)
        w.writeheader()
        w.writerows(rows)


def save(fig,name):
    fig.tight_layout()
    for ext in ('png','pdf'):
        fig.savefig(HERE/(name+'.'+ext),dpi=170)
    plt.close(fig)


def box(z,L):
    k=2*L-8
    return 8*z**k/math.factorial(k) if L>=10 else 1.


def bound(row,L):
    return min(float(row['projected_bound']),
               box(float(row['time']),L)+2*math.sqrt(float(row['escape']))*float(row['state_bound'])
               +float(row['state_bound'])**2)


def beta(r,z):
    k=r+1
    return min(1.,4*5**r*z**(2*k)/math.factorial(k)**2,5*(2*z)**(2*k)/math.factorial(k)**2)


def countplot():
    rows=[]
    fig,ax=plt.subplots(1,2,figsize=(11,4.2))
    for run,(L,budget,label,show) in RUNS.items():
        rr=csvrows(run)
        for x in rr:
            rows.append(dict(kind='float TT',run=run,radius=L,budget=budget,
                             passes=float(x['compression'])<=budget,**x))
        if not show:
            continue
        z=[float(r['time']) for r in rr]
        passed=[float(r['compression'])<=budget for r in rr]
        for j,key in enumerate(('rank','parameters')):
            ys=np.array([float(r[key]) for r in rr])
            line,=ax[j].plot(z,ys,lw=1.2,label=label)
            ax[j].scatter(np.array(z)[passed],ys[passed],s=13,color=line.get_color())
    for z,a,e,T,source in ORBIT:
        rows.append(dict(kind='exact orbit count',run=source,time=z,active_orbits=a,
                         incl_exterior=e,enclosure_horizon=T))
    ax[1].scatter([x[0] for x in ORBIT],[x[1] for x in ORBIT],marker='^',s=30,c='black',label='active orbit keys')
    ax[1].scatter([x[0] for x in ORBIT],[x[2] for x in ORBIT],marker='x',s=30,c='black',label='with exterior')
    ax[0].set_ylabel('Largest endpoint bond')
    ax[1].set_ylabel('Endpoint parameters or orbit keys')
    for axis in ax:
        axis.set(xlabel='Jt of the stored state',yscale='log',xlim=(-.05,6.1))
        axis.grid(alpha=.22)
    ax[0].legend(fontsize=7)
    ax[1].legend(fontsize=7)
    fig.suptitle('Tensor-train pilots and orbit counts · dots pass the compression-only budget')
    sink('comparison',rows)
    save(fig,'comparison')


def profile():
    rows=[]
    for run in ('radial4_quick','radial4_quick_adapt','radial5_loose','radial5_adapt_tight',
                'radial4_tight','radial15_stable','radial15_normalized','radial15_long'):
        history={float(x['time']):x for x in csvrows(run)}
        with (HERE/(run+'_spectra.jsonl')).open() as f:
            for line in f:
                try:
                    d=json.loads(line)
                    z=float(d['time'])
                    r=int(d['name'].removeprefix('ring_'))
                    s=np.array(d['s'],dtype=float)
                except (ValueError, KeyError):
                    continue
                rank3,rank6,rank9,entropy,*_=d['metric']
                mass=float(s@s)
                tail=float(s[1:]@s[1:])
                E=float(history[z]['state_bound'])+float(history[z]['boundary'])
                rows.append(dict(run=run,z=z,r=r,weight=tail,relative_weight=tail/mass,
                    r_1e3=rank3,r_1e6=rank6,r_1e9=rank9,entropy_lower=entropy,entropy_upper=entropy,
                    beta=beta(r,z),reference_norm_error=E))
    for f in HERE.glob('*_radial_sparse.jsonl'):
        for line in f.read_text().splitlines():
            try:
                d=json.loads(line)
            except ValueError:
                continue
            z,r=d['time'],int(d['cut'].removeprefix('ring_'))
            mass=d['norm2']
            tail=max(0.,mass-d['sigma'][0]**2)
            bounds=[]
            E=d['reference_error']+d['snapshot_error']
            computed=np.maximum(0.,np.r_[mass,mass-np.cumsum(np.array(d['sigma'])**2)])
            for eps in (1e-3,1e-6,1e-9):
                lo=int(np.count_nonzero(np.maximum(0.,np.sqrt(computed)-E)>math.sqrt(eps)))
                idx=np.where(np.sqrt(computed)+E<=math.sqrt(eps))[0]
                bounds.append(f'{lo}..{int(idx[0])}' if idx.size else f'>={lo}')
            rows.append(dict(run=f.name,z=z,r=r,weight=tail,relative_weight=tail/mass,
                r_1e3=d['ranks']['0.001'],r_1e6=d['ranks']['1e-06'],r_1e9=d['ranks']['1e-09'],
                entropy_lower=d['entropy'][0],entropy_upper=d['entropy'][1],beta=beta(r,z),
                reference_norm_error=E,rank_range_1e3=bounds[0],rank_range_1e6=bounds[1],rank_range_1e9=bounds[2]))
    sink('radial_profile',rows)
    fig,ax=plt.subplots(1,2,figsize=(11.2,4.2))
    for z in (.5,1.):
        rr=sorted([x for x in rows if x['run']=='orb_refined7_7_radial_sparse.jsonl' and x['z']==z],key=lambda x:x['r'])
        rr=[r for r in rr if r['r']<=10]
        if rr:
            r=[x['r'] for x in rr]
            color=ax[0].semilogy(r,[max(1e-16,x['weight']) for x in rr],'.-',label=f'Sparse reference, Jt={z:g}')[0].get_color()
            ax[0].semilogy(r,[max(1e-16,x['beta']) for x in rr],'--',color=color,label=f'Bound (3), Jt={z:g}')
            for key,mark in [('r_1e3','o'),('r_1e6','s'),('r_1e9','^')]:
                measured=[float(str(x[key]).removeprefix('>')) for x in rr]
                ax[1].semilogy(r,measured,mark+'-',ms=3,label=f'$10^{{-{key[-1]}}}$ weight, Jt={z:g}')
    ax[0].set(ylabel='Weight after the first term',ylim=(.7e-16,2))
    ax[1].set(ylabel='Terms kept (arrows at solver guard)')
    for x in ax:
        x.set(xlabel='Completed diamond radius r')
        x.legend(fontsize=7,ncol=1)
        x.grid(alpha=.22)
    for x in [r for r in rows if r['run']=='orb_refined7_7_radial_sparse.jsonl' and r['z']==1 and r['r']<=10]:
        for key in ('r_1e3','r_1e6','r_1e9'):
            if str(x[key]).startswith('>'):
                y=float(str(x[key])[1:])
                ax[1].annotate('',xy=(x['r'],1.22*y),xytext=(x['r'],y),
                               arrowprops=dict(arrowstyle='->',lw=.8))
    fig.suptitle('Radial profile of the independent sparse Hermite reference · floating point')
    save(fig,'radial_profile')
    fig,ax=plt.subplots(1,2,figsize=(10.5,4.2))
    for z in (.5,2.,4.,6.):
        rr=sorted([x for x in rows if x['run']=='radial15_stable' and x['z']==z],key=lambda x:x['r'])
        radii=[x['r'] for x in rr]
        ax[0].semilogy(radii,[max(1e-50,x['weight']) for x in rr],'.-',ms=3,label=f'Jt={z:g}')
        ax[1].plot(radii,[x['r_1e9'] for x in rr],'.-',ms=3,label=f'Jt={z:g}')
    ax[0].set_ylabel('Trial weight after first term')
    ax[1].set_ylabel('Trial rank at squared tolerance $10^{-9}$')
    for axis in ax:
        axis.set_xlabel('Completed diamond radius r')
        axis.grid(alpha=.22)
        axis.legend(fontsize=8)
    fig.suptitle('Full-patch radial trial · numerical compression budget failed')
    save(fig,'radial_trial')



def curve():
    z=np.arange(13)/2
    samples={}
    for L in (15,21):
        a=np.loadtxt(HERE/f'diag{L}.csv',delimiter=',',skiprows=1)[:,1:]
        samples[L]=(a.mean(axis=0),a.std(axis=0,ddof=1)/math.sqrt(a.shape[0]),a.shape[0])
    rad=csvrows('radial15_stable')
    snake=csvrows('plane21_filter')
    result=[]
    fig,ax=plt.subplots(figsize=(8,4.5))
    for L,(mean,se,n) in samples.items():
        ax.errorbar(z[1:],mean[1:],yerr=se[1:],fmt='o-',ms=3,lw=.9,
                    label=f'Sampled open B{L}, n={n}')
    for label,table in [('ft-enclosure',FT),('REPORT38 / REVIEW38',R38)]:
        ax.step([3.5,*[r[0] for r in table]],[table[0][1],*[r[1] for r in table]],
                where='pre',ls='--',lw=1,label=label)
    for run,label in [(rad,'Radial trial B15'),(snake,'Snake trial B21')]:
        xx=[float(r['time']) for r in run if float(r['escape'])>1e-19]
        yy=[float(r['escape']) for r in run if float(r['escape'])>1e-19]
        if xx:
            ax.plot(xx,yy,'.:',label=label)
    for j,t in enumerate(z):
        row=dict(z=t,ft_upper=next(u for T,u in FT if T>=t),report38_upper=next(u for T,u in R38 if T>=t))
        for L,(mean,se,n) in samples.items():
            row.update({f'sample_B{L}_mean':mean[j],f'sample_B{L}_SE':se[j],f'sample_B{L}_n':n})
        for rr,name,L in [(rad,'radial',15),(snake,'snake',21)]:
            found=next((x for x in rr if float(x['time'])==t),None)
            if found:
                row.update({name+'_trial':found['escape'],name+'_float_error':bound(found,L)})
        result.append(row)
    sink('curve',result)
    ax.set(xlabel='Jt',ylabel='Escape from $B_{10}$',yscale='log',ylim=(1e-18,1))
    ax.grid(alpha=.22)
    ax.legend(fontsize=7,ncol=2)
    ax.set_title('Sampled probabilities, trial readouts and uniform upper bounds')
    save(fig,'curve')


if __name__=='__main__':
    countplot()
    profile()
    curve()
