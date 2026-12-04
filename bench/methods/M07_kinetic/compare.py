"""Assemble the benchmark deliverables and optional diagnostic figure."""

import argparse
import csv
from math import hypot, sqrt
from pathlib import Path
from statistics import median

from kinetic import DISORDERS, HEADER, MODEL_NAMES, SCALE_DISORDERS, write_csv


def read_csv(path):
    with open(path, newline="") as file:
        return list(csv.DictReader(file))


def cell(row):
    return float(row["W"]), int(row["R"]), float(row["t"])


def inspect(comparison):
    grid = [row for row in comparison if row["family"] == "grid"]
    for w in DISORDERS:
        print(f"W={w}")
        for radius in (0, 3, 10):
            rows = [r for r in grid if float(r["W"]) == w and int(r["R"]) == radius
                    and float(r["t"]) <= 64.0]
            late = [r for r in rows if float(r["t"]) >= 8.0]
            print(f"  R={radius}: max all / max t>=8 / median all absolute errors "
                  + " ".join(
                    f"{variant}=" + "/".join(f"{stat:.5g}" for stat in (
                        max(abs(r[f"{variant}_error"]) for r in rows),
                        max(abs(r[f"{variant}_error"]) for r in late),
                        median(abs(r[f"{variant}_error"]) for r in rows)))
                    for variant in ("boltz_cell", "diffusion_cell", "ballistic_cell")
                ))
    print("Selected core cells: W R t quantum stderr Boltzmann diffusion ballistic")
    selected = ((1, 0, .25), (1, 3, 2), (1, 10, 4), (1, 10, 8), (1, 10, 16),
                (2, 10, 8), (2, 10, 16), (4, 10, 8), (4, 10, 16), (4, 10, 32),
                (4, 10, 64), (8, 3, 32), (8, 10, 16), (8, 10, 32), (8, 10, 64),
                (16, 0, 64), (16, 3, 16), (16, 3, 32), (16, 3, 64), (16, 10, 64),
                (16, 3, 128), (16, 3, 256), (16, 10, 128), (16, 10, 256))
    by_cell = {cell(r): r for r in grid}
    for key in selected:
        if key not in by_cell:
            continue
        r = by_cell[key]
        print(*key, r["P_quantum"], r["stderr"], *(r[x] for x in
              ("boltz_cell", "diffusion_cell", "ballistic_cell")))
    print("Matched cells: W R t T W^2R quantum weighted_quantum weighted_stderr "
          "Boltzmann_cell Boltzmann_literal cell_error weighted_literal_error")
    for r in comparison:
        if r["family"] == "matched":
            w, radius, t = cell(r)
            print(w, radius, t, w*w*t/12, w*w*radius, r["P_quantum"], r["P_weighted_quantum"],
                  r["stderr_weighted"], r["boltz_cell"], r["boltz_literal"],
                  r["boltz_cell_error"], r["boltz_literal_error"])
    separate = [r for r in grid if r["P_independent_quantum"] != ""]
    print(f"Independent quantum results overlap the main reference in {len(separate)} cells. "
          f"Worst absolute separate-ensemble difference "
          f"{max(abs(float(r['P_quantum'])-float(r['P_independent_quantum'])) for r in separate):.6g}.")
    print("Extended models for W=8,16 R=3,10")
    for r in read_csv("models_grid.csv"):
        if (float(r["W"]) >= 8 and int(r["R"]) > 0 and r["t"] in ("128", "256")
                and r["variant"] in ["boltz_cell", "diffusion_cell"]):
            print(*(r[key] for key in ("W", "R", "t", "variant", "P_esc")))


