"""Generate the report from certified endpoints and measured diagnostics."""
import csv
import json
from math import ceil, comb, factorial, floor
from pathlib import Path

import numpy as np

from moments import BENCH, M04, gap_moments


D = json.loads(Path("diagnostics.json").read_text())
WS = D["parameters"]["W"]
TS = D["parameters"]["t"]
NSET = D["parameters"]["n"]


def read(path):
    with open(path, newline="") as file:
        return list(csv.DictReader(file))


windows = {(int(r["W"]), int(r["n"]), float(r["tolerance"])): r for r in read("windows.csv")}
m04_windows = {(r["variant"], int(r["W"]), int(r["R"]), r["width_target"]):
               float(r["t_star_lower"]) for r in read(M04 / "windows.csv")}
mc = {(int(r["W"]), int(r["R"]), float(r["t"])): r
      for r in read(BENCH / "reference/reference.csv") if r["t"] != "inf"}
results = read("results.csv")


def grid(w, t):
    return D["grid"][str(w)][str(float(t))]


def width(x):
    return x[1]-x[0]


def f(x, places=6):
    return f"{x:.{places}g}"


def pair(x, places=7):
    return f"[{f(x[0],places)}, {f(x[1],places)}]"


def ref(w, r, t):
    row = mc[w, r, t]
    return f'{f(float(row["P_esc"]), 8)} ± {f(float(row["stderr"]), 2)}'


def window(w, n, eps):
    row = windows[w, n, eps]
    return float(row["t_lower"]), float(row["t_upper"])


def bracket(w, n, eps):
    lo, hi = window(w, n, eps)
    return f"${floor(lo*10**4)/10**4:.4f}–{ceil(hi*10**4)/10**4:.4f}$"


def midpoint(x):
    return sum(x)/2


def show_table(headers, rows, out):
    out.append("| " + " | ".join(headers) + " |")
    out.append("|" + "|".join("---" for _ in headers) + "|")
    for row in rows:
        out.append("| " + " | ".join(map(str,row)) + " |")
    out.append("")


