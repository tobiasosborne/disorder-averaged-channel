"""Render REPORT.md using the production diagnostics and benchmark references."""
from __future__ import annotations

import csv
from cluster_tail import bias_bound
import math
from collections import defaultdict

import numpy as np

from study import BENCH, BLOCK_CAP, CONTROL_ORDER, HERE, RADII, RANGES, STAGES, TIMES


def records(filename):
    with open(HERE / filename, newline="") as stream:
        return list(csv.DictReader(stream))


def small_cluster_reference():
    path = BENCH / "methods" / "M14_strong_disorder" / "results.csv"
    with path.open(newline="") as stream:
        rows = [r for r in csv.DictReader(stream)
                if r["W"] == "8" and r["R"] == "0" and r["variant"] == "rooted_order_4"]
    return {r["t"]: r["P_esc"] for r in rows}


def table(headers, rows):
    return "\n".join(("| " + " | ".join(headers) + " |",
                      "| " + " | ".join("---" for _ in headers) + " |",
                      *("| " + " | ".join(map(str, row)) + " |" for row in rows)))


def f(x, digits=4):
    return f"{float(x):.{digits}g}" if x not in ("", None) else "—"


def prob(x):
    return f"{100 * float(x):.1f}%"


METHOD = r"""
# M25 strong-disorder diagonalisation and rooted rectangle expansion

## 1. Method in one paragraph

I diagonalize bare resonant components on a Dirichlet square and sweep exact two-label Jacobi rotations over successively longer distances. The small-angle rotations resum powers of hopping over detuning, while the component diagonalizations and large-angle rotations handle small denominators. An independently computed Schrödinger defect gives per-sample probability intervals, which are transferred to the continuous-disorder infinite-lattice mean at finite times. I also sum connected site weights grouped by the sides of their bounding rectangle. A difference of four exact rectangle calculations evaluates each truncation without enumerating its site clusters. The two calculations target uniform disorder and the central initial state.

- J. Z. Imbrie, *Multi-Scale Jacobi Method for Anderson Localization* (2016). [Communications in Mathematical Physics](https://doi.org/10.1007/s00220-015-2522-6)
- M. Rigol, T. Bryant and R. R. P. Singh, *Numerical Linked-Cluster Approach to Quantum Lattice Models* (2006). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.97.187202)
- A. B. Kallin, K. Hyatt, R. R. P. Singh and R. G. Melko, *Entanglement at a Two-Dimensional Quantum Critical Point: A Numerical Linked-Cluster Expansion Study* (2013). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.110.135702)
- A. Maurer and M. Pontil, *Empirical Bernstein Bounds and Sample Variance Penalization* (2009). [Paper](https://arxiv.org/abs/0907.3740)

## 2. What is computed exactly and what is approximated

**Rotations.** The initial resonant graph has a nearest-neighbour edge when the bare detuning is at most twice the hopping. I use dense symmetric diagonalization on each connected component with at most {cap} labels and assign its eigenvectors to the original site labels in energy order. Larger components are left for the pair sweeps. After the block change of basis, a sweep sorts eligible label pairs by the magnitude of the transformed hopping at the start of the sweep and visits each pair once. The pair eigensolve uses the small-angle branch, with first-order angle proportional to hopping divided by detuning. It removes the selected coupling at the moment of rotation and regenerates other couplings. Separate runs restrict the Manhattan distance between labels to {ranges}. The sweep count is the iteration order of this calculation. A product of restricted rotations can spread an eigenvector over greater distances than the individual rotations. The final unrestricted sweeps, called *polish* in the CSV, start from the last stage at the largest restricted range. They measure what would be gained by removing the range restriction. Exact dense diagonalization of the same sample and box is used as an independent control. Repeated hops on a single near-resonant bond motivate the exact local rotations, since increasing the hopping order alone need not increase the power of $1/W$. [M04 report](../M04_time_series/REPORT.md)

For each stored real matrix $U$ and diagonal $D$, I compute the finite-time approximation $Ue^{-itD}c$ with $c=U^Te_0$. The finite-square Cesàro approximation is $\sum_j c_j^2\sum_{x\notin\Lambda_R}U_{xj}^2$. The finite-time certifier uses the stored matrices and the original sparse Hamiltonian. For the Cesàro calculation, simple eigenvalues are almost sure under continuous onsite disorder in finite volume. I report the finite-volume values and compare their drift with other volumes.

**Rooted rectangular truncation.** Define $F_{ab}$ to be the expectation of the *sum* of escapes from every root of an $a$ by $b$ rectangle, with $\Lambda_R$ centred at the corresponding root. For any finite site set, Möbius inversion of this root sum gives connected site weights, since the root sum is additive over disconnected components. Group these weights by the sides $i,j$ of their translated bounding rectangles into coefficients $B_{ij}$. Each coefficient has $(a-i+1)(b-j+1)$ embeddings in $F_{ab}$ when both sides fit. Thus the mixed difference $S_m=F_{mm}-F_{m-1,m}-F_{m,m-1}+F_{m-1,m-1}$ sums every rooted connected weight with bounding sides at most $m$. Order $m$ includes clusters with up to $m^2$ sites. The four rectangles within one draw share one disorder tile, and different orders use independent streams. A single rectangle eigensolve evaluates every root, time and observation radius. The series truncation omits the weights that span longer sides. I apply binomial Euler averaging of the last five partial sums and the three-point Shanks transform to extrapolate the rectangle sequence.

## 3. Error control

**Finite time.** Write $A=H_LU-UD$, $r_F\ge\|A\|_F$ and $\eta\ge\|U^TU-I\|_F$. The Gram defect also bounds $\|UU^Te_0-e_0\|$. The inhomogeneous Schrödinger equation bounds the wavefunction error on the square by $\eta+t r_F(1+\eta)$ before evaluation roundoff and disorder discretization. In the actual calculation I also use $b=|A||c|$, which gives a pointwise upper bound on the magnitude of the defect vector at all times. Its Euclidean norm can replace $r_F(1+\eta)$ when smaller.

I enclose the infinite-lattice retention amplitude by two comparisons. For a coordinate half-plane at distance $d$, the transition norm is at most $s^d/d!$. Iterating Duhamel across the intervening parallel cuts proves this bound, since the hopping across each individual cut is a partial isometry. In the first comparison, a path through a missing bond requires crossing from the origin to coordinate $L+1$ and returning from coordinate $L$ to the retained strip. The Duhamel convolution of the two one-coordinate bounds gives $\min(2,4t^{2L+2-R}/(2L+2-R)!)$ for the amplitude error. In the second comparison I extend $Ue^{-itD}c$ by zero and bound its residual directly on the infinite lattice. The part inside the square is bounded by $b$. For the shell at distance $d$ from the observation box, split into at most four disjoint pieces by an observation face at that distance. The sum of their norms is at most twice the shell norm, and each Duhamel time integral is bounded by $\min(t,t^{d+1}/(d+1)!)$. The sources across the four exterior sides are bounded by the side norms of $|U||c|$ and have $d=L+1-R$. I take the smaller retention amplitude error, convert it into a probability interval using the triangle inequality, and intersect with the interval from the finite-square outside amplitude plus the volume probability allowance. The escape probability also has the deterministic cap $\min(1,4[t^{R+1}/(R+1)!]^2)$ from the four exterior half-planes.

**Numerical and sampling allowances.** Onsite midpoint draws use {bits} random bits and the reported disorder values are powers of two. The midpoint coupling changes the Hamiltonian by at most $W2^{-49}$ in operator norm. A unitary comparison charges $tW2^{-49}$ in the wavefunction norm. The certifier checks the sizes of the rotation and energy entries and validates the residual independently of the eigensolver or Jacobi update. Each sparse residual entry has at most four neighbour terms and two products. Its rounding error is below $2^{-38}$ per entry on the checked range. For the Gram products each column norm is below two, verified first with the crude entrywise dot-product bound, so the Frobenius rounding allowance $2^{-46}n^2$ covers the resulting dot-product errors. For the absolute matrix-vector profiles, $2^{-35}n$ per row covers residual rounding and the binary64 dot-product error at the largest checked site count $n$. The residual and profile norms inflate the sum-of-squares evaluation by $1+2^{-28}$.

Phases are evaluated by a degree-{phase_order} Taylor polynomial at the dyadically scaled argument of magnitude at most one half, followed by {phase_squarings} squarings. The Taylor tail is at most $e^{1/2}(1/2)^{19}/19!$. At each Horner step the propagated arithmetic error contracts by at least a factor of two, with local error below $2^{-49}$. The starting phase error before squaring is bounded by $2^{-46}$. At phase error $e$, one squaring increases it to at most $(2+e)e+2^{-48}$ on the near-unit-modulus range used here. The net phase allowance in the vector norm is $2^{-25}$, including multiplication by $\|U\|\|c\|$. The extra $2^{-42}n^2$ covers phase-weighted products and projected norm evaluation. Strip bounds and caps are evaluated as rationals and rounded upward. Final probability arithmetic has an additional $2^{-36}$ allowance. These allowances assume standard binary64 rounding in the NumPy and BLAS operations.

Each sample contributes a lower and an upper endpoint for its infinite-lattice probability, saved in the Jacobi NPZ files. I apply a one-sided empirical Bernstein inequality to each endpoint sample, with $\delta=0.025$ per side and the analytical cap as its range. The endpoint variance uses a rounding allowance and the logarithm is bounded upward by $3.69>\log(40)$. The resulting interval is pointwise {confidence}% under the IID random-bit model for the sampler. A clipped-by-cap interval can be useful even when the rotation contributes little. Coverage applies to each reported number individually.

**Dephasing and clusters.** The time-dependent residual bound covers finite times. For a finite square, a gap diagnostic compares the minimum separation of the approximate eigenvalues with the residual plus the correction for the polar factor of $U$. If $g>2\rho$, where $g$ is the minimum approximate gap and $\rho$ bounds the defect in that orthogonal basis, Weyl's inequality pairs the eigenvalues uniquely and the eigenvector equation controls the sine of the angle by $\rho/(g-\rho)$. I use the resulting scale $6(\eta+\sqrt{2n}\rho/(g-\rho))$, capped at one, as a diagnostic of sensitivity of the finite-square observable. I also measure the errors directly against paired dense diagonalization. Spectral changes with square size remain uncontrolled. For the NLCE I report per-order Monte Carlo standard errors, the jump between independent orders, and the denominator signal-to-noise ratio for Shanks. A rigorous mean interval would require outward enclosures for each numerical finite-rectangle propagation and a concentration bound for the signed paired difference, in addition to the deterministic omitted-span estimate. The trivial signed range grows as the rectangle area and makes the concentration interval wide at later times. The linked-cluster rows leave the interval cells empty.
"""


