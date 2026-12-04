"""Assemble the production CSV and paired benchmark diagnostics."""
from __future__ import annotations

import csv
import math

import numpy as np

from cluster_tail import bias_bound, excluded_counts
from study import (BENCH, CLUSTER_TIMES, CONTROL_ORDER, HEADER, HERE, METHOD, RADII,
                   STAGES, TIMES, locality, save_csv)


def reference_csv(path, variant=None):
    records = {}
    with open(path, newline="") as stream:
        for row in csv.DictReader(stream):
            if row["dist"] != "uniform" or row["init"] != "A" or not row["P_esc"]:
                continue
            if variant and not variant(row["variant"]):
                continue
            key = int(row["W"]), int(row["R"]), float(row["t"])
            records[key] = row
    return records


def time_string(t):
    return "inf" if np.isinf(t) else f"{t:g}"


def ds(x):
    return f"{x:.17g}"


def interval_endpoint(value, direction):
    if value in (0., 1.):
        return ds(value)
    return ds(np.nextafter(value, direction))


def eb_endpoint(samples, cap, direction):
    """One-sided EB with δ=0.025 and conservative float evaluation."""
    n = len(samples)
    normed = samples / cap
    variance = normed.var(ddof=1) + 2.**-33
    width = math.sqrt(2 * 3.69 * variance / n) + 7 * 3.69 / (3 * (n - 1))
    value = cap * (normed.mean() + direction * (width + 2.**-30))
    return max(0., min(cap, value))


def stderr(x):
    return x.std(axis=0, ddof=1) / math.sqrt(len(x))


