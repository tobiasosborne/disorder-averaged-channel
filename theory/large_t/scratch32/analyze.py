"""Generate deterministic, uncertified tables and fits for REPORT32."""
import argparse
import math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq


HERE = Path(__file__).resolve().parent
XIS = [.4,.8,1.2234880197248,1.6,2.4]
PHYS = {
    'benchmark': (1.308637871050, .804631247960),
    'strong': (3.3765064448847295, .29278634898075095)
}


def brownian(x):
    if x <= 0.:
        return 0.
    if x < 1.1:
        return math.sqrt(2*math.pi)*math.pi**2*x**-3*sum(
            k*k*math.exp(-k*k*math.pi**2/(2*x*x)) for k in range(1,12))
    return 1.+2*sum((1.-4*k*k*x*x)*math.exp(-2*k*k*x*x) for k in range(1,12))


def inv(f):
    if not 0. < f < 1.:
        return float('nan')
    return brentq(lambda x: brownian(x)-f,.07,5.,xtol=1e-14)


def read(path):
    beta=None
    data={}
    for line in path.read_text().splitlines():
        if line.startswith('# beta='):
            beta=float(line.split()[1].split('=')[1])
        elif line.strip():
            _, step, radius, order, d, xi, main, alt, norm, cut=map(float,line.split())
            data[int(d),round(xi,12)]=(main,alt,norm)
    return beta,data


def frac(data,d,xi):
    f,a,_=data[d,round(xi,12)]
    f0,a0,_=data[d,0.]
    return math.exp(f-f0),math.exp(a-a0)


def inspect(name, fine, coarse, scale, baseline, constant):
    dc, df = coarse[1], fine[1]
    dmax=max(d for d,xi in df if xi==0.)
    bs = [scale*math.sqrt(dmax)*(inv(frac(df,dmax,x)[0])-x) for x in XIS[1:4]]
    fit = np.mean(bs)
    print(f'\n{name}: inverse shifts at {dmax} for xi=.8,median,1.6 = {bs}; mean b={fit:.9g}')
    print('| d | xi | F | fine fraction | coarse fraction | fine−coarse | energy difference fine / coarse | shift model | inverse shift |')
    print('|--:|--:|--:|--:|--:|--:|--:|--:|--:|')
    for d,xi in sorted(df):
        if xi==0. or (d,xi) not in dc:
            continue
        r, alt = frac(df,d,xi)
        r0, alt0 = frac(dc,d,xi)
        b=scale*math.sqrt(d)*(inv(r)-xi)
        approx=brownian(xi+fit/(scale*math.sqrt(d)))
        print(f'| {d} | {xi:.6g} | {brownian(xi):.7g} | {r:.7g} | {r0:.7g} | {r-r0:+.2g} | {r-alt:+.2g} / {r0-alt0:+.2g} | {approx:.7g} | {b:.3f} |')
    print('| d | fine corrected plateau | coarse corrected plateau | fine−coarse | energy rel. difference fine / coarse | corrected plateau / c | raw fine / coarse with continuum beta |')
    print('|--:|--:|--:|--:|--:|--:|--:|')
    for d,xi in sorted(df):
        if xi or (d,0.) not in dc:
            continue
        f,a,n=df[d,0.]
        f0,a0,n0=dc[d,0.]
        raw_f,raw_c=(math.exp(val+2*math.log(d)-(d-1)*math.log(baseline)) for val in (f,f0))
        v,v0=math.exp(n),math.exp(n0)
        print(f'| {d} | {v:.6g} | {v0:.6g} | {v-v0:+.3g} | {math.expm1(f-a):+.2g} / {math.expm1(f0-a0):+.2g} | {v/constant:.5g} | {raw_f:.5g} / {raw_c:.5g} |')
    shift_by_distance={}
    for d,xi in sorted(df):
        if xi!=0. or not all((d,round(x,12)) in df for x in XIS[1:4]):
            continue
        shift_by_distance[d]=float(np.mean([scale*np.sqrt(d)*(inv(frac(df,d,x)[0])-x)
                                           for x in XIS[1:4]]))
    dset=list(shift_by_distance)
    if len(dset)>1:
        slopes = np.asarray(list(shift_by_distance.values()))
        b_infty = np.polyfit(np.asarray(dset[-2:],dtype=float)**-.5,slopes[-2:],1)[-1]
        print(f'mean central b by distance = {shift_by_distance}; last-two extrapolation = {b_infty:.7g}')
    else:
        b_infty=fit
    for xi in XIS[1:3]:
        delta=inv(brownian(xi)+.05)-xi
        d=(fit/(scale*delta))**2
        dlimits=[(b/(scale*delta))**2 for b in bs]
        print(f'xi={xi:g}, .05 model distance = {d:.2f} (across shifts {min(dlimits):.2f} to {max(dlimits):.2f}, '
              f'using extrapolated b: {(b_infty/(scale*delta))**2:.2f})')
    return fit


def plot_profiles(raw, fits):
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(1,2,figsize=(10,4.0),layout='constrained',sharey=True)
    colors=['#4477aa','#aa3377','#228833']
    for panel,(name,coarse,fine) in zip(ax,raw):
        scale=PHYS[name][0]
        for x,color in zip(XIS[1:4],colors):
            ds=sorted(d for d,xi in fine[1] if xi==round(x,12))
            if not ds:
                continue
            frac_f=np.asarray([frac(fine[1],d,x)[0] for d in ds])
            frac_c=np.asarray([frac(coarse[1],d,x)[0] for d in ds])
            us=1/np.sqrt(ds)
            panel.errorbar(us,frac_f-brownian(x),yerr=abs(frac_f-frac_c),fmt='o',ms=4,color=color,
                           label=r'$\xi=$'+f'{x:.3g}',capsize=3)
            curve=np.linspace(0,max(us)*1.04,100)
            ys=[brownian(x+fits[name]*u/scale)-brownian(x) for u in curve]
            panel.plot(curve,ys,color=color,lw=1)
        panel.axhline(.05,ls=':',color='#333333',lw=1)
        panel.set_xlabel(r'$1/\sqrt{d}$')
        panel.set_title(r'$h=1000/2309$' if name=='benchmark' else r'$h=1/16$')
        panel.grid(axis='y',alpha=.25)
    ax[0].set_ylabel('Abel fraction minus Brownian CDF')
    ax[1].legend(frameon=False)
    fig.savefig(HERE/'profile-errors.png',dpi=180)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--coarse-only',action='store_true')
    parser.add_argument('--plot',action='store_true')
    parser.add_argument('--c-strong',type=float,required=True)
    cfg=parser.parse_args()
    print('F(xi):', [(x,brownian(x)) for x in XIS])
    raw = []
    fits={}
    for name,(scale,baseline) in PHYS.items():
        coarse=read(HERE/(name+'-coarse.txt'))
        fine=coarse if cfg.coarse_only else read(HERE/(name+'-fine.txt'))
        constant=11.81 if name=='benchmark' else cfg.c_strong
        fits[name]=inspect(name,fine,coarse,scale,baseline,constant)
        raw.append((name,coarse,fine))
    if cfg.plot:
        plot_profiles(raw,fits)


if __name__ == '__main__':
    main()
