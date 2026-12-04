"""Build the benchmark CSV, comparisons, figure, and numerical report."""
import csv
from itertools import product
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import gammaln
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[2]
DATA = Path("data")
METHOD = "M21_cluster_medium"
KEY = ["W", "R", "t"]
CELLS = [1, 2, 3, 4]
DISORDER = [1, 2, 4, 8, 16]
HEADER = "method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes".split(",")
CORE_TIMES = [.25, .5, 1, 2, 4, 8, 16, 32, 64]


def read_runs(pattern):
    return pd.concat([pd.read_csv(p).assign(source=p.stem) for p in sorted(DATA.glob(pattern))],
                     ignore_index=True)


def moment_bound(w, r, t):
    p = 2*r+4
    logw = 4*np.log(w*t) - gammaln(5)
    logh = p*np.log(8*t) - gammaln(p+1)
    return min(1., np.exp(np.log(2) + logw + min(0., logh)))


def wall_bound(r, t, halfwidth):
    distance = 2*halfwidth+1-r
    if distance <= 2*t:
        return 1.
    mu = np.arccosh(distance/(2*t))
    return min(1., 8*t*np.exp(2*t*np.sinh(mu)-mu*distance))


def read_comparisons():
    core = read_runs("core_*.csv")
    extended = read_runs("long_*.csv")
    keys = ["cell", "W", "R", "t"]
    expected_core = set(product(CELLS, DISORDER, (0, 3, 10), CORE_TIMES))
    expected_extended = set(product((4,), (8, 16), (0, 3, 10), (128, 256)))
    for frame, expected in ((core, expected_core), (extended, expected_extended)):
        if len(frame) != len(expected) or set(frame[keys].itertuples(index=False, name=None)) != expected:
            raise RuntimeError("arithmetic grid is incomplete or contains duplicate cells")
    main = pd.concat([core, extended], ignore_index=True)
    truth = pd.read_csv(ROOT/"reference/reference.csv").query('init == "A" and dist == "uniform"').rename(
        columns={"P_esc":"ref", "stderr":"ref_se", "lo":"ref_lo", "hi":"ref_hi"}
    ).assign(ref_source="M01")
    scalar = pd.read_csv(DATA/"scalar_w8.csv").rename(columns={"P_esc":"ref", "se":"ref_se"})
    scalar = scalar.assign(ref_source="scalar paired-domain check", ref_lo=np.nan, ref_hi=np.nan)
    baselines = pd.read_csv(ROOT/"methods/M06_cpa_ladder/results.csv")
    ladder = baselines[baselines.variant.eq("cpa_ladder") & baselines.dist.eq("uniform")]
    ladder = ladder[KEY+["P_esc"]].rename(columns={"P_esc":"cpa"})
    for frame in (truth, ladder):
        frame["t"] = pd.to_numeric(frame["t"], errors="coerce")
    cols = KEY+["ref", "ref_se", "ref_lo", "ref_hi", "ref_source"]
    reference = pd.concat([truth[cols], scalar[cols]]).drop_duplicates(KEY)
    main = main.merge(reference, on=KEY, how="left", validate="many_to_one")
    main = main.merge(ladder, on=KEY, how="left", validate="many_to_one")
    main["abs_error"] = (main.P_esc-main.ref).abs()
    main["outside_ref"] = ((main.P_esc < main.ref_lo) | (main.P_esc > main.ref_hi)).where(main.ref_lo.notna())
    main["moment_model_bound"] = [moment_bound(w, r, t) for w, r, t in main[KEY].itertuples(index=False)]
    main["wall_model_bound"] = [wall_bound(r, t, l) for r, t, l in main[["R","t","L"]].itertuples(index=False)]
    main.to_csv("comparison.csv", index=False)
    return main, main[main.t <= 64]


