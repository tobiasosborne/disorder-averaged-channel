"""Generate benchmark-format results and populate the report from measured artifacts."""

import csv
import json
import re
from collections import defaultdict
from math import floor, log, sqrt
from pathlib import Path

from flint import arb, ctx

from contract import quadrature_unit
from experiment import full_lattice, load_catalog

BENCH = Path("../..")
METHODS = BENCH / "methods"
HEADER = ("method", "variant", "dist", "W", "R", "init", "t", "P_esc", "lo", "hi",
          "bound_type", "wall_s", "notes")
STAGES = ("short", "economy", "middle_a", "middle_b", "strong_a", "strong_b", "hybrid", "split")
STRENGTHS = (1, 2, 4, 8, 16)
FINE = 1e-3
CORE = (0.25, 0.5, 1, 2, 4, 8, 16, 32, 64)
WALL_BUDGET = 60


def read_json(name):
    return json.loads(Path(name).read_text())


def read_csv(path):
    with open(path, newline="") as stream:
        return list(csv.DictReader(stream))


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, row)) + " |"
                     for row in (headers, ("---",) * len(headers), *list(rows)))


def fmt(value, digits=3):
    return f"{value:.{digits}g}"


def radius(row):
    return max(abs(row["estimate"] - row["lo"]), abs(row["hi"] - row["estimate"]))


def variant(row):
    if row.get("shells"):
        return "gauss_shells_" + "_".join(f"{k}x{q}" for k, q in row["shells"])
    suffix = f'_strang{row["steps"]}' if row["steps"] else ""
    return f'gauss_q{row["q"]}_k{row["k"]}' + suffix


def input_rows():
    distinct = {}
    for stage in STAGES:
        for row in read_json(f"{stage}.json"):
            key = row["W"], row["R"], row["t"], variant(row)
            if key not in distinct or row["wall_s"] < distinct[key]["wall_s"]:
                distinct[key] = row
    return sorted(distinct.values(), key=lambda row: (row["W"], row["R"], row["t"], variant(row)))


