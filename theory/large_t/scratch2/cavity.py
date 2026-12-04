"""Coupled centered-box spectral averages. Unit sigma, h=1/sigma.
Output columns are four plateau estimators, then standard errors."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import splu
from scipy.special import ndtr,ndtri
import sys,time,os
sigma=float(os.environ.get("PLATEAU_SIGMA","21"))
class Box:
    def __init__(self,l):
        self.l=l
        self.n=n=(2*l+1)**2
        k=2*l+1
        self.o=o=n//2
        self.nb=np.array([o-1,o+1,o-k,o+k])
        self.b=np.zeros(n)
        self.b[self.nb]=1/sigma
        a=np.full(n-1,-1/sigma)
        a[k-1::k]=0
        self.H=diags([np.ones(n),a,a,np.full(n-k,-1/sigma),np.full(n-k,-1/sigma)],[0,-1,1,-k,k],format='csc')
        # Decouple the root while retaining the matrix shape.
        for j in [o,*self.nb]:
            ix=np.arange(self.H.indptr[j],self.H.indptr[j+1])
            rows=self.H.indices[ix]
            self.H.data[ix[(rows==o)^(j==o)]]=0
        self.H.eliminate_zeros()
        self.r=np.maximum.outer(np.abs(np.arange(k)-l),np.abs(np.arange(k)-l)).ravel()
    def calc(self,v,E):
        self.H.setdiag((v-E).ravel())
        w=splu(self.H,permc_spec='COLAMD',diag_pivot_thresh=0.05).solve(self.b)
        if np.max(abs(self.H @ w-self.b))>2e-8*(1+np.max(abs(w))):
            raise ArithmeticError('large backward residual')
        loc=E+sum(w[self.nb])/sigma
        w[self.o]=1
        w*=w
        z=np.exp(-loc*loc/2)/np.sqrt(2*np.pi)/w.sum()
        return z*np.array([1.,w[self.nb].mean(),w[self.r>3].sum(),w[self.r>10].sum()])

def main():
    lo,hi,n,seed=map(int,sys.argv[1:5])
    uniform=len(sys.argv)>5
    fine=Box(hi)
    coarse=Box(lo) if lo else None
    K=5 if uniform else 9
    rng=np.random.default_rng(seed)
    sums=np.zeros((2,4))
    t=time.monotonic()
    for i in range(1,n+1):
        if not uniform and rng.random()<.9:
            E=ndtri(ndtr(-K)+(ndtr(K)-ndtr(-K))*rng.random())
        else:E=rng.uniform(-K,K)
        q=.9*np.exp(-E**2/2)/(np.sqrt(2*np.pi)*(ndtr(K)-ndtr(-K)))+.1/(2*K)
        if uniform:q=1/(2*K)
        v=rng.normal(size=(2*hi+1,2*hi+1))
        f=fine.calc(v,E)
        if coarse:
            pad=hi-lo
            f-=coarse.calc(v[pad:-pad,pad:-pad],E)
        f/=q
        sums[0]+=f
        sums[1]+=f*f
        if i in (2,8,32,64,128,256,512,1024,2048,4096,8192) or i==n:
            mu=sums[0]/i
            se=np.sqrt(np.maximum(0,(sums[1]/i-mu**2)/(i-1)))
            print(lo,hi,i,*mu,*se,'secs',time.monotonic()-t,flush=True)
main()
