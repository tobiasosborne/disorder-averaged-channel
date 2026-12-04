"""Quick v0 reference (plain MC + exact-locality Chebyshev).  Init A only; all R from one run per W.
Usage: python reference/make_v0.py   (run from bench/)"""
import sys, os, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "common"))
import numpy as np
import anderson as A
from multiprocessing import Pool

TIMES = np.array([0.25, 0.5, 1, 2, 4, 8, 16, 32, 64], float)
RS = [0, 3, 10]
RMAX = 10
N = 200
EPS = 1e-10
DELTA = 1e-2


def run_W(W):
    t0 = time.time()
    rng = np.random.default_rng(1000 + int(W))
    a = A.spectral_radius_bound(W)
    K = A.cheb_order(a * TIMES.max(), EPS)
    Ldom = int(np.ceil((K - 1) / 2)) + RMAX + 1
    n = 2 * Ldom + 1
    psi0 = A.initial_state(RMAX, "A")
    out = np.empty((N, len(RS), len(TIMES)))
    k = np.arange(K + 1); phase = (-1j) ** (k % 4)
    from scipy.special import jv
    C = np.array([2.0 * jv(k, a * t) * phase for t in TIMES]); C[:, 0] *= 0.5
    for s in range(N):
        v = A.sample_potential((n, n), W, rng)
        M = A.cheb_box_moments(v, psi0, RMAX, K, a)
        psi = np.tensordot(C, M, axes=(1, 0))          # (nt, 21, 21)
        dens = np.abs(psi) ** 2
        for ir, R in enumerate(RS):
            sl = slice(RMAX - R, RMAX + R + 1)
            out[s, ir] = 1.0 - dens[:, sl, sl].sum(axis=(1, 2))
    return W, out, time.time() - t0, K, Ldom


if __name__ == "__main__":
    Ws = [16.0, 8.0, 4.0, 2.0, 1.0]
    rows = ["method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,n_samples,stderr,wall_s,notes"]
    with Pool(3) as pool:
        for W, out, wall, K, Ldom in pool.imap_unordered(run_W, Ws):
            for ir, R in enumerate(RS):
                for it, t in enumerate(TIMES):
                    x = np.clip(out[:, ir, it], 0.0, 1.0)
                    m = x.mean(); se = x.std(ddof=1) / np.sqrt(N)
                    hw = min(A.hoeffding_halfwidth(N, DELTA), A.empirical_bernstein_halfwidth(x, DELTA / 1.0))
                    hw += 3 * EPS
                    rows.append(f"M00_ref_v0,cheb_mc,uniform,{W:g},{R},A,{t:g},{m:.8g},{max(m-hw,0):.8g},{min(m+hw,1):.8g},"
                                f"rigorous-probabilistic(delta=0.02),{N},{se:.3g},{wall:.1f},K={K};Ldom={Ldom}")
            print("done W", W, "wall", wall, flush=True)
            rows_sorted = [rows[0]] + sorted(rows[1:], key=lambda r: (float(r.split(',')[3]), int(r.split(',')[4]), float(r.split(',')[6])))
            with open(os.path.join(os.path.dirname(__file__), "reference_v0.csv"), "w") as f:
                f.write("\n".join(rows_sorted) + "\n")
