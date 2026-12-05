"""Full one-step residual of finite Taylor trials on the open 3 by 3."""
import csv
import heapq
from itertools import product
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from numpy.polynomial.legendre import leggauss
from sample import SEED, SIGMA, core, geometry
from scipy.linalg import eigh

HERE = Path(__file__).resolve().parent
SIDE = 3
N = SIDE**2
T = .75
CELLS = 12
DEGREE = 12
TRAIN = 2000

def train():
    hop, radius = geometry(SIDE)
    gram = np.zeros((1, N, N))
    means = np.zeros((1, N))
    for k in range(TRAIN):
        rng = np.random.default_rng(np.random.SeedSequence([SEED, 902, k]))
        hop[np.diag_indices(N)] = SIGMA*rng.standard_normal(N)
        energy, columns = eigh(hop, driver='evd')
        vectors = np.asfortranarray(columns.T)
        core(gram, means, np.zeros((1, 6)), 0, T, vectors,
             vectors[:, N//2], energy[:, None]-energy[None, :], radius)
    lower = gram[0]*(SIGMA*T)**2/TRAIN
    full = lower + np.tril(lower, -1).T
    grid = np.arange(N).reshape(SIDE, SIDE)
    sym = []
    for turns, flip in product(range(4), range(2)):
        rotated = np.rot90(grid, turns)
        perm = (rotated[:, ::-1] if flip else rotated).ravel()
        sym.append(full[np.ix_(perm, perm)])
    return np.mean(sym, axis=0)

def occupations(means, count):
    costs = np.log1p(1/np.maximum(means, 1.e-14))
    start = (0,)*N
    heap = [(0., start)]
    seen = {start}
    keys = []
    for _ in range(count):
        energy, index = heapq.heappop(heap)
        keys.append(index)
        for k in range(N):
            child = index[:k] + (index[k]+1,) + index[k+1:]
            if child not in seen:
                seen.add(child)
                heapq.heappush(heap, (costs @ child, child))
    return keys

def matrices(axes, keys):
    active = {item: i for i, item in enumerate(keys)}
    outside = {}
    row_inside, col_inside, val_inside = [], [], []
    row_outside, col_outside, val_outside = [], [], []
    hop, _ = geometry(SIDE)
    for i, index in enumerate(keys):
        for x in range(N):
            source = N*i+x
            for y in np.flatnonzero(hop[:,x]):
                row_inside.append(N*i+y)
                col_inside.append(source)
                val_inside.append(-1.)
            for k, coeff in enumerate(axes[:,x]):
                if coeff == 0:
                    continue
                for direction in (1, -1):
                    level = index[k] + direction
                    if level < 0:
                        continue
                    dest = index[:k] + (level,) + index[k+1:]
                    entry = SIGMA*coeff*np.sqrt(max(level, index[k]))
                    if dest in active:
                        row_inside.append(N*active[dest]+x)
                        col_inside.append(source)
                        val_inside.append(entry)
                    else:
                        key = (x, dest)
                        if key not in outside:
                            outside[key] = len(outside)
                        row_outside.append(outside[key])
                        col_outside.append(source)
                        val_outside.append(entry)
    size = N*len(keys)
    h = coo_matrix((val_inside, (row_inside,col_inside)), shape=(size,size)).tocsr()
    b = coo_matrix((val_outside, (row_outside,col_outside)),
                   shape=(len(outside),size)).tocsr()
    return -1j*h, -1j*b

def propagate(a, b):
    dt = T/CELLS
    nodes, weights = leggauss(DEGREE+1)
    powers = ((nodes[:, None]+1)/2)**np.arange(DEGREE+1)
    state = np.zeros(a.shape[0], dtype=complex)
    state[N//2] = 1.
    ext_charge = 0.
    int_charge = 0.
    for _ in range(CELLS):
        coeffs = np.zeros((DEGREE+1, len(state)), dtype=complex)
        coeffs[0] = state
        for degree in range(1, DEGREE+1):
            coeffs[degree] = dt*(a @ coeffs[degree-1])/degree
        exterior = powers @ (b @ coeffs.T).T
        rms_ext = np.sqrt((weights/2) @ np.sum(abs(exterior)**2, axis=1))
        rms_int = np.linalg.norm(a @ coeffs[-1])/np.sqrt(2*DEGREE+1)
        ext_charge += dt*rms_ext
        int_charge += dt*rms_int
        state = coeffs.sum(axis=0)
    return ext_charge, int_charge, np.linalg.norm(state)

def main():
    gram = train()
    lam, cols = eigh(gram)
    np.savetxt(HERE/'residual_training_gram.csv', gram, delimiter=',')
    jobs = []
    for label, axes, means in [('site', np.eye(N), np.diag(gram)),
                                ('collective', cols[:, ::-1].T, lam[::-1])]:
        all_keys = occupations(means, 1024)
        jobs.extend((label, axes, all_keys[:k], 'weighted') for k in (32,128,512,1024))
        keys = sorted((i for i in product(range(3), repeat=N) if sum(i) <= 2),
                      key=lambda x: (sum(x), x))
        jobs.append((label, axes, keys, 'degree2'))
    with (HERE/'residual.csv').open('w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['frame','selection','modes_product_count','active','exterior','exterior_nnz',
                         'integrated_exterior_rms','integrated_interior_rms','terminal_norm'])
        for label, axes, keys, rule in jobs:
            a, b = matrices(axes, keys)
            row = (label, rule, len(keys), a.shape[0], b.shape[0], b.nnz, *propagate(a,b))
            print(row, flush=True)
            writer.writerow(row)

if __name__ == '__main__':
    main()
