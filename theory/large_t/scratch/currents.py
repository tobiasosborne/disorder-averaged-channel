"""One exact-support amplitude on an 11 by 11 patch, by currents and inclusion-exclusion."""
import itertools
from math import factorial
import numpy as np
from scipy.special import jv
from scipy.linalg import eigh
from scipy.stats import qmc
# Walks visiting each of the 8 perimeter sites around a plaquette block, plus its exit.
sites=[(4,4),(5,4),(6,4),(6,5),(6,6),(5,6),(4,6),(4,5),(7,6)]
edges=[(i,(i+1)%8) for i in range(8)]+[(4,8)]
k=len(sites);root=8
B=np.zeros((k,len(edges)),int)
for j,(v,w) in enumerate(edges):B[v,j]=1;B[w,j]=-1
V=np.array([.6,-.3,1.1,-.8,.4,-1.6,.9,-.05,-.4])
t=2.3
exact=0j
for bits in itertools.product((0,1),repeat=k-2):
    keep=np.array((1,)+bits+(1,),bool)
    A=np.diag(V)
    for v,w in edges:A[v,w]=A[w,v]=-1.
    e,u=eigh(A[np.ix_(keep,keep)])
    exact+=(-1)**(k-keep.sum())*(u[-1]*u[0])@np.exp(-1j*t*e)
print('direct exact-support amplitude',exact)
def current(xs):
    a=xs/np.sum(xs,axis=1)[:,None]
    coeff=np.zeros(len(a),complex)
    for removed in range(8):
        tree=[j for j in range(len(edges)) if j!=removed]
        # All edges of the tree point towards 8. Subtree equations fix their signs.
        seen={root};orient=np.zeros(len(edges),int)
        while len(seen)<k:
            for j in tree:
                v,w=edges[j]
                if v in seen and w not in seen:orient[j]=-1;seen.add(w)
                if w in seen and v not in seen:orient[j]=1;seen.add(v)
        q=-B@orient;q[0]+=1;q[-1]-=1
        f=np.zeros(len(edges),int)
        f[tree]=np.rint(np.linalg.solve(B[:-1,tree],q[:-1])).astype(int)
        # Unique free integer current on the 8-edge cycle.
        terms=np.zeros(len(a),complex)
        for l in range(-5,6):
            flux=f.copy();flux[:8]+=l
            val=np.full(len(a),1j**int(flux.sum()))
            for j,(v,w) in enumerate(edges):
                val=val*jv(flux[j],2*t*np.sqrt(a[:,v]*a[:,w]))
            terms+=val
        coeff+=np.exp(np.log(a)@q/2)*terms
    return (1j*t)**(k-1)/factorial(k-1)*np.mean(np.exp(-1j*t*(a@V))*coeff)
out=[current(-np.log(qmc.Sobol(k,scramble=True,seed=s).random_base2(13))) for s in range(8)]
print('currents scrambled simplex mean, SE(real,imag)',np.mean(out),np.std(np.real(out),ddof=1)/np.sqrt(8),np.std(np.imag(out),ddof=1)/np.sqrt(8))
