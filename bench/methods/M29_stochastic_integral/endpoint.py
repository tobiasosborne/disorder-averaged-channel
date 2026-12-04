"""Static endpoint of the interpolation. Independent MLMC differences, paired within each level."""
from pathlib import Path
import ctypes as ct
import sys,time
import numpy as np
from scipy.special import jv
from functools import lru_cache
sys.path.insert(0,str(Path('../../common').resolve()))
import anderson
ptr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib=ct.CDLL(str(Path('propagate.so').resolve()))
lib.propagate.argtypes=[ct.c_int]*4+[ptr,ct.c_double,ptr,ptr]
lib.propagate.restype=None
@lru_cache(maxsize=256)
def coeff(times,scale):
    z=max(times)*scale
    # exponential contour at fixed mu; sum of omitted Bessel coefficients < 1e-13
    mu=min(1.,(95/max(z,1))**(1/3))
    order=int(np.ceil((z*np.sinh(mu)+np.log(2e13/(1-np.exp(-mu))))/mu))
    k=np.arange(order+1)
    c=np.array([2*jv(k,scale*t)*(-1.)**(k//2) for t in times])
    c[:,0]*=.5
    return c
def evolve(v,times,scale):
    c=coeff(tuple(times),scale)
    ans=np.empty((len(times),3))
    lib.propagate(len(v),c.shape[1]-1,len(times),10,np.ascontiguousarray(v),scale,c,ans)
    return ans
def main():
    dist,W,level,batch=sys.argv[1:]
    W,level,batch=map(int,(W,level,batch))
    hard=dist=='uniform'
    times=[64.] if hard else [.25,.5,1.,2.,4.,8.,16.,32.,64.]
    count=([4096,512,128] if hard else [512,96,32])[level]
    batches=([16,8,8] if hard else [4,4,4])[level]
    L=[16,32,86][level]
    rng=np.random.default_rng([729843,W,level,batch,int(hard)])
    start=time.monotonic()
    draws=[]
    for i in range(count//batches):
        v=anderson.sample_potential((2*L+1,)*2,W,rng,dist)
        scale=4+(W/2 if hard else np.ceil(np.max(abs(v))*2)/2)
        x=evolve(v,times,scale)
        if level:
            off=L-[16,32][level-1]
            x-=evolve(v[off:-off,off:-off],times,scale)
        draws.append(x)
    np.savez(f'data/end_{dist}_{W}_{level}_{batch}.npz',x=draws,times=times,wall=time.monotonic()-start)
if __name__=='__main__': main()
