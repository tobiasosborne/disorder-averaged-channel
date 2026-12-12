"""Referee check (finite matrices, SAMPLED test of an algebraic inequality): the three trilinear bounds of
REPORT58 5A step 3.  (The full difference Omega(P,P,P)-Omega(Q',Q',Q') vanishes identically in finite
dimension, so the individual terms are tested.)  D=P-Q', A1,A2 derivatives [X_i,.]:
  |T(D dP dP)| <= H^2,  |T(D dQ' dQ')| <= H^2,  |T(D dP dQ')| <= 3 H^2,
  H = max over derivatives A of ||D A||_2, ||A D||_2  (normalised Hilbert-Schmidt norm)."""
import numpy as np, scipy.linalg as sl
rng=np.random.default_rng(5)
def randproj(n,k):
    q,_=np.linalg.qr(rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))); return q@q.conj().T
w=[0,0,0]
for trial in range(2000):
    n=rng.integers(4,12); k=rng.integers(1,n)
    P=randproj(n,k)
    G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); G=(G-G.conj().T)/2
    Uu=sl.expm(rng.uniform(0,2.0)*G/np.linalg.norm(G,2)); Qp=Uu@P@Uu.conj().T
    if rng.random()<.3: Qp=randproj(n,rng.integers(1,n))
    X=[np.diag(rng.normal(size=n)*rng.uniform(.1,5)) for _ in range(2)]
    d=lambda i,A: X[i]@A-A@X[i]
    T=lambda A: np.trace(A)/n
    hs=lambda A: np.sqrt(np.trace(A.conj().T@A).real/n)
    D=P-Qp
    H=max(max(hs(D@d(i,A)),hs(d(i,A)@D)) for i in (0,1) for A in (P,Qp))
    for i in (0,1):
        j=1-i
        w[0]=max(w[0],abs(T(D@d(i,P)@d(j,P)))/H**2)
        w[1]=max(w[1],abs(T(D@d(i,Qp)@d(j,Qp)))/H**2)
        w[2]=max(w[2],abs(T(D@d(i,P)@d(j,Qp)))/(3*H**2))
print("max ratios (pure P, pure Q', mixed/3) over 2000 random cases:",w,"(each must be <= 1)")
