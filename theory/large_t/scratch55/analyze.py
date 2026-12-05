"""Generate sampled report tables and figures."""
import argparse
import csv
from pathlib import Path

import numpy as np

from benchmark import DETECTORS, EDGES, LENGTH_EDGES, SIZES, STATES, THRESHOLDS, TIMES
from continuum import GAMMAS, TAU, WIDTHS
from energy import ENERGIES, HEIGHTS, PATCH_SIDES, SWEEP_ENERGIES, SWEEP_RADII

def load(folder, key, count=None):
    files = sorted(Path(folder).glob('[0-9][0-9][0-9].npz'))
    return np.stack([np.load(file)[key] for file in files[:count]])

def stat(array):
    array = np.asarray(array)
    return array.mean(axis=0), array.std(axis=0, ddof=1)/np.sqrt(len(array))

def pm(value, se, digits=3):
    return f'{value:.{digits}f} ± {se:.{digits}f}'

def fmt(array, digits=3):
    return pm(*stat(array), digits)

def jack(data, fn):
    mean = np.mean(data, axis=0)
    deleted = (np.sum(data,axis=0)-data)/(len(data)-1)
    estimate = np.array([fn(x) for x in deleted])
    return fn(mean), estimate.std(axis=0, ddof=0)*np.sqrt(len(data)-1)

def table(heading, rows):
    return '\n'.join(['| '+' | '.join(heading)+' |',
                      '| '+' | '.join(['---']*len(heading))+' |',
                      *['| '+' | '.join(map(str,row))+' |' for row in rows]])

def format_time(index):
    return '>' + str(int(TIMES[-1])) if index == len(TIMES) else f'{TIMES[index]:.0f}'

def lastcross(values):
    crosses = np.flatnonzero(values > .01)
    return 0 if not len(crosses) else crosses[-1]+1

