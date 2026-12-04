"""Reproduce the benchmark CSV, quantitative diagnostics, and cost projections."""
import csv
import json
import math
from pathlib import Path
import time

import numpy as np
from scipy.special import logsumexp
from scipy.stats import binom, norm

from intervals import DELTA, FRACTIONS, LOG_ALPHA, LOG_PRIORS, METHODS, intervals, probability_envelopes
from long import FAR_N, FAR_REPAIR_L, FAR_REPAIR_TRIGGER, FAR_SHARDS, LONG_L, LONG_N, LONG_PLAN_SHARDS
from propagation import (arb, choose_L, down, escape_support, m01, up)

METHOD = "M26_sampling2"
REFDIR = Path(m01.__file__).parent
REFERENCE = Path("../../reference/reference.csv")
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
ARCHIVE = [(16, 10, 256, "small"), (16, 10, 64, "small"), (4, 10, 64, "mid"),
           (1, 10, 64, "near one"), (4, 3, 64, "forecast"), (8, 3, 64, "forecast"),
           (16, 3, 64, "forecast"), (16, 3, 256, "long comparison")]
RESULTS = []


def f(x):
    return float(x)


def output(W, R, t, variant, mean, wall, notes, interval=None, diagnostic=False):
    lo, hi = interval if interval is not None and not diagnostic else ("", "")
    kind = "rigorous-probabilistic" if interval is not None and not diagnostic else "none"
    RESULTS.append(dict(method=METHOD, variant=variant, dist="uniform", W=int(W), R=int(R),
                        init="A", t=t, P_esc=format(mean, ".17g"), lo=lo, hi=hi,
                        bound_type=kind, wall_s=format(wall, ".6g"), notes=notes))


def read_reference():
    with REFERENCE.open() as handle:
        return {(int(row["W"]), int(row["R"]), float(row["t"])): row for row in csv.DictReader(handle)}


def compact_envelopes(x, numeric, volume, grid=0.):
    finite_lo, finite_hi = probability_envelopes(x, numeric, 1.)
    lo, hi = probability_envelopes(x, up(numeric + volume), 1.)
    # Besides trace distance, use Lipschitz continuity of the projected norm.
    norm_lo = np.maximum(0., down(down(np.sqrt(finite_lo)) - volume))
    norm_hi = up(up(np.sqrt(finite_hi)) + volume)
    return (np.maximum(lo, down(down(norm_lo*norm_lo)-grid)),
            np.minimum(hi, up(up(norm_hi*norm_hi)+grid)))


def archive(W, R, t):
    paths = sorted(REFDIR.glob(f"W{W}_t{t}_4*.npz" if t == 64 else "W16_t256_7*.npz"))
    x, lo, hi, vols = [], [], [], []
    wall = cpu = 0.
    for p in paths:
        with np.load(p) as data:
            meta = json.loads(data["meta"].item())
            assert meta["audited"]
            ti = meta["times"].index(t)
            values = data["samples"][:, ti, list(m01.RADII).index(R)]
            volume = data["domain"][:, ti]
            if meta["compact"]:
                numeric = up(meta["tail_prob"][ti] + meta["round_prob"][ti])
                low, high = compact_envelopes(values, numeric, volume, W*t*2.**-49)
            else:
                a = 4 + W / 2
                degree = m01.choose_degree(a*t)
                coefficient = m01.coefficients([t], a, degree)[0]
                tail, rounded, _ = m01.arithmetic.local_allowance(a, W, t, coefficient)
                low, high = probability_envelopes(values, up(tail+rounded), 1.)
            x.extend(values)
            lo.extend(low)
            hi.extend(high)
            vols.extend(volume)
            wall += meta["wall_s"]
            cpu += meta["cpu_s"]
    assert x
    return tuple(map(np.array, (x, lo, hi, vols))) + (wall,cpu)


def width_summary(x, options):
    mu = f(np.mean(x))
    return {key: dict(lo=f(v[0]), hi=f(v[1]), width=f(v[1]-v[0]),
                      radius=max(mu-v[0], v[1]-mu))
            for key, v in options.items()}


