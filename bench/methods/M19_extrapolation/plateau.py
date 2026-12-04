"""Paired finite-volume infinite-time checks kept separate from all fitting."""
import json
from time import perf_counter

import numpy as np
from scipy.linalg import eigh

from train import RADII, ROOT, anderson

VOLUMES = (12, 16)
DISORDER = (8, 16)
DRAWS = 48


def finite_escapes(v):
    side = v.shape[0]
    half = side//2
    idx = np.arange(v.size).reshape(side, side)
    h = np.diag(v.ravel())
    for a, b in ((idx[1:, :],idx[:-1,:]), (idx[:,1:],idx[:,:-1])):
        h[a, b] = h[b, a] = -1
    _, vec = eigh(h, overwrite_a=True, check_finite=False)
    initial = vec[idx[half,half],:]**2
    results = []
    for r in RADII:
        box = idx[half-r:half+r+1,half-r:half+r+1].ravel()
        results.append(1 - np.sum(vec[box,:]**2, axis=0) @ initial)
    return results


def run():
    rows = []
    for W in DISORDER:
        start = perf_counter()
        rng = np.random.default_rng([1909, W])
        tall = max(VOLUMES)
        vals = np.empty((len(VOLUMES), DRAWS, len(RADII)))
        for j in range(DRAWS):
            v = anderson.sample_potential((2*tall+1,)*2, W, rng)
            for i, L in enumerate(VOLUMES):
                inner = slice(tall-L,tall+L+1)
                vals[i,j] = finite_escapes(v[inner,inner])
        for i, r in enumerate(RADII):
            diff = vals[1,:,i]-vals[0,:,i]
            rows.append(dict(W=W, volumes=VOLUMES, R=r, value=vals[:,:,i].mean(1).tolist(),
                             se=(vals[:,:,i].std(1,ddof=1)/np.sqrt(DRAWS)).tolist(), n=DRAWS,
                             paired_difference=float(diff.mean()),
                             difference_se=float(diff.std(ddof=1)/np.sqrt(DRAWS))))
        print(f"W={W} paired ED wall={perf_counter()-start:.3f}s", flush=True)
    (ROOT / "plateau.json").write_text(json.dumps(rows, allow_nan=False) + "\n")


if __name__ == "__main__":
    run()
