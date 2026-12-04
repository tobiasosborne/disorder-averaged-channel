"""Finite-volume Gaussian chain. Units J=1. One independent chain per block."""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from pathlib import Path
w=float(sys.argv[1])
rng=np.random.default_rng(16777+int(1000*w))
n=1024
ds=np.array([3,5,8,12,16,24,32])
logs=np.arange(-1,21.01,.25)
blocks=[]
for sample in range(32):
    energies,vec=eigh_tridiagonal(rng.normal(0,w,n),-np.ones(n-1),lapack_driver='stemr')
    block=np.zeros((len(ds),len(logs)+1))
    for root in range(128,865,8):
        keep=np.flatnonzero(abs(vec[root])>1.e-14/np.sqrt(n))
        u=vec[:,keep]
        coeff=u[root]
        e=energies[keep]
        a,b=np.triu_indices(len(e),1)
        gaps=e[b]-e[a]
        # Half-line Gram, accumulated from right to left over disjoint slabs.
        upper=n
        gram=np.zeros((len(e),len(e)))
        rows=[]
        for i in reversed(range(len(ds))):
            lower=root+ds[i]
            slab=u[lower:upper]
            gram+=slab.T@slab
            upper=lower
            diag=np.sum(coeff**2*np.diag(gram))
            block[i,0]+=diag
            rows.append(2*coeff[a]*coeff[b]*gram[a,b])
        rows=np.array(rows)[::-1]
        sig=np.any(abs(rows)>1.e-29,axis=0)
        block[:,1:]+=rows[:,sig]@np.sinc(gaps[sig,None]*np.exp(logs)/np.pi)
    block[:,1:]+=block[:,0,None]
    blocks.append(block/len(range(128,865,8)))
np.savez(Path(__file__).parent/f'run{w}.npz',blocks=blocks,logs=logs,ds=ds)
