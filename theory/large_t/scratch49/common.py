import os,sys,time,itertools
from pathlib import Path
import numpy as np
from scipy import linalg as la, special
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'scratch47'))
import patch
row_b=(.5,.15,.05)
tree_b=(.3,.1,.03)
def spectrum(V):
    N=len(V)
    H=patch.hopping(N,N)
    H.flat[::N*N+1]=V.ravel()
    e,u=la.eigh(H,driver='evd',check_finite=False)
    o=N//2
    marks=u.reshape(N,N,-1)[o-1:o+2,o-1:o+2].reshape(9,-1)*u[o*N+o]
    return e,marks
def analytic(V,bs):
    e,t=spectrum(V)
    gram=t.T@t
    gap=(e[:,None]-e)**2
    return np.array([1-np.sum(gram/(1+gap/(2*b)**2)) for b in bs])
def obs(V,b,ids=None):
    e,t=spectrum(V)
    m=int(np.ceil(64/b))
    if ids is None:ids=np.arange(m)
    E=-16+(ids+.5)*(32/m)
    s=1/(e[:,None]-E-1j*b)
    return 32/np.pi*np.mean(t[4]@s.imag-b*np.sum(abs(t@s)**2,axis=0))
def plain(N,b,q,seed):
    rng=np.random.default_rng(seed)
    m=int(np.ceil(64/b))
    f,r=divmod(q,m)
    a=[obs(2.309*rng.normal(size=(N,N)),b) for i in range(f)]
    if r:
        ids=(np.floor(np.arange(r)*m/r).astype(int)+rng.integers(m))%m
        last=obs(2.309*rng.normal(size=(N,N)),b,ids)
    else:last=0.
    return (sum(a)+r/m*last)/(f+r/m),a,last
def reference(N):
    rng=np.random.default_rng(49100+N)
    a=[analytic(2.309*rng.normal(size=(N,N)),row_b) for i in range(4096)]
    np.save(D/f'ref{N}.npy',a)
    print(N,np.mean(a,axis=0),np.std(a,axis=0,ddof=1)/64,flush=True)
def paired():
    rng=np.random.default_rng(49224)
    p=[]
    for i in range(192):
        v=2.309*rng.normal(size=(24,24))
        a=analytic(v,row_b)
        p.append([a-analytic(v[k:-k,k:-k],row_b) for k in (6,4)])
    np.save(D/'pairs.npy',p)
if __name__=='__main__':
    if sys.argv[1]=='pair':paired()
    else:reference(int(sys.argv[1]))
