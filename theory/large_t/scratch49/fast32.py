"""Large-patch grids by Chebyshev moment matching and a uniform-grid Cauchy sum."""
from common import *
from grid32 import fast,lib
from fastprobes import Batch
from scipy import fft
from functools import lru_cache
import envtree as et
import safeguard as sg
@lru_cache(maxsize=3)
def setup(a,b):
    M=int(np.ceil(64/b));step=32/M;origin=-16+step/2
    u=np.arcsinh(b/a)
    K=int(np.ceil(np.log(2e21/(b*(-np.expm1(-u))))/u))
    L=fft.next_fast_len(K+1,real=True);K=L-1
    x=a*np.cos(np.pi*(np.arange(L)+.5)/L)
    idx=np.rint((x-origin)/step).astype(int);lo=int(idx.min());hi=int(idx.max())
    eps=(origin+idx*step-x)/b;idx-=lo
    bins=hi-lo+1;length=fft.next_fast_len(M+bins-1)
    # Circular convolution without wraparound collisions on the requested outputs.
    offsets=np.arange(-hi,M-lo)
    d=-step*offsets-1j*b
    kernels=[]
    ker=1/d
    for p in range(40):
        arr=np.zeros(length,complex);arr[offsets%length]=ker
        kernels.append(fft.fft(arr));ker=ker*(b/d)
    return K,idx,eps,lo,bins,length,M,kernels
def grid(v,b,ids=None):
    if b==.3:return fast(v,b,ids)
    a=4*np.ceil((4+np.max(abs(v)))/4)
    K,idx,eps,lo,bins,length,M,kernels=setup(a,b)
    mom=np.empty((9,K+1));lib.moments(len(v),K,a,np.ascontiguousarray(v),mom)
    # Unnormalized DCT-III is m0 + 2 sum_{k>0} m_k cos(k theta_l).
    coeff=fft.dct(mom,type=3,axis=-1)/(K+1)
    freq=np.zeros((9,length),complex)
    for kernel in kernels:
        binsums=np.stack([np.bincount(idx,weights=row,minlength=bins) for row in coeff])
        freq+=fft.fft(binsums,n=length,axis=-1)*kernel
        coeff*=eps
    G=fft.ifft(freq,axis=1)[:,(np.arange(M)-lo)%length]
    if ids is not None:G=G[:,ids]
    return np.mean(G[4].imag-b*np.sum(abs(G)**2,axis=0))*32/np.pi
def run(n,b,mode):
    sg.obs=grid;sg.probes=lambda *args:et.probes(*args,calculator=Batch)
    sg.run_safe(32,n,b,mode)
if __name__=='__main__':
    if sys.argv[1]=='check':
        v=2.309*np.random.default_rng(49182).normal(size=(32,32))
        for b in tree_b:
            m=int(np.ceil(64/b))
            for ix in [None,np.array([1,m//4,m//2,3*m//4,m-1])]:
                t=time.process_time();x=grid(v,b,ix);cost=time.process_time()-t;y=obs(v,b,ix)
                print(b,x,y,abs(x-y),cost,flush=True);assert abs(x-y)<1e-10
    else:
        n=int(sys.argv[1]);b=float(sys.argv[2])
        for mode in sys.argv[3:]:
            run(n,b,mode)
