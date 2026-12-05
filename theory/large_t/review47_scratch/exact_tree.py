"""Floating-point cross-check of all joins in an uncompressed binary tree."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import block_diag, solve

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scratch47'))
from patch import hopping

rng = np.random.default_rng(47117)
side = 16
coordinates = [(x, y) for y in range(side) for x in range(side)]
source = (8, 8)
detector = {(x, y) for x, y in coordinates if max(abs(x-8), abs(y-8)) <= 1}
probes = [-1.7, 0.41, 2.4]


def retain(sites):
    inside = set(sites)
    return [p for p in sites if p in detector or any(
        q not in inside and 0 <= q[0] < side and 0 <= q[1] < side
        for q in neighbors(p)
    )]


def neighbors(p):
    x, y = p
    return ((x-1, y), (x+1, y), (x, y-1), (x, y+1))


def leaf(p, choices, energies):
    return [p], [(w, np.array([v]), [np.array([[1/(v-z)]]) for z in energies])
                 for w, v in choices[p]]


def join(left, right):
    left_sites, left_atoms = left
    right_sites, right_atoms = right
    sites = left_sites + right_sites
    seam = np.zeros((len(sites), len(sites)))
    left_positions = {p: i for i, p in enumerate(left_sites)}
    for j, p in enumerate(right_sites, len(left_sites)):
        for q in neighbors(p):
            if q in left_positions:
                i = left_positions[q]
                seam[i, j] = seam[j, i] = -1
    retained = retain(sites)
    idx = [sites.index(p) for p in retained]
    identity = np.eye(len(sites))
    atoms = []
    for lw, lv, lg in left_atoms:
        for rw, rv, rg in right_atoms:
            merged = []
            for gl, gr in zip(lg, rg):
                g = block_diag(gl, gr)
                full = solve(identity + g @ seam, g)
                merged.append(full[np.ix_(idx, idx)])
            atoms.append((lw * rw, np.r_[lv, rv], merged))
    # Witness order follows the alternating concatenations in patch.tree.
    return retained, atoms


def recurse(grid, choices, energies):
    height, width = grid.shape
    if height == width == 1:
        return leaf(grid[0, 0], choices, energies)
    axis = 0 if height == width else 1
    first, second = np.split(grid, 2, axis=axis)
    return join(recurse(first, choices, energies), recurse(second, choices, energies))


def field_order(grid):
    height, width = grid.shape
    if height == width == 1:
        return [grid[0, 0]]
    first, second = np.split(grid, 2, axis=0 if height == width else 1)
    return field_order(first) + field_order(second)


grid = np.empty((side, side), dtype=object)
for x, y in coordinates:
    grid[y, x] = (x, y)
order = np.array([y*side+x for x, y in field_order(grid)])
base = 2.309 * rng.normal(size=side**2)
choices = {p: [(1., base[y*side+x])] for p in coordinates for x, y in (p,)}
for p in [(0, 0), (7, 7), (8, 8), (14, 14)]:
    choices[p] = [(0.37, choices[p][0][1]), (0.63, 2.309 * rng.normal())]
root_witnesses = {tuple(base): 1.}
for i, p in enumerate(coordinates):
    root_witnesses = {
        values[:i] + (v,) + values[i+1:]: weight*w
        for values, weight in root_witnesses.items() for w, v in choices[p]
    }

hop = hopping(side, side)
for b in (0.3, 0.1, 0.03):
    energies = [probes[0]+1j*b, probes[1]-1j*b, probes[2]+2j*b]
    sites, atoms = recurse(grid, choices, energies)
    selected = np.array([y*side+x for x, y in sites])
    launch = sites.index(source)
    source_col = np.eye(side**2)[:, selected]
    entries_error = 0.
    weighted_error = 0.
    tree = np.zeros(len(energies), dtype=complex)
    direct = np.zeros_like(tree)
    witness_weights = {}
    for w, potential, merged in atoms:
        field = np.empty_like(potential)
        field[order] = potential
        witness_weights[tuple(field)] = w
        H = hop + np.diag(field)
        direct_cols = [solve(H-z*np.eye(side**2), source_col, assume_a='sym')
                       for z in energies]
        for j, (g, cols, z) in enumerate(zip(merged, direct_cols, energies)):
            entries_error = max(entries_error, np.max(np.abs(g-cols[selected, :])))
            outside = np.ones(side**2, dtype=bool)
            outside[selected] = False
            height = abs(z.imag)
            tree_val = np.sign(z.imag)*g[launch, launch].imag/height
            tree_val -= np.linalg.norm(g[:, launch])**2
            direct_val = np.linalg.norm(cols[outside, launch])**2
            tree[j] += w*tree_val
            direct[j] += w*direct_val
        tree[0] += 1j*w*merged[0][0, launch]*merged[1][0, launch]
        direct[0] += 1j*w*direct_cols[0][selected[0], launch]*direct_cols[1][selected[0], launch]
    assert set(witness_weights) == set(root_witnesses)
    assert max(abs(witness_weights[p]-root_witnesses[p]) for p in root_witnesses) < 1e-15
    weighted_error = np.max(np.abs(tree-direct))
    print(f'b={b:g} root atoms={len(atoms)} max marked entry={entries_error:.3e} '
          f'max weighted observable={weighted_error:.3e}', flush=True)
    assert entries_error < 2e-13 and weighted_error < 2e-12