def benchmark(counts):
    plateau = [load(f'benchmark{side}','plateau',n) for side,n in zip(SIZES,counts)]
    curves = [load(f'benchmark{side}','curve',n) for side,n in zip(SIZES,counts)]
    pairs = min(map(len,plateau))
    print('### 4.1 Benchmark diagonal ensemble\n')
    print(f'Sample counts on sides {SIZES} are {tuple(map(len,plateau))}. Paired changes use the first {pairs} fields. Each cell reports mean ± one field standard error.\n')
    for d, name in enumerate(DETECTORS):
        digits = 1 if name == 'r2' else 3
        print(f'**{name}.**\n')
        rows = [[s,*[fmt(x[:,d,j],digits) for x in plateau],
                 fmt(plateau[-1][:pairs,d,j]-plateau[0][:pairs,d,j],digits),
                 fmt(plateau[-1][:pairs,d,j]-plateau[1][:pairs,d,j],digits)] for j,s in enumerate(STATES)]
        print(table(['Launch',*map(str,SIZES),'69−41, paired','69−55, paired'],rows),'\n')
    print('### 4.2 Benchmark time diagnostics\n')
    print(r'Each triple gives the first grid time after the last failure using \(\max(0,|\bar d|-2\mathrm{SE}), |\bar d|, |\bar d|+2\mathrm{SE}\), where \(d\) is the within-field instantaneous payoff minus its diagonal-ensemble value. Times are \(Jt\), rounded for display. A >8192 entry means the condition failed at the final grid time. The raw grid and estimates are in benchmark_time.csv.'+'\n')
    with open('benchmark_time.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['L','n','Jt','detector','launch','mean','se','paired_error','paired_se'])
        for side, ps, cs in zip(SIZES,plateau,curves):
            mean,se=stat(cs)
            delta, ds=stat(cs-ps[:,None,:,:])
            rows=[]
            for j,s in enumerate(STATES):
                times=[]
                for d,name in enumerate(DETECTORS):
                    for i,t in enumerate(TIMES):
                        writer.writerow([side,len(ps),t,name,s,mean[i,d,j],se[i,d,j],delta[i,d,j],ds[i,d,j]])
                    absolute=abs(delta[:,d,j])
                    times.append('/'.join(format_time(lastcross(v)) for v in
                                          (np.maximum(0,absolute-2*ds[:,d,j]),absolute,absolute+2*ds[:,d,j])))
                rows.append([s,*times])
            print(f'**Side {side}, {len(ps)} fields.**\n')
            print(table(['Launch',*DETECTORS],rows),'\n')
    with open('shape.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['L','launch','detector','Jt','normalized_gap','SE'])
        for side, ps, cs in zip(SIZES,plateau,curves):
            for d,det in enumerate(DETECTORS):
                for j,s in enumerate(STATES):
                    for intended in (0,16,32,64,128,256,512,1024,4096,8192):
                        idx=np.argmin(abs(TIMES-intended))
                        arr=np.column_stack((ps[:,d,j]-cs[:,idx,d,j],ps[:,d,j]-cs[:,0,d,j]))
                        ratio, error = jack(arr,lambda a:a[0]/a[1])
                        writer.writerow([side,s,det,TIMES[idx],ratio,error])
    print('### 4.3 Spectral histograms and length diagnostics\n')
    side,n=SIZES[-1],len(plateau[-1])
    hist=load(f'benchmark{side}','hist',n)
    moment=load(f'benchmark{side}','moments',n)
    tails=load(f'benchmark{side}','tails',n)
    compact_edges=(-np.inf,-6,-4,-2,2,4,6,np.inf)
    rows=[]
    for j,s in enumerate(STATES):
        mass=[hist[:,(EDGES[:-1]>=lo)&(EDGES[1:]<=hi),j].sum(axis=1)
              for lo,hi in zip(compact_edges[:-1],compact_edges[1:])]
        pooled=jack(moment[:,:,j],lambda m:np.sqrt(m[1]-m[0]**2))
        rows.append([s,fmt(moment[:,0,j]),pm(*pooled),*[fmt(x) for x in mass]])
    print(f'**Energy in units of J, {n} fields on side {side}.** The pooled spectral standard deviation uses the delete-one-field jackknife. Bin edges have zero spectral mass almost surely.\n')
    print(table(['Launch','mean','pooled SD','<−6','−6 to −4','−4 to −2','−2 to 2',
                 '2 to 4','4 to 6','>6'],rows),'\n')
    print('Mean, SE and maximum sampled tail masses are in tails.csv. '+
          'There were '+str(np.count_nonzero(tails[:,THRESHOLDS==20,:]))+' nonzero per-field launch tails at 20 on this side.\n')
    with open('tails.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['L','n','cut','launch','mean','SE','largest_draw'])
        for i,k in enumerate(THRESHOLDS):
            for j,s in enumerate(STATES):
                vals=tails[:,i,j]
                writer.writerow([side,n,k,s,*stat(vals),vals.max()])

    print(r'Shell profiles for the point launch are averaged over disorder and over sites on each \(|x|_\infty=r\) shell. We report the reciprocal of minus the fitted log-intensity slope, in sites, with a field jackknife. This is a finite-volume intensity diagnostic.'+'\n')
    rows=[]
    all_profiles = [load(f'benchmark{size}','profile',n_) for size,n_ in zip(SIZES,counts)]
    for j,(lo,hi) in enumerate(zip(LENGTH_EDGES[:-1],LENGTH_EDGES[1:])):
        lengths=[]
        for profile in all_profiles:
            for start,stop in [(6,18),(12,24)]:
                if stop>=profile.shape[2]:
                    lengths.append('—')
                    continue
                x=np.arange(start,stop+1)
                def fit(y):
                    if np.any(y<=0):
                        return np.nan
                    slope=np.polyfit(x,np.log(y),1)[0]
                    return -1/slope if slope<0 else np.nan
                value,error=jack(profile[:,j,start:stop+1],fit)
                lengths.append(pm(value,error,2))
        rows.append([f'{lo:g}–{hi:g}',*lengths])
    print(table(['abs(E)/J','41, r=6–18','41, r=12–24','55, r=6–18','55, r=12–24',
                 '69, r=6–18','69, r=12–24'],rows),'\n')
    return plateau,curves

def bands(n, n81):
    data=[load(f'bands{side}','marks',n) for side in SIZES]
    other=load('bands81','marks',n81)
    n=min(map(len,data))
    n81=min(len(other),n)
    print('### 4.4 Which energies carry the change?\n')
    print(r'Paired differences in **unnormalized contributions** to the plateau. The bands are \(|E|/J<2\), \(2\le |E|/J<4\), and \(|E|/J\ge4\). '+f'Means and standard errors use {n} matched fields for 69−41, {n81} for 81−69. Side 81 evaluates the plateau only.\n')
    for d, name in enumerate(DETECTORS,1):
        diff=data[-1][:n,:,d,:]-data[0][:n,:,d,:]
        d81=other[:n81,:,d,:]-data[-1][:n81,:,d,:]
        digits=1 if name=='r2' else 3
        rows=[[s,*[fmt(diff[:,j,k],digits) for j in range(3)],
               fmt(diff[:,:,k].sum(axis=1),digits),
               fmt(other[:n81,:,d,k].sum(axis=1),digits),
               fmt(d81[:,:,k].sum(axis=1),digits)] for k,s in enumerate(STATES)]
        print(f'**{name}.**\n')
        print(table(['Launch','69−41 centre','69−41 shoulders','69−41 wings','69−41 total','81 plateau','81−69 total'],rows),'\n')
    with open('band_plateau.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['L','n','band','detector','launch','mean','SE'])
        for field,side in zip([*data,other],PATCH_SIDES):
            for j in range(3):
                for d,det in enumerate(['mass',*DETECTORS]):
                    for k,s in enumerate(STATES):
                        writer.writerow([side,len(field),j,det,s,*stat(field[:,j,d,k])])

def continuum(n):
    print('### 4.5 Continuum family\n')
    data=load('continuum','values',n)
    outer=load('continuum','bigger',n)
    out_n=np.sum(np.isfinite(outer[:,0,0,0]))
    print(f'{len(data)} draws, paired across all widths and strengths. The outer-square comparison uses {out_n} fields. The first table shows the bounded smooth readout at every sampled scaled time. All three readouts and the paired discrepancies are in continuum_curves.csv.\n')
    rows=[]
    for i,gamma in enumerate(GAMMAS):
        for j,w in enumerate(WIDTHS):
            rows.append([gamma,w,*[fmt(data[:,i,j,0,k]) for k in range(len(TAU))]])
    print(table(['Γ','w',*map(str,TAU)],rows),'\n')
    print('For each pair of widths, the table gives the signed mean difference at the grid time of maximum absolute mean difference. Its standard error is paired and pointwise at that selected time. The final column compares scaled half-sides 16 and 12 at width 8.\n')
    rows=[]
    for i,gamma in enumerate(GAMMAS):
        for d,name in enumerate(('smooth3','box3','r2/w²')):
            parts=[]
            for delta in (data[:,i,1,d]-data[:,i,0,d],data[:,i,2,d]-data[:,i,1,d],
                          outer[:out_n,i,d]-data[:out_n,i,2,d]):
                k=int(np.argmax(abs(np.mean(delta,axis=0))))
                parts.append(fmt(delta[:,k],3)+f' at {TAU[k]:g}')
            rows.append([gamma,name,*parts])
    print(table(['Γ','Detector','4−2','8−4','outer−inner'],rows),'\n')
    with open('continuum_curves.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['Gamma','detector','w','tau','mean','SE','prev_delta','prev_SE','outer_delta','outer_SE'])
        for i,g in enumerate(GAMMAS):
            for d,name in enumerate(('smooth3','box3','r2/w²')):
                for j,w in enumerate(WIDTHS):
                    for k,t in enumerate(TAU):
                        main=data[:,i,j,d,k]
                        delta=stat(main-data[:,i,j-1,d,k]) if j>0 else ('','')
                        bigger=stat(outer[:out_n,i,d,k]-main[:out_n]) if j==2 else ('','')
                        writer.writerow([g,name,w,t,*stat(main),*delta,*bigger])
    return data

def fixed_energy(n, stops):
    data=load('resolvent','values',n)
    print('### 4.6 Fixed-energy launch and stopping radii\n')
    print(f'{len(data)} matched fields, four nested square sides. The displayed shape is the ratio of ensemble means of escaped signal and identity-detector signal. The delete-one-field jackknife supplies each SE, including for differences. In resolvent.csv we give all launch and detector readouts, as well as identity-signal means. Heights and energies are in units of J.\n')
    rows=[]
    with open('resolvent.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['b/J','E/J','L','launch','detector','n','signal','signal_SE',
                         'shape','shape_SE','delta_previous','delta_previous_SE','identity','identity_SE'])
        for i,b in enumerate(HEIGHTS):
            for j,energy in enumerate(ENERGIES):
                patch=[]
                for k,s in enumerate(STATES):
                    for d,det in enumerate(DETECTORS,1):
                        sample=data[:,:,i,j,:,k][:,:,[0,d]]
                        for index,size in enumerate(PATCH_SIDES):
                            this=sample[:,index,:]
                            sh=jack(this,lambda x:x[1]/x[0])
                            delta=jack(sample[:,[index-1,index]],lambda x:x[1,1]/x[1,0]-x[0,1]/x[0,0]) if index else ('','')
                            writer.writerow([b,energy,size,s,det,len(data),*stat(this[:,1]),*sh,*delta,*stat(this[:,0])])
                        if k in (0,7,8) and d==1:
                            sh=jack(sample[:,2],lambda x:x[1]/x[0])
                            delta=jack(sample[:,[0,2]],lambda x:x[1,1]/x[1,0]-x[0,1]/x[0,0])
                            tail=jack(sample[:,[2,3]],lambda x:x[1,1]/x[1,0]-x[0,1]/x[0,0])
                            patch.extend([pm(*sh),pm(*delta),pm(*tail)])
                total=fmt(data[:,2,i,j,0,0])
                rows.append([b,energy,total,*patch])
    print(table(['b/J','E/J','point signal at 69','point at 69','69−41','81−69',
                 'rest4 at 69','69−41','81−69','centre4 at 69','69−41','81−69'],rows),'\n')

    samples=load('sweep','rows',stops)
    print(f'{len(samples)} separate fields in the diamond stop test. The tested Manhattan radii are {tuple(map(int,SWEEP_RADII))}. The table gives the number halted by the cap and the mean ± SE and range of the first passing radius among those halted. Right censoring is explicit. Stops use the formula in §3.4 with floating-point sparse solves.\n')
    rows=[]
    for i,b in enumerate(HEIGHTS):
        for j,e in enumerate(SWEEP_ENERGIES):
            widths=samples[:,i,j,:,1]-samples[:,i,j,:,0]
            radii=[SWEEP_RADII[row.argmax()] for row in (widths<=.01) if np.any(row)]
            cell=fmt(radii,1) if len(radii)>1 else str(radii[0]) if radii else '—'
            ranges=f'{min(radii)}–{max(radii)}' if radii else '—'
            rows.append([b,e,f'{len(radii)}/{len(samples)}',cell,ranges])
    print(table(['b/J','E/J','stopped','mean radius','range'],rows),'\n')

def plots(plateau, curves, continuum_data):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    colors=['#343d4c','#166b9c','#bd4a32']
    selected=[0,7,8]
    fig,ax=plt.subplots(2,2,figsize=(10,6.8),layout='constrained')
    for d,axis in zip((0,2),ax[0]):
        for c,j in zip(colors,selected):
            ys=[stat(vals[:,d,j]) for vals in plateau]
            axis.errorbar(SIZES,[y[0] for y in ys],yerr=[y[1] for y in ys],marker='o',label=STATES[j],color=c)
        axis.set(xlabel='Open-square side (sites)',ylabel='Diagonal-ensemble payoff',title=DETECTORS[d])
    ax[0,0].legend(frameon=False)
    for d,axis in zip((0,2),ax[1]):
        for c,j in zip(colors,selected):
            values=plateau[-1][:,None,d,j]-curves[-1][:,:,d,j]
            m,se=stat(values)
            use=TIMES>=1
            axis.plot(TIMES[use],m[use],color=c)
            axis.fill_between(TIMES[use],(m-se)[use],(m+se)[use],color=c,alpha=.12,lw=0)
        axis.axhline(.01,color='0.5',ls='--',linewidth=.75)
        axis.axhline(-.01,color='0.5',ls='--',linewidth=.75)
        axis.set(xscale='log',xlabel='Jt',ylabel='Plateau minus payoff',title=f'{DETECTORS[d]}, side 69')
    fig.savefig('benchmark.png',dpi=150)
    plt.close(fig)
    fig,ax=plt.subplots(2,2,figsize=(9,6.2),layout='constrained',sharex=True)
    for i,axis in enumerate(ax.flat):
        for j,(c,w) in enumerate(zip(colors,WIDTHS)):
            m,se=stat(continuum_data[:,i,j,0,:])
            axis.errorbar(TAU,m,yerr=se,marker='o',ms=2.5,color=c,label=f'w={w}')
        axis.set(title=f'Γ = {GAMMAS[i]:g}',xlabel='Scaled time Jt/w²',ylabel='Smooth payoff')
    ax.flat[0].legend(frameon=False)
    fig.savefig('continuum.png',dpi=150)
    plt.close(fig)

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--benchmark',nargs=3,type=int)
    parser.add_argument('--band',type=int)
    parser.add_argument('--band81',type=int)
    parser.add_argument('--continuum',type=int)
    parser.add_argument('--energy',type=int)
    parser.add_argument('--sweep',type=int)
    args=parser.parse_args()
    if args.benchmark:
        p,c=benchmark(args.benchmark)
    if args.band:
        bands(args.band,args.band81)
    if args.continuum:
        cont=continuum(args.continuum)
    if args.energy:
        fixed_energy(args.energy,args.sweep)
    if args.benchmark and args.continuum:
        plots(p,c,cont)
