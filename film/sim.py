#!/usr/bin/env python3
"""Sampled disorder average of |<x|exp(-itH)|0>|^2 on a D-dimensional lattice.

H = -J A + sigma diag(v), J = 1, v independent standard Gaussians, open patch of side L = 2R+1,
particle started at the centre. Each sample is propagated by a Chebyshev expansion of the
propagator from one stored time to the next (exact to rounding for the finite patch), and
|psi|^2 is summed over samples at every stored time.

The output is SAMPLED: a finite number of potentials on a finite patch. It is not a result of
the project in the sense of dag.md; it is the material of the film.

  sim.py --dim 2 --R 128 --sigma 2.309 --tmax 1000 --kappa 7 --frames 320 --samples 1024 \
         --workers 6 --out film/data/d2_s2309
"""
import argparse, json, os, time
import numpy as np
from scipy.special import jv
from multiprocessing import Pool


def time_grid(tmax, kappa, frames):
    """t(s) = tau (exp(kappa s) - 1): linear in s at first, exponential later."""
    s = np.linspace(0.0, 1.0, frames + 1)
    tau = tmax / np.expm1(kappa)
    return tau * np.expm1(kappa * s)


def make_apply(diag, b, dim):
    """Return f(psi, out): out = Htilde psi, Htilde = (H - a)/b, diag = (sigma v - a)/b."""
    ib = 1.0 / b
    sl = slice(None)

    def apply(psi, out):
        np.multiply(diag, psi, out=out)
        for ax in range(dim):
            lo = [sl] * dim; hi = [sl] * dim
            lo[ax] = slice(0, -1); hi[ax] = slice(1, None)
            lo = tuple(lo); hi = tuple(hi)
            out[hi] -= ib * psi[lo]
            out[lo] -= ib * psi[hi]
        return out
    return apply


def cheb_step(psi, dt, a, b, apply, work):
    """psi <- exp(-i dt H) psi by the Chebyshev expansion; work = three scratch arrays."""
    z = b * dt
    K = int(z + 12.0 * z ** (1.0 / 3.0) + 24)
    k = np.arange(K + 1)
    c = (2.0 * (-1j) ** k * jv(k, z)).astype(psi.dtype)
    c[0] *= 0.5
    p0, p1, acc = work
    p0[...] = psi
    apply(p0, p1)
    acc[...] = c[0] * p0
    acc += c[1] * p1
    for n in range(2, K + 1):
        # p0 <- 2 Htilde p1 - p0, then swap
        apply(p1, psi)            # psi used as scratch
        psi *= 2.0
        psi -= p0
        p0, p1, psi = p1, psi, p0
        if abs(c[n]) > 0.0:
            acc += c[n] * p1
    out = acc * np.exp(-1j * a * dt).astype(psi.dtype)
    return out


# ---- compiled kernels (numba): one fused pass per Chebyshev term -------------------------------
# All arrays carry a border of one zero site on every side, so the stencil needs no branches.
from numba import njit


@njit(cache=True, fastmath=True)
def _cheb1(psi, diag, ib, c, p0, p1, acc):
    n1 = psi.shape[0] - 1; K = c.shape[0] - 1
    for i in range(1, n1):
        p0[i] = psi[i]
    for i in range(1, n1):
        s = diag[i] * p0[i] - ib * (p0[i - 1] + p0[i + 1])
        p1[i] = s
        acc[i] = c[0] * p0[i] + c[1] * s
    for n in range(2, K + 1):
        cn = c[n]
        for i in range(1, n1):
            s = 2.0 * (diag[i] * p1[i] - ib * (p1[i - 1] + p1[i + 1])) - p0[i]
            p0[i] = s
            acc[i] += cn * s
        p0, p1 = p1, p0
    return acc


