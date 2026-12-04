"""Lattice influence-network experiments and deterministic error budgets."""

import argparse
import json
from functools import lru_cache
from math import inf, nextafter
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx
from scipy.special import jv

from catalog import build_catalog
from contract import clean_cluster, cluster_contraction, quadrature_unit, split_bound

ctx.prec = 100
ctx.threads = 1

SHORT = [
    (1, 0.25, 3, 7), (2, 0.25, 3, 7), (4, 0.25, 3, 7), (8, 0.25, 4, 7),
    (16, 0.25, 5, 7), (1, 0.5, 3, 8), (2, 0.5, 3, 8), (4, 0.5, 4, 8),
    (8, 0.5, 5, 7), (16, 0.5, 6, 6),
]
ECONOMY = [(W, 0.5, q, 6) for W, q in ((1, 2), (2, 3), (4, 3), (8, 4))]
MIDDLE_A = [
    (1, 1, 2, 9), (1, 1, 3, 9), (2, 1, 3, 9), (4, 1, 3, 9),
]
MIDDLE_B = [
    (4, 1, 4, 7), (1, 2, 2, 9), (1, 2, 3, 8),
    (4, 2, 3, 8), (1, 4, 2, 8),
]
STRONG_A = [
    (8, 1, 3, 8), (8, 1, 4, 7), (16, 1, 3, 8), (16, 1, 4, 8),
]
STRONG_B = [
    (16, 1, 5, 7), (16, 2, 3, 8), (16, 2, 4, 7),
    (16, 2, 5, 6), (16, 4, 5, 6),
]


def save_json(filename, data):
    Path(filename).write_text(json.dumps(data, indent=2) + "\n")


def outward(ball, direction):
    endpoint = ball.lower() if direction < 0 else ball.upper()
    binary = float(endpoint)
    # An additional ulp ensures the shortest round-trip decimal is outward too.
    return nextafter(nextafter(binary, direction * inf), direction * inf)


def catalog():
    start = perf_counter()
    counts, coefficients = build_catalog()
    seconds = perf_counter() - start
    save_json("catalog.json", {
        "counts": counts, "seconds": seconds,
        "coefficients": {k: [[*graph, c] for graph, c in table.items()]
                         for k, table in coefficients.items()},
    })
    for k, table in coefficients.items():
        print(f"supports <= {k}: {counts[k]} at size {k}; {len(table)} marked graphs",
              flush=True)
    print(f"catalog wall = {seconds:.3f}s", flush=True)


def load_catalog():
    data = json.loads(Path("catalog.json").read_text())
    return {int(k): {(tuple(rows), mark): c for rows, mark, c in table}
            for k, table in data["coefficients"].items()}


@lru_cache(maxsize=16384)
def clean_cached(graph, t):
    return clean_cluster(graph, t)


@lru_cache(maxsize=None)
def full_lattice(t, R):
    arg = arb(2) * arb(t)
    bessel_j = (arg.bessel_j(0)**2 + 2 * sum(arg.bessel_j(j)**2 for j in range(1, R+1)))
    bessel_i = (arg.bessel_i(0)**2 + 2 * sum(arg.bessel_i(j)**2 for j in range(1, R+1)))
    total = (2 * arg).bessel_i(0)**2
    return 1 - bessel_j**2, bessel_i**2, total - bessel_i**2


def mass_bound(full, kept, q_unit, center_width, no_hop):
    omitted = full - kept
    if omitted.upper() < 0:
        raise ArithmeticError("retained unsigned mass exceeds the exact total")
    tail = center_width * max(arb(0), omitted.upper())
    quadrature = q_unit * max(arb(0), (kept - no_hop).upper())
    return tail.upper(), quadrature.upper(), omitted.upper()


