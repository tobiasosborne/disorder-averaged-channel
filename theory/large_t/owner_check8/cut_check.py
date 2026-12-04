"""Owner check of REPORT8 bounds (1), (2), (4) on an open 2D patch at the benchmark.
Open L x L square lattice, H = -J A + sigma diag(g), launch at centre, cut gamma = 0.
Discovery aid only: measures how far the analytic bounds are from the sampled values."""
import sys, numpy as np
L = int(sys.argv[1]); nsamp = int(sys.argv[2]); sigma = 2.309; J = 1.0
rng = np.random.default_rng(8)
N = L*L; c = L//2
idx = np.arange(N).reshape(L, L)
A = np.zeros((N, N))
for a, b in ((idx[:-1, :], idx[1:, :]), (idx[:, :-1], idx[:, 1:])):
    A[a.ravel(), b.ravel()] = 1; A[b.ravel(), a.ravel()] = 1
X, Y = np.meshgrid(np.arange(L)-c, np.arange(L)-c, indexing='ij')
r2 = np.sqrt(X**2+Y**2).ravel(); sup = np.maximum(abs(X), abs(Y)).ravel()
o = idx[c, c]; inside = sup <= 10
Ts = [16, 64, 256, 1024, 2048]; rs = [3, 6, 11, 15]
cross = np.zeros((nsamp, len(Ts))); tail = np.zeros((nsamp, len(rs))); p11 = np.zeros(nsamp)
low = np.zeros((nsamp, len(Ts))); full = np.zeros((nsamp, len(Ts)))
for s in range(nsamp):
    E, U = np.linalg.eigh(-J*A + sigma*np.diag(rng.standard_normal(N)))
    lo = E < 0; uo = U[o]
    P = (U[:, lo]*uo[lo]) @ np.ones(lo.sum()) if False else U[:, lo] @ uo[lo]   # column P(x,o)
    for k, r in enumerate(rs): tail[s, k] = np.sum(P[r2 >= r]**2)
    p11[s] = np.mean([P[idx[c+11, c]]**2, P[idx[c-11, c]]**2, P[idx[c, c+11]]**2, P[idx[c, c-11]]**2])
    Uout = U[~inside]                       # exterior projection D
    Dm = Uout.T @ Uout                      # D in eigenbasis
    w = np.outer(uo, uo)*Dm
    G = E[:, None]-E[None, :]
    for k, T in enumerate(Ts):
        K = np.sinc(G*T/np.pi)
        cross[s, k] = 2*np.sum((w*K)[np.ix_(lo, ~lo)])
        low[s, k] = np.sum((w*K)[np.ix_(lo, lo)]); full[s, k] = np.sum(w*K)
W = 1/(np.sqrt(2*np.pi)*sigma); M = 1/np.sqrt(2*np.pi); h = J/sigma
se = lambda a: a.std(0, ddof=1)/np.sqrt(nsamp)
print(f"open {L}x{L}, sigma={sigma}, samples={nsamp}")
print("cross-cut term for escape from radius-10 square (Cesaro window T):")
for k, T in enumerate(Ts):
    b = W/(2*T)*(2+np.log(T/W))
    print(f"  JT={T:5d}  E|cross|={np.abs(cross[:,k]).mean():.3e}({se(np.abs(cross))[k]:.1e})  E cross={cross[:,k].mean():+.3e}  bound(2)={b:.3e}  escape={full[:,k].mean():.4f}  2*lower={2*low[:,k].mean():.4f}")
print("Fermi column tail mass sum_{|x|_2>=r} |P(x,o)|^2:")
uu = np.linspace(.5, 3, 2501); cu = (uu/(1-np.exp(-uu**2/2))).min()
for k, r in enumerate(rs):
    print(f"  r={r:2d}  sampled={tail[:,k].mean():.3e}({se(tail)[k]:.1e})  bound(1)={cu*np.sqrt(M*h/2)/r:.4f}")
print(f"E|P(x,o)|^2 at axial distance 11: {p11.mean():.3e}({p11.std(ddof=1)/np.sqrt(nsamp):.1e})  bound(4)=0.01528")