def intro():
    # Keep the displayed method parameters with the generating code.
    values = {"cap": BLOCK_CAP, "ranges": ", ".join(map(str, RANGES)), "bits": 48,
              "phase_order": 18, "phase_squarings": 11, "confidence": 95}
    text = METHOD
    for key, value in values.items():
        text = text.replace("{" + key + "}", str(value))
    return text.strip()


def resonance_table(resonance, short_L, long_L):
    ww = sorted({w for w, _, _ in resonance})
    rows = []
    for w in ww:
        for length in (short_L, long_L):
            initial = resonance[w, length, "blocks"]
            final = resonance[w, length, "d4_s6"]
            rows.append([w, length, initial["n"], prob(4 / w - 4 / w**2),
                         prob(initial["mean_bond_resonance_fraction"]),
                         prob(initial["f_root_resonant"]), prob(initial["f_root_block_gt_cap"]),
                         prob(initial["f_any_block_gt_cap"]), f(initial["max_block_median"]),
                         prob(final["f_omitted_root_overlap_resonance"])])
    return table(("W", "L", "Draws", "Bare bond law", "Observed bonds", "Root in block",
                  "Root exceeds cap", "Any block exceeds cap", "Median max size", "Omitted resonance near root"),
                 rows)


def residual_table(resonance, short_L, long_L):
    rows = []
    for w in sorted({w for w, _, _ in resonance}):
        for length in (short_L, long_L):
            vals = []
            for name in ("blocks", "d1_s6", "d2_s6", "d4_s1", "d4_s3", "d4_s6", "polish"):
                row = resonance[w, length, name]
                vals.append(f(row["r_p50"]))
            final = resonance[w, length, "d4_s6"]
            rows.append([w, length, *vals, f(final["r_p95"]), f(final["root_weighted_r_p50"]),
                         f(resonance[w, length, "polish"]["edge_source_p50"])])
    return table(("W", "L", "Blocks", "d=1, s=6", "d=2, s=6", "d=4, s=1", "d=4, s=3",
                  "d=4, s=6", "d=4 s=6 p95", "Root-weighted d=4 s=6", "Polished edge source"),
                 rows)


