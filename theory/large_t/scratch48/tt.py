"""Real, one-particle Taylor evolution with TT-SVD, in a product parity gauge."""
import argparse
import csv
import json
import math
import resource
import time
from pathlib import Path

import numpy as np
from scipy import linalg as la

W = 2309 / 1000


def geometry(radius, order):
    side = list(range(-radius, radius+1))
    if order == 'snake':
        return [(x,y) for j,y in enumerate(side) for x in (side if j%2==0 else side[::-1])]
    if order == 'radial':
        out=[(0,0)]
        for r in range(1,2*radius+1):
            for quadrant in range(4):
                for j in range(r):
                    xy=((r-j,j),(-j,r-j),(-r+j,-j),(j,-r+j))[quadrant]
                    if max(map(abs,xy))<=radius:
                        out.append(xy)
        return out
    # Column-major ordering with the center row first within the middle column.
    return [(x,y) for x in side for y in (sorted(side, key=lambda a: (abs(a),a)) if x == 0 else side)]


def local_dims(sites, levels):
    return [max(2, 1 + math.ceil((levels-1)/(1+(abs(x)+abs(y))/2)**1.5)) for x,y in sites]


def adjacency(sites):
    ix = {x:i for i,x in enumerate(sites)}
    return [(i,ix[(x+dx,y+dy)]) for i,(x,y) in enumerate(sites)
            for dx,dy in [(1,0),(0,1)] if (x+dx,y+dy) in ix]


def operator(sites, dims, allowed=None):
    """Finite Galerkin generator; dictionary of nonzero MPO blocks."""
    n = len(sites)
    starts = [[] for _ in sites]
    ends = [[] for _ in sites]
    for i,j in adjacency(sites):
        a,b = sorted((i,j))
        sign = (-1)**sum(sites[a])
        for kind in (0,1):
            if allowed is not None and not allowed[a if kind==0 else b]:
                continue
            e = (a,b,kind,sign)
            starts[a].append(e)
            ends[b].append(e)
    before = ['start']
    mpo = []
    for i,d in enumerate(dims):
        after = ['start','done'] if i < n-1 else ['done']
        after += [e for e in before if isinstance(e,tuple) and e[1] > i]
        after += starts[i]
        projected_q = np.diag(W*np.sqrt(np.arange(1,d)),1)
        onsite = np.zeros((2*d,2*d))
        onsite[d:,d:] = projected_q - projected_q.T
        rise = np.zeros_like(onsite)
        rise[d:,:d] = np.eye(d)
        fall = rise.T
        ident = np.eye(2*d)
        terms = [(before.index('start'),after.index('done'),onsite)]
        for label in before:
            if label in after:
                terms.append((before.index(label),after.index(label),ident))
        for e in starts[i]:
            a,b,k,sign = e
            terms.append((before.index('start'),after.index(e), sign*fall if k==0 else -sign*rise))
        for e in ends[i]:
            terms.append((before.index(e),after.index('done'),rise if e[2]==0 else fall))
        mpo.append((len(before),len(after),terms,after.index("start") if "start" in after else -1))
        before = after
    return mpo


def apply(mpo, cores, factor, memory_limit):
    total = sum(l*r*a.size for (l,r,_,_),a in zip(mpo,cores))
    if total*8 > memory_limit:
        raise MemoryError(f'MPO product requests {total*8} bytes of cores before trimming')
    out = []
    active = np.ones(cores[0].shape[0], dtype=bool)
    for (l,r,terms,_), source in zip(mpo,cores):
        a,d,b = source.shape
        arr = np.zeros((l,a,d,r,b))
        for p,q,op in terms:
            if op[0,0] == 1:
                arr[p,:,:,q,:] += source
            else:
                arr[p,:,:,q,:] += (op @ source).reshape(a,d,b)
        arr = arr.reshape(l*a,d,r*b)[active,:,:]
        active = np.any(arr,axis=(0,1))
        if not active.any():
            active[0] = True
        out.append(np.ascontiguousarray(arr[:,:,active]))
    out[0] *= factor
    return out


