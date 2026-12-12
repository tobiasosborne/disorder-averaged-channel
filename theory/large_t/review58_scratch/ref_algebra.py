"""Referee checks of algebraic identities (finite matrices; SAMPLED/FLOATING tests of formulas, not evidence
about the lattice).
 A. section 5A: for projections P,Q' on C^n, commuting 'coordinates' X1,X2 (derivations d_j=[X_j,.]),
    normalised trace T:  |Omega(P,P,P)-Omega(Q',Q',Q')| <= 10 H^2 with H = max ||D dA||_2, ||dA D||_2, D=P-Q'.
    Also the rotation identities of step 2 and of 5B.
 B. (6.3): int int det(Im (diag(u,v)-Z)^{-1}) du dv <= pi^2 for Im Z >= 0 (2x2), by quadrature.
 C. section 12A: samplewise symmetry p_t(x; v) = p_t(Rx; -v o R) on a patch with a wall (flux 1/3 and an
    irrational flux), R: x1 -> -x1.
"""
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(58)
def randproj(n,k):
    q,_=np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))); return q@q.conj().T
def hs(A,n): return np.sqrt(np.trace(A.conj().T@A).real/n)
worst=0
for trial in range(300):
    n=rng.integers(6,14); k=rng.integers(1,n-1)
    P=randproj(n,k)
    # Q' close to or far from P
    G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); G=(G-G.conj().T)/2
    Uu=sl.expm(rng.uniform(0,1.5)*G/np.linalg.norm(G,2)); Qp=Uu@P@Uu.conj().T
    X1=np.diag(rng.normal(size=n)*rng.uniform(.1,5)); X2=np.diag(rng.normal(size=n)*rng.uniform(.1,5))
    d=lambda X,A: X@A-A@X
    T=lambda A: np.trace(A)/n
    Om=lambda B0,B1,B2: T(B0@(d(X1,B1)@d(X2,B2)-d(X2,B1)@d(X1,B2)))
    D=P-Qp
    H=max(max(hs(D@d(X,A),n),hs(d(X,A)@D,n)) for X in (X1,X2) for A in (P,Qp))
    lhs=abs(Om(P,P,P)-Om(Qp,Qp,Qp))
    worst=max(worst,lhs/(10*H*H))
print("A1. max of |Omega(P,P,P)-Omega(Q',Q',Q')|/(10 H^2) over 300 random cases:",worst,"(must be <= 1)")
# rotation identities
w1=0;w2=0;w3=0
for trial in range(200):
    ns=rng.integers(5,12); nl=rng.integers(2,8); n=ns+nl
    kP=rng.integers(1,ns)
    Ps=randproj(ns,kP); P=np.zeros((n,n),dtype=complex); P[:ns,:ns]=Ps
    ql=rng.integers(1,nl+1); Q=np.zeros((n,n)); Q[ns:ns+ql,ns:ns+ql]=np.eye(ql)
    Wb=rng.normal(size=(ns,nl))+1j*rng.normal(size=(ns,nl)); Wb=Ps@Wb; Wb[:,ql:]=0
    Wb=Wb/np.linalg.norm(Wb,2)*rng.uniform(.2,1)
    W=np.zeros((n,n),dtype=complex); W[:ns,ns:]=Wb
    U=sl.expm(np.pi/2*(W-W.conj().T))
    lhs=np.trace(((np.eye(n)-P)@U@Q).conj().T@((np.eye(n)-P)@U@Q)).real
    LW=np.trace(Q-W.conj().T@W).real
    w1=max(w1,lhs-LW)
    Ab=Wb+0.3*(rng.normal(size=(ns,nl))+1j*rng.normal(size=(ns,nl)))*rng.uniform(0,1)
    A=np.zeros((n,n),dtype=complex); A[:ns,ns:]=Ab
    UA=sl.expm(np.pi/2*(A-A.conj().T))
    w2=max(w2,np.linalg.norm(U-UA,'fro')**2-(np.pi**2/2)*np.linalg.norm(Ab-Wb,'fro')**2)
    Qp=UA@Q@UA.conj().T
    w3=max(w3,abs(np.linalg.norm(P-Qp,'fro')**2-(np.trace(P).real-np.trace(Q).real+2*np.linalg.norm((np.eye(n)-P)@UA@Q,'fro')**2)))
