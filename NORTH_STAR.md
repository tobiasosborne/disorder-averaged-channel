# North star

> **Decision of 2026-12-12: the north star is now the averaged channel in a magnetic field.** Set by the project's
> owner ("magnetic field: ... that is our new north star. Let us now make that our new focus. We are interested in
> the averaged channel, in 2d, now in the presence of a magnetic field"; the statement and the ladder below were
> proposed by the owner model and agreed by the owner the same day). The zero-field target of 2026-12-04 follows
> unchanged under its own heading; it is no longer the goal, and its ladder and rules are kept because the record
> refers to them.

## The magnetic north star

**Model.** `H = −J·A_φ + σ·diag(v)` on ℤ², `v_x` independent standard Gaussians, `A_φ` the nearest-neighbour hopping
matrix with flux `φ` through every plaquette (Peierls phases; in the Landau gauge `⟨x+e₁|A_φ|x⟩ = 1`,
`⟨x+e₂|A_φ|x⟩ = e^{iφx₁}`, and the adjoint entries), `α = φ/2π` flux quanta per plaquette. The object is the averaged
channel `Φ_t(ρ) = E[e^{−itH} ρ e^{itH}]`, as before. **Benchmark cell (fixed 2026-12-12): flux `α = 1/3`, disorder
`σ/J = 0.2`.** The value was recommended by the author of `theory/large_t/REPORT58.md` (its summary, item 4, and
section 11), is the one used in `REPORT59.md` and `REPORT60.md`, and was agreed by the owner the same day. It lies inside the range `0 < σ/J ≤ 0.206` in which the lower
bound on the escape of REPORT58 holds (refereed: `theory/large_t/REVIEW58.md`, statement A10), and inside its first
certified strip (`σ/J ≤ 0.201`, onset radius 55000). Up to which disorder non-localised energies survive is not
known (`theory/large_t/LIT6_magnetic.md`); the benchmark does not depend on that.

**Statement.**

> For the averaged channel at a fixed flux and weak Gaussian disorder: prove that the far tail of the plateau is a
> power law in the distance, with certified two-sided bounds on its exponent.

The expectation behind it (physics, not a result of this project): at isolated critical energies the localisation
length diverges with an exponent `ν`, a site launch contains all energies, so the averaged population beyond distance
`d` should fall like `d^{−1/ν}` and not exponentially, and the averaged second moment should grow like `t^{1−1/(2ν)}`.
The exponent would be the critical exponent of the quantum Hall transition read off the averaged channel; its value
is disputed in the numerical literature.

**The ladder.** A prover takes one rung at a time, in order.

| rung | task |
|---|---|
| 1 | Strong disorder with a flux: which results of the record hold with a field, and the flux dependence of the plateau, of the time law, of the confinement certificate and of the long-time channel; the handedness of the averaged state (currents) |
| 2 | A theorem that at weak disorder on the lattice the averaged channel is not exponentially confined (a lower bound on the averaged tails or moments) |
| 3 | The edge: on a half-plane, the averaged channel of a launch near the edge, its direction of flow and what is quantised |
| 4 | **North star**: the power law of the far tail of the plateau, with two-sided bounds on its exponent |

All rules of `CLAUDE.md` hold: Gaussian disorder only, explicit constants, no asymptotics from tiny systems, sampling
is never a certificate, every report is refereed by a different model (the referee is chosen by the owner).

---

# The zero-field north star of 2026-12-04 (history): the certified localisation plateau at intermediate disorder

Formulated on 2026-12-04 from the 29 benchmark calculations in `bench/` and the 681-entry literature database in
`litdb/`. Supporting numbers: `bench/FRONTIER.md` (per-cell frontier), `bench/METHODS_TABLE.md` (per-method verdicts),
`bench/methods/M22_infinite_time/REPORT.md`, `M23_fv_localisation`, `M24_stationary_bounds`, `M26_sampling2`.

> **Decision of 2026-12-04 (phase 2).** From here on the project uses **Gaussian disorder only**: H = −A + σ diag(g),
> g iid standard normal. The target below is to be read at equal variance, σ = W/√12: **σ = 2.309, R = 10**
> (stretch: σ = 1.155, R = 10 and 40). All numbers quoted in this file are for uniform disorder and serve as a guide
> until Gaussian reference data exist; the variance-matched grid is a working default.

## 1. The statement

> **For the 2D Anderson model with uniform disorder of width W = 8, particle started on the centre site, box
> half-width R = 10: produce the whole curve t ↦ P_esc(t) for all t in [0, ∞], including the infinite-time value,
> with a guaranteed error of at most 0.01 uniformly in time.**

"Guaranteed" means a two-sided interval with a proof behind it: deterministic, or computer-assisted with an explicitly
bounded failure probability of at most 10⁻³ that covers the infinite-volume and infinite-time limits, not only a
finite box at a finite time.

Stretch version: the same at W = 4 with R = 10 and R = 40.