body = [r"""# M17_moment_bounds | Positivity bounds from exact moments

## 1. Method in one paragraph

For a particle initially at the origin, the disorder-averaged return probability is the cosine transform of a positive symmetric energy-gap measure. I combine exact moments of that measure with support constraints to compute the smallest and largest possible cosine integral. Principal quadratures give both extremizers at short times. At later times a linear program proposes dual polynomials and atomic primal measures, and exact rational or Arb arithmetic checks them on the continuous support. I add sampled Fourier nonnegativity and Jensen bounds from an independently computed density of states (DOS), and bound the zero-gap mass. For a larger box I compute exact mixed moments by propagating in the product Legendre basis and use a positive semidefinite contraction to bound the observable. [R. G. Gordon, *Error Bounds in Equilibrium Statistical Mechanics* (1968)](https://scixplorer.org/abs/1968JMP.....9..655G/abstract), [S. Karlin and W. J. Studden, *Tchebycheff Systems: With Applications in Analysis and Statistics* (1966)](https://books.google.com/books/about/Tchebycheff_Systems.html?id=HfhQAAAAMAAJ), [J. C. Wheeler, *Time-correlation functions and spectral densities from modified moments* (1974)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.9.825)

## 2. What is computed exactly and what is approximated

Put $B=8+W$, $a=B/2$, and $y=(\omega/B)^2$. For the return problem the $k$th moment of $y$ comes from the coefficient of $t^{2k}$ in the exact M04 escape series, multiplied by $(-1)^{k+1}(2k)!/B^{2k}$. This gives the entire truncated moment vector as rationals. Support in $[0,1]$ in $y$ follows from the operator norm bound. The objective is $\int\cos(Bt\sqrt y)\,d\mu_y$. The principal representations solve the truncated moment problem whenever its next derivative has fixed sign. Elsewhere I optimize in the Chebyshev basis $T_k(2y-1)$, with continuous-support verification. Auxiliary constraints use a finite set of Fourier frequencies, plus target clipping. Jensen uses even moments of the averaged spectral measure at the origin. Its evenness is exact by disorder sign reversal and the sublattice gauge. [M04 coefficient source](../../methods/M04_time_series/taylor.json)

For the box, $X=H/a$ and $Q_R$ is the outside projector. I compute $G_{jk}=\mathbb E\langle0|X^j Q_R X^k|0\rangle$ and the complementary Gram matrix. The sum is the DOS Gram matrix, and its diagonal gives the exact even DOS moments. In the product basis of ordinary Legendre polynomials, each onsite multiplication has rational raising and lowering coefficients. The coefficient for a representative stores its orbit size times its per-site coefficient. Grouping transitions by square-lattice symmetry preserves the sum, while forming inner products contributes the reciprocal orbit size and the Legendre squared norms. The positive-hopping gauge gives identical projection inner products. Powers are local, so the recurrence computes the infinite-volume moments exactly.

## 3. Error control

**Scalar moment problem.** A degree-$n$ polynomial majorant or minorant integrates exactly against the moment data. For fixed sign of $\partial_y^{n+1}\cos(z\sqrt y)$, with $z=Bt$, the Hermite interpolation remainder gives majorants and minorants from the two principal rules. The rules are Gaussian and Lobatto for odd $n$, and the two Radau rules for even $n$. I compute the node polynomials over the rationals, use Arb root and weight enclosures, check positive weights, and use orthogonality and polynomial division for exactness of their moments. The derivative sign follows from the alternating series for $(-1)^{n+1}\partial_y^{n+1}\cos(z\sqrt y)$ after removing its positive prefactor. The code checks a rational Bernstein lower bound on $0\le z^2 y\le z^2$. The same argument for its time derivative certifies initial monotonicity of the width.

The discrete LP proposes coefficients for a dual of the form $p(y)-\sum_j\lambda_j g_j(y)$ for maximizing either sign of the objective, with $\lambda_j\ge0$ and $\int g_j\,d\mu_y\ge b_j$. The checked inequality gives the upper bound $\int p\,d\mu_y-\sum_j\lambda_j b_j$ after adding the certified uniform residual allowance. In the short-time LP I subtract the exactly integrated Chebyshev head, enclose the remaining Bessel tail by its factorial bound, and bound a rational representative of the residual polynomial at the endpoints and all real critical points. I add the sum of coefficient radii in the Chebyshev basis. For direct trigonometric objectives I use Arb quadratic Taylor bounds on a partition of $\theta\in[0,\pi/2]$, where $y=\cos^2\theta$. A global third derivative bound controls the remainder. The LP solver's objectives and floating-point feasibility tolerances play no role in the validity of the exterior interval. A separate ball solve on the atomic support verifies positive weights solving the exact moment equations and provides a feasible inner objective value. At some late times I can check the moments directly on the two exact sets $\{\omega\colon\cos(t\omega)=\pm1\}$.

For the first crossing of a width target I use the initial monotonicity proof, then certify continuous time panels if needed. On each panel, an admissible difference of two cosine expectations has $|F''|\le16$ from the exact second gap moment. I also bound this derivative by applying the principal-rule Hermite remainder to $y\cos(Bt\sqrt y)$ and using the gap between the two next-moment extrema. Linear interpolation with the smaller curvature bound certifies the entire panel. A checked primal pair above target supplies the right endpoint of each crossing bracket.

**Further constraints.** The Fourier transform of an average of autocorrelations lies in $[0,1]$ for all real times. The upper endpoint follows already from a unit positive measure. I impose nonnegativity at the target, at sampled fixed times, and at its half and double in the sampled test. Jensen gives $P_{\rm ret}(t)\ge |\widehat N(t)|^2$ for the averaged DOS $N$. I use the distance from zero to a certified interval for $\widehat N$ and can impose the analogous floor at auxiliary times. This is a finite outer relaxation of the all-time restrictions.

For the zero-gap atom, the upper bound is the Christoffel minimum $\min_{p(0)=1}\int(1-y)p(y)^2\,d\mu_y$ with $\deg p\le\lfloor n/2\rfloor$ at the odd order used here. Every integrand is nonnegative and equals one at the atom, and the Lobatto rule attains the bound. The lower bound from these moments is zero, witnessed by the Gaussian rule. M11 gives an escape floor, hence an atom **upper** bound, at the benchmark disorder values. Its quantitative localization ceiling gives no positive atom lower bound on this grid. A pure point local spectral measure gives a strictly positive atom qualitatively. The atom determines the dephased or Cesàro value by the spectral theorem. A hypothesis about an exact atom can be tested by subtracting it from the zeroth moment. The residual still uses the continuous support including zero for an outer bound. [M11 localization and spectral bounds](../../methods/M11_rigorous_bounds/REPORT.md)

The Wegner bound $dN/dE\le 1/W$ applies to the DOS and yields $d\operatorname{Law}(|E|/a)/dx\le 2a/W$. I include it via an LP dual that bounds the residual integral by the cap times the integral of its positive part. Arb upper chords with a second derivative allowance enclose that integral. For a counterexample to a gap density bound from marginal spectral averaging, take $\nu_U=(\delta_U+\delta_{U+c})/2$ with $U+c/2$ uniform on $[-W/2,W/2]$. Taking $c=4$ even matches the sample spectral variance and fits the spectral support. The averaged DOS obeys the cap, while the averaged gap law has atoms at $0,\pm c$. This counterexample addresses the implication from spectral averaging alone. An Anderson-specific two-energy result would be needed to control the off-diagonal gap measure. An integrable off-diagonal density would give convergence to the dephased value by the Riemann–Lebesgue lemma. A rate would require further information.

**Box SDP.** Let $Jf$ denote the random vector $f(X)\delta_0$, an isometry from $L^2(N)$ into the averaged Hilbert space, and $K=J^*Q_RJ$. For $f(x)=e^{-iatx}$ the continuous operator SDP minimizes or maximizes $\langle f,Kf\rangle$ subject to $0\preceq K\preceq I$ and $\langle x^j,Kx^k\rangle=G_{jk}$. On an energy grid, the formal analogue is $0\preceq M\preceq\operatorname{diag}(d)$ with DOS weights $d$ and $V^*MV=G$ for the monomial matrix $V$. I use an analytic continuous relaxation on the two-vector span of $p,f$ for several polynomials $p$. With $A=\|p\|^2$, $q=\langle p,Kp\rangle$, $u=\langle f,Kf\rangle$, and $\|f-p\|\le e$, the PSD constraints for both $K$ and $I-K$ imply
$$
\sqrt{qu}+\sqrt{(A-q)(1-u)}\;\ge\;(1+A-e^2)/2.
$$
This is the solution condition for the two compressed PSD blocks with unknown cross terms. I solve this condition for $u$ with ball arithmetic and intersect the resulting intervals. I compute $e$ from an absolute Bessel tail for Chebyshev propagation, or from the divided-difference interpolation remainder at the zeros of a monic DOS orthogonal polynomial. The latter uses its averaged squared norm, enclosed by the principal next-moment bound when needed. This calculation relaxes the full SDP.

All exterior endpoints in results.csv are outward decimals. Display tables shorten those endpoints. Reference sampling error and wall-clock measurements are diagnostics.

## 4. Results
"""]
checks = D["validation"]
bessel_checks = [r for r in checks if r["type"] == "free Bessel"]
degree = min(r["total_degree"] for r in checks if "M04" in r["type"])
order = max(int(k) for k in D["cost"]["1"]["layers"])
body.append(
    f"The independent free-lattice Bessel result lies inside all {len(bessel_checks)} "
    f"tested intervals for the return and box variants. At each disorder strength, the exact "
    f"mixed Gram reproduces the separate M04 escape coefficients through total order {degree}. "
    f"The free DOS moments also match the closed-walk count through order {2*order}. "
    "Monte Carlo comparisons below give the production mean and one standard error. "
    "[Production reference](../../reference/reference.csv) · [Validation and per-cell diagnostics](diagnostics.json)\n"
)

