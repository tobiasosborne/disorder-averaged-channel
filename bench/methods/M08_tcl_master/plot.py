"""Reproduce the two comparison panels in the report."""
from __future__ import annotations

import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

from assemble import references
from lattice import VARIANTS


def main():
    with open("results.csv") as f:
        rows = list(csv.DictReader(f))
    ref = references()
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.6), layout="constrained")
    colors = ("#006b85", "#7755a6", "#bc4523")
    for ax, (W, R) in zip(axes, ((4, 3), (16, 0))):
        for variant, color in zip(VARIANTS, colors):
            data = [(float(row["t"]), float(row["P_esc"])) for row in rows
                    if row["variant"] == variant and float(row["W"]) == W and int(row["R"]) == R]
            t, p = zip(*sorted(data))
            ax.plot(t, p, color=color, marker="o", markersize=4, label=variant)
        sample = [(t, avg, se) for (w, r, t), (avg, se, _) in ref.items() if (w, r) == (W, R)]
        t, mean, se = zip(*sorted(sample))
        ax.errorbar(t, mean, yerr=[2*stderr for stderr in se], fmt="x", color="#222222",
                    capsize=2, label="Chebyshev MC (±2 SE)")
        ax.axhline(0, color="0.7", linewidth=0.8, zorder=-1)
        ax.set(xscale="log", xlabel="Time", ylabel="Escape probability", title=f"W = {W}, R = {R}")
        ax.set_xticks(t, labels=[f"{x:g}" for x in t])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.grid(axis="y", alpha=0.2)
    axes[0].legend(frameon=False, loc="best", fontsize=8)
    axes[1].set_yscale("symlog", linthresh=1)
    axes[1].set_ylim(1.4*axes[1].dataLim.ymin, 1.1)
    axes[1].set_ylabel("Escape probability (symmetric log)")
    fig.savefig("comparison.png", dpi=180)


if __name__ == "__main__":
    main()
