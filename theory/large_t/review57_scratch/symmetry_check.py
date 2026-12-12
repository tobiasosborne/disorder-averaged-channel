"""Referee check of REPORT57 section 1A (deterministic identities, floating point, 2D patch).
For a fixed potential v on an L x L open patch with flux phi (Landau gauge), per sample:
  (i)   p_t(x; phi, -v) = p_{-t}(x; phi, v)          [chiral conjugation S]
  (ii)  p_t(x; -phi, v) = p_{-t}(x; phi, v)          [complex conjugation]
  (iii) bond current j_{i->j}(t; phi, -v) = - j_{i->j}(-t; phi, v), and j(t; -phi, v) = - j(-t; phi, v)
  (iv)  diagonal-ensemble (plateau) bond currents of v and -v are opposite, so their mean vanishes.
The potential is one fixed pseudo-random draw; nothing is averaged, the identities are exact per sample."""
import numpy as np
from scipy.linalg import expm
L = 5; J = 1.0; sigma = 2.3; phi = 2*np.pi/3; t = 1.7
rng = np.random.default_rng(1)
idx = lambda x, y: x*L + y
def ham(phi, v):
    H = np.zeros((L*L, L*L), complex)
    for x in range(L):
        for y in range(L):
            if x+1 < L: H[idx(x+1, y), idx(x, y)] = -J; H[idx(x, y), idx(x+1, y)] = -J
            if y+1 < L:
                H[idx(x, y+1), idx(x, y)] = -J*np.exp(1j*phi*x); H[idx(x, y), idx(x, y+1)] = -J*np.exp(-1j*phi*x)
    return H + sigma*np.diag(v)
v = rng.normal(size=L*L); o = idx(2, 2)
def state(phi, v, t):
    H = ham(phi, v); U = expm(-1j*t*H); psi = U[:, o]
    B = np.outer(psi, psi.conj()); return H, B
def currents(H, B):
    # j_{i->j} = -2 Im[H-free form]: -2J Im[a_ji B_ij] = 2 Im[H_ji B_ij] for i != j
    return 2*np.imag(H*B.T)
H1, B1 = state(phi, v, t); H2, B2 = state(phi, -v, -t); H3, B3 = state(-phi, v, -t)
print("(i)   max |p_t(phi,v) - p_-t(phi,-v)|  =", np.max(np.abs(np.diag(B1).real - np.diag(B2).real)))
print("(ii)  max |p_t(phi,v) - p_-t(-phi,v)|  =", np.max(np.abs(np.diag(B1).real - np.diag(B3).real)))
j1, j2, j3 = currents(H1, B1), currents(H2, B2), currents(H3, B3)
print("(iii) max |j_t(phi,v) + j_-t(phi,-v)|  =", np.max(np.abs(j1 + j2)), "  max |j_t(phi,v) + j_-t(-phi,v)| =", np.max(np.abs(j1 + j3)), "  (max |j| =", np.max(np.abs(j1)), ")")
# continuity equation: d p(j)/dt = sum_i j_{i->j}
dt = 1e-5
_, Bp = state(phi, v, t+dt); _, Bm = state(phi, v, t-dt)
print("      continuity residual             =", np.max(np.abs((np.diag(Bp).real - np.diag(Bm).real)/(2*dt) - j1.sum(axis=1))))
def plateau_currents(phi, v):
    H = ham(phi, v); E, V = np.linalg.eigh(H)
    B = (V*np.abs(V[o, :])**2) @ V.conj().T
    return 2*np.imag(H*B.T)
pa, pb = plateau_currents(phi, v), plateau_currents(phi, -v)
print("(iv)  plateau: max |j(v) + j(-v)|      =", np.max(np.abs(pa + pb)), "  (max |j(v)| =", np.max(np.abs(pa)), ": nonzero per sample)")