body.append("### Return probability at finite time\n")
body.append("The intervals below are for escape. The raw scalar moment interval can extend past the physical range.\n")
show_table(["W", "t", "Raw moments", "With Fourier and Jensen", "Reference mean ± SE"],
           [(w, f(t), pair(grid(w,t)["raw"]), pair(grid(w,t)["jensen"]), ref(w,0,t))
            for w in WS for t in (1, 2, 4)], body)
lp_rows = [grid(w,t) for w in WS for t in TS if grid(w,t)["raw_kind"] == "LP dual"]
checked_lp = [r for r in lp_rows if r["valid_witnesses"]]
worst_slack = max((grid(w,t)["outer_slack"], w, t) for w in WS for t in TS
                  if grid(w,t)["raw_kind"] == "LP dual" and grid(w,t)["valid_witnesses"])
late_width = min(width(grid(w,t)["jensen"]) for w in WS for t in TS if t >= 8)
extrema = sum(grid(w,t)["raw_kind"] == "exact extrema" for w in WS for t in TS)
body.append(
    f"Atomic witnesses checked for {len(checked_lp)} of {len(lp_rows)} LP cells. In those cells the "
    f"outer-to-witness endpoint gap was at most {f(worst_slack[0],3)}, at "
    f"$W={worst_slack[1]},t={f(worst_slack[2])}$. The exact level-set test returned both "
    f"extrema in {extrema} more cells. The narrowest combined interval on the grid from $t=8$ "
    f"onward has width {f(late_width)}. [Certified endpoint table](results.csv)\n"
)

