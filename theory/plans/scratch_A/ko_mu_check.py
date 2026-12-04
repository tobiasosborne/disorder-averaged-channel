"""Kurecic-Osborne series as a Taylor series in mu = lambda^2, where
F(mu,t) = E_{V ~ N(0, mu*g^2)} exp( t*(-i ad_{H0+V}) - (1-mu) g^2 t^2 Q ),  Q = projection on off-diagonals.
mu=0: leading (Lindblad) term.  mu=1: exact static channel.  Checks:
 (a) large-t limit at fixed mu<1 is the classical walk exp( 2 eps^2/(1-mu) * Laplacian ), any graph;
 (b) Taylor coefficients in mu at large t -> those of that limit;
 (c) at mu=1 and finite t, number of terms needed vs g^2 t^2 (dimer).
Light: single thread, seconds."""
import numpy as np, math
from numpy.polynomial.hermite_e import hermegauss
rng=np.random.default_rng(1)
def liou(H):
    n=H.shape[0]; I=np.eye(n)
    return -1j*(np.kron(H,I)-np.kron(I,H.T))
def Qproj(n):
    q=np.ones((n,n))-np.eye(n); return np.diag(q.reshape(-1))
def expm_b(M):               # batched expm via eig
    w,V=np.linalg.eig(M); return (V*np.exp(w)[...,None,:])@np.linalg.inv(V)
J=1.0; g=2.309; eps=J/g
# ---------- dimer: one relative variable d ~ N(0, 2 mu g^2)
sx=np.array([[0,1],[1,0]],complex); sz=np.diag([1.0,-1.0]).astype(complex)
L0=liou(-J*sx); Lz=liou(sz/2); Q2=Qproj(2)
xi=np.linspace(-10,10,4001); wi=np.exp(-xi*xi/2); wi=wi/wi.sum()   # trapezoid, spectrally accurate here
def F_dimer(mu,t):           # complex mu allowed
    d=np.sqrt(2*mu+0j)*g*xi
    M=t*(L0[None]+d[:,None,None]*Lz[None])-(1-mu)*g*g*t*t*Q2[None]
    return np.tensordot(wi,expm_b(M),axes=(0,0))
def transfer(F): return F[3,0].real
def exact_dimer(t):
    d=np.linspace(-12*np.sqrt(2)*g,12*np.sqrt(2)*g,2_000_001); w=np.exp(-d*d/(4*g*g)); w/=w.sum()
    Om=np.sqrt(J*J+d*d/4); return float((w*J*J/Om**2*np.sin(Om*t)**2).sum())
print("(a) dimer, transfer probability at large t, fixed mu<1, vs (1-exp(-4 eps^2/(1-mu)))/2")
for mu in (0.0,0.5,0.9):
    row=[transfer(F_dimer(mu,t)) for t in (20,100,400)]
    print(f"  mu={mu}: t=20,100,400 -> "+", ".join(f"{r:.5f}" for r in row)+f"   limit {(1-math.exp(-4*eps*eps/(1-mu)))/2:.5f}")
from math import erfc
print(f"  true static dimer plateau (mu=1): {math.sqrt(math.pi)/2*eps*math.exp(eps*eps)*erfc(eps):.5f};  fully mixed: 0.5")
# ---------- 5-site chain, launch at centre: populations vs classical walk
n=5; H0=np.zeros((n,n));
for i in range(n-1): H0[i,i+1]=H0[i+1,i]=-J
Lap=np.zeros((n,n))
for i in range(n-1): Lap[i,i+1]=Lap[i+1,i]=1; Lap[i,i]-=1; Lap[i+1,i+1]-=1
Qn=Qproj(n); A=liou(H0.astype(complex))
import scipy.linalg as sl
def pops(mu,t,ns=400):
    acc=np.zeros(n)
    for k in range(ns if mu>0 else 1):
        V=np.sqrt(mu)*g*rng.standard_normal(n)
        E=sl.expm(t*(A+liou(np.diag(V).astype(complex)))-(1-mu)*g*g*t*t*Qn)
        acc+=E[:, (n//2)*n+n//2].reshape(n,n).diagonal().real
    return acc/(ns if mu>0 else 1)
print("(a') 5-site chain from the centre: populations at t=200 vs classical walk for unit time at rate 2eps^2/(1-mu) per bond")
for mu in (0.0,):
    p=pops(mu,200.0); c=sl.expm(2*eps*eps/(1-mu)*Lap)[:,n//2]
    print(f"  mu={mu}: quantum "+" ".join(f"{x:.4f}" for x in p)+"\n          classical "+" ".join(f"{x:.4f}" for x in c))
# ---------- (b) Taylor coefficients in mu at large t
def coeffs(t,r,M=256,N=40):
    th=2*np.pi*np.arange(M)/M; mus=r*np.exp(1j*th)
    f=np.array([F_dimer(m,t)[3,0] for m in mus]); c=np.fft.fft(f)/M
    return (c[:N]/r**np.arange(N)).real
def coeffs_limit(r=0.5,M=512,N=40):
    th=2*np.pi*np.arange(M)/M; mus=r*np.exp(1j*th)
    f=(1-np.exp(-4*eps*eps/(1-mus)))/2; c=np.fft.fft(f)/M
    return (c[:N]/r**np.arange(N)).real
cl=coeffs_limit()
print("(b) dimer: coefficient of mu^n in the transfer probability, n=0..7")
for t in (5.0,50.0,400.0):
    print(f"  t={t:5.0f}: "+" ".join(f"{x:+.5f}" for x in coeffs(t,0.5)[:8]))
print("  limit  : "+" ".join(f"{x:+.5f}" for x in cl[:8]))
print("  partial sums of the limiting coefficients at mu=1, N=10,20,39: "+", ".join(f"{cl[:k+1].sum():.4f}" for k in (10,20,39)))
# ---------- (c) finite t at mu=1: how many terms
print("(c) dimer at mu=1: first N with |partial sum - exact| < 0.01 thereafter")
for t in (0.5,1.0,1.5,2.0):
    b=g*g*t*t; r=1.6; N=120
    c=coeffs(t,r,M=512,N=N); ps=np.cumsum(c); ex=exact_dimer(t)
    bad=np.where(np.abs(ps-ex)>=0.01)[0]; need=int(bad.max()+1) if len(bad) else 0
    print(f"  t={t}: g^2t^2={b:6.2f}  exact={ex:.5f}  order-0 error={ps[0]-ex:+.4f}  terms needed={need}  max|partial sum|={np.abs(ps).max():.3g}  resid at N={N-1}: {ps[-1]-ex:+.1e}")