def right_canonical(cores):
    cores = list(cores)
    for j in range(len(cores)-1,0,-1):
        a,d,b = cores[j].shape
        q,r = la.qr(cores[j].reshape(a,d*b).T,mode='economic',check_finite=False)
        cores[j] = q.T.reshape(q.shape[1],d,b)
        cores[j-1] = cores[j-1] @ r.T
    return cores


def zip_apply(mpo, cores, factor, tol, cap, dims):
    """Project the MPO product from left to right with a suffix-norm charge."""
    cores = right_canonical(cores)
    out = []
    carry = np.full((1,1,1),factor)
    errors = 0.
    ztol = tol/len(cores)
    gnorm = 4+2*W*math.sqrt(max(dims)-1)
    for j,((l,r,terms,start),source) in enumerate(zip(mpo,cores)):
        a,d,b = source.shape
        retained = carry.shape[0]
        cell = np.zeros((retained,d,r,b))
        for p,q,op in terms:
            left = carry[:,p,:]
            if not np.any(left):
                continue
            transformed = source if op[0,0]==1 else op@source
            cell[:,:,q,:] += (left@transformed.reshape(a,-1)).reshape(retained,d,b)
        if j==len(cores)-1:
            out.append(cell.reshape(retained,d,1))
            break
        f = cell.reshape(retained*d,r*b)
        active = np.any(f,axis=0)
        if not active.any():
            active[0] = True
        compact = f[:,active]
        limit=cap_at(cap,j)
        if min(compact.shape) <= limit:
            u,s,vh = svd(compact)
            k,_ = keep(s,(ztol/(gnorm*math.sqrt(r)))**2,limit)
            reduced = s[:k,None]*vh[:k]
        else:
            gram = compact@compact.T
            ev,u = la.eigh(gram,check_finite=False,driver='evd')
            ev,u = ev[::-1],u[:,::-1]
            k,_ = keep(np.sqrt(np.maximum(0,ev)),(ztol/(gnorm*math.sqrt(r)))**2,limit)
            reduced = u[:,:k].T@compact
        discard = np.zeros_like(f)
        discard[:,active] = compact - u[:,:k]@reduced
        losses = np.sqrt(np.sum(discard.reshape(retained*d,r,b)**2,axis=(0,2)))
        if start>=0:
            losses[start] *= gnorm
        errors += float(losses.sum())
        carry = np.zeros((k,r*b))
        carry[:,active] = reduced
        carry = carry.reshape(k,r,b)
        out.append(np.ascontiguousarray(u[:,:k]).reshape(retained,d,k))
    return out,errors


def trim_reverse(cores):
    active = np.ones(cores[-1].shape[-1], dtype=bool)
    for j in range(len(cores)-1,-1,-1):
        a = cores[j][:,:,active]
        active = np.any(a,axis=(1,2))
        if not active.any():
            active[0] = True
        cores[j] = a[active,:,:]


def add(terms):
    if len(terms) == 1:
        return [a.copy() for a in terms[0]]
    out = [np.concatenate([x[0] for x in terms],axis=2)]
    for bs in zip(*(x[1:-1] for x in terms)):
        a = np.zeros((sum(b.shape[0] for b in bs),bs[0].shape[1],sum(b.shape[2] for b in bs)))
        l = r = 0
        for b in bs:
            dl,_,dr = b.shape
            a[l:l+dl,:,r:r+dr] = b
            l += dl
            r += dr
        out.append(a)
    out.append(np.concatenate([x[-1] for x in terms],axis=0))
    return out


def svd(a):
    try:
        return la.svd(a,full_matrices=False,check_finite=False)
    except la.LinAlgError:
        return la.svd(a,full_matrices=False,check_finite=False,lapack_driver='gesvd')


def cap_at(cap,j):
    return cap if isinstance(cap,int) else cap[j]


def keep(s, tol2, cap):
    discarded = np.r_[np.cumsum((s[::-1])**2)[::-1],0]
    k = max(1,min(cap,int(np.count_nonzero(discarded > tol2))))
    return k, float(discarded[k])


