"""Render numerical tables and plots from the saved calculations."""
import json
import math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from pathlib import Path

import numpy as np

from intervals import DELTA, METHODS
from long import FAR_N, FAR_SHARDS, LONG_N, LONG_PLAN_SHARDS, LONG_SHARDS


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |",
                      "|" + "|".join("---" for _ in head) + "|",
                      *["| " + " | ".join(map(str, row)) + " |" for row in rows]])


def g(x, digits=4):
    return f"{x:.{digits}g}"


def fmtci(d, digits=6):
    with localcontext() as precision:
        precision.prec = digits
        precision.rounding = ROUND_FLOOR
        lo = +Decimal.from_float(float(d["lo"]))
        precision.rounding = ROUND_CEILING
        hi = +Decimal.from_float(float(d["hi"]))
    return f"[{lo:g}, {hi:g}]"


def archive_tables(data):
    cells = [d for d in data if d["label"] != "forecast"]
    names = ("Hoeffding", "Empirical Bernstein", "KL", "Bentkus", "Anderson", "Betting", "CLT")
    precision = []
    ratios = []
    for case in cells:
        cell = (case["W"], case["R"], case["t"])
        ci = case["ci"]
        bet = ci["betting_cs"]["width"]
        precision.append([cell, case["n"], g(case["mean"], 6), fmtci(ci["betting_cs"]),
                          fmtci(dict(lo=float(case["published_lo"]), hi=float(case["published_hi"]))),
                          g(ci["clt"]["width"], 3)])
        ratios.append([cell, *[g(ci[key]["width"]/ci["clt"]["width"], 3) for key in METHODS],
                       g(bet/ci["hoeffding"]["width"], 3), g(bet/ci["emp_bernstein"]["width"], 3)])
    return (table(["(W,R,t)", "Draws", "Mean", "Betting CS", "Published M01", "CLT full width"],
                  precision),
            table(["(W,R,t)", *names, "Betting/Hoeffding", "Betting/Bernstein"], ratios))


def rare_table(data):
    return table(["W", "t", "N per law", "Direct mean ± SE", "M01 mean ± SE", "Support cap",
                  "iid betting CS", "Length 4 variance gain", "Length 11 variance gain",
                  "Length 4 / 11 CPU gain"],
                 [[a["W"], a["t"], a["n"], g(a["methods"][0]["mean"], 5)+" ± "+g(a["methods"][0]["se"], 2),
                   g(float(a["reference"]),5)+" ± "+g(float(a["reference_se"]),2),
                   g(a["support"], 3), fmtci(a["methods"][0]["ci"]["betting_cs"]),
                   g(a["methods"][1]["gain"], 3), g(a["methods"][2]["gain"], 3),
                   " / ".join(g(d["cpu_gain"], 3) for d in a["methods"][1:])]
                  for a in sorted(data, key=lambda a: (a["W"], a["t"]))])


def make_plot(data):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cases = [a for a in data["archives"] if a["label"] != "forecast"]
    fig, (a, b) = plt.subplots(1, 2, figsize=(10,4.35), layout="constrained")
    widths = {k: [r["ci"][k]["width"]/r["ci"]["clt"]["width"] for r in cases] for k in METHODS}
    labels = ["Hoeffding", "Emp. Bernstein", "KL", "Bentkus", "Anderson", "Betting"]
    for key, label in zip(METHODS, labels):
        a.plot(range(len(cases)), widths[key], marker="o", label=label)
    a.set_xticks(range(len(cases)), [f"({r['W']}, {r['R']}, {r['t']})" for r in cases], fontsize=8)
    a.set_xlabel("(W, R, t)")
    a.set_yscale("log")
    a.set_ylabel("Full interval width / CLT width")
    a.axhline(1, color=".5", linestyle="--", linewidth=1)
    a.legend(fontsize=7)
    for path in sorted(Path(".").glob("tails_*.npz")):
        with np.load(path) as d:
            raw = np.sort(d["pilot"])
            x = d["chains"].ravel()
            w = d["weights"].ravel()
            idx = np.argsort(x)
            ccdf = np.cumsum(w[idx][::-1])[::-1] / w.sum()
            line, = b.step(x[idx], ccdf, label=f"t={int(d['t'])}, biased chain + weights")
            b.step(raw, np.arange(len(raw),0,-1)/len(raw), color=line.get_color(),
                   linestyle="--", alpha=.8, label=f"t={int(d['t'])}, iid pilot")
    b.set(xscale="log", yscale="log", xlabel="Single-draw escape, W=16, R=10",
          ylabel="Estimated survival probability")
    b.set_ylim(bottom=1e-6)
    b.legend(fontsize=7)
    fig.savefig("diagnostics.png", dpi=180)
    plt.close(fig)


