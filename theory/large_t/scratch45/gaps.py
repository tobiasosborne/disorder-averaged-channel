"""Resolve the signed off-diagonal contributions by energy-gap size in the same 43^2 draws."""
import numpy as np
from scipy.linalg import eigh
from pathlib import Path
side = 43
idx = np.arange(side**2).reshape(side,side)
rng = np.random.default_rng(451205)
coord = np.arange(side)-side//2
outside=np.maximum(abs(coord[:,None]),abs(coord))>10
rows=[]
for k in range(96):
    H=np.diag(2.309*rng.normal(size=side**2))
    H[idx[:,1:],idx[:,:-1]]=H[idx[:,:-1],idx[:,1:]]=-1.
    H[idx[1:,:],idx[:-1,:]]=H[idx[:-1,:],idx[1:,:]]=-1.
    E,U=eigh(H,driver='evd')
    weights=U[outside.ravel(),:]*U[side**2//2,:]
    gram=weights.T@weights
    np.fill_diagonal(gram,0)
    gaps=abs(E[:,None]-E)
    row=[]
    for eta in (1,.1,.01):
        weighted=gram/(1+(gaps/eta)**2)
        row.extend([weighted[gaps<=eta].sum(), weighted[(gaps>eta)&(gaps<=4*eta)].sum(), weighted[gaps>4*eta].sum()])
    rows.append(row)
data=np.array(rows)
ref=np.genfromtxt(Path(__file__).with_name('abel.csv'),delimiter=',',names=True)
ref=ref[(ref['sample']>=0)&(ref['radius']==21)]
for i,key in enumerate(('A1','A01','A001')):
    assert np.max(abs(data[:,3*i:3*i+3].sum(1)+ref['plateau']-ref[key]))<1e-10
np.savetxt(Path(__file__).with_name('gaps.csv'),data,delimiter=',',header='1near,1mid,1far,.1near,.1mid,.1far,.01near,.01mid,.01far')
print(data.mean(0).reshape(3,3))
print(data.std(0,ddof=1).reshape(3,3)/np.sqrt(len(data)))
