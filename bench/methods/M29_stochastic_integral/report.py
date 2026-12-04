from pathlib import Path
import numpy as np,pandas as pd
from glob import glob
from decimal import Decimal
from aggregate import hard,Rlist,Wlist,load
from scipy.special import i0e
def table(header,rows):
    return '\n'.join(['| '+' | '.join(header)+' |','|'+'|'.join(['---']*len(header))+'|']+['| '+' | '.join(map(str,row))+' |' for row in rows])
def fmt(x):
    return f'{x:.5f}' if abs(x)>=.0001 else f'{x:.3g}'
def text_se(x):return f'{x.mean():.5g} ± {x.std(ddof=1)/np.sqrt(len(x)):.2g}'
def main():
    df=pd.read_csv('results.csv',dtype={'lo':str,'hi':str})
    ref=pd.read_csv('../../reference/reference.csv')
    by=df.set_index(['variant','dist','W','R','t']).sort_index()
    def row(v,d,w,r,t):return by.loc[(v,d,w,r,t)]
    def val(v,d,w,r,t):return row(v,d,w,r,t).P_esc
    def refval(d,w,r,t):
        if d=='gaussian':return val('static-endpoint-MLMC',d,w,r,t)
        return ref[(ref.W==w)&(ref.R==r)&(ref.t==t)].P_esc.iloc[0]
    def loss(v,d,w,r,t):return abs(val(v,d,w,r,t)-refval(d,w,r,t))
    repl={};tail=pd.read_csv('data/tail.csv')
    select=[(1,0,.25),(4,0,1),(4,3,4)]+[(w,r,64) for w,r in hard]
    tr=[]
    for w,r,t in select:
        z=tail[(tail.W==w)&(tail.R==r)&(tail.t==t)].iloc[0]
        tr.append([w,r,t,int(z['pairs_1e-2']),int(z['pairs_1e-3'])])
    repl['tail']='Sufficient numbers of **pairs**, obtained with the scalar Poisson Chernoff inequality. They are conservative upper estimates of the work needed for the analytic truncation, before numerical integration.\n\n'+table(['W','R','t','Error ≤ 0.01','Error ≤ 0.001'],tr)
    c=pd.read_csv('data/cert.csv',dtype={'lo':str,'hi':str})
    c=c[c.variant=='free-plus-two-hop-pairs2']
    repl['shortcert']='Examples for Gaussian escape from the origin at $t=0.25$ with two pairs included on two-hop paths.\n\n'+table(['W','estimate','lower','upper'],[[w,fmt(q.P),q.lo,q.hi] for w in [1,2,4,8,16] if len(a:=c[(c.W==w)&(c.t==.25)]) for q in [a.iloc[0]]])
    en=[]
    for w,t in [(1,.25),(2,.25),(4,.25),(1,.5),(4,1)]:
        line=[w,t]
        for d in ["gaussian","uniform"]:
            z=row("enclosed-pairs1",d,w,0,t);line.append("["+z.lo+", "+z.hi+"]")
        en.append(line)
    repl["enclosed"]=table(["W","t","Gaussian first-pair interval","Uniform first-pair interval"],en)
    checks=pd.read_csv('data/checks.csv');choi=pd.read_csv('data/choi.csv');ins=pd.read_csv('data/insertcheck.csv')
    repl['validation']=(f'The largest clean-lattice error against the Bessel solution in the independent check was {checks[checks.test=="free"].error.abs().max():.2g}. On a common Gaussian realization the largest discrepancy between the C recurrence and the shared Chebyshev library was {checks[checks.test=="shared"].error.abs().max():.2g}. The smallest Choi eigenvalue across the four-site tests was {choi.min_choi.min():.3g}, and the largest trace-preservation residual was {choi.tp_residual.max():.3g}. A separate four-site torus computes derivatives of the static interpolant with a block exponential and tensor-product quadrature exact through the fourth moment. Its differences from the momentum resolvents were at most {ins[ins.pairs==1].difference.abs().max():.2g} for one pair and {ins[ins.pairs==2].difference.abs().max():.2g} for two. These checks test the contractions and their signs independently of the square-lattice reference.')
    diffs=[(abs(load(f"refine_{w}_{t:g}")["delta"][i]),w,r,t) for w in Wlist for t in [.25,.5,1,2,4,64] for i,r in enumerate(Rlist)]
    biggest=max(diffs);hard_delta=max(abs(load(f"refine_{w}_64")["delta"][Rlist.index(r)]) for w,r in hard)
    d4=max(abs((load(f"fourth_{w}_64_1")["c"]-load(f"fourth_{w}_64_0")["c"])[1,Rlist.index(r)]) for w,r in hard)
    repl["validation"]+=f" The largest first-correction change on the last refinement was {biggest[0]:.3g} at W={biggest[1]}, R={biggest[2]}, t={biggest[3]}. Among the five hard cells the largest changes were {hard_delta:.2g} for the first correction and {d4:.2g} for the second. Small reported values near the numerical floor do not resolve a relative tail." 
    regimes=[]
    for dist in ['uniform','gaussian']:
        for name,ws in [('weak',[1,2]),('mid',[4]),('strong',[8,16])]:
            line=[dist,name]
            for ts,pt in [([.25,.5,1],[.25,.5,1]),([2,4,8,16],[2,4]),([32,64],[64])]:
                errors=lambda v,times:max(loss(v,dist,w,r,t) for w in ws for r in Rlist for t in times)
                line.append(f'{errors("leading",ts):.4f} / {errors("pairs1",pt):.4f}')
            regimes.append(line)
    repl['regime']='Maximum absolute deviations across radii and strengths in each group, shown as leading / first-corrected. Short covers $t=0.25,0.5,1$. Middle covers $2,4,8,16$ for leading and $2,4$ for corrected. Long covers $32,64$ for leading and $64$ for corrected. Uniform comparison uses production means; Gaussian comparison uses our independent multilevel means. These are point-estimate comparisons.\n\n'+table(['Law','W group','Short','Middle','Long'],regimes)
    orderrows=[];allord=[]
    for t in [.25,.5,1,2]:
        paths=pd.read_csv(f'data/path_{t:g}.csv')
        for w in Wlist:
            for r in Rlist:
                z=paths[(paths.W==w)&(paths.R==r)].set_index('j')
                pairs=[]
                for eps in [.01,.001]:
                    hits=[n for n in range(11) if abs(z.loc[n+14,'correction'])+2*z.loc[n+14,'se']<eps]
                    pairs.append(min(hits) if hits else '>10')
                allord.append([w,r,t,*pairs])
    pd.DataFrame(allord,columns=['W','R','t','pairs_1e-2','pairs_1e-3']).to_csv('data/order_resolution.csv',index=False)
    for w in Wlist:
        arr=[[q[3],q[4]] for q in allord if q[0]==w and q[1]==0]
        orderrows.append([w]+[' / '.join(map(str,q)) for q in arr])
    dimer=pd.read_csv('data/dimer.csv')
    drows=[]
    for (w,t),g in dimer.groupby(['W','t']):
        g=g.set_index('pairs')
        drows.append([w,t,fmt(g.exact.iloc[0])]+[f'{g.loc[n,"error"]:+.3g}' for n in [0,1,2,5,10]])
    repl['orders']='Measured Gaussian orders at $R=0$. A cell gives the first pair count whose sampled **remaining tail** satisfies $|\u005chat e|+2\u005chat{\u005cmathrm{SE}}<0.01$ / $0.001$ among the tested orders. The test is a resolution diagnostic, not a confidence guarantee. Near-zero exterior hopping samples at large radii are better assessed with the analytic mass bound.\n\n'+table(['W','t=0.25','t=0.5','t=1','t=2'],orderrows)+'\n\nOn the two-site system, exact Gaussian integration resolves high-order behavior without the walk-estimator noise. Entries after the exact column are signed errors.\n\n'+table(['W','t','Exact','0 pairs','1 pair','2 pairs','5 pairs','10 pairs'],drows)
    sdrows=[]
    for w,t in [(2,.5),(2,2),(4,1),(4,2),(8,2),(4,4)]:
        a=load(f'bridge_{w}_{t:g}');x=a['x'][:,-1];st=a['static']
        b=load(f'gridbridge_{w}_{t:g}');y=b['x'][:,-1,0]
        sdrows.append([w,t,text_se(st),text_se(x),f'{x.std(ddof=1)**2/st.var(ddof=1):.2g}',text_se(y),fmt(refval('gaussian',w,0,t))])
    s=load('bridge_4_2');x=s['x'];rat=s['wall']/s['staticwall']
    repl['stochastic']='Literal Gaussian bridge sampling. Values after ± are standard errors of the mean. Static and direct small-square columns are for identical three-by-three boundaries. The large square uses the extra white phase unraveling and is compared to the infinite-lattice Gaussian reference. Single-trajectory bridge outputs can be signed and unbounded. Very noisy sample variances can themselves be gross underestimates.\n\n'+table(['W','t','Small static','Small bridge (64 slices)','Variance ratio','25×25 bridge, R=0','Gaussian reference'],sdrows)+f'\n\nAt $W=4,t=2$ the paired 64-minus-32-slice shift on the small square is {text_se(x[:,2]-x[:,1])}. The three nested bridge meshes together took {rat:.1f} times the static diagonalization time. Stochastic time-step error and trajectory variance both enter; the latter grows rapidly even on the tiny graph.'
    costrows=[]
    for w,r,t in [(4,3,4)]+[(w,r,64) for w,r in hard]:
        vals=[row(v,'uniform',w,r,t).wall_s for v in ['leading','pairs1','pairs2-resolvent']]
        costrows.append([w,r,t]+[f'{x:.2f}' for x in vals]+([f'{row("static-endpoint-MLMC","uniform",w,r,t).wall_s:.2f}',f'{row("static-endpoint-fixed-cubature","uniform",w,r,t).wall_s:.2f}'] if t==64 else ['—','—']))
    norm=lambda t:np.exp(8*t)*(i0e(4*t)**2)
    repl['cost']='Measured single-thread seconds, including the reported meshes at each order. Endpoint costs produce all radii at once.\n\n'+table(['W','R','t','Leading','1 pair','2 pairs','MLMC','Fixed cubature'],costrows)+f'\n\nThe absolute walk mass rises from {norm(1):.3g} at $t=1$ to {norm(2):.3g} at $t=2$ and {norm(64):.3g} at $t=64$. Generic signed-walk means require order mass squared divided by squared target error in the absence of further variance reduction. Analytic evaluation of the disorder influence alone cannot remove that cancellation.'
    cutrows=[]
    for w in Wlist:
        line=[w]
        for d in ['uniform','gaussian']:
            for v in ['leading','pairs1']:
                upto='none'
                for t in [.25,.5,1,2,4]:
                    if max(loss(v,d,w,r,t) for r in Rlist)>.01:break
                    upto=t
                line.append(upto)
        cutrows.append(line)
    ratios=[]
    for w in Wlist:
        for t in [.25,.5,1,2,4,64]:
            for r in Rlist:
                a=val('leading','uniform',w,r,t);b=val('pairs1','uniform',w,r,t)
                ratios.append([loss('pairs1','uniform',w,r,t),abs(b-a)])
    ratios=np.array(ratios);mask=ratios[:,0]>.01
    repl['trust']='Last contiguous tested time through $t=4$ on which **all three radii** agree with the corresponding point means to 0.01. The results are empirical and include uncertainty in the reference.\n\n'+table(['W','Uniform leading','Uniform 1 pair','Gaussian leading','Gaussian 1 pair'],cutrows)+f'\n\nAcross the {len(ratios)} matched uniform first-pair cells, {sum(mask)} have point error above 0.01; in {sum(mask & (ratios[:,1]<.01))} of these the last increment is below 0.01. A last term alone cannot certify convergence.'
    hrows=[];errrows=[];win=[]
    for w,r in hard:
        refrow=ref[(ref.W==w)&(ref.R==r)&(ref.t==64)].iloc[0]
        vs=['leading','pairs1','pairs2-resolvent','static-endpoint-MLMC','static-endpoint-fixed-cubature']
        values=[val(v,'uniform',w,r,64) for v in vs];target=refrow.P_esc
        hrows.append([w,r,fmt(target)]+[fmt(v) for v in values])
        e=[abs(v-target) for v in values];win.append(np.array(e)<.01)
        errrows.append([w,r,fmt(refrow.stderr),fmt(e[-2]),fmt(e[-1]),fmt(val('static-endpoint-half-cubature','uniform',w,r,64)),fmt(val('heat-limit-pairs2','uniform',w,r,64))])
    repl['hard']=table(['W','R','Reference','Leading','1 pair','2 pairs','MLMC','Fixed cubature'],hrows)+'\n\n'+table(['W','R','Reference SE','MLMC abs. error','Cubature abs. error','Half cubature','2-pair heat limit'],errrows)
    counts=np.array(win).sum(0)
    repl['hardcomment']=f'The leading, first and second finite-time truncations met the 0.01 point target in {counts[0]}, {counts[1]} and {counts[2]} of five cells. The multilevel iid and fixed cubature endpoints met it in {counts[3]} and {counts[4]}. The latter is deterministic point integration over disorder realizations, without a discrepancy bound; its result does not establish a comparable analytic closure. The production reference has only {int(ref[(ref.W==16)&(ref.R==0)&(ref.t==64)].n_samples.iloc[0])} draws for the strong-disorder site return. A difference of order 0.01 is comparable to its sampling resolution. No settings or subsets were selected for agreement.'
    widths=[]
    for w in Wlist:
        group=df[(df.variant=="enclosed-pairs1")&(df.dist=="uniform")&(df.W==w)]
        ok=[v.t for _,v in group.iterrows() if Decimal(v.hi)-Decimal(v.lo)<=Decimal(".001")]
        widths.append(str(max(ok)) if ok else "none")
    repl["trust"]+=" At site return the latest tested uniform first-pair certificate of total width ≤0.001, in ascending disorder order, was "+", ".join(widths)+". The earlier hopping and augmented-space certificates reach later short-time cells. The present bridge remainder adds no late-time width-0.001 certificate." 
    mids=[val(v,"uniform",4,3,4) for v in ["leading","pairs1","pairs2-resolvent"]]
    repl["hardcomment"]+=f" At W=4, R=3, t=4 the sequence is {mids[0]:.5f}, {mids[1]:.5f}, {mids[2]:.5f}, against the production mean {refval('uniform',4,3,4):.5f}." 
    wrows=[]
    for w,r,t in [(4,3,4),(4,10,4),(16,0,8)]+[(w,r,64) for w,r in hard]:
        z=row('onsite-analyticity','uniform',w,r,t)
        if Decimal(z.hi)>Decimal('.9999999999999'):
            upper='1 − 1e-'+str(len(z.hi.split('.')[1]))
        else:upper=z.hi
        cell='—' if t!=64 else '['+row('static-endpoint-full-volume','uniform',w,r,t).lo+', '+row('static-endpoint-full-volume','uniform',w,r,t).hi+']'
        wrows.append([w,r,t,z.lo,upper,cell])
    rare=row('rare-clean-block','uniform',4,3,4)
    conf=pd.read_csv('data/conf.csv')
    repl['witness']=table(['W','R','t','Deterministic lower','Deterministic upper','99% sampled interval'],wrows)+f'\n\nAt the requested intermediate cell the independent rare-clean event only proves a common endpoint deficit {rare.lo}. The single-site result is stronger. In the 128-sample uniform confidence runs the largest numerical probability allowance was {conf.numeric.max():.2g} and the largest boundary allowance was {conf.volume.max():.2g}.'
    template=Path('REPORT.template.md').read_text()
    for k,data in repl.items():template=template.replace('{{'+k+'}}',data)
    assert '{{' not in template
    Path('REPORT.md').write_text(template)
if __name__=='__main__':main()