def label_sensitivity(resonance, rg, long_L):
    rows = []
    for w in (4, 8, 16):
        alt = resonance.get((w, long_L, "overlap_d4_s6"))
        if alt is None:
            continue
        base = resonance[w, long_L, "d4_s6"]
        row = [w, f(base["r_p50"]), f(alt["r_p50"]),
               prob(base["f_omitted_root_overlap_resonance"]),
               prob(alt["f_omitted_root_overlap_resonance"])]
        for R in RADII:
            for stage in ("d4_s6", "overlap_d4_s6"):
                row.append(f(rg[w, long_L, stage, R, "4"]["mae"]))
        rows.append(row)
    if not rows:
        return ""
    t = table(("W", "Energy order median residual", "Overlap median residual",
               "Energy order omitted resonance", "Overlap omitted resonance",
               "Energy order R=0 MAE", "Overlap R=0 MAE",
               "Energy order R=3 MAE", "Overlap R=3 MAE"), rows)
    return ("As a matched sensitivity check, I also assign the exact block eigenvectors to the "
            "site labels by maximizing the summed squared overlaps. This changes which pairs "
            "fit the same label-distance cutoff. Both calculations below use the same larger square, "
            "sample draws, range and sweep count. The paired MAEs are at $t=4$.\n\n" + t + "\n")


def comparison_tables(rg, comparisons, short_L, long_L):
    t_set = ("1", "4", "16", "64")
    rows = []
    for w in sorted({w for w, _, _, _, _ in rg}):
        for R in RADII:
            for t in t_set:
                row = rg[w, long_L, "d4_s6", R, t]
                polished = rg[w, long_L, "polish", R, t]
                ref = comparisons.get((f"jacobi_L{long_L}_d4_s6", w, R, t, "M01_reference_mc"), {})
                rows.append([w, R, t, f(row["P"]), f(polished["P"]), f(ref.get("reference_P")),
                             f(row["bias"]), f(row["mae"]), prob(row["f_abs_err_gt_0.01"]),
                             f(row["mean_sample_width"]), f(polished["mean_sample_width"])])
    finite = table(("W", "R", "t", "Restricted", "Polished", "M01", "Paired bias", "Paired MAE",
                    "Paired error > 0.01", "Sample width restricted", "Sample width polished"), rows)
    rows = []
    for w in sorted({w for w, _, _, _, _ in rg}):
        for R in RADII:
            t = "inf"
            for length in (short_L, long_L):
                row = rg[w, length, "d4_s6", R, t]
                polished = rg[w, length, "polish", R, t]
                key = (f"jacobi_L{length}_d4_s6", w, R, t)
                refs = [comparisons.get((*key, mid), {}) for mid in ("M14_strong_disorder", "M02_ed")]
                rows.append([w, R, length, f(row["P"]), f(row["mae"]),
                             f(polished["P"]) + " ± " + f(polished["se"], 2),
                             *(f(ref.get("reference_P")) +
                               (" ± " + f(ref.get("reference_se"), 2) if ref.get("reference_se") else "")
                               for ref in refs)])
    infinite = table(("W", "R", "L", "Restricted", "Paired MAE", "Polished ± SE",
                      "M14 ± SE", "M02 ± SE"), rows)
    return finite, infinite


