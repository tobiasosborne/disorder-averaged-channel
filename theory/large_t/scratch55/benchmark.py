"""Sample nested open squares. Save per-field data, before averaging."""
import os
import sys
import time
from pathlib import Path

import numpy as np
from scipy.linalg import eigh
from scipy.sparse import diags, eye, kron

SIGMA = 2.309
SIZES = (41, 55, 69)
SEED = 5512309
TIMES = np.unique(np.r_[np.arange(0, 20.25, .25), np.arange(21, 101),
                        np.arange(102, 202, 2), np.geomspace(205, 8192, 51)])
EDGES = np.array([-np.inf, -8, -6, -5, -4, -3, -2, 0, 2, 3, 4, 5, 6, 8, np.inf])
LENGTH_EDGES = np.array([0, 2, 3, 4, 5, 6, 8, np.inf])
THRESHOLDS = np.array([8., 10., 12., 15., 20., 24., 30., 32., 40., 50., 64.])
STATES = ['point'] + [f'{mode}{w}' for w in range(1, 5) for mode in ('rest', 'centre')]
DETECTORS = ['box10', 'box15', 'smooth10', 'r2']

def geometry(side):
    axis = np.arange(side) - (side - 1) / 2
    x, y = [a.ravel() for a in np.meshgrid(axis, axis, indexing='ij')]
    shift = diags([1., 1.], [-1, 1], shape=(side, side), format='csr')
    identity = eye(side, format='csr')
    adjacency = (kron(shift, identity) + kron(identity, shift)).tocsr()
    return x, y, adjacency

def run_field(potential, side, fast=None):
    x, y, adjacency = geometry(side)
    r2 = x*x + y*y
    radius = np.maximum(abs(x), abs(y)).astype(int)
    point = (r2 == 0).astype(float)
    carrier = np.array([1., 1j, -1., -1j])[((x+y).astype(int)) % 4]
    launches = [point]
    for width in range(1, 5):
        envelope = np.exp(-r2/(4*width**2))
        envelope /= np.linalg.norm(envelope)
        launches.extend((envelope, envelope * carrier))
    psi = np.stack(launches, axis=-1)
    detector = np.array([radius > 10, radius > 15, -np.expm1(-r2/100.), r2], dtype=float)
    matrix = -adjacency.toarray(order='F')
    matrix.flat[::matrix.shape[0]+1] += SIGMA * potential.ravel()
    energy, vectors = eigh(matrix, driver='evd', overwrite_a=True, check_finite=False)
    coefficients = vectors.T @ psi
    weights = abs(coefficients)**2
    vectors_squared = vectors**2
    plateau = detector @ (vectors_squared @ weights)
    hist = np.array([weights[(lo <= energy) & (energy < hi)].sum(axis=0)
                     for lo, hi in zip(EDGES[:-1], EDGES[1:])])
    tails = np.array([weights[abs(energy) >= z].sum(axis=0) for z in THRESHOLDS])
    moments = np.stack((energy @ weights, energy**2 @ weights))
    bins = np.stack([weights[:, 0] * ((lo <= abs(energy)) & (abs(energy) < hi))
                     for lo, hi in zip(LENGTH_EDGES[:-1], LENGTH_EDGES[1:])], axis=-1)
    radial = vectors_squared @ bins
    shell_counts = np.bincount(radius)
    profile = np.array([np.bincount(radius, weights=column)/shell_counts for column in radial.T])
    curve = []
    norm_error = float(np.max(abs(weights.sum(axis=0) - 1.)))
    if fast is None:
        fast = os.getenv('PACKET55_FAST') == '1'
    evolution_vectors = vectors.astype(np.float32, order='F') if fast else vectors
    for ts in np.array_split(TIMES, (len(TIMES) + 15)//16):
        time_coeffs = np.exp(-1j*energy[:, None, None]*ts[None, :, None]) * coefficients[:, None, :]
        combined = time_coeffs.reshape(len(energy), -1)
        real = (evolution_vectors @ np.asarray(combined.real, dtype=evolution_vectors.dtype, order='F')).astype(float)
        imag = (evolution_vectors @ np.asarray(combined.imag, dtype=evolution_vectors.dtype, order='F')).astype(float)
        populations = real**2 + imag**2
        norm_error = max(norm_error, float(np.max(abs(populations.sum(axis=0) - 1.))))
        curve.extend((detector @ populations).reshape(len(detector), len(ts), len(launches))
                     .transpose(1, 0, 2))
    return dict(plateau=plateau, hist=hist, tails=tails, moments=moments, profile=profile,
                curve=np.array(curve), norm_error=norm_error, fast=fast)

def main(side, count):
    out = Path(f'benchmark{side}')
    out.mkdir(exist_ok=True)
    full = max(SIZES)
    start = (full-side)//2
    for sample in range(count):
        result = out / f'{sample:03}.npz'
        if result.exists():
            continue
        rng = np.random.default_rng(np.random.SeedSequence([SEED, sample]))
        potential = rng.standard_normal((full, full))[start:start+side, start:start+side]
        then = time.monotonic()
        pending = result.with_suffix('.tmp.npz')
        use_float_products = sample >= int(os.getenv('PACKET55_FAST_FROM', str(count)))
        np.savez_compressed(pending, **run_field(potential, side, fast=use_float_products))
        pending.replace(result)
        print(side, sample, round(time.monotonic()-then, 2), flush=True)

if __name__ == '__main__':
    main(*map(int, sys.argv[1:]))