## 2. Why this regime

It is the one place where all three families of existing tools fail at once, and where success cannot be imitated by
spending more compute.

| requirement | best that exists today | source |
|---|---|---|
| Deterministic two-sided interval at W = 8, R = 10 | Non-trivial only through t = 4 (width 0.044, a Lieb–Robinson ceiling in a cell where the answer is ≈ 0). [0, 1] for every t ≥ 8 | `FRONTIER.md` |
| Any sampling-free value within 0.01, t ≥ 32 | None of the 7–8 sampling-free methods that produce a number there. At t = 64 the truth is 0.133; coherent potential + ladder gives 0.53, the 16-site cluster medium 0.34, the stochastic-integral series with two corrections ≈ 0 | M06, M21, M29 |
| Value at t = ∞ | 0.305 ± 0.060 from 113 × 113 diagonalisation, graded "plausible" by its own worker: the infinite-volume limit is not controlled, and four tail-law fits to the same data give plateaux from 0.28 to 0.42. Self-consistent theory gives 0.08–0.40 depending on calibration | M22, M12 |
| Proof that the value at t = ∞ is below 1 | No quantitative one (a qualitative one is claimed, unverified: see the note of 2026-12-04 below). Explicit-constant localisation bounds give an escape ceiling below 0.5 only for W ≥ 58. The finite-volume localisation criterion is above 1 by five orders of magnitude at W = 8 and uncertified at W = 16. Stationary convex relaxations admit complete escape at every order | M11, M23, M24 |
| Approach to the plateau | P_esc = 0.025, 0.071, 0.133, 0.248, 0.314 at t = 16, 32, 64, 256, 1024 (sampled). Forecasts fitted on t ≤ 64 miss t = 256 by 0.12; the decay law is unresolved | M01, M22 |

Four reasons this is unambiguous rather than merely hard:

1. **Sampling cannot get there by scaling up.** Sampling already delivers every finite time on our grid with a
   probabilistic certificate, and reaches t ≈ 10³ cheaply (t = 10⁴ at W = 16: [0.101, 0.169] certified, M26). So a finite-time number, however accurate, proves nothing
   new. A bound that is uniform in t and includes t = ∞ is different in kind: more samples at a finite time and in a
   finite box cannot certify the exchange of the infinite-volume and infinite-time limits (M26 states this limit of
   its own method explicitly; M22 could only grade its plateau "plausible").
2. **It is a theorem that does not exist.** A certified interval with upper end below 1 at t = ∞ is a proof of
   dynamical localisation for the 2D Anderson model at W = 8, with an explicit constant. The best explicit-constant
   results need disorder roughly seven times stronger. Dynamical localisation at weak and intermediate disorder in two
   dimensions is open; for spectral localisation see the note below. Nobody can argue that a known method "would have
   done it".

   *Note added 2026-12-04.* An OpenAI manuscript of 23 September 2026 claims almost-sure pure-point spectrum for
   exactly this model (square lattice, uniform site law) at every disorder strength. It is an unverified,
   machine-produced preprint, and it states that it asserts neither exponential eigenfunction decay, nor a bound
   uniform in energy, nor dynamical localisation. If correct it implies P_esc(∞; W, R) < 1 and
   sup_t P_esc(t; W, R) → 0 as R → ∞ for every W, with no rate and no constant. The north star asks for a number
   with a certificate and is unaffected. Details and status: `theory/REGISTER.md` §9.
3. **No limit helps.** The localisation length at W = 8 is 7–10 sites, the same as the box. The answer (≈ 0.31) is far
   from both 0 and 1, so it is not delivered by the diffusive theories (which give ≈ 1 eventually), nor by
   strong-disorder expansions (the resonant block containing the origin exceeds any size cap in 66% of samples, M25).
   The approach to the plateau is controlled by rare resonances at all scales.
4. **It can be checked.** The finite-time part of any claimed curve can be compared against sampled references at
   30 times up to t = 1024 at a cost of about one CPU-hour per cell, and the plateau against large-box diagonalisation.
   A wrong claim is falsifiable today; a right one with a certificate is verifiable without trusting the claimant.

## 3. The ladder

Each rung is already beyond every method we ran. A method should climb in order; failing a lower rung disqualifies a
claim at a higher one.

