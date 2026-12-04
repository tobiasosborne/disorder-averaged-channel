"""Reconstruct the gap sums, bootstrap crossings, and fit distance laws."""
import argparse
import csv
from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
OUT = ROOT / "results"
MAIN = ("s6", "s4", "s3", "s2309")
PAIRS = (("s6", "s6_L45"), ("s2309_L65", "s2309"))
DIAGONAL_PAIR = ("s2309", "s2309_L91")
FRACTIONS = np.array([0.25, 0.50, 0.75])
AUDIT_LOGT = np.array([-2, -1, 0, 0.5, 1, 2, 3, 5, 8, 12])
LOGT = np.unique(np.r_[np.arange(-7, 23.04, 0.02), np.log(10) * np.arange(6, 11)])
NBOOT = 2400
BLOCK = 4
COVARIANCE_SHRINKAGE = 0.05
RNG_SEED = 274007


@dataclass
class Cell:
    side: int
    sigma: float
    seed: int
    d: np.ndarray
    log_gap: np.ndarray
    sample_ids: np.ndarray
    diagonal: np.ndarray
    measured: np.ndarray
    block_weights: np.ndarray
    exact: np.ndarray | None


def read_array(handle, dtype, size):
    dtype = np.dtype(dtype)
    data = handle.read(dtype.itemsize * size)
    if len(data) != dtype.itemsize * size:
        raise ValueError(f"Truncated raw record in {handle.name}")
    return np.frombuffer(data, dtype)


def load(label, pair_ids=None, block=None):
    if block is None:
        block = 1 if label.startswith("s2309") else BLOCK
    samples, diag, measured, blocks, exact = [], [], [], [], []
    archives = sorted(RAW.glob(f"{label}_[0-9]*.bin"))
    if not archives:
        return None
    structure = None
    for path in archives:
        with path.open("rb") as handle:
            magic, side, max_d, seed, first, count, mode, subdivision, bins = read_array(
                handle, "<i4", 9
            )
            sigma, log_min = read_array(handle, "<f8", 2)
            fields = (magic, side, max_d, seed, mode, subdivision, bins, sigma, log_min)
            if structure is None:
                structure = fields
            if magic != 1062196 or structure != fields:
                raise ValueError(f"Inconsistent raw header in {path}")
            for sample in range(first, first + count):
                wanted = pair_ids is None or sample in pair_ids
                vals = read_array(handle, "<f8", 3 + max_d)
                if wanted:
                    if samples and sample <= samples[-1]:
                        raise ValueError(f"Duplicate or unsorted sample {sample} in {path}")
                    if len(samples) % block == 0:
                        blocks.append(np.zeros((max_d, bins)))
                    samples.append(sample)
                    diag.append(vals)
                stats = np.full((max_d, 5), np.nan)
                exact_t = np.zeros((max_d, AUDIT_LOGT.size))
                if mode:
                    for d in reversed(range(max_d)):
                        stats[d] = read_array(handle, "<f8", 5)
                        lo, hi = read_array(handle, "<i4", 2)
                        if not 0 <= lo <= hi <= bins:
                            raise ValueError(f"Invalid record bounds in {path}")
                        weight = read_array(handle, "<f8", hi - lo)
                        if wanted:
                            blocks[-1][d, lo:hi] += weight
                        if mode == 2:
                            exact_t[d] = read_array(handle, "<f8", AUDIT_LOGT.size)
                if wanted:
                    measured.append(stats)
                    if mode == 2:
                        exact.append(exact_t)
            if handle.read(1):
                raise ValueError(f"Unexpected data at end of {path}")
    if len(samples) % block:
        raise ValueError(f"{label} has an incomplete analysis block")
    return Cell(side, sigma, seed, np.arange(1, max_d + 1), log_min + np.arange(bins) / subdivision,
                np.array(samples), np.asarray(diag), np.asarray(measured), np.asarray(blocks),
                np.asarray(exact) if exact else None)


def bootstrap_counts(n, seed):
    rng = np.random.default_rng(seed)
    return rng.multinomial(n, np.full(n, 1 / n), size=NBOOT).astype(float)


def kernel(log_gap, logt):
    return np.sinc(np.exp(np.log(10) * log_gap[:, None] + logt[None, :]) / np.pi)


