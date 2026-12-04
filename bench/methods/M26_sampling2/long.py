"""Single-thread compact-domain simulations at strong disorder."""
import argparse
import time

import numpy as np

from propagation import Compact, m01, up

PILOTS = [
    (16, 28, [256, 512, 1024], 6),
    (16, 34, [256, 512, 1024], 6),
    (16, 40, [256, 512, 1024], 6),
    (8, 24, [32, 64, 128], 6),
    (8, 40, [32, 64, 128], 6),
    (8, 56, [32, 64, 128], 6),
    (4, 40, [32, 64, 128], 6),
    (4, 64, [32, 64, 128], 6),
    (4, 88, [32, 64, 128], 6),
]
LONG_L = 40
LONG_N = 64
LONG_PLAN_SHARDS = 32
LONG_SHARDS = 48
FAR_L = 50
FAR_N = 32
FAR_SHARDS = 8
FAR_REPAIR_L = 60
FAR_REPAIR_TRIGGER = 0.02


def batch(W, L, times, count, label, name):
    start = time.perf_counter()
    cc = time.process_time()
    solver = Compact(W, L, step=8)
    # A disjoint stream per production shard. Pilot domains use coupled crops.
    rng = np.random.default_rng(np.random.SeedSequence([2602, W, abs(label)]))
    values = np.empty((count, len(times)))
    error = np.empty_like(values)
    predictors = []
    for i in range(count):
        parent_L = L if label >= 0 else {16: 40, 8: 56, 4: 88}[W]
        master = m01.sample_potential(parent_L, W, rng)
        crop = parent_L - L
        v = master[crop:len(master)-crop, crop:len(master)-crop].copy()
        if crop:
            v[[0, -1], :] = 0.
            v[:, [0, -1]] = 0.
        values[i], error[i] = solver.draw(rng, times, v=v, split=True)
        c = L + 1
        predictors.append(v[c-10:c+11, c-10:c+11].copy())
    tail, rounded = map(np.array, zip(*[solver.audit.endpoint_probability_errors(
        int(t / solver.step), W
    ) for t in times]))
    cpu = time.process_time() - cc
    wall = time.perf_counter() - start
    np.savez_compressed(name, W=W, L=L, times=times, samples=values, domain=error,
                        numeric=up(tail+rounded), cpu=cpu, wall=wall, K=solver.K,
                        step=solver.step, potentials=predictors)
    print(name, "CPU", round(cpu, 3), "wall", round(wall, 3),
          "escape", values.mean(axis=0), "volume error", error.mean(axis=0), flush=True)


def refine(shard):
    """Replay the original inner disorder and independently generate an outer rim."""
    with np.load(f"far_{shard:02d}.npz") as original:
        W, L = int(original["W"]), int(original["L"])
        times = original["times"]
        selected = original["domain"][:, -1] > FAR_REPAIR_TRIGGER
        if not np.any(selected):
            return
        cpu_start, wall_start = time.process_time(), time.perf_counter()
        solver = Compact(W, FAR_REPAIR_L, step=int(original["step"]))
        inner_rng = np.random.default_rng(np.random.SeedSequence([2602, W, 100+shard]))
        values, bounds = [], []
        c = L+1
        start = FAR_REPAIR_L-L+1
        interior = slice(start, start+2*L+1)
        for i, calculate in enumerate(selected):
            inner = m01.sample_potential(L, W, inner_rng)
            if not calculate:
                continue
            np.testing.assert_array_equal(inner[c-10:c+11, c-10:c+11], original["potentials"][i])
            rim_rng = np.random.default_rng(np.random.SeedSequence([2612, W, shard, i]))
            potential = m01.sample_potential(FAR_REPAIR_L, W, rim_rng)
            potential[interior, interior] = inner[1:-1,1:-1]
            row, error = solver.draw(rim_rng, times, v=potential, split=True)
            values.append(row)
            bounds.append(error)
        tail, rounding = map(np.array, zip(*[solver.audit.endpoint_probability_errors(
            int(t/solver.step), W
        ) for t in times]))
        cpu, wall = time.process_time()-cpu_start, time.perf_counter()-wall_start
        np.savez_compressed(f"refined_{shard:02d}.npz", W=W, L=FAR_REPAIR_L, times=times,
                            selected=selected, samples=values, domain=bounds, numeric=up(tail+rounding),
                            cpu=cpu, wall=wall, trigger=FAR_REPAIR_TRIGGER)
        print("refined", shard, np.flatnonzero(selected), "CPU", cpu,
              "old boundary errors", original["domain"][selected,-1],
              "new boundary errors", np.array(bounds)[:,-1], flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=["pilot", "production", "far", "refine", "smoke"])
    p.add_argument("shard", type=int, nargs="?")
    args = p.parse_args()
    if args.mode == "production":
        assert 0 <= args.shard < LONG_SHARDS
        batch(16, LONG_L, [256, 512, 1024], LONG_N, args.shard,
              f"long_{args.shard:02d}.npz")
    elif args.mode == "far":
        assert 0 <= args.shard < FAR_SHARDS
        batch(16, FAR_L, [1024, 4096, 10000], FAR_N, 100 + args.shard,
              f"far_{args.shard:02d}.npz")
    elif args.mode == "refine":
        assert 0 <= args.shard < FAR_SHARDS
        refine(args.shard)
    elif args.mode == "pilot":
        for W, L, times, count in PILOTS:
            batch(W, L, times, count, -901,
                  f"pilot_{W}_{L}.npz")
    else:
        batch(16, LONG_L, [256, 512, 1024], 1, 200, "smoke.npz")
