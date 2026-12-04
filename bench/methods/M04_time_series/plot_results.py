"""Draw the certified return windows and the strong-disorder hop coefficients."""

import csv
import os
from math import factorial, pi
from pathlib import Path
from tempfile import TemporaryDirectory


def read_rows(filename):
    with open(filename, newline="") as handle:
        return list(csv.DictReader(handle))


def plot(plt):
    figure, (windows, scaling) = plt.subplots(1, 2, figsize=(10.5, 4), layout="constrained")
    colors = ("#0072b2", "#e69f00", "#009e73", "#cc79a7")
    certified = [row for row in read_rows("windows.csv")
                 if row["R"] == "0" and row["width_target"] == "1/1000000"]
    for prefix, label, color in zip(("taylor_N", "hopping_H", "moment_chebyshev_N"),
                                    ("Taylor", "Hopping", "Moment Chebyshev"), colors[:3], strict=True):
        order = max(int(row["variant"][len(prefix):]) for row in certified if row["variant"].startswith(prefix))
        data = [row for row in certified if row["variant"] == f"{prefix}{order}"]
        windows.plot([int(row["W"]) for row in data], [float(row["t_star_lower"]) for row in data],
                     marker="o", color=color, label=f"{label}, order {order}")
    windows.set(xscale="log", xlabel="Disorder W", ylabel="Certified time at width $10^{-6}$",
                title="Escape probability, R = 0")
    windows.set_xticks([1, 2, 4, 8, 16], ["1", "2", "4", "8", "16"])
    windows.legend(frameon=False)

    strong = read_rows("strong_disorder.csv")
    for hops, color in zip((2, 4, 6, 8), colors, strict=True):
        data = [row for row in strong if row["t"] == "0.25" and int(row["hop_order"]) == hops
                and int(row["W"]) >= 16]
        m = hops // 2 - 1
        limit = (-1) ** m * 8 * pi * 0.25 ** (2 * m + 1) / ((2 * m + 1) * factorial(m) ** 2)
        disorder = [int(row["W"]) for row in data]
        scaling.plot(disorder, [float(row["W_times_term"]) / limit for row in data],
                     marker="o", color=color, label=f"{hops} hops")
        if hops > 2:
            scaling.plot(disorder, [float(row["W_times_single_bond_term"]) / limit for row in data],
                         linestyle=":", color=color)
    scaling.axhline(1, color="0.35", linestyle="--", linewidth=1)
    scaling.set(xscale="log", yscale="log", xlabel="Disorder W", ylabel="Scaled term / asymptotic limit",
                title="Hopping coefficients at t = 0.25")
    scaling.set_xticks([16, 32, 64, 128], ["16", "32", "64", "128"])
    scaling.tick_params(axis="x", which="minor", labelbottom=False)
    scaling.legend(frameon=False)
    figure.savefig("windows_and_scaling.png", dpi=180)


if __name__ == "__main__":
    with TemporaryDirectory(dir=Path.cwd()) as cache:
        os.environ["MPLCONFIGDIR"] = cache
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        plot(plt)