def create():
    data = json.loads(Path("analysis.json").read_text())
    archives, rare, deep, tails = (data[key] for key in ("archives", "rare", "deep", "tails"))
    conditional, long, far, pilot, proxy = (
        data[key] for key in ("conditional", "long", "far", "pilot", "proxy")
    )
    refined = data["refined"]
    precision, ratios = archive_tables(archives)
    conf = 100*(1-DELTA)
    free = data["validation"]["free"]
    finite_validation = [values[1] for key, values in data["validation"].items()
                         if key.startswith("disorder_")]
    early_table = table(["t", "Direct exterior", "Subtraction", "Bessel value", "Direct relative error"],
                        [[t, g(p, 7), g(c, 7), g(ex, 7), g(err, 3)] for t,p,c,ex,err in free])
    longest = long[-1]
    near = next(a for a in archives if a["label"] == "near one")
    small = next(a for a in archives if a["t"] == 256 and a["R"] == 10)
    r16_2 = next(a for a in rare if (a["W"],a["t"]) == (16,2))
    r8_2 = next(a for a in rare if (a["W"],a["t"]) == (8,2))
    r16_16 = next(a for a in rare if (a["W"],a["t"]) == (16,16))
    r16_8 = next(a for a in rare if (a["W"],a["t"]) == (16,8))
    smallest_width = min((d["ci"]["betting_cs"]["radius"] / d["mean"], a["W"], a["t"], d["length"])
                         for a in rare for d in a["methods"])
    successes = [(a["W"], a["t"]) for a in rare
                 if a["methods"][0]["ci"]["betting_cs"]["radius"] <= .1*a["methods"][0]["mean"]]
    seq_cases = [small, longest]
    sequence = table(["(W,R,t)", "Prefix", "Betting interval", "Running intersection"], [
        [(d["W"],d["R"],d["t"]), n, fmtci(dict(lo=lo,hi=hi),5), fmtci(dict(lo=ilo,hi=ihi),5)]
        for d in seq_cases for n,lo,hi,ilo,ihi in d["seq"]])
    weighted = table(["W", "t", "Length", "Weighted estimate ± SE", "Weight ESS/N", "Betting CS"],
        [[a["W"], a["t"], d["length"], f"{g(d['mean'],5)} ± {g(d['se'],2)}", g(d["weight_ess"],3),
          fmtci(d["ci"]["betting_cs"])]
         for a in sorted(rare,key=lambda a:(a["W"],a["t"])) for d in a["methods"][1:]])
    deep_table = table(["t", "Draws", "Direct mean", "Betting CS", "Relative radius",
                        "Mean deterministic width", "M01 subtraction mean"],
        [[d["t"], d["n"], g(d["mean"],6), fmtci(d["ci"]["betting_cs"]),
          f"{d['ci']['betting_cs']['radius']/d['mean']:.2%}", g(d["spread"],3),
          g(float(d["reference"]),5)] for d in deep])
    tail_table = table(["t", "Mean across chains ± replicate SE", "MC / tilted maximum",
                        "Accepted", "Chain variance–work gain", "Splitting mean ± replicate SE",
                        "Splitting variance–work gain", "Final-level extinction"],
        [[d["t"], f"{g(d['chain_mean'])} ± {g(d['chain_se'],2)}",
          g(d["pilot_maximum"],3)+" / "+g(d["maximum"],3), f"{d['chain_acceptance']:.0%}",
          g(d["chain_gain"],3), f"{g(d['split_mean'])} ± {g(d['split_se'],2)}", g(d["split_gain"],3),
          f"{d['split_zero']}/{d['split_replicates']}"] for d in tails])
    ccdf = table(["t", "Escape threshold", "IID pilot survival", "Reweighted survival",
                  "Unweighted biased-chain survival"],
                 [[d["t"], g(q,3), g(raw,3), g(corrected,3), g(tilted,3)]
                  for d in tails for q,corrected,raw,tilted in d["tail"]])
    tail_replicates = "\n".join(
        rf"- At \(t={d['t']}\), {d['chains']} chains retained {d['chain_length']:,} states each after "
        f"{d['burn']} burn-in iterations. The ratio-estimator batch ESS per chain was "
        f"{g(min(d['chain_ess']),3)}–{g(max(d['chain_ess']),3)}. The fixed splitting levels were "
        f"{', '.join(g(v,3) for v in d['split_levels'])}. Mean work was {d['split_evals']:.0f} evaluations "
        f"per replicate, accepted mutation fraction was {d['split_acceptance']:.0%}, and estimated final-level "
        f"probability was {d['split_tail']:.3g}." for d in tails)
    rao = table(["W", "t", "Integrated site", "Draws", "Gauss nodes", "Variance gain",
                 "Gain per solve", "Timed gain", "Cheap-rule drift ± paired SE", "Gauss betting CS"],
        [[d["W"], d["t"], d["site"], d["n"], d["q"], g(d["potential"],3),
          g(d["exact_gain_per_solve"],3), g(d["gain"],3),
          f"{g(d['cheap_shift'],3)} ± {g(d['paired_se'],2)}", fmtci(d)] for d in conditional])
    proxies = table(["W", "t", "Holdout draws", "Landscape correlations", "Coarse L=10 correlation",
                     "Projected gain", "Realized gain incl. calibration and training",
                     "Control interval", "Width / plain held-out width"],
        [[d["W"], d["t"], d["n"]-d["train"], ", ".join(g(v,3) for v in d["correlations"][:3]),
          g(d["correlations"][-1],3), g(d["opt_gain"][-1],3), g(d["actual_gain"],3),
          fmtci(dict(lo=d["ci"][0],hi=d["ci"][1])), g(d["width_ratio"],3)] for d in proxy])
    long_table = table(["L", "t", "Draws", "Mean", "Mixture betting CS", "Pilot betting CS", "Pilot CS max deviation",
                        "Mean / max boundary allowance", "Numerical allowance"],
        [[d["L"], d["t"], d["n"], g(d["mean"],6), fmtci(d["ci"]["betting_cs"]),
          fmtci(d["ci"]["betting_pilot_cs"]), g(d["ci"]["betting_pilot_cs"]["radius"],3),
          g(d["volume"],3)+" / "+g(d["max_volume"],3),
          g(d["numeric"],3)] for d in long+far])
    pilot_table = table(["W", "L", "Times", "Mean Duhamel allowances",
                         "Largest paired drift vs outer box at last t", "CPU seconds/draw at last t"],
        [[d["W"], d["L"], ", ".join(map(str,d["times"])), ", ".join(g(x,3) for x in d["error"]),
          g(d["paired_max_drift"][-1],3), g(d["cpu"]/d["n"],3)]
         for d in sorted(pilot,key=lambda d:(d["W"],d["L"]))])
    names = ("Hoeffding", "Empirical Bernstein", "KL", "Bentkus", "Anderson (DKW radius)", "Betting", "CLT")
    forecast = table(["Interval", "Mid-P, absolute 0.01", "P≈0.003, absolute 0.01",
                      "P≈0.003, relative 10%"],
        [[name, *[f"{i:,}" for i in data["forecast"][key]]] for name,key in zip(names,METHODS)])
    exact = table(["W", *[f"t={t}" for t in (16,32,64,128)]],
        [[W, *[g(d["cpu"],3) for d in data["timing"] if d["W"] == W]] for W in (1,2,4,8,16)])
    projection = table(["W", "t", "Draws local / compact", "Spatially bounded L / GiB", "CPU h spatial bound",
                        "Exact-locality GiB / CPU h", "Compact L (fit)", "Compact s/draw",
                        "Compact CPU h (scenario)"],
        [[d["W"], f"{d['t']:,}", f"{d['n']:,} / {d['compact_n']:,}",
          f"{d['local_L']:,} / {g(d['local_gib'],3)}", g(d["local_hours"],3),
          f"{g(d['m01_gib'],3)} / {g(d['m01_hours'],3)}",
          d["compact_L"], g(d["compact_cpu"],3), g(d["compact_hours"],3)] for d in data["extrapolation"]])
    late_roundoff = [g(d["worst_roundoff_scale"],3) for d in data["extrapolation"] if d["t"] == 10_000]
    frontier = table(["W", "R", "Draws for 0.01", "CPU h at t=64", "CPU h at t=128",
                      "Draws for 0.001", "0.001 CPU h at t=64"],
        [[d["W"], d["R"], f"{d['n']:,}", g(d["whole"]["64"],3), g(d["whole"]["128"],3),
          f"{d['n_milli']:,}", g(d["milli_hours"],3)]
         for d in data["core_frontier"]])
    paired = data["paired"]
    combined = data["combined"]
    far_note = ""
    far_cost = 0.
    refined_note = ""
    if far:
        final = far[-1]
        far_pair = data["paired_far"]
        far_cost = final["cpu"]
        far_note = (
            f"The independently seeded extension used half-width {final['L']} as suggested by "
            f"the pilot radius projection. It reached t={final['t']:,} with "
            f"{final['n']:,} draws in {final['cpu']/3600:.3g} CPU-hours and "
            f"a {conf:g}% mixture-betting interval {fmtci(final['ci']['betting_cs'])}. "
            f"It repeats t={far[0]['t']:,} at the larger radius for an independent comparison. "
            f"The paired change from t={far_pair['begin']:,} to t={far_pair['end']:,} "
            f"was {far_pair['mean']:.4g} with interval {fmtci(far_pair)}. "
            f"At the final time, {final['volume_above_002']} realizations had a boundary allowance "
            f"above 0.02. The largest allowance contributed {final['top_volume_share']:.1%} "
            f"of their total over all draws."
        )
        if combined:
            far_note += (
                f" Pooling the independent draws at their common time t={combined['t']:,} "
                f"gives {combined['n']:,} samples and a pilot-betting interval "
                f"{fmtci(combined['ci']['betting_pilot_cs'])}. The test uses each draw’s own "
                f"enclosure, with the same slope chosen from the independent pilot."
            )
        if refined:
            replay = refined[-1]
            far_cost += replay["cpu"]
            refined_note = (
                f"The capped pilot bet lost upper-end power when an upper sample enclosure "
                f"reached one. The mixture kept positive wealth on gentler bets. "
                f"I replayed the {replay['expanded']} fields whose final boundary allowance was above "
                f"{replay['trigger']:g}, enlarging the half-width to {replay['L']} while retaining "
                f"the original disorder on the overlap. Independent rim potentials extend the same "
                f"coupled infinite-field draw. Intersecting both valid enclosures is allowed under "
                f"this selection rule. The mean smaller boundary allowance at the final time is "
                f"{g(replay['volume'],3)}. The mixture interval is "
                f"{fmtci(replay['ci']['betting_cs'])} and the pilot-betting interval is "
                f"{fmtci(replay['ci']['betting_pilot_cs'])}. The replays took {replay['cpu']:.2g} "
                f"additional CPU-seconds."
            )
    small_n = data["forecast"]["betting_cs"][-1]
    contamination = math.ceil(math.log(DELTA/2)/math.log1p(-.0003/(1.-.003)))
    relative_hours = small_n * small["cpu"] / small["n"] / 3600.
    nonvacuous = ", ".join(f"W={w}, t={t}" for w,t in successes) if successes else "none of the tested draws"
    cpu_estimate = (longest["cpu"] + far_cost + sum(d["cpu"] for d in pilot)
                    + sum(c["cpu"] for d in rare for c in d["methods"])
                    + sum(d["cpu"] for d in deep)
                    + sum(d["chain_cpu"]+d["split_cpu"] for d in tails)
                    + sum(d["time"] for d in conditional))
    report = rf"""# M26_sampling2 — Certified sampling of Anderson escape

## 1. Method in one paragraph

For the lattice and centre-site state in the benchmark, I combine single-draw Chebyshev propagation with bounded-mean confidence procedures. On stored M01 draws I compare a fixed mixture of one-sided betting martingales with range, variance, binomial-tail and order-statistic intervals. I then compute the exterior probability directly and test two corridor importance mixtures, multicanonical Markov chains and fixed-level splitting. A Gauss rule integrates one site conditional on the rest. Held-out tests compare landscape proxies and cheap coarse Dirichlet dynamics. For the strongest disorder I propagate a compact square in time slabs, integrating a certified bound on the boundary flux separately for every realization.

- H. Tal-Ezer and R. Kosloff (1984), *An accurate and efficient scheme for propagating the time dependent Schrödinger equation*. [DOI](https://doi.org/10.1063/1.448136)
- I. Waudby-Smith and A. Ramdas (2024), *Estimating means of bounded random variables by betting*. [JRSS B](https://academic.oup.com/jrsssb/article/86/1/1/7043257)
- S. R. Howard, A. Ramdas, J. McAuliffe and J. Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*. [DOI](https://doi.org/10.1214/20-AOS1991)
- V. Bentkus (2004), *On Hoeffding’s inequalities*. [DOI](https://doi.org/10.1214/009117904000000360)
- T. W. Anderson (1969), *Confidence Limits for the Expected Value of an Arbitrary Bounded Random Variable with a Continuous Distribution Function*. [Stanford](https://statistics.stanford.edu/technical-reports/confidence-limits-expected-value-arbitrary-bounded-random-variable-continuous)
- N. Smirnov (1948), *Table for Estimating the Goodness of Fit of Empirical Distributions*. [DOI](https://doi.org/10.1214/aoms/1177730256)
- A. Maurer and M. Pontil (2009), *Empirical Bernstein Bounds and Sample Variance Penalization*. [Paper](https://arxiv.org/abs/0907.3740)
- A. K. Hartmann (2024 preprint), *Numerical Aspects of Large Deviations*. [Paper](https://arxiv.org/abs/2412.04338)
- F. Cérou and A. Guyader (2007), *Adaptive Multilevel Splitting for Rare Event Analysis*. [DOI](https://doi.org/10.1080/07362990601139628)
- M. Filoche and S. Mayboroda (2012), *Universal mechanism for Anderson and weak localization*. [DOI](https://doi.org/10.1073/pnas.1120432109)

## 2. What is computed exactly and what is approximated

The archived calculations use the stored M01 production samples, counted once and ordered by filename and original draw order. I carry their truncation and arithmetic allowances forward, and use their per-draw domain errors where applicable. These comparisons reuse their disorder and their estimates.

Fresh short and intermediate runs use the Chebyshev expansion of the static Dirichlet Hamiltonian with spectral scaling (a=4+W/2), sum the squared real and imaginary amplitudes outside the observation box, and couple rounded uniform draws to the continuous law. The local computation enforces the Manhattan forward cone of the polynomial. Its domain radius is chosen by a deterministic error test. The long-time computation uses a smaller, fixed square and advances the full compact state in slabs of width ({longest['h']}). The quadrature integrates squared boundary amplitudes, followed by Cauchy–Schwarz on each slab. I split the real and imaginary recurrences and rotate the boundary columns by exact sign changes and component swaps so the Gauss evaluation uses one real matrix product.

The importance proposal is half uniform. Its other half chooses one of four axial paths, then on each edge draws the child from the whole distribution with probability (3/4) and from the parent’s quartile with probability (1/4). The path lengths are 4 and 11. Under the uniform law the density ratio of a path alternative is the product of (7/4) at matched quartiles and (3/4) on the other edges. The mixture ratio includes all paths. Each probability is multiplied by the reciprocal of that ratio. The same dyadic bins are used in continuous and discrete space.

For multicanonical sampling, the inverse of smoothed pilot bin counts defines a fixed tilt over the computed escape. Refreshing independently chosen sites has a symmetric transition relative to the product disorder law. Metropolis acceptance using the tilt makes the biased law invariant. Unbiasing uses the reciprocal tilt and a ratio of sums. Splitting uses pilot-selected fixed thresholds. At each level I record the contribution from particles below the next threshold, multiply retained mass by the surviving fraction, resample survivors uniformly with replacement, and mutate them by the same uniform-reversible kernel restricted to the threshold. The fixed-level particle estimator targets the sum of those disjoint contributions and the final remainder.

For conditional averaging I integrate the centre or the site three hops along an axis, holding the rest fixed. The same stencil is evaluated independently at each Gauss node. For the landscape proxies I solve the shifted positive Dirichlet equation by Jacobi iterations on the cropped field, for both signs of the potential. The reported features are a sign-even centre value, nearest-neighbour mean, and inner-square mean. The coarse physics proxy uses the same finite time and a smaller Dirichlet domain. Its coefficient is trained on the first quarter of the paired draws and evaluated on the remainder, with an independent sample to estimate the proxy mean.

## 3. Error control

**Deterministic propagation.** For any \(u>0\), the Bessel generating function on the circle of radius \(e^u\) bounds the Chebyshev amplitude tail by \(2\exp(at\sinh u-(K+1)u)/(1-e^{{-u}})\). Arb encloses the discrepancy of the actual coefficients using the audited M01 DFT and alias bound. At each step the absolute stencil has operator norm at most \(a\). The inhomogeneous recurrence propagates the local rounding residual with \(\|U_j(H/a)\|\le j+1\), where \(U_j\) is the Chebyshev polynomial of the second kind. The endpoint and Gauss reductions use nonnegative square sums and outward floating-point allowances. I bound the exterior norm before squaring it. The shorter direct solves use M10’s two-leg weighted-propagation bound \(8t\exp(2t\sinh u-(2L+1-R)u)\) for the domain bias of the exact probability. The continuous-law coupling uses the diagonal-perturbation Duhamel estimate and a dyadic grid. These enclosures use the binary64 arithmetic model of the M01 audit.

The uniform support cap also uses a one-coordinate argument. Let \(q_j(t)\) be the norm on the half-plane \(x_1\ge j\). The coupling across the adjacent slices has norm one. Duhamel with the restricted unitary gives \(q_j(t)\le\int_0^t q_{{j-1}}(s)\,ds\) from a centre-site start. Since \(q_0\le1\), summing the probabilities in the four outer half-planes gives \(P_{{\rm esc}}\le 4[t^{{R+1}}/(R+1)!]^2\) realization by realization. I intersect it with the unit interval and the M01 hopping-series cap.

The half-plane cap has the correct leading coefficient as \(t\to0\). There is one shortest hopping path to each of the four nearest exterior sites. Diagonal disorder does not enter those amplitudes at leading order. Thus an extremely small absolute escape can still have a favorable support-to-mean ratio.

The early-time stress test sharpens the arithmetic audit for the exterior. Computed and exact Chebyshev states of degree \(k\le R\) both vanish there, so they contribute no recurrence, coefficient or dot-product roundoff to that projection. The Bessel tail still contributes. In the hopping Dyson expansion with diagonal evolution between hops, terms below \(R+1\) hops vanish in either disorder grid. For the other terms the diagonal-phase products differ by at most \(t\|\Delta V\|\) times their hopping norm bound, by telescoping over the time gaps. Thus the grid coupling on the exterior amplitude gets an additional factor at most \(\min(1,\sum_{{k\ge R+1}}(4t)^k/k!)\).

**Compact domain.** For the boundary hopping block \(\Gamma\), the state error is bounded by the time integral of \(\|\Gamma\psi_L(s)\|\). Since \(\|\Gamma\|^2=2\), the \(2q\)-th time derivative of its squared norm is bounded by \(2(2a)^{{2q}}\). I apply the M01 Arb Gauss–Legendre remainder, its exact node and weight audit, and the repeated-slab drift allowance. The integral bounds the probability error by trace distance. Bounding the projected escape norm before squaring tightens this further, with an additional continuous-grid allowance when taking that intersection. Every draw contributes an enclosure, including draws whose volume bound is large.

**Finite-sample inference.** With normalized lower and upper observations, the two tests operate on the lower values and the complements of the upper values. Outward quantization makes each a lower observation for its respective target. Each reported test receives total failure probability ({DELTA:g}), divided equally between the two directions. For Hoeffding and the Maurer–Pontil empirical Bernstein test I use the sample mean and sample variance of those endpoint data. The KL test uses convex domination of the exponential moment by the Bernoulli exponential moment. Bentkus inverts (e) times the log-linearly interpolated binomial survival function. Anderson integrates one-sided empirical-CDF bands, using the exact uniform Smirnov survival sum verified by Arb and a DKW fallback. The uniform Kolmogorov radius covers discrete inputs by the quantile coupling. Arb verifies a rejecting endpoint before a root is reported. The CLT widths are diagnostics calculated from the nominal observations.

For a proposed mean \(m>0\) and any preset fraction \(c\in[0,1]\), the product of \(1-c+c\,Y_i/m\) is a nonnegative test supermartingale if the true mean of the lower observations is at most \(m\). A convex mixture over the preset fractions remains valid. It decreases with \(m\), so a rejection gives a lower endpoint. Applying the same argument to the complementary upper observations gives the upper endpoint. Ville’s inequality gives simultaneous coverage across draw prefixes within each cell, including the displayed running intersections. All CSV cells are pointwise across physical parameters. Each interval method uses its own confidence budget, so a post-hoc minimum across methods would require a multiple-testing adjustment.

The betting comparison also works pathwise. Substituting certified lower observations gives at most the wealth evaluated on the latent exact independent draws. The same holds for the complements of upper observations. This justifies improving selected numerical enclosures after inspection, even if the resulting endpoints depend on data from other draws.

The long-time primary interval uses a second betting design with a constant slope estimated from the independently seeded compact pilot and clipped at \(1/m\). The factor \(1+\min(\lambda,1/m)(Y_i-m)\) is nonnegative and decreases with \(m\). I use \(\lambda=\sqrt{{2\log(2/\delta)/N_{{\rm plan}}}}/s_{{\rm pilot}}\) with a small floor on the pilot standard deviation. This test remains valid over prefixes, conditional on the pilot. At the final time the fitted slope was {g(longest['slope'],4)}.

**Other estimators.** The corridor law has \(p/q\le2\) by construction, and its density ratio is enclosed on the same quartile coupling. Thus the betting and empirical Bernstein certificates apply with twice the support cap. A squeeze-only proposal could leave some disorder with zero proposal density. The chain and splitting comparisons use independent replicate spreads as exploratory diagnostics. Finite-chain mixing is unchecked, and the variance estimates for splits can be sensitive to shared ancestry. The Gauss probability remainder uses \(|\partial_v^m P_{{\rm esc}}|\le(2t)^m\), obtained from time-ordered rank-one insertions and the product rule. Arb encloses the node and weight errors and the direct solver encloses each node’s probability. The control residual and its calibration each receive half the failure budget, for a joint {conf:g}% pointwise control interval. The proxy computation defines a bounded function of the random grid, so centering that same function suffices. The analysis assumes independent ideal random bits and uses seeded pseudorandom draws in the implementation.

## 4. Results

**Independent validation.** The Bessel outside probability uses a positive one-dimensional tail sum and \(P_{{\rm esc}}=s(2-s)\). The cancellation at these times comes from rounding the inside mass near one. The largest observed change from expanding the disordered Dirichlet square in the validation set was {g(max(finite_validation),3)}. The rotated real compact integrator and the original complex integrator agreed within {g(max(abs(np.array(data['validation']['compact'][0][0])-np.array(data['validation']['compact'][1][0]))),3)} in escape on the paired validation field.

{early_table}

**Certificate comparison on identical M01 draws.** The intervals are nominally ({conf:g}%) pointwise, while betting also covers prefixes of the given cell. The CLT column gives full diagnostic width. The ratios use actual clipped full widths. Anderson and KL adapt to proximity to the support edges. Betting also exploits the concentration of the draw distribution inside that support.

{precision}

{ratios}

For the archived small-escape cell at (t={small['t']}) the betting width is ({small['ci']['betting_cs']['width']/small['ci']['emp_bernstein']['width']:.1%}) of equal-confidence empirical Bernstein width and ({g(small['ci']['betting_cs']['width']/small['ci']['clt']['width'],3)}) times the CLT width. At (W={near['W']},t={near['t']},R={near['R']}), those ratios are ({near['ci']['betting_cs']['width']/near['ci']['emp_bernstein']['width']:.1%}) and ({g(near['ci']['betting_cs']['width']/near['ci']['clt']['width'],3)}). The stored reference interval remains a comparison on the same realizations. It allocates failure probability across two inequalities, while each method in the ratios receives the full marginal budget.

{sequence}

**Rare direct and tilted runs.** These independently seeded results use (R=10) throughout. The variance gains compare per-draw estimator variances at equal stencil counts. The CPU gains also charge the mixture-generation overhead and reflect timing variation on the shared machine. The iid and weighted betting intervals target the same mean. At (W=16,t=16) the largest iid realization had escape ({g(r16_16['maximum'],3)}), and the top decile contributed ({r16_16['top_decile']:.1%}) of the sample sum. At (t=2) the deterministic support cap is small enough to certify relative accuracy for one of the tested disorders, even though its mean is below the means at later times.

{rare_table}

{weighted}

The largest measured equal-solve gain is the short corridor at \(W=16,t=8\), at {g(r16_8['methods'][1]['gain'],3)}-fold. The largest iid observation was {g(r16_8['maximum'],3)}. As a sensitivity diagnostic, removing each law’s own maximum changes the variance ratio to {g(r16_8['methods'][1]['trim_gain'],3)}-fold. The certified intervals use all observations.

The separate early-time stress test uses \(W=16,R=10\) and the exterior-only arithmetic audit. Its reported scale can be compared with the M01 subtraction mean near the binary64 precision limit. The mean deterministic enclosure width includes the grid, polynomial and domain allowances, while the betting interval also accounts for sampling.

{deep_table}

**Tail exploration.** The following values and nominal equal-evaluation gains are estimates from independent chains or independent splitting runs. They include production burn-in and splitting mutation evaluations, and charge each method its own pilot. Observing a large escape in the biased chain establishes that the threshold is attainable. Probabilities near unvisited tail bins are unresolved. The reweighted and unweighted survivals illustrate how strongly the tilt changes the sampled distribution.

{tail_table}

{tail_replicates}

{ccdf}

![Interval width ratios and estimated rare-escape survival curves](diagnostics.png)

**Conditional and control calculations.** The gain per solve compares variance times the number of stencil solves. Exact conditional expectation reduces population variance. A measured ratio of variances can fall below one because both estimates use finite samples. The cheap Gauss diagnostic uses a three-point rule. Its paired difference from the audited quadrature measures the error on the sampled fields. The largest analytic quadrature remainder among the conditional cells was {g(max(d['analytic_error'] for d in conditional),3)}.

{rao}

The landscape correlations are measured on held-out draws. The last columns use the coarse dynamics as a control with a separately estimated mean. Projected gain uses the optimal relative allocation at the measured cost and variance. Realized gain also charges coefficient training and the actual finite calibration budget. The width ratio compares the control interval with a plain betting interval on the same held-out observations at the same confidence.

{proxies}

**Compact runs at \(W={longest['W']},R={longest['R']}\).** The production cube has half-width \({longest['L']}\) and slab polynomial degree \({longest['K']}\). Every row reuses the same trajectories within a domain size. The first run reaches \(t={longest['t']}\) with {longest['n']:,} draws and {longest['cpu']/3600:.3g} draw CPU-hours. The paired change from \(t={paired['begin']}\) to \(t={paired['end']}\) is {paired['mean']:.4g}, with a {conf:g}% pointwise interval {fmtci(paired)} from a separate betting test of the paired difference.

The second half of the compact production batches averaged {g(longest['recent_cpu_per_draw'],3)} CPU-seconds per draw with the fused stencil. The actual elapsed totals include initial batches timed before that optimization. The \(t=10^3\) compact projection uses the more recent measured rate.

The original main block had {LONG_N*LONG_PLAN_SHARDS:,} draws. I added a fixed block of {(LONG_SHARDS-LONG_PLAN_SHARDS)*LONG_N:,} draws after checking its confidence-sequence width at \(t={longest['t']}\). The slope for the primary test stays at its original independently piloted value. The separate pooled comparison uses the original main block.

{far_note}

{long_table}

{refined_note}

## 5. Complexity

With (K) of order (at) at late times and a causal radius proportional to (t), a direct single-time sample costs (O(KL^2)=O(at^3)) at fixed observation radius and tolerance, and uses (O(L^2)) storage. Increasing (R) extends the distance that must be resolved and increases the projection cost. Compact propagation with fixed slab width (h) and degree (K_h) costs (O((t/h)(K_h L^2+qK_h L))), where (q) is the Gauss order. This is linear in (t) for a fixed sufficiently large domain. Larger degrees, spatial radii, and boundary accuracy targets enter through the specified tail bounds. The measured CPU seconds per draw for direct propagation at (R=3) include disorder generation. They are for this implementation and workspace load.

The corridor adds work proportional to its length to each direct solve. Each Markov proposal, accepted or rejected, costs one solve, and each splitting level charges every mutation of each retained particle. The one-site Gauss rule multiplies the number of solves by its order, which grows with \(Wt\) under the derivative bound. A landscape iteration costs \(O(L_c^2)\) on its crop, and a coarse propagation costs \(O(atL_c^2)\) at fixed coarse half-width \(L_c\). The calibration budget matters whenever the proxy mean is estimated.

{exact}

Paired compact pilots share the same cropped draws across (L) at each disorder. The domain estimates already include the integration bound. The radii used for the weak-disorder pilots can yield virtually identical observed local escape before the rigorous Duhamel bound is small.

{pilot_table}

For the sample-budget projections below, both endpoints must stay within the target distance of the estimate. Hoeffding costs \(O(U^2\log(1/\delta)/\epsilon^2)\) draws at support cap \(U\). Empirical Bernstein has a variance term of order \(s^2\log(1/\delta)/\epsilon^2\) and a range term of order \(U\log(1/\delta)/\epsilon\). Betting can reduce the latter constant, with the largest benefit in distributions concentrated far from the upper support edge. The projections plug in the empirical distribution at \((4,10,64)\), or rescale the archived \((16,10,256)\) draws to mean \(0.003\). They omit numerical and volume bias and use the explicit DKW radius for the forecast Anderson intervals. At the observed M01 CPU rate, the rare-cell betting forecast for 10% relative error is {relative_hours:.3g} CPU-hours. Mixing a fraction \(0.0003/(1-0.003)\) of unit escape draws into a distribution of mean \(0.003\) shifts that mean by the target half-width. It takes roughly {contamination:,} draws to push the probability of missing those draws below the one-sided failure budget. This illustrates the sample scale needed to rule out rare large escapes without stronger distributional assumptions.

{forecast}

For the longer-time cost comparison I project \(R=3\) and half-width \(0.01\). The spatially bounded stencil uses the audited radius rule and the measured \(K L^2\) rate at the largest direct timing. The exact-locality column scales the archived M01 stencil cost by \(K^3\) and uses its larger polynomial-local radius, which makes the spatial truncation error zero. The compact column reserves \(0.001\) for finite-volume error and projects the sampled \(L\)-decay of boundary flux. At \(W=16\) it extrapolates the inferred radius logarithmically in time and uses the extension’s scale measurements when available. At \(W=4,8\) it uses diffusion-inspired square-root growth from the latest usable pilot. These are cost scenarios. New samples at those radii would still need to pass the realization-wise volume audit. The projected memory covers the principal stencil arrays. The statistical forecasts use measured long-time sample profiles at \(W=16\) and the \(t=64\) profiles at the other disorders.

{projection}

The spatially bounded and exact-locality costs omit extra precision charges. Combining the largest-order recurrence envelope with the coefficient \(\ell_1\) bound gives binary64 probability roundoff scales of {", ".join(late_roundoff)} at \(t=10^4\), ordered by increasing disorder. A sharper arithmetic analysis, more precision, or a method with lower polynomial degree per step would be needed where that envelope uses the accuracy budget.

The rows below use the observed \(t=64\) distributions of all radii. I use the measured \(R=3\) per-draw costs as approximate work for the local stencil at each radius. The \(t=128\) column assumes that the draw distributions stay similar. The costs are projections for the stated absolute accuracy at {conf:g}% confidence.

{frontier}

The main recorded simulations account for ({cpu_estimate/3600:.3g}) CPU-hours in total, before additional small validation, pilot, proxy and analysis costs. A full rerun uses the archived inputs and reference already present in the benchmark. Run `./run.sh` here to reproduce the measurements, CSV, report and plot. The main compact run uses {LONG_SHARDS} sequential processes of {LONG_N} draws. The extension uses {FAR_SHARDS} processes of {FAR_N} draws. Sampling seeds are fixed. Timings reflect the machine’s load.

## 6. Trustable regime

- **Short rare events.** With the actual draws, the plain direct betting interval meets 10% relative accuracy at {nonvacuous}. The smallest realized radius-to-mean ratio among the tested rare estimators is ({smallest_width[0]:.1%}) at ((W,t)=({smallest_width[1]},{smallest_width[2]})) with corridor length ({smallest_width[3]}). The direct estimates at (t=2) are ({g(r8_2['methods'][0]['mean'],4)}) for (W=8) and ({g(r16_2['methods'][0]['mean'],4)}) for (W=16). Later rare cells remain sampling limited even where the exterior probability is numerically resolved.
- **Workstation.** One CPU-hour is enough for a projected \(0.01\) half-width through much of the core grid. The table gives cell-specific costs. The strong-disorder endpoint at \(t={longest['t']}\) has a certified radius of {g(longest['ci']['betting_pilot_cs']['radius'],3)} with pilot betting at {conf:g}% confidence after {g(longest['cpu']/3600,3)} draw CPU-hours. For small probabilities at late times, relative accuracy requires more samples than an absolute half-width of \(0.01\).
- **Cluster.** At (10^5) CPU-hours, local-stencil sampling around (t=10^3) is within the projected cost for the tested disorders at (R=3). Around (t=10^4), the local fallback approaches or exceeds that budget and the per-draw memory is greater than the benchmark limit. The strong-disorder compact route is much cheaper if the observed decay in boundary flux persists. The weaker-disorder compact forecasts depend sensitively on unverified radius growth.
- **Infinite time.** These are finite-time confidence procedures. Finite-volume diagonal-ensemble or time-averaged estimates require separate control of the infinite-volume and long-time limits. Increasing the number of samples at a finite physical time cannot certify that extrapolation.

## 7. Strengths / weaknesses / failure modes

- The betting sequence is valid across sample prefixes with a single per-cell failure budget. A small fixed collection of bets still pays a mixture penalty, and the upper tail remains range-limited when very few large observations are possible.
- Direct exterior evaluation preserves relative digits at probabilities below the precision of the inside-minus-one representation. The deterministic one-coordinate support bound can be much more consequential than changing the sampling inequality at those times.
- The corridor mixture is fully supported, easy to audit, and easy to sample. A large value of the unweighted tilted observable need not yield small variance after likelihood-ratio weighting. The tested gains are pilot-dependent and should be read alongside the weight and tail diagnostics.
- The multicanonical map visits much further into the tail than the iid pilot, with a noisy density reconstruction when samples are strongly correlated. Short splitting mutations reproduce many descendants of the same surviving disorder field.
- Single-site conditional integration gives limited variance reduction per stencil solve. The landscape proxies are sensitive to a restricted part of the spectrum, whereas the delta initial condition samples all energies. A coarse dynamical control can be more predictive, but an independent estimate of its mean still carries a sampling cost.
- The compact certificate pays for accumulated boundary norm, including rare realizations and possible late-time resonances. Weak disorder and an insufficient radius can make a finite-domain prediction look stable while its bound is large.

## 8. Generalisation

Bounded-mean betting and likelihood-ratio certification apply to other bounded channel observables. The deterministic phase-space box or probability support should be rederived for each initial state and lattice. The one-coordinate argument extends when adjacent layers couple by a bounded operator. Compact Duhamel bounds require a compressed representation of the boundary source. For interacting many-body systems, sampling arguments remain valid if each trajectory produces an enclosure, but the size of the local state and the propagation cost can grow exponentially.

## 9. Open ideas

- **Speculation.** An importance proposal trained on a broad coarse dynamical observable might cover more useful resonant paths than axial quartile matches. A fixed defensive uniform component would preserve bounded weights after training.
- **Speculation.** A compact radius chosen separately for every draw could reduce work by exploiting the distribution of boundary error. Recording an enclosure on every draw would retain coverage when some radii fail the target.
- **Speculation.** Evaluating the one-site conditional integral by reusing Hamiltonian moments under a rank-one update could remove most repeated stencil work. This would matter only where the held-out variance reduction is substantial.
"""
    Path("REPORT.md").write_text(report)
    make_plot(data)


if __name__ == "__main__":
    create()
