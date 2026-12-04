"""Summarize estimates and regenerate the benchmark report from the saved runs."""
import csv
from fractions import Fraction
import json
from time import perf_counter

import numpy as np

from experiment import (HERE, BENCH, CALIBRATION, DYNAMICS, FIT_TIMES, TIMES, RADII,
                        CHAIN_ROOT, load_dynamics, coefficients, se)
from abel import reference_floor
from inference import (LATE_FIT, LENGTH_VARIANTS, forecast, late_fit_summary, length_data,
                       reference_values, size_allowance, volume_summary, xi_samples)

METHOD = "M22_infinite_time"
TARGETS = (4, 8, 16)
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")


def pretty(value, digits=4):
    formatted = f"{value:.{digits}f}"
    return formatted[1:] if formatted.startswith("-") and float(formatted) == 0 else formatted


def pm(value, error, digits=4):
    return f"{pretty(value, digits)} ± {pretty(error, digits)}"


def markdown_table(headers, values):
    return "\n".join(
        ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
        + ["| " + " | ".join(str(entry) for entry in row) + " |" for row in values]
    )


def csv_file(path, rows, header=None):
    if header is None:
        header = list(rows[0])
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=header, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def result(variant, w, r, value, note, wall, t="inf", kind="a-posteriori-estimate", lo="", hi=""):
    return dict(method=METHOD, variant=variant, dist="uniform", W=w, R=r, init="A",
                t=t, P_esc="" if value is None else f"{value:.12g}", lo=lo, hi=hi,
                bound_type=kind, wall_s=f"{wall:.6g}", notes=note)


def rigorous_floor(w):
    exact = Fraction(192, 504+4*w*w)
    power = 10**15
    lower = exact.numerator*power//exact.denominator
    return f"0.{lower:015d}"


def time_means_and_fits(w, dynamics, reference):
    small, large, n, _, last = DYNAMICS[w]
    times = TIMES[TIMES <= last]
    groups = {}
    diagnostics, result_rows = [], []
    where = {t: j for j, t in enumerate(times)}
    for index, r in enumerate(RADII):
        high, low = dynamics["high"][:, index], dynamics["low"][:, index]
        full_mean, full_se = high.mean(axis=0), se(high)
        delta, delta_se = (high-low).mean(axis=0), se(high-low)
        # Lock training to even indexed draws, and test using the other draws.
        train, test = high[::2], high[1::2]
        test_low = low[1::2]
        test_mean, test_se = test.mean(axis=0), se(test)
        test_volume = abs((test-test_low).mean(axis=0)) + 2*se(test-test_low)
        for t, mean, std, d, dse in zip(times, full_mean, full_se, delta, delta_se):
            note = f"N={n}; L={large} minus L={small} paired change={d:+.5g}, SE={dse:.5g}; sampling SE={std:.5g}"
            result_rows.append(result(f"chebyshev_L{large}", w, r, mean, note, dynamics["wall"].sum(), t=t))
        groups[r] = dict()
        windows = [("M01", FIT_TIMES, 64), ("own", FIT_TIMES, 64), ("own", LATE_FIT, 256)]
        reference_late = np.array([64, 128, 256])
        if all((w, r, t) in reference for t in reference_late):
            windows.append(("M01", reference_late, 256))
        for source, fit_times, cutoff in windows:
            horizon = np.array([t for t in (128, 256, 512, 1024, 2048) if cutoff < t <= last])
            if source == "M01":
                # Use M01 as the independent validation source wherever it has a point.
                training_ref = [reference[w, r, t] for t in fit_times]
                fit_mean = np.asarray([ref["mean"] for ref in training_ref])
                fit_se = np.asarray([ref["se"] for ref in training_ref])
                block = None
            else:
                block = train[:, [where[t] for t in fit_times]]
                fit_mean, fit_se = block.mean(axis=0), se(block)
            t0 = perf_counter()
            fits = forecast(source, w, r, fit_times, fit_mean, fit_se, horizon, block)
            wall = perf_counter()-t0
            for fit in fits:
                exact_ref_used = 0
                for pos, t in enumerate(horizon):
                    reference_row = reference.get((w, r, t)) if source == "M01" else None
                    if reference_row:
                        observed, err = reference_row["mean"], reference_row["se"]
                        validation_kind = "M01"
                        exact_ref_used += 1
                        measured_lo, measured_hi = reference_row["lo"], reference_row["hi"]
                        volume = ""
                    else:
                        observed, err = test_mean[where[t]], test_se[where[t]]
                        validation_kind = f"own holdout L={large}"
                        measured_lo, measured_hi = "", ""
                        volume = test_volume[where[t]]
                    diagnostics.append(dict(
                        W=w, R=r, training=source, cutoff=cutoff, law=fit["shape"],
                        lognormal_gamma=fit["gamma"], weighted_training_loss=fit["loss"],
                        t=int(t), forecast=fit["predictions"][pos], observed=observed,
                        observed_se=err, observed_lo=measured_lo, observed_hi=measured_hi,
                        observed_volume_indicator=volume, validation_source=validation_kind,
                        t_pred_lo=fit["t_interval"][0, pos], t_pred_hi=fit["t_interval"][1, pos],
                        plateau=fit["plateau"], plateau_boot_lo=fit["p_interval"][0],
                        plateau_boot_hi=fit["p_interval"][1],
                    ))
                note = (f"fit through t={cutoff}; {source}; conditional bootstrap range "
                        f"[{fit['p_interval'][0]:.6g}, {fit['p_interval'][1]:.6g}]; "
                        f"{exact_ref_used} M01 validation times")
                result_rows.append(result(
                    f"tail_{source}_{cutoff}_{fit['shape']}", w, r, fit["plateau"], note, wall,
                    kind="heuristic",
                ))
            groups[r][(source, cutoff)] = (fits, horizon)
        groups[r]["summary"] = (full_mean, full_se, delta, delta_se, test_mean, test_se)
    return times, groups, diagnostics, result_rows


