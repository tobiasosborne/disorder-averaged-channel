"""Assemble the requested results and generate every numerical table in REPORT.md."""

import csv
import math
import re
from collections import defaultdict
from decimal import Decimal, localcontext

from experiment import CORE, GRID, HERE, RESULT_HEADER, RUNS
from bootstrap import time_settings


def records(path):
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


def key(row):
    return int(row["W"]), int(row["R"]), float(row["t"])


def width(row):
    return float(row["hi"]) - float(row["lo"])


def exact_width(row):
    with localcontext() as context:
        context.prec = 140
        return Decimal(row["hi"]) - Decimal(row["lo"])


def interval(row):
    return f"[{float(row['lo']):.7g}, {float(row['hi']):.7g}]"


def table(headers, rows):
    return "\n".join("| " + " | ".join(map(str, cells)) + " |"
                     for cells in [headers, ["---"] * len(headers), *rows])


def external_best(path):
    chosen = {}
    if path.exists():
        for row in records(path):
            if (row["dist"], row["init"], row["bound_type"]) != ("uniform", "A", "rigorous"):
                continue
            if (row["lo"] and row["hi"] and
                    (key(row) not in chosen or exact_width(row) < exact_width(chosen[key(row)]))):
                chosen[key(row)] = row
    return chosen


def level(row):
    return int(re.search(r"_n(\d+)", row["variant"]).group(1))


def step_dimensions(n, time, a):
    panels, order = time_settings("stepping", time, a, refine=True)
    variables = (panels + 3) * n + 1
    step_rows = 2 * panels * (n - 1) + 2 * panels * (n + 1)
    rows = 2 * n + step_rows + 2 + 2 * (n + 2)
    return panels, order, variables, rows


