#!/usr/bin/env python3
"""The long-time (plateau) state of a site launch in a magnetic field, by exact diagonalisation of each
sampled potential: rho_inf = sum_n |<n|o>|^2 |n><n| (the spectrum is simple almost surely).

Stored: the mean over the potentials of the probability rho_inf(x,x) and of the bond currents of rho_inf
(J_{a->b} = 2 Im(conj(psi_b) H_ba psi_a), summed over eigenvectors with weights |<n|o>|^2), and the sum of
squares of the currents, for the sampling error. The output is SAMPLED over the potentials; for each
potential it is exact to rounding on the finite open patch.
"""
import argparse, json, os, time
import numpy as np
from multiprocessing import Pool

def build(R, phi):
    L = 2 * R + 1; N = L * L; idx = np.arange(N).reshape(L, L); x = np.arange(L) - R
    H = np.zeros((N, N), complex)
    a = idx[:-1, :].ravel(); b = idx[1:, :].ravel(); H[b, a] = -1.0; H[a, b] = -1.0          # x -> x+e1
    X = np.repeat(x[:, None], L - 1, axis=1)
    a = idx[:, :-1].ravel(); b = idx[:, 1:].ravel(); ph = np.exp(1j * phi * X).ravel()
    H[b, a] = -ph; H[a, b] = -np.conj(ph)                                                    # x -> x+e2
    return H

def one(args):
    P, seed = args
    R = P['R']; L = 2 * R + 1; N = L * L; phi = 2 * np.pi * P['alpha']
    H = build(R, phi); rng = np.random.default_rng(seed)
    H[np.arange(N), np.arange(N)] = P['sigma'] * rng.standard_normal(N)
    w, V = np.linalg.eigh(H)
    c = np.abs(V[R * L + R, :]) ** 2                       # |<n|o>|^2
    psi = V.reshape(L, L, N)
    rho = (np.abs(psi) ** 2 * c).sum(-1)
    x = np.arange(L) - R; phase = np.exp(1j * phi * x)[:, None, None]
    jx = -2.0 * (np.imag(np.conj(psi[1:, :, :]) * psi[:-1, :, :]) * c).sum(-1)
    jy = -2.0 * (np.imag(np.conj(psi[:, 1:, :]) * phase * psi[:, :-1, :]) * c).sum(-1)
    return rho, jx, jy

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--R', type=int, default=14); ap.add_argument('--alpha', type=float, default=0.125)
    ap.add_argument('--sigma', type=float, default=3.0); ap.add_argument('--samples', type=int, default=4000)
    ap.add_argument('--workers', type=int, default=4); ap.add_argument('--seed', type=int, default=20261213)
    ap.add_argument('--out', required=True)
    A = ap.parse_args(); P = vars(A).copy(); os.makedirs(A.out, exist_ok=True); t0 = time.time()
    L = 2 * A.R + 1; rho = np.zeros((L, L)); jx = np.zeros((L - 1, L)); jy = np.zeros((L, L - 1)); jx2 = np.zeros_like(jx); jy2 = np.zeros_like(jy)
    with Pool(A.workers) as pool:
        for i, (r, a, b) in enumerate(pool.imap_unordered(one, [(P, A.seed + i) for i in range(A.samples)], chunksize=4)):
            rho += r; jx += a; jy += b; jx2 += a * a; jy2 += b * b
            if (i + 1) % 500 == 0: print(i + 1, 'samples', '%.0fs' % (time.time() - t0), flush=True)
    n = A.samples
    np.save(os.path.join(A.out, 'rho.npy'), rho / n); np.save(os.path.join(A.out, 'jx.npy'), jx / n); np.save(os.path.join(A.out, 'jy.npy'), jy / n)
    np.save(os.path.join(A.out, 'jx_se.npy'), np.sqrt(np.maximum(jx2 / n - (jx / n) ** 2, 0) / n)); np.save(os.path.join(A.out, 'jy_se.npy'), np.sqrt(np.maximum(jy2 / n - (jy / n) ** 2, 0) / n))
    P['seconds'] = time.time() - t0; json.dump(P, open(os.path.join(A.out, 'meta.json'), 'w')); print('done %.0fs' % P['seconds'])
