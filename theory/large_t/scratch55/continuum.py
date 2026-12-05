"""Sample scaled open boxes with nested cell averages of a common white noise."""
from pathlib import Path
import sys
import time

import numpy as np
from scipy.special import jv
from scipy.sparse import diags

from benchmark import geometry

SEED = 551230912
WIDTHS = (2, 4, 8)
GAMMAS = (.5, 1., 2., 4.)
TAU = np.array([0, .125, .25, .5, .75, 1., 1.5, 2., 3., 4.])
MAX_RADIUS = 16

def evolved(hamiltonian, psi, scale, times, extra):
    """Chebyshev–Bessel approximation. The frequency shift is a global phase."""
    angles = scale * times
    degree = int(max(angles) + extra + 12 * max(angles)**(1/3))
    orders = np.arange(degree + 1)
    weights = (2 * jv(orders[:, None], angles[None, :])) * ((-1j)**(orders % 4))[:, None]
    weights[0] /= 2
    output = np.zeros((len(psi), len(times)), complex)
    previous = psi
    current = hamiltonian @ psi
    for start in range(0, degree+1, 64):
        stop = min(start+64, degree+1)
        basis = np.empty((stop-start, len(psi)))
        for index in range(start, stop):
            basis[index-start] = previous
            previous, current = current, 2*(hamiltonian @ current)-previous
        output.real[:] += basis.T @ weights[start:stop].real
        output.imag[:] += basis.T @ weights[start:stop].imag
    return output

def run_field(noise, radius, width, gamma, extra=24):
    stride = 8//width
    side = 2*radius*width
    start = (noise.shape[0]-side*stride)//2
    inside = noise[start:start+side*stride, start:start+side*stride]
    potential = ((gamma/width)
                 * inside.reshape(side,stride,side,stride).sum(axis=(1,3)).ravel()/stride)
    x, y, adjacency = geometry(side)
    r2 = (x*x+y*y)/width**2
    psi = np.exp(-r2/4)
    psi /= np.linalg.norm(psi)
    scale = 4+np.max(abs(potential))
    matrix = (diags(potential)-adjacency)/scale
    population = abs(evolved(matrix, psi, scale, width**2 * TAU, extra))**2
    detector = np.array([-np.expm1(-r2/9), (np.maximum(abs(x), abs(y))/width > 3), r2])
    return detector @ population, np.max(abs(population.sum(axis=0)-1))

def main(count, outer_count):
    folder = Path('continuum')
    folder.mkdir(exist_ok=True)
    for sample in range(count):
        result = folder / f'{sample:03}.npz'
        if result.exists():
            continue
        rng = np.random.default_rng(np.random.SeedSequence([SEED, sample]))
        noise = rng.standard_normal((2*MAX_RADIUS*8,)*2)
        start = time.monotonic()
        values = np.empty((len(GAMMAS), len(WIDTHS), 3, len(TAU)))
        bigger = np.full((len(GAMMAS),3,len(TAU)), np.nan)
        norm = 0.
        for i, gamma in enumerate(GAMMAS):
            for j, width in enumerate(WIDTHS):
                values[i,j], error = run_field(noise, 12, width, gamma)
                norm = max(norm,error)
            if sample < outer_count:
                bigger[i], error = run_field(noise, MAX_RADIUS, 8, gamma)
                norm = max(norm,error)
        repeat = np.max(abs(run_field(noise, 12, 8, 4., extra=60)[0]-values[-1,-1])) if sample == 0 else np.nan
        np.savez_compressed(result, values=values, bigger=bigger, norm_error=norm, repeat=repeat)
        print(sample, round(time.monotonic()-start,2), flush=True)

if __name__ == '__main__':
    main(*map(int, sys.argv[1:]))