def cluster_tables(cluster, comparisons, max_m):
    rows = []
    for w, R in sorted({(w, R) for w, _, R, _ in cluster}):
        for m in sorted(set(range(4, max_m + 1, 4)) | {max_m}):
            values = [f(cluster[w, m, R, t]["P"]) for t in ("1", "4", "16", "64", "inf")]
            rows.append([w, R, m, *values])
        t_set = ("1", "4", "16", "64", "inf")
        kind = ("M01_reference_mc",) * 4 + ("M14_strong_disorder",)
        refs = [comparisons.get((f"rect_m{max_m}", w, R, t, k), {}) for t, k in zip(t_set, kind)]
        rows.append([w, R, "Reference", *(f(ref.get("reference_P")) for ref in refs)])
    raw = table(("W", "R", "m", "t=1", "t=4", "t=16", "t=64", "Cesàro"), rows)
    rows = []
    for w, R in sorted({(w, R) for w, _, R, _ in cluster}):
        for t in ("1", "4", "16", "64", "inf"):
            row = cluster[w, max_m, R, t]
            variant = f"rect_m{max_m}"
            method = "M14_strong_disorder" if t == "inf" else "M01_reference_mc"
            ref = comparisons.get((variant, w, R, t, method), {})
            rows.append([w, R, t, f(row["P"]) + " ± " + f(row["se"], 2), f(row["order_jump"]),
                         f(row["order_jump_se"], 2), f(row["Euler4"]) + " ± " + f(row["Euler4_se"], 2),
                         f(row["Shanks"]) if float(row["curvature_z"] or 0.) >= 3 else "—",
                         f(row["curvature_z"], 2), f(ref.get("reference_P"))])
    acceleration = table(("W", "R", "t", "Raw ± SE", "Jump", "Jump SE", "Euler ± SE",
                          "Shanks", "Curvature / SE", "Reference"), rows)
    return raw, acceleration


def control_table(cluster, max_m):
    rows = []
    for w in (8, 16):
        for R in RADII:
            for t in ("1", "4", "16", "64", "inf"):
                r = cluster[w, max_m, R, t]
                if r["corner_control"]:
                    rows.append((w, R, t, f(r["se"], 3), f(r["paired_delta"]), f(r["paired_delta_se"], 3),
                                 f(r["corner_control"]) + " ± " + f(r["corner_control_se"], 3),
                                 f(float(r["se"]) / float(r["corner_control_se"]), 3)))
    return table(("W", "R", "t", "Raw SE", "Paired correction", "Paired SE",
                  "Corner-control mean ± SE", "SE reduction factor"), rows)


def certified(row, tolerance):
    estimate, lower, upper = [float(row[col]) for col in ("P", "cert_lo", "cert_hi")]
    return max(estimate - lower, upper - estimate) <= tolerance


def last_time(ts):
    return ts[-1] if ts else "—"


def regime_table(rg, comparisons, short_L, long_L):
    ts = [f"{t:g}" for t in TIMES]
    rows = []
    for w in sorted({w for w, _, _, _, _ in rg}):
        for R in RADII:
            pair_accurate, overlap_accurate, reference_accurate = [], [], []
            for t in ts:
                row = rg[w, long_L, "d4_s6", R, t]
                alternate = rg.get((w, long_L, "overlap_d4_s6", R, t))
                ref_row = comparisons.get((f"jacobi_L{long_L}_d4_s6", w, R, t, "M01_reference_mc"))
                if float(row["mae"]) <= .01:
                    pair_accurate.append(t)
                if alternate and float(alternate["mae"]) <= .01:
                    overlap_accurate.append(t)
                if ref_row and abs(float(ref_row["difference"])) <= .01:
                    reference_accurate.append(t)
            entry = [w, R, ",".join(pair_accurate) or "—", ",".join(overlap_accurate) or "—",
                     ",".join(reference_accurate) or "—"]
            for stages in (("d4_s6", "overlap_d4_s6"), ("polish",)):
                good, nontrivial = [], []
                for t in ts:
                    candidates = [rg[key] for s in stages for L in (short_L, long_L)
                                  if (key := (w, L, s, R, t)) in rg]
                    if any(certified(row, .01) for row in candidates):
                        good.append(t)
                    if any(float(row["cert_lo"]) > 0 or float(row["cert_hi"]) < 1 for row in candidates):
                        nontrivial.append(t)
                entry.extend((last_time(good), last_time(nontrivial)))
            rows.append(entry)
    return table(("W", "R", "Energy-order paired MAE ≤ 0.01 at t", "Overlap paired MAE ≤ 0.01 at t",
                  "Energy-order mean within 0.01 of M01 at t", "Restricted certified 0.01",
                  "Restricted nontrivial", "Polished certified 0.01", "Polished nontrivial"), rows)


def cluster_metrics(cluster, comparisons, max_m):
    outputs = []
    rows = []
    for w, R in sorted({(w, R) for w, _, R, _ in cluster}):
        for t in ("1", "4", "16", "64", "inf"):
            method = "M14_strong_disorder" if t == "inf" else "M01_reference_mc"
            row = cluster[w, max_m, R, t]
            ref = comparisons.get((f"rect_m{max_m}", w, R, t, method))
            if ref:
                rows.append((w, R, t, row, ref))
    for w in (8, 16):
        for R in RADII:
            take = [(t, row, ref) for width, rad, t, row, ref in rows if (width, rad) == (w, R)]
            okay = []
            for variant in ("P", "Euler4", "corner_control"):
                consistent = [t for t, row, ref in take
                              if row[variant] and abs(float(row[variant]) - float(ref["reference_P"])) <= 0.01]
                okay.append(", ".join(consistent) or "none")
            outputs.append((w, R, len(take), *okay))
    return table(("W", "R", "Comparisons", "Raw discrepancy ≤ 0.01 at t",
                  "Euler discrepancy ≤ 0.01 at t", "Corner-control discrepancy ≤ 0.01 at t"), outputs)


