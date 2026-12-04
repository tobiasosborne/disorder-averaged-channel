"""Write the benchmark results and report after the forecasts have been saved."""
import csv
import json
from statistics import median

import numpy as np
from scipy.special import jv
from scipy.stats import spearmanr

from forecast import COARSE, LAGS, MESH, POLE_LIMIT, TRAIN_WINDOWS
from train import CORE, CROP, DISORDERS, DOMAIN, RADII, ROOT, STEP

METHOD = ROOT.name
REFERENCE = ROOT.parents[1] / "reference" / "reference.csv"
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
BASE = dict(tt_population="Population tensors", tt_coherence="Coherence tensors",
            linear_prediction="Linear prediction", matrix_pencil="Matrix pencil",
            pade_time="Time Padé", pade_laplace="Laplace Padé", borel_conformal="Conformal Borel")
GROUPS = {"weak": (1, 2), "mid": (4,), "strong": (8, 16)}
TARGET = 1e-2
WIDTH = 1e-3
LAG_CHECK = (1, 4, 8, 16, 24, 32)
CLOCK_METHODS = tuple(BASE)[:4]
SERIES_METHODS = tuple(BASE)[4:]
END = TRAIN_WINDOWS[-1]


def read_json(name):
    return json.loads((ROOT / name).read_text())


def prediction_rows(fits, series):
    for W in DISORDERS:
        metadata = fits[W]["training"]
        for name, result in fits[W]["rows"].items():
            base, cutoff = name.rsplit("_T", 1)
            cutoff = int(cutoff)
            for i, r in enumerate(RADII):
                for j, t in enumerate(CORE):
                    notes = [f"T_train={cutoff}", f"dt={STEP:g}", f"N={metadata['n']}",
                             ("forecast" if t > cutoff else "training")]
                    fields = {}
                    for key in ("order_delta", "split_delta", "mesh_delta"):
                        if key in result:
                            v = result[key][i][j]
                            notes.append(f"{key}={v:.6g}")
                            fields[key] = v
                    if "orders" in result:
                        notes.append(f"orders={result['orders'][i]}")
                    if "max_amplification" in result:
                        notes.append(f"max_q_state={result['max_amplification'][j]:.6g}")
                    prev = cutoff//2
                    if prev in TRAIN_WINDOWS and t > cutoff:
                        value = fits[W]["rows"][f"{base}_T{prev}"]["value"][i][j]
                        fields["train_delta"] = abs(result["value"][i][j]-value)
                        notes.append(f"train_delta={fields['train_delta']:.6g}")
                    yield dict(variant=name, W=W, R=r, t=t, P_esc=result["value"][i][j],
                               wall_s=result["fit_s"]/len(CORE)/len(RADII), cutoff=cutoff, base=base,
                               notes=" | ".join(notes), lo="", hi="", bound_type="none", **fields)
    for result in series["rows"]:
        for i, t in enumerate(CORE):
            interval = result["intervals"][i]
            lo, hi = interval if interval else ("", "")
            yield dict(variant=result["variant"], W=result["W"], R=result["R"], t=t,
                       P_esc=result["value"][i], lo=lo, hi=hi, cutoff=None, base=result["variant"],
                       bound_type="rigorous" if interval else "none", order_delta=result["order_delta"][i],
                       notes=f"degree={result['degree']} | {result['detail']} | order_delta={result['order_delta'][i]:.6g}",
                       wall_s=result["fit_s"]/len(CORE))


def compare(rows):
    with REFERENCE.open() as f:
        references = {}
        for d in csv.DictReader(f):
            if d["dist"] == "uniform" and d["init"] == "A" and d["t"] != "inf":
                key = (int(d["W"]), int(d["R"]), float(d["t"]))
                assert key not in references
                references[key] = {k: float(d[k]) for k in ("P_esc", "lo", "hi", "stderr")}
    for d in rows:
        other = references[(d["W"], d["R"], d["t"])]
        d["reference"] = other["P_esc"]
        d["stderr"] = other["stderr"]
        d["reference_lo"] = other["lo"]
        d["reference_hi"] = other["hi"]
        d["error"] = abs(d["P_esc"]-other["P_esc"])
        d["range_violation"] = max(0, -d["P_esc"], d["P_esc"]-1)


