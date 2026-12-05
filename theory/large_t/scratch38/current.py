"""Find sparse normalized correctors, then certify unnormalized integer coefficients."""
import sys,json,gzip
from pathlib import Path
from collections import defaultdict, Counter
from math import prod, factorial, sqrt, ceil
from fractions import Fraction as F
base=Path(__file__).resolve().parent
scale=10**14
src={((1,0),()):1,((-1,0),()):-1}
def weight(k):return prod(factorial(n) for n in Counter(k[1]).values())
def action(k):
    (x,y),m=k
    for a,b in [(1,0),(-1,0),(0,1),(0,-1)]:
        yield ((x+a,y+b),m),-1000
        yield ((x+a,y+b),tuple((u+a,v+b) for u,v in m)),1000
    if x or y:
        for site,s in [((x,y),2309),((0,0),-2309)]:
            yield ((x,y),tuple(sorted(m+(site,)))),s
            if site in m:
                i=m.index(site)
                yield ((x,y),m[:i]+m[i+1:]),s*m.count(site)
def certify(witness):
    b={((x,y),tuple(map(tuple,m))):v for x,y,m,v in witness}
    assert len(b)==len(witness)
    r=defaultdict(int,{k:v*1000*scale for k,v in src.items()})
    for k,v in b.items():
        for l,c in action(k): r[l]-=v*c
    a=F(sum(weight(k)*v*v for k,v in r.items()),(scale*1000)**2)
    d=F(12*sum(weight(k)*v*v for k,v in b.items()),scale**2)
    return [ceil(10**12*z) for z in (a,d)]
def search(size,mass,previous):
    import numpy as np
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import cg, LinearOperator
    from inspect import signature
    tolkey="rtol" if "rtol" in signature(cg).parameters else "tol"
    basis=set(previous)
    for it in range(10):
        keys=sorted(basis); norms=np.array([sqrt(weight(k)) for k in keys])
        rr=[];cc=[];vv=[];rows={}
        for i,k in enumerate(keys):
            for l,c in action(k):
                j=rows.setdefault(l,len(rows))
                rr.append(j);cc.append(i);vv.append(c*sqrt(weight(l))/(1000*norms[i]))
        A=coo_matrix((vv,(rr,cc)),shape=(len(rows),len(keys))).tocsr()
        target=np.zeros(len(rows))
        for k,v in src.items():target[rows[k]]=v
        at=A.T.tocsr()
        alpha=12/mass
        op=LinearOperator((len(keys),len(keys)),matvec=lambda x: at@(A@x)+alpha*x)
        diag=1/(np.asarray(A.power(2).sum(axis=0)).ravel()+alpha)
        pre=LinearOperator(op.shape,matvec=lambda x:diag*x)
        b,_=cg(op,at@target,M=pre,atol=0,maxiter=300,**{tolkey:1.e-9})
        res=target-A@b
        print(mass,len(keys),len(rows),mass*(res@res)+12*(b@b),flush=True)
        if len(keys)>=size or it==9:break
        grad=defaultdict(float)
        # Examine the largest residual coordinates; every chosen column is verified later.
        inds=np.argsort(abs(res))[-min((40000 if mass==20 and size>60000 else 9000),len(res)):]
        rows_by_index=list(rows)
        for j in inds:
            l=rows_by_index[j]
            f=res[j]/(1000*sqrt(weight(l)))
            for k,c in action(l):
                if k not in basis:grad[k]+=c*f
        extra=sorted(grad,key=lambda k:abs(grad[k])*sqrt(weight(k)),reverse=True)
        basis.update(extra[:min(size-len(keys),max(1200,len(keys)))])
    return [[x,y,m,int(round(v*scale/n))] for ((x,y),m),v,n in zip(keys,b,norms) if round(v*scale/n)]
def main():
    if sys.argv[1]=='verify':
        for f in sorted(base.glob('corrector*.gz')):
            with gzip.open(f,'rt') as h:w=json.load(h)
            print(f.name,len(w),*certify(w))
        return
    old=json.loads((base.parent/'scratch30/current_witness.json').read_text())
    first={((x,y),tuple(tuple(p) for p,n in m for _ in range(n))) for ((x,y),m),v in old}
    for mass in map(int,sys.argv[3:]):
        w=search(int(sys.argv[2]),mass,first)
        with gzip.open(base/f'corrector{mass}.gz','wt') as h:json.dump(w,h,separators=(',',':'))
        print('cert',mass,*certify(w),flush=True)
if __name__=='__main__':main()