def archived_analysis(ref):
    report = []
    draws = {}
    for W, R, t, label in ARCHIVE:
        x, lo, hi, volume, wall, cpu = archive(W, R, t)
        mean = f(x.mean())
        start = time.perf_counter()
        all_ci = intervals(x, lo, hi)
        post_time = time.perf_counter()-start
        notes = f"M01 same draws, n={len(x)}, delta={DELTA:g}; pointwise"
        for variant, ci in all_ci.items():
            n = notes
            if variant == "betting_cs":
                n += "; also simultaneous across sample prefixes of this cell"
            if variant == "clt":
                n += f"; normal diagnostic [{ci[0]:.10g},{ci[1]:.10g}], no coverage guarantee"
            output(W, R, t, "m01_"+variant, mean, wall+post_time, n, ci, variant == "clt")
        seq = []
        if label == "small" or W == 4 and R == 10:
            running = (0., 1.)
            for n in sorted(set([32, 64, 128, 256, len(x)])):
                if n > len(x):
                    continue
                single = intervals(x[:n], lo[:n], hi[:n], methods=("betting_cs",))["betting_cs"]
                running = max(running[0], single[0]), min(running[1], single[1])
                seq.append([n, f(single[0]), f(single[1]), f(running[0]), f(running[1])])
        report.append(dict(W=W, R=R, t=t, label=label, n=len(x), mean=mean,
                           std=f(x.std(ddof=1)), mean_volume=f(volume.mean()), cpu=cpu,
                           reference=ref[W,R,t]["P_esc"], published_lo=ref[W,R,t]["lo"],
                           published_hi=ref[W,R,t]["hi"], ci=width_summary(x, all_ci), seq=seq))
        draws[W,R,t] = x
    return report, draws