def round_tt(cores, tol, cap, read_cuts=()):
    """Right QR (or budgeted right SVD), then left SVD. Returns separate loss terms."""
    trim_reverse(cores)
    n = len(cores)
    per = tol**2/(n-1)
    right_err = left_err = 0.
    spectra = {}
    for j in range(n-1,0,-1):
        a,d,b = cores[j].shape
        q,r = la.qr(cores[j].reshape(a,d*b).T,mode='economic',check_finite=False)
        cores[j] = q.T.reshape(q.shape[1],d,b)
        cores[j-1] = cores[j-1] @ r.T
    for j in range(n-1):
        a,d,b = cores[j].shape
        u,s,vh = svd(cores[j].reshape(a*d,b))
        k, err = keep(s,per,cap_at(cap,j))
        left_err += err
        if j+1 in read_cuts:
            spectra[j+1] = s[:k].copy()
        cores[j] = np.ascontiguousarray(u[:,:k]).reshape(a,d,k)
        cores[j+1] = (s[:k,None]*vh[:k] @ cores[j+1].reshape(b,-1)).reshape(k,*cores[j+1].shape[1:])
    return cores, math.sqrt(right_err)+math.sqrt(left_err), spectra


def local_adapt(cores, dims, tol):
    """Round site bases in a left-canonical train, from right to left."""
    n = len(cores)
    loss = 0.
    counts = [0]*n
    for j in range(n-1,-1,-1):
        a,dd,b = cores[j].shape
        d = dims[j]
        frame,s,_ = svd(cores[j].reshape(a,2,d,b).transpose(2,0,1,3).reshape(d,-1))
        k,err = keep(s,tol**2/n,d)
        loss += err
        counts[j] = 2*a*k*b + d*k if k < d else a*dd*b
        if k < d:
            frame = frame[:,:k]
            z = cores[j].reshape(a,2,d,b)
            reduced = np.einsum('mk,anmr->ankr',frame,z)
            z = np.einsum('mk,ankr->anmr',frame,reduced).reshape(a,dd,b)
        else:
            z = cores[j]
        if j > 0:
            q,r = la.qr(z.reshape(a,dd*b).T,mode='economic',check_finite=False)
            cores[j] = q.T.reshape(q.shape[1],dd,b)
            cores[j-1] = cores[j-1] @ r.T
        else:
            cores[j] = z
    return math.sqrt(loss),sum(counts)


def diagnostics(cores, dims):
    """Position masses and terminal occupied-level probability by environment contractions."""
    n = len(cores)
    right = [None]*(n+1)
    right[-1] = np.ones((1,1))
    for j in range(n-1,-1,-1):
        a = cores[j]
        z = (a@right[j+1]).reshape(a.shape[0],-1)
        right[j] = a.reshape(a.shape[0],-1)@z.T
    left = np.ones((1,1))
    occupied=[]
    top=[]
    for j,a in enumerate(cores):
        aleft = np.einsum('ab,bpr->apr',left,a)
        aa=a[:,dims[j]:,:]
        product=(aleft[:,dims[j]:,:]@right[j+1])*aa
        occupied.append(max(0.,float(product.sum())))
        top.append(max(0.,float(product[:,-1,:].sum())))
        left = aleft.reshape(-1,a.shape[-1]).T @ a.reshape(-1,a.shape[-1])
    return np.array(occupied), np.array(top), max(0.,float(right[0][0,0]))


def spectrum_at(cores, cut):
    a = [c.copy() for c in cores]
    for j in range(len(a)-1,cut,-1):
        l,d,r = a[j].shape
        q,b = la.qr(a[j].reshape(l,d*r).T,mode='economic',check_finite=False)
        a[j-1] = a[j-1]@b.T
    for j in range(cut):
        l,d,r = a[j].shape
        q,b = la.qr(a[j].reshape(l*d,r),mode='economic',check_finite=False)
        a[j+1] = (b@a[j+1].reshape(r,-1)).reshape(b.shape[0],*a[j+1].shape[1:])
    l,d,r = a[cut].shape
    return la.svdvals(a[cut].reshape(l,d*r),check_finite=False)


