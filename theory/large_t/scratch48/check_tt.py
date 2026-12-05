"""3x3 finite-Galerkin code check against direct fibre diagonalization."""
from itertools import product
from math import sqrt

import numpy as np
from scipy.linalg import eigh

from tt import W, adjacency, add, apply, diagnostics, geometry, local_adapt, round_tt

sites=geometry(1,'snake')
d=2
dims=[d]*len(sites)
n=len(sites)
o=sites.index((0,0))
A=np.zeros((n,n))
for a,b in adjacency(sites):
    A[a,b]=A[b,a]=1.
v,basis=eigh(np.array([[0.,1.],[1.,0.]]))

initial=[np.eye(1,2*d,k=d if s==(0,0) else 0).reshape(1,-1,1) for s in sites]
from tt import operator
mpo=operator(sites,dims)
step=1/16
cs=[initial]
for j in range(6):
    nxt,err,_=round_tt(apply(mpo,cs[-1],step/(j+1),64_000_000),1e-13,512)
    assert err<1e-12
    cs.append(nxt)
psi,jump,_=round_tt(add(cs),1e-12,512)
assert jump<1e-11
alt=[x.copy() for x in psi]
local_loss,_=local_adapt(alt,dims,1e-3)

def measure(cores):
    e2=0.
    one2=0.
    measured=diagnostics(cores,dims)[2]
    vacuum_weights=[]
    for inds in product(range(2),repeat=n):
        ev,U=eigh(-A+W*np.diag(v[list(inds)]))
        u=U@(U[o,:]*np.exp(-1j*step*ev))
        u*=np.prod(basis[0,list(inds)])
        approximant=np.zeros(n,dtype=complex)
        for k,pos in enumerate(sites):
            acc=np.ones(1,dtype=complex)
            for i,c in enumerate(cores):
                block=c[:,d:,:] if i==k else c[:,:d,:]
                acc=acc@np.einsum('amr,m->ar',block,basis[:,inds[i]]*np.array([1.,1j]))
            approximant[k]=acc[0]*1j**(sum(pos)%2)
        e2+=float(np.sum(abs(approximant-u)**2))
        one2+=float(np.sum(abs(approximant)**2))
    print('float fibre distance',sqrt(e2),'sector norm2',one2,'full norm2',measured,
          'charge leakage estimate',max(0.,measured-one2))
    return sqrt(e2)

assert measure(psi)<2e-7
print('float local projection allowance',local_loss)
assert measure(alt)<2e-7+local_loss
