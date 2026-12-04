"""Assemble the benchmark results, report, and scaling figure."""
import csv
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from math import ceil, comb, factorial, log
from pathlib import Path

from flint import arb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import NullLocator

from evolve import GAUSS, HEADER, H, TIMES, TOL, schedule, write_csv

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "reference" / "reference.csv"
GROUPS = ("weak", "mid", "strong", "refine")


def read(path):
    with (HERE / path).open(newline="") as stream:
        return list(csv.DictReader(stream))


def keyed(rows, *columns):
    return {tuple(row[col] for col in columns): row for row in rows}


def ts(t):
    return str(float(t))


def table(headers, rows):
    return "\n".join(("| " + " | ".join(headers) + " |",
                      "| " + " | ".join(["---"] * len(headers)) + " |",
                      *("| " + " | ".join(str(entry) for entry in row) + " |" for row in rows)))


def diagram(base, wide, costs):
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.65), layout="constrained")
    colors = {1: "#3479a1", 4: "#b55b40", 16: "#3d825a"}
    for W in colors:
        for cut, style in (("near1", "o-"), ("spatial", "s--")):
            rows = [r for r in base if int(r["W"]) == W and r["cut"] == cut]
            axes[0].plot([float(r["t"]) for r in rows], [float(r["entropy"]) for r in rows],
                         style, color=colors[W], ms=3, label=f"W={W} {cut}")
    axes[0].set(xscale="log", xlabel="Time", ylabel="Entropy (nats)",
                title="Crossed samples (80 per side)")
    axes[0].legend(fontsize=7, ncol=2, loc="upper left")
    for m, style in ((96, "o-"), (192, "s--")):
        rows = [r for r in wide if r["cut"] == "near1" and int(r["m"]) == m]
        axes[1].plot([float(r["t"]) for r in rows], [float(r["tail_at_32"]) for r in rows],
                     style, ms=4, label=f"{m} per side")
    axes[1].set(xscale="log", xlabel="Time", ylabel="Weight beyond rank 32",
                title="Strong disorder (W=16)")
    axes[1].legend(fontsize=8, loc="lower right")
    for W in colors:
        rows = [r for r in costs if int(r["W"]) == W and r["variant"] == "tol"]
        times = [float(r["t"]) for r in rows]
        axes[2].plot(times, [float(r["flux"]) for r in rows], "o-", color=colors[W],
                     ms=3, label=f"W={W}")
        axes[2].plot(times, [float(r["trunc"]) for r in rows], "s--", color=colors[W], ms=3)
    axes[2].set(xscale="log", yscale="log", xlabel="Time", ylabel="State-norm allowance",
                title="Boundary flux (solid), truncation (dashed)")
    axes[2].legend(fontsize=8)
    ticks = ((0.25, 0.5, 1, 2, 4, 8, 16, 32), (16, 32, 64), (0.25, 0.5, 1, 2, 4))
    for ax, time_ticks in zip(axes, ticks, strict=True):
        ax.set_xticks(time_ticks, [f"{t:g}" for t in time_ticks])
        ax.xaxis.set_minor_locator(NullLocator())
        ax.grid(alpha=0.25)
    fig.savefig(HERE / "rank_scaling.png", dpi=170)
    plt.close(fig)


def scaling(cost):
    rows = []
    for W in (4, 16):
        a = 4 + W / 2
        k, *_ = schedule(a, H)
        for t in (8, 32):
            z = arb(a) * t / 2
            b = arb(W) * t / (2 * arb(3).sqrt())
            target = arb("1e-4")
            p = 0
            while not b**(p + 1) / factorial(p + 1) <= target:
                p += 1
            d = ceil(float(z.upper()))
            while not 4 * z**(d + 1) / factorial(d + 1) / (1 - z / (d + 2)) <= target:
                d += 1
            lower = (comb(d + 1, p) + 7) // 8
            observed = cost[str(W), "tol", "4.0"]
            fixed = float(observed["step_s"]) * t / float(observed["t"])
            scaled = fixed * lower / int(observed["nodes"])
            rows.append(dict(W=W, t=t, p=p, d=d, orbit_floor=lower,
                             moment_bytes_floor=8 * (k + 1) * lower,
                             reused_graph_s=fixed, extrapolated_s=scaled,
                             per_step_compression_budget=0.00025 * H / t))
    write_csv("scaling.csv", rows)
    return rows