def cumulative_stage_wall(stage_wall, k):
    if k == 0:
        return stage_wall[0]
    if k == len(STAGES) - 1:
        return stage_wall[0] + np.sum(stage_wall[k - 3:k + 1])
    first = 1 + 3 * ((k - 1) // 3)
    return stage_wall[0] + np.sum(stage_wall[first:k + 1])


def rg_rows():
    results, details, resonance, costs = [], [], [], []
    paths = sorted([*HERE.glob("jacobi_*_*.npz"), *HERE.glob("overlap_*_*.npz")])
    for path in paths:
        mode, w, length = path.stem.split("_")
        w, length = int(w), int(length)
        data = np.load(path)
        est, low, high, diag, block, ed = [
            data[name] for name in ("estimate", "lo", "hi", "diag", "blocks", "ed")]
        n = len(ed)
        stages = tuple(data["stages"])
        if mode == "jacobi":
            assert stages == STAGES
        assert np.all(low[..., :-1] <= high[..., :-1])
        cap = locality(length)[1]
        for k, stage in enumerate(stages):
            r, eta, gap, gap_width, far, broad, applied, local_r, boundary = diag[k].T
            runtime = cumulative_stage_wall(data["stage_wall"], k)
            failed = np.mean(np.abs(est[k] - ed) > 0.01, axis=0)
            sample_outside = np.maximum(low[k, ..., :-1] - ed[..., :-1],
                                        ed[..., :-1] - high[k, ..., :-1])
            # The same bounds cover the Dirichlet operator with zero exterior source.
            assert np.max(sample_outside) < 3e-12
            paired = est[k] - ed
            mean_abs_err = np.abs(paired).mean(axis=0)
            bias_err = paired.mean(axis=0)
            mean = est[k].mean(axis=0)
            avg_width = (high[k, ..., :-1] - low[k, ..., :-1]).mean(axis=0)
            avg_lo = low[k, ..., :-1].mean(axis=0)
            avg_hi = high[k, ..., :-1].mean(axis=0)
            resonance.append([w, length, n, stage, np.mean(block[:, 0] > 1),
                              np.mean(block[:, 0] > 16), np.mean(block[:, 1] > 16),
                              np.mean(block[:, 2]), np.mean(block[:, 3]), *np.quantile(block[:, 1], [.5, .95]),
                              *np.quantile(r, [.1, .5, .95]), np.median(gap),
                              np.mean(gap_width < .01), np.median(gap_width),
                              np.mean(far), np.mean(broad), np.mean(applied),
                              np.max(eta), np.median(local_r), np.median(boundary), runtime])
            variant = f"jacobi_L{length}_{stage}"
            for j, R in enumerate(RADII):
                for i, t in enumerate(np.r_[TIMES, np.inf]):
                    detail = [w, length, n, stage, R, time_string(t), mean[j, i],
                              stderr(est[k, :, j, i]), ed[:, j, i].mean(), stderr(ed[:, j, i]),
                              bias_err[j, i], stderr(paired[:, j, i]), mean_abs_err[j, i], failed[j, i]]
                    notes = (f"n={n};paired_ED_bias={bias_err[j,i]:.4g};"
                             f"paired_ED_MAE={mean_abs_err[j,i]:.4g};r_F_median={np.median(r):.4g};"
                             f"se={detail[7]:.4g}")
                    if np.isinf(t):
                        lower, upper = "", ""
                        kind = "a-posteriori-estimate"
                        detail += ["", "", "", "", "", "", ""]
                        notes += (f";finite_square_Cesaro;finite_square_gap_error_median={np.median(gap_width):.4g};"
                                  f"gap_error_lt_0.01_fraction={np.mean(gap_width < .01):.4g};"
                                  "infinite_volume_uncontrolled")
                    else:
                        lower = eb_endpoint(low[k, :, j, i], cap[j, i], -1)
                        upper = eb_endpoint(high[k, :, j, i], cap[j, i], 1)
                        kind = "rigorous-probabilistic"
                        widths = high[k, :, j, i] - low[k, :, j, i]
                        tight = np.mean(widths <= 0.02)
                        detail += [avg_width[j, i], tight, lower, upper, cap[j, i],
                                   avg_lo[j, i], avg_hi[j, i]]
                        notes += (f";delta=0.05_pointwise;sample_width_mean={avg_width[j,i]:.4g};"
                                  f"sample_width_le_0.02_fraction={tight:.4g};analytic_cap={cap[j,i]:.4g}")
                        lower = interval_endpoint(lower, -np.inf)
                        upper = interval_endpoint(upper, np.inf)
                    details.append(detail)
                    results.append([METHOD, variant, "uniform", w, R, "A", time_string(t), ds(mean[j, i]),
                                    lower, upper, kind, f"{runtime:.6g}", notes])
        costs.append([mode, w, length, n, float(data["wall"]), float(data["cpu"])])
    return results, details, resonance, costs


def cluster_rows():
    results, details, costs = [], [], []
    for w in (8, 16):
        bundles = {}
        for path in HERE.glob(f"cluster_{w}_*.npz"):
            order = int(path.stem.split("_")[-1])
            bundles[order] = np.load(path)
        shape = (max(bundles) + 1, len(RADII), len(CLUSTER_TIMES) + 1)
        means, errors = np.zeros(shape), np.zeros(shape)
        for order, data in bundles.items():
            n = len(data["obs"])
            means[order] = data["obs"].mean(axis=0)
            errors[order] = stderr(data["obs"])
            costs.append(["cluster", w, order, n, float(data["wall"]), float(data["cpu"])])
        for order in sorted(bundles):
            data = bundles[order]
            n = len(data["obs"])
            if "control" in data:
                paired = data["obs"] - data["control"]
                paired_mean, paired_se = paired.mean(axis=0), stderr(paired)
                controlled = means[CONTROL_ORDER] + paired_mean
                controlled_se = np.hypot(errors[CONTROL_ORDER], paired_se)
            else:
                paired_mean = paired_se = controlled = controlled_se = None
            for j, R in enumerate(RADII):
                for i, t in enumerate(np.r_[CLUSTER_TIMES, np.inf]):
                    seq = means[:, j, i]
                    variances = errors[:, j, i] ** 2
                    mean, se = seq[order], errors[order, j, i]
                    prev = seq[order - 1]
                    jump = mean - prev
                    jump_se = math.sqrt(variances[order] + variances[order - 1])
                    if order >= 6:
                        weights = np.array([1., 4, 6, 4, 1]) / 16
                        euler = weights @ seq[order - 4:order + 1]
                        euler_se = math.sqrt(weights ** 2 @ variances[order - 4:order + 1])
                    else:
                        euler = euler_se = None
                    if order >= 4:
                        curvature = mean - 2 * prev + seq[order - 2]
                        u, v, z = variances[order - 2:order + 1]
                        curv_se = math.sqrt(u + 4 * v + z)
                        zscore = abs(curvature) / curv_se if curv_se else 0.
                        if curvature != 0:
                            shanks = mean - jump * jump / curvature
                            ratio = jump / curvature
                            shanks_se = math.sqrt(ratio**4 * u + (2*ratio - 2*ratio**2)**2 * v
                                                  + (1 - 2*ratio + ratio**2)**2 * z)
                        else:
                            shanks = shanks_se = None
                    else:
                        zscore = shanks = shanks_se = None
                    controls = ([controlled[j, i], controlled_se[j, i], paired_mean[j, i], paired_se[j, i]]
                                if controlled is not None else [""] * 4)
                    details.append([w, order, n, R, time_string(t), mean, se, jump, jump_se,
                                    euler, euler_se, shanks, shanks_se, zscore, *controls])
                    opts = [(f"rect_m{order}", mean, se, f"last_jump={jump:.6g};jump_se={jump_se:.6g}", 1)]
                    if euler is not None:
                        opts.append((f"rect_m{order}_Euler4", euler, euler_se, f"raw={mean:.6g}", 5))
                    if shanks is not None and zscore >= 3:
                        opts.append((f"rect_m{order}_Shanks", shanks, shanks_se, f"curvature_z={zscore:.5g}", 3))
                    for variant, val, err, note, count in opts:
                        runtime = sum(float(bundles[o]["wall"]) for o in range(order-count+1, order+1))
                        notes = f"max_sites={order**2};n_per_order={n};se={err:.5g};{note};cluster_tail_uncontrolled"
                        if count == 1 and np.isfinite(t):
                            bound = bias_bound(order, int(t))
                            if np.isfinite(bound):
                                notes = notes.removesuffix("cluster_tail_uncontrolled") + (
                                    f"exact_truncation_bias_le={interval_endpoint(bound, np.inf)};"
                                    "sampling_and_NLA_not_certified")
                        results.append([METHOD, variant, "uniform", w, R, "A", time_string(t), ds(val),
                                        "", "", "a-posteriori-estimate", f"{runtime:.6g}", notes])
                    if controlled is not None:
                        runtime = float(data["wall"]) + float(bundles[CONTROL_ORDER]["wall"])
                        note = (f"base_order={CONTROL_ORDER};n_base={len(bundles[CONTROL_ORDER]['obs'])};"
                                f"n_paired={n};paired_delta={paired_mean[j,i]:.6g};"
                                f"paired_se={paired_se[j,i]:.6g};se={controlled_se[j,i]:.6g};"
                                "same_truncation_as_raw")
                        results.append([METHOD, f"rect_m{order}_corner_control", "uniform", w, R, "A",
                                        time_string(t), ds(controlled[j, i]), "", "", "a-posteriori-estimate",
                                        f"{runtime:.6g}", note])
    return results, details, costs


def summarize():
    assert excluded_counts(2, 4) == (0, 0, 8)
    res, rg, resonance, costs = rg_rows()
    rect, nlce, other_cost = cluster_rows()
    assert len({tuple(row[:7]) for row in res + rect}) == len(res + rect)
    assert all(len(row) == len(HEADER) for row in res + rect)
    save_csv(HERE / "results.csv", HEADER, res + rect)
    save_csv(HERE / "jacobi_diagnostics.csv",
             "W,L,n,stage,R,t,P,se,paired_ED,paired_ED_se,bias,bias_se,mae,f_abs_err_gt_0.01,"
             "mean_sample_width,f_width_le_0.02,cert_lo,cert_hi,cap,mean_sample_lo,mean_sample_hi".split(","), rg)
    save_csv(HERE / "resonance_diagnostics.csv",
             "W,L,n,stage,f_root_resonant,f_root_block_gt_cap,f_any_block_gt_cap,mean_site_fraction_in_big_blocks,"
             "mean_bond_resonance_fraction,max_block_median,max_block_p95,r_p10,r_p50,r_p95,gap_p50,"
             "f_gap_width_lt_0.01,gap_width_p50,f_omitted_root_overlap_resonance,"
             "mean_large_rotations,mean_total_rotations,eta_max,root_weighted_r_p50,"
             "edge_source_p50,wall_s".split(","), resonance)
    save_csv(HERE / "cluster_diagnostics.csv",
             ("W,m,n,R,t,P,se,order_jump,order_jump_se,Euler4,Euler4_se,Shanks,Shanks_delta_se,"
              "curvature_z,corner_control,corner_control_se,paired_delta,paired_delta_se").split(","),
             nlce)
    save_csv(HERE / "timings.csv", "method,W,size,n,wall_s,cpu_s".split(","), sorted(costs + other_cost))
    build_comparisons(res + rect)
    from report import render
    render()


def build_comparisons(rows):
    ref = reference_csv(BENCH / "reference" / "reference.csv")
    nested = reference_csv(BENCH / "methods" / "M14_strong_disorder" / "results.csv",
                           lambda s: s == "multilevel_ball")
    ed = reference_csv(BENCH / "methods" / "M02_ed" / "results.csv",
                       lambda s: s == "ED_L24_dirichlet")
    # Keep estimates and errors from the independent reference, with dephased
    # comparisons from two finite-volume computations.
    out = []
    for row in rows:
        _, variant, _, W, R, _, t, val = row[:8]
        key = W, R, float(t)
        hits = [ref.get(key)] if np.isfinite(float(t)) else [nested.get(key), ed.get(key)]
        for hit in hits:
            if hit is None:
                continue
            err = hit.get("stderr") or next(
                (p.split("=", 1)[1] for p in hit["notes"].split(";") if p.startswith(("se=", "MC_SE="))), "")
            out.append((variant, W, R, t, val, hit["method"], hit["variant"], hit["P_esc"], err,
                        float(val) - float(hit["P_esc"]), hit["lo"], hit["hi"]))
    save_csv(HERE / "comparisons.csv",
             "variant,W,R,t,P,reference_method,reference_variant,reference_P,reference_se,"
             "difference,reference_lo,reference_hi".split(","), out)


if __name__ == "__main__":
    summarize()
