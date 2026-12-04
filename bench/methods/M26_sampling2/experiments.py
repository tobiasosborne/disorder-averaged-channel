"""Rare-event and conditional averaging experiments."""
import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.special import jv, roots_legendre

from propagation import Direct, Compact, arb, down, gamma, m01, up, upper_float

RARE_CELLS = [(16, 4), (8, 4), (16, 16), (8, 8), (16, 2), (8, 2), (16, 8)]
R = 10
BITS = 53
BIN_BITS = 2
BIN_SIZE = 2**(BITS - BIN_BITS)
N = 4096


def generator(*label):
    return np.random.default_rng(np.random.SeedSequence([2606, *label]))


def draw_corridor(solver, rng, length):
    """Half the mixture is uniform. The other half mixes four soft resonant paths."""
    raw = rng.integers(0, 2**BITS, size=(solver.size, solver.size), dtype=np.int64)
    c = solver.c
    paths = [(c+sign*np.arange(length+1), c+np.zeros(length+1, dtype=int))
             for sign in (-1, 1)]
    paths += [(y, x) for x, y in paths]
    if rng.integers(2):
        x, y = paths[rng.integers(4)]
        match = rng.integers(4, size=length) == 0
        for j in np.flatnonzero(match) + 1:
            raw[x[j], y[j]] = (raw[x[j], y[j]] % BIN_SIZE
                                + (raw[x[j-1], y[j-1]] // BIN_SIZE) * BIN_SIZE)
    bins = raw // BIN_SIZE
    exact_numer = 0
    for x, y in paths:
        path = bins[x, y]
        matches = np.count_nonzero(path[1:] == path[:-1])
        exact_numer += 7**int(matches) * 3**(length-int(matches))
    denominator = 4**(length+1)
    # All integers fit exactly in binary64, and the division is the only rounding.
    weight = (2 * denominator) / (exact_numer + denominator)
    v = solver.W * (raw * 2.**-BITS - 0.5)
    v[[0, -1], :] = 0.
    v[:, [0, -1]] = 0.
    return v, weight


def rare(index):
    W, t = RARE_CELLS[index]
    solver = Direct(W, R, t)
    data = {}
    for length in (0, 4, 11):
        rng = generator(0, index, length)
        clock = time.process_time()
        wall = time.perf_counter()
        values, complements, weights = np.empty(N), np.empty(N), np.ones(N)
        for i in range(N):
            if length:
                v, weights[i] = draw_corridor(solver, rng, length)
            else:
                v = solver.draw(rng)
            values[i], complements[i] = solver.evaluate(v)
        suffix = str(length)
        data["cpu"+suffix] = time.process_time() - clock
        data["wall"+suffix] = time.perf_counter() - wall
        lo, hi = solver.endpoints(values, weights if length else None)
        data["estimate"+suffix] = values * weights
        data["weight"+suffix] = weights
        data["lo"+suffix], data["hi"+suffix] = lo, hi
        data["difference"+suffix] = np.abs(values-complements)
        print(W, t, length, "cpu", round(data["cpu"+suffix], 3),
              "mean", values.mean(), "weighted mean", (values * weights).mean(), flush=True)
    np.savez_compressed(f"rare_{index}.npz", W=W, t=t, R=R, L=solver.L, K=solver.K,
                        U=solver.support, volume=solver.volume, **data)


def deep():
    """Relative-precision stress test at early times with exterior-only roundoff audit."""
    W = 16
    count = 32768
    for i, t in enumerate((0.25, 0.5, 1, 2)):
        solver = Direct(W, R, t, projected=True)
        rng = generator(7, i)
        start = time.perf_counter()
        cpu = time.process_time()
        x = np.empty(count)
        for j in range(count):
            x[j], _ = solver.evaluate(solver.draw(rng))
        lo, hi = solver.endpoints(x)
        np.savez_compressed(f"deep_{i}.npz", W=W, R=R, t=t, x=x, lo=lo, hi=hi,
                            U=solver.support, L=solver.L, K=solver.K, cpu=time.process_time()-cpu,
                            wall=time.perf_counter()-start, volume=solver.volume,
                            amplitude=solver.amplitude_error)
        print("deep", t, "mean", x.mean(), "mean enclosure spread", (hi-lo).mean(), flush=True)


def mutation(solver, v, rng):
    """Uniform-reversible refresh, with steps of several sizes for tail exploration."""
    pick = rng.random()
    c = solver.c
    if pick < 0.08:
        return solver.draw(rng)
    out = v.copy()
    if pick < 0.2:
        out[c-12:c+13, c-12:c+13] = solver.W * (rng.random((25, 25)) - .5)
    elif pick < 0.55:
        x, y = rng.integers(c-10, c+11, size=2)
        out[x-1:x+2, y-1:y+2] = solver.W * (rng.random((3, 3)) - .5)
    else:
        x, y = rng.integers(c-11, c+12, size=(2, 4))
        out[x, y] = solver.W * (rng.random(4) - .5)
    return out


def multicanonical(solver, cut, bias, rng, burn, count):
    v = solver.draw(rng)
    x = solver.evaluate(v)[0]
    bin_id = np.searchsorted(cut, x)
    out = np.empty(count)
    accepted = 0
    labels = np.empty(count, dtype=int)
    for i in range(burn+count):
        u = mutation(solver, v, rng)
        y = solver.evaluate(u)[0]
        trial = np.searchsorted(cut, y)
        if rng.random() * bias[bin_id] < bias[trial]:
            v, x, bin_id = u, y, trial
            accepted += i >= burn
        if i >= burn:
            out[i-burn] = x
            labels[i-burn] = bin_id
    weights = 1. / bias[labels]
    p_bin = np.bincount(labels, weights=weights, minlength=len(bias)) / weights.sum()
    return out, weights, p_bin, accepted / count


def splitting(solver, cut, n, steps, rng):
    """Fixed-level particle estimate of the mean and of the last tail probability."""
    states = np.array([solver.draw(rng) for _ in range(n)])
    score = np.array([solver.evaluate(v)[0] for v in states])
    mass, estimate, cost = 1., 0., n
    acc, attempts = 0, 0
    for threshold in cut:
        alive = score >= threshold
        estimate += mass * np.mean(np.where(alive, 0., score))
        mass *= alive.mean()
        if mass == 0.:
            return estimate, mass, cost, acc, attempts
        parent = rng.choice(np.flatnonzero(alive), n, replace=True)
        states = states[parent]
        score = score[parent]
        for j in range(n):
            for _ in range(steps):
                u = mutation(solver, states[j], rng)
                x = solver.evaluate(u)[0]
                cost += 1
                attempts += 1
                if x >= threshold:
                    states[j], score[j] = u, x
                    acc += 1
    estimate += mass * score.mean()
    return estimate, mass, cost, acc, attempts


def tails(index):
    W, t = RARE_CELLS[index]
    solver = Direct(W, R, t)
    rng = generator(1, index)
    pilot_n = 1536
    pilot = np.array([solver.evaluate(solver.draw(rng))[0] for _ in range(pilot_n)])
    cut = np.quantile(pilot, [.02, .10, .25, .50, .75, .90, .98, .995, .999])
    cut = np.r_[cut, cut[-1] * np.array([1.5, 2.5, 4., 7.])]
    bias = 1. / (np.bincount(np.searchsorted(cut, pilot), minlength=len(cut)+1) + 1.)
    clocks = []
    chains = []
    burn, count, chain_n = (384, 2048, 8) if t <= 4 else (256, 1024, 6)
    for i in range(chain_n):
        cc = time.process_time()
        chains.append(multicanonical(solver, cut, bias, generator(2, index, i), burn, count))
        clocks.append(time.process_time()-cc)
    clock = time.process_time()
    split_cut = np.quantile(pilot, [.7, .94, .988])
    split = np.asarray([splitting(solver, split_cut, 80 if t <= 4 else 48, 3, generator(3, index, i))
                        for i in range(32 if t <= 4 else 16)])
    split_cpu = time.process_time() - clock
    print(W, t, "tail experiments CPU", sum(clocks), split_cpu, flush=True)
    np.savez_compressed(f"tails_{index}.npz", W=W, t=t, cut=cut, bias=bias,
                        pilot=pilot, chains=np.stack([x[0] for x in chains]),
                        weights=np.stack([x[1] for x in chains]),
                        hist=np.stack([x[2] for x in chains]),
                        acceptance=[x[3] for x in chains], burn=burn, count=count,
                        chain_cpu=clocks, split_cut=split_cut, split=split, split_cpu=split_cpu)


def gauss_order(W, t, tol=1e-14):
    """Analytic Gauss-Legendre remainder for the disorder-averaged probability."""
    q = 2
    z = 2 * arb(W) * arb(t)
    while True:
        error = z**(2*q) * math.factorial(q)**4 / ((2*q+1)*math.factorial(2*q)**3)
        if error < arb(tol):
            return q, upper_float(error)
        q += 1


def conditional():
    """Integrate the centre or a boundary-corridor site, holding all other sites fixed."""
    for index, (W, t) in enumerate(RARE_CELLS[:2]):
        solver = Direct(W, R, t)
        q, remainder = gauss_order(W, t)
        nodes, weights = roots_legendre(q)
        node_error = arb(0)
        weight_error = arb(0)
        for j in range(q):
            root, weight = arb.legendre_p_root(q, q-1-j, weight=True)
            node_error += (arb(float(weights[j]))/2
                           * abs(arb(W)/2*root - arb(float(W/2*nodes[j]))))
            weight_error += abs(weight-arb(float(weights[j]))) / 2
        integration_error = upper_float(2*t*node_error + solver.support*weight_error
                                        + arb(remainder) + arb(2)**-900)
        reduction_error = upper_float(gamma(2*q+8))
        n = 384
        c = solver.c
        for site_name, (x, y) in (("center", (c, c)), ("corridor", (c+3, c))):
            rng = generator(4, index, 0 if site_name == "center" else 1)
            raw = np.empty(n)
            avg = np.empty(n)
            lo, hi = np.empty(n), np.empty(n)
            coarse = np.empty(n)
            clock = time.process_time()
            v_batch = [solver.draw(rng) for _ in range(n)]
            for i, v in enumerate(v_batch):
                raw[i] = solver.evaluate(v)[0]
            raw_time = time.process_time() - clock
            clock = time.process_time()
            for i, v in enumerate(v_batch):
                f = np.empty(q)
                for j, node in enumerate(nodes):
                    v[x, y] = W/2 * node
                    f[j] = solver.evaluate(v)[0]
                avg[i] = (weights/2) @ f
                lower, upper = solver.endpoints(f)
                l = down(down(float((weights/2)@lower)) / up(1+reduction_error))
                h = up(up(float((weights/2)@upper)) / down(1-reduction_error))
                lo[i] = max(0., down(l-integration_error))
                hi[i] = min(solver.support, up(h+integration_error))
            fine_time = time.process_time() - clock
            clock = time.process_time()
            for i, v in enumerate(v_batch):
                # Cheap three-point alternative for comparison only.
                v[x, y] = 0.
                mid = solver.evaluate(v)[0]
                v[x, y] = W/2 * math.sqrt(3/5)
                right = solver.evaluate(v)[0]
                v[x, y] *= -1
                left = solver.evaluate(v)[0]
                coarse[i] = (4*mid / 9) + (5*(right+left) / 18)
            coarse_time = time.process_time() - clock
            np.savez_compressed(f"conditional_{index}_{site_name}.npz", W=W, t=t, site=site_name,
                                nodes=q, quadrature_bound=remainder, quadrature_plus_grid=integration_error,
                                raw=raw, avg=avg, coarse=coarse, lo=lo, hi=hi, U=solver.support,
                                raw_time=raw_time, fine_time=fine_time, coarse_time=coarse_time)
            print(W, t, site_name, q, "CPU", raw_time, fine_time, coarse_time, flush=True)


def validate():
    from intervals import DELTA, METHODS, intervals

    errors = {}
    rng = generator(5)
    early = []
    for t in (0.25, 0.5, 1, 2, 4):
        solver = Direct(0, R, t, projected=True)
        outside, comp = solver.evaluate(solver.draw(rng))
        # Sum the independent free-lattice Bessel tail to avoid cancellation.
        one_dim = 2 * np.sum(jv(np.arange(R+1, 256), 2*t)**2)
        exact = one_dim * (2-one_dim)
        early.append([t, outside, comp, exact, abs(outside/exact-1.)])
        l, h = solver.endpoints(outside)
        assert l <= exact <= h
    errors["free"] = early
    for W in (8, 16):
        for t in (2, 4, 8):
            solver = Direct(W, R, t)
            larger = Direct(W, R, t)
            larger.L += 8
            larger.size += 16
            diff = []
            for _ in range(4):
                v = larger.draw(rng)
                crop = v[8:-8, 8:-8].copy()
                crop[[0, -1], :] = 0.
                crop[:, [0, -1]] = 0.
                x, comp = solver.evaluate(crop)
                dx, _ = larger.evaluate(v)
                diff.append((abs(x-comp), abs(dx-x)))
                lo, hi = solver.endpoints(x)
                assert lo <= dx <= hi
            errors[f"disorder_{W}_{t}"] = np.max(diff, axis=0).tolist()
    v = m01.sample_potential(24, 16, rng)
    compact = Compact(16, 24)
    timings = []
    for split in (False, True):
        cc = time.process_time()
        x, vol = compact.draw(rng, [16, 64], v=v, split=split)
        timings.append([x.tolist(), vol.tolist(), time.process_time()-cc])
    errors["compact"] = timings
    np.testing.assert_allclose(timings[0][:2], timings[1][:2], rtol=1e-10, atol=1e-13)
    n = 12
    coverage = {}
    for p in (0.15, 0.5, 0.85):
        error = dict.fromkeys(METHODS, 0.)
        for successes in range(n+1):
            x = np.r_[np.zeros(n-successes), np.ones(successes)]
            mass = math.comb(n, successes) * p**successes * (1-p)**(n-successes)
            for name, (l, h) in intervals(x, x, x).items():
                if not l <= p <= h:
                    error[name] += mass
        assert all(error[name] <= DELTA for name in METHODS if name != "clt")
        coverage[str(p)] = error
    errors["binomial_coverage"] = dict(n=n, error=coverage)
    Path("validation.json").write_text(json.dumps(errors, indent=2) + "\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["validate", "rare", "deep", "tails", "conditional"])
    p.add_argument("index", type=int, nargs="?")
    args = p.parse_args()
    if args.index is None:
        globals()[args.mode]()
    else:
        globals()[args.mode](args.index)