def main():
    calculated = [r for group in GROUPS for r in read(f"evolve_{group}.csv")]
    calculated.sort(key=lambda r: (int(r["W"]), int(r["R"]), float(r["t"]), r["variant"]))
    write_csv("results.csv", calculated, HEADER)
    primary = keyed((r for r in calculated if r["variant"] == "tol"), "W", "R", "t")
    ref = {(r["W"], r["R"], ts(r["t"])): r for r in read(REFERENCE)
           if r["dist"] == "uniform" and r["init"] == "A" and r["t"] != "inf"}
    diag = read("diagnostic_weak.csv") + read("diagnostic_strong.csv")
    base = [r for r in diag if r["m"] == "80"]
    diag_at = {(r["W"], r["cut"], ts(r["t"])): r for r in base}
    finite = read("diagnostic_finite.csv")
    wide = read("diagnostic_wide.csv")
    if all(r["cut"] == "near1" for r in wide):
        wide += read("diagnostic_wide_spatial.csv")
    repeat = read("diagnostic_replicate.csv")
    extended = read("diagnostic_extended.csv")
    weaklong = read("diagnostic_weaklong.csv")
    costs = [r for group in GROUPS for r in read(f"cost_{group}.csv")]
    cost = keyed(costs, "W", "variant", "t")
    scaling_rows = scaling(cost)
    diagram(base, wide, costs)
    free = read("validate_free.csv")
    fibres = read("validate_fibres.csv")
    free_s = read("diagnostic_free.csv")
    legendre = read("diagnostic_legendre.csv")
    m09 = keyed(read("m09_same_graph.csv"), "W", "R", "t")
    diag_cuts = ("near0", "near1", "spatial")

    def get(W, R, t):
        return primary[str(W), str(R), ts(t)]

    def width(row):
        return float(row["hi"]) - float(row["lo"])

    def format_interval(row):
        endpoints = []
        for key, direction in (("lo", ROUND_FLOOR), ("hi", ROUND_CEILING)):
            value = Decimal.from_float(float(row[key]))
            place = Decimal(1).scaleb(value.adjusted() - 5)
            endpoints.append(str(value.quantize(place, rounding=direction).normalize()))
        return "[" + ", ".join(endpoints) + "]"

    def reference(W, R, t):
        return ref[str(W), str(R), ts(t)]

    spectral_table = table(("W", "t", "Origin + particle", "Near + particle", "Spatial"),
                           ((W, t, *[
                               f"{float(diag_at[str(W), cut, ts(t)]['entropy']):.3f} / "
                               f"{diag_at[str(W), cut, ts(t)]['rank_weight']}"
                               for cut in diag_cuts])
                            for W in (1, 4, 16) for t in (0.5, 1, 2, 4, 8)))
    full_rank = table(("Cut", "t", "Draws per side", "Entropy", "$r_{.001}$", "Weight beyond 32",
                       "Purity estimate"),
                      ((r["cut"], r["t"], r["m"], f"{float(r['entropy']):.3f}",
                        r["rank_weight"], f"{float(r['tail_at_32']):.3f}",
                        f"{float(r['purity_unbiased']):.4g}") for r in wide))
    Legendre = table(("t", "Legendre entropy", "Crossed entropy", "Legendre ranks",
                      "Crossed ranks", "Graph state error allowance"),
                     ((r["t"], f"{float(r['entropy']):.3f}",
                       f"{float(diag_at['4', 'near0', ts(r['t'])]['entropy']):.3f}",
                       f"{r['rank_weight']} / {r['rank_norm']}",
                       f"{diag_at['4', 'near0', ts(r['t'])]['rank_weight']} / "
                       f"{diag_at['4', 'near0', ts(r['t'])]['rank_norm']}",
                       f"{float(r['state_error']):.3g}") for r in legendre))
    selected = ((1,0,1), (1,0,2), (1,3,2), (1,3,4), (2,3,2), (4,0,1), (4,3,2), (4,3,4),
                (8,0,1), (16,0,0.5), (16,0,1), (16,3,2), (16,3,4))
    comparisons = table(("W", "R", "t", "M20", "Reference ± SE", "M20 enclosure"),
                        ((W, R, t, f"{float(get(W,R,t)['P_esc']):.8g}",
                          f"{float(reference(W,R,t)['P_esc']):.8g} ± "
                          f"{float(reference(W,R,t)['stderr']):.2g}", format_interval(get(W,R,t)))
                         for W, R, t in selected))
    report_cost = table(("W", "t", "Rank", "Block amplitudes / orbit count", "Hybrid amplitudes",
                         "Hybrid indices", "Coordinates at hybrid loss", "Step s", "Compression s"),
                        ((W, t, r["rank_sum"], f"{int(r['stored']):,} / {int(r['nodes']):,}",
                          f"{int(h['stored']):,}", f"{int(h['extra_indices']):,}",
                          f"{int(h['same_loss_sparse']):,}", f"{float(r['step_s']):.3f}",
                          f"{float(r['compression_s']):.3f}")
                         for W in (1, 4, 16) for t in (0.25, 0.5, 1, 2, 4)
                         for r, h in [(cost[str(W), "tol", ts(t)], cost[str(W), "hybrid", ts(t)])]))
    scales = table(("W", "t", "Fixed graph step s", "(p,d) for sufficient cutoffs",
                    "Orbit floor", "Moment bytes floor", "Projected step s", "Compression / step"),
                   ((r["W"], r["t"], f"{r['reused_graph_s']:.2f}", f"({r['p']},{r['d']})",
                     f"{r['orbit_floor']:.2e}", f"{r['moment_bytes_floor']:.2e}",
                     f"{r['extrapolated_s']:.2e}", f"{r['per_step_compression_budget']:.2g}")
                    for r in scaling_rows))
    regimes = []
    for W in (1, 2, 4, 8, 16):
        frontier = []
        for R in (0, 3):
            cells = [get(W, R, t) for t in TIMES if (str(W), str(R), ts(t)) in primary]
            last = max(float(r["t"]) for r in cells if width(r) <= 1e-3)
            vacuous = [float(r["t"]) for r in cells if width(r) == 1]
            frontier.extend((f"{last:g}", f"{min(vacuous):g}" if vacuous else "—"))
        settings = cost[str(W), "tol", "1.0"]
        regimes.append((W, f"({settings['p']},{settings['d']})", *frontier))
    trust = table(("W", "Primary (p,d)", "Last $R=0$ width ≤ 0.001", "First $R=0$ width = 1",
                   "Last $R=3$ width ≤ 0.001", "First $R=3$ width = 1"), regimes)

    fixed_small = [r for r in finite if r["m"] == "80"]
    size_shift = max(abs(float(r["entropy"]) - float(diag_at["16", r["cut"], ts(r["t"])]["entropy"]))
                     for r in fixed_small)
    long_by = keyed(weaklong, "W", "cut", "t", "L", "m")
    weak_shift = max(abs(float(long_by[W, cut, t, "28", "64"]["entropy"]) -
                         float(long_by[W, cut, t, "36", "64"]["entropy"]))
                     for W in ("1", "4") for cut in ("near1", "spatial") for t in ("8", "16"))
    late_spread = long_by["1", "near1", "16", "36", "64"]
    growth = {W: float(long_by[W, "near1", "16", "36", "64"]["mean_radius_sq"]) /
                 float(long_by[W, "near1", "8", "36", "64"]["mean_radius_sq"])
              for W in ("1", "4")}
    late_strong = keyed(extended, "cut", "t", "m")["near1", "64", "80"]
    repeat_by = keyed(repeat, "cut", "t", "m")
    b32 = diag_at["16", "near1", ts(32)]
    r32 = repeat_by["near1", "32", "128"]
    w = keyed(wide, "cut", "t", "m")
    small = w["near1", "64", "96"]
    large = w["near1", "64", "192"]
    purities = [float(w["near1", str(t), "192"]["purity_unbiased"]) for t in (16, 32, 64)]
    renyi = [-log(value) for value in purities]
    rank_from_purity = (1 - 1e-3)**2 / purities[-1]
    late_size = ""
    if (HERE / "diagnostic_finite64.csv").exists():
        check = keyed(read("diagnostic_finite64.csv"), "t", "m")["64", "80"]
        late_size = (f" At $t={check['t']}$ the paired near-cut purity estimates are "
                     f"{float(check['purity_unbiased']):.3g} at $L={check['L']}$ and "
                     f"{float(late_strong['purity_unbiased']):.3g} at $L={late_strong['L']}$.")
    refinement = keyed((r for r in calculated if r["variant"] == "tol_4_13"),
                       "W", "R", "t")["4", "3", "4.0"]
    cutoff = cost["4", "tol", "4.0"]
    compression = cost["4", "tol", "1.0"]
    hybrid = cost["4", "hybrid", "1.0"]
    hybrid_bytes = 8 * int(hybrid["stored"]) + 4 * int(hybrid["extra_indices"])
    sparse_bytes = (8 + 4) * int(hybrid["same_loss_sparse"])
    hard = cost["4", "rank2", "1.0"]
    m09_cell = m09["4", "0", "1"]
    rank2_result = keyed((r for r in calculated if r["variant"] == "rank2"),
                         "W", "R", "t")["4","0","1.0"]

    # Reproduction and basic integrity checks.
    assert len(calculated) == len(set((r["W"], r["R"], r["t"], r["variant"]) for r in calculated))
    assert all(0 <= float(r["lo"]) <= float(r["P_esc"]) <= float(r["hi"]) <= 1
               for r in calculated)
    assert all(float(r["lo"]) <= float(r["free_exact"]) <= float(r["hi"]) for r in free)
    assert all(abs(float(r["norm2"]) - 1) < 1e-6 for r in base)
    disjoints = [
        r for r in primary.values()
        if (float(r["hi"]) < float(reference(int(r["W"]), int(r["R"]), float(r["t"]))["lo"])
            or float(r["lo"]) > float(reference(int(r["W"]), int(r["R"]), float(r["t"]))["hi"]))
    ]

    paragraphs = ["""# M20 tensor low-rank compression

## 1. Method in one paragraph

I measure Schmidt spectra of the disorder-enlarged wavefunction across three spatially organized cuts. The main diagnostic uses crossed disorder draws, with an independent Legendre calculation for one cut. I then use block Schmidt factors to carry the coefficient state between Taylor steps on a reachable polynomial graph. Every step pays for the actual discarded state norm and the flux from the graph into the omitted space. The observable is the squared projection onto escaped particle sites, averaged over uniform static disorder. The purification and augmented-space formulations are due to Belén Paredes, Frank Verstraete and Juan Ignacio Cirac, *Exploiting Quantum Parallelism to Simulate Quantum Random Many-Body Systems* (2005), and Abhijit Mookerjee, *A New Formalism for the Study of Configuration Averaged Properties of Disordered Systems* (1973). Schmidt truncation of unfoldings is a building block of Ivan V. Oseledets, *Tensor-Train Decomposition* (2011). [Paredes et al.](https://doi.org/10.1103/PhysRevLett.95.140501) [Mookerjee bibliography](https://abhijitmookerjeesgroup.yolasite.com/publications.php) [Oseledets](https://doi.org/10.1137/090752286)

## 2. What is computed exactly and what is approximated

The enlarged Hamiltonian acts in each disorder fibre as the physical Hamiltonian. Its seed is the particle at the origin times the constant in every local uniform-disorder space. The Legendre coefficient joining degrees $j-1$ and $j$ on the particle site is $Wj/(2\\sqrt{4j^2-1})$. Hopping changes the particle position and leaves all degrees fixed. Parseval identifies the squared norm in escaped particle sites with the benchmark probability. The sparse basis includes the states reachable within graph depth $d$ with total degree at most $p$. It uses the M09 normalized square-symmetry orbit sums and keeps the matrix for all outgoing edges. This basis truncates local degree, joint degree and spatial reachability together. Multiplying each basis state by $(-i)^{|x|_1+\\sum_j n_j}$ reduces the time evolution of the real seed to real skew-symmetric propagation without changing probabilities.

For evolution I split off the origin ancilla. It is fixed under the lattice symmetry, so its degree is an independent row index in the orbit representation. A column encodes the particle and the other ancillas. For each such column the admissible origin degrees form an uninterrupted prefix starting at zero. A path to origin degree $j$ can reach degree $j-k$ by replacing every intermediate origin degree $n$ by $\\max(0,n-k)$ and deleting the resulting self-steps. I group columns with the same prefix length, forming rectangular coefficient blocks. I evolve a step with a Taylor polynomial, obtain approximate leading singular subspaces of each block from its small left Gram matrix, and store the retained factors. Full blocks are stored directly when that requires fewer amplitudes. The rank reported is the sum of allocated ranks across blocks, with dense blocks counted at their maximal rank. The `tol` mode selects singular components at fixed per-step norm tolerance. The `hybrid` mode screens small columns before selecting singular components. The `rank2` mode caps each block at rank two. The full graph is needed during propagation. The stored factors are decoded at the start of the next step.

For diagnostics the origin and near cuts put the entire particle index with the disorder at the origin or in the Manhattan-radius-one diamond, respectively. The spatial cut places the particle occupation and the disorder at each site on its own side of the line $x_1=0$, with the line included on the left. The reduced density matrix is block diagonal in left particle number. Its spectrum combines the two sectors for a particle on the left or on the right. Two independent lists of $m$ draws for the disorder on either side give an empirical product measure. I propagate all $m^2$ crossed fibres by Chebyshev on a Dirichlet square. The amplitude unfolding has weights $1/m$ and uses the particle index on the appropriate side. The normalized squared singular values are the reported weights. The empirical near-cut rank is at most $m$ and the spatial rank is at most $2m$. I also estimate finite-box purity with a U-statistic that removes all repeated near or far draw indices from the four-fibre product in the squared Gram norm. This removes the finite-sample diagonal contribution in expectation. The empirical eigenvalues, entropy, rank, purity estimates and box-change comparisons are numerical diagnostics.

## 3. Error control

Let $P$ denote the retained graph, $A=PHP$, $B=(1-P)HP$, and $u$ the decoded step input. Infinite-volume Duhamel gives
$$
\\|e^{-ihH}u-e^{-ihA}u\\|\\le \\int_0^h \\|B e^{-isA}u\\|\\,ds.
$$
This single flux includes all local ancilla levels outside the graph and all sites outside the graph. Every omitted orbit receives the sum of its incoming amplitudes. Cauchy–Schwarz bounds the integral by the square root of $h$ times the squared-flux integral. The latter uses a Gauss–Legendre panel. With $a=4+W/2$, the $2g$th derivative of the squared flux has absolute bound $a^2(2a)^{2g}\\|u\\|^2$ by repeated commutation with $A$. The quadrature remainder has magnitude at most this derivative bound times $h^{2g+1}(g!)^4/[(2g+1)((2g)!)^3]$. The Taylor remainder in evaluating the unitary at panel nodes or the endpoint is at most $(as)^{K+1}\\|u\\|/(K+1)!$ by the integral form of the remainder.

For numerical errors I use the individually checked Arb coefficient conversion from M09. The entrywise absolute matrices for $A/a$ and $B/a$ have operator norm at most one by compression of the absolute hopping and diagonal multiplication matrices. Each sparse row has at most six nonzero entries. Under standard binary64 round-to-nearest sparse and dense multiply/add arithmetic, the componentwise matvec perturbation is at most $64u_{64}$ times the absolute-matrix action on the absolute input, with an additive allowance for subnormals. The scaled Taylor recurrence therefore allows a norm perturbation of $128ku_{64}(ah)^k\\|u\\|/k!$ in term $k$. This covers the checked coefficient errors, sparse accumulation and scalar scaling by induction. The code only uses $ah\\le3$ and $K\\le32$. Arb encloses the quadrature nodes and weights, the Taylor coefficient conversions, the remainder formulas and the final endpoints. Dense reductions use $4nu_{64}$ for a reduction of length $n$, plus an additive subnormal allowance.

The computed difference between the step polynomial and the decoded compressed state bounds compression once subtraction, norm reduction and possible variation between decodings are enclosed. Each factor contraction uses the product of the Frobenius norms times the dot-product error factor of its inner dimension. The same residual check covers dropping columns, the SVD approximation and the hard cap. The certificate requires no accuracy guarantee from the eigensolver. Unitarity allows summing the flux, evaluation and compression errors in state norm. The probability interval intersects the projector triangle bounds for escape and its complement with the trace-distance bound for the normalized approximation. If $r$ is its norm before normalization and $e$ the state error, the trace-distance allowance is $e/\\sqrt{r}$ from the overlap identity for the two states. CSV intervals are rounded outwards and clipped to the physical range. They are deterministic under the stated arithmetic model.

For the Legendre diagnostic the distance to the set of matrices of rank at most $r$ is the square root of discarded Schmidt weight before normalization. It is 1-Lipschitz in Hilbert norm. The reported graph state error therefore bounds the effect of graph and propagation error on this distance. Its computed eigenvalues are ordinary floating-point diagnostics. The crossed-sample eigenvalues and finite-volume comparisons have no continuum error certificate.
"""]
    paragraphs.append(f"""## 4. Results

The free infinite-lattice solution fell inside all {len(free)} deterministic check intervals, with largest point error {max(float(r['free_abs_error']) for r in free):.3g}. The free crossed diagnostic reproduces the one-weight near spectrum and the two-weight spatial spectrum (a particle falls on either side), with maximum eigenweight error {max(float(r['free_spectrum_abs_error']) for r in free_s):.3g}. Across {len(fibres)} disordered fibre checks against the shared Chebyshev code, the maximum probability difference was {max(float(r['abs_error']) for r in fibres):.3g}. See [validate_free.csv](validate_free.csv), [diagnostic_free.csv](diagnostic_free.csv), [validate_fibres.csv](validate_fibres.csv), and [anderson.py](../../common/anderson.py).

**Schmidt diagnostics.** Entries are entropy in nats / rank to discard at most {1e-3:g} of the squared norm. The raw spectra and the ranks for {1e-3:g} norm error (discarded weight {1e-6:g}) are in the diagnostic CSVs. The baseline uses {int(base[0]['m'])} draws per side. Spatial cuts are often less entangled than the cuts holding the entire particle register on one side.

{spectral_table}

For the particle-plus-origin cut at $W=4$, the Legendre calculation resolves the distribution directly in polynomial coefficients. The gap to crossed sampling grows as the sample rank approaches its ceiling. Ranks are shown for the weight and norm tolerances, in that order. The graph-state allowance includes M09 propagation and boundary flux.

{Legendre}

For $W=16$ the near-cut entropy at $t={float(b32['t']):g}$ looks close to a plateau at {float(b32['entropy']):.3f} nats with {b32['m']} draws per side. The independent {r32['m']}-draw run gives {float(r32['entropy']):.3f} nats. The larger run below nests {small['m']} draws within {large['m']}. At $t={float(large['t']):g}$, rank {32} leaves {float(large['tail_at_32']):.1%} of the empirical near-cut weight at {large['m']} draws per side. The fixed-rank tail and entropy both change substantially with sample count. Purity is the diagonal-corrected finite-box estimate. It is a different statistic from the entropy, and each value still has sampling and box error.

{full_rank}

With the largest sampling budget the near-cut purity estimates at successive time doublings are {purities[0]:.3g}, {purities[1]:.3g}, and {purities[2]:.3g}. The corresponding plug-in Rényi-2 entropies are {renyi[0]:.2f}, {renyi[1]:.2f}, and {renyi[2]:.2f} nats. They are consistent with continued, roughly logarithmic growth over these doublings. For exact purity $\\operatorname{{Tr}}\\rho^2$, Cauchy–Schwarz requires $r\\ge(1-10^{{-3}})^2/\\operatorname{{Tr}}\\rho^2$ to keep all but {1e-3:g} of the squared norm. Plugging in the latest numerical purity gives a rank scale of {rank_from_purity:,.0f}. Its reliability depends on the finite-box and sampling errors in the purity estimate.{late_size}

Paired strong-disorder runs changed the entropy by at most {size_shift:.3g} nats across the tested cuts and times when the box radius increased from {fixed_small[0]['L']} to {diag_at['16','near1',ts(32)]['L']}. At weak and intermediate disorder, the late-time check increased the box radius from {long_by['1','near1','16','28','64']['L']} to {late_spread['L']}, at fixed draws, giving a maximum entropy change {weak_shift:.3g} nats. The squared particle radius in the $W=1$ near-cut run was {float(late_spread['mean_radius_sq']):.3g} at $t={late_spread['t']}$, compared with {float(late_strong['mean_radius_sq']):.3g} at $W=16,t={late_strong['t']}$. Doubling time from $t=8$ to $t=16$ multiplies the squared radius by {growth['1']:.2f} at $W=1$ and {growth['4']:.2f} at $W=4$, closer to ballistic and diffusive growth, respectively, over that octave. The strong-disorder wavepacket remains much more concentrated on these tests, while the near-cut spectra remain broad. The sampled ranks reach their ceiling. Saturation of the continuum rank and entropy remains unresolved. The empirical weak-disorder growth is consistent with the increasing number of sites sampled by the moving particle. Strong-disorder amplitudes retain disorder-dependent phases and resonant contributions even when the particle density spreads slowly. These observations establish no asymptotic growth law. This is a wavefunction diagnostic distinct from M10's closed Sobol’ indices of the scalar escape integrand. [M10](../M10_uq_sampling/REPORT.md)

**Escape.** The results file contains {len(calculated)} deterministic rows, including {len(primary)} primary grid cells. The table shows selected `tol` results and M01 reference means with one standard error. These are comparison values. The last column uses the deterministic state certificate. There are {len(disjoints)} disjoint enclosures between the `tol` results and the production reference's reported probabilistic intervals.

{comparisons}

At $W=4,t=4$ the two cutoff choices both have vacuous enclosures. The primary graph gives $P_{{\\rm esc}}={float(get(4,3,4)['P_esc']):.5f}$ at $R=3$, and changing the cutoffs gives {float(refinement['P_esc']):.5f}. At $W=16$ the estimates for the larger box also deteriorate at late times, as the graph excludes configurations reached after repeated on-site phase evolution. For the hard cap at $W=4,t=1$, the cumulative compression allowance is {float(hard['trunc']):.3g} and the $R=0$ estimate moves by {abs(float(rank2_result['P_esc'])-float(get(4,0,1)['P_esc'])):.3g} relative to `tol`. The bound tracks the loss of the joint wavefunction, which can exceed the observable error. [results.csv](results.csv) [Production reference](../../reference/reference.csv) [M04](../M04_time_series/REPORT.md)

![Schmidt entropy, fixed-rank tails and state-error allowances](rank_scaling.png)
""")
    paragraphs.append(f"""## 5. Complexity

For $N$ retained orbits and $M$ omitted neighbours, one step uses $O(KN+gKN+gM)$ work for $K$ Taylor powers and $g$ quadrature nodes, and carries $O(KN+gN+gM)$ working values. For a block of $n$ columns and $b$ admissible origin degrees, the Gram matrix and eigenvectors cost $O(b^2 n+b^3)$ and applying the selected subspace costs $O(rbn)$. Its stored payload is at most $bn$ or $r(b+n)$. The graph, layout and working arrays remain present even if payload shrinks. Switching the requested $R$ only changes the final probability mask. I use local step length $h={H:g}$ and {GAUSS} quadrature nodes. With a fixed graph, costs grow linearly in the number of steps. For stronger $W$ the Taylor order and omitted-space amplitudes grow. To reduce a local tolerance, the discarded singular weight budget scales quadratically in that tolerance, with rank determined by the observed spectrum.

The `tol` rank and payload below use a per-step norm selection target {TOL:g}. Times are cumulative step and compression wall seconds, excluding graph and index construction and the extra coordinate-loss comparison. Hybrid payloads and their additional integer gather indices are counted separately. The last comparison column gives the number of largest-magnitude coordinates needed to stay within the hybrid step's measured state loss, on the same polynomial graph just before compression. That comparison is numerical. Sparse coordinates also require indices. Screening can reduce the block payload substantially. At $W=4,t=1$ the hybrid uses {int(hybrid['stored']):,} amplitudes against {int(hybrid['same_loss_sparse']):,} sparse coordinates at the same local loss. With binary64 amplitudes and 32-bit indices, their respective payloads are {hybrid_bytes/1e6:.2f} MB and {sparse_bytes/1e6:.2f} MB. The extra cost of building the graph and expanding the Taylor powers remains even where the compressed payload is small.

{report_cost}

At $W=4,t=1$ the same {m09_cell['states']}-orbit graph took {float(compression['build_s']):.3f} s to construct with its block layout. M20 used {float(compression['wall_s']):.3f} further seconds for the three outputs through that time. The M09 same-graph Chebyshev flux run used {float(m09_cell['total_s'])-float(compression['build_s']):.3f} further seconds. The $R=0$ interval widths were {width(get(4,0,1)):.3g} for M20 and {float(m09_cell['width']):.3g} for M09. Both meet the width threshold through that grid point, at comparable cost. The block truncation therefore did not extend the certified time window. M20's $W=4,t=4$ cumulative flux {float(cutoff['flux']):.3g} exceeds its compression allowance {float(cutoff['trunc']):.3g} by orders of magnitude. [M09 same-graph calculation](m09_same_graph.csv) [M09 report](../M09_augmented_pc/REPORT.md)

For extrapolation, fixed-graph timings reuse the measured per-step rates. Those runs would have lost their certificates. A sufficient a priori graph instead allocates {1e-4:g} state error each to total degree and reachability. Using the M09 degree-raising argument and Chebyshev locality, choose $p,d$ from $(Wt/(2\\sqrt{{3}}))^{{p+1}}/(p+1)!$ and twice the Chebyshev factorial tail. A path of $d-p$ hops can distribute up to $p$ raises across its visited sites, giving at least $\\lceil\\binom{{d+1}}{{p}}/8\\rceil$ orbits. This is a lower bound for those particular cutoffs. The moment allocation counts binary64 Taylor arrays only. The runtime projection extrapolates measured stepping cost per orbit and omits graph construction and compression. The per-step compression budget divides a fixed state allowance {2.5e-4:g} across all steps. A sharper flux-adaptive graph could require much less than this sufficient construction.

{scales}

Diagnostics cost $m^2$ fibre solves and roughly $O(m^3 S)$ Gram work at $S$ spatial sites. The long-time strong-disorder diagnostics store the empirical fibre array and grow with both requested times and box area. The reported timings and bounds can be regenerated sequentially with `./run.sh`. [scaling.csv](scaling.csv) [Cost logs](cost_mid.csv)

## 6. Trustable regime

The table gives the last tested time with deterministic width at most {1e-3:g} and the first tested time with a vacuous enclosure, for the primary `tol` grid. A dash marks the absence of a vacuous enclosure among the sampled times. At $W=1,R=3,t=2$ the estimate agrees well with the reference but its interval is too broad for the width target. For $R=3$ near the origin of time the certified error is absolute. Relative accuracy may be poor when the true escape probability is very small. The certified results concern finite-time dynamics. The Schmidt growth and spatial concentration at later times are empirical.

{trust}

## 7. Strengths / weaknesses / failure modes

- The projection-defect certificate treats graph and ancilla truncation together and includes the actual contraction error at every step. It controls escape for every spatial projector applied to the same state.
- The crossed spectra probe cuts that preserve geometry. The sample-rank ceiling can simulate late-time saturation, especially when a large part of the spectrum is near that ceiling.
- With strong disorder the particle occupies fewer sites in the measured window, but the joint wavefunction remains coupled to broad disorder sectors. The tests give no evidence of a small fixed bond dimension at the tested strong-disorder late times.
- At weak disorder, a broader particle wavefront visits more independent ancillas. At the requested accuracy even the one-ancilla cut consumes most of the attainable block payload by intermediate times.
- The graph working memory remains large. The experiment implements a single split and blockwise ranks. Its scaling does not establish a lower bound for a tree network or a different tensor-train order.
- At long times the degree and depth errors dominate the state-norm certificate. At a hard rank cap the accumulated discarded norm also becomes appreciable.

## 8. Generalisation

A state norm bound applies to any bounded physical observable for the same initial state. The graph cutoff and defect argument generalize to finite-degree lattices with bounded multiplication, with new sparsity and absolute-operator-norm constants. A different cut may require a rectangular completion or an explicit cost for masking the reconstruction. A bounded nonuniform marginal changes the Jacobi recurrence and may break the real gauge. Interacting many-body systems still admit a disorder purification, but both the particle-side Hilbert spaces and the number of distinct ancilla configurations grow substantially.

## 9. Open ideas

- A phase factor generated by the origin potential is a local unitary on an ancilla. Moving that phase out of the coefficient representation preserves the physical observable and the diagnostic Schmidt spectra, while it may make a polynomial degree cutoff cheaper near the origin. This has not been tested.
- A tree organized by spatial sectors could apply Hamiltonian terms while retaining the compressed state throughout a step. Certifying each algebraic compression and the outgoing ancilla flux would test whether it offers a computational advantage over the present sparse graph.
- A crossed-sample calculation with larger independent lists could resolve the low-weight tail. Removing repeated indices in higher spectral moments may help separate continuum decay from sampling saturation, subject to their own variance.
""")
    (HERE / "REPORT.md").write_text("\n".join(paragraphs))


if __name__ == "__main__":
    main()
