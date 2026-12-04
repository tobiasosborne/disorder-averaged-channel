"""Reproduce the benchmark, the independent checks and the scaling probes."""
from __future__ import annotations

import argparse
import csv
from math import comb, factorial
from pathlib import Path
import resource
import sys
from time import perf_counter

from flint import acb, arb
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import jv

from augmented import (BudgetExceeded, build_graph, configuration_diagnostics, diagnostic_layout, flux_error,
                       lower, make_matrices, probability_interval, propagate, split_projection_error, tail,
                       upper)

HERE = Path(__file__).resolve().parent
BENCH = HERE.parent.parent
sys.path.insert(0, str(BENCH / "common"))
import anderson

METHOD = "M09_augmented_pc"
RESULT_HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
TIMES = [0.25, 0.5, 1.0, 2.0, 4.0]


def write_csv(name, rows, header=None):
    if not rows:
        raise ValueError(f"No data for {name}")
    with (HERE / name).open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=header or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def run_case(dist, W, p, depth, times, radii, dimer=False, diagnostics=False, symmetry=True):
    started = perf_counter()
    graph = build_graph(p, depth, dist, active=W != 0, dimer=dimer, symmetry=symmetry)
    build_s = perf_counter() - started
    a, orders, estimates, schedules, gram, recur_s, gram_s = propagate(graph, W, dist, times)
    shared_s = perf_counter() - started
    layout = diagnostic_layout(graph) if diagnostics and graph.orbit_sizes.sum() <= 800_000 else None
    rows, records = [], []
    for t, order, state, (_, eval_error) in zip(times, orders, estimates, schedules, strict=True):
        started = perf_counter()
        split = split_projection_error(W, a, t, p, depth)
        flown = flux_error(gram, a, t, order)
        error = split.min(flown).min(2)
        one_time_s = perf_counter() - started
        stats = dict(dist=dist, W=W, p=p, depth=depth, t=t, order=order, basis=graph.size,
                     expanded_basis=int(graph.orbit_sizes.sum()), boundary=graph.boundary[-1],
                     depth_edges=graph.cut_counts[0], degree_edges=graph.cut_counts[1],
                     nnz=len(graph.interior[1]), build_s=build_s, recurrence_s=recur_s,
                     gram_s=gram_s, certificate_s=one_time_s,
                     maxrss_mib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024,
                     flux_upper=upper(flown), split_upper=upper(split),
                     norm_upper=upper(error), evaluation_error=upper(eval_error))
        if diagnostics:
            stats.update(configuration_diagnostics(graph, state, layout) if layout else
                         dict(configs="", config_entropy="", effective_configs="",
                              schmidt_entropy="", rank99="", vacuum="", highest_degree=""))
        records.append(stats)
        for R in radii:
            start_observable = perf_counter()
            estimate, lo, hi = probability_interval(graph, state, R, error, eval_error)
            elapsed = shared_s / len(times) + one_time_s + (perf_counter() - start_observable)
            rows.append(dict(method=METHOD, variant=f"p{p}_d{depth}", dist=dist, W=W,
                             R=R, init="A", t=t, P_esc=estimate, lo=lo, hi=hi,
                             bound_type="rigorous", wall_s=f"{elapsed:.6f}",
                             notes=(f"N={graph.size};K={order};"
                                    f"flux={upper(flown):.4g};split={upper(split):.4g};"
                                    f"state_eval={upper(eval_error):.3g}")))
    total_s = build_s + recur_s + gram_s + sum(row["certificate_s"] for row in records)
    print(f"{dist:9s} W={W:2g} p={p} d={depth:2d} N={graph.size:7,d} "
          f"B={graph.boundary[-1]:7,d} ({total_s:6.2f}s)", flush=True)
    return rows, records


def dimer_exact(dist, W, t):
    def escape(difference, analytic=False):
        radius_sq = 1 + (difference / 2) ** 2
        radius = radius_sq.sqrt(analytic=analytic)
        return (t * radius).sin() ** 2 / radius_sq

    if dist == "uniform":
        return acb.integral(lambda x, analytic: 2 * (1 - x) * escape(W * x, analytic),
                            0, 1).real
    hi = 2 * (arb(W) / (2 * arb(3).sqrt()))
    return (escape(acb(0)).real + escape(acb(hi)).real) / 2