def length_summary():
    table, work = [], []
    for w in (16, 12, 10, 8, 4):
        data = length_data(w)
        xi = data["lengths"]
        tau = xi[:, 3:]
        accepted = (xi[:, 2]/32 <= 0.8) & (np.max(tau, axis=1)/np.min(tau, axis=1) <= 1.5)
        index = np.argmin(abs(abs(data["dos"].ravel())[:, None] - data["energies"]), axis=1)
        saturated = accepted[index].mean()
        effective = [xi_samples(data, column, "scalar")[0] for column in LENGTH_VARIANTS.values()]
        table.append((w, f"{xi[0,2]:.2f}", f"{xi[0,2]/32:.2f}", f"{effective[0]:.2f}",
                      f"{min(effective):.2f}–{max(effective):.2f}", f"{saturated:.1%}"))
        work.append((float(data["wall"]), float(data["cpu"])))
    return table, work


def plot_diagnostics(volumes, scaling, time_tables):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 3, figsize=(14, 4.0), layout="constrained")
    colors = {4: "#894e15", 8: "#2852a1", 16: "#26744d"}
    for w in TARGETS:
        levels = volumes[w]
        axes[0].errorbar([v["high"] for v in levels], [v["center"][10] for v in levels],
                         yerr=[v["se"][10] for v in levels],
                         marker="o", markersize=4, color=colors[w], label=f"W = {w}")
        times, groups = time_tables[w]
        mean, err, _, _, _, _ = groups[10]["summary"]
        axes[2].errorbar(times, mean, yerr=err, marker="o", markersize=3,
                         color=colors[w], label=f"W = {w}")
        plateau = levels[-1]["center"][10]
        axes[2].axhline(plateau, color=colors[w], linestyle=":", linewidth=1)
    axes[0].set(xlabel="Dirichlet half-width L", ylabel="Escape plateau at R = 10")
    axes[0].legend(frameon=False)
    cells = [(w, int(r)) for w in (4, 8) for r in RADII[1:]]
    for j, (w, r) in enumerate(cells):
        idx = [3, 10].index(r)
        p = scaling["summary"][str(w)]
        axes[1].errorbar(j-0.09, p["point"][idx], yerr=p["indicator"][idx],
                         fmt="o", color="#6e338a", label="Locked prediction" if j == 0 else None)
        level = volumes[w][-1]
        axes[1].errorbar(j+0.09, level["center"][r], yerr=level["se"][r], fmt="s",
                         color="#444444", label="Largest finite box" if j == 0 else None)
    axes[1].set_xticks(range(len(cells)), [f"W={w}\nR={r}" for w, r in cells])
    axes[1].set(ylabel="Escape plateau")
    axes[1].legend(frameon=False, loc="lower left")
    axes[2].set(xlabel="Time t", ylabel="Escape at R = 10", xscale="log")
    axes[2].legend(frameon=False)
    fig.savefig(HERE / "diagnostics.png", dpi=170)
    plt.close(fig)


