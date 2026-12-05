"""Finite-volume dwell Gram matrices, with independent batches and coupled volumes."""
import argparse
import concurrent.futures
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.linalg.blas import dgemm, dsyrk

HERE = Path(__file__).resolve().parent
TIMES = np.array([1., 2., 4., 4.7, 6., 8., 16., 32., 64.])
SIGMA = 2.309
SEED = 501234
MASTER = 41
BATCH = 100
REPLICATES = 20

def geometry(side):
    grid = np.arange(side**2).reshape(side, side)
    source = np.r_[grid[:-1, :].ravel(), grid[:, :-1].ravel()]
    dest = np.r_[grid[1:, :].ravel(), grid[:, 1:].ravel()]
    hop = np.zeros((side**2, side**2), order='F')
    hop[source, dest] = hop[dest, source] = -1.
    y, x = np.indices(grid.shape)
    radius = np.maximum(abs(x-side//2), abs(y-side//2)).ravel()
    return hop, radius

def core(acc, means, obs, j, jtime, vectors, launch, delta, radius):
    angle = delta * (jtime / 2)
    sinc = np.sinc(angle / np.pi) * launch[None, :]
    real = vectors * dgemm(1., sinc * np.cos(angle), vectors)
    imag = vectors * dgemm(1., sinc * np.sin(angle), vectors)
    block = dsyrk(1., real, trans=1, lower=1)
    block = dsyrk(1., imag, beta=1., c=block, trans=1, lower=1, overwrite_c=1)
    dwell = launch @ real
    acc[j] += block
    means[j] += dwell
    diag = block.diagonal()
    edge = radius == radius.max()
    endpoint = vectors.T @ (launch * np.exp(-1j*jtime*delta[:, 0]))
    obs[j] = [diag.sum(), dwell @ dwell, dwell[edge].sum(), diag[edge].sum(),
              np.sum(abs(endpoint[edge])**2), np.max(abs(block.sum(axis=0) +
              block.sum(axis=1)-diag-dwell))]

def run(args):
    side, batch_id, count, indices = args
    target = HERE / f'raw{side}'
    target.mkdir(exist_ok=True)
    tag = '-'.join(map(str,indices))
    if (target / f'{batch_id:02d}-{tag}.done').exists():
        return side, batch_id, count
    hop, radius = geometry(side)
    N = side**2
    acc = np.zeros((len(indices), N, N))
    means = np.zeros((len(indices), N))
    obs = np.zeros((count, len(indices), 6))
    mid = MASTER//2
    diagonal = np.diag_indices(N)
    for k in range(count):
        seed = np.random.SeedSequence([SEED, batch_id, k])
        field = np.random.default_rng(seed).standard_normal((MASTER, MASTER))
        half = side//2
        hop[diagonal] = SIGMA*field[mid-half:mid+half+1,mid-half:mid+half+1].ravel()
        energy, columns = eigh(hop, driver='evd', check_finite=False)
        vectors = np.asfortranarray(columns.T)
        launch = vectors[:,N//2].copy()
        delta = energy[:, None] - energy[None, :]
        for j, i in enumerate(indices):
            core(acc, means, obs[k], j, TIMES[i], vectors, launch, delta, radius)
    lower = np.tril_indices(N)
    for j, i in enumerate(indices):
        np.savez(target / f'{batch_id:02d}-t{i}.npz', gram=acc[j][lower]/count,
                 mean=means[j]/count, obs=obs[:, j])
    (target / f'{batch_id:02d}-{tag}.done').touch()
    return side, batch_id, count

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--design', nargs='+', required=True,
                        help='side:first_batch:num_batches:count:time_indices separated by commas')
    parser.add_argument('--workers', type=int, default=4)
    options = parser.parse_args()
    jobs = []
    for item in options.design:
        side, first, batches, count, indices = item.split(':')
        jobs.extend((int(side), batch, int(count), tuple(map(int, indices.split(','))))
                    for batch in range(int(first), int(first) + int(batches)))
    with concurrent.futures.ProcessPoolExecutor(max_workers=options.workers) as pool:
        for result in pool.map(run, jobs):
            print(result, flush=True)