def validation():
    checks = []

    def compare(rows, reference, name):
        for row in rows:
            expected = reference(row)
            error = abs(arb(row["P_esc"]) - expected)
            if not (arb(row["lo"]) <= expected and expected <= arb(row["hi"])):
                raise AssertionError((row, expected))
            checks.append(dict(check=name, dist=row["dist"], W=row["W"], R=row["R"], t=row["t"],
                               variant=row["variant"], estimate=row["P_esc"],
                               exact_midpoint=float(expected.mid()), exact_lo=lower(expected),
                               exact_hi=upper(expected), actual_error=upper(error),
                               certified_abs_error=max(row["P_esc"] - row["lo"],
                                                       row["hi"] - row["P_esc"])))

    def free(row):
        t, R = row["t"], row["R"]
        return 1 - sum((arb(2) * t).bessel_j(k) ** 2 for k in range(-R, R + 1)) ** 2

    rows, _ = run_case("uniform", 0, 0, 16, [0.25, 0.5, 1.0, 2.0], [0, 3, 10])
    compare(rows, free, "infinite_free")
    for dist, p, d in (("uniform", 1, 16), ("uniform", 3, 16), ("uniform", 12, 16),
                       ("bernoulli", 0, 8), ("bernoulli", 1, 8), ("bernoulli", 2, 8)):
        rows, _ = run_case(dist, 4, p, d, [0.25, 0.5, 1.0, 2.0], [0], dimer=True)
        compare(rows, lambda row: dimer_exact(row["dist"], row["W"], row["t"]), "dimer")
    times, radii = [0.25, 0.5, 1.0, 2.0], [0, 3]
    reduced, _ = run_case("uniform", 4, 3, 8, times, radii)
    explicit, _ = run_case("uniform", 4, 3, 8, times, radii, symmetry=False)
    difference = max(abs(a["P_esc"] - b["P_esc"])
                     for a, b in zip(reduced, explicit, strict=True))
    if difference > 5e-14:
        raise AssertionError(f"Orbit basis disagrees with explicit basis by {difference}")
    print(f"Orbit compression check: max difference {difference:.3e}", flush=True)
    write_csv("validation.csv", checks)


def benchmark(refine=False):
    rows, scaling = [], []
    base = [
        # Degree sequence at fixed depth and a depth comparison at W=4.
        ("uniform", 4, 1, 12, TIMES),
        ("uniform", 4, 2, 12, TIMES),
        ("uniform", 4, 3, 12, TIMES),
        ("uniform", 4, 4, 12, TIMES),
        ("uniform", 4, 5, 12, TIMES),
        ("uniform", 4, 3, 14, TIMES),
        ("uniform", 4, 4, 13, TIMES),
        # Higher degree at short time, tracking the cost of the large-W tail.
        ("uniform", 16, 8, 11, [0.25, 0.5, 1.0]),
        ("uniform", 16, 10, 12, [0.25, 0.5, 1.0]),
        ("uniform", 8, 6, 12, [0.25, 0.5, 1.0, 2.0]),
        ("uniform", 2, 4, 13, TIMES),
        ("uniform", 1, 3, 14, TIMES),
        ("uniform", 1, 2, 16, TIMES + [8.0]),
        # A controlled comparison of the binary local basis at matched variance.
        ("bernoulli", 4, 3, 14, TIMES),
        ("bernoulli", 4, 5, 13, TIMES),
        ("bernoulli", 16, 8, 12, [0.25, 0.5, 1.0]),
    ]
    refinement = [
        ("uniform", 4, 8, 12, [0.25, 0.5, 1.0, 2.0]),
        ("uniform", 1, 4, 13, [0.25, 0.5, 1.0, 2.0]),
    ]
    if refine:
        keys = {(dist, str(W), f"p{p}_d{d}") for dist, W, p, d, _ in refinement}
        with (HERE / "results.csv").open() as stream:
            rows = [row for row in csv.DictReader(stream)
                    if (row["dist"], row["W"], row["variant"]) not in keys]
        with (HERE / "diagnostics.csv").open() as stream:
            scaling = [row for row in csv.DictReader(stream)
                       if (row["dist"], row["W"], f"p{row['p']}_d{row['depth']}") not in keys]
    studies = refinement if refine else base
    for dist, W, p, d, times in studies:
        try:
            values, rec = run_case(dist, W, p, d, times, [0, 3, 10], diagnostics=True)
        except BudgetExceeded as err:
            print(f"{dist} W={W} p={p} d={d} stopped: {err}", flush=True)
            continue
        rows.extend(values)
        scaling.extend(rec)
    write_csv("results.csv", rows, RESULT_HEADER)
    write_csv("diagnostics.csv", scaling)


