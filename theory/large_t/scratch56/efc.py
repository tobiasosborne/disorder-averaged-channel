"""Sampled float64 diagnostic for Report 56. This is not a proof step.

Compare equal-coordinate displacements on Gaussian open squares at the benchmark.
For each displacement average both diagonal orientations and all fitting translates
in one independent field. Validate eigenpairs by the Frobenius residual.
"""
import argparse
import time
import numpy as np
from scipy.linalg import eig_banded


def experiment(side, seed):
    start = time.monotonic()
    size = side * side
    rng = np.random.Generator(np.random.PCG64(seed))
    diagonals = np.zeros((side + 1, size), dtype=np.float64, order="F")
    q = 2.309 * rng.standard_normal(size)
    diagonals[0] = q
    diagonals[1, :-1] = -1
    diagonals[1, side-1::side] = 0
    diagonals[side, :-side] = -1
    e, u = eig_banded(diagonals, lower=True, overwrite_a_band=True, check_finite=True)
    total = 0.
    for left in range(0, size, 128):
        m = u[:, left:left+128].reshape(side, side, -1)
        res = (q.reshape(side,side,1) - e[None,None,left:left+128]) * m
        res[1:] -= m[:-1]
        res[:-1] -= m[1:]
        res[:,1:] -= m[:,:-1]
        res[:,:-1] -= m[:,1:]
        total += np.square(res).sum()
    print("sampled float64 side", side, "seed", seed, "eig_residual_rms", np.sqrt(total/size), flush=True)
    np.abs(u, out=u)
    u = u.reshape(side,side,size)
    for k in range(10, side, 10):
        a = np.einsum("ijk,ijk->ij",u[:-k,:-k],u[k:,k:])
        b = np.einsum("ijk,ijk->ij",u[:-k,k:],u[k:,:-k])
        pair = np.concatenate((a.ravel(),b.ravel()))
        print(2*k, pair.size, "%.9g" % pair.mean(), "%.9g" % pair.max(), flush=True)
    print("elapsed_seconds", round(time.monotonic()-start, 3), flush=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("side", type=int)
    p.add_argument("seed", type=int)
    args = p.parse_args()
    experiment(args.side, args.seed)