def output_results(main, typical):
    rows = []
    for row in main.itertuples():
        p = min(1., max(0., row.P_esc))
        correction = f"; raw={row.P_esc:.3g}" if p != row.P_esc else ""
        rows.append([METHOD, f"molecular_nc{row.cell**2}_m{row.orbitals}", "uniform", row.W, row.R, "A",
                     row.t, p, "", "", "none", row.wall_s,
                     f"finite orbital medium; L={row.L}; N={row.samples}; SE={row.se:.4g}; "
                     f"mass check={row.mass_error:.3g}; K={row.degree}{correction}"])
    labels = {"raw":"geometric_raw", "normalized":"geometric_unit_mass", "arithmetic":"same_draw_local"}
    for row in typical.itertuples():
        if row.t == 0 or row.t > 16:
            continue
        for key, label in labels.items():
            rows.append([METHOD, f"tmdca_nc{row.cell**2}_{label}", "uniform", row.W, 0, "A",
                         row.t, getattr(row, key), "", "", "none", row.wall_s,
                         f"local diagnostic; eta={row.eta}; typical DOS mass={row.typical_mass:.5g}; "
                         f"bath residual={row.residual:.3g}; projected bins={row.projected}"])
    with open("results.csv", "w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)


def domain_table(main):
    records = []
    for row in main[main.cell.eq(4)].itertuples():
        extend = row.t > 64
        prefix = f"{'long' if extend else 'core'}_w{int(row.W)}_c4"
        other = f"{'longdomain' if extend else 'domain'}_w{int(row.W)}_c4"
        if not (DATA/f"{other}.csv").exists():
            continue
        normal = pd.read_csv(DATA/f"{prefix}.csv")
        large = pd.read_csv(DATA/f"{other}.csv")
        if row.t not in set(large.t):
            continue
        a = np.load(DATA/f"{prefix}.npy")
        b = np.load(DATA/f"{other}.npy")
        i = sorted(set(normal.t)).index(row.t)
        j = sorted(set(large.t)).index(row.t)
        k = [0, 3, 10].index(row.R)
        change = b[:,j,k] - a[:len(b),i,k]
        records.append(dict(W=row.W, R=row.R, t=row.t, L=row.L, L_large=large.L.iloc[0],
                            samples=len(change), mean_change=change.mean(), max_change=abs(change).max(),
                            mean_abs_change=abs(change).mean(), paired_se=change.std(ddof=1)/np.sqrt(len(change))))
    paired = pd.DataFrame(records)
    paired.to_csv("domain_checks.csv", index=False)
    return paired


def regime_table(core):
    out = []
    for label, selection in (("weak", core.W.le(2)), ("mid", core.W.eq(4)), ("strong", core.W.ge(8))):
        for window, mask in (("short", core.t.le(1)), ("intermediate", core.t.between(2, 16)),
                             ("late", core.t.ge(32))):
            subset = core[selection & mask]
            groups = subset.groupby("cell").abs_error
            means = groups.mean().reindex(CELLS)
            vals = subset.pivot(index=KEY, columns="cell", values="P_esc")
            err = groups_for(vals, subset, 4)
            indicator = (vals[4]-vals[3]).abs()
            measured = subset[subset.cell.eq(4)].set_index(KEY).ref.reindex(vals.index).gt(1e-10)
            out.append(dict(disorder=label, times=window, points=len(err), nc1=means[1],
                            nc4=means[2], nc9=means[3], nc16=means[4], max16=err.max(),
                            improved=(err < groups_for(vals, subset, 1)).mean(),
                            covered=(indicator[measured] >= err[measured]).mean(),
                            rank_corr=spearmanr(indicator[measured], err[measured]).statistic))
    regime = pd.DataFrame(out)
    regime.to_csv("regimes.csv", index=False)
    return regime


def groups_for(vals, subset, cell):
    return subset[subset.cell.eq(cell)].set_index(KEY).abs_error.reindex(vals.index)


def make_figure(core):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 3, figsize=(10, 5.6), layout="constrained", sharex=True)
    for i, w in enumerate((8, 16)):
        for j, r in enumerate((0, 3, 10)):
            ax = axes[i, j]
            part = core[core.W.eq(w) & core.R.eq(r) & core.t.ge(1)]
            for cell, color in zip(CELLS, ("#bc6b24", "#977238", "#538385", "#2c5772")):
                curve = part[part.cell.eq(cell)]
                ax.plot(curve.t, curve.P_esc, "o-", ms=3, color=color, label=f"$N_c={cell**2}$")
            base = part[part.cell.eq(1)]
            ax.plot(base.t, base.cpa, "--", color="#6e6e6e", label="M06 CPA")
            ax.errorbar(base.t, base.ref, yerr=base.ref_se, color="black", marker=".", label="M01 mean ± SE")
            ax.set_title(fr"$W={w},\ R={r}$")
            ax.set_xscale("log", base=2)
            ax.set_xticks([1, 4, 16, 64], ["1", "4", "16", "64"])
            ax.grid(alpha=.22)
            if i == 1:
                ax.set_xlabel("Time")
            if j == 0:
                ax.set_ylabel("Escape probability")
    axes[0,0].legend(fontsize=7)
    fig.savefig("escape.png", dpi=180)
    plt.close(fig)


def markdown_table(fields, rows):
    return "\n".join(["| " + " | ".join(fields) + " |",
                      "| " + " | ".join(["---"]*len(fields)) + " |",
                      *["| " + " | ".join(map(str, row)) + " |" for row in rows]])


def f(x, digits=4):
    return f"{x:.{digits}g}"