def rare_analysis(ref):
    report = []
    for path in sorted(Path(".").glob("rare_*.npz")):
        with np.load(path) as a:
            W, R, t = map(lambda k: int(a[k]), ("W", "R", "t"))
            support = escape_support(t, R)
            base = a["estimate0"]
            info = dict(W=W, R=R, t=t, n=len(base), L=int(a["L"]), K=int(a["K"]),
                        support=support, volume=f(a["volume"]),
                        reference=ref[W,R,t]["P_esc"], reference_se=ref[W,R,t]["stderr"],
                        quantiles=np.quantile(base, [.1, .5, .9, .99, .999]).tolist(),
                        maximum=f(base.max()), cancellation=f(np.max(a["difference0"])),
                        top_decile=f(np.sort(base)[-len(base)//10:].sum()/base.sum()))
            entries = []
            baseline_var = base.var(ddof=1)
            base_without_max = np.delete(base, np.argmax(base))
            for length in (0, 4, 11):
                s = str(length)
                x, lo = a["estimate"+s], a["lo"+s]
                U = support * (2 if length else 1)
                hi = np.minimum(U, a["hi"+s])
                tick = time.perf_counter()
                ci = intervals(x, lo, hi, U, methods=("betting_cs", "emp_bernstein"))
                post = time.perf_counter()-tick
                var = x.var(ddof=1)
                gain = baseline_var / var
                trim_gain = base_without_max.var(ddof=1)/np.delete(x,np.argmax(x)).var(ddof=1)
                wall, cpu = f(a["wall"+s]), f(a["cpu"+s])
                weight = a["weight"+s]
                notes = (f"n={len(x)}, U={U:.10g}, delta={DELTA:g} pointwise; betting valid across "
                         f"prefixes of this cell; iid; corridor_length={length}")
                for label, bracket in ci.items():
                    output(W, R, t, f"direct_LR{length}_{label}", x.mean(), wall+post, notes, bracket)
                entries.append(dict(length=length, mean=f(x.mean()), se=f(x.std(ddof=1)/math.sqrt(len(x))),
                                    gain=f(gain), cpu=cpu, cpu_gain=f(gain*a["cpu0"]/cpu),
                                    trim_gain=f(trim_gain), maximum=f(x.max()),
                                    weight_ess=f(weight.sum()**2 / (weight@weight) / len(x)),
                                    max_weight=f(weight.max()), ci=width_summary(x, ci)))
            report.append(dict(**info, methods=entries))
    return report


def deep_analysis(ref):
    rows = []
    for path in sorted(Path(".").glob("deep_*.npz")):
        with np.load(path) as a:
            W, R, t = int(a["W"]), int(a["R"]), f(a["t"])
            x = a["x"]
            n = len(x)
            support = f(a["U"])
            start = time.perf_counter()
            reported = intervals(x, a["lo"], a["hi"], support,
                                 methods=("betting_cs", "emp_bernstein"))
            wall = f(a["wall"]) + time.perf_counter()-start
            for name, result in reported.items():
                notes = (f"n={n}, U={support:.12g}, exterior-only arithmetic; delta={DELTA:g} "
                         "pointwise; betting simultaneous across prefixes of this cell")
                output(W, R, t, "projected_"+name, x.mean(), wall, notes, result)
            rows.append(dict(W=W, R=R, t=t, n=n, mean=f(x.mean()), se=f(x.std(ddof=1)/math.sqrt(n)),
                             reference=ref[W,R,t]["P_esc"], support=support, L=int(a["L"]), K=int(a["K"]),
                             amplitude=f(a["amplitude"]), volume=f(a["volume"]),
                             cpu=f(a["cpu"]), wall=wall, spread=f(np.mean(a["hi"]-a["lo"])),
                             ci=width_summary(x, reported)))
    return rows


def tail_analysis(rare):
    report = []
    for path in sorted(Path(".").glob("tails_*.npz")):
        wall_start = time.perf_counter()
        with np.load(path) as a:
            W, t = int(a["W"]), int(a["t"])
            base = next(r for r in rare if r["W"] == W and r["t"] == t)
            var = base["methods"][0]["se"]**2 * base["n"]
            chains, weights = a["chains"], a["weights"]
            means = np.sum(chains * weights, axis=1) / weights.sum(axis=1)
            tail = a["cut"]
            pool_weights = weights / weights.sum()
            share = [(x, f(np.sum(pool_weights * (chains > x))),
                      f(np.mean(a["pilot"] > x)), f(np.mean(chains > x)))
                     for x in tail[[6, 8, 9, 10, 11, 12]]]
            # Batch-means ESS for the ratio estimator's centred influence.
            influence = weights * (chains-means[:, None])
            quarter = influence.reshape(len(chains), 8, -1)
            batch_var = quarter.mean(axis=2).var(axis=1, ddof=1)
            iid_var = influence.var(axis=1, ddof=1)
            ess = np.minimum(chains.shape[1], 8*iid_var/np.maximum(batch_var, 1e-300))
            n_m = int(a["burn"] + a["count"])
            # Independent pilot cost amortized over each reported ensemble.
            pilot = len(a["pilot"])
            gain_m = var / ((n_m + pilot/len(means)) * means.var(ddof=1))
            split = a["split"]
            gain_s = var / ((split[:,2].mean()+pilot/len(split)) * split[:,0].var(ddof=1))
            info = dict(W=W, t=t, pilot=pilot, chains=len(chains), chain_length=int(a["count"]),
                        burn=int(a["burn"]), chain_min=f(means.min()), chain_max=f(means.max()),
                        chain_mean=f(means.mean()), chain_se=f(means.std(ddof=1)/math.sqrt(len(means))),
                        chain_acceptance=f(a["acceptance"].mean()), chain_gain=f(gain_m),
                        chain_ess=np.round(ess, 1).tolist(), maximum=f(chains.max()),
                        pilot_maximum=f(a["pilot"].max()), tail=share, split_levels=a["split_cut"].tolist(),
                        split_mean=f(split[:,0].mean()), split_tail=f(split[:,1].mean()),
                        split_se=f(split[:,0].std(ddof=1)/math.sqrt(len(split))),
                        split_replicates=len(split), split_evals=f(split[:,2].mean()),
                        split_gain=f(gain_s), split_zero=int(np.sum(split[:,1] == 0.)),
                        split_acceptance=f(split[:,3].sum()/split[:,4].sum()),
                        chain_cpu=f(a["chain_cpu"].sum()), split_cpu=f(a["split_cpu"]))
            report.append(info)
            for key in ("chain", "split"):
                cost = info[key+"_cpu"] + time.perf_counter()-wall_start
                output(W, 10, t, "multicanonical" if key == "chain" else "splitting",
                       info[key+"_mean"], cost, "exploratory replicate spread; no interval")
    return report


def conditional_analysis():
    report = []
    for path in sorted(Path(".").glob("conditional_*.npz")):
        with np.load(path) as a:
            n, W, t = len(a["raw"]), int(a["W"]), int(a["t"])
            raw, avg, coarse = (a[k] for k in ("raw", "avg", "coarse"))
            site = str(a["site"])
            q = int(a["nodes"])
            raw_v, fine_v = raw.var(ddof=1), avg.var(ddof=1)
            potential = f(raw_v/fine_v)
            fine_gain = f(potential * a["raw_time"]/a["fine_time"])
            coarse_gain = f(raw_v / coarse.var(ddof=1) * a["raw_time"]/a["coarse_time"])
            change = f((coarse-avg).mean())
            ci = intervals(avg, a["lo"], a["hi"], f(a["U"]), methods=("betting_cs",))["betting_cs"]
            report.append(dict(W=W, t=t, site=site, n=n, q=q, potential=potential,
                               gain=fine_gain, cheap_gain=coarse_gain, exact_gain_per_solve=potential/q,
                               analytic_error=f(a["quadrature_bound"]), cheap_shift=change,
                               paired_se=f((coarse-avg).std(ddof=1)/math.sqrt(n)),
                               solve_se=f(avg.std(ddof=1)/math.sqrt(n)), mean=f(avg.mean()),
                               time=f(a["fine_time"]), lo=f(ci[0]), hi=f(ci[1])))
            output(W, 10, t, f"rao_blackwell_{site}", avg.mean(), f(a["fine_time"]),
                   f"n={n}, q={q}; delta={DELTA:g} pointwise, time-uniform across sample prefixes",
                   ci)
    return report


def pilot_analysis():
    pilot = []
    for p in sorted(Path(".").glob("pilot_*.npz")):
        with np.load(p) as a:
            pilot.append(dict(W=int(a["W"]), L=int(a["L"]), times=a["times"].tolist(),
                              error=a["domain"].mean(axis=0).tolist(),
                              max_error=a["domain"].max(axis=0).tolist(),
                              paired_samples=a["samples"].tolist(),
                              n=len(a["samples"]), cpu=f(a["cpu"]), wall=f(a["wall"]),
                              K=int(a["K"]), step=int(a["step"])))
    for row in pilot:
        outer = max((d for d in pilot if d["W"] == row["W"]), key=lambda d: d["L"])
        change = np.asarray(row["paired_samples"])-np.asarray(outer["paired_samples"])
        row["paired_max_drift"] = np.max(np.abs(change), axis=0).tolist()
    return pilot


def compact_analysis(prefix, planned):
    files = sorted(Path(".").glob(f"{prefix}_*.npz"))
    if not files:
        return [], {}
    data = [np.load(p) for p in files]
    first = data[0]
    W, L = int(first["W"]), int(first["L"])
    numeric, times, K = first["numeric"], first["times"], int(first["K"])
    x = np.concatenate([a["samples"] for a in data])
    volume = np.concatenate([a["domain"] for a in data])
    wall, cpu = sum(f(a["wall"]) for a in data), sum(f(a["cpu"]) for a in data)
    recent = data[len(data)//2:]
    recent_rate = sum(f(a["cpu"]) for a in recent) / sum(len(a["samples"]) for a in recent)
    step = int(first["step"])
    report = []
    pairs = []
    with np.load(f"pilot_{W}_{LONG_L}.npz") as a:
        pilot_times = a["times"].tolist()
        pilot_deviation = a["samples"].std(axis=0, ddof=1)
    for i, t in enumerate(times):
        n = len(x)
        group = x[:,i]
        lo, hi = compact_envelopes(group, numeric[i], volume[:,i], W*int(t)*2.**-49)
        pairs.append((lo, hi))
        start = time.perf_counter()
        pilot_index = pilot_times.index(t) if t in pilot_times else -1
        slope = math.sqrt(-2*LOG_ALPHA/planned) / max(1e-4,pilot_deviation[pilot_index])
        ci = intervals(group, lo, hi, methods=(*METHODS, "betting_pilot_cs"), pilot_slope=slope)
        post = time.perf_counter()-start
        seq = []
        running = (0.,1.)
        for k in sorted(set([64, 128, 256, 512, 1024, 1536, n])):
            if k > n:
                continue
            bounds = intervals(group[:k], lo[:k], hi[:k], methods=("betting_cs",))["betting_cs"]
            running = max(running[0], bounds[0]), min(running[1], bounds[1])
            seq.append([k, f(bounds[0]), f(bounds[1]), f(running[0]), f(running[1])])
        for method, bracket in ci.items():
            notes = (f"n={n}, L={L}, K={K}, slab={step}, delta={DELTA:g} pointwise; "
                     f"mean volume error {volume[:,i].mean():.4g}; binary64/grid <={numeric[i]:.4g}")
            if method in ("betting_cs", "betting_pilot_cs"):
                notes += "; time-uniform across sample prefixes within this cell"
            if method == "betting_pilot_cs":
                notes += f"; independent-pilot fixed slope {slope:.7g}"
            if method == "clt":
                notes += f"; CLT diagnostic interval [{bracket[0]:.8g},{bracket[1]:.8g}]"
            label = "compact_" if prefix == "long" else "far_compact_"
            output(W, 3, int(t), label+method, group.mean(), wall+post, notes,
                   bracket, method == "clt")
        report.append(dict(W=W, R=3, t=int(t), n=n, L=L, K=K, h=step,
                           mean=f(group.mean()), std=f(group.std(ddof=1)),
                           volume=f(volume[:,i].mean()), max_volume=f(volume[:,i].max()),
                           volume_above_002=int(np.count_nonzero(volume[:,i] > .02)),
                           top_volume_share=f(np.max(volume[:,i])/np.sum(volume[:,i])),
                           numeric=f(numeric[i]), cpu=cpu, wall=wall, slope=slope,
                           recent_cpu_per_draw=recent_rate,
                           ci=width_summary(group, ci), seq=seq))
    for a in data:
        a.close()
    l0,h0 = pairs[-2]
    l1,h1 = pairs[-1]
    sample = x[:,-1]-x[:,-2]
    pl = np.maximum(0., down(down(down(l1-h0)+1.)*.5))
    ph = np.minimum(1., up(up(up(h1-l0)+1.)*.5))
    lo, hi = intervals((sample+1.)*.5, pl, ph, methods=("betting_cs",))["betting_cs"]
    paired = dict(mean=f(sample.mean()), lo=f(down(2*lo-1.)), hi=f(up(2*hi-1.)),
                  n=len(sample), begin=int(times[-2]), end=int(times[-1]))
    return report, paired


def combined_compact(long, far):
    """Bet on an independent sequence with a deterministic change in the error enclosure."""
    if not long or not far:
        return {}
    target = long[-1]
    W, R, t = target["W"], target["R"], target["t"]
    values, lower, upper = [], [], []
    wall = 0.
    for kind in ("long", "far"):
        paths = sorted(Path(".").glob(f"{kind}_*.npz"))
        if kind == "long":
            paths = paths[:LONG_PLAN_SHARDS]
        for path in paths:
            with np.load(path) as a:
                i = a["times"].tolist().index(t)
                x = a["samples"][:, i]
                lo, hi = compact_envelopes(x, a["numeric"][i], a["domain"][:, i], W*t*2.**-49)
                values.extend(x)
                lower.extend(lo)
                upper.extend(hi)
                wall += f(a["wall"])
    x, lo, hi = map(np.array, (values, lower, upper))
    ci = intervals(x, lo, hi, methods=("betting_cs", "betting_pilot_cs"), pilot_slope=target["slope"])
    for name, bracket in ci.items():
        notes = (f"n={len(x)} independent L={target['L']} and L={far[-1]['L']} draws; "
                 f"delta={DELTA:g} pointwise, time-uniform across combined sample prefixes")
        output(W, R, t, "combined_compact_"+name, x.mean(), wall, notes, bracket)
    return dict(W=W, R=R, t=t, n=len(x), mean=f(x.mean()), ci=width_summary(x, ci))


def refined_far_analysis(far):
    """Intersect the two valid enclosures where the boundary-triggered replay ran."""
    if not far:
        return []
    originals = sorted(Path(".").glob("far_*.npz"))
    repairs = {p.stem.split("_")[-1]: p for p in Path(".").glob("refined_*.npz")}
    if not repairs:
        return []
    summary = []
    for j, spec in enumerate(far):
        x, lower, upper, domains = [], [], [], []
        added_cpu, added_wall = 0., 0.
        n_refined = 0
        W, R, t = spec["W"], spec["R"], spec["t"]
        grid = W*t*2.**-49
        for p in originals:
            with np.load(p) as data:
                v = data["samples"][:,j]
                d = data["domain"][:,j]
                lo, hi = compact_envelopes(v, data["numeric"][j], d, grid)
                key = p.stem.split("_")[-1]
                if key in repairs:
                    with np.load(repairs[key]) as update:
                        mask = update["selected"]
                        new_value, new_domain = update["samples"][:,j], update["domain"][:,j]
                        new_lo, new_hi = compact_envelopes(new_value, update["numeric"][j], new_domain, grid)
                        v[mask] = new_value
                        lo[mask] = np.maximum(lo[mask], new_lo)
                        hi[mask] = np.minimum(hi[mask], new_hi)
                        d[mask] = np.minimum(d[mask], new_domain)
                        n_refined += int(mask.sum())
                        added_cpu += f(update["cpu"])
                        added_wall += f(update["wall"])
                assert np.all(lo <= hi)
                x.extend(v)
                lower.extend(lo)
                upper.extend(hi)
                domains.extend(d)
        values, lo, hi = map(np.array, (x, lower, upper))
        ci = intervals(values, lo, hi, methods=("betting_cs", "betting_pilot_cs"), pilot_slope=spec["slope"])
        notes = (f"n={len(x)}, {n_refined} replays at L={FAR_REPAIR_L}; same disorder on overlap; "
                 f"trigger d(t_final)>{FAR_REPAIR_TRIGGER}; delta={DELTA:g} pointwise, "
                 "valid across sample prefixes of the fixed replay policy")
        for name, bracket in ci.items():
            output(W, R, t, "refined_far_"+name, values.mean(), spec["wall"]+added_wall, notes, bracket)
        summary.append(dict(W=W, R=R, t=t, n=len(x), expanded=n_refined, L=FAR_REPAIR_L,
                            trigger=FAR_REPAIR_TRIGGER, mean=f(values.mean()),
                            volume=f(np.mean(domains)), cpu=added_cpu, ci=width_summary(values,ci)))
    return summary


def proxy_analysis():
    report = []
    for p in sorted(Path(".").glob("proxy_*.npz")):
        with np.load(p) as a:
            W, t = int(a["W"]), int(a["t"])
            n = len(a["x"])
            train = n // 4
            x, z = a["x"], a["pred"]
            slopes = np.cov(np.column_stack((x[:train], z[:train])).T)[0,1:] / z[:train].var(axis=0, ddof=1)
            residual = x[train:,None] - slopes * z[train:]
            residual_var = residual.var(axis=0, ddof=1)
            actual_var = x[train:].var(ddof=1)
            costs, orig_cpu = a["costs"], f(a["baseline_cpu"])
            proxy_var = z[train:].var(axis=0, ddof=1)
            gain = orig_cpu * actual_var / (np.sqrt((orig_cpu+costs)*residual_var)
                                            + np.sqrt(costs*slopes**2*proxy_var))**2
            corr = np.corrcoef(np.column_stack((x[train:], z[train:])).T)[0,1:]
            beta = f(slopes[-1])
            cal = a["calibration"]
            center = residual[:,-1].mean() + beta * cal.mean()
            calibration_var = beta**2 * cal.var(ddof=1)/len(cal)
            actual_gain = (orig_cpu * actual_var / ((residual_var[-1]/len(residual) + calibration_var)
                           * ((orig_cpu+costs[-1])*n+f(a["calibration_cpu"]))))
            xlo, xhi = compact_envelopes(
                x[train:], f(a["numeric"]), a["domain"][train:], W*t*2.**-49
            )
            prod = beta*z[train:,-1]
            lower = min(0., -beta)
            span = f(up(1. + abs(beta)))
            lo = np.maximum(0., down(down(down(xlo-up(prod))-lower)/span))
            hi = np.minimum(1., up(up(up(xhi-down(prod))-lower)/span))
            mid = (residual[:,-1]-lower)/span
            side_risk = arb(1)/4000
            residual_ci = intervals(mid, lo, hi, methods=("betting_cs",),
                                    betting_alpha=side_risk)["betting_cs"]
            proxy_ci = intervals(cal, cal, cal, methods=("betting_cs",),
                                 betting_alpha=side_risk)["betting_cs"]
            plain_ci = intervals(x[train:], xlo, xhi, methods=("betting_cs",))["betting_cs"]
            pl, ph = sorted(beta * np.array(proxy_ci))
            ci = (max(0., down(down(lower+down(span*residual_ci[0]))+down(pl))),
                  min(1., up(up(lower+up(span*residual_ci[1]))+up(ph))))
            main = dict(W=W, t=t, n=n, train=train, calibration=len(cal), correlations=corr.tolist(),
                        opt_gain=gain.tolist(), actual_gain=f(actual_gain), cost=costs.tolist(),
                        beta=beta, estimate=f(center), ci=list(map(f,ci)),
                        plain_width=f(plain_ci[1]-plain_ci[0]),
                        width_ratio=f((ci[1]-ci[0])/(plain_ci[1]-plain_ci[0])))
            report.append(main)
            notes = (f"coarse L=10; disjoint pilot n={train}; n={n-train} residuals, "
                     f"n={len(cal)} proxy-only; 99.9% pointwise from two half-budget intervals")
            output(W, 3, t, "coarse_cv", center, n*(orig_cpu+costs[-1])+f(a["calibration_cpu"]),
                   notes, ci)
    return report


def nominal_pass(x, n, epsilon, method):
    """Fixed empirical-distribution projection; n is hypothetical, not a resample."""
    for y in (x, 1-x):
        s = y.mean()
        m = s - epsilon
        if m <= 0.:
            continue
        if method == "clt":
            passed = norm.isf(DELTA/2)*x.std(ddof=1)/math.sqrt(n) <= epsilon
        elif method == "hoeffding":
            passed = math.sqrt(-LOG_ALPHA/(2*n)) <= epsilon
        elif method == "emp_bernstein":
            q = math.log(4/DELTA)
            passed = math.sqrt(2*q/n)*x.std(ddof=1) + 7*q/(3*(n-1)) <= epsilon
        elif method == "kl":
            passed = n*(s*math.log(s/m)+(1-s)*math.log((1-s)/(1-m))) >= -LOG_ALPHA
        elif method == "bentkus":
            j = math.floor(n*s)
            frac = n*s-j
            low = binom.logsf(j-1,n,m)
            high = binom.logsf(j,n,m)
            passed = 1 + (1-frac)*low + (frac*high if frac else 0) <= LOG_ALPHA
        elif method == "anderson":
            # Use explicit DKW for very large hypothetical n. Exact for actual data.
            eps = math.sqrt(-LOG_ALPHA/(2*n))
            sx = np.sort(y)
            cumulative = np.arange(len(y))/len(y)
            edges = np.diff(np.r_[0,sx])
            passed = np.sum(edges*np.maximum(0,1-cumulative-eps)) >= m
        elif method == "betting_cs":
            c = np.array(FRACTIONS)[:,None]
            score = logsumexp(LOG_PRIORS+n*np.log(1-c+c*y/m).mean(axis=1))
            passed = score >= -LOG_ALPHA
        else:
            raise ValueError(method)
        if not passed:
            return False
    return True


def needed(x, epsilon, method):
    n = 2
    while not nominal_pass(x, n, epsilon, method):
        n *= 2
    lower = n//2
    while lower+1 < n:
        mid = (lower+n)//2
        if nominal_pass(x, mid, epsilon, method):
            n = mid
        else:
            lower = mid
    return n


def projection(draws, long, far, pilot, timing):
    rare = draws[16,10,256]
    anchored = rare*(.003/rare.mean())
    forecasts = {m: [needed(draws[4,10,64], .01, m), needed(anchored,.01,m),
                     needed(anchored,.0003,m)] for m in METHODS}
    projections = []
    radius_fits = []
    target = .01
    volume_target = .001
    for W in (4, 8, 16):
        data = np.array(draws[W,3,64])
        if W == 16 and long:
            paths = sorted(Path(".").glob("long_*.npz"))
            data = np.concatenate([np.load(p)["samples"][:,-1] for p in paths])
        n_base = needed(data, target, "betting_cs")
        n_compact = needed(data, target-volume_target, "betting_cs")
        # From paired radii fit the short-range exponential decay at each pilot time.
        pilots = sorted([d for d in pilot if d["W"] == W], key=lambda d: d["L"])
        times = pilots[-1]["times"]
        needed_radii = []
        for j, t in enumerate(times):
            # Use the outer two radii where the capped Duhamel errors are informative.
            s, q = pilots[-2:]
            e1, e2 = s["error"][j], q["error"][j]
            if e1 > e2 and e2 > 0 and e1 < 0.99:
                den = math.log(e1/e2) / (q["L"]-s["L"])
                needed_radii.append([t, max(3., q["L"] + math.log(e2/volume_target)/den)])
        last_t = needed_radii[-1][0]
        last_r = needed_radii[-1][1]
        radius_fits.append(dict(W=W, observed=needed_radii))
        exact_anchor = next(d for d in timing if d["W"] == W and d["t"] == 128)
        compact_anchor = pilots[-1]
        compact_cpu = compact_anchor["cpu"] / compact_anchor["n"] / max(compact_anchor["times"])
        if W == 16 and long:
            compact_cpu = long[-1]["recent_cpu_per_draw"] / long[-1]["t"]
            compact_anchor = {"L": long[-1]["L"]}
        m01_cpu = 0.
        m01_count = 0
        for path in sorted(REFDIR.glob(f"W{W}_t64_4*.npz")):
            with np.load(path) as a:
                meta = json.loads(a["meta"].item())
                m01_cpu += meta["cpu_s"]
                m01_count += len(a["samples"])
        m01_degree = m01.choose_degree((4+W/2)*64)
        for t in (1000, 10000):
            anchor_rate = compact_cpu
            anchor_L = compact_anchor["L"]
            n_draws, n_compact_draws = n_base, n_compact
            if W == 16:
                h0, l0 = needed_radii[0]
                log_slope = (last_r-l0)/math.log(last_t/h0)
                radius = math.ceil(last_r+log_slope*math.log(t/last_t))
                radius = max(radius, anchor_L)
                if far and t == far[-1]["t"]:
                    late = far[-1]
                    anchor_rate = late["cpu"]/late["n"]/t
                    anchor_L = late["L"]
                    inner, outer = pilots[-2:]
                    decay = math.log(inner["error"][-1]/outer["error"][-1])/(outer["L"]-inner["L"])
                    radius = max(radius, math.ceil(anchor_L + math.log(late["volume"]/volume_target)/decay))
                    far_data = np.concatenate([np.load(p)["samples"][:,-1]
                                               for p in sorted(Path(".").glob("far_*.npz"))])
                    n_draws = needed(far_data, target, "betting_cs")
                    n_compact_draws = needed(far_data, target-volume_target, "betting_cs")
            else:
                radius = math.ceil(last_r * math.sqrt(t/last_t))
            K = m01.choose_degree((4+W/2)*t)
            L = choose_L(3, t, 1e-15)
            exact_L = m01.local_half_width(K)
            cpu_m01 = m01_cpu / m01_count * (K/m01_degree)**3
            u = 2.**-53
            recurrence = (6*8*u/(1-8*u))*K*(K+1)/2
            operations = (16*K+64)*u
            amplitude = math.sqrt(2*(K+1)) * (
                recurrence + operations/(1-operations)*(1+recurrence)
            )
            cpu_local = exact_anchor["cpu"] * (K/exact_anchor["K"]) * ((2*L+1)/(2*exact_anchor["L"]+1))**2
            cpu_compact = anchor_rate * t * ((2*radius+1)/(2*anchor_L+1))**2
            cpu_m01 = m01_cpu/m01_count*(K/m01_degree)**3
            exact_L = m01.local_half_width(K)
            projections.append(dict(W=W, t=t, n=n_draws, compact_n=n_compact_draws, local_K=K, local_L=L,
                                    compact_L=radius, local_cpu=cpu_local, compact_cpu=cpu_compact,
                                    local_gib=6*8*(2*L+3)**2 / 2**30,
                                    compact_gib=12*8*(2*radius+3)**2 / 2**30,
                                    m01_gib=4*8*(2*exact_L+3)**2 / 2**30,
                                    m01_s=cpu_m01, m01_hours=n_draws*cpu_m01/3600,
                                    worst_roundoff_scale=(2+amplitude)*amplitude,
                                    local_hours=n_draws*cpu_local/3600,
                                    compact_hours=n_compact_draws*cpu_compact/3600))
    return forecasts, projections, radius_fits


def core_frontier(draws, timing):
    rows = []
    for W in (1, 2, 4, 8, 16):
        for R in (0, 3, 10):
            x = draws.get((W,R,64))
            if x is None:
                # This extrapolation uses stored sample shapes, without recomputing an error audit.
                x = np.concatenate([
                    np.load(p)["samples"][:,0,list(m01.RADII).index(R)]
                    for p in sorted(REFDIR.glob(f"W{W}_t64_4*.npz"))
                ])
            n = needed(x, .01, "betting_cs")
            n_milli = needed(x, .001, "betting_cs")
            local = [d for d in timing if d["W"] == W]
            hours = {s["t"]: n*s["cpu"]/3600 for s in local}
            fine_cpu = next(s["cpu"] for s in local if s["t"] == 64)
            rows.append(dict(W=W, R=R, n=n, whole=hours, n_milli=n_milli,
                             milli_hours=n_milli*fine_cpu/3600))
    return rows


if __name__ == "__main__":
    reference = read_reference()
    archives, draws = archived_analysis(reference)
    rare = rare_analysis(reference)
    deep = deep_analysis(reference)
    tails = tail_analysis(rare)
    conditional = conditional_analysis()
    pilot = pilot_analysis()
    long, paired = compact_analysis("long", LONG_N*LONG_PLAN_SHARDS)
    far, paired_far = compact_analysis("far", FAR_N*FAR_SHARDS)
    refined = refined_far_analysis(far)
    combined = combined_compact(long, far)
    proxy = proxy_analysis()
    timing = json.loads(Path("local_timing.json").read_text())
    forecast, extrapolation, radius_fits = projection(draws, long, far, pilot, timing)
    identities = {(r["variant"], r["W"], r["R"], r["t"]) for r in RESULTS}
    assert len(identities) == len(RESULTS)
    for row in RESULTS:
        if row["bound_type"] == "rigorous-probabilistic":
            assert 0. <= row["lo"] <= row["hi"] <= 1., row
        else:
            assert row["lo"] == row["hi"] == ""
    with Path("results.csv").open("w") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(RESULTS)
    Path("analysis.json").write_text(json.dumps(dict(archives=archives, rare=rare, deep=deep,
        tails=tails, conditional=conditional, long=long, far=far, refined=refined,
        pilot=pilot, paired=paired,
        paired_far=paired_far, combined=combined, proxy=proxy,
        timing=timing, forecast=forecast, extrapolation=extrapolation,
        radius_fits=radius_fits, core_frontier=core_frontier(draws,timing),
        validation=json.loads(Path("validation.json").read_text())), indent=2) + "\n")