def run_configuration(coefficients, W, t, q, kmax, steps=0):
    levels = range(max(1, kmax - 2), kmax+1)
    needed = set().union(*(coefficients[k] for k in levels))
    graphs = sorted(needed, key=lambda g: (len(g[0]), g))
    estimated_assignments = sum((q**len(graph[0]) + 1)//2 for graph in graphs)
    graph_results = {}
    start = perf_counter()
    costs = {}
    for graph in graphs:
        size = len(graph[0])
        graph_start = perf_counter()
        values, numerical = cluster_contraction(graph, W, t, q, steps)
        clean = clean_cached(graph, t)
        graph_results[graph] = values, numerical, clean
        costs[size] = costs.get(size, 0.) + (perf_counter() - graph_start)
    runtime = perf_counter() - start
    output = []
    center_width = min(arb(2) / 3, (arb(W) * arb(t))**2 / 24)
    beta = 1 - center_width
    q_unit = 2 * quadrature_unit(W, t, q)
    for k in levels:
        table = coefficients[k]
        totals = [arb(0) for _ in range(8)]
        numerical = arb(0)
        for graph, coefficient in table.items():
            values, error, clean = graph_results[graph]
            for i, value in enumerate((*map(arb, values), *clean)):
                totals[i] += coefficient * value
            numerical += abs(coefficient) * error
        for R, raw_i, clean_i, inside_i, outside_i in ((0, 0, 2, 4, 5), (3, 1, 3, 7, 6)):
            exact_clean, full_in, full_out = full_lattice(t, R)
            inside = mass_bound(full_in, totals[inside_i], q_unit, center_width, 1)
            outside = mass_bound(full_out, totals[outside_i], q_unit, center_width, 0)
            side, (tail, quad, omitted) = min(
                (("inside", inside), ("outside", outside)), key=lambda entry: sum(entry[1][:2])
            )
            split = split_bound(W, t, steps) if steps else arb(0)
            estimate = totals[raw_i] + beta * (exact_clean - totals[clean_i])
            error = tail + quad + numerical + split
            lo = max(0., outward(estimate - error, -1))
            hi = min(1., outward(estimate + error, 1))
            if lo > hi:
                raise ArithmeticError("empty certified interval")
            # Include the decimal round-trip error in the portable central budget.
            portable = numerical + abs(estimate - arb(float(estimate))).upper()
            portable += 2 * arb(2)**-53 * abs(estimate).upper() + arb(2)**-950
            output.append(dict(
                W=W, t=t, q=q, k=k, kmax=kmax, R=R, steps=steps,
                estimate=float(estimate), raw=float(totals[raw_i]),
                clean_raw=float(totals[clean_i]), lo=lo, hi=hi, tail=outward(tail, 1),
                quad=outward(quad, 1), numerical=outward(portable, 1),
                split=float(split), omitted=outward(omitted, 1), mass_side=side,
                uncapped=outward(error, 1),
                wall_s=runtime, graphs=len(graphs), assignments=estimated_assignments,
                time_top_layer=costs[kmax], portable=True,
            ))
    focused = [row for row in output if row["k"] == kmax]
    print(f"W={W:2g} t={t:4g} q={q} k={kmax} M={steps:3d} "
          f"samples={estimated_assignments:9d} wall={runtime:7.3f}s "
          + " ".join(f'R{row["R"]}={row["estimate"]:.9f} '
                     f'(tail={row["tail"]:.3g},quad={row["quad"]:.3g})'
                     for row in focused), flush=True)
    return output


def hybrid():
    coefficients = load_catalog()
    cluster_contraction(((0,), 0), 0, 0.25, 1)
    available = {}
    for stage in ("short", "middle_a", "middle_b"):
        for row in json.loads(Path(f"{stage}.json").read_text()):
            if row.get("portable"):
                key = row["W"], row["t"], row["q"], row["k"], row["R"]
                available[key] = row
    results = []
    for W, t, shells in (
        (16, 0.5, ((6, 6), (8, 3))),
        (1, 1, ((8, 3), (10, 2))),
    ):
        start = perf_counter()
        runs = {}
        previous = 0
        for k, q in shells:
            for needed in (k, previous):
                if needed == 0 or (W, t, q, needed, 0) in available:
                    continue
                cutoff = k if needed > k - 3 else needed
                for row in run_configuration(coefficients, W, t, q, cutoff):
                    available[W, t, q, row["k"], row["R"]] = row
            previous = k
        masses = {}
        for k, _ in shells:
            masses[k] = [arb(0) for _ in range(4)]
            for graph, coefficient in coefficients[k].items():
                for i, value in enumerate(clean_cached(graph, t)[2:]):
                    masses[k][i] += coefficient * value
        kmax = shells[-1][0]
        center_width = min(arb(2) / 3, (arb(W) * arb(t))**2 / 24)
        for R, positive_inside_i, positive_outside_i in ((0, 0, 1), (3, 3, 2)):
            previous = 0
            numerical = center = quad_in = quad_out = arb(0)
            for k, q in shells:
                higher = available[W, t, q, k, R]
                lower = available[W, t, q, previous, R] if previous else None
                center += arb(higher["estimate"]) - (arb(lower["estimate"]) if lower else 0)
                numerical += arb(higher["numerical"]) + (arb(lower["numerical"]) if lower else 0)
                if previous:
                    quad_in += (masses[k][positive_inside_i] - masses[previous][positive_inside_i]
                                ) * 2 * quadrature_unit(W, t, q)
                    quad_out += (masses[k][positive_outside_i] - masses[previous][positive_outside_i]
                                 ) * 2 * quadrature_unit(W, t, q)
                else:
                    quad_in += (masses[k][positive_inside_i] - 1) * 2 * quadrature_unit(W, t, q)
                    quad_out += masses[k][positive_outside_i] * 2 * quadrature_unit(W, t, q)
                for run in (higher, lower):
                    if run:
                        runs[run["q"], run["kmax"]] = run["wall_s"], run["assignments"]
                previous = k
            _, full_in, full_out = full_lattice(t, R)
            tail_in = center_width * (full_in - masses[kmax][positive_inside_i])
            tail_out = center_width * (full_out - masses[kmax][positive_outside_i])
            side, tail, quad, omitted = min((
                ("inside", tail_in, quad_in, full_in - masses[kmax][positive_inside_i]),
                ("outside", tail_out, quad_out, full_out - masses[kmax][positive_outside_i]),
            ), key=lambda entry: (entry[1] + entry[2]).upper())
            error = tail + quad + numerical
            lo = max(0., outward(center - error, -1))
            hi = min(1., outward(center + error, 1))
            if lo > hi:
                raise ArithmeticError("empty hybrid interval")
            run_seconds = sum(time for time, _ in runs.values())
            results.append(dict(
                W=W, t=t, q=shells[0][1], k=kmax, kmax=kmax, R=R, steps=0,
                estimate=float(center), lo=lo, hi=hi, tail=outward(tail, 1),
                quad=outward(quad, 1), numerical=outward(numerical, 1), split=0.,
                mass_side=side, omitted=outward(omitted, 1), uncapped=outward(error, 1),
                shells=shells, wall_s=max(perf_counter() - start, run_seconds),
                assignments=sum(assignments for _, assignments in runs.values()),
            ))
        save_json("hybrid.json", results)


def split():
    coefficients = load_catalog()
    results = []
    for W, t, q, k in ((4, 0.5, 3, 6), (16, 0.5, 5, 5), (16, 1, 5, 5)):
        for steps in (0, 4, 8, 16, 32, 64):
            results.extend(run_configuration(coefficients, W, t, q, k, steps))
            save_json("split.json", results)


def validate():
    from collections import defaultdict
    from itertools import product
    from scipy.special import roots_legendre

    # An independent literal counter contraction on a hopping dimer.
    W, t, steps = 16, 0.5, 5
    h = t / steps
    history = {(0, 0, 0): 1 + 0j}
    for step in range(steps):
        new = defaultdict(complex)
        kinetic = h / 2 if step == 0 else h
        for (i, j, counter), amplitude in history.items():
            for a, b in product((0, 1), repeat=2):
                applied_i = np.cos(kinetic) if i == a else 1j * np.sin(kinetic)
                applied_j = np.cos(kinetic) if j == b else 1j * np.sin(kinetic)
                new[a, b, counter + (a == 0) - (b == 0)] += (
                    applied_i * applied_j.conjugate() * amplitude
                )
        history = new
    half_to_origin = (np.cos(h / 2), 1j * np.sin(h / 2))
    counter_answer = sum(half_to_origin[i] * half_to_origin[j].conjugate() * val
                         * np.sinc(W*h*delta/(2*np.pi))**2
                         for (i, j, delta), val in history.items()).real
    dimer = ((2, 1), 0)
    gauss_answer = 1 - cluster_contraction(dimer, W, t, 14, steps)[0][0]
    nodes, weights = roots_legendre(64)
    frequency = np.sqrt(1 + ((nodes[:, None] - nodes) * W / 4)**2)
    dimer_exact = (weights @ ((np.sin(t * frequency) / frequency)**2) @ weights) / 4
    dimer_computed = cluster_contraction(dimer, W, t, 14)[0][0]
    assert abs(counter_answer - gauss_answer) < 1e-12
    assert abs(dimer_exact - dimer_computed) < 1e-12
    coefficients = load_catalog()
    rows = run_configuration(coefficients, 0, 0.5, 1, 9)
    clean_checks = []
    for row in rows:
        R = row["R"]
        bessel = 1 - np.sum(jv(np.arange(-R, R+1), 1.)**2)**2
        diff = abs(row["raw"] - bessel)
        region_mass = row["omitted"]
        assert diff <= region_mass + 1e-14
        clean_checks.append(dict(k=row["k"], R=R, raw=row["raw"], bessel=float(bessel),
                                 difference=float(diff), omitted=region_mass))
    save_json("validation.json", dict(
        dimer_counter=counter_answer, dimer_split_fourier=gauss_answer,
        dimer_exact=float(dimer_exact), dimer_computed=dimer_computed,
        counter_discrepancy=abs(counter_answer-gauss_answer),
        continuum_discrepancy=abs(float(dimer_exact)-dimer_computed),
        clean=clean_checks,
    ))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "stage",
        choices=("catalog", "short", "economy", "middle_a", "middle_b", "strong_a", "strong_b",
                 "split", "validate", "hybrid"),
    )
    args = parser.parse_args()
    if args.stage in ("catalog", "split", "validate", "hybrid"):
        globals()[args.stage]()
        return
    cases = globals()[args.stage.upper()]
    coefficients = load_catalog()
    cluster_contraction(((0,), 0), 0, 0.25, 1)  # JIT warmup is separate from row timings.
    results = []
    for W, t, q, k in cases:
        results.extend(run_configuration(coefficients, W, t, q, k))
        save_json(f"{args.stage}.json", results)


if __name__ == "__main__":
    main()
