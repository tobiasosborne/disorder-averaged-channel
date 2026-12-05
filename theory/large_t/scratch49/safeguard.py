from envtree import *
def design(N,b):
    fn=D/f'design_{N}_{b}.npy'
    if not fn.exists():
        rng=np.random.default_rng(49749+N)
        np.save(fn,[obs(2.309*rng.normal(size=(N,N)),b) for j in range(32)])
    return np.load(fn).mean()
def series(N,n,b,mode):
    L=2*(N.bit_length()-1)
    old,charge=initial(n,b,mode,L);raw=[]
    while True:
        new=old[:1];local=[];q=0
        for lev in range(1,L):
            x,w=new[-1];v=combine(x,2 if lev%2 else 1);wp=np.outer(w,w).ravel()
            f,c,detail=probes(old,lev,v,b,n,N);q+=c
            rule,res=reduce(v,wp,f,lev,n);new.append(rule);local.append([len(v),len(rule[0]),res,detail])
        old=new;x,w=new[-1];V=combine(x,1)
        vals=np.array([obs(v,b) for v in V]);value=float(np.outer(w,w).ravel()@vals)
        charge+=q+int(np.ceil(64/b))*len(V)
        yield dict(est=value,local=local,pilots=q,root=len(V),charge=charge)
def more(N,n,b,mode,needed):
    return list(itertools.islice(series(N,n,b,mode),needed))
def run_safe(N,n,b,mode):
    f=D/f'env_{N}_{n}_{b}_{mode}.json'
    raw=json.loads(f.read_text())['data'] if f.exists() else []
    live=series(N,n,b,mode) if not raw else None
    target=design(N,b);j=0;best=None;m=int(np.ceil(64/b))
    while True:
        if j==len(raw):
            if live is not None:raw.append(next(live))
            else:
                new=more(N,n,b,mode,j+2)
                assert all(abs(q['est']-r['est'])<1e-8 for q,r in zip(new,raw))
                raw=new
        val=raw[j]['est'];j+=1
        if best is not None and abs(val-target)>=abs(best-target)-.001:break
        best=val
    spent=raw[j-1]['charge']+32*m
    cache=D/f'plain_{N}_{n}_{b}.npz'
    full,rem=divmod(spent,m);seed=47909+n+round(100*b)
    rng=np.random.default_rng(seed);ar=np.load(cache)['a'].tolist() if cache.exists() else []
    for i in range(full):
        v=2.309*rng.normal(size=(N,N))
        if i>=len(ar):ar.append(obs(v,b))
    if N==32:np.savez(cache,a=ar)
    # Keep safeguard caches separate from production files.
    np.save(D/f'safeplain_{N}_{n}_{b}_{mode}.npy',ar[:full])
    last=0.
    if rem:
        ids=(np.floor(np.arange(rem)*m/rem).astype(int)+rng.integers(m))%m
        last=obs(2.309*rng.normal(size=(N,N)),b,ids)
    plain=(sum(ar[:full])+rem/m*last)/(full+rem/m)
    out=dict(N=N,n=n,b=b,mode=mode,target=target,est=best,q=spent,plain=plain,tail=last,data=raw[:j])
    (D/f'safe_{N}_{n}_{b}_{mode}.json').write_text(json.dumps(out))
    print(N,n,b,mode,best,plain,spent,j,flush=True)
if __name__=='__main__':
    N=int(sys.argv[1]);ns=list(map(int,sys.argv[2].split(',')))
    for n in ns:
        for b in map(float,sys.argv[3:]):
            for mode in ('bulk','surface','response'):run_safe(N,n,b,mode)
