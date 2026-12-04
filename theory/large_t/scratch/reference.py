"""Finite-volume Gaussian escape and diagonal ensemble. Open squares, iid samples."""
import numpy as np
from scipy.linalg import eigh

for L, samples in [(23,96),(33,64),(41,32)]:
    rng=np.random.default_rng(81471+L)
    i=np.arange(L*L).reshape(L,L)
    H=np.zeros((L*L,L*L))
    for a,b in [(i[1:],i[:-1]),(i[:,1:],i[:,:-1])]:
        H[a,b]=H[b,a]=-1
    mask=np.max(abs(np.indices((L,L))-L//2),axis=0).ravel()>10
    times=np.array([4,8,16,32,64,256,1024])
    values=[]
    for _ in range(samples):
        np.fill_diagonal(H,2.309*rng.normal(size=L*L))
        E,U=eigh(H,driver='evd',check_finite=False)
        Uo=U[L*L//2,:]
        v=U[mask,:]*Uo
        values.append([*np.sum(abs(v@np.exp(-1j*E[:,None]*times))**2,axis=0),
                       np.sum(v*v)])
    v=np.array(values)
    print(L,samples,times,'then diagonal',flush=True)
    print('mean',v.mean(axis=0),'se',v.std(axis=0,ddof=1)/np.sqrt(samples),flush=True)
