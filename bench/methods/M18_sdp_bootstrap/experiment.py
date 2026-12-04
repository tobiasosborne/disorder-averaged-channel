"""Run single-threaded conic solves. Each invocation has a separate output shard."""

import argparse
import csv
import resource
import sys
from pathlib import Path
from time import perf_counter

from flint import arb

from basis import make_basis, build_graph, outward_decimal, BudgetExceeded
from bootstrap import occupation, stepping, time_settings
import augmented

HERE = Path(__file__).resolve().parent
RUNS = HERE / ".runs"
CORE = (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64)
GRID = (1, 2, 4, 8, 16)
RESULT_HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
DETAIL_HEADER = ("graph_states", "graph_s", "basis_s", "model_s", "rows", "variables", "nnz",
                 "panels", "time_order", "primal_min", "primal_max", "dual_min", "dual_max",
                 "status_min", "status_max", "iter_min", "iter_max", "solve_s", "check_s",
                 "peak_rss_mb", "clean_exact")


def solve_case(work, disorder, radius, time, size, refine, basis, graph_states, graph_s,
               degree_cap, depth):
    beta, norm, residual, factors, forcing, basis_s = basis
    a = 4 + disorder / 2
    panels, degree = time_settings(work, time, a, refine)
    started = perf_counter()
    if work == "occupation":
        model, objective = occupation(beta, norm, residual, time, panels, degree, factors[radius],
                                      forcing, degree_cap, disorder, depth)
    else:
        model, objective = stepping(beta, norm, residual, time, panels, degree, factors[radius], a)
    answers, _, (nrows, ncols), nnz = model.solve(objective, True, 12.)
    total = perf_counter() - started
    sol_lo, dual_lo, tlo, vlo = answers[0]
    sol_hi, dual_hi, thi, vhi = answers[1]
    lo = outward_decimal(dual_lo, True)
    hi = outward_decimal(-dual_hi, False)
    assert float(lo) <= float(hi)
    variant = f"{work}_n{size}"
    if degree_cap is not None:
        variant += f"_p{degree_cap}"
    if depth < size - 1:
        variant += f"_d{depth}"
    if refine:
        variant += "_refined"
    notes = (f"lower/upper duals repaired and checked with Arb | panels={panels} | "
             f"time_order={degree} | {sol_lo.status}/{sol_hi.status}")
    row = ["M18_sdp_bootstrap", variant, "uniform", disorder, radius, "A", time, "", lo, hi,
           "rigorous", f"{total + basis_s + graph_s:.6f}", notes]
    clean = ""
    if disorder == 0:
        z = 2 * arb(time)
        one_axis = z.bessel_j(0)**2 + 2 * sum(z.bessel_j(k)**2 for k in range(1, radius + 1))
        clean_ball = 1 - one_axis**2
        assert arb(lo) < clean_ball < arb(hi)
        clean = float(clean_ball.mid())
    row.extend([graph_states, graph_s, basis_s, total - (tlo + thi + vlo + vhi),
                nrows, ncols, nnz, panels, degree,
                sol_lo.obj_val, -sol_hi.obj_val, sol_lo.obj_val_dual, -sol_hi.obj_val_dual,
                sol_lo.status, sol_hi.status, sol_lo.iterations, sol_hi.iterations,
                tlo + thi, vlo + vhi, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024, clean])
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--disorder", type=int, nargs="+", default=GRID)
    parser.add_argument("--times", type=float, nargs="+", default=CORE)
    parser.add_argument("--methods", nargs="+", choices=("occupation", "stepping"),
                        default=("occupation", "stepping"))
    parser.add_argument("--refine", action="store_true")
    parser.add_argument("--degree-cap", type=int)
    parser.add_argument("--depth", type=int)
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--graph-limit", type=int, default=augmented.MAX_STATES)
    args = parser.parse_args()
    if args.degree_cap is not None and args.methods != ["occupation"]:
        parser.error("Pass --methods occupation for the forced degree-capped model")
    if args.depth is not None and (args.degree_cap is None or not 1 <= args.depth < args.size):
        parser.error("--depth requires --degree-cap and must be positive and smaller than --size")
    if args.graph_limit < 1:
        parser.error("--graph-limit must be positive")
    augmented.MAX_STATES = args.graph_limit
    started = perf_counter()
    depth = args.size - 1 if args.depth is None else args.depth
    cap = depth if args.degree_cap is None else args.degree_cap
    try:
        graph = build_graph(cap, depth, "uniform", active=args.disorder != [0])
    except BudgetExceeded as err:
        if not args.probe:
            raise
        print(f"n={args.size} p={cap} depth={depth} {err} after {perf_counter() - started:.3f}s",
              flush=True)
        return
    graph_s = perf_counter() - started
    print(f"n={args.size} graph={graph.size} graph_s={graph_s:.3f}", flush=True)
    if args.probe:
        return
    RUNS.mkdir(exist_ok=True)
    output = RUNS / f"{args.name}.csv"
    with output.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(RESULT_HEADER + list(DETAIL_HEADER))
        for disorder in args.disorder:
            basis = make_basis(graph, disorder, args.size, args.degree_cap)
            print(f"W={disorder} basis_s={basis[-1]:.3f}", flush=True)
            for time in args.times:
                for work in args.methods:
                    for radius in (0, 3):
                        try:
                            row = solve_case(work, disorder, radius, time, args.size,
                                             args.refine, basis, graph.size, graph_s, args.degree_cap,
                                             depth)
                        except Exception:
                            print(f"failed W={disorder} t={time} {work} R={radius}", file=sys.stderr)
                            raise
                        writer.writerow(row)
                        handle.flush()


if __name__ == "__main__":
    main()
