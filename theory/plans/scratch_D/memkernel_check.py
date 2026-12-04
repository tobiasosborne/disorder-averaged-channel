"""Static memory kernel M_V(a) = a (T_a^{-1} - 1) on an L x L periodic square, Gaussian disorder.
Checks: (1) G^{-1}(p,kappa) = p + M_V(p+kappa) against a direct Liouville-space solve (small system);
(2) locality and sign structure of M_V(a); (3) Jensen gap between E G and the 'average each flight' renewal;
(4) bond-order effective medium versus the exact plateau kernel."""
import numpy as np, sys
from scipy.special import erfc
rng = np.random.default_rng(7)
J, sig = 1.0, 2.309

def ham(L, V):
    N = L*L; H = np.zeros((N, N))
    for x in range(L):
        for y in range(L):
            i = x*L+y
            for dx, dy in ((1,0),(0,1)):
                j = ((x+dx) % L)*L + (y+dy) % L
                H[i,j] -= J; H[j,i] -= J
    return H + np.diag(V)

def T_of(E, A, a):
    C = a*a/(a*a + (E[:,None]-E[None,:])**2)
    N = len(E); T = np.zeros((N, N))
    for n in range(N):
        B = (A*C[n][None,:]) @ A.T            # sum_m C_nm A_xm A_ym
        T += np.outer(A[:,n], A[:,n]) * B
    return T

# (1) identity check on a 3x3 torus by brute force in Liouville space
L = 3; N = L*L; V = sig*rng.standard_normal(N); H = ham(L, V)
I = np.eye(N); S = -1j*(np.kron(H, I) - np.kron(I, H))          # vec convention, H real symmetric
Pd = np.zeros((N*N, N*N)); idx = [i*N+i for i in range(N)]
for k in idx: Pd[k,k] = 1
Q = np.eye(N*N) - Pd
p, kap = 0.37, 0.81
G = np.linalg.inv(p*np.eye(N*N) - S + kap*Q)[np.ix_(idx, idx)].real
E, A = np.linalg.eigh(H); a = p+kap; T = T_of(E, A, a)
M = a*(np.linalg.inv(T) - np.eye(N))
print('(1) max |G^-1 - (p + M(p+kappa))| =', np.abs(np.linalg.inv(G) - (p*np.eye(N) + M)).max())

# (2)-(3) 13x13 torus
L = 13; N = L*L; ns = 12
xs = np.array([(i//L, i % L) for i in range(N)])
def dist(i, j):
    d = np.abs(xs[i]-xs[j]); d = np.minimum(d, L-d); return d.sum()
D = np.array([[dist(i,j) for j in range(N)] for i in range(N)])
avals = [3.0, 1.0, 0.3, 0.1]
stats = {a: [] for a in avals}; Tbar = {a: np.zeros((N,N)) for a in avals}
Gs = {a: np.zeros((N,N)) for a in avals}; Pi = np.zeros((N,N))
for s in range(ns):
    V = sig*rng.standard_normal(N); E, A = np.linalg.eigh(ham(L, V))
    A2 = A*A; Pi += A2 @ A2.T / ns
    for a in avals:
        T = T_of(E, A, a); Tbar[a] += T/ns
        Tinv = np.linalg.inv(T); M = a*(Tinv - np.eye(N))
        off = M - np.diag(np.diag(M)); w = np.abs(off).sum()
        stats[a].append([np.abs(off[D==1]).sum()/w, np.abs(off[D>=3]).sum()/w,
                         off[off>0].sum()/w, np.linalg.cond(T)])
        r = 0.5                                  # kappa = a/2, p = a/2
        Gs[a] += (T @ np.linalg.inv(np.eye(N) - r*T))/a/ns
print('(2) memory kernel M_V(a), sigma=2.309, 13x13 torus, %d samples' % ns)
print('  a    nn share   share at dist>=3   wrong-sign share   median cond(T_a)')
for a in avals:
    st = np.array(stats[a]); print('  %.1f   %.3f      %.3f              %.3f             %.1e'
                                   % (a, st[:,0].mean(), st[:,1].mean(), st[:,2].mean(), np.median(st[:,3])))
print('(3) return element at kappa = p = a/2: exact E[G] versus average-each-flight renewal (times p)')
for a in avals:
    Tb = Tbar[a]; ann = (Tb @ np.linalg.inv(np.eye(N) - 0.5*Tb))/a
    print('  a=%.1f  exact %.4f   annealed %.4f   static Abel return E T_a(0,0) %.4f'
          % (a, 0.5*a*np.diag(Gs[a]).mean(), 0.5*a*np.diag(ann).mean(), np.diag(Tb).mean()))
print('    plateau return E Pi(0,0) = %.4f' % np.diag(Pi).mean())

# (4) bond-order effective medium: W_b = 2J^2 a/(a^2+dV^2) -> w_m = c a, c = c' (J/sig)^2, E[1/(1+c' g^2)] = 1/2
f = lambda c: np.sqrt(np.pi/(2*c))*np.exp(1/(2*c))*erfc(1/np.sqrt(2*c)) - 0.5
lo, hi = 1.0, 5.0
for _ in range(60):
    mid = 0.5*(lo+hi); lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
cp = 0.5*(lo+hi); c = cp*(J/sig)**2
k = 2*np.pi*(np.arange(512)+0.5)/512; lam = 4*np.sin(k/2)**2
ker = 1/(1 + c*(lam[:,None]+lam[None,:]))
print("(4) bond-order effective medium: c' = %.3f, c = %.3f, plateau return %.3f (exact above)" % (cp, c, ker.mean()))
