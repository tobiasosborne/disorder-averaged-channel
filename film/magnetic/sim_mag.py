#!/usr/bin/env python3
"""Sampled disorder average of the density and of the bond currents of a particle on the square lattice
in a magnetic field.

H = -J A_phi + sigma diag(v) - F y,  J = 1, v independent standard Gaussians, open patch of side L = 2R+1.
A_phi: <x+e1|A|x> = 1, <x+e2|A|x> = exp(i phi x1) (Landau gauge), flux phi = 2 pi alpha per plaquette.
Launch: one site, or a packet of the lowest Landau level made by filtering a Gaussian with (c - H0)^n,
or (with --e0) a packet in an energy window around e0, made with (c - (H0 - e0)^2)^n;
H0 the same operator without disorder and without the force (walls included).

Stored, at every frame time, summed over the potentials: |psi|^2, the current on each bond x -> x+e1 and
x -> x+e2, and for every potential the centroid of |psi|^2 (J_{a->b} = 2 Im(conj(psi_b) H_ba psi_a), so that d|psi_b|^2/dt = sum_a J_{a->b}).
Chebyshev propagation, exact to rounding on the finite patch. The output is SAMPLED.
"""
import argparse, json, os, time
import numpy as np
from scipy.special import jv
from multiprocessing import Pool

def make_apply(diag, phase, ib):
    cph = np.conj(phase)
    def apply(psi, out):
        np.multiply(diag, psi, out=out)
        out[1:, :] -= ib * psi[:-1, :]
        out[:-1, :] -= ib * psi[1:, :]
        out[:, 1:] -= ib * (phase * psi[:, :-1])
        out[:, :-1] -= ib * (cph * psi[:, 1:])
        return out
    return apply

def cheb_step(psi, dt, a, b, apply, work):
    z = b * dt
    K = int(z + 12.0 * z ** (1.0 / 3.0) + 24)
    k = np.arange(K + 1)
    c = (2.0 * (-1j) ** k * jv(k, z)).astype(np.complex128); c[0] *= 0.5
    p0, p1, acc = work
    p0[...] = psi; apply(p0, p1)
    acc[...] = c[0] * p0; acc += c[1] * p1
    for n in range(2, K + 1):
        apply(p1, psi); psi *= 2.0; psi -= p0
        p0, p1, psi = p1, psi, p0
        acc += c[n] * p1
    out = acc * np.exp(-1j * a * dt)
    return out

def launch_state(P):
    L = 2 * P['R'] + 1; x = np.arange(L) - P['R']
    X, Y = np.meshgrid(x, x, indexing='ij')
    if P['launch'] == 'site':
        psi = np.zeros((L, L), complex); psi[P['x0'] + P['R'], P['y0'] + P['R']] = 1.0
        return psi
    phi = 2 * np.pi * P['alpha']; lB = 1.0 / np.sqrt(abs(phi))
    g = np.exp(-((X - P['x0']) ** 2 + (Y - P['y0']) ** 2) / (4 * lB ** 2)).astype(complex)
    g *= np.exp(1j * (phi * P['x0'] + P['kick']) * (Y - P['y0']))   # Landau-gauge momentum of a state centred at x0
    phase = np.exp(1j * phi * X)[:, :-1]
    ap = make_apply(np.zeros((L, L)), phase, 1.0)
    out = np.empty_like(g)
    if P.get('e0') is not None:
        # energy window: g <- (c - (H0 - e0)^2)^n g ~ exp(-n (H0 - e0)^2 / c) g, a Gaussian of width ewidth around e0
        c = (4.0 + abs(P['e0'])) ** 2 * 1.02; n = int(c / (2 * P['ewidth'] ** 2)); tmp = np.empty_like(g)
        for _ in range(n):
            ap(g, out); out -= P['e0'] * g; ap(out, tmp); tmp -= P['e0'] * out
            g = c * g - tmp; g /= np.linalg.norm(g)
        return g
    for _ in range(P['filter']):
        ap(g, out); g = 4.2 * g - out; g /= np.linalg.norm(g)
    return g / np.linalg.norm(g)