body.append("### First crossing of an absolute width target\n")
body.append("These brackets use the sharp moment-only problem before physical clipping. M04 columns show its published analytic lower endpoints at the matching target.\n")
tols = (1e-6, 1e-3, 1e-2)
top = max(NSET)
prefix = f"taylor_N{2*top}"
cheb = f"moment_chebyshev_N{2*top}"
# The one-sided cosine Taylor remainder in M04, without its other
# remainder estimates, at the additional tolerance not in M04's table.
plain_taylor_1e2 = {
    w: (0.01*factorial(2*top+2)/
        float(gap_moments(w,top)[-1]*(8+w)**(2*top+2)))**(1/(2*top+2))
    for w in WS
}
show_table(["W", "Width 1e-6", "Width 1e-3", "Width 1e-2", "M04 Taylor 1e-6 / 1e-3",
            "M04 Chebyshev 1e-6 / 1e-3", "Plain cosine Taylor 1e-2"],
           [(w, *(bracket(w,top,e) for e in tols),
             " / ".join(f"{m04_windows[prefix,w,0,s]:.4f}" for s in ("1/1000000","1/1000")),
             " / ".join(f"{m04_windows[cheb,w,0,s]:.4f}" for s in ("1/1000000","1/1000")),
             f"{plain_taylor_1e2[w]:.4f}") for w in WS], body)
ratios = [window(w,top,e)[0]/m04_windows[variant,w,0,s]
          for variant in (prefix,cheb) for w in WS
          for e,s in ((1e-6,"1/1000000"), (1e-3,"1/1000"))]
body.append(
    f"The certified prefix extends {min(ratios[:10]):.2f}–{max(ratios[:10]):.2f} times as far "
    f"as the plain Taylor window and {min(ratios[10:]):.2f}–{max(ratios[10:]):.2f} times as far "
    "as M04's moment-Chebyshev window at these targets. The last column uses the "
    "one-sided cosine Taylor remainder based on the last known gap moment. "
    "[First crossing brackets for every tested moment order](windows.csv)\n"
)

body.append("### What additional constraints buy\n")
show_table(["W", "t", "Positive gap measure", "Physical clipping", "Auxiliary Fourier", "Jensen",
            "Jensen + target Wegner DOS cap"],
           [(w, t, *(f(width(grid(w,t)[key])) for key in
                      ("raw","physical","fourier","jensen","density_jensen")))
            for w in (1,4,16) for t in (2,4,8)], body)
max_fourier = max((width(grid(w,t)["physical"])-width(grid(w,t)["fourier"]),w,t)
                  for w in WS for t in TS)
max_jensen = max((width(grid(w,t)["fourier"])-width(grid(w,t)["jensen"]),w,t)
                 for w in WS for t in TS)
max_density = max((width(grid(w,t)["jensen"])-width(grid(w,t)["density_jensen"]),w,t)
                 for w in WS for t in D["parameters"]["density_times"])
body.append(
    f"Widths are shown. The largest extra reduction beyond target clipping from the tested Fourier "
    f"frequencies is {f(max_fourier[0])} at $W={max_fourier[1]},t={f(max_fourier[2])}$. "
    f"The largest reduction from adding Jensen is {f(max_jensen[0])} at "
    f"$W={max_jensen[1]},t={f(max_jensen[2])}$. "
)
if max_density[0] > 0:
    body[-1] += (f"The density cap further reduces the gap interval by at most {f(max_density[0])} "
                 f"at $W={max_density[1]},t={f(max_density[2])}$.")