def spectra_at(cores,cuts):
    scan=right_canonical(cores)
    cuts=set(cuts)
    out={}
    for j in range(len(scan)-1):
        a,d,b=scan[j].shape
        matrix=scan[j].reshape(a*d,b)
        if j+1 in cuts:
            out[j+1]=la.svdvals(matrix,check_finite=False)
        _,r=la.qr(matrix,mode='economic',check_finite=False)
        scan[j+1]=(r@scan[j+1].reshape(b,-1)).reshape(r.shape[0],*scan[j+1].shape[1:])
    return out


def sector_masses(cores,dims):
    """Contract exactly the one-particle sector, conditioning all other sites empty."""
    right=[None]*(len(cores)+1)
    right[-1]=np.ones((1,1))
    for j in range(len(cores)-1,-1,-1):
        a=cores[j][:,:dims[j],:]
        z=(a@right[j+1]).reshape(a.shape[0],-1)
        right[j]=a.reshape(a.shape[0],-1)@z.T
    left=np.ones((1,1))
    masses=[]
    for j,a in enumerate(cores):
        al=np.einsum('ab,bpr->apr',left,a)
        n=dims[j]
        masses.append(max(0.,float(np.sum((al[:,n:,:]@right[j+1])*a[:,n:,:]))))
        v=al[:,:n,:].reshape(-1,a.shape[-1])
        left=v.T@a[:,:n,:].reshape(-1,a.shape[-1])
    return np.array(masses)


def metric(s):
    p=s*s
    w=p/p.sum()
    return [int(np.count_nonzero(np.r_[np.cumsum(p[::-1])[::-1],0]>tol)) for tol in (1e-3,1e-6,1e-9)] + [
        -float(w[w>0]@np.log2(w[w>0])), float(w[0]), float(w[:10].sum())]


