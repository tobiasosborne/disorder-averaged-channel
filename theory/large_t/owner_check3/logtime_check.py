"""Quick test of a conjectured log-time law at strong disorder (my heuristic, 2026-12-04):
Cesaro-averaged escape from the radius-1 square, P_1(T) ~ (4/sqrt3) h^2 log(JT) for 1 << JT << sigma/J,
saturating at (4/sqrt3) h^2 log(sigma/J).  Open 7x7 patch, launch at centre, Gaussian disorder, J=1."""
import sys, numpy as np
L=7; N=L*L; sigma=float(sys.argv[1]); ns=int(sys.argv[2])
idx=np.arange(N).reshape(L,L); H0=np.zeros((N,N))
for a in range(L):
    for b in range(L):
        if a+1<L: H0[idx[a,b],idx[a+1,b]]=H0[idx[a+1,b],idx[a,b]]=-1
        if b+1<L: H0[idx[a,b],idx[a,b+1]]=H0[idx[a,b+1],idx[a,b]]=-1
c=L//2; o=idx[c,c]
xs,ys=np.divmod(np.arange(N),L); out=(np.maximum(abs(xs-c),abs(ys-c))>1)
Ts=np.array([1,3,10,30,100,300,1000,1e4,1e5,1e7])
rng=np.random.default_rng(7); acc=np.zeros((ns,len(Ts)))
for s in range(ns):
    E,U=np.linalg.eigh(H0+np.diag(sigma*rng.standard_normal(N)))
    a=U[out,:]*U[o,:][None,:]            # a[x,i]=u_i(x)u_i(o), x outside the box
    G=E[:,None]-E[None,:]
    for k,T in enumerate(Ts):
        K=np.sinc(G*T/np.pi)             # Cesaro average of cos(g t) over [0,T]
        acc[s,k]=np.einsum('xi,ij,xj->',a,K,a)
m=acc.mean(0); se=acc.std(0,ddof=1)/np.sqrt(ns); h=1/sigma
print(f"sigma={sigma} samples={ns}  (4/sqrt3)h^2={4/np.sqrt(3)*h*h:.3e}  leading plateau={(4/np.sqrt(3))*h*h*np.log(sigma):.3e}")
for T,a_,b_ in zip(Ts,m,se): print(f"T={T:9.0f}  P1bar={a_:.3e} ({b_:.1e})   P1bar/((4/sqrt3)h^2)={a_/(4/np.sqrt(3)*h*h):7.3f}   ln T={np.log(T):.2f}")
