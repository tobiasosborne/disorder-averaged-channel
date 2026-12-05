"""Fixed height Green columns and point-launch single-energy source-disc sweep."""
from pathlib import Path
import sys
import time

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from benchmark import geometry, SIGMA, SEED, SIZES

PATCH_SIDES = (*SIZES, 81)
HEIGHTS = (.15, .03)
ENERGIES = (-8, -6, -5, -4, -3, -2, 0, 2, 4, 6, 8)
SWEEP_ENERGIES = (0, 2, 3, 4, 5, 6, 8)
SWEEP_RADII = np.arange(20, 109, 8)
SWEEP_SEED = 551230956

def square(side):
    x, y, adjacency = geometry(side)
    r2 = x*x+y*y
    shell = np.maximum(abs(x), abs(y))
    psi = [(r2 == 0).astype(complex)]
    carrier = np.array([1., 1j, -1., -1j])[((x+y).astype(int)) % 4]
    for width in range(1, 5):
        envelope = np.exp(-r2/(4*width**2))
        envelope /= np.linalg.norm(envelope)
        psi.extend((envelope, envelope * carrier))
    detectors = np.array([np.ones(len(r2)), shell > 10, shell > 15,
                          -np.expm1(-r2/100.), r2])
    return adjacency, np.stack(psi, axis=1), detectors

def patch_samples(count):
    folder = Path('resolvent')
    folder.mkdir(exist_ok=True)
    geom = {side: square(side) for side in PATCH_SIDES}
    for sample in range(count):
        result = folder / f'{sample:03}.npz'
        if result.exists():
            continue
        rng = np.random.default_rng(np.random.SeedSequence([SEED, sample]))
        core = rng.standard_normal((69,69))
        # Use independent exterior; draw the exterior from a different stream.
        ref = np.random.default_rng(np.random.SeedSequence([SEED, sample, 81])).standard_normal((81,81))
        ref[6:-6,6:-6] = core
        values = np.empty((len(PATCH_SIDES),len(HEIGHTS),len(ENERGIES),5,9))
        start = time.monotonic()
        worst = 0.
        for i, side in enumerate(PATCH_SIDES):
            cut = (81-side)//2
            field = ref[cut:cut+side,cut:cut+side].ravel()
            adjacency, psi, detectors = geom[side]
            for j, b in enumerate(HEIGHTS):
                for k, energy in enumerate(ENERGIES):
                    matrix = (sparse.diags(SIGMA*field-energy-1j*b)-adjacency).tocsc()
                    solver = splu(matrix, permc_spec='MMD_AT_PLUS_A')
                    wave = solver.solve(psi)
                    worst = max(worst, np.max(abs(matrix @ wave - psi)))
                    values[i,j,k] = (b/np.pi) * (detectors @ abs(wave)**2)
        pending = result.with_suffix('.tmp.npz')
        np.savez_compressed(pending, values=values, residual=worst)
        pending.replace(result)
        print(sample, round(time.monotonic()-start,2), flush=True)

def sweep_geometry(radius):
    axis = np.arange(-radius-1, radius+2)
    x, y = [a.ravel() for a in np.meshgrid(axis,axis,indexing='ij')]
    shell = abs(x)+abs(y)
    inside = shell <= radius
    outside = shell == radius+1
    _, _, adjacency = geometry(len(axis))
    interior = adjacency[inside][:,inside].tocsc()
    cut = adjacency[outside][:,inside].tocsr()
    detector = np.maximum(abs(x[inside]),abs(y[inside])) > 10
    detector_out = np.maximum(abs(x[outside]),abs(y[outside])) > 10
    source = ((x[inside] == 0) & (y[inside] == 0)).astype(complex)
    return interior, cut, detector, detector_out, source, inside

def interval(wave, residual, mask, outmask, b, delta):
    radius = np.linalg.norm(residual)/(2*b) + delta/b
    center = np.hypot(np.linalg.norm(wave[mask]),np.linalg.norm(residual[outmask])/(2*b))
    return max(0.,center-radius)**2, (center+radius)**2

def sweep_samples(count):
    folder = Path('sweep')
    folder.mkdir(exist_ok=True)
    for sample in range(count):
        result = folder / f'{sample:03}.npz'
        if result.exists():
            continue
        rng = np.random.default_rng(np.random.SeedSequence([SWEEP_SEED,sample]))
        cap = int(max(SWEEP_RADII))
        field = SIGMA*rng.standard_normal((2*cap+3,)*2)
        rows = np.full((len(HEIGHTS), len(SWEEP_ENERGIES), len(SWEEP_RADII), 5), np.nan)
        lo = np.zeros(rows.shape[:2])
        hi = np.ones(rows.shape[:2])
        start = time.monotonic()
        for k,radius in enumerate(SWEEP_RADII):
            if np.all(hi-lo <= .01):
                break
            adjacency, cut, mask, outmask, source, inside = sweep_geometry(radius)
            offset = cap-radius
            side = 2*radius+3
            potential = field[offset:offset+side,offset:offset+side].ravel()[inside]
            for i,b in enumerate(HEIGHTS):
                for j,energy in enumerate(SWEEP_ENERGIES):
                    if hi[i,j]-lo[i,j] <= .01:
                        continue
                    matrix = (sparse.diags(potential-energy-1j*b)-adjacency).tocsc()
                    wave = splu(matrix,permc_spec='MMD_AT_PLUS_A').solve(source)
                    delta = np.linalg.norm(matrix @ wave-source)
                    residual = cut @ wave
                    d_lo,d_hi = interval(wave,residual,mask,outmask,b,delta)
                    c_lo,c_hi = interval(wave,residual,~mask,~outmask,b,delta)
                    lo[i,j] = max(lo[i,j],d_lo/(d_lo+c_hi))
                    hi[i,j] = min(hi[i,j],1. if d_hi+c_lo == 0 else d_hi/(d_hi+c_lo))
                    rows[i,j,k] = [lo[i,j],hi[i,j],
                                   np.linalg.norm(wave[mask])**2/np.linalg.norm(wave)**2,
                                   np.linalg.norm(residual),delta]
        pending = result.with_suffix('.tmp.npz')
        np.savez_compressed(pending,rows=rows)
        pending.replace(result)
        print(sample, round(time.monotonic()-start,2), flush=True)

if __name__ == '__main__':
    mode, count = sys.argv[1:]
    {'patch':patch_samples,'sweep':sweep_samples}[mode](int(count))