def crossing(curves, logt, fractions=FRACTIONS):
    values = np.full(curves.shape[:-1] + (len(fractions),), np.nan)
    for k, fraction in enumerate(fractions):
        crosses = curves >= fraction
        right = np.argmax(crosses, axis=-1)
        valid = right > 0
        left = np.maximum(0, right - 1)
        lo = np.take_along_axis(curves, left[..., None], axis=-1)[..., 0]
        hi = np.take_along_axis(curves, right[..., None], axis=-1)[..., 0]
        weight = np.divide(fraction - lo, hi - lo, out=np.zeros_like(lo), where=valid)
        values[..., k] = np.where(valid, logt[left] + weight * (logt[right] - logt[left]), np.nan)
    return values


def weighted_quantiles(x, weights, quantiles=(0.1, 0.5, 0.9)):
    order = np.argsort(x)
    w = weights[order]
    cdf = (np.cumsum(w) - w / 2) / w.sum()
    return np.interp(quantiles, cdf, x[order])


def coarsen(weights):
    result = weights[..., ::2].copy()
    result[..., :-1] += 0.5 * weights[..., 1::2]
    result[..., 1:] += 0.5 * weights[..., 1::2]
    return result


@lru_cache(maxsize=3)
def time_kernel(log_gap, logt):
    return kernel(np.asarray(log_gap), np.asarray(logt))


def block_time_data(cell):
    n = len(cell.block_weights)
    size = len(cell.sample_ids) // n
    diag = cell.diagonal.reshape(n, size, -1).mean(axis=1)
    weights = cell.block_weights / size
    k = time_kernel(tuple(cell.log_gap), tuple(LOGT))
    block_curves = weights @ k + diag[:, 3:, None]
    return diag, block_curves


def estimate_cell(cell, seed):
    block_diag, block_curves = block_time_data(cell)
    n = len(block_diag)
    counts = bootstrap_counts(n, seed)
    average_diag = block_diag.mean(axis=0)
    average_plateau = average_diag[3:]
    diag_boot = counts @ block_diag / n
    mean_curves = block_curves.mean(axis=0) / average_plateau[:, None]
    boot_y = np.empty((len(counts), len(cell.d), 3))
    for j in range(len(cell.d)):
        boot_curves = counts @ block_curves[:, j, :]
        boot_curves /= n * diag_boot[:, j + 3, None]
        boot_y[:, j, :] = crossing(boot_curves, LOGT)
    y = crossing(mean_curves, LOGT)
    influence = (block_curves - block_diag[:, 3:, None] * mean_curves) / average_plateau[:, None]
    curve_se = influence.std(axis=0, ddof=1) / np.sqrt(n)
    summed = cell.block_weights.sum(axis=0)
    scale = len(cell.sample_ids) * average_plateau[:, None]
    coarse_curves = 1 + coarsen(summed) @ time_kernel(
        tuple(cell.log_gap[::2]), tuple(LOGT)
    ) / scale
    coarse_y = crossing(coarse_curves, LOGT)
    coarse_grid_y = crossing(mean_curves[:, ::2], LOGT[::2])
    return dict(block_diag=block_diag, block_curves=block_curves, diagonal=average_diag,
                diag_se=diag_boot.std(axis=0, ddof=1), diag_boot=diag_boot, curves=mean_curves,
                curve_se=curve_se, y=y, y_boot=boot_y, y_se=np.nanstd(boot_y, axis=0, ddof=1),
                coarse_y=coarse_y, coarse_grid_y=coarse_grid_y)


def whitening(draws, shrinkage=COVARIANCE_SHRINKAGE):
    covariance = np.atleast_2d(np.cov(draws, rowvar=False))
    # Preserve the measured marginal errors while regularizing poorly sampled contrasts.
    covariance *= 1 - shrinkage
    covariance.flat[:: len(covariance) + 1] /= 1 - shrinkage
    eig, vec = np.linalg.eigh(covariance)
    kept = np.maximum(eig, eig[-1] * 1e-6)
    return (vec / np.sqrt(kept)).T, int(np.sum(eig < kept)), float(eig[-1] / kept[0])


