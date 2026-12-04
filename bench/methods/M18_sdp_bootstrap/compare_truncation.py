"""An independent M09 Duhamel control on the exact same degree/depth graph."""

import argparse
import csv
from time import perf_counter

import numpy as np

from experiment import RUNS
# Importing experiment puts the immutable M09 source directory on sys.path.
from augmented import (BudgetExceeded, build_graph, choose_order, coefficient_schedule, flux_error,
                       make_matrices, probability_interval, propagate, split_projection_error)


def no_flux(graph, w, a, time):
    """Same Chebyshev propagation with the degree/depth estimate alone."""
    h, _ = make_matrices(graph, w, "uniform", a)
    order = choose_order(a, time)
    weights, evaluation = coefficient_schedule(a, time, order)
    state = np.zeros((2, graph.size))
    previous = np.zeros(graph.size)
    previous[0] = 1.
    current = h @ previous
    state[0] = weights[0] * previous
    for k in range(1, order + 1):
        state[k % 2] += weights[k] * current
        if k != order:
            previous, current = current, 2 * (h @ current) - previous
    return state, evaluation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, required=True)
    parser.add_argument("--degree-cap", type=int, required=True)
    args = parser.parse_args()
    started = perf_counter()
    graph = build_graph(args.degree_cap, args.depth, "uniform")
    graph_s = perf_counter() - started
    RUNS.mkdir(exist_ok=True)
    path = RUNS / f"compare_p{args.degree_cap}_d{args.depth}.csv"
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow("W,R,t,p,depth,graph_states,P_esc,lo,hi,flux_err,split_err,wall_s".split(","))
        for time in (1, 2, 4, 8):
            started = perf_counter()
            w = 1
            a = 4 + w / 2
            split = split_projection_error(w, a, time, args.degree_cap, args.depth)
            try:
                _, orders, estimates, schedules, grams, _, _ = propagate(graph, w, "uniform", [time])
                state = estimates[0]
                evaluation = schedules[0][1]
                flux = flux_error(grams, a, time, orders[0])
                error = flux.min(split)
                flux_value = float(flux.mid())
            except BudgetExceeded:
                state, evaluation = no_flux(graph, w, a, time)
                error = split
                flux_value = ""
            for radius in (0, 3):
                point, lo, hi = probability_interval(graph, state, radius, error, evaluation)
                writer.writerow([w, radius, time, args.degree_cap, args.depth, graph.size,
                                 point, lo, hi, flux_value, float(split.mid()),
                                 graph_s + perf_counter() - started])
                handle.flush()
            print(f"p={args.degree_cap} depth={args.depth} t={time} s={perf_counter() - started:.2f}",
                  flush=True)


if __name__ == "__main__":
    main()
