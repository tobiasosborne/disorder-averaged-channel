"""Independent checks that the object tested in ko_mu_check.py is the paper's series (dimer, sigma=2.309).
 1. Paper eq. (29)/(118), channel version, evaluated directly (Van Loan block exponentials):
      T1 = g^2 t^2 [ (1/2) sum_j int e^{(1-s)L} C_j^2 e^{sL} ds - sum_j int int_{s1>s2} e^{(1-s1)L} C_j e^{(s1-s2)L} C_j e^{s2 L} ]
    compared with the coefficient of mu^1 from the interpolating family.
 2. The paper's representation itself, eq. (20)/(24): Brownian-bridge Monte Carlo with exponential slices,
    bridge amplitude scaled by lam, compared with F(lam^2) and (lam=1) with the exact dimer value."""
import numpy as np, scipy.linalg as sl, importlib.util, io, contextlib
spec=importlib.util.spec_from_file_location("k","ko_mu_check.py")
src=open("ko_mu_check.py").read().split("print(\"(a) dimer")[0]      # definitions only
ns={}; exec(src,ns); F_dimer=ns['F_dimer']; exact_dimer=ns['exact_dimer']; liou=ns['liou']; Qproj=ns['Qproj']
def coeffs(t,r,M=256,N=8):
    mus=r*np.exp(2j*np.pi*np.arange(M)/M); f=np.array([F_dimer(m,t)[3,0] for m in mus]); c=np.fft.fft(f)/M
    return (c[:N]/r**np.arange(N)).real
J=1.0; g=2.309
sx=np.array([[0,1],[1,0]],complex)
A=liou(-J*sx); C=[np.diag(np.array([[0,1],[-1,0]],float).reshape(-1)*s).astype(complex) for s in (1,-1)]  # ad_{|j><j|}, j=1,2
# C_1 acts on |a><b| as (d_{a1}-d_{b1}); C_2 = -C_1 on a dimer
Q=Qproj(2).astype(complex)
print("1. order-one term from the paper's eq. (29) vs coefficient of mu in the family (transfer probability)")
for t in (0.5,1.0,2.0,5.0,50.0):
    b=g*g*t*t; L=t*A-b*Q; Z=np.zeros((4,4))
    T1=np.zeros((4,4),complex)
    for Cj in C:
        c1=sl.expm(np.block([[L,Cj@Cj],[Z,L]]))[:4,4:]
        c2=sl.expm(np.block([[L,Cj,Z],[Z,L,Cj],[Z,Z,L]]))[:4,8:]
        T1+=b*(0.5*c1-c2)
    r=0.5 if t>2 else 1.3
    print(f"   t={t:5.1f}: eq.(29) {T1[3,0].real:+.6f}   family {coeffs(t,r)[1]:+.6f}   leading term {sl.expm(L)[3,0].real:.6f}")
print("2. bridge Monte Carlo of the representation (64 slices, 400,000 paths)")
rng=np.random.default_rng(7)
def bridge_mc(t,lam,n=64,N=400_000):
    b=g*g*t*t; L=t*A-b*Q; h=sl.expm(L/(2*n))
    m=np.array([0,1,-1,0.0])                         # eigenvalue of C_1 on |a><b|; C_2 = -C_1
    v=np.zeros((N,4),complex); v[:,0]=1
    dW=rng.standard_normal((2,N,n))/np.sqrt(n); dz=dW-dW.sum(axis=2,keepdims=True)/n   # bridge increments
    d=dz[0]-dz[1]
    for k in range(n):
        v=v@h.T; v=v*np.exp(lam*g*t*d[:,k,None]*m[None,:]); v=v@h.T
    x=v[:,3].real; return x.mean(), x.std()/np.sqrt(N)
for t,lam2 in ((0.5,1.0),(0.8,0.5),(0.8,1.0),(1.0,1.0)):
    mc,se=bridge_mc(t,np.sqrt(lam2)); fam=F_dimer(lam2,t)[3,0].real
    print(f"   t={t}, lam^2={lam2}: bridge {mc:.5f} +- {se:.5f}   family {fam:.5f}"+(f"   exact static dimer {exact_dimer(t):.5f}" if lam2==1.0 else ""))