@njit(cache=True, fastmath=True)
def _cheb2(psi, diag, ib, c, p0, p1, acc):
    n1 = psi.shape[0] - 1; K = c.shape[0] - 1
    for i in range(1, n1):
        for j in range(1, n1):
            p0[i, j] = psi[i, j]
    for i in range(1, n1):
        for j in range(1, n1):
            s = diag[i, j] * p0[i, j] - ib * (p0[i - 1, j] + p0[i + 1, j] + p0[i, j - 1] + p0[i, j + 1])
            p1[i, j] = s
            acc[i, j] = c[0] * p0[i, j] + c[1] * s
    for n in range(2, K + 1):
        cn = c[n]
        for i in range(1, n1):
            for j in range(1, n1):
                s = 2.0 * (diag[i, j] * p1[i, j]
                           - ib * (p1[i - 1, j] + p1[i + 1, j] + p1[i, j - 1] + p1[i, j + 1])) - p0[i, j]
                p0[i, j] = s
                acc[i, j] += cn * s
        p0, p1 = p1, p0
    return acc


@njit(cache=True, fastmath=True)
def _cheb3(psi, diag, ib, c, p0, p1, acc):
    n1 = psi.shape[0] - 1; K = c.shape[0] - 1
    two = np.float32(2.0)
    for i in range(1, n1):
        for j in range(1, n1):
            for k in range(1, n1):
                p0[i, j, k] = psi[i, j, k]
    for i in range(1, n1):
        for j in range(1, n1):
            for k in range(1, n1):
                s = diag[i, j, k] * p0[i, j, k] - ib * (p0[i - 1, j, k] + p0[i + 1, j, k] + p0[i, j - 1, k]
                                                         + p0[i, j + 1, k] + p0[i, j, k - 1] + p0[i, j, k + 1])
                p1[i, j, k] = s
                acc[i, j, k] = c[0] * p0[i, j, k] + c[1] * s
    for n in range(2, K + 1):
        cn = c[n]
        for i in range(1, n1):
            for j in range(1, n1):
                for k in range(1, n1):
                    s = two * (diag[i, j, k] * p1[i, j, k]
                               - ib * (p1[i - 1, j, k] + p1[i + 1, j, k] + p1[i, j - 1, k]
                                       + p1[i, j + 1, k] + p1[i, j, k - 1] + p1[i, j, k + 1])) - p0[i, j, k]
                    p0[i, j, k] = s
                    acc[i, j, k] += cn * s
        p0, p1 = p1, p0
    return acc


_KERN = {1: _cheb1, 2: _cheb2, 3: _cheb3}


def pad(x):
    return np.pad(x, 1)


def cheb_step_fast(psi, dt, a, b, diag, work, dim):
    """psi <- exp(-i dt H) psi with the compiled kernel; psi, diag, work are zero-bordered arrays,
    diag = (sigma v - a)/b on the interior."""
    z = b * dt
    K = max(2, int(z + 12.0 * z ** (1.0 / 3.0) + 24))
    k = np.arange(K + 1)
    c = (2.0 * (-1j) ** k * jv(k, z)); c[0] *= 0.5
    c = (c * np.exp(-1j * a * dt)).astype(psi.dtype)
    rt = np.float32 if psi.dtype == np.complex64 else np.float64
    acc = _KERN[dim](psi, diag, rt(1.0 / b), c, work[0], work[1], work[2])
    psi[...] = acc
    return psi


def set_daz():
    import ctypes
    lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'libdaz.so'))
    return lib.set_daz_ftz()