| rung | task | acceptance | today |
|---|---|---|---|
| 0 | Reproduce the certified frontier | Deterministic width ≤ 10⁻³ at t = 1 for W ≤ 4 and at t = 0.5 for W = 8, 16 | Done by M09, M17, M18, M20 |
| 1 | Break the time wall with a certificate | Deterministic two-sided interval of width ≤ 0.02 at **W = 4, R = 3, t = 8** (reference 0.7256 ± 0.003) and at **W = 8, R = 3, t = 16** (0.4595 ± 0.012) | Narrowest deterministic width at W = 4, R = 3: 0.04 at t = 2, 0.99 at t = 4, vacuous from t = 8 |
| 2 | First explicit bound at kinetic times | Deterministic width ≤ 0.02 at **W = 1, R = 10, t = 16 and t = 64** (0.871, 0.969); the mean free time is ≈ 12 | Vacuous from t = 8. Kinetic theory is accurate here (error 0.001–0.003) but has no bound |
| 3 | Sampling-free localisation dynamics | Within 0.01 of the reference, with the method's own error estimate honest (truth inside it), in **all 8 hard cells**: W = 8, R ∈ {3, 10}, t ∈ {32, 64} and W = 16, R = 3, t ∈ {32, 64, 128, 256} — plus the blind cells of §4 | 0 of the 18 sampling-free methods in any of the 8 cells (7–8 of them produce a number there at all) |
| 4 | An all-time upper bound that is not trivial | Proof that P_esc(t; W = 16, R = 3) ≤ 0.25 for all t (sampled plateau 0.139 ± 0.027) | Non-trivial all-time ceilings need W ≥ 67 at R = 3. A certified finite-volume criterion at W = 16 would first bite at R ≈ 790 |
| 5 | **North star** | §1: W = 8, R = 10, all t in [0, ∞], certified to 0.01 | See §2 |
| 6 | Stretch | The same at W = 4, R = 10 and R = 40 | Unknown even numerically: P_esc(t = 1024) = 0.905 and still rising, a 73 × 73 box gives 0.82, the scaling estimate has an indicator that spans [0, 1], and estimates of the localisation length range from 43 sites to 3 × 10⁶ depending on the prescription |

An alternative way to be unambiguous at finite time, for methods that cannot reach t = ∞: **five certified digits at
t = 64 in a hard cell** (for example W = 8, R = 3). Sampling to 10⁻⁵ needs 10⁹–10¹⁰ realisations at about 1.6 CPU-seconds each, tens to hundreds of CPU-years,
and every other method is at 10⁻¹ there.

## 4. Rules that keep the test honest

- **Blind cells.** Before any hold-out reference is computed, the method predicts W ∈ {6, 10, 12}, R ∈ {5, 20},
  t ∈ {32, 128, 512}, and the same with Gaussian disorder of equal variance at W = 8. These references do not exist
  yet; they cost of order one to a few CPU-hours each with the M26 sampler and should be produced by someone other than the
  claimant, after the predictions are frozen.
- **No fitted parameters from the answer.** Calibration against sampled long-time data (as in the self-consistent
  theory and all extrapolation methods of M19 and M22) counts as sampling plus a fit, not as a method.
- **One setting.** A single variant, fixed in advance, across all cells. Our own scoring shows how much hindsight
  flatters: picking the best variant per cell after the fact puts some failed methods (M19, M29) within 0.01 in hard cells.
- **Error estimate required.** A number without an interval does not count at any rung. On rungs 1, 2, 4, 5 the
  interval must be proved; on rung 3 it must contain the truth in every cell.
- **Cost reported.** For rung 3 the method should also beat sampling at equal accuracy (about 17 CPU-hours for a
  certified 0.01 half-width at W = 16, R = 3, t = 64 with plain intervals; several times less with betting intervals).

## 5. What would not count

- Any finite-time, finite-accuracy number obtained by sampling disorder, however large the computation.
- A t = ∞ value from finite boxes without a bound on the infinite-volume error (this is where M02, M14, M22, M25 stop).
- Agreement at weak disorder (W ≤ 2) or short times (t ≤ 2): at least nine methods already manage each.
- Agreement for the return probability alone (R = 0): the answer is within 0.07 of a constant from t = 1 onward and
  several closures match it by accident.
- A bound for W ≥ 58, where the fractional-moment method already works.

## 6. Caveats on our own evidence

- The disorder law matters for the analytic routes now on file: the north star is stated for uniform disorder, while
  the exact channel formulas of `theory/REGISTER.md` are for Gaussian disorder (equal variance: σ = 2.31 at W = 8).
  Which law the certified target should use is an open decision (register lead L2).

- The reference intervals at long times are wide (half-width 0.026–0.08 at t = 64 for W ≥ 8, up to 0.11 at t = 256).
  They are tight enough to show that every sampling-free method fails by 0.05–0.4, and M22's independent runs agree
  with them within 0.015, but rung 3 needs them tightened to ≤ 0.003 first (a few CPU-hours per cell).
- "No method reaches the hard cells" is a statement about the 29 method families we implemented with modest compute
  (one niced core each). Three low-rank-type variants were only partly tried and fourteen low-priority ideas were not
  run; none is expected to change the picture (see `litdb/COVERAGE.md`).
- The literature sweep has measured paper-level recall of 54–74%; method-level coverage is better (a 1,496-candidate
  citation harvest added 7 methods), but a published method that solves this regime could in principle have been
  missed. We found no escape-probability benchmark of this kind anywhere in the literature.