else:
    body[-1] += "The DOS cap yields no further tightening of the escape interval in the tested cells."
body[-1] += "\n"

dos_gain, dw, dt = max((width(grid(w,t)["dos_amplitude"])-width(grid(w,t)["density_dos_amplitude"]),w,t)
                       for w in WS for t in D["parameters"]["density_times"])
body.append(
    f"The largest DOS interval reduction from the density cap is {f(dos_gain)} at "
    f"$W={dw},t={f(dt)}$, where the amplitude enclosure changes from "
    f"{pair(grid(dw,dt)['dos_amplitude'])} to {pair(grid(dw,dt)['density_dos_amplitude'])}. "
    "A DOS enclosure containing zero supplies a zero Jensen floor.\n"
)

body.append(
    "The atom table compares the rigorous dephased escape floor with M11 and shows an explicit "
    f"conditional experiment using {int(100*D['parameters']['hypothetical_atom_factor'])}% of the "
    "sharp maximum as an exactly known atom. The conditional columns describe that hypothetical "
    "model.\n"
)
show_table(["W", "Max zero-gap atom", "Dephased escape floor", "M11 floor",
            "Hypothetical atom", "Conditional escape at t=4", "Conditional late ceiling"],
           [(w, f(d["max"]), f(d["dephased_escape_floor"]), f(d["M11_escape_floor"]),
             f(d["hypothetical_exact_atom"]), pair(d["conditional_finite"]["4"]),
             f(d["conditional_late_escape_ceiling"]))
            for w in WS for d in [D["atoms"][str(w)]]], body)

body.append("### Mixed-moment SDP at R = 3\n")
show_table(["W", "t", "SDP interval", "Width", "Locality-only ceiling", "Reference mean ± SE"],
           [(w, f(t), pair(grid(w,t)["box"]), f(width(grid(w,t)["box"])),
             f(grid(w,t)["box_locality_only"]), ref(w,3,t))
            for w in (1,4,16) for t in (.5,1,2,4,8)], body)
reference_comparisons = {}
for r, name in ((0,"jensen"),(3,"box")):
    overlap, available = 0, 0
    for w in WS:
        for t in TS:
            sample = mc.get((w,r,t))
            if sample is None:
                continue
            available += 1
            interval = grid(w,t)[name]
            if interval[1] >= float(sample["lo"]) and interval[0] <= float(sample["hi"]):
                overlap += 1
    reference_comparisons[r] = f"{overlap}/{available}"
body.append(
    f"The production confidence intervals overlap the certificates in "
    f"{reference_comparisons[0]} available return cells and "
    f"{reference_comparisons[3]} available box cells. "
    "Short-time relative accuracy is governed by the escaped mass and the state error after projection. "
    "As the state remainder grows, the two PSD blocks allow the full range of probabilities.\n"
)

m09 = read(BENCH / "methods/M09_augmented_pc/results.csv")
m09_widths = {
    r: min(float(row["hi"])-float(row["lo"]) for row in m09
           if row["dist"] == "uniform" and row["W"] == "1" and row["R"] == str(r)
           and float(row["t"]) == 2 and row["bound_type"] == "rigorous")
    for r in (0, 3)
}
m04_cell = next(row for row in read(M04 / "results.csv")
                if row["variant"] == cheb and row["W"] == "1" and row["R"] == "0"
                and float(row["t"]) == 1)
m04_cell_width = float(m04_cell["hi"])-float(m04_cell["lo"])
body.append(
    f"At $W=1,t=2$, M09's smallest certified width in its results table is "
    f"{f(m09_widths[0],4)} for return and {f(m09_widths[3],4)} for the box. "
    f"M17 gives {f(width(grid(1,2)['jensen']),4)} and {f(width(grid(1,2)['box']),4)} respectively. "
    f"At $W=1,t=1$ the sharp return width is {f(width(grid(1,1)['raw']),4)}, compared with "
    f"{f(m04_cell_width,4)} for M04's moment-Chebyshev enclosure. "
    "[M09 results](../../methods/M09_augmented_pc/results.csv) · "
    "[M04 results](../../methods/M04_time_series/results.csv)\n"
)