def linear_test(y, boot, design, offset=None, shrinkage=COVARIANCE_SHRINKAGE):
    """Refit the observations and centered sampling draws in whitened coordinates."""
    y = np.asarray(y)
    boot = np.asarray(boot)
    white, floors, condition = whitening(boot, shrinkage)
    offset = np.zeros_like(y) if offset is None else offset
    x = white @ design
    inverse = np.linalg.pinv(x)
    coeff = inverse @ white @ (y - offset)
    fitted = offset + design @ coeff
    difference = y - fitted
    rss = float(difference @ difference)
    wrss = float(np.sum((white @ difference) ** 2))
    errors = (boot - y) @ white.T
    errors -= errors.mean(axis=0)
    null_wrss = np.sum((errors - (errors @ inverse.T) @ x.T) ** 2, axis=1)
    p = (1 + np.count_nonzero(null_wrss >= wrss)) / (len(boot) + 1)
    coeff_se = (errors @ inverse.T).std(axis=0, ddof=1)
    return dict(coeff=list(coeff), coeff_se=list(coeff_se), rss=rss, wrss=wrss, p=p, floor=floors,
                condition=condition, df=len(y) - design.shape[1])


def free_fit(d, y, boot, shrinkage):
    white, floors, condition = whitening(boot, shrinkage)
    # This basis has the log(d) limit at chi=0 and the same span as [1, d**chi].
    chis = np.linspace(-2, 3, 1001)
    logd = np.log(d)
    terms = np.divide(np.expm1(chis[:, None] * logd), chis[:, None],
                      out=np.broadcast_to(logd, (len(chis), len(d))).copy(),
                      where=chis[:, None] != 0)
    mean = white @ np.ones(len(d))
    mean /= np.linalg.norm(mean)
    x = terms @ white.T
    x -= (x @ mean)[:, None] * mean
    x /= np.linalg.norm(x, axis=1)[:, None]

    def profile(rows):
        z = rows @ white.T
        z -= (z @ mean)[:, None] * mean
        projection = z @ x.T
        indices = np.argmax(np.abs(projection), axis=1)
        used = projection[np.arange(len(z)), indices]
        rss = np.maximum(0, np.sum(z * z, axis=1) - used * used)
        return indices, rss

    ix, wrss = profile(y[None, :])
    term = terms[ix[0]]
    design = np.column_stack((np.ones(len(d)), term))
    coeff = np.linalg.lstsq(white @ design, white @ y, rcond=None)[0]
    fitted = design @ coeff
    draws = boot - boot.mean(axis=0)
    _, null_wrss = profile(fitted + draws)
    ix_boot, _ = profile(boot)
    p = (1 + np.count_nonzero(null_wrss >= wrss[0])) / (len(boot) + 1)
    chi = chis[ix[0]]
    if chi != 0:
        coeff = np.array([coeff[0] - coeff[1] / chi, coeff[1] / chi])
    return dict(coeff=list(coeff), rss=float(np.sum((y - fitted) ** 2)), wrss=float(wrss[0]),
                p=p, floor=floors, condition=condition, df=len(d)-3, chi=float(chi),
                chi_ci=list(np.quantile(chis[ix_boot], [0.025, 0.975])),
                chi_edges=float(np.mean((ix_boot == 0) | (ix_boot == len(chis)-1))))


def model_fits(d, y, boot, shrinkage=COVARIANCE_SHRINKAGE):
    if len(d) < 4:
        return {}
    designs = {"log": np.log(d), "1/3": d ** (1 / 3), "1/2": np.sqrt(d), "1": d}
    results = {label: linear_test(y, boot, np.column_stack((np.ones(len(d)), term)),
                                  shrinkage=shrinkage)
               for label, term in designs.items()}
    results["log2"] = linear_test(y, boot, np.ones((len(d), 1)), 2 * np.log(d), shrinkage)
    results["free"] = free_fit(d, y, boot, shrinkage)
    return results


def bridge(z):
    z = np.asarray(z)
    safe_z = np.maximum(z, 0.2)
    j = np.arange(1, 36)
    s = (safe_z[..., None] * j) ** 2
    values = 1 + 2 * np.sum((1 - 4 * s) * np.exp(-2 * s), axis=-1)
    return np.where(z > 0.2, np.clip(values, 0, 1), 0.0)


BRIDGE_Q = np.array([brentq(lambda z: bridge(z) - f, 0.25, 4) for f in FRACTIONS])
BRIDGE_RATIO = (BRIDGE_Q[2] - BRIDGE_Q[1]) / (BRIDGE_Q[1] - BRIDGE_Q[0])


