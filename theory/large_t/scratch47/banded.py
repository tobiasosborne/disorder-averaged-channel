"""Repeat the cap-four response and matched comparison by direct banded solves."""
from time import perf_counter
import numpy as np
from scipy.linalg import solve_banded
import patch,pilot
def evaluate(V,b,ids):
    w=len(V);N=w*w;c=w//2;origin=c*w+c
    rows=np.arange(N)//w
    H=np.zeros((2*w+1,N),dtype=complex,order='F')
    H[0,w:]=-1;H[-1,:-w]=-1
    H[w-1,1:]=-(rows[:-1]==rows[1:]).astype(float)
    H[w+1,:-1]=H[w-1,1:]
    src=np.zeros(N);src[origin]=1.
    keep=(abs(rows-c)<=1)&(abs(np.arange(N)%w-c)<=1)
    m=int(np.ceil(64/b))
    val=0.
    for j in ids:
        E=-16+(j+.5)*32/m
        H[w]=V.ravel()-E-1j*b
        g=solve_banded((w,w),H,src,check_finite=False)
        val+=b*np.vdot(g[~keep],g[~keep]).real
    return (32/np.pi)*val/len(ids)

if __name__=='__main__':
    pilot.evaluate=evaluate
    for b in patch.heights:
        t=perf_counter()
        pilot.run(4,b)
        print("combined seconds",perf_counter()-t,flush=True)
