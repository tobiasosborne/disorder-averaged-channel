"""Independent streaming unfolding of the replayed z=1 snapshot in complex gauge.
Removing the product phase gives a real matrix with unchanged singular values.
Only the smaller-side Gram operator is needed.
"""
from pathlib import Path
from array import array
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import LinearOperator, eigsh
here=Path(__file__).resolve().parent
def read_matrix(r):
    left,right={},{}
    rows,cols,data=array('i'),array('i'),array('d')
    for f in [here/'compact_refined_12.txt',here/'compact_refined_12.part1.txt']:
        for row in f.open():
            a,x,y,*ms=row.split()
            x,y=int(x),int(y)
            ps=[(int(m)//256-128,int(m)%256-128) for m in ms]
            phase=(-1)**((((x+y)%2)+len(ps))//2)
            inside=abs(x)+abs(y)<=r
            labels=set()
            for u in (-1,1):
                for v in (-1,1):
                    hp=(128+u*x)*256+128+v*y
                    pair=[array('H',[hp if inside else 0]),array('H',[0 if inside else hp])]
                    for px,py in sorted((u*mx,v*my) for mx,my in ps):
                        pair[int(abs(px)+abs(py)>r)].append((px+128)*256+128+py)
                    labels.add((pair[0].tobytes(),pair[1].tobytes()))
            for lkey,rkey in labels:
                rows.append(left.setdefault(lkey,len(left)))
                cols.append(right.setdefault(rkey,len(right)))
                data.append(phase*float(a))
    return coo_matrix((data,(rows,cols)),shape=(len(left),len(right))).tocsr()
for r in range(4):
    a=read_matrix(r)
    if a.shape[0]>a.shape[1]:
        a=a.T.tocsr()
    t=a.T.tocsr()
    mass=float(a.data@a.data)
    if a.shape[0]<256:
        vals=np.linalg.eigvalsh((a@t).toarray())[::-1]
    else:
        n=a.shape[0]
        op=LinearOperator((n,n),matvec=lambda v:a@(t@v),dtype='d')
        vals=eigsh(op,k=128,which='LA',tol=1e-13,return_eigenvectors=False,
                   v0=np.random.default_rng(42).standard_normal(n))[::-1]
    tails=np.r_[mass,mass-np.cumsum(vals)]
    rank=[next((j for j,b in enumerate(tails) if b<=e),'>128') for e in [1e-3,1e-6,1e-9]]
    print(r,a.shape,a.nnz,mass,tails[1],rank,flush=True)