def main():
    records, core = read_comparisons()
    typical = read_runs("typ_w*.csv")
    ref_typical = read_runs("typ_refine_*.csv")
    output_results(records, typical)
    domain = domain_table(records)
    regime = regime_table(core)
    make_figure(core)

    checks = json.loads((DATA/"validation.json").read_text())
    single = pd.read_csv(DATA/"molecule_cpa.csv")
    spectra = read_runs("molecule_c[1234].csv")
    center = spectra[spectra.E.eq(0)]
    refined = read_runs("molecule_fine_c*.csv")
    change = refined.merge(center, on=["W", "cell"], suffixes=("_fine", "_base"))
    orbital = read_runs("orbits_*.csv")
    orbital_example = orbital.query("W == 16 and R == 3 and t == 32 and cell == 4").set_index("orbitals")
    orbital_shift = orbital_example.P_esc.loc[16]-orbital_example.P_esc.loc[8]
    n16 = core[core.cell.eq(4)]
    raw = core.pivot(index=KEY, columns="cell", values="P_esc")
    largest = n16.set_index(KEY).reindex(raw.index)
    core_error = largest.abs_error
    measured = largest.ref.gt(1e-10)
    indicator = (raw[4]-raw[3]).abs()
    mismatch = (core_error-indicator)[measured]
    peak = mismatch.idxmax()
    interval_gap = np.maximum(0, np.maximum(largest.ref_lo-raw[4], raw[4]-largest.ref_hi))
    confirmed_miss = (interval_gap[measured] > indicator[measured]).sum()
    scalar = np.load(DATA/"scalar_w8.npy")
    scalar_large = np.load(DATA/"scalardomain_w8.npy")
    scalar_change = abs((scalar_large-scalar[:len(scalar_large)]).mean(axis=0)).max()

    examples = []
    for w, r, t in ((1,0,1),(1,10,64),(2,10,32),(4,3,8),(4,10,64),
                    (8,0,64),(8,3,8),(8,10,64),(16,0,8),(16,3,64),(16,10,64),
                    (8,10,128),(8,10,256),(16,3,256),(16,10,256)):
        rows = records[records.W.eq(w) & records.R.eq(r) & records.t.eq(t)].set_index("cell")
        p = rows.iloc[0]
        ref_label = " (scalar)" if p.ref_source != "M01" else ""
        examples.append([w, r, t, *[f(rows.P_esc.get(c, np.nan), 5).replace("nan","—") for c in CELLS],
                         f(p.cpa, 5).replace("nan","—"), f"{f(p.ref,5)} ± {f(p.ref_se,2)}{ref_label}"])

    orbital_rows = []
    for w in (8, 16):
        for r in (0, 3, 10):
            for cell in (1, 4):
                selection = orbital[orbital.W.eq(w) & orbital.t.eq(32) & orbital.R.eq(r)
                                    & orbital.cell.eq(cell)].set_index("orbitals")
                p = core[core.W.eq(w) & core.R.eq(r) & core.t.eq(32)].iloc[0]
                entries = [f"{f(selection.P_esc.loc[m], 5)} ± {f(selection.se.loc[m], 2)}" for m in (4,8,16)]
                orbital_rows.append([w, r, cell**2, *entries,
                                     f(p.cpa,5).replace("nan","—"), f(p.ref,5)])
    typical_rows = []
    for w in (4,8,16):
        truth = core[core.W.eq(w) & core.t.eq(.25) & core.R.eq(0)].ref.iloc[0]
        truth8 = core[core.W.eq(w) & core.t.eq(8) & core.R.eq(0)].ref.iloc[0]
        for cell in (1,2):
            rows = typical[typical.W.eq(w) & typical.cell.eq(cell)].set_index("t")
            first = rows.loc[.25]
            typical_rows.append([w, cell**2, f(first.typical_mass), f(rows.loc[0,"raw"]),
                                 f(first.normalized), f(first.arithmetic), f(truth),
                                 f(rows.loc[8,"normalized"]), f(rows.loc[8,"arithmetic"]), f(truth8),
                                 f(first.residual,2), int(first.projected)])
    refine_rows = []
    for cell in (1,2):
        refined_typ = ref_typical[ref_typical.cell.eq(cell)].set_index("t")
        first = refined_typ.loc[.25]
        refine_rows.append([cell**2, f(first.typical_mass), f(first.normalized), f(first.arithmetic),
                            f(refined_typ.loc[8,"arithmetic"]), f(first.residual,2), int(first.projected)])
    domain_rows = []
    for (w, t), rows in domain[domain.t.isin([64,256])].groupby(["W","t"]):
        d = rows.iloc[0]
        domain_rows.append([int(w), int(t), int(d.L), int(d.L_large), int(d.samples),
                            f(rows.mean_change.abs().max()), f(rows.max_change.max())])

    timescale_rows = []
    for w in DISORDER:
        rows = records[records.W.eq(w) & records.source.str.startswith(("core_", "long_"))]
        for variant in ("core_", "long_"):
            subset = rows[rows.source.str.startswith(variant)]
            if subset.empty:
                continue
            d = subset[subset.cell.eq(4)].iloc[0]
            max_time = int(subset.t.max())
            timescale_rows.append([w, max_time, int(d.L), int(d.samples), int(d.degree),
                                   f(subset.wall_s.min(),3), f(subset.wall_s.max(),3)])
    last = core[core.W.eq(1) & core.cell.eq(4) & core.t.eq(64)].iloc[0]
    extrapolated = [last.wall_s*(256/64)**exponent/60 for exponent in (2,3)]
    window_rows = []
    model_rows = []
    for w in DISORDER:
        p = n16[n16.W.eq(w)].groupby("t").abs_error.max().sort_index()
        contiguous = p[p.cummax() <= .01]
        window_rows.append([w, f(contiguous.index.max()) if len(contiguous) else "none",
                            f(p[p.index<=1].max()),f(p.max())])
        first_vacuous = [n16[(n16.W == w) & (n16.R == r) & (n16.moment_model_bound >= 1)].t.min()
                         for r in (0, 3, 10)]
        model_rows.append([w, *[f(t) for t in first_vacuous]])
    bandrows = []
    for w in DISORDER:
        rows = refined[refined.W.eq(w)].set_index("cell")
        m06 = single[single.W.eq(w)].iloc[0]
        bandrows.append([w,*[f(rows.dos.loc[c],6) for c in CELLS],
                         f(rows.offdiag.loc[4]), f(m06.m06_ell,5)])
    profile_times = core.groupby("source").wall_s.first()
    long_times = records[records.t.gt(64)].groupby("source").wall_s.first()
    cost_rows = []
    for cell in CELLS:
        jobs = center[center.cell.eq(cell)]
        dyn = core[core.W.eq(16) & core.cell.eq(cell)]
        cost_rows.append([cell**2, f(jobs.wall_s.median(),3), f(jobs.wall_s.max(),3),
                          f(dyn.wall_s.iloc[0],3)])
    typ16 = typical[typical.W.eq(16) & typical.cell.eq(2)].set_index("t")
    cap_row = core[core.W.eq(1) & core.R.eq(0) & core.t.eq(.25)].iloc[0]
    floor = core[core.cell.eq(4)].mass_error.max()
    checks_table = markdown_table(["Check", "Maximum absolute discrepancy"], [
        ["Clean Bessel escape, all radii", f(checks["clean_error"])],
        ["Shared scalar Chebyshev on identical disorder", f(checks["scalar_error"])],
        ["Independent sparse matrix exponential, finite-orbital disorder", f(checks["matrix_error"])],
        ["Nested domain potentials", f(checks["overlap_error"])],
        ["Replayed production samples after recurrence optimization", f(checks["replay_error"])],
        ["Full-state mass in checked core realizations", f(core.mass_error.max())],
        ["CPA band-centre DOS against M06", f(single.dos_delta.abs().max())],
        ["CPA band-centre imaginary self-energy against M06", f(single.sigma_delta.abs().max())],
        ["DOS shift under momentum refinement, Nc=1", f((change[change.cell.eq(1)].dos_fine-change[change.cell.eq(1)].dos_base).abs().max())],
        ["DOS shift under momentum and disorder refinement, Nc>1", f((change[change.cell.gt(1)].dos_fine-change[change.cell.gt(1)].dos_base).abs().max())],
    ])
    comparison_path = Path("comparison.csv").resolve()
    figure_path = Path("escape.png").resolve()
    report = f"""# M21 — Molecular coherent potential and cluster-resolved intensity

## 1. Method in one paragraph

I solved arithmetic molecular CPA on square tiles and evaluated its two-particle intensity using a finite-orbital random-matrix realization. Spatial hopping is the benchmark hopping in every orbital. Sites within a tile share an orbital eigenbasis, which retains their scalar disorder correlations in closed paths entirely inside the tile. Independent Haar bases on different tiles approach free independence in the large-orbital limit. Propagating the same realization in both amplitudes preserves the intensity covariance and total probability. The main comparison varies the tile size at fixed orbital count. A separate TMDCA calculation tests geometric and same-draw return proxies for a typical bath.

- F. Ducastelle, *Analytic properties of the coherent potential approximation and of its molecular generalizations* (1974). [Paper](https://doi.org/10.1088/0022-3719/7/10/007)
- P. Neu and R. Speicher, *Rigorous mean-field model for coherent-potential approximation: Anderson model with free random variables* (1995). [Paper](https://doi.org/10.1007/BF02179871)
- M. Jarrell and H. R. Krishnamurthy, *Systematic and causal corrections to the coherent potential approximation* (2001). [DCA paper](https://doi.org/10.1103/PhysRevB.63.125102)
- C. E. Ekuma, H. Terletska, K.-M. Tam, Z.-Y. Meng, J. Moreno and M. Jarrell, *Typical medium dynamical cluster approximation for the study of Anderson localization in three dimensions* (2014). [TMDCA paper](https://doi.org/10.1103/PhysRevB.89.081107)
- Y. Zhang, Y. F. Zhang, S. X. Yang, K.-M. Tam, N. S. Vidhyadhiraja and M. Jarrell, *Calculation of two-particle quantities in the typical medium dynamical cluster approximation* (2017). [Conductivity formalism](https://doi.org/10.1103/PhysRevB.95.144208)
- H. Terletska and collaborators, *Systematic quantum cluster typical medium method for the study of localization in strongly disordered electronic systems* (2018). [Review](https://doi.org/10.3390/app8122401)
- I. Charlesworth and B. Collins, *Matrix models for ε-free independence* (2020). [Haar-conjugated matrix construction](https://doi.org/10.1007/s00013-020-01569-7)

## 2. What is computed exactly and what is approximated

**Arithmetic medium.** For a tile of side `b`, `N_c=b²` and the Brillouin zone is that of the superlattice. With Bloch hopping matrix `h(k)`, I iterate `G_c=mean_k (zI−h(k)−Σ)⁻¹`, `A=Σ+G_c⁻¹`, and `Σ_new=A−(E_v[(A−diag(v))⁻¹])⁻¹`. Each lattice bond across a tile face carries the appropriate superlattice phase. Tile rotations and reflections restore the exact symmetry of the disorder average. Single-site disorder uses Gauss–Legendre quadrature. Larger tiles use a scrambled Sobol rule for independent uniform potentials. The causal complex-energy calculations use fixed positive η and include a joint momentum/order refinement at the band centre.

**Two-particle construction.** In each tile `B`, `V_x=U_B diag(v_x) U_Bᵀ`. Each site independently draws one value in every equal-probability stratum and independently permutes the orbital ranks. Each rank marginal is uniform, and the empirical within-tile joint moments approach those of iid scalar site potentials. Each `U_B` is Haar orthogonal and independent of the other tiles. The tile offset is uniform modulo its side. A fixed source orbital is equivalent in expectation to a normalized orbital trace because simultaneous conjugation by a common orthogonal matrix leaves the ensemble invariant. At finite `m` the clusters on different tiles are Haar-rotated finite matrices. In the large-`m` limit the tile algebras are free. Amalgamating over the spatial matrices makes the self-energy block-local, since the free cumulants of the random potential live inside one tile. For a block, `Σ` is the operator-valued R-transform of the tile potential evaluated at `G_c`. Its conditional resolvent equation is the arithmetic cluster equation above. The single-site limit is the free Anderson model of Neu and Speicher.

In this realization the two-resolvent intensity is the average of `tr_m[G(z₁)₀ₓG(z₂)ₓ₀]` with the two factors taken from the **same** Hamiltonian. This calculation includes the full vertex of the finite-orbital surrogate implicitly. It uses no explicit lattice Bethe–Salpeter inversion. Summing over `x` before averaging gives `tr_m[(G(z₁)₀₀−G(z₂)₀₀)/(z₂−z₁)]` by the resolvent identity. The spectral transform is evaluated directly by applying the Chebyshev–Bessel series for unitary propagation, then summing over all final orbitals in the box. This includes the same-sign resolvent sectors that enter a two-contour transform. Exact probability conservation holds at finite `m` and at every finite volume. The reported computations use open boundaries and finite sampling. The one-particle fixed point targets the large-`m` medium, while the time grid samples the finite-`m` version.

**Typical medium.** I used the local geometric factor times the sample mean ratio of momentum LDOS to local arithmetic LDOS in each DCA patch. A padded Hilbert transform of the tapered typical spectrum gives the real part. I update the diagonal bath from `ζ=ε̄+Δ+1/G_typ` and `Δ_new=ζ−ε̄−1/mean_patch(ζ−ε_k)⁻¹`. The finite-grid update projects the imaginary part of `ζ` to a small positive floor when needed. I Fourier transform the patch-averaged typical DOS once and square its modulus, with and without dividing by its mass. The same-draw diagnostic instead Fourier transforms the arithmetic **sample-resolved** local spectral density, squares each amplitude and then averages over samples and sites. It subtracts the broadened isolated-cluster spectral density before the transform, multiplies the difference by `exp(ηt)`, and restores the exact isolated-cluster amplitude. This checks what retaining spectral covariance changes inside the typical bath. The local typical-bath diagnostic assigns no spatial destination to escaped bath weight.

## 3. Error control

- **Exact limits and Taylor orders.** Clean dynamics is exact in the infinite computational domain. The `m=1` ensemble is the original scalar model. In the $W$ expansion all terms through order three agree with the scalar model. Odd orders vanish by site sign symmetry, and the quadratic contraction at one site is $W^2/12$ times the orbital identity. For the time Taylor series, write escape as a sum over measurement positions outside the box and concatenate the two paths into a closed walk. Its shortest hopping length is $2(R+1)$. At that length it goes straight out and retraces the same path. Potential words along this walk are nested, so integrating each innermost potential gives a scalar moment even with different tile bases. Other closed walks have at least $2R+4$ hops, and any disorder discrepancy needs at least four potential factors. Hence all time coefficients through degree $2R+7$ agree. In particular the leading escape term is $4t^{{2(R+1)}}/[(R+1)!]^2$. At $R=0$ the first differing word is the alternating product of two neighbouring potentials with four hops. The coefficient from the code's path enumeration is `{checks['bond_coeff']}` per bond before the alternating moment. For the ideal molecular value, the coefficient of $W^4t^8/b$ in molecular escape minus scalar escape is `{checks['site_coeff']}`. The factor $1/b$ is the chance a given nearest-neighbour bond crosses a tile.
- **Analytic model bias.** For normalized states the commutator generator trace-norm bounds are $8$ for unit hopping and $1$ for the normalized disorder per unit $W$. Mixed real-parameter derivatives are bounded by ordered Duhamel integrals and unitary isometry. Taylor expansion in disorder and hopping, using the matching orders above, gives the absolute infinite-volume model-bias bound `min(1, 2 (Wt)^4/4! × min(1,(8t)^(2R+4)/(2R+4)!))`. It applies at finite orbital count and in its limit, before sampling or floating-point error. For $W=1,R=0,t=0.25$ it gives {f(cap_row.moment_model_bound)}. At fixed time a second argument gives an $O(N_c^{{-1/2}})$ upper bound for uniformly shifted square tiles. Truncate hopping at the origin tile, whose finite dynamics reduces to scalar disorder after averaging the initial orbital. If the origin is $d$ hops from the tile exterior, the first $d-1$ hopping terms of the two evolutions agree, and the difference in the two evolved states is bounded by $2\\sum_{{j\\ge d}}(4t)^j/j!$ for each model. At most $4b$ sites have any given distance to a tile face. Averaging the summable distance tail over offsets gives the stated rate for fixed $t$, with a time-dependent constant.
- **Numerical error.** Each on-site matrix has spectral radius bounded by $W/2$, so the Chebyshev series uses scale $4+W/2$. The truncation target is $10^{{-12}}$ in wavefunction norm from the factorial or optimized Cauchy bound on the Bessel tail. This target assumes exact arithmetic. For volume, conjugating the propagator by $e^{{\\mu X}}$ along a coordinate gives an operator norm bound $e^{{2t\\sinh\\mu}}$. Duhamel across the four faces of the open square yields the exact-arithmetic box bias bound $\\min(1,8t\\exp[2t\\sinh\\mu-\\mu(2L+1-R)])$. The code optimizes positive $\\mu$ when the exponent has an interior minimum. Paired domain checks are more sensitive at strong disorder. Sample SEs describe variability within the surrogate. They omit the change of model, the finite domain, and floating-point effects. The main results have blank endpoints and `bound_type=none`. Both the arithmetic estimates and the typical-medium proxy lack a complete numerical certificate against the original scalar model.

## 4. Results

### One-particle checks

{checks_table}

The band-centre DOS below uses `η={f(center.eta.iloc[0])}` and the refined quadratures. The last column uses M06's band-centre transport inputs at its near-real-axis regulator. At weak disorder the cluster side is smaller than the CPA mean free path. At strong disorder a short mean free path still leaves room for interference extending across many tiles. The off-diagonal self-energy is the largest absolute off-diagonal tile entry.

{markdown_table(["W","DOS Nc=1","DOS Nc=4","DOS Nc=9","DOS Nc=16","Max offdiag Nc=16","M06 ℓ(0)"], bandrows)}

### Escape probability

The core table covers {len(core)//len(CELLS)} scalar benchmark cells at each of the four tile sizes and `m={int(core.orbitals.iloc[0])}`. The extended calculation uses the largest tile at the two strongest disorders. The numbers after ± are reference sampling standard errors. At $W=8$ and extended times I propagated the scalar model with open boundaries. A paired domain enlargement shifted its mean by at most {f(scalar_change)} over the two extended times and three radii. Its quoted SE omits infinite-volume bias. M01's pointwise intervals are included in the comparison data. [comparison.csv]({comparison_path})

{markdown_table(["W","R","t","Nc=1","Nc=4","Nc=9","Nc=16","M06 CPA","Reference"], examples)}

![Strong-disorder escape by tile size]({figure_path})

Mean absolute discrepancies use the reference sample mean. The core windows are t ≤ 1, 2 ≤ t ≤ 16, and t ≥ 32. The last columns measure how often the last cluster-size increment covers the discrepancy of the largest cluster and the Spearman rank correlation between those two quantities. For those two diagnostics I omitted reference means at or below $10^{{-10}}$, where numerical precision can dominate the comparison.

{markdown_table(["Disorder","Time window","Cells","MAE Nc=1","MAE Nc=4","MAE Nc=9","MAE Nc=16","Last increment covers","Rank correlation"], [
    [d.disorder,d.times,d.points,*[f(getattr(d, k)) for k in ("nc1","nc4","nc9","nc16")],
     f"{100*d.covered:.1f}%", f(d.rank_corr,3)]
    for d in regime.itertuples()
])}

Across the resolved core cells the last increment covers {100*(mismatch<=0).mean():.1f}% of the discrepancies. At $W={int(peak[0])},R={int(peak[1])},t={f(peak[2])}$ it is {f(indicator.loc[peak])} against a discrepancy of {f(core_error.loc[peak])}. It is smaller than the gap to the nearest point of M01's interval in {int(confirmed_miss)} of the {int(measured.sum())} resolved cells, using the reference intervals at their pointwise confidence. In the strong late regime the largest tile improves on the smallest at {100*regime.query("disorder=='strong' and times=='late'").improved.iloc[0]:.1f}% of the cells. The residual late escape in the larger boxes is substantial. The infinite-time limit remains unresolved.

The orbital sweep holds tile size fixed and varies the approximation to the free limit. These runs use independent orbital ensembles at each `m`. M06 gives the large-orbital limit for the single-site case. The finite-orbital shifts matter even at the largest cluster. For example, increasing `m` from 8 to 16 at $W=16,R=3,t=32$ and `Nc=16` raises escape by {f(orbital_shift)}.

{markdown_table(["W","R","Nc at t=32","m=4","m=8","m=16","M06 CPA (Nc=1)","M01 reference"], orbital_rows)}

The domain checks use common realizations at both sizes. The reported maxima are over the three radii. This measures stability to the tested open-boundary enlargement.

{markdown_table(["W","t","L","L enlarged","Pairs","Largest mean shift","Largest sample shift"], domain_rows)}

### Typical-medium test

The table gives the geometric DOS mass, raw escape at $t=0$, normalized geometric escape, and same-draw arithmetic local escape. The bare coarse-grained cluster has its own effective hopping. The same-draw result tests covariance in that geometry and bath. Its largest initial-time defect was {f(typical[typical.t.eq(0)].arithmetic.abs().max())}. The columns `residual` and `projected` report the bath fixed-point discrepancy and the number of active projected entries.

{markdown_table(["W","Nc","Mass","Raw t=0","Geom .25","Same draw .25","M01 .25","Geom 8","Same draw 8","M01 8","Residual","Projected"], typical_rows)}

At $W=16$ the finer grid with `η={f(ref_typical.eta.iloc[0])}` gives the following stability check. Dividing by the geometric spectral mass fixes the initial amplitude by construction. The square of that single averaged amplitude still omits sample covariance. The strong-disorder gap persists in the cluster variant.

{markdown_table(["Nc","Mass","Geom .25","Same draw .25","Same draw 8","Residual","Projected"], refine_rows)}

For the four-site typical bath the same-draw return diagnostic gives escape {f(typ16.loc[.25,"arithmetic"])} at the first core time and {f(typ16.loc[8,"arithmetic"])} at $t=8$. Holding the corresponding cluster completely isolated gives {f(typ16.loc[.25,"isolated"])} and {f(typ16.loc[8,"isolated"])}. The bath is already weak at short time, and the isolated cluster retains too much weight at later times.

## 5. Complexity

With $N_k$ supercell momenta and $S$ disorder samples, one arithmetic CPA iteration costs $O((N_k+S)N_c^3)$ for dense inverses. The batch storage scales as $O((N_k+S)N_c^2)$. The largest-tile refined band-centre solve took {f(refined[refined.cell.eq(4)].wall_s.max(),3)} seconds for its slowest disorder. At fixed quadrature and iteration count, multiplying the tile side by two multiplies dense arithmetic by about $64$. Maintaining accuracy of the disorder average as its integration dimension grows can increase that factor.

{markdown_table(["Nc","Coarse band centre median s","Coarse band centre max s","Medium propagation W=16 through t=64, s"], cost_rows)}

The finite-orbital recurrence uses $O(N_s K L^2m^2)$ work and $O(L^2m^2)$ potential storage for $N_s$ realizations and halfwidth $L$. The $m^2$ factor comes from each on-site matrix-vector product. Box accumulation adds $O(N_s K N_t (R_{{max}}+1)^2 m)$ for $N_t$ times. Choosing the degree $K$ uses $(4+W/2)t$ and a tolerance-dependent tail margin. For ballistic widths proportional to $t$, this gives about $t^3$ work at fixed sampling and orbitals. Under a diffusive width proportional to the square root of time it gives about $t^2$ work. Halving the sampling SE needs roughly four times the samples. The orbital and cluster biases have no calibrated tolerance law.

{markdown_table(["W","Max t","L","Samples","K at Nc=16","Min wall s","Max wall s"], timescale_rows)}

Core propagation took {f(profile_times.sum()/60,3)} minutes of summed serial wall time. Extended propagation took {f(long_times.sum()/60,3)} minutes by the same accounting. At fixed sample and orbital counts, extrapolating the $W=1,N_c=16$ job from $t=64$ to $t=256$ takes about {f(extrapolated[0],3)} minutes with diffusive domain growth and {f(extrapolated[1],3)} minutes with ballistic growth. Both exceed the per-job limit. The typical solve costs $O(N_E S N_c^3+N_EN_cN_k)$ per iteration plus FFT Hilbert transforms. Its coarse runs took {f(typical.groupby('source').wall_s.max().min(),3)}–{f(typical.groupby('source').wall_s.max().max(),3)} seconds.

Run `./run.sh` from this directory. It sets single-thread limits and runs each calculation sequentially under niceness 19 with a per-process memory cap and timeout. Raw spectral, sample, and refinement data are in `data/`. Timing columns share the job time across all generated rows.

## 6. Trustable regime

The table gives the longest **tested prefix** of the core time grid where the largest tile agrees with the reference sample mean within $0.01$ absolute error at all three radii. Small escape probabilities can still have large relative errors. These thresholds describe the sampled benchmark cells.

{markdown_table(["W","Last t in prefix","Max abs discrepancy t≤1","Max core abs discrepancy"], window_rows)}

At later times changing the tile and orbital counts changes the retained mass. The typical DOS has a different normalization from an arithmetic spectral measure. Its normalized Fourier proxy supplies no trustable strong-disorder dynamical regime in this test. The short-time analytical statements apply to the model mean, while the reported numerical estimates provide no certified interval for the exact escape.

The analytic model-bias bound reaches the trivial value $1$ at the following first tested times, irrespective of orbital count. A numerical interval in the early regime would also require verified roundoff enclosures and concentration across independent realizations of the surrogate.

{markdown_table(["W","First vacuous t, R=0","R=3","R=10"], model_rows)}

## 7. Strengths / weaknesses / failure modes

- Same-realization propagation retains the embedded two-particle covariance and gives an exact mass sum rule in the surrogate.
- The model reproduces the scalar short-time and weak-disorder coefficients and permits explicit checks against both clean dynamics and single-site CPA.
- Independent orbital rotations across tile boundaries alter repeated-path correlations. Increasing the tile side restores more of them, but the missing correlations accumulate over longer paths.
- Finite orbital count can spuriously move answers towards the scalar result. In particular the original scalar ensemble is recovered at a single orbital, while the coherent-potential limit needs infinitely many.
- Typical DOS mass and the return covariance are different quantities. Restoring unit mass of the geometric DOS cannot restore sample fluctuations.

## 8. Generalisation

The same unitary construction gives averaged density-channel observables for other finite sources and projectors. For other hopping graphs, the Bloch operator and tile geometry change. With long-range hopping, the moment locality and volume arguments require new bounds. Cluster mean fields for interacting systems would need a construction for the interacting channel and its two-particle vertex.

## 9. Open ideas

- **Speculation.** Larger tiles with a fixed orbital count could be paired against larger orbital counts at the same origin offsets to separate missed boundary recurrences from finite-orbital recurrences. A spatially resolved long-time return kernel may identify which shells account for the difference in box escape.
- **Speculation.** The short-time coefficient scales with the fraction of bonds crossing tile faces. A systematic embedding that retains overlapping tile path correlations could be tested against that coefficient before evaluating expensive late-time transport.
"""
    Path("REPORT.md").write_text(report)
    print(f"{len(records)} arithmetic and {len(typical[typical.t.between(.25,16)])*3} typical rows")
    print(f"maximum observed core mass defect {floor:g}")


if __name__ == "__main__":
    main()
