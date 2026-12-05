"""Generate Markdown result tables and raw cross-comparisons from archived outputs."""
from common import *
import json,csv
def records(file):
    return [json.loads(k) for k in (D/file).read_text().splitlines()]
def fmt(a,d=5):return ', '.join(f'{x:+.{d}f}' for x in a)
def tree():
    ref=np.load(D.parent/'scratch47/ref.npy')[:,1,:]
    mu=ref.mean(0);sd=ref.std(0,ddof=1)
    old=np.array([[.09280,.16087,.15314],[-.18766,-.25732,-.29196],[-.06598,-.10251,-.13770],[.16738,.23948,.23322],[.06166,.09672,.11380],[.01114,.03011,.03997],[.09955,.03707,.07329],[-.06548,-.03393,.09466],[.01664,-.15909,-.10887]])
    print('## Tree tables (all entries sampled or floating point)\n')
    print('| Initial space | Cap | New minus ED | Plain minus ED | New / old absolute error | Charged queries | Proposals |')
    print('|---|---:|---|---|---|---|---|')
    k=0;rows=[]
    for mode in ('bulk','surface','response'):
        for n in (4,8,16):
            vals=[json.loads((D/f'safe_16_{n}_{b}_{mode}.json').read_text()) for b in tree_b]
            a=np.array([v['est'] for v in vals])-mu;p=np.array([v['plain'] for v in vals])-mu
            rat=abs(a/old[k]);k+=1
            q=[v['q'] for v in vals];s=[len(v['data']) for v in vals]
            print('|',mode,'|',n,'|',fmt(a),'|',fmt(p),'|',', '.join(f'{f:.3f}' for f in rat),'|',', '.join(map(str,q)),'|',', '.join(map(str,s)),'|')
            for j in range(3):
                rr=sd[j]/np.sqrt(q[j]/np.ceil(64/tree_b[j]))
                rows.append(dict(mode=mode,n=n,b=tree_b[j],err=a[j],plain=p[j],ratio=rat[j],q=q[j],sweeps=s[j],rms=rr,win=abs(a[j])<abs(p[j]),small=abs(a[j])<rr))
    with (D/'tree_comparisons.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    print('\nWins',sum(r['win'] for r in rows),'below iid SD',sum(r['small'] for r in rows),'improved',sum(r['ratio']<1 for r in rows))
    print('Winners',[(r['mode'],r['n'],r['b']) for r in rows if r['win']])
    raw=[json.loads(i.read_text()) for i in D.glob('env_16_*.json')]
    print('unprotected wins',sum(abs(v['data'][-1]['est']-mu[tree_b.index(v['b'])])<abs(v['plain']-mu[tree_b.index(v['b'])]) for v in raw))
    print('max matched test residual',max(z[2] for f in D.glob('safe_16_*.json') for a in json.loads(f.read_text())['data'] for z in a['local']))
def prof(a):
    s=[]
    for k,g in itertools.groupby(a):
        l=len(list(g));s.append(str(k) if l==1 else f'{k}×{l}')
    return ' '.join(s)
def radial_results():
    ts=np.array([1,2,3,4,5,6,7,8,10,12,16])
    x=np.concatenate([np.load(D/f'fulltime{i}.npy') for i in range(4)])
    vol=np.load(D/'fulltime9.npy')
    mu=x.mean(0);sd=x.std(0,ddof=1);se=sd/np.sqrt(len(x))
    cpu=sum(float((D/f).read_text().split()[-1]) for f in ('fulltime0.log','fulltime1.log','timed2.log','timed3.log'))/4096
    print('ED cost per field',cpu)
    print('| $Jt$ | ED $P_{10}$ ± SE | $33^2-25^2$ ± paired SE | ED $P_1$ ± SE |')
    print('|---:|---:|---:|---:|')
    for j,t in enumerate(ts): print(f'| {t} | {mu[1,j]:.7g} ± {se[1,j]:.2g} | {vol[:,1,j].mean():+.3g} ± {vol[:,1,j].std(ddof=1)/np.sqrt(len(vol)):.2g} | {mu[0,j]:.5f} ± {se[0,j]:.2g} |')
    src=[('C',a) for a in records('angular_C_16_0.25.jsonl')]+[('F',a) for a in records('stable_F_20_0.25.jsonl')]
    for g in ('C','F'):
        src.extend((g if a['method']=='angular' or g=='F' else 'C*',a) for a in records(f'later_{g}.jsonl') if a['t']>8 or a['method']=='stable' and g=='C')
    for g in ('C','F'):
        if (D/f'high_{g}.jsonl').exists():
            src.extend((g+'*' if g=='C' else g,a) for a in records(f'high_{g}.jsonl'))
    rows=[]
    for scheme,a in src:
        j=list(ts).index(round(a['t']));c=(a['prep']+a['read'])/cpu
        n=max(1,min(4000,int(c)));true=mu[1,j]
        rows.append(dict(scheme=scheme,t=a['t'],cap=a['cap'],D=prof(a['D']),chi=prof(a['chi10']),chiNorm=prof(a['chi']),estimate=a['P10'],err=a['P10']-true,norm=a['norm'],P1=a['P1'],err1=a['P1']-mu[0,j],read=a['read'],prep=a['prep'],EDfields=c,iid_rms=sd[1,j]/np.sqrt(n),peps_holdout=a['P10']-x[n:,1,j].mean(),plain_holdout=x[:n,1,j].mean()-x[n:,1,j].mean()))
    with (D/'radial_comparisons.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    print('\n| $Jt$ | C/4, C/8, C/16 | F/8, F/16 | C*/32, F/32 | Cheapest $10^{-2}$ | Cheapest $10^{-3}$ |')
    print('|---:|---|---|---|---|---|')
    for j,t in enumerate(ts):
        r=[v for v in rows if v['t']==t];r.sort(key=lambda i:i['EDfields'])
        def cheap(tol):
            hit=next((v for v in r if v['estimate']>=0 and v['norm']>0 and abs(v['err'])+2*se[1,j]<tol),None)
            return f"{hit['scheme']}/{hit['cap']}, {hit['EDfields']:.0f}" if hit else '—'
        def vals(keys):
            found={(v['scheme'],v['cap']):v['estimate'] for v in r}
            return ', '.join(f'{found[k]:.5g}' if k in found else '—' for k in keys)
        print('|',t,'|',vals([('C',4),('C',8),('C',16)]),'|',vals([('F',8),('F',16)]),'|',vals([('C*',32),('F',32)]),'|',cheap(.01),'|',cheap(.001),'|')
    for r in rows:
        if r['t'] in [8,12,16] and r['cap']==16:print(r)
if __name__=='__main__':
    if sys.argv[1]=='tree':tree()
    else:radial_results()
