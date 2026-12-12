#!/usr/bin/env python3
"""The disorder-averaged output of the channel for the launch of an existing run, estimated from many
potentials with its standard error (kernel: chan.c).

    python chan.py --like hall --crop -62 62 -20 20 --pairs 8000 --threads 10

takes the model, the times and the launch state from data/hall (meta.json, psi0.npy) and writes
data/hall_ch/: acc.npz (sums and sums of squares over antithetic pairs; rerunning adds more pairs) and
meta.json. Read it with mag.Chan. SAMPLED: an estimate with a statistical error, not a certificate.

    python chan.py --check        # the kernel against sim_mag.py on one potential, and the Gaussian generator
"""
import argparse, ctypes, json, os, subprocess, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
dp = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')


def lib():
    so, src = os.path.join(HERE, 'libchan.so'), os.path.join(HERE, 'chan.c')
    if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
        subprocess.check_call(['gcc', '-O3', '-march=native', '-fopenmp', '-fno-math-errno', '-shared', '-fPIC', src, '-o', so, '-lm'])
    L = ctypes.CDLL(so); I, D, U, Lg = ctypes.c_int, ctypes.c_double, ctypes.c_uint64, ctypes.c_long
    L.fill_gauss.argtypes = [U, Lg, dp]; L.fill_gauss.restype = None
    L.chan_one.argtypes = [I, D, D, D, dp, dp, I, dp, I, I, I, I, dp, dp]; L.chan_one.restype = None
    L.chan_pairs.argtypes = [I, D, D, D, dp, I, dp, I, I, I, I, U, Lg, Lg, I, dp, dp, dp, dp]; L.chan_pairs.restype = None
    return L


def as_pairs(psi0):
    return np.ascontiguousarray(np.stack([psi0.real, psi0.imag], axis=-1), dtype=np.float64)


def check():
    import sim_mag
    C = lib()
    g = np.zeros(2_000_001); C.fill_gauss(12345, g.size, g)
    print('Gaussian generator, 2,000,001 draws: mean %.5f  variance %.5f  third moment %.5f  fourth %.4f (0, 1, 0, 3)' % (g.mean(), g.var(), (g ** 3).mean(), (g ** 4).mean()))
    print('  fraction beyond 3: %.5f (0.00270)   lag-1 correlation %.5f' % ((abs(g) > 3).mean(), np.corrcoef(g[:-1], g[1:])[0, 1]))
    for name, P in (('lowest-Landau-level packet with a force', dict(R=20, alpha=1 / 16, sigma=0.5, force=0.05, launch='lll', x0=-8, y0=2, kick=0.0, filter=60, e0=None, ewidth=0.12)),
                    ('site launch, reversed flux', dict(R=16, alpha=-1 / 8, sigma=2.0, force=0.0, launch='site', x0=1, y0=-2, kick=0.0, filter=0, e0=None, ewidth=0.12))):
        P['times'] = list(np.linspace(0, 40, 21)); P['keep'] = True; P['seed0'] = 7; P['psi0'] = sim_mag.launch_state(P)
        rho, jx, jy, v, cen, _ = sim_mag.one((P, 7))
        Lp = 2 * P['R'] + 1; nf = len(P['times'])
        v64 = np.random.default_rng(7).standard_normal((Lp, Lp))
        out = np.zeros((nf, 3, Lp * Lp)); c = np.zeros((nf, 2))
        C.chan_one(Lp, 2 * np.pi * P['alpha'], P['sigma'], P['force'], np.ascontiguousarray(v64), as_pairs(P['psi0']), nf, np.array(P['times']), 0, Lp - 1, 0, Lp - 1, out, c)
        out = out.reshape(nf, 3, Lp, Lp)
        import mag
        d = [0, 0, 0]
        for k in range(nf):
            sx, sy = mag.site_current(np.array(jx[k], float), np.array(jy[k], float))
            for q, ref in enumerate((rho[k], sx, sy)): d[q] = max(d[q], abs(out[k, q] - ref).max())
        print('%s: largest difference from sim_mag.py over 21 times: probability %.1e, current %.1e, %.1e (stored there in single precision); centre %.1e; largest current %.2e'
              % (name, d[0], d[1], d[2], abs(c - cen).max(), abs(out[:, 1:]).max()))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true'); ap.add_argument('--like'); ap.add_argument('--out')
    ap.add_argument('--crop', type=int, nargs=4, help='xa xb ya yb in site coordinates; default the whole patch')
    ap.add_argument('--pairs', type=int, default=1000); ap.add_argument('--chunk', type=int, default=0)
    ap.add_argument('--threads', type=int, default=8); ap.add_argument('--seed', type=int, default=20261214)
    A = ap.parse_args()
    if A.check: check(); sys.exit()
    src = os.path.join(HERE, 'data', A.like); out = A.out or os.path.join(HERE, 'data', A.like + '_ch'); os.makedirs(out, exist_ok=True)
    m = json.load(open(os.path.join(src, 'meta.json'))); psi0 = np.load(os.path.join(src, 'psi0.npy'))
    R = m['R']; Lp = 2 * R + 1; times = np.array(m['times'], float); nf = len(times)
    xa, xb, ya, yb = A.crop or (-R, R, -R, R); nwx, nwy = xb - xa + 1, yb - ya + 1
    accf = os.path.join(out, 'acc.npz')
    if os.path.exists(accf):
        z = np.load(accf); S1, S2, C1, C2, n = z['S1'].copy(), z['S2'].copy(), z['C1'].copy(), z['C2'].copy(), int(z['n'])
        assert S1.shape == (nf, 3, nwx * nwy), 'the existing accumulator has another window'
    else:
        S1 = np.zeros((nf, 3, nwx * nwy)); S2 = np.zeros_like(S1); C1 = np.zeros((nf, 2)); C2 = np.zeros_like(C1); n = 0
    C = lib(); chunk = A.chunk or max(A.threads, min(A.pairs, 8 * A.threads)); t0 = time.time(); todo = A.pairs
    meta = {k: m[k] for k in m if k not in ('seconds', 'workers', 'samples', 'keep', 'out', 'seed')}
    meta.update(like=A.like, crop=[xa, xb, ya, yb], seed=A.seed, kernel='chan.c', unit='antithetic pair (v, -v)')
    while todo > 0:
        c = min(chunk, todo)
        C.chan_pairs(Lp, 2 * np.pi * m['alpha'], m['sigma'], m['force'], as_pairs(psi0), nf, times, xa + R, xb + R, ya + R, yb + R,
                     A.seed, n, c, A.threads, S1, S2, C1, C2)
        n += c; todo -= c
        np.savez(accf + '.tmp.npz', S1=S1, S2=S2, C1=C1, C2=C2, n=n); os.replace(accf + '.tmp.npz', accf)
        meta['pairs'] = n; meta['samples'] = 2 * n; json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'))
        print('%d pairs  %.0fs  (%.2f s a pair in %d threads)' % (n, time.time() - t0, (time.time() - t0) / (A.pairs - todo), A.threads), flush=True)
    print('done')
