"""Generate sampling histograms and compare the completed calculation with the quick reference."""
import csv
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from reference_mc import DELTA, HERE, RADII, choose_degree, local_half_width, read_batches, write_csv


def core_draws(batches, W, t, R):
    candidates = [(m, x) for m, x, _ in batches
                  if m["W"] == W and t in m["times"] and max(m["times"]) <= 64
                  and not m["compact"]]
    final = [(m, x) for m, x in candidates if 400 <= m.get("label", 0) < 500]
    ri = list(RADII).index(R)
    return np.concatenate([x[:, m["times"].index(t), ri] for m, x in final or candidates])


def histograms(batches):
    cases = [(1, 0, 64, False), (16, 0, 64, False),
             (8, 10, 64, False), (16, 10, 64, True)]
    fig, axes = plt.subplots(2, 2, figsize=(10, 6), layout="constrained")
    fig.suptitle("Escape probabilities across independent disorder draws")
    for ax, (W, R, t, log_x) in zip(axes.flat, cases, strict=True):
        probability = core_draws(batches, W, t, R)
        if log_x:
            positive = probability[probability > 0]
            bins = np.geomspace(positive.min(), positive.max(), 28)
            ax.set_xscale("log")
        else:
            positive = probability
            bins = 27
        ax.hist(positive, bins=bins, color="#386484", edgecolor="white", linewidth=0.4,
                weights=np.ones(len(positive)) / len(probability))
        ax.axvline(np.mean(probability), color="#b84f34", lw=1.6, label="Mean")
        ax.axvline(np.median(probability), color="#227056", lw=1.3, ls="--", label="Median")
        ax.set(title=f"W = {W}, R = {R}, t = {t}, n = {len(probability):,}",
               xlabel="Per-draw escape probability", ylabel="Fraction of draws per bin")
    axes[0, 0].legend(frameon=False, loc="upper left")
    fig.savefig(HERE / "sampling_histograms.png", dpi=180)
    plt.close(fig)


def resonance_diagnostic():
    detuning, probabilities = [], []
    for path in sorted(HERE.glob("W16_t64_4*.npz")):
        with np.load(path) as file:
            if "min_detuning" in file.files:
                detuning.append(file["min_detuning"])
                probabilities.append(file["samples"][:, 0, :])
    if not detuning:
        return
    gap = np.concatenate(detuning)
    sample = np.concatenate(probabilities)
    rows = []
    for ri, R in enumerate(RADII):
        x = sample[:, ri]
        for label, selection in (("gap_below_1", gap < 1), ("gap_1_to_4", (gap >= 1) & (gap < 4)),
                                 ("gap_at_least_4", gap >= 4)):
            group = x[selection]
            rows.append(dict(R=int(R), group=label, n=len(group), mean=group.mean(),
                             median=np.median(group), stderr=group.std(ddof=1) / math.sqrt(len(group))))
        print(f"W16 t64 R{R}: top decile carries "
              f"{np.sort(x)[-math.ceil(len(x) / 10):].sum() / x.sum():.3f} of the sample sum")
    write_csv(HERE / "detuning_diagnostic.csv", list(rows[0]), rows)


def quick_reference_comparison():
    with (HERE.parents[1] / "reference" / "reference_v0.csv").open(newline="") as file:
        baseline = {(row["W"], row["R"], float(row["t"])): row for row in csv.DictReader(file)}
    with (HERE / "reference.csv").open(newline="") as file:
        rows = list(csv.DictReader(file))
    comparisons = []
    for row in rows:
        key = (row["W"], row["R"], float(row["t"]))
        if key not in baseline:
            continue
        old = baseline[key]
        old_mean, new_mean = (float(r["P_esc"]) for r in (old, row))
        diff = new_mean - old_mean
        stderr = math.hypot(*(float(r["stderr"]) for r in (old, row)))
        comparisons.append(dict(W=key[0], R=key[1], t=key[2], v0=old_mean,
                                M01=new_mean, diff=diff, combined_stderr=stderr,
                                standard_errors=diff/stderr if stderr else "",
                                intervals_overlap=(float(old["hi"]) >= float(row["lo"])
                                                   and float(row["hi"]) >= float(old["lo"]))))
    if comparisons:
        write_csv(HERE / "v0_comparison.csv", list(comparisons[0]), comparisons)
        print(f"Compared {len(comparisons)} common rows with v0")


def sample_forecast(std, target):
    log = math.log(8 / DELTA)
    hoeffding = math.ceil(math.log(4 / DELTA) / (2 * target ** 2))
    low, high = 2, max(2, 2 * hoeffding)
    while low < high:
        n = (low + high) // 2
        halfwidth = math.sqrt(2 * log / n) * std + 7 * log / (3 * (n - 1))
        if halfwidth <= target:
            high = n
        else:
            low = n + 1
    return hoeffding, low


def extrapolate():
    with (HERE / "diagnostics.csv").open(newline="") as file:
        observations = [row for row in csv.DictReader(file) if row["t"] == "64"]
    rows = []
    for row in observations:
        if row["compact"] == "True" or row["R"] != "10":
            continue
        W = int(row["W"])
        z_per_time = 4 + W / 2
        k64 = choose_degree(z_per_time * 64)
        std = float(row["stderr"]) * math.sqrt(int(row["N"]))
        for target in (0.01, 0.1 * float(row["mean"])):
            hoeffding, bernstein = sample_forecast(std, target)
            for t in (64, 1000, 10000):
                degree = choose_degree(z_per_time * t)
                L = local_half_width(degree)
                seconds = float(row["sample_cpu_s"]) * (degree / k64) ** 3
                gib = (32 * (2 * L + 3) ** 2 + 8 * (degree + 1) * 441) / 2 ** 30
                rows.append(dict(W=W, R=10, t=t, target_abs=target, K=degree, L=L,
                                 extrap_cpu_s_per_draw=seconds, payload_gib=gib,
                                 hoeffding_N=hoeffding, plugin_bernstein_N=bernstein,
                                 plugin_bernstein_cpu_h=seconds * bernstein / 3600))
    write_csv(HERE / "cost_forecasts.csv", list(rows[0]), rows)


if __name__ == "__main__":
    histograms(read_batches())
    resonance_diagnostic()
    quick_reference_comparison()
    extrapolate()