def one(args):
    P, seed = args
    R = P['R']; L = 2 * R + 1; x = np.arange(L) - R
    X, Y = np.meshgrid(x, x, indexing='ij')
    rng = np.random.default_rng(seed)
    v = rng.standard_normal((L, L))
    pot = P['sigma'] * v - P['force'] * Y
    emin, emax = pot.min() - 4.0, pot.max() + 4.0
    a, b = 0.5 * (emax + emin), 0.5 * (emax - emin) * 1.001
    phi = 2 * np.pi * P['alpha']
    phase = np.exp(1j * phi * X)[:, :-1]
    apply = make_apply((pot - a) / b, phase, 1.0 / b)
    psi = P['psi0'].copy()
    work = [np.empty((L, L), complex) for _ in range(3)]
    times = np.array(P['times']); nf = len(times)
    keep = P['keep'] and seed == P['seed0']
    rho = np.zeros((nf, L, L), np.float32); jx = np.zeros((nf, L - 1, L), np.float32); jy = np.zeros((nf, L, L - 1), np.float32)
    cen = np.zeros((nf, 2), np.float32)
    for k in range(nf):
        if k > 0:
            psi = cheb_step(psi, times[k] - times[k - 1], a, b, apply, work)
        rho[k] = (psi.real ** 2 + psi.imag ** 2)
        cen[k] = ((rho[k] * X).sum(), (rho[k] * Y).sum())
        jx[k] = -2.0 * np.imag(np.conj(psi[1:, :]) * psi[:-1, :])
        jy[k] = -2.0 * np.imag(np.conj(psi[:, 1:]) * phase * psi[:, :-1])
    return rho, jx, jy, (v.astype(np.float32) if keep else None), cen, seed

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--R', type=int, default=64); ap.add_argument('--alpha', type=float, default=1 / 16)
    ap.add_argument('--sigma', type=float, default=1.0); ap.add_argument('--force', type=float, default=0.0)
    ap.add_argument('--launch', default='site'); ap.add_argument('--x0', type=int, default=0); ap.add_argument('--y0', type=int, default=0)
    ap.add_argument('--kick', type=float, default=0.0); ap.add_argument('--filter', type=int, default=100)
    ap.add_argument('--e0', type=float, default=None); ap.add_argument('--ewidth', type=float, default=0.12)
    ap.add_argument('--tmax', type=float, default=100.0); ap.add_argument('--frames', type=int, default=240)
    ap.add_argument('--samples', type=int, default=64); ap.add_argument('--workers', type=int, default=6)
    ap.add_argument('--seed', type=int, default=20261212); ap.add_argument('--keep', action='store_true')
    ap.add_argument('--out', required=True)
    A = ap.parse_args(); P = vars(A).copy()
    P['times'] = list(np.linspace(0.0, A.tmax, A.frames + 1)); P['seed0'] = A.seed
    P['psi0'] = launch_state(P)
    os.makedirs(A.out, exist_ok=True); t0 = time.time()
    L = 2 * A.R + 1; nf = A.frames + 1
    rho = np.zeros((nf, L, L)); jx = np.zeros((nf, L - 1, L)); jy = np.zeros((nf, L, L - 1)); cens = np.zeros((A.samples, nf, 2), np.float32)
    with Pool(A.workers) as pool:
        for i, (r, a_, b_, v, cen, sd) in enumerate(pool.imap_unordered(one, [(P, A.seed + i) for i in range(A.samples)])):
            rho += r; jx += a_; jy += b_; cens[sd - A.seed] = cen
            if v is not None:
                np.save(os.path.join(A.out, 'one_v.npy'), v); np.save(os.path.join(A.out, 'one_rho.npy'), r)
                np.save(os.path.join(A.out, 'one_jx.npy'), a_); np.save(os.path.join(A.out, 'one_jy.npy'), b_)
            if (i + 1) % 8 == 0: print(i + 1, 'samples', '%.0fs' % (time.time() - t0), flush=True)
    n = A.samples
    np.save(os.path.join(A.out, 'rho.npy'), (rho / n).astype(np.float32)); np.save(os.path.join(A.out, 'jx.npy'), (jx / n).astype(np.float32))
    np.save(os.path.join(A.out, 'centroids.npy'), cens)
    np.save(os.path.join(A.out, 'jy.npy'), (jy / n).astype(np.float32)); np.save(os.path.join(A.out, 'psi0.npy'), P['psi0'])
    meta = {k: P[k] for k in P if k not in ('psi0',)}; meta['seconds'] = time.time() - t0
    json.dump(meta, open(os.path.join(A.out, 'meta.json'), 'w'))
    print('done', '%.0fs' % (time.time() - t0))
