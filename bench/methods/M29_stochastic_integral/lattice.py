"""Fixed point sets for the uniform endpoint. No confidence level for this integration."""
from endpoint import evolve
import numpy as np
from scipy.stats import qmc
import sys,time
def flip(i):
    return int(format(i,'032b')[::-1],2)
def cubature(W,level):
    L=[16,32,86][level];n=2*L+1;N=[4096,512,128][level];side=2*L+1
    x,y=np.indices((n,n));x=x.ravel()-L;y=y.ravel()-L
    order=np.lexsort((y,x,x*x+y*y,np.maximum(abs(x),abs(y))))
    rng=np.random.default_rng(952245)
    # Per-index offsets and multipliers invariant under enlarging the spatial square.
    coeff=rng.integers(0,2**32,(n*n,2),dtype=np.uint32)
    shift,multiplier=coeff.T;multiplier=multiplier|np.uint32(1)
    ns=1024
    sob=(qmc.Sobol(ns,scramble=False,bits=32).random_base2(int(np.log2(N)))*2**32).astype(np.uint32)
    vals=[];start=time.monotonic()
    for i in range(N):
        a=multiplier*np.uint32(flip(i))+shift
        a[:ns]=sob[i]^shift[:ns]
        v=np.empty(n*n);v[order]=W*((a.astype(float)+.5)/2**32-.5);v=v.reshape(n,n)
        p=evolve(v,[64.],4+W/2.)[0]
        if level:
            off=L-[16,32][level-1]
            p-=evolve(v[off:-off,off:-off],[64.],4+W/2.)[0]
        vals.append(p)
    np.savez(f'data/lattice_{W}_{level}.npz',x=vals,wall=time.monotonic()-start)
if __name__=='__main__':cubature(*map(int,sys.argv[1:]))
