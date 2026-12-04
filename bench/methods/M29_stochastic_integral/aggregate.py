from pathlib import Path
import numpy as np,csv,math
from glob import glob
from diffusion import heat
import pandas as pd
ROOT=Path.cwd()
rows=[]
def push(v,d,w,r,t,p,wall,note='',kind='none',lo='',hi=''):
    rows.append(['M29_stochastic_integral',v,d,w,r,'A',t,p,lo,hi,kind,round(float(wall),5),note])
def load(tag):return np.load('data/'+tag+'.npz')
Wlist=[1,2,4,8,16];Rlist=[0,3,10]
hard=[(8,3),(8,10),(16,3),(16,0),(4,10)]
def main():
    conf=pd.read_csv('data/conf.csv',dtype={'lo':str,'hi':str}).set_index(['W','R'])
    for W in Wlist:
        for t in [.25,.5,1,2,4,8,16,32,64,128,256]:
            tag=f'{W}_{t:g}';lead=load('lead_'+tag)
            for i,r in enumerate(Rlist):
                p=lead['p'][i]
                for d in ['uniform','gaussian']:
                    push('leading',d,W,r,t,p,lead['wall'],f'no model bound; lattice/inversion refinement={lead["delta"][i]:.4g}')
                    if t not in [.25,.5,1,2,4,64]:continue
                    pair=load('refine_'+tag);raw=load('pair_'+tag)
                    corr=pair['c'][i];s=p+corr
                    wall=lead['wall']+raw['wall']+pair['wall']
                    push('pairs1',d,W,r,t,s,wall,f'last={corr:.8g}; numerical mesh change={pair["delta"][i]:.3g}; preceding change={raw["delta"][i]:.3g}','a-posteriori-estimate')
                    if Path('data/fourth_'+tag+'_1.npz').exists():
                        f=load('fourth_'+tag+'_1');fc=load('fourth_'+tag+'_0')
                        j=int(d=='uniform');c=f['c'][j,i]
                        push('pairs2-resolvent',d,W,r,t,s+c,wall+f['wall']+fc['wall'],f'last={c:.8g}; fourth-term mesh change={c-fc["c"][j,i]:.3g}','a-posteriori-estimate')
                    if t<=2:
                        path=pd.read_csv(f'data/path_{t:g}.csv')
                        sub=path[(path.W==W)&(path.R==r)].set_index('j')
                        correction=0.;se=0.
                        for j in range(2,11 if d=='gaussian' else 3):
                            col=sub.loc[11 if d=='uniform' else j]
                            correction+=col.correction;se+=col.se
                            push(f'pairs{j}-hopping-MC',d,W,r,t,s+correction,wall+col.wall,
                                 f'last={col.correction:.6g}; sum of component SEs={se:.4g}; h<=80; N=1000000','a-posteriori-estimate')
                        col=sub.loc[13 if d=='uniform' else 12]
                        push('hopping-all-orders-control',d,W,r,t,s+col.correction,wall+col.wall,
                             f'all residuals after first pair integrated on same paths; SE={col.se:.4g}; h<=80','a-posteriori-estimate')
        for d in ['gaussian','uniform']:
            if d=='uniform' and W<4:continue
            groups=[];cost=0
            for l in range(3):
                files=sorted(glob(f'data/end_{d}_{W}_{l}_*.npz'));g=[]
                for name in files:
                    a=np.load(name);g.append(a['x']);cost+=a['wall'];ts=a['times']
                groups.append(np.concatenate(g))
            val=sum(g.mean(0) for g in groups)
            se=np.sqrt(sum(g.var(0,ddof=1)/len(g) for g in groups))
            for k,t in enumerate(ts):
                for i,r in enumerate(Rlist):
                    push('static-endpoint-MLMC',d,W,r,t,val[k,i],cost,
                         f'SE={se[k,i]:.7g}; N={[len(g) for g in groups]}; L=16/32/86; level means='+','.join(f'{g.mean(0)[k,i]:.8g}' for g in groups),'a-posteriori-estimate')
                    if d=='uniform':
                        c=conf.loc[W,r]
                        push('static-endpoint-full-volume',d,W,r,t,c['mean'],c.wall,'pointwise delta=0.01; 128 iid draws reused from largest MLMC level; numerical and lattice biases enclosed','rigorous-probabilistic',c.lo,c.hi)
            if d=='uniform':
                a=[load(f'lattice_{W}_{l}') for l in range(3)]
                for i,r in enumerate(Rlist):
                    vals=[sum(g['x'][:len(g['x'])//frac,i].mean() for g in a) for frac in [1,2]]
                    push('static-endpoint-fixed-cubature',d,W,r,64,vals[0],sum(g['wall'] for g in a),
                         f'half rule={vals[1]:.9g}; refinement={vals[0]-vals[1]:.5g}; fixed shifts; no discrepancy certificate','a-posteriori-estimate')
                    push('static-endpoint-half-cubature',d,W,r,64,vals[1],sum(g['wall'] for g in a)/2,'nested coarse rule','none')
        for d in ['uniform','gaussian']:
            import time
            start=time.monotonic();h=heat(W).cumsum(axis=0);cost=time.monotonic()-start
            for n in range(3):
                for i,r in enumerate(Rlist):
                    push(f'heat-limit-pairs{n}',d,W,r,64,h[n,i],cost,'fixed-order t->infinity expression evaluated as a finite-time approximation','heuristic')
                    push(f'heat-limit-pairs{n}',d,W,r,'inf',h[n,i],cost,'limit of approximant; exact diagonal ensemble unknown','heuristic')
        g=load('sharedgauss_'+str(W))
        for k,t in enumerate(g['times']):
            for i,r in enumerate(Rlist):
                v=g['x'][:,k,i]
                push('shared-cheb-gaussian-control','gaussian',W,r,t,v.mean(),g['wall'],f'shared library N={len(v)}; SE={v.std(ddof=1)/np.sqrt(len(v)):.5g}','a-posteriori-estimate')
    for f in glob('data/gridbridge_*.npz'):
        w,t=Path(f).stem.split('_')[1:];a=np.load(f);x=a['x']
        for k,n in enumerate([32,64]):
            for i,r in enumerate(Rlist):
                v=x[:,k,i];delta=x[:,1,i]-x[:,0,i]
                push(f'bridge-slices{n}','gaussian',int(w),r,float(t),v.mean(),a['wall'],f'N={len(v)}; side=25; SE={v.std(ddof=1)/np.sqrt(len(v)):.6g}; paired 64-32={delta.mean():.6g}; endpoints outside [0,1] retained','a-posteriori-estimate')
    for file in sorted(glob("data/center_*.csv")):
        with open(file) as h:
            for a in csv.DictReader(h):
                push("enclosed-pairs"+a["n"],a["dist"],a["W"],0,a["t"],a["P"],a["wall"],"exact integer covariance contraction; time Taylor degree="+a["order"]+"; walk boundary="+a["volume"]+"; bridge and law tail="+a["bridge_tail"],"rigorous",a["lo"],a["hi"])
    with open('data/cert.csv') as f:
        for a in csv.DictReader(f):
            push(a['variant'],a['dist'],a['W'],a['R'],a['t'],a['P'],a['wall'],a['note'],'rigorous',a['lo'],a['hi'])
    with open('results.csv','w') as f:
        w=csv.writer(f);w.writerow('method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes'.split(','));w.writerows(rows)
if __name__=='__main__':main()
