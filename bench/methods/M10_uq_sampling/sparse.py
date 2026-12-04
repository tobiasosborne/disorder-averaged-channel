"""Smolyak Clenshaw–Curtis quadrature on active spatial shells."""

from collections import defaultdict
import itertools
import json
import math
from pathlib import Path
import time

import numpy as np
from numpy.polynomial.legendre import legvander

from benchmark import DELTA, add_row, bernstein
from solver import Solver


def increments(max_budget):
    size = 2**max_budget
    grid = (1 - np.cos(np.pi * np.arange(size + 1) / size)) / 2
    grid[size // 2] = 0.5
    previous = {size // 2: 1.0}
    differences = [previous]
    for level in range(1, max_budget + 1):
        ids = np.arange(0, size + 1, 2 ** (max_budget - level))
        rhs = np.zeros(len(ids))
        rhs[0] = 1.0
        weights = np.linalg.solve(legvander(2 * grid[ids] - 1, len(ids) - 1).T, rhs)
        rule = dict(zip(ids, weights))
        differences.append({k: w - previous.get(k, 0.0) for k, w in rule.items()})
        previous = rule
    return grid, differences


def sparse_rule(weight, budget, increments):
    """Expand only nonzero-index coordinates, combining duplicate nodes."""
    dimension = len(weight)
    mid = next(iter(increments[0]))
    out = defaultdict(float)
    point = [mid] * dimension

    def accumulate(start, remaining, factor):
        out[tuple(point)] += factor
        for j in range(start, dimension):
            for level in range(1, remaining // weight[j] + 1):
                for node, w in increments[level].items():
                    point[j] = node
                    accumulate(j + 1, remaining - level * weight[j], factor * w)
            point[j] = mid

    accumulate(0, budget, 1.0)
    return {k: v for k, v in out.items() if abs(v) > 1e-16}


def quadrature(solver, active, budget, rng=None):
    weights = [1 if i < 5 else 2 if i < 13 else 3 for i in range(active)]
    start = time.perf_counter()
    grid, rules = increments(budget)
    rule = sparse_rule(weights, budget, rules)
    out = []
    items = iter(rule.items())
    while entries := list(itertools.islice(items, 32)):
        samples = np.full((len(entries), solver.dimension), 0.5)
        ids, multipliers = zip(*entries)
        samples[:, :active] = grid[np.asarray(ids)]
        out.extend(solver(samples) * np.asarray(multipliers))
    assert abs(math.fsum(rule.values()) - 1) < 1e-11
    return dict(
        active=active, budget=budget, nodes=len(rule), result=math.fsum(out),
        elapsed=time.perf_counter() - start, H=len(rule)*solver.order,
    )


def main():
    rows, diagnostics = [], []
    rng = np.random.default_rng(108108)
    for W, R, t in [
        (4, 0, 0.25), (4, 0, 0.5), (4, 0, 1.0),
        (16, 0, 0.25), (16, 0, 0.5), (16, 0, 1.0), (4, 3, 2.0),
    ]:
        solver = Solver(W, R, t)
        n = 4096
        start = time.perf_counter()
        values = np.concatenate([
            solver(rng.random((64, solver.dimension))) for _ in range(n // 64)
        ])
        mc_variance = float(values.var(ddof=1))
        mc_mean = float(values.mean())
        width = 1.0
        if R == 0 and t <= 0.5:
            # Off-diagonal block across origin vs complement has norm 2.
            # The probability derivative inequality gives P_esc <= sin(2t)^2.
            width = math.sin(2 * t)**2 + solver.bias()
        half = bernstein(values, DELTA, width) + solver.bias()
        notes = f"delta={DELTA}; n={n}; H={n*solver.order}; SE={math.sqrt(mc_variance/n):.6g}"
        rows.append(add_row(solver, "short_mc", mc_mean, time.perf_counter() - start, notes, half))
        grid = [
            quadrature(solver, dimension, budget)
            for dimension, budget in [(5, 5), (13, 5), (25, 2), (25, 3), (25, 4), (25, 5), (25, 6)]
        ]
        for i, current in enumerate(grid):
            estimate = current["result"]
            order_delta = abs(estimate - grid[i-1]["result"]) if i >= 3 else None
            if current["active"] == 25 and current["budget"] == 5:
                radius_delta = abs(estimate - grid[1]["result"])
            elif current["active"] == 13:
                radius_delta = abs(estimate - grid[0]["result"])
            else:
                radius_delta = None
            notes = (
                f"active={current['active']}; budget={current['budget']}; nodes={current['nodes']}; "
                f"H={current['H']}; order_drift={order_delta}; radius_drift={radius_delta}"
            )
            rows.append(add_row(
                solver, f"smolyak_d{current['active']}_q{current['budget']}",
                estimate, current["elapsed"], notes,
            ))
        diagnostics.append(dict(
            W=W, R=R, t=t, K=solver.order, L=solver.L, d=solver.dimension,
            mc=mc_mean, mc_se=math.sqrt(mc_variance/n), grids=grid,
        ))
        print(f"W={W} R={R} t={t}: {grid[-1]['nodes']} points, estimate {grid[-1]['result']:.10f}", flush=True)
    Path("sparse.json").write_text(json.dumps(dict(rows=rows, diagnostics=diagnostics), indent=2) + "\n")


if __name__ == "__main__":
    main()
