"""Referee check of REPORT57 section 9, step <1>1 (deterministic, floating point).
(a) clean spectrum at alpha = 1/3: band edges of H_0 = -A_phi, and distance of the cut gamma = -7/5 from it;
(b) Chern number of the lowest band by the lattice (Fukui-Hatsugai-Suzuki) formula: an integer;
(c) the real-space scalar (9.2), c(P) = 2 pi i T(P[[X,P],[Y,P]]), evaluated at one site of a flux-compatible
    torus with minimal-image position differences (P decays exponentially, so the torus error is exponentially
    small in the side)."""
import numpy as np
phi = 2*np.pi/3; gam = -7/5
def hk(k, l):
    # cell of three sites r=0,1,2 (x = 3m + r); H_0 = -A_phi
    H = np.zeros((3, 3), complex)
    for r in range(3):
        H[r, r] = -2*np.cos(l - phi*r)   # vertical hops e^{+-i phi x}
    H[1, 0] += -1; H[0, 1] += -1; H[2, 1] += -1; H[1, 2] += -1
    H[0, 2] += -np.exp(1j*k); H[2, 0] += -np.exp(-1j*k)
    return H
ks = np.linspace(0, 2*np.pi, 241)[:-1]
E = np.array([[np.linalg.eigvalsh(hk(k, l)) for l in ks] for k in ks])
print("(a) bands of H_0:", [(round(E[..., b].min(), 6), round(E[..., b].max(), 6)) for b in range(3)])
print("    exact edges: -1-sqrt3 =", -1-3**.5, ", -2, 1-sqrt3 =", 1-3**.5, "; dist(gamma, spec) =", min(gam+2, 1-3**.5-gam))
N = 60
ks = 2*np.pi*np.arange(N)/N
u = np.empty((N, N, 3), complex)
for i, k in enumerate(ks):
    for j, l in enumerate(ks):
        w, v = np.linalg.eigh(hk(k, l)); u[i, j] = v[:, 0]
def link(a, b): 
    z = np.vdot(a, b); return z/abs(z)
F = 0.0
for i in range(N):
    for j in range(N):
        a, b, c, d = u[i, j], u[(i+1) % N, j], u[(i+1) % N, (j+1) % N], u[i, (j+1) % N]
        # the Bloch Hamiltonian is periodic in k and l on this grid up to the gauge choice of eigh, which cancels in the plaquette product
        F += np.angle(link(a, b)*link(b, c)*link(c, d)*link(d, a))
print("(b) lattice Chern number of the lowest band:", F/(2*np.pi))
# (c) real-space marker on an Lx x Ly torus, Lx multiple of 3
Lx = Ly = 36
idx = lambda x, y: (x % Lx)*Ly + (y % Ly)
H = np.zeros((Lx*Ly, Lx*Ly), complex)
for x in range(Lx):
    for y in range(Ly):
        H[idx(x+1, y), idx(x, y)] += -1; H[idx(x, y), idx(x+1, y)] += -1
        H[idx(x, y+1), idx(x, y)] += -np.exp(1j*phi*x); H[idx(x, y), idx(x, y+1)] += -np.exp(-1j*phi*x)
w, V = np.linalg.eigh(H)
occ = w < gam
print("(c) torus", Lx, "x", Ly, ": states below gamma:", occ.sum(), "of", Lx*Ly, " (one third =", Lx*Ly//3, "); spectral gap around gamma:", w[occ].max(), w[~occ].min())
P = V[:, occ] @ V[:, occ].conj().T
xs = np.repeat(np.arange(Lx), Ly); ys = np.tile(np.arange(Ly), Lx)
def mi(d, L): return (d + L//2) % L - L//2
DX = mi(xs[:, None] - xs[None, :], Lx); DY = mi(ys[:, None] - ys[None, :], Ly)
C = DX*P; D = DY*P     # [X,P], [Y,P] with minimal-image differences
for site in (idx(0, 0), idx(1, 0), idx(2, 5)):
    val = 2j*np.pi*(P[site, :] @ (C @ D[:, site]) - P[site, :] @ (D @ C[:, site]))
    print("    c(P_0) at site", site, "=", val)
print("    decay of |P_0(0,x)| along the axis:", [float(f"{abs(P[idx(0,0), idx(r,0)]):.2e}") for r in (0, 3, 6, 9, 12, 15, 18)])
