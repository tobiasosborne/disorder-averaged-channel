"""Reweight witness rules using root escape tests, with the direct sibling summed."""
from common import *
import json,warnings
from scipy import optimize
import pilot
def combine(V,axis):
    n=len(V)
    return np.concatenate([V.repeat(n,axis=0),np.tile(V,(n,1,1))],axis=axis)
def reduce(V,w,F,lev,n):
    A=F.copy()
    # Compress thresholds in normalized feature coordinates.
    A/=np.maximum(np.max(abs(A),axis=0),1e-14)
    u,s,_=la.svd(A,full_matrices=False)
    B=u[:,s>s[0]*1e-10].T
    target=B@w
    opt=np.sin((np.arange(len(V))+1)**2*(lev+np.sqrt(2)))
    with warnings.catch_warnings():
        warnings.simplefilter('ignore',optimize.OptimizeWarning)
        sol=optimize.linprog(opt,A_eq=B,b_eq=target,bounds=(0,None),method='highs-ds',options={'threads':1,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not sol.success:raise RuntimeError(sol.message)
    keep=sol.x>1e-12
    wk=sol.x[keep];wk/=wk.sum()
    assert len(wk)<=n
    return (V[keep],wk),float(abs(F[keep].T@wk-F.T@w).max())
def initial(n,b,mode,L):
    x,w=special.roots_hermitenorm(n)
    out=[(2.309*x[:,None,None],w/w.sum())];charge=0
    for lev in range(1,L):
        x,w=out[-1];V=combine(x,2 if lev%2 else 1);p=np.outer(w,w).ravel()
        if mode=='response':
            f=pilot.features(V,n,float(b));charge+=len(V)
        else:f=pilot.original(V,n,mode)
        rule,_=reduce(V,p,f,lev,n);out.append(rule)
    return out,charge
def frame(old,lev,N,rng):
    # Descend a path to a block containing one of the nine detector sites.
    target=rng.integers(N//2-1,N//2+2,size=2);top=np.zeros(2,dtype=int)
    full=np.zeros((N,N)); outer=[]
    for level in range(len(old),lev+1,-1):
        vv,ww=old[level-1];size=np.array(vv.shape[1:]);axis=0 if level%2==0 else 1
        off=np.zeros(2,dtype=int);off[axis]=size[axis]
        bit=int(target[axis]>=top[axis]+size[axis])
        a=top+(1-bit)*off;sl=tuple(slice(k,k+s) for k,s in zip(a,size))
        draw=int(np.searchsorted(np.cumsum(ww),rng.random()).clip(0,len(ww)-1))
        full[sl]=vv[draw];outer.append(draw);top=top+bit*off
    vv,ww=old[lev];size=np.array(vv.shape[1:]);axis=0 if (lev+1)%2==0 else 1
    off=np.zeros(2,dtype=int);off[axis]=size[axis]
    bit=int(target[axis]>=top[axis]+size[axis])
    slices=[tuple(slice(k,k+s) for k,s in zip(top+x*off,size)) for x in (bit,1-bit)]
    return full,slices,outer
def probes(old,lev,V,b,n,N,rep=0,calculator=None):
    # Identical design variates at each sweep and across initialization methods.
    rng=np.random.default_rng(49400+100000*rep+100*N+17*n+lev+round(b*100))
    full,(sa,sb),outer=frame(old,lev,N,rng)
    sib,w=old[lev]
    count=np.ones(len(w),int)
    for it in range(n-len(w)):count[np.argmax(w/count)]+=1
    arr=np.repeat(np.arange(len(w)),count);rng.shuffle(arr)
    m=int(np.ceil(64/b));E=-16+(np.arange(m)+.5)*32/m
    prob=1/(1+(E/3)**4);prob/=prob.sum()
    ix=np.searchsorted(np.cumsum(prob),(np.arange(n)+rng.random(n))/n);rng.shuffle(ix)
    atoms=len(V);f=np.zeros((atoms,n))
    NN=N*N;pos=np.arange(NN)
    ab=np.zeros((2*N+1,NN),complex);ab[0,N:]=-1;ab[-1,:-N]=-1
    ab[N-1,1:]=-(pos[:-1]//N==pos[1:]//N).astype(float);ab[N+1,:-1]=ab[N-1,1:]
    src=np.zeros(NN);o=N//2*(N+1);src[o]=1
    marks=np.max(abs(np.indices((N,N))-N//2),axis=0).ravel()<=1
    batch=calculator(N,lev,sa,V) if calculator else None
    for col,(j,k) in enumerate(zip(arr,ix)):
        full[sb]=sib[j];z=E[k]+1j*b
        if batch is not None:
            f[:,col]=batch(full,z)*32/(np.pi*m*prob[k]);continue
        for a,v in enumerate(V):
            full[sa]=v;ab[N]=full.ravel()-z
            g=la.solve_banded((N,N),ab,src,check_finite=False)
            f[a,col]=(g[o].imag-b*np.vdot(g[marks],g[marks]).real)*32/(np.pi*m*prob[k])
    wt=(w/count)[arr]
    # Retain the averaged pullback and the individual largest-mass probes.
    order=np.argsort(-wt,kind='stable')
    F=np.column_stack([np.ones(atoms),f@wt,f[:,order[:n-2]]])
    return F,n*atoms,dict(E=ix.tolist(),sib=arr.tolist(),outer=outer,target=[int(s.start) for s in sa])
def run(N,n,b,mode):
    L=2*(N.bit_length()-1)
    old,charge=initial(n,b,mode,L);raw=[];est=None
    for sweep in range(3):
        new=old[:1];local=[];q=0
        for lev in range(1,L):
            x,w=new[-1];v=combine(x,2 if lev%2 else 1);w=np.outer(w,w).ravel()
            f,c,detail=probes(old,lev,v,b,n,N);q+=c
            rule,res=reduce(v,w,f,lev,n)
            new.append(rule);local.append([len(v),len(rule[0]),res,detail])
        old=new;x,w=new[-1];V=combine(x,1)
        vals=np.array([obs(v,b) for v in V]);value=float(np.outer(w,w).ravel()@vals)
        m=int(np.ceil(64/b))
        charge+=q+m*len(V)
        raw.append(dict(est=value,local=local,pilots=q,root=len(V),charge=charge))
        if est is not None and abs(value-est)<.001:break
        est=value
    seed=47909+n+round(100*b)
    # Cache identical stream across runs, also for the optional larger patch.
    cache=D/f'plain_{N}_{n}_{b}.npz'
    full,rem=divmod(charge,m);rng=np.random.default_rng(seed)
    ar=np.load(cache)['a'].tolist() if cache.exists() else []
    for i in range(full):
        v=2.309*rng.normal(size=(N,N))
        if i>=len(ar):ar.append(obs(v,b))
    np.savez(cache,a=ar)
    last=0.
    if rem:
        ids=(np.floor(np.arange(rem)*m/rem).astype(int)+rng.integers(m))%m
        last=obs(2.309*rng.normal(size=(N,N)),b,ids)
    plain=(sum(ar[:full])+rem/m*last)/(full+rem/m)
    out=dict(N=N,n=n,b=b,mode=mode,data=raw,plain=plain,tail=last)
    (D/f'env_{N}_{n}_{b}_{mode}.json').write_text(json.dumps(out))
    print(N,n,b,mode,value,plain,charge,len(raw),flush=True)
if __name__=='__main__':
    N=int(sys.argv[1]);n=int(sys.argv[2])
    for b in map(float,sys.argv[3:]):
        for mode in ('bulk','surface','response'):run(N,n,b,mode)