def cost_section(timings, max_m, short_L, long_L, cluster):
    ns, ncpu = sum(float(r["wall_s"]) for r in timings), sum(float(r["cpu_s"]) for r in timings)
    rows = []
    for kind, sizes in (("jacobi", (short_L, long_L)), ("overlap", (long_L,)),
                        ("cluster", (8, 12, 16, max_m))):
        for size in dict.fromkeys(sizes):
            take = [r for r in timings if int(r["size"]) == size and r["method"] == kind]
            if not take:
                continue
            draws = sum(int(r["n"]) for r in take)
            cpu = sum(float(r["cpu_s"]) for r in take)
            wall = sum(float(r["wall_s"]) for r in take)
            rows.append([kind, size, draws, f(cpu / draws, 3), f(wall / draws, 3)])
    last = [r for r in timings if r["method"] == "cluster" and int(r["size"]) == max_m]
    cost = sum(float(r["cpu_s"]) for r in last) / sum(int(r["n"]) for r in last)
    n = int(cluster[8, max_m, 3, "inf"]["n"])
    se = float(cluster[8, max_m, 3, "inf"]["se"])
    if se:
        n_target = math.ceil(n * (se / .01)**2)
    else:
        n_target = 0
    predicted = {m: cost * (m / max_m)**6 for m in (24, 32)}
    return f"""
## 5. Complexity

For $n=(2L+1)^2$ sites the implementation stores dense $n$ by $n$ matrices. One range-$d$ sweep has $O(nd^2)$ candidates before sorting. Updating the two rows and columns per rotation costs $O(n)$, so the rotation work is $O(n^2d^2)$ per sweep. With no range limit a sweep is cubic in $n$. The residual measurement also forms a dense Gram matrix and is cubic with the current implementation. Block diagonalization sums the cubed component sizes. $W$ changes the resonant geometry and measured errors even at fixed numerical cost parameters. Each time adds two matrix-vector products, and the certifier may require enlarging the domain as $t$ or $R$ grows. The Chebyshev and paired dense checks are independent of the rotation accuracy.

Each rectangle ladder order takes four dense eigensolves of size at most $m^2$, costing $O(m^6)$, and each additional time costs $O(m^6)$ to form all-root probabilities. The observation radius changes the mask, while the actual required order depends on the spreading length at the target time and disorder. Storage is $O(m^4)$. Timing means below include the accompanying certificate or observable evaluation.

{table(("Calculation", "Radius or order", "Total draws across W", "CPU s/draw", "Wall s/draw"), rows)}

The production batches represented in the timing file used {ncpu:.1f} CPU seconds and {ns:.1f} wall seconds. Cubic eigensolver scaling from the last rectangle order predicts about {predicted[24]:.2f} and {predicted[32]:.2f} CPU seconds per coupled draw at orders 24 and 32. For the last $W=8,R=3$ Cesàro rectangle cell, extrapolating the measured sampling variance gives about {n_target:,} draws for SE 0.01, or {n_target * cost:.1f} CPU seconds at this order. This calculation addresses sampling only. Reducing the SE by a factor of two requires four times as many draws at fixed variance. The same cost extrapolation gives no bound on cluster bias.

Run `./run.sh` to regenerate the validation, production draws, diagnostics and report. Runs use one compute thread, a wall-time limit for each batch, and a virtual-memory cap. The stage commands are also individually runnable. [Timing data](timings.csv)
"""