body.append("## 5. Complexity\n")
body.append("The continuous-support LP uses $n+1$ equality rows with added Fourier rows when specified. "
            "Its numerical grid grows linearly with the largest sampled time-bandwidth product. "
            "At short times the exact support polynomial or principal rule removes dependence on grid "
            "spacing for the certificate. For the trigonometric dual the adaptive verification cost "
            "also depends on residual curvature and required tightness. The two principal rules use "
            "dense polynomial and weight solves of size proportional to $n$.\n")
pm_times = [r["raw_s"] for w in WS for t in TS for r in [grid(w,t)] if r["raw_kind"] == "principal"]
lp_times = [r["raw_s"] for r in lp_rows]
box_times = [grid(w,t)["box_s"] for w in WS for t in TS]
show_table(["Evaluation", "Median wall seconds", "Max wall seconds"],
           [(label, f(float(np.median(times)),3), f(max(times),3)) for label,times in
            (("Principal pair",pm_times),("Scalar LP with verification",lp_times),
             ("Mixed-moment PSD evaluation",box_times))], body)
body.append(
    f"The per-cell timings exclude shared moment and DOS setup. The full Python grid sweep, including "
    f"independent validation, conditional atoms, and the density-cap LPs, took "
    f"{D['grid_elapsed_s']:.1f} wall seconds. [Reproduction script](run.sh)\n"
)
show_table(["Mixed degree", "Orbit states in layer", "Cumulative single-thread wall seconds, W=4"],
           [(k, f"{D['cost']['4']['layers'][str(k)][0]:,}",
             f(D["cost"]["4"]["layers"][str(k)][1],4)) for k in range(order-3, order+1)], body)
body.append(
    "Each power extends the reachable Legendre and coordinate graph by one edge. The implementation "
    "stores the successive layers and accumulates the same-state products in integer buckets by their "
    "known norm denominators. With $S_k$ states at layer $k$, the Gram work is roughly "
    r"$\sum_k kS_k$ hash lookups and products of integers whose bit lengths grow with the order. The "
    "physical radius changes the bin for each state at negligible marginal cost. Growing order "
    "to attain fixed error at larger $at$ eventually drives exponential state growth.\n"
)

body.append("The table below gives the measured width-$10^{-3}$ windows as moments are added. "
            "The slope comes from an unweighted linear fit using the last four tested orders.\n")
window_rows = []
fits = {}
for w in WS:
    by_order = [midpoint(window(w,n,1e-3)) for n in NSET]
    slope, intercept = np.polyfit(NSET[1:], by_order[1:], 1)
    fits[w] = slope, intercept
    window_rows.append((w, *(f"{v:.4f}" for v in by_order), f"{slope:.4f}", f"{(8+w)*slope:.3f}"))
show_table(["W", *(f"n={n}" for n in NSET), "Time gain per moment", "Bandwidth × gain"], window_rows, body)

