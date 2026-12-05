"""Decompose the diagonal ensemble by the actual spectral energies."""
from pathlib import Path
import os
import sys
import time

import numpy as np
from scipy.linalg import eigh

from benchmark import SEED, SIGMA, SIZES
from energy import square

def main(count, count81):
    for side in (*SIZES,81):
        folder = Path(f'bands{side}')
        folder.mkdir(exist_ok=True)
        adjacency, psi, detectors = square(side)
        for sample in range(count81 if side == 81 else count):
            result = folder / f'{sample:03}.npz'
            if result.exists():
                continue
            start = time.monotonic()
            core = np.random.default_rng(np.random.SeedSequence([SEED,sample])).standard_normal((69,69))
            if side == 81:
                potential = np.random.default_rng(np.random.SeedSequence([SEED,sample,81])).standard_normal((81,81))
                potential[6:-6,6:-6] = core
            else:
                margin = (69-side)//2
                potential = core[margin:margin+side,margin:margin+side]
            fast = os.getenv('PACKET55_BANDFAST') == '1'
            dtype = np.float32 if fast else np.float64
            matrix = -adjacency.astype(dtype).toarray(order='F')
            matrix.flat[::matrix.shape[0]+1] += SIGMA * potential.ravel()
            energy, vectors = eigh(matrix, driver='evd', overwrite_a=True,check_finite=False)
            loss = detectors @ (vectors**2)
            weights = abs(vectors.T @ psi)**2
            marks = np.array([loss[:,(lo <= abs(energy)) & (abs(energy)<hi)]
                              @ weights[(lo <= abs(energy)) & (abs(energy)<hi)]
                              for lo,hi in ((0,2),(2,4),(4,np.inf))])
            pending = result.with_suffix('.tmp.npz')
            np.savez_compressed(pending, marks=marks, fast=fast)
            pending.replace(result)
            print(side,sample,round(time.monotonic()-start,2),flush=True)

if __name__ == '__main__':
    main(*map(int, sys.argv[1:]))