def reference():
    samples = []
    times = np.array([0.25, 0.5, 1.0, 2.0])
    radii = [0, 3, 10]
    largest = radii[-1]
    N = 2048
    for W in [1, 2, 4, 8, 16]:
        rng = np.random.default_rng(9126 + W)
        a = anderson.spectral_radius_bound(W)
        order = anderson.cheb_order(a * max(times), 1e-13)
        lattice = (order + 1) // 2 + largest + 1
        psi = anderson.initial_state(largest, "A")
        ks = np.arange(order + 1)
        coeff = 2 * (-1j) ** (ks % 4) * jv(ks, a * times[:, None])
        coeff[:, 0] *= 0.5
        shape = (2 * lattice + 1,) * 2
        observations = np.empty((len(radii), len(times), N))
        start = perf_counter()
        for i in range(N):
            v = anderson.sample_potential(shape, W, rng)
            moments = anderson.cheb_box_moments(v, psi, largest, order, a)
            evolved = (coeff @ moments.reshape(order + 1, -1)).reshape(
                len(times), 2 * largest + 1, 2 * largest + 1)
            mass = np.abs(evolved) ** 2
            for j, R in enumerate(radii):
                inside = slice(largest - R, largest + R + 1)
                observations[j, :, i] = 1 - mass[:, inside, inside].sum(axis=(1, 2))
        elapsed = perf_counter() - start
        print(f"reference W={W}, N={N}, {elapsed:.2f}s", flush=True)
        for R, observations_R in zip(radii, observations, strict=True):
            for t, data in zip(times, observations_R, strict=True):
                mean = data.mean()
                stderr = data.std(ddof=1) / np.sqrt(N)
                samples.append(dict(W=W, R=R, t=t, mean=mean, stderr=stderr, N=N,
                                    eb99=anderson.empirical_bernstein_halfwidth(data, delta=0.01),
                                    wall_s=elapsed))
    write_csv("mc_check.csv", samples)


def probe():
    for dist, p, depth in (("uniform", 2, 12), ("uniform", 3, 14), ("uniform", 4, 14),
                           ("uniform", 5, 14), ("uniform", 5, 15), ("uniform", 5, 16),
                           ("uniform", 6, 14), ("uniform", 8, 14), ("uniform", 10, 14),
                           ("uniform", 3, 16), ("bernoulli", 5, 15)):
        started = perf_counter()
        try:
            g = build_graph(p, depth, dist)
            print(dist, p, depth, "N", g.size, "B", g.boundary[-1], "expanded", g.orbit_sizes.sum(),
                  "d_counts", g.depth_counts, "sec", perf_counter() - started,
                  "RSS MiB", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, flush=True)
        except BudgetExceeded as err:
            print(dist, p, depth, str(err), flush=True)


def recursion():
    W, p, depth, dist = 4, 3, 10, "uniform"
    times = [0.5, 1.0, 2.0, 4.0]
    graph = build_graph(p, depth, dist)
    a, _, wave, _, _, _, _ = propagate(graph, W, dist, times)
    H, _ = make_matrices(graph, W, dist, a)
    previous = np.zeros(graph.size)
    current = np.zeros_like(previous)
    current[0] = 1
    diag, off_diag, rows = [], [], []
    for step in range(1, 33):
        direction = a * (H @ current)
        if off_diag:
            direction -= off_diag[-1] * previous
        diagonal = float(direction @ current)
        diag.append(diagonal)
        direction -= diagonal * current
        if step in (8, 16, 24, 32):
            eig, vec = eigh_tridiagonal(diag, off_diag)
            for time, state in zip(times, wave, strict=True):
                amplit = complex(np.exp(-1j * time * eig) @ vec[0] ** 2)
                target = complex(*state[:, 0])
                rows.append(dict(t=time, lanczos_steps=step, coherent_amplitude=amplit.real,
                                 chebyshev_amplitude=target.real,
                                 amplitude_difference=abs(amplit - target),
                                 coherent_return=abs(target) ** 2,
                                 total_return=float((state[:, graph.radii == 0] ** 2).sum())))
        norm = float(np.linalg.norm(direction))
        if norm == 0:
            break
        off_diag.append(norm)
        previous, current = current, direction / norm
    write_csv("recursion.csv", rows)


def scale():
    rows = []
    for W in [1, 4, 16]:
        for t in [1, 2, 4, 8, 16]:
            a = 4 + W / 2
            z = arb(a) * t
            x = arb(W) * t / (2 * arb(3).sqrt())
            for tolerance in ["1e-3", "1e-6"]:
                half = arb(tolerance) / 2
                p = next(p for p in range(1000) if x ** (p + 1) / factorial(p + 1) < half)
                d = next(d for d in range(int(a * t / 2), 1000) if 2 * tail(z, d) < half)
                # Visit d-p+1 sites along a straight path, then count degree <= p
                # occupation choices. Dividing by 8 allows for square symmetries.
                minimum_orbits = (comb(d + 1, p) + 7) // 8 if d >= p else 0
                rows.append(dict(W=W, t=t, abs_target=tolerance, sufficient_p=p,
                                 sufficient_depth=d, minimum_orbits=minimum_orbits))
    write_csv("scaling_targets.csv", rows)


if __name__ == "__main__":
    commands = {"validate": validation, "benchmark": benchmark, "refine": lambda: benchmark(refine=True),
                "reference": reference,
                "probe": probe, "recursion": recursion, "scale": scale}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=commands)
    args = parser.parse_args()
    commands[args.command]()