def write_results(rows):
    with open("results.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        for row in rows:
            notes = (f'uncapped_radius<={fmt(row["uncapped"], 5)}; '
                     f'support<={fmt(row["tail"], 5)}; quadrature<={fmt(row["quad"], 5)}; '
                     f'numerical<={fmt(row["numerical"], 5)}; '
                     f'Trotter<={fmt(row["split"], 5)}; mass_side={row["mass_side"]}; '
                     f'batch_k={row["kmax"]}; assignments={row["assignments"]}')
            writer.writerow(("M27_influence_tn", variant(row), "uniform", row["W"], row["R"],
                             "A", row["t"], row["estimate"], row["lo"], row["hi"], "rigorous",
                             f'{row["wall_s"]:.6f}', notes.replace("<=", "~")))


def cell_key(row):
    return int(float(row["W"])), int(row["R"]), float(row["t"])


def select(groups, W, R, t):
    return min(groups[W, R, t], key=lambda row: (row["uncapped"], row["wall_s"]))


def lattice_tables(rows, reference):
    by_cell = defaultdict(list)
    for row in rows:
        if not row["steps"]:
            by_cell[cell_key(row)].append(row)
    certified = []
    for W, t in ((1, 0.25), (1, 0.5), (1, 1), (2, 1), (4, 0.5), (4, 1), (8, 0.5),
                 (16, 0.25), (16, 0.5), (16, 1)):
        for R in (0, 3):
            row = select(by_cell, W, R, t)
            ref = reference[W, R, t]
            label = (f'{row["k"]}/{row["q"]}' if not row.get("shells")
                     else " + ".join(f"{k}/{q}" for k, q in row["shells"]))
            certified.append((W, R, t, label, fmt(row["estimate"], 10),
                              fmt(float(ref["P_esc"]), 10), fmt(float(ref["stderr"])),
                              fmt(row["tail"]), fmt(row["quad"]), fmt(row["uncapped"]),
                              fmt(row["wall_s"])))
    front = table(("W", "R", "t", "K/q", "M27", "Reference mean", "Ref. SE", "Support",
                   "Gauss", "Error radius", "Wall s"), certified)
    stress = []
    for W, R, t, cutoff in (
        (1, 0, 2, 8), (1, 0, 2, None), (1, 3, 2, None), (4, 0, 2, None),
        (4, 3, 2, None), (16, 0, 1, None), (16, 3, 1, None), (16, 0, 2, None),
        (16, 3, 2, 7), (16, 3, 2, None), (1, 0, 4, None), (16, 0, 4, None),
    ):
        options = [row for row in by_cell[W, R, t]
                   if row["k"] == row["kmax"] and not row.get("shells")
                   and (cutoff is None or row["k"] == cutoff)]
        row = max(options, key=lambda row: (row["k"], row["q"]))
        supports = [r for r in by_cell[W, R, t] if r["k"] == row["k"] - 1
                    and r["q"] == row["q"] and r["kmax"] == row["kmax"]]
        q_variants = [r for r in by_cell[W, R, t] if r["k"] == row["k"] and r["q"] < row["q"]]
        drift_support = abs(row["estimate"] - supports[0]["estimate"])
        drift_q = (abs(row["estimate"] - max(q_variants, key=lambda r: r["q"])["estimate"])
                   if q_variants else None)
        ref = reference[W, R, t]
        stress.append((W, R, t, f'{row["k"]}/{row["q"]}', fmt(row["estimate"], 8),
                       fmt(abs(row["estimate"] - float(ref["P_esc"]))), fmt(drift_support),
                       "—" if drift_q is None else fmt(drift_q), fmt(row["uncapped"])))
    failure = table(("W", "R", "t", "K/q", "M27", "Abs. ref. gap", "Support drift", "Rank drift",
                     "Error radius"), stress)
    return front, failure


def comparison(rows):
    m09 = read_csv(METHODS / "M09_augmented_pc" / "results.csv")
    m15 = read_csv(METHODS / "M15_path_mc" / "results.csv")
    build = {(int(float(row["W"])), int(row["p"]), int(row["depth"])): float(row["build_s"])
             for row in read_csv(METHODS / "M09_augmented_pc" / "diagnostics.csv")
             if row["dist"] == "uniform"}
    for row, name in [(row, "M09") for row in m09] + [(row, "M15") for row in m15]:
        row["seconds"] = float(row["wall_s"])
        match = re.fullmatch(r"p(\d+)_d(\d+)", row["variant"])
        if name == "M09" and match:
            p, depth = map(int, match.groups())
            row["seconds"] += build.get((int(float(row["W"])), p, depth), 0.)
    catalog_time = read_json("catalog.json")["seconds"]
    own = [dict(row, seconds=row["wall_s"] + catalog_time, dist="uniform",
                P_esc=row["estimate"])
           for row in rows if not row["steps"]]
    pilot = read_csv(METHODS / "M15_path_mc" / "pilot.csv")

    def projected_path_endpoint(W, R):
        successes = []
        ell = log(4 / 0.01)
        for row in pilot:
            w, r, t = cell_key(row)
            if (w, r) != (W, R) or t not in CORE:
                continue
            wall = float(row["wall"])
            affordable = floor((WALL_BUDGET - wall) * int(row["n"]) / wall)
            if affordable <= 1:
                continue
            predicted_radius = (sqrt(2 * float(row["sd"])**2 * ell / affordable)
                                + 14 * float(row["envelope"]) * ell / (3 * (affordable - 1))
                                + float(row["allowance"]))
            if predicted_radius <= FINE:
                successes.append(t)
        return max(successes, default=0.)

    def meets(row, W, R, budget, accuracy):
        if row["dist"] != "uniform" or any(row[key] in ("", None)
                                          for key in ("P_esc", "lo", "hi")):
            return False
        if int(float(row["W"])) != W or int(row["R"]) != R or row["t"] == "inf":
            return False
        if float(row["t"]) not in CORE or row["seconds"] > budget:
            return False
        center, lower, upper = [float(row[key]) for key in ("P_esc", "lo", "hi")]
        return max(center - lower, upper - center) <= accuracy

    def endpoint(dataset, W, R, budget, accuracy=FINE):
        return max((float(row["t"]) for row in dataset if meets(row, W, R, budget, accuracy)),
                   default=0.)

    outputs = []
    for W in STRENGTHS:
        for R in (0, 3):
            results = [endpoint(data, W, R, WALL_BUDGET) for data in (own, m09, m15)]
            results.append(projected_path_endpoint(W, R))
            outputs.append((W, R, *(fmt(end) if end else "—" for end in results)))
    equal_cost = table(("W", "R", "M27 deterministic", "M09 deterministic",
                        "M15 pointwise", "M15 projected"), outputs)

    records = []
    for W in STRENGTHS:
        for R in (0, 3):
            subset = [row for row in rows if row["W"] == W and row["R"] == R and not row["steps"]]
            absolute = max((row["t"] for row in subset if radius(row) <= FINE), default=0.)
            width = max((row["t"] for row in subset if row["hi"] - row["lo"] <= FINE), default=0.)
            records.append((W, R, fmt(absolute) if absolute else "—", fmt(width) if width else "—"))
    frontier = table(("W", "R", "Last t with error ≤ 10⁻³", "Last t with width ≤ 10⁻³"), records)
    return equal_cost, frontier


def split_table(rows):
    baselines = {(r["W"], r["t"], r["q"], r["k"], r["R"]): r
                 for r in read_json("split.json") if r["steps"] == 0}
    output = []
    for row in rows:
        if row["steps"] not in (4, 16, 64) or row["k"] != row["kmax"] or row["R"] != 0:
            continue
        baseline = baselines[row["W"], row["t"], row["q"], row["k"], row["R"]]
        diff = abs(row["estimate"] - baseline["estimate"])
        output.append((row["W"], row["t"], row["steps"], fmt(diff),
                       fmt(row["split"]), fmt(row["uncapped"])))
    return table(("W", "t", "Strang steps", "Observed step error",
                  "Bound on splitting", "Total error radius"), output)


def spectral_report():
    rows = read_csv("spectrum.csv")
    groups = {(int(r["W"]), float(r["t"]), r["weights"]): r for r in rows}
    return table(("W", "t", "Exact cut rank", "Wt/(2π)", "Counter rank 10⁻³",
                  "Counter rank 10⁻⁶", "Counter entropy (nats)",
                  "Word rank 10⁻³", "Word entropy (nats)"),
                 ((W, t, c["exact_rank"], fmt(float(c["shannon"])), c["op_rank_1e-3"],
                   c["op_rank_1e-6"], fmt(float(c["entropy_nats"])),
                   w["op_rank_1e-3"], fmt(float(w["entropy_nats"])))
                  for W in (1, 4, 16) for t in (0.5, 2, 8, 32, 64)
                  for c, w in [(groups[W, t, "uniform counters"],
                                groups[W, t, "four occupation letters"])]))


def plot_spectrum():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    data = read_csv("spectrum.csv")
    figure, (rank, entropy) = plt.subplots(1, 2, figsize=(9.0, 3.8), layout="constrained")
    colors = ("#00689a", "#a85212", "#682978")
    for W, color in zip((1, 4, 16), colors):
        for weighting, style in (("uniform counters", "-"), ("four occupation letters", "--")):
            rows = [r for r in data if int(r["W"]) == W and r["weights"] == weighting]
            times = [float(r["t"]) for r in rows]
            rank.plot(times, [int(r["op_rank_1e-3"]) for r in rows],
                      style, color=color, marker=".", linewidth=1.6)
            entropy.plot(times, [float(r["entropy_nats"]) for r in rows],
                         style, color=color, marker=".", linewidth=1.6)
    for axis in (rank, entropy):
        axis.set_xscale("log", base=2)
        axis.set_xticks((0.25, 1, 4, 16, 64), labels=("0.25", "1", "4", "16", "64"))
        axis.set_xlabel("Time t")
        axis.grid(alpha=0.25)
    rank.set_yscale("log", base=2)
    rank.set_ylabel("Minimal rank at relative error 10⁻³")
    entropy.set_ylabel("Temporal entropy (nats)")
    handles = [Line2D([0], [0], color=c, lw=2, label=f"W = {w}")
               for w, c in zip((1, 4, 16), colors)]
    handles.extend(Line2D([0], [0], color="black", ls=style, label=label)
                   for style, label in (("-", "Uniform counters"), ("--", "Occupation words")))
    figure.legend(handles=handles, loc="outside lower center", ncols=5, frameon=False)
    figure.savefig("spectrum.png", dpi=180)
    plt.close(figure)


def complexity_report():
    data = read_json("catalog.json")
    counts = data["counts"]
    graph_counts = {k: len(v) for k, v in data["coefficients"].items()}
    output = ((k, *counts[str(k)], graph_counts[str(k)]) for k in (5, 6, 7, 8, 9, 10))
    return table(("K", "Rooted supports of size K", "Lattice symmetry classes of size K",
                  "Distinct marked graphs for cutoff K"), output)


def projections(rows):
    source = next(r for r in read_json("strong_b.json")
                  if r["W"] == 16 and r["t"] == 2 and r["q"] == 3 and r["k"] == 8
                  and r["R"] == 0)
    _, mass, _ = full_lattice(2, 0)
    q = next(rank for rank in range(1, 100)
             if 2 * quadrature_unit(16, 2, rank) * (mass - 1) < arb("0.0005"))
    seconds = source["time_top_layer"] * (q / source["q"])**source["k"]
    own_hybrid = next(r for r in rows if r.get("shells") and r["W"] == 16 and r["R"] == 0)
    own_single = next(r for r in rows if r["W"] == 16 and r["R"] == 0 and r["t"] == 0.5
                      and r["q"] == 6 and r["k"] == 6 and not r.get("shells"))
    catalogue = load_catalog()
    graphs = set().union(*(catalogue[k] for k in range(6, 9)))
    uniform_assignments = sum((6**len(graph[0]) + 1)//2 for graph in graphs)
    return dict(
        Q_PROJECTED=q, PROJ_COST_YEARS=fmt(seconds / (365.25*24*3600), 2),
        PROJ_CELL_SEC=fmt(source["time_top_layer"]), PROJ_GRAPH_ASSIGN=source["assignments"],
        STRONG_SINGLE_RAD=fmt(own_single["uncapped"]),
        STRONG_HYBRID_RAD=fmt(own_hybrid["uncapped"]), STRONG_HYBRID_WALL=fmt(own_hybrid["wall_s"]),
        STRONG_HYBRID_ASSIGN=fmt(own_hybrid["assignments"]),
        STRONG_UNIFORM_ASSIGN=fmt(uniform_assignments),
    )


def main():
    ctx.prec = 100
    rows = input_rows()
    write_results(rows)
    plot_spectrum()
    reference = {cell_key(row): row for row in read_csv(BENCH / "reference" / "reference.csv")
                 if row["t"] != "inf"}
    lattice, failure = lattice_tables(rows, reference)
    equal_cost, frontier = comparison(rows)
    validation = read_json("validation.json")
    free0 = next(r for r in validation["clean"] if r["k"] == 9 and r["R"] == 0)
    free3 = next(r for r in validation["clean"] if r["k"] == 9 and r["R"] == 3)
    tokens = dict(
        LATTICE=lattice, FAILURE=failure, EQUAL_COST=equal_cost, FRONTIER=frontier,
        SPECTRUM=spectral_report(), SPLIT=split_table(rows), COMPLEXITY=complexity_report(),
        COUNTER_DIFF=fmt(validation["counter_discrepancy"]),
        DIMER_DIFF=fmt(validation["continuum_discrepancy"]),
        FREE0_DIFF=fmt(free0["difference"]), FREE3_DIFF=fmt(free3["difference"]),
        CATALOG_WALL=fmt(read_json("catalog.json")["seconds"]), WALL_BUDGET=WALL_BUDGET,
        CSV_ROWS=len(rows), **projections(rows),
    )
    report = Path("REPORT.template.md").read_text()
    for label, value in tokens.items():
        report = report.replace(f"@@{label}@@", str(value))
    if "@@" in report:
        raise ValueError("unfilled report placeholder")
    Path("REPORT.md").write_text(report)


if __name__ == "__main__":
    main()