counts = [r for r in read(M04 / "walk_times.csv") if r["box_family"] == "0"]
last = max(counts, key=lambda x:int(x["h"]))
h0, wall0 = int(last["h"]), float(last["wall_s"])
ext = []
for n in range(top+1, top+4):
    h = 2*n-4
    wall = wall0*(comb(h,h//2)/comb(h0,h0//2))**2
    ext.append((n, 2*n, h, f(wall/3600,3)))
body.append(
    "The near-linear slopes apply to the measured orders and tolerances. The number of required "
    "moments grows with the time-bandwidth product. For fixed time the certified Chebyshev tail gives "
    r"a sufficient degree scaling $O(Bt+\log(1/\varepsilon))$, while narrow effective spectral "
    "weight can improve the constants. M04's path counts grow roughly as "
    r"$\binom{h}{h/2}^{2}$ at hop order $h$. Keeping its last measured throughput and its free and "
    "two-stay contractions gives the following cost for successive extra gap moments. The estimates "
    "exclude coefficient integration. [M04 enumeration timings](../../methods/M04_time_series/walk_times.csv)\n"
)
show_table(["n", "Total moment degree", "Highest enumerated hop order", "Estimated enumeration hours"], ext, body)

slope, intercept = fits[1]
n4 = ceil((4-intercept)/slope)
h4 = 2*n4-4
hours4 = wall0*(comb(h4,h4//2)/comb(h0,h0//2))**2/3600
body.append(
    f"At $W=1$, extending the fitted width-$10^{{-3}}$ frontier to $t=4$ would put the "
    f"moment count near $n={n4}$. The same path-enumeration extrapolation gives roughly "
    f"{f(hours4,2)} hours. Both extrapolations extend well beyond the measured orders. "
    "Compact support and the Chebyshev tail still make a certificate possible at any fixed "
    "finite time if sufficiently many moments can be obtained.\n"
)

body.append("## 6. Trustable regime\n")
moderate = [w for w in WS if width(grid(w,2)["jensen"]) <= 1e-3]
r3_mid = [(w,t) for w in WS for t in TS if t <= 4 and width(grid(w,t)["box"]) <= 1e-3]
r3_text = ", ".join(f"$W={w}$ through $t={f(max(t for z,t in r3_mid if w==z))}$"
                    for w in WS if any(z == w for z,t in r3_mid))
body.append(
    f"For the return calculation, the width-$10^{{-6}}$ guaranteed prefix reaches "
    f"$t={floor(window(1,top,1e-6)[0]*10**4)/10**4:.4f}$ at $W=1$ and "
    f"$t={floor(window(16,top,1e-6)[0]*10**4)/10**4:.4f}$ at $W=16$. "
    f"At the core grid time $t=2$, the interval meets width $10^{{-3}}$ for "
    f"$W={', '.join(map(str,moderate))}$. "
    f"For the box SDP, the core-grid width-$10^{{-3}}$ frontiers are {r3_text}. "
    "The zero-gap certificate remains valid for the dephased observable. It gives no rate of approach.\n"
)

body.append(r"""## 7. Strengths / weaknesses / failure modes

- Exact disorder averaging enters all moment data. The bounds have no sampling uncertainty or finite-volume cutoff.
- The principal representation attains both extrema in its sign window. The LP separates numerical optimization from the certificate and tests sharpness with exact-moment primal witnesses.
- The raw moment-only long-time failure is an information limit. In the worst case the alternating cosine extrema also force the degree of any uniformly accurate polynomial envelope to grow linearly in the time-bandwidth product. Both principal rules together have enough distinct nodes with positive weights to perturb the support while retaining the moments. At large (t), the sets where (cos(omega t)=+1) and (-1) are each dense to (O(1/t)) on the support. Move the nodes to either level set and adjust a full-rank Vandermonde block of weights continuously. There is a time beyond which both exact extremizers exist for the same truncated interior moment vector. This argument applies to the moment-and-support problem. The computations with auxiliary Fourier and Jensen inequalities test a finite relaxation of the full autocorrelation structure.
- An exact hypothetical atom would fix the dephased escape. For finite time, the residual can still oscillate, and its moment-only interval can reach the entire range allowed by the fixed atom. The Wegner marginal cap supplies no regularity or decay rate for that residual.
- The mixed matrix includes spatial information that the scalar measure discards. The PSD compression loses accuracy once polynomial state approximation degrades. Exact moment acquisition becomes the expensive step as the requested time increases.

## 8. Generalisation

The scalar scheme applies to averaged survival probabilities with a positive energy-gap measure and a known compact support. Other initial pure states change the required moments. For a general final projector, positivity belongs to the two-energy kernel rather than a scalar gap law, and the operator SDP still applies. Other finite-degree lattices alter the spectral norm and the growth of the exact graph. In interacting systems with finite volume and bounded local terms the formulas remain valid. Moment evaluation and the many-body bandwidth can become much larger, and infinite-volume versions need local spectral control appropriate to the observable.

## 9. Open ideas

- **Speculation.** An exact recursion for low-rank two-copy moments, with better treatment of the visited-site pattern, could increase the useful order at lower cost than direct path enumeration.
- **Speculation.** An SDP on several polynomial test vectors and the target phase could retain mixed-moment information discarded by the two-vector compression. Spectral regularity of off-diagonal gaps would complement it if an independent theorem supplied quantitative constants.
- **Speculation.** Feasible autocorrelation witnesses that match joint DOS and gap moments and saturate the late-time extrema would determine whether the finite-sample outer relaxation misses useful full-structure constraints.
""")
Path("REPORT.md").write_text("\n".join(body))
