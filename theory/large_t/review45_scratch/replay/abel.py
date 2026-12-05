"""Finite open-square direct diagonalizations, clean and sampled. Energies in J units."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

WIDTHS = (1., .1, .01)
SIGMA = 2.309


def observables(potential):
    side = potential.shape[0]
    L = side // 2
    idx = np.arange(side**2).reshape(side, side)
    H = np.diag(potential.ravel())
    for first, last in [(idx[:-1,:], idx[1:,:]), (idx[:,:-1], idx[:,1:])]:
        H[first, last] = H[last, first] = -1.
    E, U = eigh(H, driver='evd', check_finite=False, overwrite_a=True)
    coord = np.arange(-L, L+1)
    outside = np.maximum(abs(coord[:,None]), abs(coord)) > 10
    marked = U[outside.ravel(), :] * U[idx[L,L], :]
    gram = marked.T @ marked
    gaps2 = (E[:,None] - E)**2
    ratios = [np.sum(gram * (w*w/(w*w+gaps2))) for w in WIDTHS]
    return [*ratios, np.trace(gram)]  # final column is for simple spectrum only


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--radii', type=int, nargs='+', required=True)
    p.add_argument('--count', type=int, required=True)
    p.add_argument('--out', required=True)
    args = p.parse_args()
    radius = max(args.radii)
    rng = np.random.default_rng(451205)
    with Path(args.out).open('w', buffering=1) as out:
        writer = csv.writer(out)
        writer.writerow(['sample', 'radius', 'A1', 'A01', 'A001', 'plateau'])
        for k in range(-1,args.count):
            v = np.zeros((2*radius+1,)*2) if k == -1 else SIGMA*rng.normal(size=(2*radius+1,)*2)
            for L in args.radii:
                sl = slice(radius-L,radius+L+1)
                vals = observables(v[sl,sl])
                writer.writerow([k,L,*vals[:3],vals[3] if k >= 0 else ''])


if __name__ == '__main__':
    main()
