"""Referee check (FLOATING): convergence of the truncated real-space sum (4.1) for the clean lowest band
at alpha=1/3 as the truncation radius grows (expected limit: the lattice Chern number 1)."""
import numpy as np
def fibre(k1,k2):
    phi=2*np.pi/3
    S=np.zeros((3,3),dtype=complex); S[1,0]=1;S[2,1]=1;S[0,2]=np.exp(-1j*k1)
    return -S-S.conj().T-np.diag([2*np.cos(k2-phi*r) for r in range(3)])
n=96; ks=np.arange(n)*2*np.pi/n
Pk=np.empty((n,n,3,3),dtype=complex)
for i,k1 in enumerate(ks):
    for j,k2 in enumerate(ks):
        w,v=np.linalg.eigh(fibre(k1,k2)); Pk[i,j]=np.outer(v[:,0],v[:,0].conj())
Pr=np.fft.fft2(Pk,axes=(0,1))/n**2
def block(r0,Rr):
    # matrix of P between sites (x1,x2), x1 in r0-Rr..r0+Rr, x2 in -Rr..Rr
    xs=[(a+r0,b) for a in range(-Rr,Rr+1) for b in range(-Rr,Rr+1)]
    m=np.array([divmod(x[0],3)[0] for x in xs]); r=np.array([x[0]%3 for x in xs]); y=np.array([x[1] for x in xs])
    M=Pr[(m[:,None]-m[None,:])%n,(y[:,None]-y[None,:])%n,r[:,None],r[None,:]]
    return xs,M
for Rr in [6,9,12,16]:
    tot=0
    for r0 in range(3):
        xs,M=block(r0,Rr)
        X1=np.array([x[0]-r0 for x in xs],dtype=float); X2=np.array([x[1] for x in xs],dtype=float)
        o=xs.index((r0,0))
        # sum_{x,y} (x1 y2 - x2 y1) P(o,x)P(x,y)P(y,o)
        a=M[o,:]; b=M[:,o]
        tot+=((a*X1)@M@(X2*b)-(a*X2)@M@(X1*b))/3
    print("truncation radius",Rr,": 2 pi i * sum =",np.round(2j*np.pi*tot,6))