def run(args):
    sites = geometry(args.radius,args.order)
    dims = local_dims(sites,args.levels)
    mpo = None if args.filter else operator(sites,dims)
    cores = [np.eye(1,2*d,k=d if s==(0,0) else 0).reshape(1,-1,1) for s,d in zip(sites,dims)]
    far=np.array([max(abs(x),abs(y))>10 for x,y in sites])
    boundary=np.array([int(abs(x)==args.radius)+int(abs(y)==args.radius) for x,y in sites])
    if args.order=='radial':
        rings=np.array([abs(x)+abs(y) for x,y in sites])
        cuts={f'ring_{rings[j]}':j+1 for j in range(len(sites)-1) if rings[j+1]>rings[j]}
        caps=[max(1,args.cap-max(0,int(r)-args.taper)) for r in rings]
    else:
        cuts = {'middle':len(sites)//2,'launch_after':sites.index((0,0))+1,
                'straight_before_middle_row':next(i for i,s in enumerate(sites) if s[1 if args.order=='snake' else 0]==0)}
        caps=args.cap
    h = args.step
    steps = round(args.horizon/h)
    # Budgets for the full advertised horizon, including all coefficient compressions.
    step_tol=args.budget/steps
    coeff_tol=step_tol/(2*args.degree)
    end_tol=step_tol*(.25 if args.adapt else .5)
    patch = lambda t: 6*t**(args.radius+1)/math.factorial(args.radius+1)
    cumulative = np.zeros(5)
    work_rank=1
    work_parameters=sum(a.size for a in cores)
    start = time.monotonic()
    fields = ['time','rank','parameters','embedded','compression','cutoff','time_defect','jump','state_bound',
              'norm2','escape','patch_prob','escape_bound','projected_bound','boundary','work_rank','work_parameters','seconds','rss_kib']
    with open(args.output+'.csv','w',newline='') as f, open(args.output+'_spectra.jsonl','w') as sf:
        writer=csv.DictWriter(f,fields)
        writer.writeheader()
        for k in range(steps+1):
            if k:
                b = [cores]
                comp = cuterr = bedge = 0.
                def product(source,scale,occupied):
                    filtered_error=0.
                    active_mpo=mpo
                    if args.filter:
                        threshold=coeff_tol/(16*scale*math.sqrt(len(sites)))
                        active=occupied>threshold**2
                        filtered_error=4*scale*math.sqrt(float(occupied[~active].sum()))
                        active_mpo=operator(sites,dims,active)
                    if args.zip:
                        o,e=zip_apply(active_mpo,source,scale,coeff_tol,caps,dims)
                    else:
                        o,e,_=round_tt(apply(active_mpo,source,scale,args.mpo_bytes),coeff_tol,caps)
                    return o,e+filtered_error
                for j in range(args.degree+1):
                    occupied,top,_ = diagnostics(b[-1],dims)
                    scale=h/(j+1)
                    cuterr += scale*W*math.sqrt(float(top@dims))
                    bedge += scale*math.sqrt(float(occupied@boundary))
                    v,err = product(b[-1],scale,occupied)
                    work_rank=max(work_rank,max(a.shape[-1] for a in v))
                    work_parameters=max(work_parameters,sum(a.size for a in v))
                    if j == args.degree:
                        terminal_norm = math.sqrt(float(np.sum(v[-1]**2)))+err
                    else:
                        comp += err
                        b.append(v)
                cores,jump,_=round_tt(add(b),end_tol,caps)
                stored=sum(c.size for c in cores)
                if args.adapt:
                    adapt,stored=local_adapt(cores,dims,end_tol)
                    jump += adapt
                if args.normalize:
                    _,_,n2=diagnostics(cores,dims)
                    if n2>1:
                        nrm=math.sqrt(n2)
                        cores[0]=cores[0]/nrm
                        jump += nrm-1
                cumulative += [comp,cuterr,terminal_norm,jump,bedge]
            else:
                stored=sum(c.size for c in cores)
            _,_,norm=diagnostics(cores,dims)
            p=sector_masses(cores,dims)
            t=k*h
            aerr=cumulative[:4].sum()
            qnorm=math.sqrt(float(p[far].sum()))
            projected=min(2*qnorm*aerr+aerr*aerr+patch(t),
                          2*qnorm*(aerr+cumulative[4])+(aerr+cumulative[4])**2)
            writer.writerow(dict(time=t,rank=max(c.shape[-1] for c in cores),parameters=stored,
                embedded=sum(c.size for c in cores),compression=cumulative[0]+cumulative[3],
                cutoff=cumulative[1],time_defect=cumulative[2],jump=cumulative[3],state_bound=aerr,
                norm2=norm,escape=p[far].sum(),patch_prob=patch(t),escape_bound=(1+math.sqrt(norm))*aerr+patch(t),
                projected_bound=projected,boundary=cumulative[4],work_rank=work_rank,work_parameters=work_parameters,
                seconds=time.monotonic()-start,rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
            f.flush()
            if k==0 or k%args.spectral_stride==0 or k==steps:
                all_s=spectra_at(cores,cuts.values())
                for name,cut in cuts.items():
                    s = all_s[cut]
                    sf.write(json.dumps(dict(time=t,name=name,cut=cut,rank=len(s),metric=metric(s),s=s.tolist()))+'\n')
                sf.flush()


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--radius',type=int,required=True)
    p.add_argument('--order',choices=('snake','column','radial'),default='snake')
    p.add_argument('--levels',type=int,default=16)
    p.add_argument('--step',type=float,default=.125)
    p.add_argument('--degree',type=int,default=5)
    p.add_argument('--budget',type=float,default=.01)
    p.add_argument('--cap',type=int,default=48)
    p.add_argument('--taper',type=int,default=10)
    p.add_argument('--horizon',type=float,default=6)
    p.add_argument('--filter',action='store_true')
    p.add_argument('--zip',action='store_true')
    p.add_argument('--adapt',action='store_true')
    p.add_argument('--normalize',action='store_true')
    p.add_argument('--mpo-bytes',type=int,default=750_000_000)
    p.add_argument('--spectral-stride',type=int,default=4)
    p.add_argument('--output',required=True)
    run(p.parse_args())