def render():
    resonance = {(int(r["W"]), int(r["L"]), r["stage"]): r
                 for r in records("resonance_diagnostics.csv")}
    rg = {(int(r["W"]), int(r["L"]), r["stage"], int(r["R"]), r["t"]): r
          for r in records("jacobi_diagnostics.csv")}
    cluster = {(int(r["W"]), int(r["m"]), int(r["R"]), r["t"]): r
               for r in records("cluster_diagnostics.csv")}
    comparisons = {(r["variant"], int(r["W"]), int(r["R"]), r["t"], r["reference_method"]): r
                   for r in records("comparisons.csv")}
    timings = records("timings.csv")
    v = {r["check"]: float(r["value"]) for r in records("validation.csv")}
    bond_z = v.get("bond_orientation_max_z", v.get("nlce_order2_max_z"))
    moebius = ("The order-two face deletion agreed with explicit subset Möbius inversion within "
               + f(v["moebius_order2_error"]) + ". ") if "moebius_order2_error" in v else ""
    short_L, long_L = sorted({length for _, length, _ in resonance})
    max_m = max(m for _, m, _, _ in cluster)
    truncation = [(m, *(f(x) if math.isfinite(x) else "vacuous"
                        for x in (bias_bound(m, t) for t in (1, 4, 16, 64))))
                  for m in sorted(set(range(4, max_m + 1, 4)) | {max_m})]
    finite, plateau = comparison_tables(rg, comparisons, short_L, long_L)
    raw, acceleration = cluster_tables(cluster, comparisons, max_m)

    stages_at_w = {}
    strata = []
    widths, polish_errors = [], []
    for w in sorted({w for w, _, _ in resonance}):
        with np.load(HERE / f"jacobi_{w}_{long_L}.npz") as data:
            cap_failure = data["blocks"][:, 0] > BLOCK_CAP
            near_omitted = data["diag"][STAGES.index("d4_s6"), :, 4].astype(bool)
            estimate = data["estimate"][STAGES.index("d4_s6")]
            diff = np.abs(estimate - data["ed"])
            t4 = int(np.flatnonzero(data["times"] == 4)[0])
            errors = diff[:, 0, t4]
            strata.append([w, int(cap_failure.sum()), int(near_omitted.sum()), f(np.mean(errors)),
                           *(f(errors[k].mean()) if np.any(k) else "—"
                             for k in (cap_failure, ~cap_failure, near_omitted, ~near_omitted))])
            polish_errors.append(np.max(np.abs(data["estimate"][-1] - data["ed"])))
        for R in RADII:
            row = rg[w, long_L, "d4_s6", R, "inf"]
            pol = resonance[w, long_L, "polish"]
            stages_at_w[w, R] = [f(row["mae"]), prob(pol["f_gap_width_lt_0.01"])]
    for w in (4, 8, 16):
        for R in RADII:
            t = "0.5" if R == 0 else "1"
            for stage in ("d4_s6", "polish"):
                row = rg[w, short_L, stage, R, t]
                observed = "[" + f(row["mean_sample_lo"]) + ", " + f(row["mean_sample_hi"]) + "]"
                widths.append((w, R, t, stage, f(row["P"]), observed,
                               f(row["cert_lo"]), f(row["cert_hi"]),
                               f(row["cap"]), prob(row["f_width_le_0.02"])))
    cm8 = cluster[8, max_m, 3, "inf"]
    ce8 = comparisons.get((f"rect_m{max_m}", 8, 3, "inf", "M14_strong_disorder"), {})
    id_16 = (f"rect_m{max_m}", 16, 3, "inf", "M14_strong_disorder")
    cm16 = cluster[16, max_m, 3, "inf"]
    ce16 = comparisons.get(id_16, {})
    small_cluster = small_cluster_reference()
    final_w83 = cluster[8, max_m, 3, "4"]
    late_w83 = cluster[8, max_m, 3, "64"]
    usable_shanks = sum(float(r["curvature_z"] or 0.) >= 3
                       for (_, m, _, _), r in cluster.items() if m == max_m)
    summary = f"""
## 4. Results

**Independent validation.** Across matched disorder draws and short times, the largest polished discrepancy from the shared exact-locality Chebyshev implementation was {v["paired_cheb_max"]:.3g}, with largest positive interval violation {v["certificate_violation"]:.3g}. The analytic dimer and clean return checks differed by {v["dimer_error"]:.3g} and {v["clean_error"]:.3g}, respectively. The independently integrated bond average and its sampled rectangle implementation agreed within {bond_z:.2f} sampling SE across the time grid. {moebius}The phase check against complex exponentials differed by {v["phase_error"]:.3g}. The maximum difference between polished Jacobi and paired dense diagonalization in the long-square production cells, including their Cesàro values, was {max(polish_errors):.3g}. [Validation data](validation.csv)

**Resonance and residual diagnostics.** A bare resonant bond has probability $4/W-4/W^2$ on the tested grid. “Omitted resonance near root” means an excluded label pair after the last restricted sweep with $|B_{{ij}}|>10^{{-4}}$, $|D_i-D_j| ≤ 2|B_{{ij}}|$ and at least one of the two squared root overlaps at or above 0.01. The size-cap statistics use the bare components. Paired errors below measure whether those structural events defeat the observable on the same Hamiltonian. [Full diagnostics](resonance_diagnostics.csv)

{resonance_table(resonance, short_L, long_L)}

Median global Frobenius residuals at successive range and sweep settings are below. The root-weighted column is the upper bound on the magnitude of the instantaneous residual after multiplying by the initial coefficients and taking the entrywise absolute majorant. The edge source is the corresponding sum of side norms of the approximate wavefunction after polish.

{residual_table(resonance, short_L, long_L)}

The stratified example below uses the larger square, $R=0,t=4$, and the largest restricted range. It compares the paired absolute errors in samples with and without a size-cap violation at the root and with and without an omitted resonance near the root. The event counts matter when interpreting the conditional means.

{table(("W", "Root cap failures", "Omitted resonances", "All MAE", "Cap fail MAE",
        "No cap fail MAE", "Omitted resonance MAE", "No omitted resonance MAE"), strata)}

{label_sensitivity(resonance, rg, long_L)}

**Finite time.** “Restricted” means the largest permitted range and last sweep. The paired bias is the mean difference from dense diagonalization on the same larger square, and MAE is the mean absolute paired difference. M01 is the independent infinite-lattice reference. Sample widths are deterministic intervals on the infinite-lattice probability before the sampling confidence allowance. [Reference comparisons](comparisons.csv), [paired diagnostics](jacobi_diagnostics.csv)

{finite}

Examples on the smaller square show the effect of the sampling allowance and of the analytical escape cap. The observed bracket averages the lower and upper sample endpoints before the confidence allowance. The sample-width column gives the fraction of disorder draws with certificate width at most 0.02.

{table(("W", "R", "t", "Stage", "Estimate", "Observed bracket", "95% lower", "95% upper", "Analytic cap",
        "Sample width ≤ 0.02"), widths)}

**Dephased estimates.** The paired MAE measures the error from the approximate eigenvectors in the stated volume. The table gives independent disorder means for different radii and for the published methods. M14 uses its final nested Dirichlet squares, and M02 uses its largest Dirichlet result where available. The ± values give one Monte Carlo SE. The radius drift of the polished estimates and the independent reference differences indicate the separate spatial uncertainty.

{plateau}

On the larger squares, the finite-square gap diagnostic after polish gave an error scale below 0.01 in {", ".join(f"{stages_at_w[w, 0][1]} at W={w}" for w in (4, 8, 16))} of the samples. This concerns individual spectra on those squares. The paired dephasing MAEs of the restricted method are reported separately because the residual-to-gap diagnostic becomes vacuous when the omitted couplings exceed the gap.

**Rooted rectangular NLCE.** Selected raw orders are shown here. Each reference row uses the M01 finite-time estimates and M14's final nested-square Cesàro estimate. The full sequence and sampling errors are in the diagnostics. [Cluster diagnostics](cluster_diagnostics.csv) Vertical bars in the convergence figure denote one sampling SE, and dotted lines show the M01 means. [Convergence figure](convergence.png)

{raw}
 
The deterministic truncation bound below applies to the exact expected rectangle difference before disorder-sampling and numerical errors. A pair of hopping paths with a common endpoint forms a rooted closed walk of total length $h$. A walk is omitted only if at least one coordinate spans $m$ or more bonds. The Dyson integration over the two ordered paths gives total absolute weight at most $(2t)^h/h!$ after summing possible splits of the walk. I count the closed walks inside the span cutoff using a mixed difference of rectangle adjacency traces. The same embedding identity as for the rectangle series applies. The code counts through its finite cutoff using integers, bounds the remaining factorial tail and rounds the bound upward. This estimate is independent of disorder and observation radius. The dyadic disorder coupling contributes at most $2tW2^{{-49}}(2m-1)^2$ to the expected mixed difference, by summing the perturbation bound over the four rectangles and their roots. The remaining numerical and sampling errors of the reported NLCE means are treated empirically. [Tail calculation](cluster_tail.py)

{table(("Order", "t=1 bias bound", "t=4 bias bound", "t=16 bias bound", "t=64 bias bound"), truncation)}

At the largest order, $m={max_m}$ with {max_m**2} sites, “jump” is the last change between independent order means. Shanks is shown if the absolute curvature of its three inputs exceeds three sampling SE. Its delta-method error is in the cluster diagnostics. Euler uses a fixed linear average and its uncertainty here is sampling SE.

{acceleration}

For the largest orders I also use a paired control variate. The smaller mixed difference is taken at the same corner of the larger disorder tile and has order {CONTROL_ORDER}. The estimator adds the independently sampled mean at the smaller order to the paired correction. Its expectation is the same as the raw order-$m$ mean. Each mixed difference cancels path pairs unless they touch both deleted faces. The paired correction further cancels all remaining path pairs entirely inside that corner square. The sampling SE combines the baseline and correction variances from their independent sample sets.

{control_table(cluster, max_m)}

At $W=8,R=3,t=4$, the paired control gives {f(final_w83["corner_control"])} ± {f(final_w83["corner_control_se"], 3)} and the raw sampling SE is {f(final_w83["se"], 3)}. At $t=64$ the paired control SE is {f(late_w83["corner_control_se"], 3)}, reflecting a much noisier large-minus-small correction. At the final order, {usable_shanks} Shanks cells pass the curvature test. Euler averaging lowers the sampling SE but the late-time shifts of the means can still exceed the target tolerance.

At $W=8,R=0,t=4$, the final rectangular estimate is {f(cluster[8, max_m, 0, "4"]["P"])} against M14's four-site result of {f(small_cluster.get("4"))}. The corresponding dephased estimates are {f(cluster[8, max_m, 0, "inf"]["P"])} and {f(small_cluster.get("inf"))}. The larger rectangles include multi-site processes that the four-site sum omits. For the larger observation box at infinite time, the final raw rectangle means are {f(cm8["P"])} ± {f(cm8["se"], 2)} at $W=8$ and {f(cm16["P"])} ± {f(cm16["se"], 2)} at $W=16$. The corresponding M14 values are {f(ce8.get("reference_P"))} and {f(ce16.get("reference_P"))}. The raw-to-Euler changes are {f(float(cm8["Euler4"]) - float(cm8["P"]))} and {f(float(cm16["Euler4"]) - float(cm16["P"]))}. Order-to-order changes on the scale of their SE cannot establish convergence. [M14 results](../M14_strong_disorder/results.csv)
"""
    regime = f"""
## 6. Trustable regime

The paired columns test 0.01 mean absolute error against ED on the larger square, so they only test diagonalization at fixed volume. The M01 column uses discrepancies of independent sample means to the reference and includes their sampling noise. The certified columns give the last tested time for which a reported pointwise interval stays within 0.01 of its own estimate. For the restricted method this includes either label assignment and either sampled square. “Nontrivial” means at least one endpoint improves on $[0,1]$. Small escape caps can generate nontrivial intervals while the residual contribution remains too large to resolve the signal.

{regime_table(rg, comparisons, short_L, long_L)}

The finite-time guarantee covers the stated confidence interval only. The method controls the defect after unrestricted polish without a small denominator expansion. At fixed range, regenerating off-diagonal terms and omitted couplings can defeat the approximation even after extra sweeps. For the dephased mean, the paired values determine which errors come from diagonalization on one volume. The comparison across volumes gives an empirical spatial check.

For the largest rectangular order, the observed agreement at absolute tolerance 0.01 is as follows. A listed late-time cell can have a combined sampling SE comparable to the tolerance. The stronger evidence for extending the useful cluster regime below $W=32$ comes from cells where successive orders agree at that scale and the available reference is precise. The resummations do not furnish a certified interval.

{cluster_metrics(cluster, comparisons, max_m)}

## 7. Strengths / weaknesses / failure modes

- Exact component and pair rotations remove the resonant denominator singularity at the targeted scale. The independently recomputed defect exposes couplings missed or regenerated by those rotations.
- Root weighting and strip propagation make a sample certificate sensitive to the measured observable. The certificate accounts for the continuous-disorder coupling, volume comparison, numerical error and sampling through separate estimates.
- Global off-diagonal residuals can grow with the number of weak or resonant couplings far from the origin. A range limit can leave significant residual even where the bare resonant blocks fit inside the cap.
- The label-distance cutoff depends on how block modes are assigned to the original sites. Energy ordering is a modelling choice in the restricted method.
- The effective Hamiltonian from the transformed diagonal can have long-range matrix elements. Its early escape through a larger box can then start at a lower power of time than the nearest-neighbour hopping law.
- Removing the range limit greatly lowers the residual at the cost of a dense diagonalization algorithm. At practical box sizes the finite-time certificate can then be limited by its spatial estimate or its sampling interval.
- Grouping site weights by bounding rectangle circumvents animal enumeration. At late time, the mixed difference still subtracts extensive noisy quantities and misses rectangles longer than the cutoff. Shanks can amplify uncertainty when the curvature is unresolved.
- The infinite-time gap involves the whole finite square and shrinks as the square grows. An accurate diagonalization can coexist with appreciable change in the dephased observable under a boundary move.

## 8. Generalisation

The spectral defect comparison extends to bounded observables, mixed initial states handled by ensembles, and other finite-degree lattices. The propagation estimate needs the geometry of the observed support and the corresponding cut hopping norms. Rectangle grouping applies to translationally invariant disorder averages on rectangular lattices with additive root sums on disconnected clusters. A different lattice needs another family of bounding regions and embedding counts. For interacting systems the pair and block steps would act in a much larger basis. Observable-specific locality and the cost of diagonalizing resonant blocks would dictate feasibility.

## 9. Open ideas

- **Speculation.** An energy-window gap test weighted by root overlap could replace the minimum full-square gap in the dephasing diagnostic. Control under changing the boundary would still need explicit spatial information.
- **Speculation.** Correlating adjacent rectangle orders, in addition to the face terms within an order, could reduce uncertainty in the curvature used by Shanks. This can be tested using a shared larger disorder tile and paired order increments.
- **Speculation.** Prioritize long-range rotations by their contribution to the projected Duhamel defect, and compare the resulting bounds at a fixed rotation budget.
"""
    raw_format = """
The files `jacobi_W_L.npz` store `lo`, `hi` and `estimate` indexed by stage, draw, observation radius and time. The axes `stages`, `radii` and `times` are included. The dephased endpoint slots are empty by convention and represented by NaN in the arrays. The same files contain paired dense observations and diagnostics. The CSV interval columns contain only bounds for the benchmark mean. [Results](results.csv)
"""
    text = "\n\n".join((intro(), summary.strip(), raw_format.strip(),
                        cost_section(timings, max_m, short_L, long_L, cluster).strip(),
                        regime.strip())) + "\n"
    (HERE / "REPORT.md").write_text(text)
    plot_convergence(resonance, cluster, comparisons, max_m, long_L)


