"""Comparison samples and figures. The comparison never enters the bounds."""
import csv
import math
from pathlib import Path
import sys
from time import perf_counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.linalg import eigh
from scipy.special import jv

from bounds import EXTRA, GRID, RADII, finite_bounds, fmm

BENCH = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BENCH / "common"))
import anderson


def reference_domain(t, min_radius, target=1e-12):
    length = max(min_radius + 1, math.ceil(t))
    while 2 * t ** (length + 1) / math.factorial(length + 1) > target:
        length += 1
    return length


def reference_samples(w, times, n, seed):
    rng = np.random.default_rng(seed)
    length = reference_domain(max(times), max(RADII))
    side = 2 * length + 1
    axis = np.arange(-length, length + 1)
    radius_grid = np.maximum(abs(axis[:, None]), abs(axis))
    masks = [radius_grid > r for r in RADII]
    scale = anderson.spectral_radius_bound(w)
    order = anderson.cheb_order(scale * max(times), 1e-12)
    indices = np.arange(order + 1)
    coeff = 2 * (-1j) ** (indices % 4) * jv(indices, scale * np.array(times)[:, None])
    coeff[:, 0] *= 0.5
    output = np.empty((n, len(RADII), len(times)))
    moments = np.empty((order + 1, side**2))
    for sample in range(n):
        potential = anderson.sample_potential((side, side), w, rng)
        t0 = np.zeros_like(potential)
        t0[length, length] = 1
        t1 = anderson.apply_H(t0, potential) / scale
        spare = np.empty_like(potential)
        moments[0] = t0.ravel()
        moments[1] = t1.ravel()
        for k in range(2, order + 1):
            anderson.apply_H(t1, potential, out=spare)
            spare *= 2 / scale
            spare -= t0
            t0, t1, spare = t1, spare, t0
            moments[k] = t1.ravel()
        real = coeff[:, ::2].real @ moments[::2]
        imag = coeff[:, 1::2].imag @ moments[1::2]
        probability = (real**2 + imag**2).reshape(len(times), side, side)
        for i, mask in enumerate(masks):
            output[sample, i] = np.sum(probability[:, mask], axis=1)
    return output, length, order


def ed_samples(w, length, n, seed):
    rng = np.random.default_rng(seed)
    side = 2 * length + 1
    axis = np.arange(-length, length + 1)
    radius_grid = np.maximum(abs(axis[:, None]), abs(axis)).ravel()
    masks = [radius_grid > r for r in RADII]
    sites = np.arange(side**2).reshape(side, side)
    output = np.empty((n, len(RADII), 1))
    for sample in range(n):
        h = np.diag(anderson.sample_potential((side**2,), w, rng))
        for first, second in [(sites[1:, :], sites[:-1, :]), (sites[:, 1:], sites[:, :-1])]:
            h[first.ravel(), second.ravel()] = -1
            h[second.ravel(), first.ravel()] = -1
        _, eigenvectors = eigh(h, overwrite_a=True, check_finite=False, driver="evd")
        weight = eigenvectors**2
        origin_weight = weight[sites[length, length], :]
        for i, mask in enumerate(masks):
            output[sample, i, 0] = weight[mask].sum(axis=0) @ origin_weight
    return output


def save_comparison(stage, ed_width=None):
    with Path("comparison.csv").open("w" if stage == "core" else "a", buffering=1) as stream:
        writer = csv.writer(stream, lineterminator="\n")
        if stage == "core":
            writer.writerow(["source", "W", "R", "t", "N", "mean", "stderr", "wall_s", "notes"])

        def write_samples(source, w, times, values, start, notes):
            elapsed = perf_counter() - start
            n = len(values)
            for i, r in enumerate(RADII):
                for j, t in enumerate(times):
                    column = values[:, i, j]
                    stderr = column.std(ddof=1) / n**0.5 if n > 1 else 0
                    writer.writerow([source, w, r, t, n, f"{column.mean():.12g}",
                                     f"{stderr:.9g}", f"{elapsed:.6g}", notes])

        if stage == "core":
            check_times = (0.25, 0.5, 1, 2, 4)
            start = perf_counter()
            values, length, order = reference_samples(0, check_times, 1, 851)
            errors = []
            for i, r in enumerate(RADII):
                analytic = 1 - np.sum(jv(np.arange(-r, r+1)[:, None], 2*np.array(check_times))**2, axis=0)**2
                ball_values = [float(finite_bounds(0, r, t)[0]) for t in check_times]
                errors += [max(abs(analytic-values[0, i])), max(abs(analytic-ball_values))]
            assert max(errors) < 3e-12, errors
            shared = anderson.escape_samples(0, 3, "A", check_times, 1, eps=1e-12)[0]
            shared_error = max(abs(shared - values[0, 1]))
            assert shared_error < 3e-12, shared_error
            write_samples("clean validation", 0, check_times, values, start,
                          f"L={length} K={order} scipy-vs-Arb/stencil max={max(errors):.3g} "
                          f"shared stencil max={shared_error:.3g}")

        for w in {"core": GRID, "extra": EXTRA}.get(stage, ()):
            times = (0.25, 0.5, 1, 2, 4, 8, 16) if w in GRID else (0.25, 0.5, 1, 2, 4)
            start = perf_counter()
            values, length, order = reference_samples(w, times, 64, 6717 + w)
            write_samples("local Chebyshev MC", w, times, values, start,
                          f"L={length} K={order} vector boundary and tail each <=1e-12 before float roundoff")

        ed_widths = (ed_width,) if ed_width is not None else EXTRA
        for w in ed_widths if stage == "ed" else ():
            for length in (12, 15):
                start = perf_counter()
                values = ed_samples(w, length, 64, 7577 + w)
                write_samples("local finite-box ED", w, ("inf",), values, start,
                              f"L={length} uncontrolled finite-volume bias")

        for name in ("reference_v0.csv", "reference.csv") if stage == "shared" else ():
            path = BENCH / "reference" / name
            if not path.is_file():
                continue
            with path.open() as ref:
                for row in csv.DictReader(ref):
                    if row.get("init") == "A" and row.get("dist") == "uniform":
                        writer.writerow([name, row["W"], row["R"], row["t"],
                                         row.get("n_samples", ""), row["P_esc"], row.get("stderr", ""),
                                         row["wall_s"], row["notes"]])


