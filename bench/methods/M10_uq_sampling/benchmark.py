"""Reproducible, radius-ordered UQ experiments for the Anderson escape."""

import argparse
import csv
import json
import math
from pathlib import Path
import time

from flint import arb
import numpy as np
from scipy.stats import qmc, t as student

from solver import Solver, evaluate, upper

METHOD = "M10_uq_sampling"
FIELDS = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
CELLS = [(2, 3, 8), (4, 3, 16), (8, 0, 32), (16, 0, 64), (16, 3, 64)]
REPS = 16
DELTA = 0.05
PICK_GROUPS = (1, 5, 25, 113, 313)


def interval(mean, half):
    return [min(1.0, max(0.0, x)) for x in (mean - half, mean + half)]


def hoeffding(n, delta=DELTA, width=1.0):
    return width * math.sqrt(math.log(2 / delta) / (2 * n))


def bernstein(x, delta=DELTA, width=1.0):
    log = math.log(4 / delta)
    n = len(x)
    return math.sqrt(2 * x.var(ddof=1) * log / n) + 7 * width * log / (3 * (n - 1))


def add_row(solver, key, value, elapsed, notes, half=None):
    lo, hi = interval(value, half) if half is not None else ("", "")
    return dict(zip(FIELDS, (
        METHOD, key, "uniform", solver.W, solver.R, "A", solver.t,
        value, lo, hi, "rigorous-probabilistic" if half is not None else "a-posteriori-estimate",
        elapsed, notes,
    )))


def evaluate_batch(solver, samples, fn, repetitions, n, random_seed):
    rng = np.random.default_rng(random_seed)
    before = time.perf_counter()
    for i in range(repetitions):
        samples[i] = solver(fn(rng, n, solver.dimension))
    return time.perf_counter() - before


def lattice_generator(n, dimension, distances):
    """Use a weighted CBC search for the first 32 dimensions of the nested rule."""
    rng = np.random.default_rng(11621)
    odd = np.arange(1, n, 2)
    generator = rng.choice(odd, size=dimension)
    generator[0] = 1
    grid = np.arange(n) / n
    b2 = grid**2 - grid + 1 / 6
    criterion = 1 + b2
    terms = b2[(np.arange(n)[None, :] * odd[:, None]) % n]
    for j in range(1, min(32, dimension)):
        weight = (1 + distances[j]) ** -2
        scores = (1 + weight * terms) @ criterion
        best = int(np.argmin(scores))
        generator[j] = odd[best]
        criterion *= 1 + weight * terms[best]
    return generator


def sample_functions(solver, n):
    def plain(rng, n, d):
        return rng.random((n, d))

    def sobol(rng, n, d):
        active = min(8192, d)
        engine = qmc.Sobol(d=active, scramble=True, bits=52, rng=rng)
        points = engine.random_base2(int(math.log2(n)))
        if active == d:
            return points
        return np.hstack((points, rng.random((n, d - active))))

    exponent = int(math.log2(n))
    indices = np.array([int(f"{k:0{exponent}b}"[::-1], 2) for k in range(n)])
    generator = lattice_generator(n, solver.dimension, [sum(map(abs, ij)) for ij in solver.coordinates])
    lattice_grid = ((indices[:, None] * generator) % n) / n

    def lattice(rng, n, d):
        return (lattice_grid + rng.random(d)) % 1

    return [("mc", plain), ("sobol", sobol), ("shifted_lattice", lattice)]


