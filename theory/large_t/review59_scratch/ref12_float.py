"""Referee check for REPORT59 Sections 4B, 9, 12: SIGNS (FLOATING POINT; decides nothing, but the
quantities are integers / signs and are stable).

(a) clean wall branch in the lower gap at alpha=+1/3, K0=-A_phi, horizontal gauge fibre
      (h(k)u)(Y) = -u(Y+1)-u(Y-1)-2cos(k+phi Y)u(Y),  Y>=0 :   sign and size of dE/dk.
(b) bulk Chern marker  2 pi i sum_{x,y} (x1 y2 - x2 y1) P(o,x)P(x,y)P(y,o),  P = P_{(-inf,gamma)}(K0),
    report's gauge A(x+e1,x)=1, A(x+e2,x)=exp(i phi x1), evaluated at the centre of an open patch.
(c) the same marker at alpha=-1/3, and for the upper gap (E = -gamma).
"""
import numpy as np
gam = -(1 + np.sqrt(3)) / 2

def fibre(k, phi, N=400):
    Y = np.arange(N)
    h = np.diag(-2 * np.cos(k + phi * Y)) - np.eye(N, k=1) - np.eye(N, k=-1)
    return h, Y

print("FLOATING POINT; decides nothing")
for alpha in (1 / 3, -1 / 3):
    phi = 2 * np.pi * alpha
    vs = []; es = []
    for k in np.linspace(0, 2 * np.pi, 721)[:-1]:
        h, Y = fibre(k, phi)
        w, v = np.linalg.eigh(h)
        for j in np.where((w > gam - .5) & (w < gam + .5))[0]:
            u = v[:, j]
            if np.sum(u[:40] ** 2) > .99:          # localised at the wall Y=0
                vel = np.sum(u ** 2 * 2 * np.sin(k + phi * Y))
                vs.append(vel); es.append(w[j])
    vs = np.array(vs); es = np.array(es)
    print(" alpha=%+.4f: wall states with E in (gamma-.5,gamma+.5): %d, dE/dk in [%.4f, %.4f]; at |E-gamma|<.01: v=%s"
          % (alpha, len(vs), vs.min(), vs.max(), np.round(vs[np.abs(es - gam) < .01], 4)))

def marker(alpha, EF, L=45):
    phi = 2 * np.pi * alpha
    idx = lambda x1, x2: (x1 + L) * (2 * L + 1) + (x2 + L)
    n = (2 * L + 1) ** 2
    H = np.zeros((n, n), dtype=complex)
    for x1 in range(-L, L + 1):
        for x2 in range(-L, L + 1):
            if x1 < L:
                H[idx(x1 + 1, x2), idx(x1, x2)] = -1; H[idx(x1, x2), idx(x1 + 1, x2)] = -1
            if x2 < L:
                H[idx(x1, x2 + 1), idx(x1, x2)] = -np.exp(1j * phi * x1)
                H[idx(x1, x2), idx(x1, x2 + 1)] = -np.exp(-1j * phi * x1)
    w, v = np.linalg.eigh(H)
    occ = v[:, w < EF]
    P = occ @ occ.conj().T
    X1 = np.repeat(np.arange(-L, L + 1), 2 * L + 1).astype(float)
    X2 = np.tile(np.arange(-L, L + 1), 2 * L + 1).astype(float)
    out = []
    for o in [(0, 0), (1, 0), (2, 1)]:
        io = idx(*o)
        a1 = X1 - o[0]; a2 = X2 - o[1]
        r = P[io, :]            # P(o,x)
        c = P[:, io]            # P(y,o)
        # sum_{x,y} (x1 y2 - x2 y1) P(o,x)P(x,y)P(y,o)
        t = (r * a1) @ P @ (a2 * c) - (r * a2) @ P @ (a1 * c)
        out.append(2j * np.pi * t)
    return out

for alpha, EF, name in [(1 / 3, gam, "lower gap, alpha=+1/3"), (-1 / 3, gam, "lower gap, alpha=-1/3"), (1 / 3, -gam, "upper gap, alpha=+1/3")]:
    m = marker(alpha, EF, 24)
    print(" Chern marker (%s) at three central sites:" % name, np.round(m, 5))
