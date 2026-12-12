"""Exploratory floating-point optimization only. Seek a short reflection-even launch."""
import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import expm_multiply
r=20
s=2*r+1
H=lil_matrix((s*s,s*s),dtype=complex)
for y in range(s):
    for x in range(-r,r+1):
        p=y*s+r+x
        if x<r:H[p+1,p]=1
        if y+1<s:H[p+s,p]=np.exp(2j*np.pi*x/3)
H=(H+H.getH()).tocsr()
for l in [1,2,4,8,16]:
    N=2*(l+1)
    init=np.zeros((s*s,N))
    for k in range(N):
        y,x=divmod(k,l+1)
        init[y*s+r+x,k]=init[y*s+r-x,k]=2**(-0.5) if x else 1
    for t in [1,1.5,2,2.5,3]:
        wf=expm_multiply(1j*t*H,init)
        d=wf.conj().T@(wf*np.tile(np.arange(-r,r+1),s)[:,None])
        v,W=np.linalg.eigh(d)
        print(l,t,v[-1],v[-1]-4*t**3/75,(W[:,-1]*np.sign(W[0,-1].real)).round(2) if l<=8 else '')