def worker(job):
    set_daz()
    (wid, seed, nsamp, dim, R, sigma, times, ctype, outdir, keep_first, snap_frame) = job
    L = 2 * R + 1
    shape = (L,) * dim
    centre = (R,) * dim
    rng = np.random.default_rng(seed)
    F = len(times)
    acc = np.zeros((F,) + shape, dtype=np.float32 if dim == 3 else np.float64)
    snaps = [] if snap_frame is not None else None
    first = None
    t0 = time.time()
    rtype = np.float32 if ctype == np.complex64 else np.float64
    for s in range(nsamp):
        v = rng.standard_normal(shape)
        lo, hi = sigma * v.min() - 2 * dim, sigma * v.max() + 2 * dim
        a = 0.5 * (lo + hi); b = 0.5 * (hi - lo) * 1.01
        diag = pad(((sigma * v - a) / b).astype(rtype))
        pshape = tuple(n + 2 for n in shape); inner = (slice(1, -1),) * dim
        psi = np.zeros(pshape, dtype=ctype); psi[tuple(c + 1 for c in centre)] = 1.0
        work = [np.zeros(pshape, dtype=ctype) for _ in range(3)]
        rec = None
        if keep_first and s == 0:
            rec = np.zeros((F,) + shape, dtype=np.float32)
        for f in range(F):
            if f > 0:
                cheb_step_fast(psi, times[f] - times[f - 1], a, b, diag, work, dim)
            pin = psi[inner]
            dens = pin.real ** 2 + pin.imag ** 2
            acc[f] += dens
            if rec is not None:
                rec[f] = dens
            if snaps is not None and f == snap_frame:
                snaps.append(dens.astype(np.float32))
        if rec is not None:
            np.save(os.path.join(outdir, 'first_sample.npy'), rec)
            np.save(os.path.join(outdir, 'first_potential.npy'), v.astype(np.float32))
        if wid == 0 and (s < 3 or s % max(1, nsamp // 10) == 0):
            print(f'  worker 0: sample {s + 1}/{nsamp}, {time.time() - t0:.0f} s, norm {dens.sum():.6f}', flush=True)
    np.save(os.path.join(outdir, f'acc_{wid:02d}.npy'), acc)
    if snaps is not None:
        np.save(os.path.join(outdir, f'snaps_{wid:02d}.npy'), np.array(snaps))
    return nsamp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dim', type=int, required=True)
    ap.add_argument('--R', type=int, required=True)
    ap.add_argument('--sigma', type=float, required=True)
    ap.add_argument('--tmax', type=float, required=True)
    ap.add_argument('--kappa', type=float, default=7.0)
    ap.add_argument('--frames', type=int, default=320)
    ap.add_argument('--samples', type=int, required=True)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--seed', type=int, default=20261204)
    ap.add_argument('--single', action='store_true', help='complex64 arithmetic')
    ap.add_argument('--keep-first', action='store_true')
    ap.add_argument('--snap-time', type=float, default=None)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    times = time_grid(a.tmax, a.kappa, a.frames)
    snap_frame = None if a.snap_time is None else int(np.argmin(abs(times - a.snap_time)))
    per = [a.samples // a.workers + (1 if i < a.samples % a.workers else 0) for i in range(a.workers)]
    ss = np.random.SeedSequence(a.seed).spawn(a.workers)
    ctype = np.complex64 if a.single else np.complex128
    jobs = [(i, ss[i], per[i], a.dim, a.R, a.sigma, times, ctype, a.out, a.keep_first and i == 0, snap_frame)
            for i in range(a.workers) if per[i] > 0]
    t0 = time.time()
    with Pool(len(jobs)) as pool:
        done = sum(pool.map(worker, jobs))
    acc = None
    for i in range(len(jobs)):
        p = os.path.join(a.out, f'acc_{i:02d}.npy')
        x = np.load(p)
        acc = x.astype(np.float64) if acc is None else acc + x
        os.remove(p)
    mean = (acc / done).astype(np.float32)
    np.save(os.path.join(a.out, 'mean.npy'), mean)
    if snap_frame is not None:
        sn = np.concatenate([np.load(os.path.join(a.out, f'snaps_{i:02d}.npy')) for i in range(len(jobs))])
        np.save(os.path.join(a.out, 'snaps.npy'), sn)
        for i in range(len(jobs)):
            os.remove(os.path.join(a.out, f'snaps_{i:02d}.npy'))
    meta = dict(vars(a), times=times.tolist(), samples_done=done, snap_frame=snap_frame,
                wall_seconds=time.time() - t0, note='SAMPLED; finite patch; J = 1')
    json.dump(meta, open(os.path.join(a.out, 'meta.json'), 'w'), indent=1)
    print(f'done: {done} samples, {time.time() - t0:.0f} s, norm at last time {mean[-1].sum():.6f}')


if __name__ == '__main__':
    main()