def shape_fits(d, y, boot):
    constant = np.ones((len(d), 1))
    width = np.diff(y, axis=1)
    width_boot = np.diff(boot, axis=2)
    results = {}
    for chi in (0, 1 / 3, 0.5, 1):
        scale = d ** chi
        results[str(chi)] = [
            linear_test(width[:, k] / scale, width_boot[:, :, k] / scale, constant)
            for k in range(2)
        ]
    contrast = width[:, 1] - BRIDGE_RATIO * width[:, 0]
    contrast_boot = width_boot[:, :, 1] - BRIDGE_RATIO * width_boot[:, :, 0]
    results["bridge_ratio"] = linear_test(contrast, contrast_boot, np.empty((len(d), 0)))
    median_design = np.column_stack((np.ones(len(d)), np.sqrt(d)))
    white, _, _ = whitening(boot[:, :, 1])
    slope_weights = (np.linalg.pinv(white @ median_design) @ white)[1, :]
    slope = slope_weights @ y[:, 1]
    slopes = boot[:, :, 1] @ slope_weights
    expected_widths = np.diff(BRIDGE_Q) / BRIDGE_Q[1]
    results["bridge_scaled_widths"] = []
    for k in range(2):
        difference = width[:, k] / np.sqrt(d) - slope * expected_widths[k]
        difference_boot = width_boot[:, :, k] / np.sqrt(d) - slopes[:, None] * expected_widths[k]
        results["bridge_scaled_widths"].append(
            linear_test(difference, difference_boot, np.empty((len(d), 0)))
        )
    return results


def distance_records(cell, est):
    diag = cell.diagonal[:, 3:]
    p = est["diagonal"][3:]
    se = est["diag_se"][3:]
    stats = cell.measured
    top = diag.max(axis=0) / diag.sum(axis=0)
    ess = diag.sum(axis=0) ** 2 / np.sum(diag ** 2, axis=0)
    edges = [np.argmin(np.abs(LOGT - i * np.log(10))) for i in range(6, 11)]
    records = []
    for j, d in enumerate(cell.d):
        q = weighted_quantiles(stats[:, j, 1], diag[:, j])
        step_boot = (np.log(est["diag_boot"][:, 2+j] / est["diag_boot"][:, 3+j])
                     if j else None)
        transitions = np.diff((est["curves"][j, :, None] >= FRACTIONS).astype(int), axis=0)
        record = dict(d=int(d), plateau=p[j], plateau_se=se[j], relative_se=se[j]/p[j],
                      step_rate=np.log(p[j-1]/p[j]) if j else None,
                      step_rate_se=step_boot.std(ddof=1) if j else None,
                      top_share=top[j], ess=ess[j], gap_q10=q[0], gap_median=q[1], gap_q90=q[2],
                      negative_dom=np.dot(diag[:, j], stats[:, j, 2] < 0)/diag[:, j].sum(),
                      dom_over_plateau=np.sum(np.abs(stats[:, j, 2]))/diag[:, j].sum(),
                      most_crossings=int(np.max(np.sum(transitions == 1, axis=0))),
                      missing_boot=np.mean(~np.isfinite(est["y_boot"][:, j, :])),
                      min_fraction=float(est["curves"][j].min()),
                      max_fraction=float(est["curves"][j].max()),
                      envelope_1e8=stats[:, j, 3].mean()/p[j])
        for k, fraction in enumerate((25, 50, 75)):
            record[f"log_t{fraction}"] = est["y"][j, k]
            record[f"log_t{fraction}_se"] = est["y_se"][j, k]
            record[f"rebin_error{fraction}"] = est["coarse_y"][j, k] - est["y"][j, k]
            record[f"grid_error{fraction}"] = est["coarse_grid_y"][j, k] - est["y"][j, k]
        for decade, index in zip(range(6, 11), edges):
            record[f"fraction_1e{decade}"] = est["curves"][j, index]
        records.append(record)
    return records


def write_csv(name, records):
    with (OUT / name).open("w") as handle:
        writer = csv.DictWriter(handle, list(records[0]))
        writer.writeheader()
        writer.writerows(records)


