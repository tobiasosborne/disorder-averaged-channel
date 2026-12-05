"""Equivalent full midpoint grids evaluated from launch-column Chebyshev moments."""
from common import *
import ctypes
from functools import lru_cache
lib=ctypes.CDLL(str(D/'moments32.so'))
ptr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.moments.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_double,ptr,ptr]
lib.moments.restype=None
@lru_cache(maxsize=3)
def weights(a,b):
    # Used only at b=.3 in production.
    m=int(np.ceil(64/b));w=(-16+32*(np.arange(m)+.5)/m+1j*b)/a
    s=np.sqrt(w*w-1);s=np.where(abs(w+s)>1,s,-s)
    q=1/(w+s);u=np.arcsinh(b/a)
    K=int(np.ceil(np.log(2/(b*(-np.expm1(-u))*1e-13))/u))
    z=np.empty((K+1,m),complex)
    z[0]=-1/(a*s);z[1]=2*z[0]*q
    for i in range(2,K+1):z[i]=z[i-1]*q
    return K,np.ascontiguousarray(z.real),np.ascontiguousarray(z.imag)
def fast(v,b,ids=None):
    if b!=.3:return obs(v,b,ids)
    a=4*np.ceil((4+np.max(abs(v)))/4)
    K,cr,ci=weights(a,b);mom=np.empty((9,K+1))
    lib.moments(len(v),K,a,np.ascontiguousarray(v),mom)
    re=mom@cr;im=mom@ci
    if ids is not None:re=re[:,ids];im=im[:,ids]
    return np.mean(im[4]-b*(re*re+im*im).sum(0))*32/np.pi
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='check':
        r=np.random.default_rng(49190)
        for N in [16,32]:
            a=2.309*r.normal(size=(N,N));y=fast(a,.3);e=obs(a,.3)
            print(N,y,e,abs(y-e));assert abs(y-e)<2e-12
    else:
        n=int(mode);N=32;b=.3
        r=np.random.default_rng(47909+n+round(100*b));M=int(sys.argv[2])
        t=time.process_time();ar=[fast(2.309*r.normal(size=(N,N)),b) for i in range(M)]
        cache=D/f'plain_{N}_{n}_{b}.npz'
        if cache.exists():
            old=np.load(cache)['a'];k=min(M,len(old))
            assert abs(old[:k]-ar[:k]).max()<2e-11
            if len(old)>M:sys.exit(0)
        temp=cache.with_suffix('.tmp.npz');np.savez(temp,a=ar);temp.replace(cache)
        print(n,M,time.process_time()-t)