def figure(comparison):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import NullLocator

    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.6), layout="constrained")
    grid = {cell(r): r for r in comparison if r["family"] == "grid"}
    times = (2, 4, 8, 16, 32, 64)
    for w, color in ((1, "#3b76af"), (4, "#cc7517"), (8, "#963466")):
        series = [grid[(w, 10, t)] for t in times]
        axes[0].plot(times, [float(r["P_quantum"]) for r in series], marker="o",
                     color=color, label=f"Quantum, W={w}")
        axes[0].plot(times, [float(r["boltz_cell"]) for r in series], linestyle="--",
                     color=color)
    axes[0].plot([], [], linestyle="--", color="#3b3b3b", label="Boltzmann")
    axes[0].set(xscale="log", xlabel="Time", ylabel="Escape probability", title="Box radius 10",
                xticks=times, xticklabels=times)
    axes[0].legend(frameon=False, fontsize=8)

    matched = [r for r in comparison if r["family"] == "matched"]
    for target_t, target_x, color in ((1, 16, "#3b76af"), (1, 32, "#50986e"),
                                      (1.5, 16, "#cc7517"), (1.5, 32, "#963466")):
        rows = [r for r in matched if float(r["W"])**2 * float(r["t"]) / 12 == target_t
                and float(r["W"])**2 * int(r["R"]) == target_x]
        w = [float(r["W"]) for r in rows]
        errors = [r["boltz_literal_error"] for r in rows]
        probabilities = [float(r["boltz_literal"]) for r in rows]
        stderr = [hypot(float(r["stderr_weighted"]), sqrt(p * (1.0 - p) / 2**20))
                  for r, p in zip(rows, probabilities)]
        axes[1].errorbar(w, errors, yerr=stderr, marker="o", color=color, capsize=2,
                         label=f"T={target_t:g}, X={target_x}")
    axes[1].axhline(0, color="#666666", lw=1)
    axes[1].set(xscale="log", xlabel="Disorder width W", ylabel="Boltzmann − quantum",
                title="Matched kinetic boxes", xticks=(.5, 1, 2, 4),
                xticklabels=("0.5", "1", "2", "4"))
    axes[1].legend(frameon=False, fontsize=8)
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.xaxis.set_minor_locator(NullLocator())
        ax.grid(axis="y", alpha=0.25)
    fig.savefig("benchmark.png", dpi=180)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    model_rows = []
    comparison = []
    shared_path = Path(__file__).resolve().parents[2] / "reference" / "reference.csv"
    shared = {cell(row): row for row in read_csv(shared_path)
              if row["dist"] == "uniform" and row["init"] == "A"}
    for family, disorders, variants in (
        ("grid", DISORDERS, MODEL_NAMES),
        ("matched", SCALE_DISORDERS, MODEL_NAMES[:2]),
    ):
        models = read_csv(f"models_{'grid' if family == 'grid' else 'scaling'}.csv")
        model_rows.extend(models)
        models_by_cell = {(row["variant"], *cell(row)): row["P_esc"]
                          for row in models if row["t"] != "inf"}
        independent = {}
        for w in disorders:
            path = Path(f"quantum_{family}_{w:g}.csv")
            if path.exists():
                independent.update({cell(row): row for row in read_csv(path)})
        if family == "grid":
            keys = sorted(key for key in shared if ("boltz_cell", *key) in models_by_cell)
        else:
            keys = sorted(independent)
        for key in keys:
            separately_computed = independent.get(key, {})
            if family == "grid":
                source = shared[key]
                ref = {"family": "grid", "W": key[0], "R": key[1], "t": key[2],
                       "P_quantum": source["P_esc"], "stderr": source["stderr"],
                       "N": source["n_samples"], "ref_lo": source["lo"], "ref_hi": source["hi"],
                       "ref_bound_type": source["bound_type"], "ref_source": source["variant"],
                       "P_independent_quantum": separately_computed.get("P_quantum", ""),
                       "stderr_independent": separately_computed.get("stderr", "")}
            else:
                ref = dict(separately_computed, ref_source="independent_chebyshev")
            for variant in variants:
                value = models_by_cell[(variant, *key)]
                target = ("P_weighted_quantum" if family == "matched"
                          and variant == "boltz_literal" else "P_quantum")
                ref[variant] = value
                ref[f"{variant}_error"] = float(value) - float(ref[target])
            comparison.append(ref)
    assert len({(row["variant"], *cell(row)) for row in model_rows}) == len(model_rows)
    assert sum(r["family"] == "matched" for r in comparison) == 16
    assert sum(r["family"] == "grid" and float(r["t"]) <= 64 for r in comparison) == 135
    assert len(model_rows) == 752
    rows = ([row[name] for name in HEADER] for row in model_rows)
    write_csv("results.csv", HEADER, rows)
    fields = list(dict.fromkeys(key for row in comparison for key in row))
    write_csv("comparison.csv", fields,
              ([row.get(field, "") for field in fields] for row in comparison))
    inspect(comparison)
    if args.plot:
        figure(comparison)


if __name__ == "__main__":
    main()
