from common import *
from scipy import sparse
from scipy.sparse.linalg import splu
from functools import lru_cache
@lru_cache(maxsize=3)
def adjacency(N):
    line=sparse.diags([-np.ones(N-1),-np.ones(N-1)],[-1,1])
    return sparse.kronsum(line,line,format='csc')
class Piece:
    def __init__(self,H,idx,keep):
        self.idx=idx;self.block=H[idx][:,idx]
        U=H[idx][:,keep]
        self.used=np.unique(U.nonzero()[1]);self.U=U[:,self.used].toarray()
    def apply(self,S,diag,z):
        if not len(self.idx):return
        G=splu(self.block+sparse.diags(diag-z,format='csc'))
        S[np.ix_(self.used,self.used)]-=self.U.T@G.solve(self.U.astype(complex))
class Batch:
    def __init__(self,N,lev,sa,V):
        self.N=N;H=adjacency(N);mask=np.zeros((N,N),int)
        h,w=V.shape[1:];axis=1 if lev%2 else 0
        parts=np.split(np.arange(h*w).reshape(h,w),2,axis=axis)
        idx=np.arange(N*N).reshape(N,N)[sa].ravel()
        self.reg=[idx[p.ravel()] for p in parts]
        for j,r in enumerate(self.reg):mask.ravel()[r]=j+1
        self.n=int(np.sqrt(len(V)));v=V.reshape(self.n,self.n,h*w)
        self.wit=[v[:,0][:,parts[0].ravel()],v[0,:][:,parts[1].ravel()]]
        flags=mask.ravel();y,x=H.nonzero();edges=(flags[y]!=flags[x])&(flags[y]!=0)
        mark=np.flatnonzero((np.max(abs(np.indices((N,N))-N//2),axis=0)<=1).ravel())
        self.keep=np.unique(np.r_[y[edges],mark])
        self.inner=sparse.csc_matrix(H[self.keep][:,self.keep]).toarray().astype(complex)
        self.mark=np.searchsorted(self.keep,mark)
        allk=np.isin(np.arange(N*N),self.keep)
        self.ext=Piece(H,np.flatnonzero((flags==0)&~allk),self.keep)
        self.extkeep=flags[self.keep]==0
        self.pieces=[];self.ks=[];self.locals=[]
        for r in self.reg:
            inner=r[~allk[r]];self.pieces.append(Piece(H,inner,self.keep))
            self.locals.append((np.flatnonzero(allk[r]),np.flatnonzero(~allk[r])))
            self.ks.append(np.searchsorted(self.keep,r[allk[r]]))
        self.src=np.zeros(len(self.keep));self.src[self.mark[4]]=1.
    def __call__(self,full,z):
        K=len(self.keep);S=self.inner.copy()
        S.flat[::K+1]=np.where(self.extkeep,full.ravel()[self.keep],0)-z
        self.ext.apply(S,full.ravel()[self.ext.idx],z)
        tables=[]
        for wit,part,ks,(lk,li) in zip(self.wit,self.pieces,self.ks,self.locals):
            sub=[]
            for field in wit:
                A=np.zeros_like(S);A[ks,ks]=field[lk]
                part.apply(A,field[li],z);sub.append(A)
            tables.append(sub)
        out=[]
        for A in tables[0]:
            base=S+A
            for B in tables[1]:
                g=la.solve(base+B,self.src,assume_a='sym',check_finite=False)[self.mark]
                out.append(g[4].imag-z.imag*np.vdot(g,g).real)
        return np.array(out)
if __name__=='__main__':
    import envtree as et
    old,_=et.initial(4,.3,'response',10)
    for lev in range(1,10):
        v=et.combine(old[lev-1][0],2 if lev%2 else 1)
        f,q,d=et.probes(old,lev,v,.3,4,32)
        g,qq,dd=et.probes(old,lev,v,.3,4,32,calculator=Batch)
        err=abs(f-g).max();print(lev,err,flush=True)
        assert err<1e-9 and q==qq and d==dd
