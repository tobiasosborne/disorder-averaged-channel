"""Finite-volume experiment, positive recombination on translated rectangles."""
from pathlib import Path
import sys,time
import numpy as np
from scipy import linalg,special,optimize
D=Path(__file__).parent
heights=np.array([.3,.1,.03])
def hopping(w,h):
    ax=np.diag(np.ones(w-1),1)
    ay=np.diag(np.ones(h-1),1)
    return -np.kron(np.eye(h),ax+ax.T)-np.kron(ay+ay.T,np.eye(w))

def sample(V,grid=False, radii=(1,)):
    side=len(V)
    H=hopping(side,side)
    H.flat[::len(H)+1]=V.ravel()
    e,u=linalg.eigh(H,driver="evd",check_finite=False)
    y,x=np.indices(V.shape)
    o=(side//2)*side+side//2
    z=u[o]
    out=[]
    for r in radii:
        keep=(np.maximum(abs(x-side//2),abs(y-side//2))<=r).ravel()
        marks=u[keep]*z
        if not grid:
            db=(e[:,None]-e[None,:])**2
            gram=marks.T@marks
            out.append([1-np.sum(gram/(1+db/(2*b)**2)) for b in heights])
        else:
            vals=[]
            for b in heights:
                m=int(np.ceil(64/b))
                step=32/m
                E=-16+(np.arange(m)+.5)*step
                resol=1/(e[:,None]-E-1j*b)
                integ=(z*z)@resol.imag-b*np.sum(abs(marks@resol)**2,axis=0)
                vals.append(step/np.pi*integ.sum())
            out.append(vals)
    return np.array(out)
def reference():
    rng=np.random.default_rng(47001)
    arr=np.array([sample(2.309*rng.normal(size=(16,16)),radii=(0,1)) for _ in range(4096)])
    np.save(D/'ref.npy',arr)
    pairs=[]
    for i in range(128):
        V=2.309*rng.normal(size=(24,24))
        pairs.append(sample(V,radii=(0,1))-sample(V[4:-4,4:-4],radii=(0,1)))
    np.save(D/'volume.npy',pairs)

def features(V,n,mode):
    # Polynomials of bounded transforms of patch data. Changes probes at each scale.
    m,h,w=V.shape
    if mode=='bulk':
        q=np.mean(np.tanh(V/2.309),axis=(1,2))
        return np.polynomial.chebyshev.chebvander(q,n-1)
    # Local terms in the first two spectral moments and edge differences.
    X=np.tanh(V/2.309)
    blocks=[X[:,:,w//2].mean(1), X[:,h//2,:].mean(1), X[:,h//2,w//2],
            (X**2).mean((1,2))]
    if w>1: blocks.append(np.tanh(((V[:,:,1:]-V[:,:,:-1])**2).mean((1,2))/10))
    if h>1: blocks.append(np.tanh(((V[:,1:,:]-V[:,:-1,:])**2).mean((1,2))/10))
    blocks.extend([X[:,0,:].mean(1),X[:,-1,:].mean(1),X[:,:,0].mean(1),X[:,:,-1].mean(1)])
    feats=[np.ones(m)]
    for k in range(1,n):
        for q in blocks: feats.append(q**k)
        if len(feats)>=n: break
    return np.column_stack(feats[:n])

def tree(n,mode):
    v,weights=special.roots_hermitenorm(n)
    V=(2.309*v).reshape(-1,1,1)
    weights=weights/np.sqrt(2*np.pi)
    records=[]
    for lev in range(1,9):
        old=len(weights)
        V=np.concatenate([np.repeat(V,old,axis=0),np.tile(V,(old,1,1))],axis=2 if lev%2 else 1)
        weights=np.outer(weights,weights).ravel()
        if lev==8: break
        A=features(V,n,mode)
        # Work in orthonormal coordinates on the numerically independent test columns.
        U,s,_=np.linalg.svd(A,full_matrices=False)
        B=U[:,s>1.e-11*s[0]].T
        objective=np.sin((np.arange(len(V))+1)**2*(lev+np.sqrt(2)))
        res=optimize.linprog(objective,A_eq=B,b_eq=B@weights,bounds=(0,None),method='highs-ds',
            options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
        assert res.success,res.message
        use=res.x>1e-12
        diff=np.max(np.abs(A[use].T@res.x[use]-A.T@weights))
        records.append([len(V),int(use.sum()),diff])
        assert diff<1e-8 and use.sum()<=n
        weights=res.x[use]/res.x[use].sum()
        V=V[use]
    return V,weights,records

def run(n,mode):
    V,w,records=tree(n,mode)
    rng=np.random.default_rng(47011+n)
    Z=np.array([sample(v,True)[0] for v in V])
    # Same energy nodes for the uncompressed i.i.d. rule, same number of root fields.
    plain=np.array([sample(2.309*rng.normal(size=(16,16)),True)[0] for _ in V])
    ed=np.array([sample(v)[0] for v in V])
    np.savez(D/f'patch_{mode}_{n}.npz',tree=w@Z,plain=plain,records=records,ed=w@ed,
        root=len(V),maxgrid=abs(Z-ed).max(axis=0))
    print(mode,n,len(V),w@Z,plain.mean(0),flush=True)

if __name__=='__main__':
    if sys.argv[1]=='ref': reference()
    else:
        for n in (4,8,16):
            for mode in ('bulk','surface'):run(n,mode)
