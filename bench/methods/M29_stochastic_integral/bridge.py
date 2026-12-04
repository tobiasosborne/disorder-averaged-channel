"""Pathwise split literal Eqs. (18,24) versus positive static sampling, same Dirichlet graph."""
import numpy as np
from scipy.linalg import expm
from pathlib import Path
import time,sys,csv
def graph(n):
    T=np.diag(-np.ones(n-1),1);T=T+T.T
    return np.kron(np.eye(n),T)+np.kron(T,np.eye(n))
def sample(W,t,nsamp=2048,n=3):
    H=graph(n);N=n*n; center=N//2
    z=W*t/np.sqrt(12); steps=(16,32,64)
    U=[expm(-1j*H*t/(2*l)) for l in steps]
    rng=np.random.default_rng([9824,W,int(4*t)])
    rng2=np.random.default_rng([8824,W,int(4*t)])
    def static():
        dop=rng2.normal(0,W/np.sqrt(12),(nsamp,N))
        vals,vecs=np.linalg.eigh(H[None,:,:]+dop[:,None,:]*np.eye(N))
        return 1-abs(np.sum(vecs[:,center,:]**2*np.exp(-1j*t*vals),axis=1))**2
    start=time.monotonic();exact=static(); stwall=time.monotonic()-start
    batch=32;data=[];start=time.monotonic()
    for _ in range(nsamp//batch):
        noise=rng.normal(size=(batch,64,N))/8
        noise-=noise.mean(axis=1,keepdims=True)
        chunk=[]
        for l,u in zip(steps,U):
            inc=noise.reshape(batch,l,-1,N).sum(axis=2)
            rho=np.zeros((batch,N,N),complex);rho[:,center,center]=1
            attenuation=np.exp(-(z*z/l)*(1-np.eye(N)))
            for dz in inc.transpose(1,0,2):
                rho=u@rho@u.conj().T
                rho*=attenuation*np.exp(z*(dz[:,:,None]-dz[:,None,:]))
                rho=u@rho@u.conj().T
            chunk.append(1-rho[:,center,center].real)
        data.append(np.stack(chunk,axis=1))
    arr=np.concatenate(data)
    wall=time.monotonic()-start
    np.savez(f'data/bridge_{W}_{t:g}.npz',x=arr,static=exact,wall=wall,staticwall=stwall)
if __name__=='__main__':
    W=int(sys.argv[1])
    for t in [.5,1,2,4]:sample(W,t)
