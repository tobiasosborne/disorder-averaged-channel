"""Schmidt spectra of independent sparse Hermite snapshot references."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy import linalg as la, sparse
from scipy.sparse.linalg import svds
from tt import geometry


def unpack(p):
    return p//256-128,p%256-128


def snapshots(path):
    with open(path) as f:
        for line in f:
            a,x,y,*lamps = line.split()
            x,y=int(x),int(y)
            sites=tuple(map(unpack,map(int,lamps)))
            # Archive uses the single parity gauge. Convert to the product gauge.
            sign=(-1)**(((x+y)%2+len(sites))//2)
            unique = {(i*x,j*y,tuple(sorted((i*u,j*v) for u,v in sites)))
                      for i in (-1,1) for j in (-1,1)}
            for xx,yy,vv in unique:
                yield (xx,yy),vv,sign*float(a)


def flatten(states,left):
    leftmap={}
    rightmap={}
    vals=[]
    rows=[]
    cols=[]
    for p,l,a in states:
        lkey=(p if p in left else None,tuple(x for x in l if x in left))
        rkey=(None if p in left else p,tuple(x for x in l if x not in left))
        rows.append(leftmap.setdefault(lkey,len(leftmap)))
        cols.append(rightmap.setdefault(rkey,len(rightmap)))
        vals.append(a)
    A=sparse.csr_matrix((vals,(rows,cols)),shape=(len(leftmap),len(rightmap)))
    return A


def measure(A,seed,limit,fast=False):
    K=min(A.shape)
    m2=float(A.data@A.data)
    if K==0 or m2==0:
        raise ValueError('zero Schmidt matrix')
    if A.shape[0]*A.shape[1]<=2_000_000:
        s=la.svdvals(A.toarray(),check_finite=False)
    elif K<=1000:
        B=A@A.T if A.shape[0]<=A.shape[1] else A.T@A
        s=np.sqrt(np.maximum(0,la.eigvalsh(B.toarray(),check_finite=False)[::-1]))
    elif fast:
        # Project onto a computed left subspace. The whole Frobenius norm is
        # retained for tail bounds, including mass outside the subspace.
        if A.shape[0]>A.shape[1]:
            A=A.T.tocsr()
        k=min(K,limit)
        rng=np.random.default_rng(seed)
        y=A@rng.standard_normal((A.shape[1],k))
        q,_=la.qr(y,mode='economic',check_finite=False)
        for _ in range(2):
            v,_=la.qr(A.T@q,mode='economic',check_finite=False)
            q,_=la.qr(A@v,mode='economic',check_finite=False)
        b=A.T@q
        s=np.sqrt(np.maximum(0,la.eigvalsh(b.T@b,check_finite=False)[::-1]))
    else:
        k=min(K-1,48,limit)
        while True:
            s=np.sort(svds(A,k=k,which='LM',solver='arpack',return_singular_vectors=False,
                           tol=1e-10,maxiter=1500,random_state=seed+k))[::-1]
            if m2-float(s@s)<1e-9 or k>=min(K-1,limit):
                break
            k=min(K-1,2*k,limit)
    p=s*s
    tails=np.r_[m2,m2-np.cumsum(p)]
    # A full dense SVD has no uncomputed tail; summing from the small end is stable.
    if len(s)==K:
        tails=np.r_[np.cumsum(p[::-1])[::-1],0]
    rem=max(0.,float(tails[-1]/m2))
    masses=p[p>0]/m2
    ent=float(-masses@np.log2(masses))
    lower=ent-rem*np.log2(rem) if rem>0 else ent
    upper=lower+rem*np.log2(max(1,K-len(s)))
    ranks={str(e):int(np.count_nonzero(tails>e)) if tails[-1]<=e else f'>{len(s)}'
           for e in (1e-3,1e-6,1e-9)}
    return dict(shape=A.shape,nnz=A.nnz,norm2=m2,ranks=ranks,entropy=[lower,upper],
                remaining=rem,head=masses[:10].tolist(),sigma=s.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('stem')
    p.add_argument('--radius',type=int,required=True)
    p.add_argument('--order',choices=('snake','column','radial'),default='snake')
    p.add_argument('--stride',type=int,default=6)
    p.add_argument('--end',type=float,default=6)
    p.add_argument('--start',type=float,default=0)
    p.add_argument('--fast',action='store_true')
    p.add_argument('--clip',action='store_true')
    p.add_argument('--limit',type=int,default=384)
    args=p.parse_args()
    sites=geometry(args.radius,args.order)
    cuts=dict(middle=len(sites)//2,launch_after=sites.index((0,0))+1,
              straight=next(i for i,s in enumerate(sites) if s[1 if args.order=='snake' else 0]==0))
    if args.order=='radial':
        rings=[abs(x)+abs(y) for x,y in sites]
        cuts={f'ring_{rings[j]}':j+1 for j in range(len(sites)-1) if rings[j+1]>rings[j]}
    with open(args.stem+'.csv') as f:
        rows=list(csv.DictReader(f))
    out=Path(args.stem+'_'+str(args.radius)+'_'+args.order+('_fast' if args.fast else '')+('_clip' if args.clip else '')+'_sparse.jsonl')
    with out.open('w') as f:
        for row in rows:
            t=float(row['z'])
            if t>args.end:
                break
            if t<args.start:
                continue
            input_file=args.stem+'_'+str(round(2*t*args.stride))+'.txt'
            files=[Path(input_file),*Path(input_file).parent.glob(Path(input_file).stem+'.part*.txt')]
            states=[]
            omitted=0.
            for file in files:
                for state in snapshots(file):
                    p,l,amp=state
                    if any(max(abs(x),abs(y))>args.radius for x,y in (p,*l)):
                        if not args.clip:
                            raise ValueError('snapshot not supported in prescribed patch')
                        omitted+=amp**2
                    else:
                        states.append(state)
            active={x for p,l,_ in states for x in (p,*l)}
            cache={}
            for name,cut in cuts.items():
                split=frozenset(sites[:cut])&active
                if split not in cache:
                    cache[split]=measure(flatten(states,split),4800+cut,args.limit,args.fast)
                stat=cache[split]
                print(json.dumps(dict(time=t,cut=name,**stat,reference_error=float(row['uniform_error']),
                                      snapshot_error=float(row['omitted_snapshot_norm'])+np.sqrt(omitted),
                                      clip_error=np.sqrt(omitted), range_finder=args.fast)),file=f,flush=True)