def csv_output(rows):
    with (ROOT / "results.csv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for d in rows:
            writer.writerow(dict(d, method=METHOD, dist="uniform", init="A",
                                 t=f"{d['t']:g}", P_esc=f"{d['P_esc']:.15g}", wall_s=f"{d['wall_s']:.6g}"))


def table(head, rows):
    return "\n".join(["| "+" | ".join(head)+" |", "|"+"---|"*len(head),
                      *("| "+" | ".join(map(str, row))+" |" for row in rows)])


def sci(value):
    return f"{value:.2g}"


def medmax(rows, key="error"):
    if not rows:
        return "—"
    vals = [d[key] for d in rows]
    return f"{sci(median(vals))} / {sci(max(vals))}"


def horizon(bunch):
    result = min(d["cutoff"] for d in bunch)
    for t in sorted(set(d["t"] for d in bunch)):
        if max(d["error"] for d in bunch if d["t"] == t) > TARGET:
            break
        result = t
    return result


def scalar_summary(fits):
    rows = []
    for W in DISORDERS:
        train = fits[W]["training"]
        split = [np.max(fits[W]["rows"][name+f"_T{END}"]["split_delta"]) for name in CLOCK_METHODS]
        rows.append((W, train["n"], train["k"], f"{train['wall_s']:.1f}", sci(np.max(train["se"])),
                     sci(train["mass"]), sci(max(split))))
    return table(("W", "Draws", "Chebyshev K", "Training wall s", "Largest training SE",
                  "Largest crop mass deficit", "Largest split forecast change"), rows)


def regime_summary(future):
    rows = []
    bands = ((1, 2), (2, 4), (4, 8), (8, np.inf))
    for base in CLOCK_METHODS:
        for group, disorders in GROUPS.items():
            items = [d for d in future if d["base"] == base and d["W"] in disorders]
            line = [BASE[base], group]
            for a, b in bands:
                line.append(medmax([d for d in items if a < d["t"]/d["cutoff"] <= b]))
            rows.append(line)
    return table(("Method", "Disorder", *(f"({a:g}, {b:g}]" for a, b in bands)), rows)


def horizon_summary(future):
    rows = []
    for base in CLOCK_METHODS:
        for group, disorders in GROUPS.items():
            line = [BASE[base], group]
            for cutoff in TRAIN_WINDOWS:
                items = [d for d in future if d["base"] == base and d["W"] in disorders and d["cutoff"] == cutoff]
                line.append(f"{horizon(items)/cutoff:g}×")
            rows.append(line)
    return table(("Method", "Disorder", *(f"T={k}" for k in TRAIN_WINDOWS)), rows)


def radius_horizon_summary(future):
    lines = []
    for W in DISORDERS:
        for r in RADII:
            cells = [d for d in future if d["cutoff"] == END and d["W"] == W and d["R"] == r]
            reach = [horizon([d for d in cells if d["base"] == base])/END for base in CLOCK_METHODS]
            lines.append((W, r, *[f"{factor:g}×" for factor in reach]))
    return table(("W", "R", *[BASE[k] for k in CLOCK_METHODS]), lines)


def sensitivity_summary(future, series):
    rows = []
    for base, pool, indicator in [
        ("tt_population", future, "train_delta"), ("tt_coherence", future, "train_delta"),
        ("tt_population", future, "split_delta"), ("tt_coherence", future, "split_delta"),
        ("linear_prediction", future, "order_delta"), ("matrix_pencil", future, "order_delta"),
        *( (base, series, "order_delta") for base in SERIES_METHODS),
    ]:
        data = [d for d in pool if d["base"] == base and indicator in d and not d["lo"]]
        estimate = np.array([d[indicator] for d in data])
        error = np.array([d["error"] for d in data])
        safe = estimate <= TARGET
        bad = error > TARGET
        rho = spearmanr(estimate, error).statistic
        rows.append((BASE[base], indicator.replace("_delta", ""), len(data), f"{rho:.2f}",
                     f"{(safe&bad).sum()}/{safe.sum()}", f"{(bad&~safe).sum()}/{bad.sum()}"))
    return table(("Method", "Indicator", "Cells", "Spearman ρ", "Large misses among small changes",
                  "Large misses flagged"), rows)


def memory_summary(fits):
    rows = []
    for W in (0, *DISORDERS):
        for variant, d in fits[W]["memory"].items():
            a = d["rms"]
            b = d["split_rms"]
            rows.append((W, BASE[variant], *[sci(a[j]) for j in LAG_CHECK],
                         sci(b[-1]), sci(d["max_frob"][-1]),
                         sci(d["first_ceiling"][-1][0]), sci(d["stationary_residual"])))
    return table(("W", "Projection", *(f"lag {lag*STEP:g}" for lag in LAG_CHECK),
                  "Last-lag split/2", "Last-lag max", "Next-step ceiling proxy at R=0",
                  "Stationary residual"), rows)


def series_summary(rows):
    out = []
    for base in SERIES_METHODS:
        for label, disorders in GROUPS.items():
            cells = [d for d in rows if d["base"] == base and d["W"] in disorders]
            out.append((BASE[base], label,
                        medmax([d for d in cells if d["t"] <= 1]),
                        medmax([d for d in cells if 1 < d["t"] <= 16]),
                        medmax([d for d in cells if d["t"] >= 32]),
                        sum(d["range_violation"] > 1e-10 for d in cells)))
    return table(("Series method", "Disorder", "Short", "Intermediate", "Long", "Out-of-range cells"), out)


def representative(rows, ref):
    out = []
    for W in DISORDERS:
        for t in (16, 64):
            tag = (W, 3, t)
            predictions = [next(d["P_esc"] for d in rows if d["W"] == W and d["R"] == 3 and
                                d["t"] == t and d["base"] == base and d["cutoff"] == END)
                           for base in CLOCK_METHODS]
            ref_row = ref[tag]
            out.append((W, t, f"{ref_row['reference']:.5f}", f"{ref_row['stderr']:.2g}",
                        *[f"{v:.5g}" for v in predictions]))
    return table(("W", "t", "Reference", "Reference SE", *[BASE[k] for k in CLOCK_METHODS]), out)


def finite_ed_summary(plateau, ref):
    output = []
    for d in plateau:
        tag = (d["W"], d["R"])
        output.append((*tag, f"{d['value'][0]:.4f}", f"{d['value'][1]:.4f} ± {d['se'][1]:.2g}",
                       f"{d['paired_difference']:.3g} ± {d['difference_se']:.2g}",
                       f"{ref[(*tag,64)]['reference']-ref[(*tag,32)]['reference']:.3g}"))
    return table(("W", "R", *(f"ED L={k}" for k in plateau[0]["volumes"]),
                  "Paired size change", "Reference change t=32 to 64"), output)


def certificate_summary(rows, series):
    windows = {(d["W"], d["R"]): d["width_window"] for d in series["rows"] if d["variant"] == "borel_conformal"}
    output = []
    for W in DISORDERS:
        for r in RADII:
            cells = [d for d in rows if d["W"] == W and d["R"] == r and d["lo"] != ""]
            ends = [max((d["t"] for d in cells if float(d["hi"])-float(d["lo"]) <= width), default=0.)
                    for width in (WIDTH, 2*TARGET, 1.)]
            last = next((d for d in cells if d["t"] == ends[-1]), None)
            output.append((W, r, *[f"{t:g}" if t else "—" for t in ends],
                           f"{float(last['hi'])-float(last['lo']):.3g}" if last else "—", windows[W,r]))
    return table(("W", "R", f"Last t, width ≤ {WIDTH:g}", f"Last t, width ≤ {2*TARGET:g}",
                  "Last nontrivial t", "Width there", f"Continuous width budget ≤ {WIDTH:g}"), output)


def weighted_bound(distance, t):
    s = np.arccosh(distance/(2*t))
    return np.exp(2*t*np.sinh(s)-s*distance)


def holdout_summary(fits):
    output = []
    for W in (0, *DISORDERS):
        for base in CLOCK_METHODS[:2]:
            errors = []
            for t, k in zip(TRAIN_WINDOWS[:-1], LAGS[:-1]):
                d = np.asarray(fits[W]["rows"][f"{base}_T{t}"]["training_holdout_error"])
                errors.append(sci(np.max(d[:, k+1:])))
            output.append((W, BASE[base], *errors))
    return table(("W", "Projection", *(f"T={t}" for t in TRAIN_WINDOWS[:-1])), output)


def plot(future):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axs = plt.subplots(2, 2, sharex=True, sharey=True, figsize=(9, 6), layout="constrained")
    colors = ("#086373", "#7758a5", "#b94032")
    factors = sorted(set(d["t"]/d["cutoff"] for d in future))
    for ax, base in zip(axs.ravel(), CLOCK_METHODS):
        for (label, ws), color in zip(GROUPS.items(), colors):
            pool = [d for d in future if d["base"] == base and d["W"] in ws]
            values = [median(d["error"] for d in pool if d["t"]/d["cutoff"] == factor)
                      for factor in factors]
            ax.loglog(factors, np.maximum(1e-12, values), "o-", label=label, color=color)
        ax.axhline(TARGET, linewidth=1.0, linestyle="--", color="#6e6e6e")
        ax.set_title(BASE[base])
        ax.set_xticks(factors, labels=[f"{t:g}" for t in factors])
        ax.grid(visible=True, alpha=0.25)
    axs[0, 0].legend(frameon=False, loc="best")
    fig.supxlabel("Prediction horizon (t / training endpoint)")
    fig.supylabel("Median absolute error against reference")
    fig.savefig(ROOT / "horizon.png", dpi=150)
    plt.close(fig)


def report(rows, fits, validation, series, plateau):
    future = [d for d in rows if d["cutoff"] is not None and d["t"] > d["cutoff"]]
    series_rows = [d for d in rows if d["cutoff"] is None]
    ref = {(d["W"],d["R"],d["t"]): d for d in rows}
    certified = [d for d in rows if d["bound_type"] == "rigorous"]
    narrow = [d for d in certified if float(d["hi"])-float(d["lo"]) <= WIDTH]
    violations = sum(not float(d["lo"]) <= d["reference"] <= float(d["hi"]) for d in certified)
    disjoint = sum(float(d["lo"]) > d["reference_hi"] or float(d["hi"]) < d["reference_lo"]
                   for d in certified)
    positive_k = [fits[W]["training"]["k"] for W in DISORDERS]
    clean = fits[0]
    max_mesh = max(d.get("mesh_delta", 0) for d in future)
    finite_mesh = [d for d in future if "mesh_delta" in d and d["range_violation"] < 1e-10]
    max_nonreal = max(fits[W]["training"]["reality"] for W in fits)
    ref_se = max(d["stderr"] for d in future)
    ref_hw = max((d["reference_hi"]-d["reference_lo"])/2 for d in future)
    mesh_sensitive = sum(d["mesh_delta"] > TARGET for d in finite_mesh)
    total_wall = sum(fits[W]["training"]["wall_s"] for W in DISORDERS)
    kernels_timing = [d["fit_s"] for W in DISORDERS for name,d in fits[W]["rows"].items()
                      if name.startswith("tt_")]
    scalar_timing = [d["fit_s"] for W in DISORDERS for name,d in fits[W]["rows"].items()
                     if not name.startswith("tt_")]
    worst_raw = max(future, key=lambda x: x["range_violation"])
    examples = []
    for variant in CLOCK_METHODS:
        d = [z for z in future if z["base"] == variant and z["cutoff"] == END]
        examples.append((BASE[variant], medmax(d), sum(x["error"] <= TARGET for x in d), len(d),
                         sum(x["range_violation"] > 1e-10 for x in d)))
    analytic = np.array([1-np.sum(jv(np.arange(-r,r+1), 2*CORE[:,None])**2, axis=1)**2 for r in RADII])
    err_clean = [np.max(np.abs(np.array(clean["rows"][f"{b}_T{END}"]["value"])[:,CORE>END]
                              - analytic[:,CORE>END])) for b in CLOCK_METHODS[:2]]
    strongest = {b: [d for d in future if d["base"] == b and d["cutoff"] == END and d["W"] == max(DISORDERS)]
                 for b in CLOCK_METHODS}
    last_lag = [fits[W]["memory"][b] for W in DISORDERS for b in CLOCK_METHODS[:2]]
    lag_amplitude = [d["rms"][-1] for d in last_lag]
    lag_vs_split = [d["rms"][-1]/d["split_rms"][-1] for d in last_lag]
    worst_se = max(np.max(fits[W]["training"]["se"]) for W in DISORDERS)
    origin_hits = [d for d in future if d["cutoff"] == END and d["R"] == RADII[0]]
    origin_disorders = [W for W in DISORDERS if max(d["error"] for d in origin_hits if d["W"] == W) <= TARGET]
    origin_high = max((d["error"] for d in origin_hits if d["W"] in origin_disorders), default=0.)
    origin_names = ", ".join(map(str, origin_disorders))

    passages = [f"# M19 · Short-time extrapolation of Anderson escape", "",
                "## 1. Method in one paragraph", "",
                f"I train on disorder-averaged trajectories through $T={', '.join(map(str,TRAIN_WINDOWS))}$ "
                "and continue the translation-covariant channel with transfer tensors. One projection "
                "keeps site populations, and the other adds the imaginary nearest-neighbor bond "
                "coherences. Linear prediction and matrix pencil fit the time increments of each box "
                "escape separately. A complementary calculation uses the exact short-time series from M04 "
                "for rational Padé in time, conformally mapped Borel–Laplace continuation, and positive "
                "Gauss quadrature of the return spectrum via its Stieltjes Padé transform. "
                "All predictions are saved before the reference is loaded.", "",
                "- Javier Cerrillo and Jianshu Cao, *Non-Markovian dynamical maps: numerical processing of open quantum trajectories* "
                "(2014). [Physical Review Letters](https://pubmed.ncbi.nlm.nih.gov/24702332/)",
                "- Thomas Barthel, Ulrich Schollwöck and Steven R. White, *Spectral functions in one-dimensional quantum systems "
                "at finite temperature* (2009). [arXiv](https://arxiv.org/abs/0901.2342)",
                "- Yingbo Hua and Tapan K. Sarkar, *Matrix pencil method for estimating parameters of exponentially damped/undamped "
                "sinusoids in noise* (1990). [IEEE paper](https://escholarship.org/uc/item/2n45r2z5)", "",
                "## 2. What is computed exactly and what is approximated", "",
                f"Training uses sampling from the shared uniform-disorder implementation, "
                f"a Chebyshev stencil on a square of half-width {DOMAIN}, and a time step of {STEP:g}. "
                "Each draw holds its potential fixed throughout the trajectory. "
                f"The numerical Chebyshev orders range from {min(positive_k)} to {max(positive_k)}. "
                f"The displacement kernel retains anchors to half-width {CROP}. The two initial site waves are reused "
                "to sample populations and the projected channel, including positive-axis imaginary bonds. "
                "The map averages over square symmetries and uses reciprocity from real symmetric "
                "Hamiltonians. Conjugation followed by the bipartite sign transformation and the disorder "
                "sign symmetry preserve the sector containing these coordinates and the diagonal initial state.", "",
                "For each momentum, set Γ₀ = I and extract Tₙ = Γₙ − Σⱼ₌₁ⁿ⁻¹ TⱼΓₙ₋ⱼ. "
                "Beyond the training endpoint use the same convolution with all lags above the cutoff set to zero. "
                f"The Fourier sum uses a {MESH}×{MESH} grid with fourfold reflection reduction, "
                f"checked against {COARSE}×{COARSE}, and reproduces the observed startup trace. "
                "I retain signed raw forecasts. Scalar fits use autoregression with singular-value ridge regularization "
                "or a low-rank Hankel pencil on the increments. Order is chosen by withholding the final quarter "
                "of the increments within each training window, then refitting the chosen order on that window. "
                f"Signal poles are capped at modulus {POLE_LIMIT} before integration of the predicted increments. "
                f"The discrete-time Nyquist frequency is {np.pi/STEP:.3g}. The spectral difference bound "
                f"exceeds it at $W={','.join(str(W) for W in DISORDERS if 8+W > np.pi/STEP)}$. "
                "The fits predict only times on the sampled time grid.", "",
                "Time Padé factors the leading power in s=t² and uses the highest available near-balanced rational order. "
                "The two spectrum-based fits use normalized moments of x=ω²/Ω² with Ω=8+W. "
                "At the origin the measure is positive. Its Stieltjes Padé quadrature replaces it with a finite set "
                "of point frequencies. The conformal Borel–Laplace method expands "
                "B(z)=∫(1+Ω²zx)⁻¹ dμ(x) after substituting Ω²z=4w/(1−w)². "
                "Inverting B(1/s²)/s uses the functions gₙ(t)=2n∫₀^{Ωt}J₂ₙ(u) du/u for positive n, "
                "with constant term one. The measure for an extended box can be signed. It comes from spectral "
                "amplitude measures at each site and has total variation at most the number of sites in the box.", "",
                f"The independent clean wave and box checks differ by {sci(validation['free_wave'])} and "
                f"{sci(validation['free_box'])}. The matched-disorder comparison with the shared Chebyshev implementation "
                f"differs by {sci(validation['matched_common'])}. The clean analytic check on all bond-channel "
                f"entries differs by {sci(clean['validation'])}. After Fourier phase changes the largest discarded imaginary "
                f"part is {sci(max_nonreal)}. The Laplace Padé moment residual is at most "
                f"{sci(series['moment_residual'])}, and the short clean conformal check differs by "
                f"{sci(series['conformal_check'])}.", "",
                "## 3. Error control", "",
                "In exact arithmetic, embed a systematic input as a disorder-independent vector in the "
                "disorder direct integral of Hilbert–Schmidt operators. A time step is a unitary A on this "
                "space. With P projecting on the chosen disorder-independent output space and Q=I−P, "
                "the renewal tensors are PA(QA)ʲ⁻¹P. An exact zero tail would give an exact forecast given "
                "exact startup data. More generally, if the retained kernels and startup are exact, the "
                "difference at step n is the convolution of the exact maps with the omitted forcing, which "
                "is the sum of omitted tensors applied to the predicted past. Each exact map is a contraction "
                "in the momentum fiber. Thus the cumulative norm of the omitted forcing bounds the state error. "
                "Orthogonality also gives Σⱼ ‖Tⱼu‖² ≤ ‖u‖². The next-step proxy inserts "
                "sampled tensors into this energy budget and integrates its square-root remainder against "
                "the absolute box weight. It is an upper-bound formula in the ideal calculation. The sampled "
                "substitution and Fourier quadrature make the table entries diagnostics.", "",
                "The Hermitian part of the tilted generator bounds the norm of the propagation conjugated "
                "by exp(sX) by exp(2t sinh(s)) for either coordinate X. Summing over the four boundary faces "
                "in Duhamel gives 4t exp(2t sinh(s) − (L−1)s) for the training "
                f"wave norm difference on the square, at most {sci(4*END*weighted_bound(DOMAIN-1,END))} through the "
                f"training endpoint before floating-point error. The Chebyshev contour tail is at most "
                f"{sci(max(fits[W]['training']['tail'] for W in DISORDERS))} in the same arithmetic. "
                "These training controls leave open the finite-memory bias and noise propagation. The tensor, "
                "scalar and Padé CSV entries have empty interval fields.", "",
                "The conformal series gives a deterministic interval at short times. Its nth coefficient "
                "for spectral point x is −4x Uₙ₋₁(1−2x), bounded in magnitude by 4nx. "
                "The integrated Bessel function obeys |gₙ(t)| ≤ (Ωt/2)²ⁿ/(2n)!. This majorant permits termwise "
                "Laplace transformation for real s>Ω/2. Uniqueness of the transform identifies the resulting "
                "locally uniformly convergent time series with the in-box probability. "
                "The error estimate uses the exact first moment for the positive origin measure and the box volume "
                "for signed measures. The majorant has decreasing consecutive ratios beginning at "
                "(Ωt/2)²/[2n(2n+1)], which gives a geometric tail enclosure where the ratio is below one. "
                "Arb encloses each integrated Bessel function via a generalized hypergeometric function, "
                "the tail and the outward endpoints. The physical range tightens the interval. Beyond this bound's "
                "useful regime, the numerical inverse yields a point estimate. All certificates concern finite time.", "",
                "## 4. Results", "",
                f"Errors use the production reference mean. Across the forecast cells the largest reference SE is "
                f"{sci(ref_se)} and the largest reported interval half-width is {sci(ref_hw)}. "
                "Benchmark errors near the target should be read with that uncertainty.", "",
                f"Training sample diagnostics. The split forecast change is the largest absolute difference between "
                f"independent half-batch forecasts at $T={END}$ across methods, times and boxes. "
                f"The worst training standard error is {sci(worst_se)}.", "",
                scalar_summary(fits), "",
                f"Representative true forecasts for $T={END}$ and $R={RADII[1]}$.", "",
                representative(rows, ref), "",
                f"Every genuine future cell at $T={END}$, pooled across radii and disorders.", "",
                table(("Method", "Median / max error", f"Within {TARGET:g}", "Cells", "Outside physical range"), examples), "",
                f"At $R={RADII[0]}$, all four trajectory methods stay within {TARGET:g} through "
                f"$t={CORE[-1]:g}$ for $W={origin_names}$ with $T={END}$. The largest error in that "
                f"subset is {sci(origin_high)}. The large-radius transitions are much harder to continue.", "",
                "Absolute error by horizon factor $t/T$ and disorder regime. Each cell gives median / maximum. "
                + ", ".join(f"{key} uses $W={','.join(map(str,v))}$" for key,v in GROUPS.items()) + ".", "",
                regime_summary(future), "",
                "![Median error versus prediction horizon](horizon.png)", "",
                f"The in-range tensor forecasts have maximum mesh sensitivity {sci(max(d['mesh_delta'] for d in finite_mesh))}. "
                f"{mesh_sensitive}/{len(finite_mesh)} change by more than {TARGET:g}. "
                f"The maximum across all tensor forecasts is {sci(max_mesh)}. "
                f"The largest physical range violation has estimate {sci(worst_raw['P_esc'])} "
                f"for {BASE[worst_raw['base']]} at $W={worst_raw['W']}$, "
                f"$R={worst_raw['R']}$, $T={worst_raw['cutoff']}$, $t={worst_raw['t']:g}$. "
                f"For the noise-free clean check at $T={END}$ the population and bond forecasts have maximum "
                f"out-of-window errors {sci(err_clean[0])} and {sci(err_clean[1])} on the same core times.", "",
                "Series continuations by target time band. Short includes times through "
                f"{CORE[2]:g}, intermediate reaches {CORE[6]:g}, and long starts at {CORE[7]:g}. "
                "Each error cell gives median / maximum.", "",
                series_summary(series_rows), "",
                f"The conformal method provides {len(certified)} nontrivial grid intervals. "
                f"{len(narrow)} have width at most {WIDTH:g}. The reference sample means fall outside "
                f"{violations} of the conformal intervals, and {len(certified)-disjoint} of the conformal "
                "intervals overlap the corresponding reference confidence intervals.", "",
                "The continuous column rounds down the crossing of the monotone analytic width budget "
                "before clipping or numerical evaluation.", "",
                certificate_summary(series_rows, series), "",
                "Indicator checks on genuine future cells and uncertified series cells. A small change is at most "
                f"{TARGET:g}. A large miss exceeds that absolute error against the reference. The training-window "
                "indicator compares the same method to the preceding window, and the order indicator compares to the "
                "runner-up or the lower series order. Split uses half-to-half forecasts.", "",
                sensitivity_summary(future, series_rows), "",
                "The lag entries give RMS Frobenius norms over momentum without dividing by the block dimension. "
                "Last-lag split is half the RMS difference "
                "between independently extracted kernels. The last-lag maximum is over momentum in the pooled fit. "
                "The stationary residual is the smallest singular value of I−ΣⱼTⱼ(q) at q=(π/4,0) and the full training depth.", "",
                memory_summary(fits), "",
                f"At lag {END}, the pooled RMS norms span {sci(min(lag_amplitude))} to "
                f"{sci(max(lag_amplitude))} and range from {sci(min(lag_vs_split))} to "
                f"{sci(max(lag_vs_split))} times the split-based noise diagnostic. The measured decay "
                "and the next-step ceiling leave the safe truncation depth undetermined. "
                f"The clean case already has lag-{END} RMS norms of "
                f"{sci(clean['memory'][CLOCK_METHODS[0]]['rms'][-1])} and "
                f"{sci(clean['memory'][CLOCK_METHODS[1]]['rms'][-1])}. "
                "Projecting away coherent motion generates memory even in this exactly unitary case.", "",
                f"Largest tensor forecast absolute error on held-out training times through $t={END}$. "
                "The clean row uses the same held-out times.", "",
                holdout_summary(fits), "",
                "For a stationary nonzero mode, the finite-memory continuation needs an eigenvalue at one "
                "in the sum of its tensors. Static disorder can retain a zero-frequency component of "
                "the exact return spectrum. This is compatible with individually decaying tensors because the "
                "stationary condition constrains their sum. The finite-box diagonal ensemble illustrates the plateau "
                "at strong disorder. These are sample means with one standard error, and the paired size change "
                f"uses the same {plateau[0]['n']} disorder fields per $W$. Their finite-volume bias against the "
                "infinite system is unknown.", "",
                finite_ed_summary(plateau, ref), "",
                "## 5. Complexity", "",
                "For N fields, a fixed number of seeded waves, square side L, crop side C, m training times "
                "and Chebyshev degree K, training uses O(NK[L²+mC²]) work. For fixed propagation error K "
                "grows roughly with (4+W/2)T and the spatial extent must grow with hopping time. Tighter "
                "tolerances raise the order and padding. Training standard errors scale as N⁻¹ᐟ² at fixed "
                "variance. At fixed W, radius count and time spacing, increasing the training span grows both "
                "the stencil degree and its covered area. All radii use the same waves. On an M×M Fourier mesh "
                "with block dimension d, kernel extraction costs O(M²d³k²) and prediction costs O(M²d²kn) "
                "for memory depth k and n forecast steps. The Fourier readout adds one weight per box. "
                "Mesh size, usable memory depth and statistical amplification govern the extrapolation error.", "",
                f"Training took {total_wall:.1f} single-thread wall seconds summed across $W$. "
                f"Measured kernel time per method/window, sharing extraction and excluding the diagnostic reruns, "
                f"ranges from {min(kernels_timing):.3g} to {max(kernels_timing):.3g} seconds. "
                f"Scalar fitting and forecast over all radii per method/window ranges from "
                f"{min(scalar_timing):.3g} to {max(scalar_timing):.3g} seconds. "
                "Scalar order selection uses small SVDs with at most cubic cost in the sample count, then "
                "a linear-in-horizon evaluation at fixed order. With exact moments supplied, rational fit "
                "cost is dominated by polynomial-degree linear algebra and coefficient bit growth. "
                "Doubling the horizon at fixed memory and mesh approximately doubles recurrence work. "
                "Doubling both mesh side and horizon would multiply it by eight. These work estimates "
                "concern the numerical recurrence alone.", "",
                "## 6. Trustable regime", "",
                f"For each method and training window, the table gives the longest consecutive prefix of "
                f"unseen core times with absolute error at most {TARGET:g} at every radius and disorder "
                f"in that group. A multiplier of one means the first unseen time fails. "
                f"The largest time tested is {CORE[-1]:g}. These are retrospective accuracy windows on the "
                "given grid. The conformal intervals in the previous section are the deterministic results.", "",
                horizon_summary(future), "",
                f"At $W={max(DISORDERS)}$ alone, the full-window horizon factors are "
                + ", ".join(f"{horizon(d)/END:g}× for {BASE[b].lower()}" for b,d in strongest.items()) + ".", "",
                f"The same prefix criterion applied separately to each radius with $T={END}$.", "",
                radius_horizon_summary(future), "",
                "## 7. Strengths / weaknesses / failure modes", "",
                "- The tensor experiment directly tests whether nearest-neighbor coherences reduce the memory "
                "burden. The conserved population mode can coexist with instabilities at other Fourier vectors.",
                "- A small measured tensor at the last lag gives limited information about its future accumulation. "
                "Independent extraction checks distinguish late memory from its sample variability.",
                "- Scalar stabilization controls individual pole growth. Order dependence and inaccurate "
                "mode weights can still give incorrect plateaus, especially before the box has appreciable escape.",
                "- Time Padé can have poles and excess numerator degree after the leading power is restored. "
                "Laplace Padé can preserve physical range and still sustain spurious oscillations from placing "
                "spectral weight at discrete frequencies. Conformal continuation has a usable short-time "
                "certificate and loses it as the frequency-time product increases. Its basis functions all "
                "tend to one, so its long-time plateau is determined by the finite coefficient sum.", "",
                "## 8. Generalisation", "",
                "Transfer tensors can handle other linear observables by enlarging the input and measured "
                "output bases, with the projected-channel construction remaining exact if the entire memory is "
                "kept. Other lattices change the displacement transform and the bond basis. Scalar continuation "
                "requires evenly spaced training values and can be adapted to other observables. The conformal "
                "certificate uses bounded spectral differences and a measure with controlled variation. "
                "In an interacting many-body system, the channel representation and global spectral width can "
                "become prohibitive. A local spectral bound or a smaller observable algebra would be needed "
                "to retain similar costs.", "",
                "## 9. Open ideas", "",
                "Speculation. Estimate a stationary spectral atom separately, then extrapolate an increment "
                "signal constrained by that atom and by a positive continuum where positivity applies. "
                "For the tensor route, a constrained model could use the contraction and energy budget of "
                "the unitary realization to force stable recurrences while fitting longer displacements. "
                "A moment optimization that puts upper and lower polynomial envelopes around cosine "
                "would quantify the ambiguity left by the same short-time data.", ""]
    (ROOT / "REPORT.md").write_text("\n".join(passages))
    print(f"{len(rows)} results, {len(certified)} certificates, {len(future)} genuine time-series forecasts")


def main():
    fits = {W: read_json(f"forecast_W{W}.json") for W in (0, *DISORDERS)}
    series = read_json("series.json")
    plateau = read_json("plateau.json")
    validation = read_json("validation.json")
    rows = list(prediction_rows(fits, series))
    csv_output(rows)
    compare(rows)
    plot([d for d in rows if d["cutoff"] is not None and d["t"] > d["cutoff"]])
    report(rows, fits, validation, series, plateau)


if __name__ == "__main__":
    main()