print("A2. max of ||(1-P)U(W)Q||^2 - Tr(Q-W*W):",w1,"(<=0);  max of ||U(W)-U(A)||^2-(pi^2/2)||W-A||^2:",w2,"(<=0);  identity error:",w3)
# 5B: W*W=Q
w4=0
for trial in range(200):
    ns=rng.integers(5,12); nl=rng.integers(2,6); n=ns+nl
    ql=min(nl,ns-1)
    q_,_=np.linalg.qr(rng.normal(size=(ns,ql))+1j*rng.normal(size=(ns,ql)))
    Ps=np.zeros((ns,ns),dtype=complex)
    extra=rng.integers(0,ns-ql+1)
    basis,_=np.linalg.qr(np.column_stack([q_,rng.normal(size=(ns,extra))+1j*rng.normal(size=(ns,extra))])) if extra>0 else (q_,None)
    Ps=basis@basis.conj().T
    P=np.zeros((n,n),dtype=complex); P[:ns,:ns]=Ps
    Q=np.zeros((n,n)); Q[ns:ns+ql,ns:ns+ql]=np.eye(ql)
    Wb=np.zeros((ns,nl),dtype=complex); Wb[:,:ql]=q_
    Ab=Wb+0.5*(rng.normal(size=(ns,nl))+1j*rng.normal(size=(ns,nl)))*rng.uniform(0,1)
    A=np.zeros((n,n),dtype=complex); A[:ns,ns:]=Ab
    UA=sl.expm(np.pi/2*(A-A.conj().T))
    w4=max(w4,np.linalg.norm((np.eye(n)-P)@UA@Q,'fro')-(np.pi/2)*np.linalg.norm(Ab-Wb,'fro'))
print("A3. 5B: max of ||(1-P)U(A')Q|| - (pi/2)||A'-W||:",w4,"(<=0)")
# B. Minami two-site integral
from scipy import integrate
wb=0
for trial in range(6):
    Yh=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); Y=Yh@Yh.conj().T*rng.uniform(.05,2)+rng.uniform(.01,.5)*np.eye(2)
    Xr=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); Xr=(Xr+Xr.conj().T)/2
    Z=Xr+1j*Y
    def f(v,u):
        Mm=np.diag([u,v])-Z
        return np.linalg.det(Y).real/abs(np.linalg.det(Mm))**2
    val,err=integrate.dblquad(f,-200,200,lambda u:-200,lambda u:200,epsabs=1e-6,epsrel=1e-6)
    wb=max(wb,val/np.pi**2)
print("B. max over 6 random Z of (double integral)/pi^2 (truncated to |u|,|v|<=200):",wb,"(must be <= 1)")
# C. wall symmetry
def patch(Lx,Ly,phi,v):
    # sites x1 in [-Lx,Lx], x2 in [0,Ly]; wall at x2=0
    xs=[(a,b) for a in range(-Lx,Lx+1) for b in range(Ly+1)]
    ix={x:i for i,x in enumerate(xs)}
    Hm=np.zeros((len(xs),len(xs)),dtype=complex)
    for (a,b),i in ix.items():
        if (a+1,b) in ix: j=ix[(a+1,b)]; Hm[j,i]+=-1; Hm[i,j]+=-1
        if (a,b+1) in ix: j=ix[(a,b+1)]; Hm[j,i]+=-np.exp(1j*phi*a); Hm[i,j]+=-np.exp(-1j*phi*a)
    return xs,ix,Hm+np.diag(v)
for phi in [2*np.pi/3, 2*np.pi*(np.sqrt(5)-1)/2]:
    Lx,Ly=4,5
    xs=[(a,b) for a in range(-Lx,Lx+1) for b in range(Ly+1)]
    v=0.7*rng.normal(size=len(xs))
    xs,ix,H1=patch(Lx,Ly,phi,v)
    vR=np.array([-v[ix[(-a,b)]] for (a,b) in xs])
    _,_,H2=patch(Lx,Ly,phi,vR)
    o=ix[(0,0)]; err=0
    for t in [0.3,1.7,5.0,23.0]:
        p1=np.abs(sl.expm(-1j*t*H1)[:,o])**2; p2=np.abs(sl.expm(-1j*t*H2)[:,o])**2
        err=max(err,max(abs(p1[ix[(a,b)]]-p2[ix[(-a,b)]]) for (a,b) in xs))
    print("C. flux phi=%.4f: max |p_t(x;v)-p_t(Rx;-v o R)| on a 9x6 patch with wall:"%phi,err)
