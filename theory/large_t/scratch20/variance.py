"""Angular critical transfer on even functions. Deterministic collocation."""
import argparse
import numpy as np
from scipy.special import roots_legendre

def pressure(h, n, panel_order):
    nodes, weights = roots_legendre(panel_order)
    v = (0.25 * nodes + np.arange(-11.75, 12, 0.5)[:, None]).ravel()
    weight = np.tile(weights * 0.25, 48) * np.exp(-v*v/2)/np.sqrt(2*np.pi)
    theta = np.linspace(0, np.pi/2, n+1)
    mat = np.empty((5, n+1, n+1))
    shifts = np.array([-.01, -.005, 0., .005, .01])
    for i, t in enumerate(theta):
        p = np.sin(t) * v/h - np.cos(t)
        q = np.sin(t)
        length = np.hypot(p, q)
        target = np.minimum(np.arctan2(np.abs(p), q) * (2*n/np.pi), n)
        j = np.minimum(target.astype(int), n-1)
        frac = target - j
        for k, s in enumerate(shifts):
            w = weight * length**(s-1)
            mat[k,i] = np.bincount(j, w*(1-frac), n+1) + np.bincount(j+1, w*frac, n+1)
    logs = []
    for a in mat:
        f = np.ones(n+1)
        for _ in range(500):
            g = a @ f
            val = g.max()
            g /= val
            if np.max(np.abs(f-g)) < 4e-15:
                break
            f = g
        else:
            raise RuntimeError("iteration failed")
        logs.append(np.log(val))
    var = np.dot([-1,16,-30,16,-1], logs)/(12*.005**2)
    return np.exp(logs[2]), var, 2*np.sqrt(var)

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--n', type=int, default=512)
    p.add_argument('--order', type=int, default=64)
    args = p.parse_args()
    for w in [2.309,6.,12.]:
        print(w, args.n, *pressure(1/w, args.n, args.order), flush=True)
