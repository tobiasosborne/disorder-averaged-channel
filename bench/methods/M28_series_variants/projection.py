"""Correlated TCL2 with exact conditional means and an open square lattice."""
from time import perf_counter
import sys

import numpy as np
from numba import njit
from scipy.linalg import eigh
from scipy.special import jv

from shared import W_GRID, result, save

TIMES = np.array([.25, .5, 1., 2., 4.])
RADII = (0, 3)


def operators(side):
    x, y = np.indices((side, side)).reshape(2, -1) - side//2
    distance = abs(x[:, None] - x) + abs(y[:, None] - y)
    return (-(distance == 1).astype(float), np.maximum(abs(x), abs(y)))


def symmetry(side):
    """Map all rows to the wedge x >= y >= 0 using the same map on columns."""
    xs, ys = np.indices((side, side)).reshape(2, -1) - side//2
    representatives = np.flatnonzero((xs >= ys) & (ys >= 0))
    coordinate = {(xs[i], ys[i]): a for a, i in enumerate(representatives)}
    row_index, column_index = [], []
    for x, y in zip(xs, ys):
        ax, ay = abs(x), abs(y)
        i = xs*(-1 if x < 0 else 1)
        j = ys*(-1 if y < 0 else 1)
        if ax < ay:
            ax, ay = ay, ax
            i, j = j, i
        row_index.append(coordinate[ax, ay])
        column_index.append((i+side//2)*side+j+side//2)
    return representatives, np.array(row_index)[:, None], np.array(column_index)


def simpson(m, step):
    if m == 0:
        return np.zeros(1)
    if m == 1:
        return np.full(2, step/2)
    first = m % 2 * 3
    weights = np.zeros(m+1)
    if first:
        weights[:4] = np.array([1., 3., 3., 1.])*step*3/8
    if first < m:
        weights[first] += step/3
        weights[m] += step/3
        weights[first+1:m:2] += step*4/3
        weights[first+2:m:2] += step*2/3
    return weights


@njit(cache=True, fastmath=True)
def mix_rows(state, u_hist, variances, weights):
    mix = np.zeros_like(state)
    representatives, columns = state.shape
    for lag in range(len(weights)):
        if weights[lag] == 0.:
            continue
        u = u_hist[lag]
        for x in range(representatives):
            diag = 0.j
            for y in range(columns):
                diag += state[x, y] * u[x, y]
            diag *= weights[lag] * variances[x]
            for y in range(columns):
                mix[x, y] += diag * u[x, y].conjugate()
    return mix


def solve_bin(side, w, bins, label, step, times):
    kinetic, radius = operators(side)
    reps, row_index, column_index = symmetry(side)
    n = len(kinetic)
    center = n//2
    mean = w*((label+.5)/bins-.5)
    kinetic[center, center] = mean
    variances = np.full(len(reps), w*w/12.)
    variances[reps == center] /= bins*bins
    energy, vec = eigh(kinetic)
    half = step/2
    history_size = round(times[-1]/half) + 1
    u_hist = np.empty((history_size, len(reps), n), complex)
    loss_hist = np.empty_like(u_hist)
    u_hist[0] = np.eye(n)[reps]
    for i in range(1, history_size):
        phase = np.exp(-1j*energy*(i*half))
        u_hist[i].real = (vec[reps]*phase.real) @ vec.T
        u_hist[i].imag = (vec[reps]*phase.imag) @ vec.T
    for i, u in enumerate(u_hist):
        loss_hist[i] = (variances*u[np.arange(len(reps)), reps])[:, None]*u.conj()

    def generator(index):
        weights = simpson(index, half)
        loss = np.einsum('s,sij->ij', weights, loss_hist[:index+1])
        return weights, loss

    def rhs(state, data):
        weights, loss = data
        mat = state.reshape(side, side, n)
        k_state = np.zeros_like(state)
        adj = k_state.reshape(side, side, n)
        adj[1:] += mat[:-1]
        adj[:-1] += mat[1:]
        adj[:, 1:] += mat[:, :-1]
        adj[:, :-1] += mat[:, 1:]
        k_state[center] -= mean*state[center]
        interaction = mix_rows(state[reps], u_hist, variances, weights) - loss @ state
        left = 1j*k_state + interaction[row_index, column_index]
        return left + left.conj().T

    state = np.zeros((n, n), complex)
    state[center, center] = 1.
    saved = []
    left = generator(0)
    out_index = 0
    for j in range((history_size-1)//2):
        middle = generator(2*j+1)
        right = generator(2*j+2)
        k1 = rhs(state, left)
        k2 = rhs(state + half*k1, middle)
        k3 = rhs(state + half*k2, middle)
        k4 = rhs(state + step*k3, right)
        state += (step/6)*(k1+2*k2+2*k3+k4)
        left = right
        if abs((j+1)*step-times[out_index]) < 1e-12:
            saved.append(state.diagonal().real.copy())
            out_index += 1
    return np.array(saved), radius


def solve(side, w, bins, step, times):
    start = perf_counter()
    probabilities = None
    # The box is bipartite, so opposite means give identical populations
    # by complex conjugation followed by the sublattice sign transform.
    for j in range((bins+1)//2):
        diagonal, radius = solve_bin(side, w, bins, j, step, times)
        multiplicity = 1 if 2*j+1 == bins else 2
        if probabilities is None:
            probabilities = np.zeros_like(diagonal)
        probabilities += multiplicity*diagonal/bins
    return probabilities, radius, perf_counter()-start


def escape(probabilities, radius):
    return np.array([1-probabilities[:, radius <= r].sum(axis=-1) for r in RADII]).T


def clean(times):
    return np.array([1 - (jv(np.arange(-r, r+1), 2*times[:, None])**2).sum(axis=1)**2
                     for r in RADII]).T


def main(disorders):
    rows, diagnostics = [], []
    w0, site_radius, elapsed = solve(17, 0, 1, 1/32, TIMES[:4])
    clean_error = np.max(abs(escape(w0, site_radius)-clean(TIMES[:4])))
    assert clean_error < 2e-5
    for w in disorders:
        for bins in ((1, 2, 4, 8) if w in (4, 16) else (1, 4)):
            if bins in (2, 8):
                configs = [(13, 1/16)]
            else:
                configs = [(9, 1/16), (13, 1/16), (13, 1/32)]
                if w in (1, 4, 16):
                    configs.append((17, 1/16))
            runs = {}
            for side, step in configs:
                pops, radius, wall = solve(side, w, bins, step, TIMES)
                values = escape(pops, radius)
                minimum = pops.min(axis=1)
                mass = pops.sum(axis=1)
                runs[side, step] = (values, minimum, mass, wall)
                print(f'C W={w} bins={bins} side={side} step={step} wall={wall:.3g}', flush=True)
                diagnostics.extend(dict(W=w, bins=bins, side=side, dt=step, t=t, R=r,
                                        P_esc=values[i, j], min_site=minimum[i], mass_defect=mass[i]-1,
                                        wall_s=wall, clean_check=clean_error)
                                   for i, t in enumerate(TIMES) for j, r in enumerate(RADII))
            side, step = configs[-1]
            values, minimum, mass, wall = runs[side, step]
            for i, t in enumerate(TIMES):
                for j, r in enumerate(RADII):
                    sharp = runs.get((13, 1/32))
                    if side == 17:
                        # Transfer the time refinement measured on the smaller lattice.
                        value = values[i, j] + sharp[0][i, j] - runs[13, 1/16][0][i, j]
                    else:
                        value = values[i, j]
                    volume = abs(runs[side, 1/16][0][i, j] -
                                 runs[13 if side == 17 else 9, 1/16][0][i, j]) if sharp else np.nan
                    time = abs(sharp[0][i, j] - runs[13, 1/16][0][i, j]) if sharp else np.nan
                    notes = (f'L={side}, dt={step:.5g}, min_site={minimum[i]:.6g}, '
                             f'mass_defect={mass[i]-1:.4g}, size_change={volume:.5g}, '
                             f'step_change_L13={time:.5g}, transferred_step_correction={side==17}')
                    rows.append(result(f'C_TCL2_m{bins}', w, r, t, value, wall, notes,
                                       'a-posteriori-estimate' if sharp else 'none'))
    prefix = 'C' if len(disorders) > 1 else f'C{disorders[0]}'
    save(f'{prefix}_results.csv', rows)
    save(f'{prefix}_refinement.csv', diagnostics)


if __name__ == '__main__':
    main(tuple(map(int, sys.argv[1:])) or W_GRID)