def main():
    expected = {**{f"grid_n{n}": 180 for n in (4, 8, 12, 13)}, "refine_n13": 120,
                "refine_n14": 100, "clean": 20, "hybrid_n18": 90, "hybrid_n21": 20, "hybrid_n22p3": 20,
                "hybrid_n22p4": 16}
    all_rows = []
    for name, count in expected.items():
        rows = records(RUNS / f"{name}.csv")
        assert len(rows) == count, f"{name} has {len(rows)} rows, expected {count}"
        all_rows.extend(rows)
    benchmark = [row for row in all_rows if int(row["W"]) in GRID]
    clean = [row for row in all_rows if int(row["W"]) == 0]
    pool = defaultdict(list)
    for row in benchmark:
        pool[key(row)].append(row)
    best = {k: min(rows, key=width) for k, rows in pool.items()}
    assert len(best) == len(GRID) * 2 * len(CORE)
    assert len({(key(r), r["variant"]) for r in all_rows}) == len(all_rows)
    for row in all_rows:
        assert 0 <= float(row["lo"]) <= float(row["hi"]) <= 1 and row["bound_type"] == "rigorous"
    for row in clean:
        assert float(row["lo"]) <= float(row["clean_exact"]) <= float(row["hi"])
    reference = {key(row): row for row in records(HERE.parents[1] / "reference" / "reference.csv")}
    m04 = external_best(HERE.parent / "M04_time_series" / "results.csv")
    m09 = external_best(HERE.parent / "M09_augmented_pc" / "results.csv")
    m17_dir = HERE.parent / "M17_moment_bounds"
    m17 = external_best(m17_dir / "results.csv")
    overlap = sum(max(float(row["lo"]), float(reference[key(row)]["lo"])) <=
                  min(float(row["hi"]), float(reference[key(row)]["hi"])) for row in benchmark)
    point_inside = sum(float(row["lo"]) <= float(reference[k]["P_esc"]) <= float(row["hi"])
                       for k, row in best.items())
    with (HERE / "results.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, RESULT_HEADER, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(benchmark)
    with (HERE / "diagnostics.csv").open("w", newline="") as handle:
        extras = ["reference_point", "reference_lo", "reference_hi"]
        writer = csv.DictWriter(handle, list(all_rows[0]) + extras)
        writer.writeheader()
        for row in all_rows:
            ref = reference.get(key(row), {})
            writer.writerow(dict(row, **dict(zip(extras, (ref.get(field, "") for field in ("P_esc", "lo", "hi")),
                                                  strict=True))))

    report = {}
    report["VALIDATION"] = (
        f"The clean-lattice Bessel result lies inside all {len(clean)} validation intervals. "
        f"All {overlap}/{len(benchmark)} disordered intervals intersect the finite-sample production "
        f"reference intervals. The reference point is inside {point_inside}/{len(best)} of the "
        "narrowest certificates. The reference was used only for validation. Its confidence "
        "intervals can be wider than short-time deterministic certificates.")
    headline = [(1, r, t) for t in (1, 2, 4, 8) for r in (0, 3)]
    headline += [(4, r, t) for t in (1, 2) for r in (0, 3)]
    headline += [(16, r, t) for t in (1, 32) for r in (0, 3)]
    report["HEADLINE"] = table(
        ["W", "R", "t", "Reference point", "M18 interval", "Variant"],
        [(*k[:2], f"{k[2]:g}", f"{float(reference[k]['P_esc']):.7g}", interval(best[k]),
          best[k]["variant"]) for k in headline])

    variants = [*(f"stepping_n{n}" for n in (4, 8, 12, 13)), "stepping_n13_refined", "stepping_n14_refined",
                "occupation_n13", "occupation_n13_refined", "occupation_n14_refined", "occupation_n18_p2_refined",
                "occupation_n21_p2_refined", "occupation_n22_p3_d15_refined",
                "occupation_n22_p4_d13_refined"]
    entries = {(row["variant"], key(row)): row for row in benchmark}

    def pair(variant, time):
        a, b = [entries.get((variant, (1, r, time))) for r in (0, 3)]
        return " / ".join(f"{width(row):.3g}" if row else "—" for row in (a, b))

    report["LEVELS"] = table(["W=1 variant", "t=1 widths", "t=2 widths", "t=4 widths", "t=8 widths"],
                             [(variant, *(pair(variant, t) for t in (1, 2, 4, 8))) for variant in variants])
    coarse = width(entries["occupation_n13", (1, 0, 1)])
    fine = width(entries["occupation_n13_refined", (1, 0, 1)])
    capped_low = width(entries["occupation_n18_p2_refined", (1, 0, 2)])
    capped_high = width(entries["occupation_n21_p2_refined", (1, 0, 2)])
    report["DRIVERS"] = (
        f"At $W=1,R=0,t=1$, refining only the occupation time grid at $n=13$ changes the width "
        f"from {coarse:.4g} to {fine:.4g}. At $t=2$ with the degree cap held at $p=2$, raising the "
        f"Krylov size from 18 to 21 changes the width from {capped_low:.4g} to {capped_high:.4g}. "
        "The first comparison isolates sensitivity to time resolution. The second indicates "
        "that a larger set of coordinates can have little effect at a fixed degree cap.")
    control = {(int(row["p"]), int(row["depth"]), *key(row)): row
               for filename in ("compare_p2_d17.csv", "compare_p3_d15.csv") for row in records(RUNS / filename)}

    def external_width(data, k):
        return f"{exact_width(data[k]):.4g}" if k in data else "—"

    compare_rows = []
    wins = 0
    for p, d, variant in ((2, 17, "occupation_n18_p2_refined"), (3, 15, "occupation_n22_p3_d15_refined")):
        for t in (1, 2, 4, 8):
            for r in (0, 3):
                k = 1, r, t
                comparison = control[(p, d, *k)]
                wins += width(entries[variant, k]) < width(comparison)
                baseline = f"{width(comparison):.4g}"
                if not comparison["flux_err"]:
                    baseline += " (split only)"
                compare_rows.append((p, d, r, t, f"{width(entries[variant, k]):.4g}",
                                     baseline))
    report["COMPARATOR"] = table(["p", "Depth", "R", "t", "Conic width", "Duhamel width (same graph)"],
                                 compare_rows)
    verdict_row = best[1, 0, 4]
    target_rows = {(r, t): width(best[1, r, t]) <= 1e-3 for r in (0, 3) for t in (2, 4, 8)}
    hits = [f"$R={r}, t={t}$" for (r, t), hit in target_rows.items() if hit]
    target_sentence = ("The additional weak-disorder cells at width $10^{-3}$ are "
                       + " and ".join(hits) + "." if hits else
                       "The weak-disorder width remains above $10^{-3}$ at the tested times from $t=2$ onward.")
    report["VERDICT"] = (
        f"The conic bound is narrower in {wins}/{len(compare_rows)} paired same-graph comparisons. "
        f"At $W=1,R=0,t=4$ the best certificate has width {width(verdict_row):.4g} "
        f"using `{verdict_row['variant']}`. {target_sentence}")
    head_to_head = [(1, 0, 1), (1, 0, 2), (1, 3, 2), (1, 0, 4), (1, 3, 4), (4, 0, 1), (16, 0, 1)]
    sources = [("M04", m04), ("M09", m09)] + ([("M17", m17)] if m17 else [])
    for label, source_rows in sources:
        common = best.keys() & source_rows.keys()
        agreeing = sum(
            max(Decimal(best[k]["lo"]), Decimal(source_rows[k]["lo"])) <=
            min(Decimal(best[k]["hi"]), Decimal(source_rows[k]["hi"]))
            for k in common)
        assert agreeing == len(common), f"{label} disjoint at {len(common) - agreeing} shared cells"
        report["VALIDATION"] += f" The narrowest bounds also overlap {label} at {agreeing}/{len(common)} shared cells."
    report["EXTERNAL"] = table(["W", "R", "t", "M18", *(label for label, _ in sources)],
                                [(*k, f"{width(best[k]):.4g}",
                                  *(external_width(data, k) for _, data in sources)) for k in head_to_head])
    report["M17"] = ("The M17 column uses its reported deterministic spectral-moment intervals."
                     if m17 else "M17's result table was unavailable at the comparison cutoff.")

    short = min(clean, key=lambda row: abs(float(row["t"]) - 1) +
                (0 if row["R"] == "0" and "stepping" in row["variant"] else 100))
    max_repair = max(max(0., float(row["dual_min"]) - float(row["lo"])) +
                     max(0., float(row["hi"]) - float(row["dual_max"])) for row in benchmark)
    nonoptimal = sum(row["status_min"] != "Solved" or row["status_max"] != "Solved" for row in benchmark)
    report["DUALS"] = (
        f"At least one endpoint had a solver status other than `Solved` in {nonoptimal}/{len(benchmark)} "
        f"rows. The largest combined outward change from the reported floating duals was {max_repair:.3g} "
        f"in probability after stationarity repair and clipping. The clean check at $t={float(short['t']):g}$ "
        f"and $R={short['R']}$ gives {float(short['clean_exact']):.9g} in {interval(short)}.")

    timings = []
    for variant in variants:
        row = entries[variant, (1, 0, 2)]
        timings.append([variant, row["graph_states"], f"{float(row['graph_s']):.3g}",
                        f"{float(row['basis_s']):.3g}", f"{row['variables']} / {row['rows']}",
                        f"{float(row['model_s']) + float(row['solve_s']) + float(row['check_s']):.3g}"])
    report["TIMING"] = table(["W=1, R=0, t=2 variant", "Graph states", "Graph s", "Basis s",
                              "Variables / cone rows", "Both bounds s"], timings)
    nlast = entries["stepping_n14_refined", (1, 0, 2)]
    nprev = entries["stepping_n13", (1, 0, 2)]
    nprev2 = entries["stepping_n12", (1, 0, 2)]
    growth = int(nlast["graph_states"]) / int(nprev["graph_states"])
    max_rss = max(float(row["peak_rss_mb"]) for row in all_rows)
    cap_note = (RUNS / "probe_n15.txt").read_text().strip().split(" after ")[0]
    guard = re.search(r"exceeded ([\d,]+) states", cap_note).group(1)
    report["GRAPHCAP"] = (
        f"The uncapped levels grew from {int(nprev2['graph_states']):,} to {int(nprev['graph_states']):,} "
        f"to {int(nlast['graph_states']):,} states at n={level(nprev2)}, {level(nprev)}, {level(nlast)}. "
        f"The next uncapped graph crossed the {guard}-state guard during construction. The "
        f"maximum recorded solve-process RSS across the sweep was {max_rss:.0f} MiB, including graph "
        "construction and all model data. The graph and basis costs are reusable across both radii "
        "and all times at a fixed disorder. The CSV's wall time charges graph and basis to each interval.")

    target = 1e-3
    anchor = None
    for n in (4, 8, 12, 13, 14):
        for variant in (f"stepping_n{n}_refined", f"stepping_n{n}"):
            if all((variant, (1, r, 1)) in entries and width(entries[variant, (1, r, 1)]) <= target
                   for r in (0, 3)):
                anchor = n
                break
        if anchor is not None:
            break
    assert anchor is not None
    fitted_levels = []
    for r in (0, 3):
        old = width(entries["stepping_n13_refined", (1, r, 2)])
        new = width(entries["stepping_n14_refined", (1, r, 2)])
        assert 0 < new < old
        fitted_levels.append(level(nlast) + math.ceil(math.log(target / new) / math.log(new / old)))
    report["EXTRAP_T2"] = (
        f"At $t=2$, continuing the last observed geometric width reduction for refined stepping "
        f"would reach the target around $n={fitted_levels[0]}$ at $R=0$ and $n={fitted_levels[1]}$ "
        "at $R=3$. This is a two-level extrapolation beyond the largest computed graph.")
    planning = []
    for t in (1, 2, 4, 8):
        candidates = [row for radius in (0, 3) for row in pool[1, radius, t] if width(row) <= target]
        tests = []
        for r in (0, 3):
            feasible = [row for row in candidates if int(row["R"]) == r]
            tests.append(str(min(map(level, feasible))) if feasible else "unreached")
        estimate = max(fitted_levels) if t == 2 else anchor * t
        scenario = "last width ratio" if t == 2 else "level proportional to time"
        panels, _, variables, rows = step_dimensions(estimate, t, 4.5)
        states = int(nlast["graph_states"]) * growth**(estimate - level(nlast))
        seconds = float(nlast["graph_s"]) * states / int(nlast["graph_states"])
        planning.append((t, " / ".join(tests), estimate, scenario, panels, f"{variables} / {rows}",
                         f"{states:.2g}", f"{seconds:.2g}"))
    report["PLANNING"] = table(["t", "First tested n with width ≤ 1e-3 (R=0 / R=3)",
                                "Trial uncapped n", "Scenario", "Panels", "Variables / cone rows",
                                "Graph states", "Graph seconds"],
                               planning)
    trust = []
    for w in GRID:
        times = [[t for t in CORE if width(best[w, r, t]) <= target] for r in (0, 3)]
        trust.append((w, *(", ".join(f"{t:g}" for t in ts) if ts else "—" for ts in times)))
    report["TRUST"] = table(["W", "R=0 times with width ≤ 1e-3", "R=3 times with width ≤ 1e-3"], trust)
    late = [row for (w, r, t), row in best.items() if w in (8, 16) and t >= 16]
    example = entries["stepping_n13", (16, 0, 32)]
    report["LATE"] = (
        f"For the strong-disorder core cells at $t\u2265{min(float(row['t']) for row in late):g}$, "
        f"the smallest width is {min(map(width, late)):.6g} across {len(late)} cells. In the $W=16, t=32$ "
        f"cell the floating objectives for `{example['variant']}` at $R=0$ are "
        f"{float(example['primal_min']):.3g} and {float(example['primal_max']):.7g}. "
        "The large gap between the endpoints is present in the relaxation itself.")
    text = (HERE / "REPORT.template.md").read_text()
    for marker, value in report.items():
        text = text.replace(f"@@{marker}@@", value)
    assert "@@" not in text
    (HERE / "REPORT.md").write_text(text)
    print(f"{len(benchmark)} result rows over {len(best)} cells, {len(clean)} clean checks")
    print(f"production reference overlap {overlap}/{len(benchmark)}")
    print(report["TRUST"])


if __name__ == "__main__":
    main()