def plot_cell(label, cell, est, records, reliable):
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.9), constrained_layout=True)
    colors = plt.cm.viridis(np.linspace(0.06, 0.94, len(cell.d)))
    show = set(cell.d[::max(1, len(cell.d)//7)]) | {reliable, len(cell.d)}
    for j, d in enumerate(cell.d):
        if d not in show:
            continue
        val = est["curves"][j]
        err = est["curve_se"][j]
        style = "-" if d <= reliable else "--"
        axes[0].plot(LOGT, val, style, color=colors[j], label=f"{d}")
        axes[0].fill_between(LOGT, val-err, val+err, color=colors[j], alpha=0.1, linewidth=0)
        weights = cell.diagonal[:, j+3]
        gap = cell.measured[:, j, 1]
        order = np.argsort(gap)
        axes[2].step(gap[order], np.cumsum(weights[order])/weights.sum(), where="post",
                     color=colors[j], linestyle=style)
    axes[0].set(xlabel=r"$\ln(JT)$", ylabel=r"$f_d(T)$", xlim=(-2.2, max(8, est["y"].max()+2)),
                ylim=(-0.03, max(1.13, min(1.3, est["curves"].max()+0.03))))
    axes[0].legend(title="$d$", ncol=2, fontsize=8, loc="lower right")
    for f in FRACTIONS:
        axes[0].axhline(f, color="0.82", lw=0.65, zorder=-1)
    d = cell.d
    q = np.array([r["plateau"] for r in records])
    se = np.array([r["plateau_se"] for r in records])
    for mask, marker in ((d <= reliable, "o"), (d > reliable, "o")):
        if np.any(mask):
            axes[1].errorbar(d[mask], q[mask], yerr=se[mask], fmt=marker, markersize=3,
                             color="#244d78", mfc="#244d78" if d[mask][0] <= reliable else "white")
    axes[1].set(xlabel="Distance $d$", ylabel=r"$Q_d(\infty)$", yscale="log")
    axes[2].set(xlabel=r"$\log_{10}(|E_i-E_j|/J)$", ylabel="Plateau-weighted dominant gap CDF",
                ylim=(-0.03, 1.03))
    fig.suptitle(rf"$\sigma/J={cell.sigma:g}$   •   {cell.side} × {cell.side} open patch"
                 f"   •   {len(cell.sample_ids):,} fields", fontsize=12)
    fig.savefig(OUT / f"{label}.png", dpi=165)
    plt.close(fig)


def plot_collapse(ready):
    fig, axs = plt.subplots(2, 2, figsize=(9.5, 7.3), constrained_layout=True)
    for ax, label in zip(axs.ravel(), MAIN):
        if label not in ready:
            ax.set_visible(False)
            continue
        cell, est, summary = ready[label]
        fit = summary["fits"].get("1/2")
        if fit is None:
            ax.set_visible(False)
            continue
        a, b = fit["coeff"]
        ids = np.asarray(summary["fit_d"]) - 1
        colors = plt.cm.viridis(np.linspace(0.0, 1.0, len(ids)))
        for j, color in zip(ids, colors):
            d = cell.d[j]
            x = (LOGT - a) / np.sqrt(d)
            f = est["curves"][j]
            se = est["curve_se"][j]
            ax.plot(x, f, color=color, lw=0.9, label=f"{d}")
            ax.fill_between(x, f-se, f+se, color=color, alpha=0.10, linewidth=0)
        x = np.linspace(min(0, b/4), 2.5 * max(b, 0.1), 500)
        if b > 0:
            ax.plot(x, bridge(BRIDGE_Q[1] * x / b), color="0.15", ls="--", lw=1.6,
                    label="Bridge, median fitted")
        ax.set(xlabel=r"$(\ln(JT)-a)/\sqrt{d}$", ylabel=r"$f_d(T)$",
               xlim=(min(-0.15, b*0.1), max(1, 2.1*b)), ylim=(-0.02, 1.14),
               title=rf"$\sigma/J={cell.sigma:g}$, side {cell.side}")
        if len(ids) <= 11:
            ax.legend(ncol=3, fontsize=7, loc="lower right", frameon=False, title="$d$")
        else:
            fig.colorbar(plt.cm.ScalarMappable(plt.Normalize(ids[0]+1, ids[-1]+1), "viridis"),
                         ax=ax, label="$d$", pad=0.01)
            if b > 0:
                ax.legend(handles=[ax.lines[-1]], fontsize=8, loc="lower right", frameon=False)
    fig.savefig(OUT / "collapse.png", dpi=180)
    plt.close(fig)


def paired(first_label, second_label, with_times=True):
    a = load(first_label)
    b = load(second_label)
    if a is None or b is None:
        return None
    common = set(a.sample_ids).intersection(b.sample_ids)
    if len(common) < 2 * BLOCK:
        return None
    small = a if len(common) == len(a.sample_ids) else load(first_label, common)
    big = b if len(common) == len(b.sample_ids) else load(second_label, common)
    assert np.array_equal(small.sample_ids, big.sample_ids) and small.seed == big.seed
    rng_seed = RNG_SEED + small.side
    if with_times:
        d0, c0 = block_time_data(small)
        d1, c1 = block_time_data(big)
    else:
        d0, d1 = small.diagonal, big.diagonal
    n = len(d0)
    counts = bootstrap_counts(n, rng_seed)
    diag0, diag1 = d0.mean(axis=0), d1.mean(axis=0)
    diag_diff_se = np.std(counts @ (d1 - d0) / n, axis=0, ddof=1)
    slopes = None
    if with_times:
        b0, b1 = counts @ d0, counts @ d1
        t0 = crossing(c0.mean(axis=0) / diag0[3:, None], LOGT)
        t1 = crossing(c1.mean(axis=0) / diag1[3:, None], LOGT)
        t_diff_se = np.empty((len(small.d), len(FRACTIONS)))
        half_boot = np.empty((2, len(counts), len(small.d)))
        for j in range(len(small.d)):
            bt0 = crossing((counts @ c0[:, j, :]) / b0[:, j+3, None], LOGT)
            bt1 = crossing((counts @ c1[:, j, :]) / b1[:, j+3, None], LOGT)
            t_diff_se[j] = np.std(bt1 - bt0, axis=0, ddof=1)
            half_boot[0, :, j] = bt0[:, 1]
            half_boot[1, :, j] = bt1[:, 1]
        fit_d = (small.d >= 4) & (small.d <= 20)
        design = np.column_stack((np.ones(np.sum(fit_d)), np.log(small.d[fit_d])))
        slope_weights = np.linalg.pinv(design)[1, :]
        boot_slopes = half_boot[:, :, fit_d] @ slope_weights
        slopes = dict(d=small.d[fit_d].tolist(), small=float(slope_weights @ t0[fit_d, 1]),
                      large=float(slope_weights @ t1[fit_d, 1]),
                      diff_se=float((boot_slopes[1] - boot_slopes[0]).std(ddof=1)))
    recs = []
    keys = ["return", "escape10", "mass"] + [str(d) for d in small.d]
    for j, key in enumerate(keys):
        rec = dict(index=key, small=diag0[j], large=diag1[j], difference=diag1[j]-diag0[j],
                   difference_se=diag_diff_se[j])
        for i, f in enumerate((25, 50, 75)):
            rec[f"small_t{f}"] = t0[j-3, i] if with_times and j >= 3 else None
            rec[f"large_t{f}"] = t1[j-3, i] if with_times and j >= 3 else None
            rec[f"diff_t{f}_se"] = t_diff_se[j-3, i] if with_times and j >= 3 else None
        recs.append(rec)
    write_csv(f"paired_{first_label}_{second_label}.csv", recs)
    return dict(n=len(common), small=small.side, large=big.side,
                file=f"paired_{first_label}_{second_label}.csv", rows=recs, log_slopes=slopes)


def run_audit():
    cell = load("audit")
    if cell is None:
        return None
    exact = cell.exact.mean(axis=0)
    rebuilt = cell.diagonal[:, 3:].mean(axis=0)[:, None] + (
        cell.block_weights[0] @ kernel(cell.log_gap, AUDIT_LOGT) / len(cell.sample_ids)
    )
    difference = np.abs(rebuilt - exact)
    return dict(n=len(cell.sample_ids), side=int(cell.side),
                max_abs=float(difference.max()),
                max_fraction_error=float(np.max(difference / cell.diagonal[:, 3:].mean(axis=0)[:, None])),
                log_t=list(AUDIT_LOGT), errors_per_time=list(np.max(difference, axis=0)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary-only", action="store_true", help="skip plots and patch pairs")
    parser.add_argument("--cells", nargs="+", choices=MAIN, default=MAIN)
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    summaries, ready, checks = {}, {}, {}
    for seed, label in enumerate(args.cells, RNG_SEED):
        cell = load(label)
        if cell is None or len(cell.sample_ids) < 2 * BLOCK:
            continue
        print(f"Analyzing {label}, {len(cell.sample_ids)} fields", flush=True)
        est = estimate_cell(cell, seed)
        recs = distance_records(cell, est)
        write_csv(f"{label}.csv", recs)
        reliable = next((r["d"]-1 for r in recs if r["relative_se"] > 0.10), len(cell.d))
        fit_ids = (cell.d >= 4) & (cell.d <= reliable) & np.all(
            np.isfinite(est["y_boot"]), axis=(0, 2)
        )
        fit_d = cell.d[fit_ids]
        y = est["y"][fit_ids]
        boots = est["y_boot"][:, fit_ids]
        fits = model_fits(fit_d, y[:, 1], boots[:, :, 1])
        covariance_sensitivity = {str(s): model_fits(fit_d, y[:, 1], boots[:, :, 1], s)
                                  for s in (0.0, 0.1)}
        sensitivity = {}
        for start in (1, 7):
            sens = (cell.d >= start) & (cell.d <= reliable)
            sens &= np.all(np.isfinite(est["y_boot"]), axis=(0, 2))
            sensitivity[str(start)] = model_fits(
                cell.d[sens], est["y"][sens, 1], est["y_boot"][:, sens, 1]
            )
        shapes = {}
        if fits:
            shapes = shape_fits(fit_d, y, boots)
            prediction = 2 / np.sqrt(3) * BRIDGE_Q[1] * np.sqrt(fit_d) * np.log(cell.sigma)
            shapes["strict_bridge"] = linear_test(
                y[:, 1], boots[:, :, 1], np.empty((len(y), 0)), offset=prediction)
            log_plateau = np.log(est["diagonal"][3:][fit_ids])
            log_boot = np.log(est["diag_boot"][:, 3:][:, fit_ids])
            design = np.column_stack((np.ones(len(fit_d)), fit_d))
            mean_decay = -np.linalg.lstsq(design, log_plateau, rcond=None)[0][1]
            decay_se = (log_boot @ np.linalg.pinv(design).T)[:, 1].std(ddof=1)
        else:
            mean_decay, decay_se = None, None
        summary = dict(n=len(cell.sample_ids), side=int(cell.side), sigma=float(cell.sigma),
                       d_max=int(len(cell.d)), reliable=int(reliable), fit_d=fit_d.tolist(),
                       returns=est["diagonal"][0], returns_se=est["diag_se"][0],
                       escape10=est["diagonal"][1], escape10_se=est["diag_se"][1],
                       gram_plateau_max_rel=float(np.max(np.abs(
                           cell.measured[:, :, 0] / cell.diagonal[:, 3:] - 1))),
                       gram_dc_max_rel=float(np.max(np.abs(
                           cell.measured[:, :, 4] / cell.diagonal[:, 3:]))),
                       normalization_max_abs=float(np.max(np.abs(cell.diagonal[:, 2]-1))),
                       decay=mean_decay, decay_se=decay_se,
                       fits=fits, sensitivity=sensitivity,
                       covariance_sensitivity=covariance_sensitivity, shapes=shapes)
        summaries[label] = summary
        ready[label] = (cell, est, summary)
        if not args.summary_only:
            plot_cell(label, cell, est, recs, reliable)
            np.savez_compressed(OUT / f"{label}_curves.npz", distance=cell.d, log_time=LOGT,
                                fraction=est["curves"], fraction_se=est["curve_se"],
                                crossing=est["y"], crossing_bootstrap=est["y_boot"],
                                plateau=est["diagonal"][3:], plateau_bootstrap=est["diag_boot"][:, 3:])
    if not args.summary_only:
        for first, second in (*PAIRS, DIAGONAL_PAIR):
            result = paired(first, second, with_times=(first, second) != DIAGONAL_PAIR)
            if result:
                checks[first + "_" + second] = result
        plot_collapse(ready)
    with (OUT / "summary.json").open("w") as handle:
        json.dump(dict(cells=summaries, checks=checks, audit=run_audit(),
                       bridge_quantiles=list(BRIDGE_Q), bridge_ratio=BRIDGE_RATIO),
                  handle, indent=2, default=lambda obj: obj.item())


if __name__ == "__main__":
    main()
