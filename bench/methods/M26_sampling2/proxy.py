"""Cheap landscape and coarse dynamic predictors, paired with reference draws."""
import json
from pathlib import Path
import time

from numba import njit
import numpy as np

from propagation import direct, Direct, m01, up
from long import LONG_PLAN_SHARDS


@njit(cache=True)
def landscape(v, shift, sign, iterations=36):
    """Jacobi on (H+shift)u=1 for a positive matrix, zero boundary."""
    side = len(v)
    u = np.zeros_like(v)
    z = np.zeros_like(v)
    inv = 1. / (shift + sign * v)
    for _ in range(iterations):
        for i in range(1, side-1):
            for j in range(1, side-1):
                z[i,j] = inv[i,j] * (1 + u[i-1,j] + u[i+1,j] + u[i,j-1] + u[i,j+1])
        u, z = z, u
    return u


def features(v, W):
    L = v.shape[0] // 2
    padded = np.pad(v, 1)
    c = L+1
    sites = ((c-1, c), (c+1, c), (c, c-1), (c, c+1))
    u, r = (landscape(padded, 5 + W / 2, sign) for sign in (1, -1))
    # Sign-even low-band landscape features. They are proxy values only.
    local = max(u[c,c], r[c,c])
    neighbor = max(sum(u[i,j] for i,j in sites), sum(r[i,j] for i,j in sites)) / 4
    radial = max(np.mean(u[c-3:c+4,c-3:c+4]), np.mean(r[c-3:c+4,c-3:c+4]))
    detuning = min(abs(padded[c,c]-padded[i,j]) for i,j in sites)
    return local, neighbor, radial, detuning


def archived(W):
    root = Path(m01.__file__).parent
    records = sorted(root.glob(f"W{W}_t64_4*.npz"))
    all_v, all_x, all_domain = [], [], []
    cpu = 0.
    for p in records:
        with np.load(p) as data:
            meta = json.loads(data["meta"].item())
            x = data["samples"][:, 0, 1]
            rng = np.random.default_rng(np.random.SeedSequence([20261204, W, meta["label"]]))
            values = []
            for _ in x:
                v = m01.sample_potential(meta["L"], W, rng)
                c = meta["L"] + 1
                values.append(v[c-10:c+11, c-10:c+11].copy())
            all_v.extend(values)
            all_x.extend(x)
            all_domain.extend(data["domain"][:, 0])
            cpu += meta["cpu_s"]
    a = 4 + W / 2
    degree = m01.choose_degree(a*64)
    coefficient = m01.coefficients([64], a, degree)[0]
    truncation, rounding, _ = m01.arithmetic.local_allowance(a, W, 64, coefficient)
    return np.asarray(all_v), np.asarray(all_x), np.asarray(all_domain), cpu, up(truncation+rounding)


def predictors(W, t, pots):
    c = pots.shape[1] // 2
    features(pots[0], W)
    start = time.process_time()
    cheap = np.array([features(v, W) for v in pots])
    landscape_cpu = (time.process_time()-start)/len(pots)
    a = 4 + W / 2
    K = m01.choose_degree(a*t)
    coeff = m01.coefficients([t], a, K)[0]
    parts = np.where(np.arange(K+1) % 2, coeff.imag, coeff.real)
    def coarse(v, L):
        inside = v[c-L:c+L+1,c-L:c+L+1]
        return np.clip(direct(np.pad(inside, 1), 3, a, parts)[0], 0, 1)
    columns = []
    times = [landscape_cpu] * cheap.shape[1]
    coarse_radii = (5, 8, 10) if t == 64 else (10,)
    for L in coarse_radii:
        coarse(pots[0], L)
        start = time.process_time()
        columns.append(np.array([coarse(v, L) for v in pots]))
        times.append((time.process_time()-start)/len(pots))
    return np.column_stack((cheap, *columns)), times


def benchmark(selection="all"):
    if selection not in {"all", "archive", "long"}:
        raise ValueError(f"Unknown proxy selection {selection}")
    cases = [(4, 64), (8, 64), (16, 64), (16, 1024)]
    for W, t in cases:
        if selection == "archive" and t != 64:
            continue
        if selection == "long" and t == 64:
            continue
        if t == 64:
            pots, x, domain, cpu, numeric = archived(W)
        else:
            files = sorted(Path(".").glob("long_*.npz"))[:LONG_PLAN_SHARDS]
            if not files:
                continue
            pots, x, domain, cpu = [], [], [], 0.
            numeric = 0.
            for f in files:
                with np.load(f) as d:
                    pots.extend(d["potentials"])
                    x.extend(d["samples"][:,-1])
                    domain.extend(d["domain"][:,-1])
                    numeric = max(numeric, float(d["numeric"][-1]))
                    cpu += float(d["cpu"])
            pots, x, domain = np.asarray(pots), np.asarray(x), np.asarray(domain)
        pred, costs = predictors(W, t, pots)
        # Independent cheap pilot for centering the strongest physics proxy (fixed L=10).
        path = Path(f"proxy_{W}_{t}.npz")
        if path.exists():
            with np.load(path) as old:
                calibration = old["calibration"]
                calibration_cpu = float(old["calibration_cpu"])
        else:
            rng = np.random.default_rng(np.random.SeedSequence([2608, W, t]))
            start = time.process_time()
            calib_n = 4096 if t == 64 else 2048
            a = 4 + W/2
            order = m01.choose_degree(a*t)
            coef = m01.coefficients([t], a, order)[0]
            parts = np.where(np.arange(order+1) % 2, coef.imag, coef.real)
            calibration = np.empty(calib_n)
            for i in range(calib_n):
                v = np.zeros((23, 23))
                v[1:-1,1:-1] = W * (rng.random((21,21)) - .5)
                calibration[i] = np.clip(direct(v, 3, a, parts)[0], 0, 1)
            calibration_cpu = time.process_time()-start
        np.savez_compressed(path, W=W, t=t, x=x, domain=domain, numeric=numeric,
                            pred=pred, costs=costs, baseline_cpu=cpu/len(x),
                            calibration=calibration, calibration_cpu=calibration_cpu)
        print("proxy", W, t, "CPU per coarse proxy", costs[-1], flush=True)


def timing():
    rows = []
    rng = np.random.default_rng(10826)
    for W in (1, 2, 4, 8, 16):
        for t in (16, 32, 64, 128):
            s = Direct(W, 3, t)
            s.evaluate(s.draw(rng))
            start = time.process_time()
            count = 8
            for _ in range(count):
                s.evaluate(s.draw(rng))
            rows.append(dict(W=W, t=t, K=s.K, L=s.L, cpu=(time.process_time()-start)/count))
    Path("local_timing.json").write_text(json.dumps(rows, indent=2) + "\n")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "timing":
        timing()
    else:
        benchmark(sys.argv[1] if len(sys.argv) > 1 else "all")
