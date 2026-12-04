"""Crossed empirical product-measure Schmidt spectra of finite-box dynamics."""
import argparse
import csv
from math import acosh, ceil, expm1, lgamma, log, sinh
from pathlib import Path
from time import perf_counter

import numba
import numpy as np
from scipy.linalg.blas import zherk
from scipy.special import jv

HERE = Path(__file__).resolve().parent


@numba.njit
def propagate(near, far, near_mask, neighbors, origin, scale, coeff, orders, count):
    """Output axes are time, near draw, far draw and particle position."""
    n = near.shape[1]
    side = int(np.sqrt(n))
    stride = side + 2
    padded = stride * stride
    inverse_scale = 1.0 / scale
    last_order = max(orders)
    physical = np.empty(n, dtype=np.int32)
    for x in range(n):
        physical[x] = (x // side + 1) * stride + x % side + 1
    result = np.empty((len(orders), count, count, n), dtype=np.complex64)
    prev = np.empty(padded)
    curr = np.empty(padded)
    nxt = np.empty(padded)
    potential = np.empty(padded)
    real = np.empty((len(orders), padded))
    imag = np.empty_like(real)
    center = physical[origin]
    for i in range(count):
        for j in range(count):
            for x in range(n):
                potential[physical[x]] = (near[i, x] if near_mask[x] else far[j, x]) * inverse_scale
            prev[:] = 0.0
            prev[center] = 1.0
            curr[:] = 0.0
            curr[center] = potential[center]
            nxt[:] = 0.0
            for x in neighbors[origin]:
                curr[physical[x]] = -inverse_scale
            real[:] = 0.0
            imag[:] = 0.0
            for b in range(len(orders)):
                real[b, center] = coeff[b, 0]
            for k in range(1, last_order + 1):
                for b in range(len(orders)):
                    if k <= orders[b]:
                        component = imag if k % 2 else real
                        for q in range(padded):
                            component[b, q] += coeff[b, k] * curr[q]
                if k < last_order:
                    for row in range(1, side + 1):
                        start = row * stride + 1
                        for q in range(start, start + side):
                            hops = curr[q - stride] + curr[q + stride] + curr[q - 1] + curr[q + 1]
                            nxt[q] = 2 * (potential[q] * curr[q] - hops * inverse_scale) - prev[q]
                    prev, curr, nxt = curr, nxt, prev
            for b in range(len(orders)):
                for x in range(n):
                    q = physical[x]
                    result[b, i, j, x] = real[b, q] + 1j * imag[b, q]
    return result


def lattice(L):
    side = 2 * L + 1
    x, y = np.indices((side, side)).reshape(2, -1) - L
    indices = np.arange(len(x), dtype=np.int32)
    adj = np.column_stack((np.where(x > -L, indices - side, -1),
                           np.where(x < L, indices + side, -1),
                           np.where(y > -L, indices - 1, -1),
                           np.where(y < L, indices + 1, -1)))
    return x, y, adj, len(x) // 2


def weights(a, times):
    orders = []
    for t in times:
        z = a * t / 2
        k = ceil(z)
        while True:
            factorial = log(2) + (k + 1) * log(z) - lgamma(k + 2) - log(1 - z / (k + 2))
            contour = float("inf")
            if k + 1 > 2 * z:
                s = acosh((k + 1) / (2 * z))
                # Cauchy's bound from the Bessel Laurent series on radius exp(s).
                contour = log(2) + 2 * z * sinh(s) - (k + 1) * s - log(-expm1(-s))
            if min(factorial, contour) < log(1e-13):
                break
            k += 1
        orders.append(k)
    k = np.arange(max(orders) + 1)
    coefficients = jv(k[None, :], a * np.asarray(times)[:, None])
    coefficients[:, 1:] *= 2
    coefficients *= (-1) ** ((k + 1) // 2)
    return coefficients, np.array(orders)


def potential_draws(seed, world, select, count, W):
    rng = np.random.default_rng(seed)
    near = rng.uniform(-0.5, 0.5, size=(count, world))[:, select] * W
    far = rng.uniform(-0.5, 0.5, size=(count, world))[:, select] * W
    return np.ascontiguousarray(near), np.ascontiguousarray(far)


def sector_purity(tensor, gram, count):
    # U-statistic removing repeated indices in each independent disorder group.
    cross_sum = np.sum(np.abs(gram)**2) * count**4
    repeated_first = 0.0
    repeated_both = 0.0
    for slab in np.moveaxis(tensor, 0, 1):
        diagonal_gram = slab @ slab.conj().T
        repeated_first += np.sum(np.abs(diagonal_gram)**2)
        repeated_both += np.sum(diagonal_gram.diagonal().real**2)
    repeated_second = np.sum(gram.diagonal().real**2) * count**4
    return (cross_sum - repeated_first - repeated_second + repeated_both) / (count * (count - 1))**2


def spectrum(state, left_particle, purity):
    """For a spatial cut, vacuum and one-particle sectors are orthogonal."""
    count = state.shape[0]
    eigenvalues = []
    unbiased = 0.0
    sectors = []
    if left_particle.any():
        sectors.append((left_particle, (1, 0, 2)))
    if not left_particle.all():
        sectors.append((~left_particle, (0, 1, 2)))
    for mask, axes in sectors:
        tensor = np.ascontiguousarray(state[:, :, mask].transpose(axes), dtype=np.complex128)
        matrix = tensor.reshape(count, -1)
        # BLAS forms the conjugated Gram from the F-contiguous view without
        # allocating a second copy of this large empirical unfolding.
        gram = zherk(1 / count**2, matrix.T, trans=2, lower=1)
        gram += np.tril(gram, -1).conj().T
        eigenvalues.extend(np.linalg.eigvalsh(gram))
        if purity:
            unbiased += sector_purity(tensor, gram, count)
        del tensor, matrix, gram
    return np.maximum(np.sort(eigenvalues)[::-1], 0), unbiased if purity else ""


def summary(eigenvalues):
    total = eigenvalues.sum()
    p = eigenvalues / total
    tail = np.r_[np.cumsum(p[::-1])[::-1], 0]
    positive = p > 0
    return dict(norm2=total, entropy=-p[positive] @ np.log(p[positive]),
                rank_weight=int(np.argmax(tail <= 1e-3)),
                rank_norm=int(np.argmax(tail <= 1e-6)), leading=p[0],
                tail_at_16=tail[min(16, len(p))], tail_at_32=tail[min(32, len(p))])


def run(W, cut, L, count, seed, times, world=33, purity=False):
    started = perf_counter()
    x, y, adj, origin = lattice(L)
    assert 2 * L + 1 <= world
    select = (x + world // 2) * world + y + world // 2
    near, far = potential_draws(seed, world**2, select, count, W)
    if cut == "near0":
        mask = (x == 0) & (y == 0)
    elif cut == "near1":
        mask = np.abs(x) + np.abs(y) <= 1
    else:
        mask = x <= 0
    a = 4 + W / 2
    coefficients, orders = weights(a, times)
    array = propagate(near, far, mask, adj, origin, a, coefficients, orders, count)
    propagation_s = perf_counter() - started
    left_particle = mask if cut == "spatial" else np.ones_like(mask)
    rows = []
    spectra = []
    for m in sorted(set((count // 2, count))):
        for index, t in enumerate(times):
            state = array[index, :m, :m]
            eig, pur = spectrum(state, left_particle, purity)
            row = dict(W=W,cut=cut,t=t,L=L,m=m,seed=seed,order=orders[index],
                       **summary(eig), purity_unbiased=pur, wall_propagation_s=propagation_s)
            density = np.mean(np.abs(state)**2, axis=(0, 1), dtype=np.float64)
            for R in (0, 3):
                outside = np.maximum(np.abs(x), np.abs(y)) > R
                row[f"escape_R{R}"] = np.sum(density[outside])
            row["mean_radius_sq"] = density @ (x**2 + y**2)
            if W == 0:
                row["free_escape_abs_error"] = max(abs(row[f"escape_R{R}"] -
                    (1 - np.sum(jv(np.arange(-R, R + 1), 2 * t)**2)**2)) for R in (0, 3))
                if cut == "spatial":
                    left_weight = (1 + jv(0, 2 * t)**2) / 2
                    exact = np.array([left_weight, 1 - left_weight])
                else:
                    exact = np.array([1.0])
                row["free_spectrum_abs_error"] = max(
                    np.max(np.abs(eig[:len(exact)] - exact)), np.max(eig[len(exact):], initial=0))
            rows.append(row)
            spectra.extend(dict(W=W,cut=cut,t=t,L=L,m=m,seed=seed,index=k,weight=p)
                           for k,p in enumerate(eig, 1))
    print(W, cut, L, count, seed, round(propagation_s, 3), round(perf_counter()-started, 3), flush=True)
    return rows, spectra


def write(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=("free", "weak", "strong", "finite", "replicate",
                                         "extended", "wide", "wide_spatial", "weaklong", "finite64"))
    args = parser.parse_args()
    short = [0.25, 0.5, 1, 2, 4, 8]
    cuts = ("near0", "near1", "spatial")
    cases = {
        "free": [(0, cut, 12, 12, 127, short[:5]) for cut in cuts],
        "weak": [(W, cut, 16, 80, 127, short) for W in (1, 4) for cut in cuts],
        "strong": [(16, cut, 12, 80, 127, short + [16, 32]) for cut in cuts],
        "finite": [(16, cut, 8, 80, 127, [8, 16, 32]) for cut in cuts],
        "replicate": [(16, cut, 12, 128, 311, [4, 8, 16, 32]) for cut in cuts],
        "extended": [(16, cut, 12, 80, 127, [32, 64], 33, True) for cut in cuts],
        "wide": [(16, "near1", 12, 192, 311, [16, 32, 64], 33, True)],
        "finite64": [(16, "near1", 8, 80, 127, [32, 64], 33, True)],
        "wide_spatial": [(16, "spatial", 12, 128, 311, [16, 32, 64], 33, True)],
        "weaklong": [(W, cut, L, 64, 829, [8, 16], 73)
                     for W in (1, 4) for cut in ("near1", "spatial") for L in (28, 36)],
    }
    rows, spectra = [], []
    for case in cases[args.group]:
        result, eig = run(*case)
        rows.extend(result)
        spectra.extend(eig)
        write(HERE / f"diagnostic_{args.group}.csv", rows)
        write(HERE / f"spectrum_{args.group}.csv", spectra)


if __name__ == "__main__":
    main()