def create():
    result_rows, sizes, comparisons, temporal_csv = [], [], [], []
    volumes = {w: volume_summary(w) for w in (*CALIBRATION, 8, 4)}
    scaling = json.loads((HERE / "data" / "scaling_locked.json").read_text())
    reference = reference_values()
    validation = json.loads((HERE / "data" / "validation.json").read_text())
    lengths, length_work = length_summary()
    table, machine, hypotheses, holdouts, late, deficits, convergence = [], [], [], [], [], [], []
    time_tables = {}
    extra_late, reference_checks = [], []
    total_production_wall = validation["wall"] + sum(x[0] for x in length_work)
    total_production_cpu = sum(x[1] for x in length_work)
    for w, stages in volumes.items():
        end = stages[-1]
        total_production_wall += end["accumulated_wall"]
        total_production_cpu += sum(stage["cpu"] for stage in stages)
        vol_indicator = size_allowance(stages)
        for v in stages:
            row = [w, v["low"], v["high"], v["n"]]
            for r in RADII:
                if v["low"]:
                    row.append(pm(v["change"][r], v["change_se"][r], 5))
                else:
                    row.append(pm(v["center"][r], v["se"][r], 5))
            sizes.append(row)
            for r in range(len(end["center"])):
                comparisons.append(dict(
                    W=w, R=r, L_low=v["low"], L_high=v["high"], n=v["n"],
                    mean=v["center"][r], se=v["se"][r], change=v["change"][r],
                    change_se=v["change_se"][r], abs_change=v["abs_change"][r],
                    abs_change_se=v["abs_se"][r], direct=v["direct"][r], direct_se=v["direct_se"][r],
                    median_reduce_s=v["timing"][0], median_tridiagonal_s=v["timing"][1],
                    median_backtransform_s=v["timing"][2], stage_wall_s=v["wall"],
                ))
        for r in RADII if w in TARGETS else np.arange(len(end["center"])):
            center, error = end["center"][r], 2*end["se"][r]+vol_indicator[r]
            direction = end["change"][r]
            label = f"matched-box ED, L={end['high']}"
            grade = "plausible"
            kind = "a-posteriori-estimate"
            variant = f"matched_ED_L{end['high']}"
            note = (f"SE={end['se'][r]:.6g}; size indicator={vol_indicator[r]:.6g}; "
                    f"last paired change={direction:+.6g}")
            result_rows.append(result(variant, w, r, center, note, end["accumulated_wall"]))
            if w == 4:
                grade = "guess"
                if r > 0:
                    i = [3, 10].index(r)
                    p = scaling["summary"]["4"]
                    center = p["point"][i]
                    # Add the observed recent matched ED drift as evidence the comparison
                    # has not reached the target length scale.
                    error = p["indicator"][i] + vol_indicator[r]
                    label = "energy-mixed scaling"
                    note = "locked prediction with unresolved finite-volume sensitivity"
                    kind = "heuristic"
            if w == 8 and vol_indicator[r] > 0.04:
                grade = "guess"
            if w in TARGETS:
                table.append((w, r, pm(center, error, 4), label, grade))
                result_rows.append(result("headline", w, r, center,
                                          f"{label}; grade={grade}; uncertainty ~{error:.5g}; {note}",
                                          end["accumulated_wall"], kind=kind))
        machine.append((w, end["high"], *(f"{t:.2f}" for t in end["timing"]),
                        f"{end['accumulated_wall']:.1f}", f"{sum(x['cpu'] for x in stages):.1f}"))

    for w in TARGETS:
        result_rows.append(result("M11_return_moment_floor", w, 0, None,
                                  "Exact one-sided bound on the dephased infinite-lattice escape",
                                  0, kind="rigorous", lo=rigorous_floor(w), hi="1"))
    abel_floors = {}
    for w in TARGETS:
        certified = reference_floor(w)
        abel_floors[w] = certified
        result_rows.append(result(
            "abel_M01_angular_floor", w, 0, None,
            f"Abel mean time T={certified['T']}; union-bound delta={certified['delta']}; M01 hypotheses",
            certified["wall"], kind="rigorous-probabilistic", lo=certified["lo"], hi="1",
        ))
    for w in (4, 8):
        end = volumes[w][-1]
        mixed = scaling["summary"][str(w)]
        scalar = next(v for v in scaling["variants"] if v["mode"] == "scalar" and v["length"] == "strip32")
        for i, r in enumerate((3, 10)):
            p, err, scalar_p = mixed["point"][i], mixed["indicator"][i], scalar["predictions"][str(w)][i]
            measured, error = end["center"][r], end["se"][r]
            hypotheses.append((w, r, pretty(scalar_p), pm(p, err), end["high"], pm(measured, error),
                               f"{p-measured:+.4f}"))
            for tag, estimate in (("scale_scalar", scalar_p), ("scale_energy_mixed", p)):
                result_rows.append(result(tag, w, r, estimate,
                                          f"locked using W=16,12,10; energy-mixed model diagnostic ±{err:.5g}",
                                          scaling["fit_wall"], kind="heuristic"))

    largest = {}
    for w in TARGETS:
        data = load_dynamics(w)
        times, groups, diagnostic, rows = time_means_and_fits(w, data, reference)
        result_rows.extend(rows)
        temporal_csv.extend(diagnostic)
        time_tables[w] = times, groups
        total_production_wall += data["wall"].sum()
        total_production_cpu += data["cpu"].sum()
        end = volumes[w][-1]
        for j, r in enumerate(RADII):
            selected = [d for d in diagnostic if d["t"] == 256 and d["R"] == r and d["training"] == "M01"]
            individual = [f"{d['forecast']:.5f}" for d in selected]
            q = selected[0]
            max_error = max(abs(d["forecast"]-d["observed"]) for d in selected)
            holdouts.append((w, r, *individual, pm(q["observed"], q["observed_se"], 5),
                             q["validation_source"], f"{max_error:.5f}"))
            fit, horizon = groups[r]["own", 256]
            envelope = late_fit_summary(fit)
            limits = [f["plateau"] for f in fit]
            pick = int(np.where(horizon == 1024)[0][0])
            fit10 = [f["predictions"][pick] for f in fit]
            true_1024 = groups[r]["summary"][4][np.where(times == 1024)[0][0]]
            late.append((w, r, f"{min(limits):.5f}–{max(limits):.5f}",
                         f"{envelope[0]:.5f}–{envelope[1]:.5f}",
                         pm(end["center"][r], end["se"][r], 5),
                         f"{min(fit10):.5f}–{max(fit10):.5f}", f"{true_1024:.5f}"))
            mean, std, delta, dse, _, _ = groups[r]["summary"]
            observed64 = mean[np.where(times == 64)[0][0]]
            reference_checks.append((w, r, observed64-reference[w, r, 64]["mean"]))
            if ("M01", 256) in groups[r]:
                ref_fit, _ = groups[r]["M01", 256]
                envelope_ref = late_fit_summary(ref_fit)
                extra_late.append((w, r, *(f"{f['plateau']:.5f}" for f in ref_fit),
                                   f"{envelope_ref[0]:.5f}–{envelope_ref[1]:.5f}"))
            inds = [int(np.where(times == t)[0][0]) for t in (64, 256, 1024)]
            convergence.append((w, r, *(pm(mean[i], std[i], 5) for i in inds),
                                *(pm(delta[i], dse[i], 5) for i in inds)))
            k = [int(np.where(TIMES == t)[0][0]) for t in (64, 256, 1024, 4096)]
            if w in (8, 16):
                deficits.append((w, r, *(pm(end["direct_deficit"][j, i],
                                            end["direct_deficit_se"][j, i], 5) for i in k)))
        largest[w] = (float(np.max(data["norm_error"])), float(data["wall"].sum()),
                      DYNAMICS[w][0], DYNAMICS[w][1], DYNAMICS[w][2])

    csv_file(HERE / "results.csv", result_rows, HEADER)
    csv_file(HERE / "volume.csv", comparisons)
    csv_file(HERE / "temporal_fits.csv", temporal_csv)

    primary = next(v for v in scaling["variants"] if v["mode"] == "mixture" and v["length"] == "strip32")
    scalar = next(v for v in scaling["variants"] if v["mode"] == "scalar" and v["length"] == "strip32")
    calibration_best = min(scaling["variants"], key=lambda variant: variant["rms_loo"])
    calibration_table = [(w, volumes[w][-1]["high"],
                          *(pm(volumes[w][-1]["center"][r], volumes[w][-1]["se"][r]) for r in RADII),
                          f"{max(size_allowance(volumes[w])):.4f}") for w in CALIBRATION]
    headline = sorted(table)
    print(markdown_table(("W", "R", "Plateau ± indicator", "Method", "Grade"), headline))
    q8 = volumes[8][-1]
    near8 = volumes[8][-2]
    last8 = max(0, q8["high"])
    last_n = (2*last8+1)**2
    alternative_L = 96
    ratio = (2*alternative_L+1)/(2*last8+1)
    sampling_target = 0.001
    sampling_hours = {w: sum(v["group_se"][10]*np.sqrt(v["group_cpu"]) for v in levels
                                if v["low"] < CHAIN_ROOT.get(w, float("inf")) or v is levels[-1])**2
                        /sampling_target**2/3600 for w, levels in volumes.items() if w in (8, 16)}
    tail_counts = []
    for w in (8, 16):
        estimate = volumes[w][-1]
        tolerance = 2*estimate["se"] + size_allowance(volumes[w])
        counts = []
        for r in RADII:
            fits = time_tables[w][1][r]["own", 256][0]
            matches = sum(abs(f["plateau"]-estimate["center"][r]) <= tolerance[r] for f in fits)
            counts.append(f"{matches}/{len(fits)} at $R={r}$")
        tail_counts.append(f"$W={w}$ has " + ", ".join(counts))
    body = (HERE / "report_template.md").read_text()
    fields = {
        "BENCH": str(BENCH), "METHOD_DIR": str(HERE),
        "HEADLINE": markdown_table(("W", "R", "Plateau ± indicator", "Method", "Grade"), headline),
        "FLOORS": ", ".join(f"{rigorous_floor(w)[:7]} at $W={w}$" for w in TARGETS),
        "ABEL": ", ".join(f"{row['lo'][:7]} at $W={w},T={row['T']}$"
                          for w, row in abel_floors.items()),
        "ABEL_DELTA": abel_floors[4]["delta"],
        "ABEL_N": str(abel_floors[4]["rows"]),
        "VOLUME": markdown_table(("W", "L low", "L high", "N", "R = 0", "R = 3", "R = 10"), sizes),
        "TIMINGS": markdown_table(("W", "Largest L", "Reduction (s)", "Tridiagonal solve (s)",
                                    "Backtransform (s)", "All ED wall (s)", "All ED CPU (s)"), machine),
        "CHECKS": (f"The maximum plateau discrepancy against shared dense ED was "
                   f"{validation['shared_plateau_max_error']:.2e}. The two independent tridiagonal "
                   f"solvers agreed on finite-time escape to {validation['dstevd_vs_dstemr_max_error']:.2e}. "
                   f"The C Chebyshev propagator agreed with the spectral trajectory to "
                   f"{validation['chebyshev_vs_ed_max_error']:.2e}, and the free Bessel check was within "
                   f"{validation['free_max_error']:.2e} in the evaluated grid."),
        "CALIBRATION": markdown_table(("W", "Largest L", "R = 0", "R = 3", "R = 10", "Max size indicator"),
                                      calibration_table),
        "SCALE_VARIANTS": markdown_table(("Profile", "Length prescription", "Validation RMS",
                                           "W=8 R=3", "W=8 R=10", "W=4 R=3", "W=4 R=10"), [
            (v["mode"], v["length"], pretty(v["rms_loo"]),
             *(pretty(p) for w in ("8", "4") for p in v["predictions"][w]))
            for v in scaling["variants"]
        ]),
        "SCALE_TABLE": markdown_table(("W", "R", "Scalar prediction", "Energy mixture ± indicator",
                                      "ED L", "Finite-box ED ± SE", "Mixture − ED"), hypotheses),
        "SCALE_BEST": (f"The lowest calibration RMS belongs to {calibration_best['mode']} "
                       f"with {calibration_best['length']} lengths. Its locked $W=8$ predictions "
                       f"miss the largest finite-box means by "
                       + " at $R=3$ and ".join(
                           f"{abs(p-q8['center'][r]):.4f}" for p,r in zip(calibration_best["predictions"]["8"], (3,10))
                       ) + " at $R=10$."),
        "W4_DRIFT": pm(volumes[4][-1]["change"][10], volumes[4][-1]["change_se"][10], 5),
        "W16_RELATIVE": f"{(2*volumes[16][-1]['se'][10]+size_allowance(volumes[16])[10])/volumes[16][-1]['center'][10]:.1%}",
        "SCALE_METRICS": (
            f"The scalar and energy-mixture leave-one-disorder-out RMS errors are "
            f"{scalar['rms_loo']:.4f} and {primary['rms_loo']:.4f}. Their maximum validation errors are "
            f"{scalar['max_loo']:.4f} and {primary['max_loo']:.4f}. The corresponding in-sample RMS "
            f"errors are {scalar['rms_in']:.4f} and {primary['rms_in']:.4f}."
        ),
        "LENGTHS": markdown_table(("W", "λ₃₂(0)", "λ₃₂(0)/32", "Geometric DOS ξ", "Length-model spread",
                                    "DOS weight in stable bins"), lengths),
        "HOLDOUTS": markdown_table(("W", "R", "1/t", "log²(t)/t", "log(1+t)/t", "Log-normal",
                                    "Observed ± SE", "Validation source", "Max absolute miss"), holdouts),
        "LATE": markdown_table(("W", "R", "Plateau model range", "Model and bootstrap envelope",
                                "Finite-box ED ± SE", "t = 1024 model range", "t = 1024 holdout"), late),
        "REFERENCE_LATE": markdown_table(("W", "R", "1/t", "log²(t)/t", "log(1+t)/t",
                                           "Log-normal", "Conditional envelope"), extra_late),
        "REFERENCE_CHECK": ", ".join(
            f"{max(abs(d) for w0, _, d in reference_checks if w0 == w):.4f} at $W={w}$" for w in TARGETS
        ),
        "TAIL_COUNTS": ". ".join(tail_counts) + ".",
        "W8_TAIL_R10": (
            f"At $W=8,R=10$, fits through $t=256$ yield plateaux from "
            f"{min(f['plateau'] for f in time_tables[8][1][10]['own',256][0]):.4f} to "
            f"{max(f['plateau'] for f in time_tables[8][1][10]['own',256][0]):.4f}. "
            f"The largest-box ED estimate is {q8['center'][10]:.4f}, and its finite-volume sensitivity "
            f"indicator is {size_allowance(volumes[8])[10]:.4f}."
        ),
        "DYNAMICS": markdown_table(("W", "R", "P(64) ± SE", "P(256) ± SE", "P(1024) ± SE",
                                    "Δ(64) ± SE", "Δ(256) ± SE", "Δ(1024) ± SE"), convergence),
        "DEFICITS": markdown_table(("W", "R", "t = 64", "t = 256", "t = 1024", "t = 4096"), deficits),
        "DYNAMIC_BOXES": ", ".join(f"$W={w}$ uses $L={x[2]},{x[3]}$ with {x[4]} draws" for w,x in largest.items()),
        "DYNAMIC_NORM": f"{max(x[0] for x in largest.values()):.2e}",
        "DYNAMIC_WALL": ", ".join(f"$W={w}$ took {x[1]:.1f} s" for w,x in largest.items()),
        "CHEB_ORDERS": ", ".join(f"$W={w}$ uses order {len(coefficients(w)[0])-1}" for w in TARGETS),
        "PRODUCTION_CPU": f"{total_production_cpu/60:.1f}",
        "PRODUCTION_WALL": f"{total_production_wall/60:.1f}",
        "LAST_W8": str(last8),
        "LAST_W8_N": str(last_n),
        "LAST_W8_MEMORY": f"{8*last_n**2/1e9:.2f}",
        "EXTRAP_L": str(alternative_L),
        "EXTRAP_TIME": f"{(q8['timing'][0]*ratio**5+sum(q8['timing'][1:])*ratio**4)/60:.1f}",
        "EXTRAP_MEM": f"{8*(2*alternative_L+1)**4/1e9:.1f}",
        "SAMPLING_TARGET": str(sampling_target),
        "SAMPLING_COST": " and ".join(f"{h:.1f} CPU hours at $W={w}$" for w, h in sampling_hours.items()),
        "W8_DRIFT": ", ".join(f"$R={r}$ {pm(q8['change'][r], q8['change_se'][r], 5)}" for r in RADII),
        "W8_LAST_N": str(q8["n"]),
        "W8_LAST_TWO": str(near8["high"]),
        "W8_END_INDICATORS": ", ".join(
            f"$R={r}$ {size_allowance(volumes[8])[r]:.4f}" for r in RADII
        ),
    }
    for key, value in fields.items():
        body = body.replace("{{" + key + "}}", value)
    if "{{" in body:
        raise ValueError("unfilled report field")
    (HERE / "REPORT.md").write_text(body)
    plot_diagnostics(volumes, scaling, time_tables)


if __name__ == "__main__":
    create()