def qmc_comparison(solver, n, seed, sampler=None):
    diagnostics = {}
    rows = []
    mc = None
    for i, (name, fn) in enumerate(sample_functions(solver, n)):
        if sampler is not None and name != sampler:
            continue
        samples = np.empty((REPS, n))
        elapsed = evaluate_batch(solver, samples, fn, REPS, n, seed + i)
        means = samples.mean(axis=1)
        sizes = np.arange(8, n + 1)
        sizes = sizes[(sizes & (sizes - 1)) == 0]
        errors = [float(samples[:, :m].mean(axis=1).std(ddof=1)) for m in sizes]
        rate = -float(np.polyfit(np.log(sizes), np.log(errors), 1)[0])
        standard_error = errors[-1] / math.sqrt(REPS)
        t_half = standard_error * student.ppf(0.975, REPS - 1)
        if name == "mc":
            population = samples.ravel()
            half = min(hoeffding(len(population), DELTA / 2), bernstein(population, DELTA / 2))
            mc = {"variance": float(population.var(ddof=1)), "n": len(population), "seconds": elapsed}
        else:
            half = hoeffding(REPS)
        diagnostics[name] = dict(
            sizes=sizes.tolist(), sd=errors, rate=rate, t_half=t_half,
            sample_mean=float(means.mean()), h_work=REPS * n * solver.order, elapsed=elapsed,
        )
        notes = (
            f"delta={DELTA}; n={n}; reps={REPS}; H={REPS*n*solver.order}; "
            f"replicate_SD={errors[-1]:.6g}; t_halfwidth_diagnostic={t_half:.6g}"
        )
        rows.append(add_row(solver, name, float(means.mean()), elapsed, notes, half + solver.bias()))
        print(f"  {name}: {elapsed:.2f}s", flush=True)
    return rows, diagnostics, mc


def group_total_indices(solver, seed, n=192):
    """Complement total indices, using pairs sharing the inner group."""
    start = time.perf_counter()
    rng = np.random.default_rng(seed)
    groups = [g for g in PICK_GROUPS if g < solver.dimension]
    differences = np.empty((n, len(groups)))
    bases = np.empty((2, n))
    for offset in range(0, n, 16):
        length = min(16, n - offset)
        sl = slice(offset, offset + length)
        A = rng.random((length, solver.dimension))
        B = rng.random((length, solver.dimension))
        bases[0, sl] = solver(A)
        bases[1, sl] = solver(B)
        for i, g in enumerate(groups):
            B[:, :g] = A[:, :g]
            differences[sl, i] = 0.5 * (bases[0, sl] - solver(B)) ** 2

    def closed_indices(keep):
        return 1 - differences[keep].mean(axis=0) / bases[:, keep].var(ddof=1)

    estimates = closed_indices(np.arange(n))
    deletions = np.array([closed_indices(np.delete(np.arange(n), slice(i, i + 16))) for i in range(0, n, 16)])
    standard_error = np.sqrt((len(deletions) - 1) * deletions.var(axis=0, ddof=0))
    return dict(
        sample_pairs=n, groups=groups, closed=estimates.tolist(), jackknife_se=standard_error.tolist(),
        elapsed=time.perf_counter() - start,
    )


def resonance_proxy(samples, W):
    gaps = W * (samples[:, 1:5] - samples[:, :1])
    return np.mean(4 / (4 + gaps**2), axis=1)


