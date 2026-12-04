"""Block Schmidt apply-and-truncate with a verified infinite-lattice defect."""
import argparse
import csv
from collections import defaultdict
from functools import lru_cache
from math import factorial
from pathlib import Path
import sys
from time import perf_counter

from flint import arb
import numpy as np
from scipy.special import jv

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "M09_augmented_pc"))
from augmented import (TINY, UNIT, build_graph, make_matrices, lower, upper,
                       rounding, flux_error, probability_interval, propagate)

METHOD = "M20_tensor_lowrank"
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
TIMES = (0.25, 0.5, 1, 2, 4)
H = 0.25
GAUSS = 10
TOL = 1e-5


def write_csv(name, rows, header=None):
    with (HERE / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=header or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def norm_sq(vector):
    n = len(vector)
    dot = float(vector @ vector)
    return arb(dot) / arb(1, rounding(n).upper()) + arb(0, TINY)


def norm_upper(vector):
    return norm_sq(vector).upper().sqrt().upper()


def layout(graph, d):
    """Columns at a common maximum origin degree form a rectangular block."""
    stride = 2 * d + 3
    origin = (d + 1) * (stride + 1)
    columns = defaultdict(list)
    grade = np.empty(graph.size, dtype=np.int16)
    for i, (x, config) in enumerate(graph.states):
        n = config.count(origin)
        remainder = tuple(j for j in config if j != origin)
        columns[x, remainder].append((n, i))
        g, k = divmod(x, stride)
        grade[i] = abs(g - d - 1) + abs(k - d - 1) + len(config)
    groups = defaultdict(list)
    for column in columns.values():
        degree, indices = zip(*sorted(column), strict=True)
        assert degree == tuple(range(len(column)))
        groups[len(column)].append(indices)
    matrices = tuple(np.asarray(groups[n], dtype=np.int32).T.copy()
                     for n in sorted(groups))
    assert sum(index.size for index in matrices) == graph.size
    return matrices, grade


def screen_columns(vector, matrices, target):
    weights = np.concatenate([np.sum(vector[index]**2, axis=0) for index in matrices])
    order = np.argsort(weights)
    drop = np.searchsorted(np.cumsum(weights[order]), target**2, side="right")
    retain = np.ones(len(weights), dtype=bool)
    retain[order[:drop]] = False
    output = []
    offset = 0
    for index in matrices:
        selected = retain[offset:offset + index.shape[1]]
        if selected.any():
            output.append(index[:, selected])
        offset += index.shape[1]
    return output


def split_state(vector, matrices, target, rank_cap):
    """Return exact floating-point data for each low-rank coefficient block."""
    spectra = []
    blocks = []
    for index in matrices:
        block = vector[index]
        # Only the small origin-degree dimension enters the eigensolver.
        values, modes = np.linalg.eigh(block @ block.T)
        spectra.append(np.maximum(values, 0))
        blocks.append((index, block, modes))
    candidates = sorted((value, group)
                        for group, values in enumerate(spectra) for value in values)
    ranks = [min(index.shape) for index in matrices]
    if rank_cap is not None:
        ranks = [min(rank, rank_cap) for rank in ranks]
    else:
        # Count all rows first so that roundoff-scale null values are harmless.
        ranks = [len(values) for values in spectra]
        loss = 0.0
        for value, group in candidates:
            if loss + value > target**2:
                break
            loss += value
            ranks[group] -= 1
    stored = []
    rank_sum = 0
    for (index, block, modes), rank in zip(blocks, ranks, strict=True):
        m, n = index.shape
        if rank == min(m, n) or (rank_cap is None and rank * (m + n) >= m * n):
            stored.append((index, block, None))
            rank_sum += min(m, n)
        elif rank:
            rank_sum += rank
            basis = np.ascontiguousarray(modes[:, -rank:])
            stored.append((index, basis, basis.T @ block))
    return stored, rank_sum


def contraction_error(blocks):
    # Bound one coefficient decoding relative to the exact product of stored factors.
    bound_sq = arb(0)
    for _, first, second in blocks:
        if second is not None:
            err = rounding(first.shape[1]) * norm_upper(first.ravel()) * norm_upper(second.ravel())
            bound_sq += (err + TINY)**2
    return (bound_sq + TINY**2).sqrt().upper()


def decode(blocks, size):
    vector = np.zeros(size)
    for index, first, second in blocks:
        vector[index] = first if second is None else first @ second
    return vector


@lru_cache(maxsize=24)
def schedule(a, h):
    q = arb(a) * arb(h)
    order = 0
    while not q**(order + 1) / factorial(order + 1) < arb("1e-13"):
        order += 1
    assert q <= 3 and order <= 32
    # Node t/h in [0,1]; the integration code supplies the factor h/2.
    nodes, gauss_weights = zip(*(arb.legendre_p_root(GAUSS, j, weight=True)
                                 for j in range(GAUSS)), strict=True)
    time_nodes = [arb(1)] + [(1 + node) / 2 for node in nodes]
    nominal = np.empty((order + 1, len(time_nodes)))
    allowances = []
    for j, node in enumerate(time_nodes):
        allowance = (q * node)**(order + 1) / factorial(order + 1)
        for k in range(order + 1):
            c = node**k
            value = float(c.mid())
            nominal[k, j] = value
            envelope = q**k / factorial(k)
            power_err = 128 * k * UNIT * envelope
            allowance += (abs(c - arb(value)) * envelope +
                          abs(arb(value)) * power_err +
                          rounding(order + 1) * abs(arb(value)) *
                          (envelope + power_err))
        allowances.append(allowance.upper())
    remainder = (arb(h)**(2 * GAUSS + 1) * arb(factorial(GAUSS))**4 /
                 ((2 * GAUSS + 1) * factorial(2 * GAUSS)**3) *
                 arb(a)**2 * (2 * arb(a))**(2 * GAUSS))
    return order, nominal, allowances, gauss_weights, remainder


def step(vector, J, B, sign, a, h):
    norm = norm_upper(vector)
    order, basis, allowances, weights, remainder = schedule(a, h)
    moments = np.empty((len(vector), order + 1), order="F")
    moments[:, 0] = vector
    for k in range(1, order + 1):
        moments[:, k] = ((a * h) / k) * (J @ moments[:, k - 1])
    paths = moments @ basis
    del moments
    boundary = B @ (paths[:, 1:] * sign[:, None])
    flux_sq = arb(0)
    for j, weight in enumerate(weights):
        allowance = allowances[j + 1] * norm + TINY
        norm_error = a * (allowance + 64 * UNIT * (norm + allowance)) + TINY
        measured = norm_upper(np.ascontiguousarray(boundary[:, j]))
        flux_sq += weight * (measured + norm_error)**2
    flux = (arb(h) * (arb(h) / 2 * flux_sq + remainder * norm**2)).sqrt().upper()
    return np.ascontiguousarray(paths[:, 0]), flux, (allowances[0] * norm + TINY).upper()


def interval(vector, outside, error):
    e_sq = norm_sq(vector[outside])
    i_sq = norm_sq(vector[~outside])
    n_sq = e_sq + i_sq
    e_lo = e_sq.lower().max(0).sqrt()
    i_lo = i_sq.lower().max(0).sqrt()
    e_hi = e_sq.upper().sqrt()
    i_hi = i_sq.upper().sqrt()
    probability = e_sq / n_sq
    trace = error / n_sq.sqrt().sqrt()
    lo = max(0., lower((e_lo - error).max(0)**2), lower(1 - (i_hi + error)**2),
             lower(probability - trace))
    hi = min(1., upper((e_hi + error)**2), upper(1 - (i_lo - error).max(0)**2),
             upper(probability + trace))
    return float(probability.mid()), lo, hi


def run(graph, matrices, grade, W, p, d, last, name, target, cap, build_s, h):
    started = perf_counter()
    a = 4 + W / 2
    J, B = make_matrices(graph, W, "uniform", a)
    assert np.diff(J.indptr).max() <= 6 and np.diff(B.indptr).max() <= 6
    src = np.repeat(grade, np.diff(J.indptr))
    change = grade[J.indices] - src
    assert np.all((change == 1) | (change == -1))
    J.data *= -change
    sign = np.where((grade // 2) % 2, -1.0, 1.0)
    vector = np.zeros(graph.size)
    vector[0] = 1.0
    blocks = None
    total_flux = arb(0)
    total_eval = arb(0)
    total_trunc = arb(0)
    compress_s = 0.0
    diagnostic_s = 0.0
    step_s = 0.0
    rows, logs = [], []
    for index in range(1, round(last / h) + 1):
        t = index * h
        instant = perf_counter()
        if blocks is not None:
            vector = decode(blocks, graph.size)
        evolved, flux, eval_error = step(vector, J, B, sign, a, h)
        step_s += perf_counter() - instant
        instant = perf_counter()
        active = matrices
        budget = target
        if name == "hybrid":
            active = screen_columns(evolved, matrices, target / 2)
            budget = np.sqrt(0.75) * target
        blocks, rank = split_state(evolved, active, budget, cap)
        vector = decode(blocks, graph.size)
        trunc = norm_upper(evolved - vector)
        trunc += (4 * UNIT * (norm_upper(evolved) + norm_upper(vector)) +
                  2 * contraction_error(blocks) + TINY)
        stored = sum(first.size + (0 if second is None else second.size)
                     for _, first, second in blocks)
        extra_indices = sum(index.size for index, _, _ in blocks) if name == "hybrid" else 0
        compress_s += perf_counter() - instant

        total_flux += flux
        total_eval += eval_error
        total_trunc += trunc
        error = total_flux + total_eval + total_trunc
        if t not in TIMES:
            del vector, evolved
            continue
        wall = perf_counter() - started - diagnostic_s
        instant = perf_counter()
        sorted_sq = np.sort(evolved**2)
        discarded = np.searchsorted(np.cumsum(sorted_sq), upper(trunc)**2, side="right")
        sparse_count = graph.size - int(discarded)
        diagnostic_s += perf_counter() - instant
        logs.append(dict(variant=name, W=W, t=t, p=p, d=d, h=h, nodes=graph.size,
                         full_nodes=int(graph.orbit_sizes.sum()), boundary=B.shape[0],
                         blocks=len(matrices), rank_sum=rank, stored=stored,
                         extra_indices=extra_indices, same_loss_sparse=sparse_count,
                         build_s=build_s, wall_s=wall, step_s=step_s, compression_s=compress_s,
                         flux=upper(total_flux), eval=upper(total_eval), trunc=upper(total_trunc),
                         state_error=upper(error), last_trunc=upper(trunc)))
        for R in (0, 3):
            estimate, lo, hi = interval(vector, graph.radii > R, error)
            rows.append(dict(method=METHOD, variant=name, dist="uniform", W=W, R=R,
                             init="A", t=t, P_esc=estimate, lo=lo, hi=hi, bound_type="rigorous",
                             wall_s=round(wall + build_s, 6),
                             notes=f"p={p} d={d} h={h} | state_flux<={upper(total_flux)} "
                                   f"| state_eval<={upper(total_eval)} "
                                   f"| state_trunc<={upper(total_trunc)} "
                                   f"| rank_sum={rank} | stored={stored}/{graph.size}"))
        del vector, evolved
        print(name, W, t, graph.size, rank, f"{stored/graph.size:.3f}",
              f"{upper(total_flux):.4g}", f"{upper(total_trunc):.4g}", f"{wall:.3f}", flush=True)
    return rows, logs


def continuous_near0(graph, d, times, estimates, fluxes):
    """Numerical Legendre Schmidt spectrum using the uncompressed M09 snapshots."""
    from scipy.sparse import csr_matrix
    from diagnostic import summary

    stride = 2 * d + 3
    origin = (d + 1) * (stride + 1)
    count = int(graph.orbit_sizes.sum())
    coords = np.empty((3, count), dtype=np.int32)
    rows, cols = {}, {}
    cursor = 0
    for orbit, (x, config) in enumerate(graph.states):
        n = config.count(origin)
        remainder = tuple(j for j in config if j != origin)
        images = {(transform[x], tuple(sorted(transform[j] for j in remainder)))
                  for transform in graph.transforms}
        assert len(images) == graph.orbit_sizes[orbit]
        for site, far in sorted(images):
            coords[:, cursor] = (orbit, rows.setdefault((site, n), len(rows)),
                                 cols.setdefault(far, len(cols)))
            cursor += 1
    del rows, cols
    assert cursor == count
    orbits, row_ids, col_ids = coords
    shape = (int(row_ids.max()) + 1, int(col_ids.max()) + 1)
    scale = np.sqrt(graph.orbit_sizes.astype(np.float64))
    diagnostics = []
    spectra = []
    for t, estimate, error in zip(times, estimates, fluxes, strict=True):
        amplitudes = (estimate[0] + 1j * estimate[1]) / scale
        block = csr_matrix((amplitudes[orbits], (row_ids, col_ids)), shape=shape)
        gram = (block @ block.conj().T).toarray()
        eig = np.maximum(0, np.linalg.eigvalsh(gram)[::-1])
        diagnostics.append(dict(W=4, cut="near0", t=t, rows=shape[0], cols=shape[1],
                                state_error=error, **summary(eig)))
        spectra.extend(dict(t=t, index=i, weight=value) for i, value in enumerate(eig, 1))
    write_csv("diagnostic_legendre.csv", diagnostics)
    write_csv("spectrum_legendre.csv", spectra)


def run_m09(graph, W, p, d, build_s):
    times = (0.25, 0.5, 1)
    started = perf_counter()
    a, orders, estimates, schedules, grams, rec, gram = propagate(graph, W, "uniform", times)
    rows, fluxes = [], []
    for t, order, estimate, (_, eval_error) in zip(times, orders, estimates, schedules, strict=True):
        error = flux_error(grams, a, t, order)
        fluxes.append(upper(error + eval_error))
        for R in (0, 3):
            value, lo, hi = probability_interval(graph, estimate, R, error, eval_error)
            rows.append(dict(W=W, R=R, t=t, p=p, d=d, states=graph.size, estimate=value,
                             lo=lo, hi=hi, width=hi-lo, flux=upper(error),
                             recurrence_s=rec, gram_s=gram, total_s=perf_counter()-started+build_s))
    continuous_near0(graph, d, times, estimates, fluxes)
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=("free", "weak", "mid", "strong", "refine"))
    group = parser.parse_args().group
    cases = {
        "free": [(0, 0, 14, 2, ("tol",))],
        "weak": [(1, 4, 13, 4, ("tol", "rank2", "hybrid")), (2, 6, 12, 2, ("tol",))],
        "mid": [(4, 8, 12, 4, ("tol", "rank2", "hybrid", "m09"))],
        "strong": [(8, 8, 12, 2, ("tol",)), (16, 10, 12, 4, ("tol", "rank2", "hybrid"))],
        "refine": [(1, 3, 14, 2, ("tol",)), (4, 4, 13, 4, ("tol",))],
    }
    out, logs = [], []
    for W, p, d, last, variants in cases[group]:
        started = perf_counter()
        graph = build_graph(p, d, "uniform", active=(W != 0))
        matrices, grade = layout(graph, d)
        build_s = perf_counter() - started
        for mode in variants:
            if mode == "m09":
                write_csv("m09_same_graph.csv", run_m09(graph, W, p, d, build_s))
                continue
            target, cap = (TOL, None) if mode in ("tol", "hybrid") else (0.0, 2)
            suffix = f"_{p}_{d}" if group == "refine" else ""
            rows, cost = run(graph, matrices, grade, W, p, d, last,
                             mode + suffix, target, cap, build_s, H)
            out.extend(rows)
            logs.extend(cost)
            write_csv(f"evolve_{group}.csv", out, HEADER)
            write_csv(f"cost_{group}.csv", logs)
    if group == "free":
        for row in out:
            R, t = row["R"], row["t"]
            exact = 1 - np.sum(jv(np.arange(-R, R + 1), 2 * t)**2)**2
            assert row["lo"] <= exact <= row["hi"], (row, exact)
            row["free_exact"] = exact
            row["free_abs_error"] = abs(row["P_esc"] - exact)
        write_csv("validate_free.csv", out)


if __name__ == "__main__":
    main()
