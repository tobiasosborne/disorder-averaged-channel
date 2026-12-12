"""Referee: FLOATING-POINT and SAMPLED sanity check of 10A (decides nothing).
Patch [-26,26]x[0,52], K = -A_phi + lam*diag(v), U(u) = exp(-iuK), d(u) = <X>_u - <X>_0."""
import numpy as np
from scipy.sparse import lil_matrix, diags
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(1059)
r=26; s=2*r+1
def build(alpha):
    H=lil_matrix((s*s,s*s),dtype=complex)
    for y in range(s):
        for x in range(-r,r+1):
            p=y*s+r+x
            if x<r: H[p+1,p]=1
            if y+1<s: H[p+s,p]=np.exp(2j*np.pi*alpha*x)
    return (H+H.getH()).tocsr()
om=np.exp(2j*np.pi/3)
row0=[43,21,-17,-37,-19,9,19,11,-1]
row1=[(19,13),(-1,10),(5,-11),(-17,-11),(-3,-6),(-6,9),(11,7),(6,2),(3,-5)]
psi=np.zeros(s*s,dtype=complex)
for x in range(-8,9):
    psi[0*s+r+x]=row0[abs(x)]
    a,b=row1[abs(x)]; psi[1*s+r+x]=a+b*om
psi/=np.sqrt(9986)
print('norm',np.linalg.norm(psi))
X=np.tile(np.arange(-r,r+1),s).astype(float)
for alpha in (1/3,-1/3):
    A=build(alpha)
    for u in (1.0,2.0,3.2):
        w=expm_multiply(-1j*u*(-A),psi)
        print('alpha=%+.4f u=%.1f clean d=%.6f  d/u^2=%.5f'%(alpha,u,np.sum(X*abs(w)**2)-np.sum(X*abs(psi)**2),(np.sum(X*abs(w)**2))/u**2))
A=build(1/3)
for lam in (.2,):
    for u in (2.0,3.2):
        vals=[]
        for k in range(200):
            v=rng.standard_normal(s*s)
            w=expm_multiply(-1j*u*(-A+lam*diags(v)),psi)
            vals.append(np.sum(X*abs(w)**2))
        vals=np.array(vals)
        print('SAMPLED lam=%.2f u=%.1f mean d=%.4f +- %.4f (200 samples); theorem floors: %.4f'%(lam,u,vals.mean(),vals.std()/np.sqrt(len(vals)),1.35 if u==2 else u*u/25))
