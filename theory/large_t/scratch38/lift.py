"""Fit and certify shell weights grouped by Hermite counts on marked columns."""
from curve import *
from math import isqrt, comb
from functools import lru_cache
from collections import defaultdict
def specifications(code):
    # digit j denotes min(code[j], number of marks on column shell j).
    return list(map(int,code))
def multiplicities(spec):
    result=[()]
    for m in spec:result=[r+(c,) for r in result for c in range(m+1)]
    return result
def trial(spec):
    labels=multiplicities(spec);index={r:i for i,r in enumerate(labels)}
    out=[[Q(0)]*12 for r in labels]
    for line in (here/'groups.out').read_text().splitlines():
        if line.startswith('M '):
            _,tag,j,mass=line.split();tag=int(tag);j=int(j)
            ix=index[tuple(min(v,tag>>(2*k)&3) for k,v in enumerate(spec))]
            out[ix][j]+=Q(int(mass),2**96)
    assert Q('.98')<sum(map(sum,out))<Q('1.01')
    for j in range(12):assert lo[j]**2<=sum(row[j] for row in out)<=hi[j]**2
    return out
def common(spec,group,j):return group[:j]+(0,)+group[j+1:] if j<len(spec) else group
def fitlift(T,spec,N,d,outfile):
    import numpy as np
    import clarabel as cl
    from scipy.sparse import coo_matrix,csc_matrix
    dt=T-Q(15,8);labs=multiplicities(spec);L=len(labs);mass=trial(spec)
    # Share at source all variables which must commute with its creation/lowering edge.
    unique=sorted({(common(spec,r,j),j) for r in labs for j in range(12)})
    geom={k:i for i,k in enumerate(unique)};stride=len(unique)
    def ind(r,j):return geom[common(spec,r,j),j]
    def G(k,r,j):return [(k*stride+ind(r,j),1.)]
    def times(v,f):return [(ix,a*f) for ix,a in v]
    def slope(k,l,r,j):
        i=k*d+l
        v=times(G(i+1,r,j)+times(G(i,r,j),-1),d-l) if l<d else []
        if l:v+=times(G(i,r,j)+times(G(i-1,r,j),-1),l)
        return times(v,N/float(dt))
    nvar=(N*d+1)*stride
    slack=nvar;nvar+=L*N*(d+1)*10
    beta=nvar;nvar+=N+1
    rr=[];cc=[];vv=[];rhs=[];cones=[]
    def row(expr,b=0.):
        i=len(rhs);rhs.append(float(b))
        for idx,c in expr:rr.append(i);cc.append(idx);vv.append(-c)
    for (r,j),idx in geom.items():
        row([(idx,1),(beta,j*j)],-(j==11))
    cones.append(cl.ZeroConeT(stride))
    for k in range(N+1):row([(beta+k,1.)])
    cones.append(cl.NonnegativeConeT(N+1))
    for ri,r in enumerate(labs):
        for k in range(N):
            for l in range(d+1):
                def Y(j):
                    if j==0:return slope(k,l,r,0)
                    if j==11:return []
                    return [(slack+((ri*N+k)*(d+1)+l)*10+j-1,1)]
                for j in range(11):
                    a=Y(j); b=slope(k,l,r,j+1)+[(beta+k+1,(j+1)**2)]+times(Y(j+1),-1)
                    f=times(G(k*d+l,r,j+1)+times(G(k*d+l,r,j),-1),2*(2**.5 if j==0 else 1))
                    row(a+b);row(f);row(a+times(b,-1));cones.append(cl.SecondOrderConeT(3))
    # A finite selection of valid prefix metrics for the proposal.
    ids=list(range(0,len(end),5))
    V=np.array([[float(z/e**2) for z in w] for _,w,e in end])
    start=nvar;nvar+=len(ids);offset=nvar;mu=nvar+1;nvar+=2
    for i in [*range(start,offset),mu]:row([(i,1)])
    cones.append(cl.NonnegativeConeT(len(ids)+1))
    obj_terminal=defaultdict(float)
    for r,ms in zip(labs,mass):
        for j,m in enumerate(ms):
            idx=G(N*d,r,j)[0][0];obj_terminal[idx]+=float(m)
            gam=G(N*d,r,j)+[(offset,-.01)]
            denom=[(start+i,.001*V[k,j]) for i,k in enumerate(ids)]+times(gam,-1)
            scale=max(1e-5,float(q[j]))
            den=times(denom,1/scale); yy=[(nvar,.001*scale)];nvar+=1
            mixed=times(gam+[(mu,-float(q[j]))],2*float(m)**.5)
            row(den+yy);row(mixed);row(den+times(yy,-1));cones.append(cl.SecondOrderConeT(3))
    A=coo_matrix((vv,(rr,cc)),shape=(len(rhs),nvar)).tocsc()
    obj=np.zeros(nvar)
    for i,v in obj_terminal.items():obj[i]=v
    obj[start:offset]=.001;obj[offset]=.01*(1-sum(map(sum,[[float(m) for m in ms] for ms in mass])));obj[mu]=2*float(cross)
    obj[mu+1:]=.001
    obj[beta]=float(cap(T*T))
    for k in range(N):
        a=T-dt*(k+1)/N;b=a+dt/N
        obj[beta+1+k]=float(dt/N*cap((a*a+a*b+b*b)/3))
    opts=cl.DefaultSettings();opts.verbose=False;opts.max_iter=200;opts.max_threads=1
    sol=cl.DefaultSolver(csc_matrix((nvar,nvar)),obj,A,np.array(rhs),cones,opts).solve()
    print('search',T,spec,N,sol.status,sol.obj_val,flush=True)
    s=10**11;v=sol.x
    rate=[max(0,round(s*x)) for x in v[beta:beta+N+1]]
    raw=[[[0]*12 for _ in range(N*d+1)] for r in labs]
    for ri,r in enumerate(labs):
        for j in range(12):
            raw[ri][0][j]=s*(j==11)-rate[0]*j*j
            for i in range(1,N*d+1):raw[ri][i][j]=round(s*v[i*stride+ind(r,j)])
    xx=[0]*len(end)
    for i,k in enumerate(ids):xx[k]=max(0,round(10**12*v[start+i]))
    payload=[str(T),spec,N,d,rate,raw,round(10**12*v[offset]),max(0,round(10**12*v[mu])),xx]
    import gzip
    with gzip.open(outfile,'wt') as f: json.dump(payload,f,separators=(',',':'))
