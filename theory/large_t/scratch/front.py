"""Airy front, Gaussian perturbations on open Z^2 patches, and clean Bessel check."""
import numpy as np
from scipy.special import airy,jv
from scipy.sparse import diags,kronsum
from scipy.sparse.linalg import expm_multiply
A,A1,*_=airy(0.)
I=A1**2
c=2*A*A-4*I**2
print('Airy integral, second coefficient',I,c)
for t in [8,16,32,64,256,1024,8192]:
    m=2*t
    n=np.arange(m,m+int(30*t**(1/3))+10)
    Q=np.sum(jv(n,2*t)**2)
    clean=4*Q*(1-Q)
    print('clean t escape second scaled',t,clean,t**(2/3)*(clean-4*I/t**(1/3)))
    if t>32:
        continue
    L=2*(m+int(9*t**(1/3)))+1
    n=L**2
    cen=L//2
    outside=np.max(abs(np.indices((L,L))-cen),axis=0).ravel()>=m
    h=diags([np.ones(L-1),np.ones(L-1)],[-1,1])
    S=1j*t*kronsum(h,h,format='csr')
    ini=np.zeros(n,dtype=complex);ini[n//2]=1
    rng=np.random.default_rng(535+t)
    v=[]
    for _ in range(24):
        sigma=t**(-.97)
        g=rng.normal(size=n)
        S.setdiag(-1j*t*sigma*g)
        x=expm_multiply(S,ini,traceA=-1j*t*sigma*np.sum(g))
        v.append(np.linalg.norm(x[outside])**2)
    print('Gaussian front L t sigma samples mean se difference from clean',L,t,sigma,len(v),
          np.mean(v),np.std(v,ddof=1)/np.sqrt(len(v)),np.mean(v)-clean,flush=True)
