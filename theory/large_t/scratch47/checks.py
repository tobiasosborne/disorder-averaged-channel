"""Finite two-dimensional, fixed-field algebra and pilot energy-grid checks."""
import numpy as np
from scipy import linalg
import pilot,patch
# S matrices with external bottom and internal vertical-cut ports (overlap at corner).
rng=np.random.default_rng(47037)
for b in patch.heights:
    n=12
    V=2.309*rng.normal(size=(3,8));z=.71+1j*b
    hs=[patch.hopping(4,3)+np.diag(a.ravel()) for a in np.hsplit(V,2)]
    H=linalg.block_diag(*hs)
    seam=np.eye(2*n)[:,[3,7,11,12,16,20]]
    ext=np.eye(2*n)[:,[8,9,10,11,20,21,22,23]]
    W=np.column_stack([seam,ext])
    X=np.block([[np.zeros((3,3)),np.eye(3)],[np.eye(3),np.zeros((3,3))]])
    U=-1j*X
    def scatter(H,W):
        A=H-z*np.eye(len(H))-1j*W@W.T
        R=linalg.solve(A,W)
        S=np.eye(W.shape[1])+2j*W.T@R
        assert np.max(abs(np.eye(len(S))-S.conj().T@S-4*b*R.conj().T@R))<1e-12
        return S
    S=scatter(H,W)
    C=U@S[:6,:6];T=(np.eye(6)+C)/2
    merged=S[6:,6:]+S[6:,:6]@linalg.solve(np.eye(6)-C,U@S[:6,6:])
    direct=scatter(H-seam@X@seam.T,ext)
    diff=np.linalg.norm(direct-merged)
    assert diff<1e-12 and np.linalg.norm(T,2)<=np.sqrt(1-b/(1+2*b))
    print("star",b,diff)
for line in open(patch.D/'pilot.log'):
    n,b,root,p,full,rem,y,*_=map(float,line.split())
    V,w,_=patch.tree(int(n),float(b))
    i=list(patch.heights).index(b)
    ed=w@np.array([patch.sample(field)[0,i] for field in V])
    print("pilot grid minus integrated ED",int(n),b,y-ed,flush=True)
