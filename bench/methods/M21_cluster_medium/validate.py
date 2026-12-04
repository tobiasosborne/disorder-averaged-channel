"""Independent propagation, sampling, and exact short-time checks."""
from fractions import Fraction
from itertools import combinations
import json
from math import factorial
from pathlib import Path

import numpy as np
from scipy.sparse import block_diag, coo_array, diags, eye, kron
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv

from dynamics import TIMES, disorder, solve
from anderson import cheb_box_moments, pin_from_moments


def leading_cross_bond():
    # Coefficient in P_esc multiplying t**8 and the alternating moment E[ABAB]
    # for closed return paths with four hops on a single bond and four potentials.
    coefficient = Fraction(0)
    for positions in combinations(range(8), 4):
        site = 0
        word = []
        path = [site]
        for step in range(8):
            if step in positions:
                site = 1-site
            else:
                word.append(site)
            path.append(site)
        if word not in ([0, 1, 0, 1], [1, 0, 1, 0]):
            continue
        for split, endpoint in enumerate(path):
            if endpoint == 0:
                coefficient -= Fraction((-1)**split, factorial(split)*factorial(8-split))
    return coefficient


def main():
    times = np.array([.25, .5, 1., 2., 4.])
    radii = [0, 3, 10]
    p, mass, _, _ = solve(0., 25, 4, 8, times, 1, 210)
    clean = np.array([1 - np.sum(jv(np.arange(-r, r+1), 2*times[:, None])**2, axis=1)**2 for r in radii]).T
    clean_error = np.max(abs(p[0]-clean))
    scalar = np.array([.25, .5, 1.])
    scalar_errors = []
    for w in (1, 16):
        halfwidth = 38
        p, _, _, order = solve(w, halfwidth, 1, 1, scalar, 4, 210)
        for i in range(len(p)):
            v = disorder(w, halfwidth, 1, 1, 210, i)[..., 0, 0]
            for j, r in enumerate(radii):
                psi = np.zeros((2*r+1, 2*r+1))
                psi[r, r] = 1
                moments = cheb_box_moments(v, psi, r, order, 4+w/2)
                reference = 1 - pin_from_moments(moments, scalar, 4+w/2)
                scalar_errors.extend(abs(p[i, :, j]-reference))
    overlap_error = 0.
    for cell in (1, 2, 3, 4):
        a = disorder(8., 14, cell, 8, 210, 0)
        b = disorder(8., 19, cell, 8, 210, 0)
        overlap_error = max(overlap_error, np.max(abs(a-b[5:-5, 5:-5])))
    assert clean_error < 1e-10
    assert max(scalar_errors) < 1e-10
    assert overlap_error == 0
    halfwidth, orbitals, w = 10, 4, 8
    side = 2*halfwidth+1
    tiles = disorder(w, halfwidth, 4, orbitals, 210, 0)
    line = diags((-np.ones(side-1), -np.ones(side-1)), (-1, 1))
    kinetic = kron(line, eye(side)) + kron(eye(side), line)
    site_blocks = [coo_array(v) for v in tiles.reshape(-1, orbitals, orbitals)]
    h = (kron(kinetic, eye(orbitals)) + block_diag(site_blocks)).tocsr()
    initial = np.zeros(h.shape[0])
    initial[(halfwidth*side+halfwidth)*orbitals] = 1
    timed = np.array([.25, 4.])
    p, _, _, _ = solve(w, halfwidth, 4, orbitals, timed, 1, 210)
    matrix_error = 0.
    for i, t in enumerate(timed):
        state = expm_multiply(-1j*t*h, initial).reshape(side, side, orbitals)
        for j, r in enumerate(radii):
            region = slice(halfwidth-r, halfwidth+r+1)
            escape = 1-np.sum(abs(state[region, region])**2)
            matrix_error = max(matrix_error, abs(escape-p[0,i,j]))
    assert matrix_error < 2e-11
    replay_error = 0.
    for w, cell, halfwidth in ((8, 1, 46), (16, 4, 38), (4, 1, 58)):
        file = Path(f"data/core_w{w}_c{cell}.npy")
        if file.exists():
            saved = np.load(file)[:2]
            replay, _, _, _ = solve(w, halfwidth, cell, 8, TIMES[TIMES <= 64], len(saved), 210)
            replay_error = max(replay_error, np.max(abs(replay-saved)))
    assert replay_error < 2e-11
    coeff = leading_cross_bond()
    result = dict(clean_error=clean_error, clean_mass=mass, scalar_error=max(scalar_errors),
                  overlap_error=overlap_error, replay_error=replay_error, matrix_error=matrix_error,
                  bond_coeff=str(coeff), site_coeff=str(-4*coeff/144))
    Path("data/validation.json").write_text(json.dumps(result, indent=2)+"\n")
    print(result, flush=True)


if __name__ == "__main__":
    main()