def checklift(file):
    import gzip
    with gzip.open(file,'rt') as f:t,spec,N,d,rate,raw,c,mu,xx=json.load(f)
    T=Q(t);dt=T-Q(15,8);a,b=dt.as_integer_ratio();labs=multiplicities(spec);ms=trial(spec)
    S=10**11;assert len(raw)==len(labs) and len(rate)==N+1 and all(type(x)==int and x>=0 for x in rate)
    for r,tab in zip(labs,raw):
        assert len(tab)==N*d+1 and tab[0]==[S*(j==11)-rate[0]*j*j for j in range(12)]
        for row in tab:assert len(row)==12 and all(type(x)==int for x in row)
        for j in range(len(spec)):
            tab0=raw[labs.index(common(spec,r,j))]
            assert all(v[j]==w[j] for v,w in zip(tab,tab0))
    shift=0
    for k in range(N):
        mats=[]
        for tab in raw:
            for l in range(d+1):
                i=k*d+l;v=tab[i];p=tab[max(0,i-1)];n=tab[min(N*d,i+1)]
                diag=[N*b*((d-l)*(z-y)+l*(y-x))+a*rate[k+1]*j*j for j,(x,y,z) in enumerate(zip(p,v,n))]
                off=[(a*(v[j+1]-v[j]))**2*(1+(j==0)) for j in range(11)]
                mats.append((diag,off))
        def good(s):
            for diag,off in mats:
                x,y=1,diag[0]+s
                if y<=0:return False
                for z,o in zip(diag[1:],off):
                    x,y=y,(z+s)*y-o*x
                    if y<=0:return False
            return True
        low=0;high=1
        while not good(high):high*=2
        while high-low>1:
            mid=(low+high)//2
            if good(mid):high=mid
            else:low=mid
        assert good(high);shift+=high
    charge=Q(rate[0],S)*cap(T*T)
    for k,l in enumerate(rate[1:]):
        p=T-k*dt/N;v=p-dt/N
        charge+=Q(l,S)*dt/N*cap((p*p+p*v+v*v)/3)
    c=Q(c,10**14);mu=Q(mu,10**12);xx=[Q(x,10**15) for x in xx]
    assert mu>=0 and min(xx)>=0 and len(xx)==len(end)
    G=[[Q(z,S)+Q(shift,N*b*S)-c for z in tab[-1]] for tab in raw]
    denbase=[sum(x*w[j]/e**2 for x,(_,w,e) in zip(xx,end) if x) for j in range(12)]
    repair=max(Q(0),max(Q(1,10**11)+v-denbase[j] for row in G for j,v in enumerate(row)))
    val=charge+c+sum(xx)+repair*err[0]**2+2*mu*cross
    for row,masses in zip(G,ms):
        for j,(v,m) in enumerate(zip(row,masses)):
            val+=m*(v+(v-mu*q[j])**2/(denbase[j]+repair-v))
    lowtrial=2*(charge+sum((x+c)*m for row,mr in zip(G,ms) for x,m in zip(row,mr)))
    print('verified',T,spec,ceil(max(2*val,Q('.00002956604256144'))*10**9), 'trial ceiling',ceil(lowtrial*10**9),flush=True)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='check':
        for name0 in sys.argv[2:]:checklift(here/name0)
    else:
        code,N,d=sys.argv[2:5];spec=specifications(code)
        for T in map(Q,sys.argv[5:]):
            file=here/('lift_'+code+'_'+N+'_'+str(T).replace('/','_')+'.json.gz')
            fitlift(T,spec,int(N),int(d),file);checklift(file)