def plot_comparison():
    with Path("comparison.csv").open() as stream:
        refs = list(csv.DictReader(stream))
    colors = {"bound": "#1b707a", "sample": "#be5632", "shared": "#725ca1"}
    fig, axes = plt.subplots(len(GRID), len(RADII), figsize=(10.5, 10.1), sharex=True, sharey=True)
    time = np.geomspace(0.25, 256, 101)
    for i, w in enumerate(GRID):
        for j, r in enumerate(RADII):
            ax = axes[i, j]
            band = np.array([(float(lo), float(hi)) for lo, hi, _ in
                             (finite_bounds(w, r, float(t), rare=False) for t in time)])
            ax.fill_between(time, *band.T, color=colors["bound"], alpha=0.25, label="Certified envelope")
            ax.plot(time, band, color=colors["bound"], linewidth=0.85)
            for marker, label, sources in [
                ("o", "Local MC ± SE", ("local Chebyshev MC",)),
                ("x", "Shared reference ± SE", ("reference_v0.csv", "reference.csv")),
            ]:
                selected = [ref for ref in refs if ref["source"] in sources
                            and int(float(ref["W"])) == w and int(float(ref["R"])) == r
                            and ref["t"] != "inf" and ref["mean"]]
                if not selected:
                    continue
                if marker == "x":
                    preferred = {float(ref["t"]): ref for ref in selected}
                    selected = list(preferred.values())
                ax.errorbar([float(q["t"]) for q in selected], [float(q["mean"]) for q in selected],
                            yerr=[float(q["stderr"] or 0) for q in selected], fmt=marker, markersize=3,
                            color=colors["sample" if marker == "o" else "shared"], label=label)
            ax.set_xscale("log", base=2)
            ax.set_xticks([0.25, 1, 4, 16, 64, 256], labels=["0.25", "1", "4", "16", "64", "256"])
            ax.set_ylim(-0.02, 1.02)
            ax.set_yticks([0, 0.5, 1])
            ax.grid(alpha=0.2)
            if i == 0:
                ax.set_title(f"R = {r}")
            if j == 0:
                ax.set_ylabel(f"W = {w}")
            if i == len(GRID) - 1:
                ax.set_xlabel("Time t")
    fig.suptitle("Certified escape probability bounds")
    handles, labels = axes[2, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.965), ncol=3, frameon=False)
    fig.tight_layout(rect=(0.015, 0.01, 0.99, 0.935))
    fig.savefig("envelope.png", dpi=170)
    plt.close(fig)

    fig, axes = plt.subplots(1, len(RADII), figsize=(10.5, 3.55), sharex=True)
    ticks = {0: (1e-3, 1e-2, 1e-1, 1),
             3: (1e-12, 1e-9, 1e-6, 1e-3, 1),
             10: (1e-40, 1e-30, 1e-20, 1e-10, 1)}
    for ax, r in zip(axes, RADII):
        ax.plot(EXTRA, [float(fmm(w, r)[0]) for w in EXTRA], "s-", color=colors["bound"],
                label="Certified all-time ceiling")
        for source, marker, label, selector in [
            ("local Chebyshev MC", "o", "t = 4, local MC ± SE", lambda q: float(q["t"]) == 4),
            ("local finite-box ED", "^", "Cesàro, finite ED ± SE", lambda q: "L=15" in q["notes"]),
        ]:
            selected = [q for q in refs if q["source"] == source and int(q["R"]) == r
                        and int(q["W"]) in EXTRA and selector(q)]
            x, y, error = np.array([[float(q[k]) for k in ("W", "mean", "stderr")] for q in selected]).T
            ax.errorbar(x, y, yerr=np.minimum(error, 0.99*y), fmt=marker, markersize=4, label=label)
        ax.axhline(0.5, linewidth=0.75, linestyle="--", color="#6e6e6e")
        ax.set(xscale="log", yscale="log", xlabel="Disorder width W", title=f"R = {r}")
        ax.set_xticks(EXTRA, labels=EXTRA)
        ax.set_yticks(ticks[r])
        ax.set_ylim(ticks[r][0] / (1e2 if r else 1), 1.8)
        ax.grid(alpha=0.2)
    axes[0].set_ylabel("Escape probability")
    fig.suptitle("All-time ceilings at strong disorder")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.9), ncol=3, frameon=False)
    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.82))
    fig.savefig("large_disorder.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    stage = sys.argv[1]
    if stage == "plot":
        plot_comparison()
    elif stage == "ed":
        save_comparison(stage, int(sys.argv[2]))
    elif stage in ("core", "extra", "shared"):
        save_comparison(stage)
    else:
        raise SystemExit("stage must be core, extra, ed WIDTH, shared, or plot")