def control_variate(solver, mc, seed):
    start = time.perf_counter()
    rng = np.random.default_rng(seed)
    pilot_n = min(192, mc["n"] // 8)
    n = mc["n"] - pilot_n
    pilot = rng.random((pilot_n, solver.dimension))
    g = resonance_proxy(pilot, solver.W)
    y = solver(pilot)
    beta = float(np.cov(g, y, ddof=1)[0, 1] / g.var(ddof=1))
    w = arb(solver.W)
    mu = 4 / w * (w / 2).atan() - 4 / w**2 * (1 + (w / 2)**2).log()
    center = float(mu.mid())
    centering_error = upper(abs(mu - arb(center)))
    adjusted = np.empty(n)
    for begin in range(0, n, 32):
        length = min(32, n - begin)
        x = rng.random((length, solver.dimension))
        adjusted[begin:begin + length] = solver(x) - beta * (resonance_proxy(x, solver.W) - center)
    # A range extension of 1e-12 dominates the fp evaluation of the proxy and adjustment
    # at these W/beta values. See the report for the analytic range in exact arithmetic.
    proxy_error = 1e-12 * (1 + abs(beta)) + abs(beta) * centering_error
    width = 1 + abs(beta) + 2 * proxy_error
    half = min(hoeffding(n, DELTA / 2, width), bernstein(adjusted, DELTA / 2, width))
    elapsed = time.perf_counter() - start
    variance = adjusted.var(ddof=1) / n
    gain = mc["variance"] / mc["n"] / variance
    notes = f"delta={DELTA}; pilot={pilot_n}; n={n}; beta={beta:.6g}; variance_gain={gain:.6g}; H={mc['n']*solver.order}"
    row = add_row(solver, "dimer_control", float(adjusted.mean()), elapsed, notes, half + solver.bias() + proxy_error)
    return row, dict(beta=beta, gain=gain, variance=variance, mean=float(adjusted.mean()), elapsed=elapsed)


def stratified(solver, mc, seed):
    start = time.perf_counter()
    rng = np.random.default_rng(seed)
    w = arb(solver.W)
    q = (1 - 2 / w)**5 + arb(2) / 5 * ((1 - 1 / w)**5 - (1 - 2 / w)**5)
    p0 = float(q.mid())
    probability_error = upper(abs(q - arb(p0)))
    weights = np.array([p0, 1 - p0])
    strata = []
    for stratum, count in zip((False, True), (mc["n"] // 2, mc["n"] - mc["n"] // 2)):
        values = np.empty(count)
        pool = rng.random((4 * count, 5))
        mask = np.any(np.abs(pool[:, 1:] - pool[:, :1]) <= 1 / solver.W, axis=1)
        selected = pool[mask == stratum][:count]
        while len(selected) < count:
            more = rng.random((2 * (count - len(selected)), 5))
            mask = np.any(np.abs(more[:, 1:] - more[:, :1]) <= 1 / solver.W, axis=1)
            selected = np.vstack((selected, more[mask == stratum]))[:count]
        for offset in range(0, count, 32):
            block = slice(offset, offset + min(32, count - offset))
            x = rng.random((len(selected[block]), solver.dimension))
            x[:, :5] = selected[block]
            values[block] = solver(x)
        strata.append(values)
    mean = sum(w * values.mean() for w, values in zip(weights, strata))
    variance = sum(w**2 * values.var(ddof=1) / len(values) for w, values in zip(weights, strata))
    # Weighted Hoeffding, or union of the stratum-specific empirical Bernstein bounds.
    concentration = math.sqrt(math.log(4 / DELTA) / 2 * sum(
        w**2 / len(x) for w, x in zip(weights, strata)
    ))
    strat_bernstein = sum(w * bernstein(x, DELTA / 4) for w, x in zip(weights, strata))
    half = min(concentration, strat_bernstein)
    elapsed = time.perf_counter() - start
    gain = mc["variance"] / mc["n"] / variance
    notes = (
        f"delta={DELTA}; n_per_stratum={len(strata[0])}; p_res={weights[1]:.6g}; "
        f"variance_gain={gain:.6g}; H={mc['n']*solver.order}"
    )
    row = add_row(solver, "resonance_stratified", float(mean), elapsed, notes, half + solver.bias() + probability_error)
    return row, dict(
        p_res=float(weights[1]), gain=gain, variance=variance, mean=float(mean),
        conditional_mean=[float(x.mean()) for x in strata],
        conditional_variance=[float(x.var(ddof=1)) for x in strata], elapsed=elapsed,
    )


def coupled_level(solver, rng, outer, inner, n):
    """Sample each coupled pair on its own outer domain, with common site potentials."""
    outer_map = solver.positions(outer)
    active = outer_map >= 0
    outer_positions = outer_map[active]
    if inner is not None:
        inner_map = solver.positions(inner)[active]
        subset = inner_map >= 0
        inner_positions = inner_map[subset]
    values = np.empty(n)
    for begin in range(0, n, 32):
        length = min(32, n - begin)
        x = rng.random((length, len(outer_positions)))
        y = evaluate(x, outer_positions, solver.R, outer, solver.a, solver.W, solver.coefficients)
        if inner is not None:
            y -= evaluate(
                x[:, subset], inner_positions, solver.R, inner, solver.a, solver.W, solver.coefficients
            )
        values[begin:begin + length] = y
    return values


def mlmc(solver, mc, seed, allocation="sites"):
    start = time.perf_counter()
    rng = np.random.default_rng(seed)
    candidates = {
        8: [4, 8, 12], 16: [4, 8, 12, 20], 32: [3, 6, 12, 20, 32], 64: [4, 8, 16, 32, 48, 64]
    }
    levels = candidates[solver.t] + [solver.L]
    lower = [None] + levels[:-1]
    costs = np.array([
        solver.site_work(L) + (solver.site_work(l) if l is not None else 0)
        for L, l in zip(levels, lower)
    ])
    h_costs = np.array([solver.order] + [2 * solver.order] * (len(levels) - 1))
    widths = np.array([1.0] + [
        2 * min(1.0, solver.bias(L) + solver.bias(l)) for L, l in zip(levels[1:], levels)
    ])
    pilot_n = 32
    pilot = [coupled_level(solver, rng, L, l, pilot_n) for L, l in zip(levels, lower)]
    pilot_variances = np.array([x.var(ddof=1) for x in pilot])
    minimum = 32
    allocation_costs = costs if allocation == "sites" else h_costs
    finest_cost = solver.site_work() if allocation == "sites" else solver.order
    minimum_cost = (pilot_n + minimum) * allocation_costs.sum()
    budget = mc["n"] * finest_cost
    variance_proxy = np.maximum(pilot_variances, 1e-20)
    alloc = np.sqrt(variance_proxy / allocation_costs)
    counts = minimum + np.floor((budget - minimum_cost) * alloc / np.dot(alloc, allocation_costs)).astype(int)
    counts = np.minimum(counts, 25000)
    effective_sites = int(np.dot(counts + pilot_n, costs))
    effective_h = int(np.dot(counts + pilot_n, h_costs))
    values = [coupled_level(solver, rng, L, l, int(n)) for L, l, n in zip(levels, lower, counts)]
    corrections = [x.mean() for x in values]
    var = np.array([x.var(ddof=1) for x in values])
    variance = float(np.sum(var / counts))
    half = min(
        math.sqrt(math.log(4 / DELTA) / 2 * np.sum(widths**2 / counts)),
        sum(bernstein(x, DELTA / (2 * len(values)), width) for x, width in zip(values, widths)),
    )
    elapsed = time.perf_counter() - start
    gain_h = mc["variance"] * solver.order / (variance * effective_h)
    gain_sites = mc["variance"] * solver.site_work() / (variance * effective_sites)
    gain_time = (mc["variance"] / mc["n"]) * mc["seconds"] / (variance * elapsed)
    notes = (
        f"delta={DELTA}; L={levels}; n={counts.tolist()}; pilot={pilot_n}/level; "
        f"H={effective_h}; site_work={effective_sites}; gain_H={gain_h:.6g}; gain_sites={gain_sites:.6g}"
    )
    variant = "mlmc_radius" if allocation == "sites" else "mlmc_equal_H"
    row = add_row(solver, variant, float(sum(corrections)), elapsed, notes, half + solver.bias())
    return row, dict(
        levels=levels, count=counts.tolist(), variance=var.tolist(), pilot_variance=pilot_variances.tolist(),
        means=[float(v) for v in corrections], widths=widths.tolist(), total_variance=variance,
        site_work=effective_sites, h_work=effective_h, gain_h=gain_h, gain_sites=gain_sites,
        gain_time=gain_time, elapsed=elapsed, pilot_n=pilot_n,
    )


def symmetries(solver, seed):
    x = np.random.default_rng(seed).random((4, solver.dimension))
    base = solver(x)
    lookup = {coord: i for i, coord in enumerate(solver.coordinates)}
    rotated = [lookup[j, -i] for i, j in solver.coordinates]
    reflected = [lookup[-i, j] for i, j in solver.coordinates]
    return {
        label: float(np.max(np.abs(base - solver(points))))
        for label, points in [("negate", 1 - x), ("rotate90", x[:, rotated]), ("reflect", x[:, reflected])]
    }


def run_cell(cell_index, phase, sampler):
    W, R, t = CELLS[cell_index]
    print(f"W={W} R={R} t={t}", flush=True)
    solver = Solver(W, R, t)
    seed = 90701 + 100 * cell_index
    n = 256 if t <= 16 else 128
    checkpoint = Path(f"cell{cell_index}.qmc.json")
    output = Path(f"cell{cell_index}.json")
    if phase == "equal-H":
        saved = json.loads(output.read_text())
        rows, diagnostics = saved["rows"], saved["diagnostics"]
        row, diagnostics["mlmc_equal_H"] = mlmc(solver, diagnostics["mc"], seed + 601, "H")
        rows[:] = [old for old in rows if old["variant"] != row["variant"]] + [row]
        output.write_text(json.dumps(saved, indent=2) + "\n")
        return
    if phase == "remaining":
        saved = json.loads(checkpoint.read_text())
        rows, diagnostics = saved["rows"], saved["diagnostics"]
        mc = diagnostics["mc"]
    else:
        rows, rates, mc = qmc_comparison(solver, n, seed, sampler)
        diagnostics = {
            "W": W, "R": R, "t": t, "K": solver.order, "L": solver.L, "d": solver.dimension,
            "bias": solver.bias(), "numeric_bias": solver.numeric_bias, "tail": solver.tail,
            "qmc": rates, "mc": mc,
        }
        if phase == "qmc":
            if sampler not in (None, "mc"):
                saved = json.loads(checkpoint.read_text())
                existing = saved["diagnostics"]
                rows = [old for old in saved["rows"] if old["variant"] != sampler] + rows
                diagnostics["qmc"] = existing["qmc"] | rates
                diagnostics["mc"] = existing["mc"]
            checkpoint.write_text(json.dumps(dict(rows=rows, diagnostics=diagnostics), indent=2) + "\n")
            return
    for name, experiment in [("control", control_variate), ("mlmc", mlmc)]:
        row, diagnostics[name] = experiment(solver, mc, seed + len(rows) + 1)
        rows.append(row)
        print(f"  {name}: {diagnostics[name]['elapsed']:.2f}s", flush=True)
    if W >= 8:
        row, diagnostics["stratification"] = stratified(solver, mc, seed + 31)
        rows.append(row)
        print(f"  stratification: {diagnostics['stratification']['elapsed']:.2f}s", flush=True)
    diagnostics["groups"] = group_total_indices(solver, seed + 41)
    diagnostics["symmetry"] = symmetries(solver, seed + 51)
    row, diagnostics["mlmc_equal_H"] = mlmc(solver, mc, seed + 601, "H")
    rows.append(row)
    output.write_text(json.dumps(dict(rows=rows, diagnostics=diagnostics), indent=2) + "\n")
    if phase == "remaining":
        checkpoint.unlink()


def combine():
    rows = []
    for path in [*[Path(f"cell{i}.json") for i in range(len(CELLS))], Path("sparse.json")]:
        rows.extend(json.loads(path.read_text())["rows"])
    # Allow for quantisation of the ideal uniform inputs and rounding in the
    # reported endpoints. See the report for the grid-to-continuum coupling.
    for row in rows:
        if row["bound_type"] == "rigorous-probabilistic":
            row["lo"] = max(0.0, row["lo"] - 1e-11)
            row["hi"] = min(1.0, row["hi"] + 1e-11)
    with open("results.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cell", choices=[*(str(i) for i in range(len(CELLS))), "combine"])
    parser.add_argument("--phase", choices=["all", "qmc", "remaining", "equal-H"], default="all")
    parser.add_argument("--sampler", choices=["mc", "sobol", "shifted_lattice"])
    args = parser.parse_args()
    if args.cell == "combine":
        combine()
    else:
        run_cell(int(args.cell), args.phase, args.sampler)
