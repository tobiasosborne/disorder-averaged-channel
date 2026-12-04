"""Independent Gaussian diagonal-ensemble check of two_site.py on a 7x7 patch."""
import numpy as np
from scipy.linalg import eigh
rng=np.random.default_rng(92112)
k=7
sites=np.arange(k*k).reshape(k,k)
H=np.zeros((k*k,k*k))
for a,b in [(sites[1:],sites[:-1]),(sites[:,1:],sites[:,:-1])]:
    H[a,b]=H[b,a]=-1
mask=np.maximum.outer(abs(np.arange(k)-3),abs(np.arange(k)-3)).ravel()>1
v=[]
for j in range(12000):
    np.fill_diagonal(H,6*rng.normal(size=k*k))
    u=eigh(H,driver='evd',check_finite=False)[1]**2
    v.append(u[24,:]@u[mask,:].sum(axis=0))
print(np.mean(v),np.std(v,ddof=1)/np.sqrt(len(v)))