def plot_convergence(resonance, cluster, comparisons, max_m, long_L):
    import os
    cache = HERE / "__pycache__"
    cache.mkdir(exist_ok=True)
    os.environ["MPLCONFIGDIR"] = str(cache)
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.1), layout="constrained")
    colors = {4: "#6C4C9C", 8: "#147D77", 16: "#AD4A21"}
    stages = ("blocks", "d1_s6", "d2_s6", "d4_s6", "polish")
    for w, color in colors.items():
        median = [float(resonance[w, long_L, stage]["r_p50"]) for stage in stages]
        axes[0].plot(range(len(stages)), median, "o-", color=color, label=f"W = {w}")
    axes[0].set_xticks(range(len(stages)), labels=("Blocks", "Range 1", "Range 2",
                                                 "Range 4", "Polish"))
    axes[0].set_yscale("log")
    axes[0].set_ylabel("Median residual (Frobenius norm)")
    axes[0].set_title(f"Jacobi rotations on radius {long_L} square")
    axes[0].legend(frameon=False, loc="lower left")

    orders = np.arange(4, max_m + 1)
    for w in (8, 16):
        color = colors[w]
        rows = [cluster[w, int(m), 3, "64"] for m in orders]
        vals = [float(row["P"]) for row in rows]
        errors = [float(row["se"]) for row in rows]
        axes[1].errorbar(orders, vals, errors, color=color, lw=1.2, marker="o",
                         ms=3, capsize=2, label=f"W = {w}, raw")
        resummed = [float(row["Euler4"]) if row["Euler4"] else np.nan for row in rows]
        axes[1].plot(orders, resummed, color=color, linestyle="--", label=f"W = {w}, Euler")
        ref = comparisons.get((f"rect_m{max_m}", w, 3, "64", "M01_reference_mc"))
        if ref:
            axes[1].axhline(float(ref["reference_P"]), color=color, linestyle=":", lw=1.)
    axes[1].set_xlabel("Maximum bounding rectangle side")
    axes[1].set_ylabel("Escape probability")
    axes[1].set_title("Rectangle sequence at R = 3, t = 64")
    axes[1].legend(frameon=False, ncol=2, loc="best")
    for ax in axes:
        ax.grid(axis="y", alpha=.2)
    fig.savefig(HERE / "convergence.png", dpi=170)
    plt.close(fig)
