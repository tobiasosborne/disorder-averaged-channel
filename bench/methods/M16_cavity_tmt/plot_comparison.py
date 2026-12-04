"""Plot the return probabilities on a log scale to resolve late-time differences."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def read_rows(path):
    with open(path, newline="") as file:
        return list(csv.DictReader(file))


def at_W(rows, W):
    return [row for row in rows if float(row["W"]) == W and float(row["t"]) >= .25]


if __name__ == "__main__":
    diagnostics = Path("diagnostics")
    references = []
    for path in sorted(diagnostics.glob("square_*.csv")):
        if path.name != "square_plateau.csv":
            references.extend(read_rows(path))
    model = read_rows("results.csv")
    figure, axes = plt.subplots(1, 3, figsize=(11, 3.35), sharex=True, sharey=True,
                                layout="constrained")
    styles = [
        ("tree_base", "Bethe lattice", "tab:blue", "-"),
        ("cactus_base", "Square cactus", "tab:orange", "-"),
        ("tmt_typical_normalized_strong", "Normalized TMT proxy", "0.5", "--"),
    ]
    for W, ax in zip([4, 8, 16], axes):
        square = sorted(at_W(references, W), key=lambda row: float(row["t"]))
        times = [float(row["t"]) for row in square]
        returns = [1 - float(row["P_esc"]) for row in square]
        errors = [min(float(row["iid_se"]), ret * .95) for row, ret in zip(square, returns)]
        ax.errorbar(times, returns, errors, color="black", marker="o", markersize=3,
                    linewidth=1.1, label="Square reference")
        for variant, label, color, linestyle in styles:
            rows = [row for row in at_W(model, W) if row["variant"] == variant]
            ax.plot([float(row["t"]) for row in rows], [1-float(row["P_esc"]) for row in rows],
                    color=color, linestyle=linestyle, marker=".", linewidth=1, label=label)
        ax.set(xscale="log", yscale="log", title=f"W = {W}", xlabel="Time")
        ax.set_ylim(1e-10, 1)
        ax.grid(alpha=.22)
    axes[0].set_ylabel("Return probability")
    axes[-1].legend(loc="lower left", fontsize=7)
    figure.savefig("comparison.png", dpi=180)
