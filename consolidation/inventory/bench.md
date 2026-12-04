# Phase 1 digest: literature database, benchmark, north star

Sources read in full: README.md, NORTH_STAR.md, bench/SPEC.md, bench/METHODS_TABLE.md, bench/EVAL.md, bench/FRONTIER.md, bench/METHODS_TRIED.md; litdb/COVERAGE.md (lines 1-119, whole file) and litdb/INDEX.md (lines 1-80). Also consulted only to pin down facts the files leave open: litdb/SCHEMA.md, bench/reference/reference.csv, bench/methods/M01*/REPORT.md, litdb/*.jsonl line counts. Nothing from memory or the web. Section references are to the file named.

## 1. Benchmark definition (bench/SPEC.md unless stated)

**Model (SPEC §1, "fixed conventions — do not change").** On l^2(Z^2):
H = - sum_{<x,y>} ( |x><y| + |y><x| ) + sum_x v_x |x><x|. Nearest-neighbour hopping amplitude 1, sign as shown, kinetic band [-4,4] ("k=0 at the bottom"), hbar = 1, ||H|| <= 4 + W/2. (METHODS_TABLE: "The band has width 8 + W".)

**Disorder.**
- Primary: v_x iid **uniform on [-W/2, W/2]**, variance W^2/12.
- Secondary distributions "ONLY if your method needs/prefers them; always say which one you used and keep variance W^2/12": gaussian N(0, W^2/12); cauchy (Lloyd) with half-width W/2; bernoulli +-W/(2 sqrt 3).
- EVAL.md and FRONTIER.md: "uniform disorder" throughout.

**Relation W to sigma, and the origin of 2.309.** Benchmark W is the full width of the uniform law. Its standard deviation is W/sqrt(12) (SPEC: variance W^2/12), so a Gaussian of equal variance has sigma = W/sqrt(12) = 0.2887 W. NORTH_STAR.md, banner "Decision of 2026-12-04 (phase 2)": "The target below is to be read at equal variance, σ = W/√12: **σ = 2.309, R = 10** (stretch: σ = 1.155, R = 10 and 40)". The stretch value is W = 4 (4/sqrt12 = 1.155), the 2.309 value is W = 8 (8/sqrt12 = 2.3094). NORTH_STAR §6 repeats it: "equal variance: σ = 2.31 at W = 8". The only other place the string "2.309" occurs in the project's markdown is consolidation/INVENTORY_BRIEF.md ("Benchmark cell: sigma = 2.309 J, R = 10"), which is a later-phase document. The conversion is variance matching with hopping J = 1, not equal width, and the Gaussian law has different tails from the uniform one, so Gaussian reference data do not yet exist (NORTH_STAR banner: "until Gaussian reference data exist; the variance-matched grid is a working default").

**Box.** Lambda_R = { x in Z^2 : |x|_inf <= R }, side 2R+1, |Lambda_R| = (2R+1)^2.

**Initial states.** A (primary): rho0 = |0><0| (centre site). B (optional): maximally mixed on the box. C (optional): psi0(x) ∝ cos(pi x1/(2R+2)) cos(pi x2/(2R+2)). All scoring in EVAL/FRONTIER uses init A only.

**Observable.** P_esc(t; W, R) = 1 - E[ sum_{x in Lambda_R} <x| e^{-itH} rho0 e^{itH} |x> ], the disorder-averaged probability to be outside the box at time t. R = 0 is 1 minus the averaged return probability. Time is in units of the inverse hopping (METHODS_TABLE conventions).

**Exact facts quoted in SPEC.** W = 0: <x|e^{-itH}|0> = i^{x1+x2} J_{x1}(2t) J_{x2}(2t), so P_in(A) = [sum_{|j|<=R} J_j(2t)^2]^2. t -> inf: P_in(inf) = E sum_E |<psi_E|psi0>|^2 sum_{x in box}|psi_E(x)|^2 (assumes a.s. pure point non-degenerate spectrum; "In 2D all states are believed localised for any W > 0"). Polynomials of H are strictly local, so Chebyshev propagation has no finite-volume error if the domain is big enough.

**Grid (SPEC §2).** W in {1, 2, 4, 8, 16}; R in {0, 3, 10}; init A; core t in {0.25, 0.5, 1, 2, 4, 8, 16, 32, 64}; extended {128, 256, inf}. METHODS_TABLE: "t = 128, 256 and t = ∞ in selected cells". Regime labels (EVAL): weak W = 1, 2; mid W = 4; strong W = 8, 16; W->0: W < 1; W->inf: W > 16; short t <= 1, mid 1 < t <= 16, long t >= 32. Accuracy counted only in non-trivial cells (0.01 < P_ref < 0.99); "accurate" = within 0.01 of reference.

**Reference data and error bars.**
- SPEC §3: `bench/reference/reference_v0.csv`: quick Monte Carlo, init A, N = 200 samples, core times, "statistical error ~ 1e-2". `reference.csv`: higher-quality, "being produced by the M01 worker".
- M01 as produced (METHODS_TABLE row M01): exact-locality Chebyshev propagation per disorder sample, "propagation error ≤ 5e-7 by a locality + Chebyshev tail bound, then Hoeffding / empirical-Bernstein 99.9% intervals". Half-widths 0.001-0.006 for t <= 16, 0.01-0.08 at t = 64, 0.04-0.13 at t = 128-256. Cost 3.3 CPU-h for "the 144-cell reference". No t = infinity.
- Checked directly in `bench/reference/reference.csv`: 144 rows, all `uniform`, init A, W in {1,2,4,8,16}, R in {0,3,10}, t in {0.25 ... 256}; `n_samples` from 256 to 32768 per row; `bound_type` = rigorous-probabilistic with delta = 0.001 per number (half per inequality). M01 REPORT §4 lists N = 1,024 (512 or 256 at W = 16 or t >= 128) for R = 10 at t = 64+.
- Reference intervals are wide at long times: README "Known limitations": "half-width 0.03–0.11 at W ≥ 8, t ≥ 64; enough to separate success from failure here, not enough to score a future method at the 0.01 level without tightening". NORTH_STAR §6: "rung 3 needs them tightened to ≤ 0.003 first (a few CPU-hours per cell)".
- Infinite-time numbers come from M22 (113 x 113 diagonalisation), graded "plausible" by its own worker, not from the reference file.

**Compute rules and deliverables (SPEC §4-6).** One single-threaded niced process, <= 2 GB, <= 10 min per run, ~1 CPU-hour per worker "unless your brief says otherwise". Each worker delivers code, `results.csv` (header `method,variant,dist,W,R,init,t,P_esc,lo,hi,bound_type,wall_s,notes`; bound_type in {rigorous, rigorous-probabilistic, a-posteriori-estimate, heuristic, none}) and a nine-section `REPORT.md`. SPEC §0: "The goal is NOT the best possible number. The goal is an honest, quantitative characterisation of what each method can and cannot do."

## 2. The north star (NORTH_STAR.md)

**Statement (§1).**
> "**For the 2D Anderson model with uniform disorder of width W = 8, particle started on the centre site, box half-width R = 10: produce the whole curve t ↦ P_esc(t) for all t in [0, ∞], including the infinite-time value, with a guaranteed error of at most 0.01 uniformly in time.**"

"Guaranteed" means "a two-sided interval with a proof behind it: deterministic, or computer-assisted with an explicitly bounded failure probability of at most 10⁻³ that covers the infinite-volume and infinite-time limits, not only a finite box at a finite time." Stretch: "the same at W = 4 with R = 10 and R = 40". Phase-2 banner overrides the law: Gaussian only, H = −A + σ diag(g), target read as "σ = 2.309, R = 10 (stretch: σ = 1.155, R = 10 and 40)"; "All numbers quoted in this file are for uniform disorder and serve as a guide".

**Why this regime (§2).** "the one place where all three families of existing tools fail at once". Table of today's best: deterministic interval W = 8, R = 10 non-trivial only through t = 4 (width 0.044), [0, 1] for t >= 8; no sampling-free value within 0.01 for t >= 32 (at t = 64 truth 0.133, CPA+ladder 0.53, 16-site cluster 0.34, stochastic-integral series ≈ 0); t = inf value 0.305 ± 0.060 (113 x 113), four tail-law fits give plateaux 0.28-0.42; no quantitative proof that P_esc(inf) < 1 (explicit-constant bounds need W >= 58; finite-volume criterion above 1 by five orders of magnitude at W = 8); P_esc = 0.025, 0.071, 0.133, 0.248, 0.314 at t = 16, 32, 64, 256, 1024. Four reasons it is "unambiguous rather than merely hard": (1) sampling cannot get there by scaling up (cannot certify the exchange of infinite-volume and infinite-time limits); (2) "It is a theorem that does not exist" (a certified interval with upper end below 1 at t = inf "is a proof of dynamical localisation for the 2D Anderson model at W = 8, with an explicit constant"); (3) "No limit helps" (localisation length at W = 8 is 7-10 sites, same as the box; answer ≈ 0.31); (4) "It can be checked" (finite-time part against sampled references at 30 times up to t = 1024, plateau against large-box diagonalisation). Note of 2026-12-04: an OpenAI manuscript of 23 September 2026 claims a.s. pure-point spectrum at every W; "unverified, machine-produced"; states it asserts neither exponential eigenfunction decay, nor a bound uniform in energy, nor dynamical localisation; "The north star asks for a number with a certificate and is unaffected."

**Ladder (§3).** "Each rung is already beyond every method we ran. A method should climb in order; failing a lower rung disqualifies a claim at a higher one."

| rung | task and acceptance | today |
|---|---|---|
| 0 | Reproduce the certified frontier: deterministic width <= 1e-3 at t = 1 for W <= 4 and at t = 0.5 for W = 8, 16 | Done by M09, M17, M18, M20 |
| 1 | Break the time wall: deterministic two-sided width <= 0.02 at W = 4, R = 3, t = 8 (reference 0.7256 ± 0.003) and W = 8, R = 3, t = 16 (0.4595 ± 0.012) | Narrowest det. width at W = 4, R = 3: 0.04 at t = 2, 0.99 at t = 4, vacuous from t = 8 |
| 2 | First explicit bound at kinetic times: det. width <= 0.02 at W = 1, R = 10, t = 16 and 64 (0.871, 0.969); mean free time ≈ 12 | Vacuous from t = 8; kinetic theory accurate (error 0.001-0.003) but no bound |
| 3 | Sampling-free localisation dynamics: within 0.01 of the reference with honest error estimate (truth inside it) in all 8 hard cells: W = 8, R in {3, 10}, t in {32, 64}; W = 16, R = 3, t in {32, 64, 128, 256}; plus the blind cells of §4 | 0 of the 18 sampling-free methods in any of the 8 cells (7-8 produce a number at all) |
| 4 | All-time upper bound that is not trivial: P_esc(t; W = 16, R = 3) <= 0.25 for all t (sampled plateau 0.139 ± 0.027) | Non-trivial all-time ceilings need W >= 67 at R = 3; certified finite-volume criterion at W = 16 would first bite at R ≈ 790 |
| 5 | **North star**: W = 8, R = 10, all t in [0, ∞], certified to 0.01 | See §2 |
| 6 | Stretch: same at W = 4, R = 10 and R = 40 | Unknown even numerically (P_esc(t = 1024) = 0.905 and rising; "a 73 × 73 box gives 0.82"; localisation length estimates from 43 sites to 3 × 10⁶) |

Alternative for methods that cannot reach t = inf: "five certified digits at t = 64 in a hard cell (for example W = 8, R = 3)"; sampling to 1e-5 needs 1e9-1e10 realisations at ~1.6 CPU-s each.

**Rules (§4).**
- Blind cells: before any hold-out reference is computed, predict W in {6, 10, 12}, R in {5, 20}, t in {32, 128, 512}, and the same with Gaussian disorder of equal variance at W = 8; references "do not exist yet", to be produced by someone other than the claimant after predictions are frozen.
- No fitted parameters from the answer: "Calibration against sampled long-time data ... counts as sampling plus a fit, not as a method."
- One setting: "A single variant, fixed in advance, across all cells."
- Error estimate required: "A number without an interval does not count at any rung. On rungs 1, 2, 4, 5 the interval must be proved; on rung 3 it must contain the truth in every cell."
- Cost reported: for rung 3 the method should also beat sampling at equal accuracy (about 17 CPU-hours for a certified 0.01 half-width at W = 16, R = 3, t = 64 with plain intervals).

**What would not count (§5).**
- "Any finite-time, finite-accuracy number obtained by sampling disorder, however large the computation."
- "A t = ∞ value from finite boxes without a bound on the infinite-volume error (this is where M02, M14, M22, M25 stop)."
- "Agreement at weak disorder (W ≤ 2) or short times (t ≤ 2): at least nine methods already manage each."
- "Agreement for the return probability alone (R = 0)".
- "A bound for W ≥ 58, where the fractional-moment method already works."

**Caveats (§6).**
- Disorder law: north star stated for uniform disorder, exact channel formulas of `theory/REGISTER.md` are Gaussian; "Which law the certified target should use is an open decision (register lead L2)."
- Long-time reference intervals wide (half-width 0.026-0.08 at t = 64 for W >= 8, up to 0.11 at t = 256); M22's independent runs agree within 0.015.
- "'No method reaches the hard cells' is a statement about the 29 method families we implemented with modest compute (one niced core each)." Three low-rank-type variants partly tried, fourteen low-priority ideas not run.
- Literature recall measured at 54-74%; "a published method that solves this regime could in principle have been missed".

## 3. The 29 calculations (METHODS_TABLE.md; verdicts condensed, not changed)

Convention: "Accurate" = within 0.01 of reference on non-trivial cells; "certified" = method supplies its own proven two-sided interval; "vacuous" = [0, 1]. METHODS_TABLE has no one-line verdict column; the verdict below is condensed from its scorecard (§3) and "where it stops" column. "W" is the uniform-disorder width. Error control tags: P-rig = probabilistic rigorous; Det = deterministic rigorous; none.

| id | method | error control | trustable regime | failure mode | verdict |
|---|---|---|---|---|---|
| M01 | Chebyshev exact-locality + MC (reference) | P-rig; propagation <= 5e-7, Hoeffding/emp.-Bernstein 99.9% | all W, R, finite t on grid; hw 0.001-0.006 (t <= 16), 0.01-0.08 (t = 64), 0.04-0.13 (t = 128-256) | no t = inf; cost ~ t^3 per sample; hw 0.01 at t = 1000 forecast 120-1,200 CPU-h per cell | certified at every finite grid time, wide at long t |
| M02 | exact diagonalisation of boxes (L <= 24) | P + det. volume-bias (Lieb-Robinson type) | volume bias < 0.01 to t = 16 (R = 0), t = 8 (R = 3, 10); gives all t and diagonal ensemble | later times finite-volume numbers; t = inf plateau stable only at W = 16 (W = 8, R = 10 rose 0.22 -> 0.30 for L = 16 -> 24; drift 0.2 at W <= 4) | good at short/mid t, t = inf only partial |
| M03 | propagator zoo (Chebyshev, Krylov, Trotter, CN, KPM, Haydock, resolvent) | rigorous for Chebyshev (<= 4.8e-7), a-posteriori others | per-sample engines; Chebyshev best | same as M01; spectral routes need broadening ~ 1/t | does not change the sampling problem |
| M04 | exact averaged Taylor series (order 22-34) + hopping expansion | Det remainder | certified 1e-6 for t <= 0.6 (W = 16) to 1.15 (W = 1), R = 0; Pade/moment-Chebyshev to t ≈ 2 at W <= 2 | radius ~ order/bandwidth; vacuous from t ≈ 4 | short-time certified only |
| M05 | bare disorder perturbation theory (W^2, W^4) | Det remainder (Wt)^{n+2}/[2(n+2)!] | certified 1e-2 for Wt <= 0.83 (order 2), 1.55 (order 4) | secular growth: errors > 1 at W >= 4, t >= 8; "accurate" at R = 0 only because answer ≈ 1 | small Wt only |
| M06 | CPA + ladder + Cooperon | none | accurate through t = 64 (W = 1), 8 (W = 2), 1 (W = 4), 0.5 (W = 8, 16) | no localisation: 0.53 vs 0.14 at W = 8, R = 10, t = 64 | diffusive-regime closure, fails to localise |
| M07 | kinetic theory (Boltzmann, diffusion, first passage) | none (limit theorems have no constants) | within 0.017 for W in {1, 2}, R in {3, 10}, t = 8-64 | wrong at t <~ mean free time (~0.2 at t <= 1), at R = 0, and at W >= 4 | good only at weak W, long t |
| M08 | TCL / Nakajima-Zwanzig (2nd order), cumulants | Det diamond-norm truncation bound | 1e-3 for Wt <= 0.52-0.61; accurate to t ≈ 8 at W = 1 | loses complete positivity; errors 0.04-0.3 at W >= 8, t >= 2 | weak-coupling short-time |
| M09 | augmented space = polynomial chaos = ancilla | Det Duhamel certificate | certified <= 1e-3 to t = 1 (W <= 4), 0.5 (W = 8, 16) | chaos degree ~ Wt; vacuous by t = 4 | certified, hits the time wall |
| M10 | UQ sampling: QMC, multilevel, control variates, stratification, sparse grids | P for MC variants; none for collocation | plain MC everywhere; lattice rules gain <= 2x variance; multilevel up to 18x per sample but loses at equal work | collocation fails silently (missed by 0.055 with indicator 0.002 at W = 4, R = 3, t = 2); 1% Hoeffding at W = 16, R = 3, t = 64 ≈ 17 CPU-h | plain MC is as good as anything; collocation untrustworthy |
| M11 | Lieb-Robinson, fractional-moment localisation with explicit constants, eigenfunction correlators | Det theorem | short-time ceilings (non-trivial at R = 10 through t = 4); all-time escape ceiling < 0.5 only for W >= 254 (R = 0), 67 (R = 3), 58 (R = 10) | nothing non-trivial for W <= 16 at t >= 8 | rigorous but only at huge W or short t |
| M12 | self-consistent theory + scaling, calibrated by transfer matrices | none | within 0.014 for W <= 4 at t = 32-64; only averaged-class method within 0.01 at W = 8, R = 0 to t = 64 | short times wrong; t = inf at W = 8, R = 10 ranges 0.08-0.40 with calibration | best averaged closure for localisation, uncontrolled |
| M13 | supersymmetric sigma model (saddle, one-loop, RG) | none | errors 0.005-0.008 at R = 10, t = 64 for W <= 4 | short times wrong; negative probabilities at W >= 8 | weak-disorder long-time only |
| M14 | strong-disorder expansions (dimer, 4-site clusters, nested squares) | none for clusters (a-posteriori order comparison); sampling error for nested squares | 4-site cluster accurate for W >= 32; nested squares (multilevel sampler) match reference at W = 8, 16 | clusters fail below W ≈ 32 (dimer gives 1.5 at W = 8, t = 1); infinite-volume dephased limit uncontrolled | works only as sampler or at W >= 32 |
| M15 | real-time path-integral MC, exact averaged influence functional | P-rig | hw 0.01 only to t ≈ 1.25-1.75 | sign problem: every interval at t = 4 vacuous; t = 3 would need 1e2-1e7 wall-years | exponential in t, dead by t = 2-4 |
| M16 | cavity / Bethe lattice / typical medium | none for the square lattice (exact on trees) | R = 0 only, within 0.01 for t <= 1 | wrong graph: errors 0.02-0.14 beyond t ≈ 2; TMT wrong observable | not applicable beyond t ≈ 1 |
| M17 | moment-problem (Chebyshev-Markov-Krein) bounds | Det, optimal for the information | R = 0: width <= 1e-6 through t = 1.43 (W = 1), 0.68 (W = 16); <= 1e-3 through t = 2.0, 0.96 | n moments resolve t ~ n/bandwidth; vacuous by t = 4-8 | optimal and tight, short times only |
| M18 | SDP bootstrap (equations of motion + positivity) | Det (verified dual certificates) | <= 1e-3 through t = 1 (W <= 4), 0.5 (W = 8, 16); best at t = 4: [0.9626, 0.9998] at W = 1, R = 0 | [0, 1] by t = 8 at W = 1, from t = 2-4 at W >= 8; positivity + EOM carry no localisation information | certified, time wall at t ~ 2-4 |
| M19 | extrapolation in time (transfer tensors, memory kernels, LP, Pade-Borel, matrix pencil) | none for extrapolation; 44 deterministic Borel intervals (latest <= 1e-3 at t = 1) | reproduces training data; coherence tensors at weak W double a t = 1 window | no prediction beyond training window at 0.01 for R >= 3; transfer tensors 0.84-0.86 vs 0.59 at W = 8, R = 3, t = 64 | no predictive power in hard cells |
| M20 | tensor-train / low-rank compression of disorder-enlarged state | Det (truncation weight) | same window as M09 | not compressible: at W = 16, t = 64 purity 9e-5 (rank ~ 11,000); rank 32 leaves 70% of weight | incompressible state |
| M21 | cluster effective medium (molecular CPA, DCA up to 16 sites, typical-medium DCA) | none (cluster-size differences understate error) | accurate through t = 64, 8, 4, 1, 1 at W = 1, 2, 4, 8, 16 | slow in cluster size, never localises: 0.47 -> 0.34 (Nc = 1 -> 16) vs 0.13 at W = 8, R = 10, t = 64 | no localisation; 14 CPU-h |
| M22 | infinite-time brute force (diagonalisation to 113 x 113, propagation to t = 1024, tail fits, scaling) | sampling error + empirical volume indicator; one rigorous one-sided result (return-escape floors 0.39, 0.30, 0.18 at W = 4, 8, 16) | t = inf "plausible" at W = 16 (0.681 ± 0.025, 0.139 ± 0.027, 0.008 ± 0.014 for R = 0, 3, 10) and W = 8 (0.942 ± 0.011, 0.663 ± 0.036, 0.305 ± 0.060); t = 1024: 0.905 (W = 4, R = 10), 0.314 (W = 8, R = 10) | W = 4 a guess (indicator spans [0, 1]; "box L = 36 gives 0.82" vs 0.90 at t = 1024); fits from t <= 64 miss t = 256 by up to 0.12; plateaux at W = 8, R = 10 span 0.28-0.42; no infinite-volume control | plausible, uncertified |
| M23 | finite-volume localisation criterion (Aizenman-Schenker-Friedrich-Hundertmark), computer-assisted | would be a theorem if certified below 1 | W = 32: below 1 from L = 56; W = 16: 0.80 at L = 144 on one grid, 2.8 on finer, not certified | W = 4, 8 never below 1 (~1e5); even certified, needs R ≈ 790 (W = 16), 190 (W = 32) | not usable at W <= 16 |
| M24 | convex bounds at t = inf (Cesaro-averaged escape, stationary SDP, Krein envelopes) | Det (151 certificates) | lower bounds on time-averaged escape at R = 0: >= 0.70 (W = 4), 0.58 (W = 8), 0.37 (W = 16), 0.17 (W = 32) | upper bounds vacuous for W <= 32; stationary relaxations admit a fully escaped invariant state at every order | one-sided only |
| M25 | constructive strong disorder (Jacobi rotations, flow-type diag., rectangle linked-cluster to order 22) | P-rig for polished rotations; none for range-limited ones or cluster series | polished = exact diag.: certified 0.01 through t = 1-2; rectangle expansion 0.2174 ± 0.0027 vs 0.2157 at W = 8, R = 3, t = 4 | range-limited rotations off by 0.03-0.35 at W <= 8 and 0.01-0.07 at W = 16 beyond t = 2; resonant block exceeds cap in 100% / 66% / 0% of samples at W = 4 / 8 / 16; cluster series se 0.19 at t = 64 | the "RG" part fails |
| M26 | sampling II (betting sequences, importance/splitting, conditional integration, landscape control variates, compact-domain long-time sampling) | P-rig | betting intervals 9-46% of Hoeffding/Bernstein width; W = 16, R = 3: [0.133, 0.151] at t = 1024 (0.41 CPU-h), [0.101, 0.169] at t = 10,000; ~1 CPU-h gives hw 0.01 through much of grid | variance reduction marginal (importance <= 6x); finite t only: "more samples at finite t cannot certify t = ∞"; weaker disorder t ≈ 1e4 approaches 1e5 CPU-h | best certified finite-time tool |
| M27 | influence-functional tensor network in time (TEMPO / process tensor) | Det | single-site problem compresses (rank 2,049 -> 169); lattice certificate <= 1e-3 only t = 0.5-1 | equivalent to collocation in local disorder; all [0, 1] from t = 2 | time wall again |
| M28 | DiagMC, dressed Duhamel, correlated projectors, Kadanoff-Baym / GKBA | Det stopping rule (Duhamel); P (DiagMC) | Duhamel certifies Wt <= 1.0 (W = 1), 0.65 (W = 16); DiagMC to t = 1.0-1.5; SCBA within 0.01 through t = 8 at W <= 2 | DiagMC sign problem by t = 2; correlated projector extends W = 4 from t = 1 to 2; GKBA adds up to 0.075 error | short-time only |
| M29 | Kurecic-Osborne stochastic-integral representation (CP leading channel exp(A − σ²t²Q) + corrections) | convergent series for Gaussian disorder (Poisson tail); inequality 1 − P_esc ≥ exp(−8πt/W) "reported as rigorous by the worker and not independently checked" | leading channel CP and trace preserving at all t; with one correction accurate through t = 4, 1, 1, 1, 0.25 at W = 1, 2, 4, 8, 16 | long-time Zeno freezing (0.002 vs 0.59 at W = 8, R = 3, t = 64); ~27,000 correction pairs needed at W = 8, t = 64; 0 of 5 hard cells; no stationary equation | CP and exact short-time, fails long-time |

Cross-method statements (METHODS_TABLE §4): sampling works at every finite time (cost ~ t^3/eps^2 with exact locality, ~ t/eps^2 in a fixed box at strong disorder); "Every deterministic certificate dies between t = 1 and t = 4" (of 70 non-trivial cells with t >= 1: width <= 0.01 in 9 of 13 cells with t <= 2, in none of 57 cells with t >= 4); sampling-free approximations accurate only for weak disorder at long time or any disorder at short time; "In all 8 non-trivial cells with W ≥ 8, R ≥ 3, t ≥ 32, zero of the averaged-class methods is within 0.01 (and 12 of the 26 non-trivial cells with t ≥ 32 have none)"; "t = ∞ is not controlled by anything below W ≈ 58". Sampling class (FRONTIER): M02, M03, M10, M14, M15, M16, M22, M23, M25, M26 plus M01; the other 18 are "averaged class". Quantum algorithms: "analysed, not simulated" (METHODS_TRIED).

FRONTIER summary by (W, R), last t with deterministic width <= 0.01 / <= 0.1: W = 1: 2/4 (R = 0), 2/2 (R = 3), 2/4 (R = 10); W = 2: 2/2, 2/2, 2/4; W = 4: 2/2, 1/2, 2/4; W = 8: 1/1, 1/1, 2/4; W = 16: 1/1, 1/1, 2/4. First t with no averaged method within 0.01: none on grid except W = 8, R = 3 (16), W = 8, R = 10 (32), W = 16, R = 0 (16), W = 16, R = 3 (16).

## 4. README headline findings (with numbers)

1. Only sampling works everywhere at finite time: every cell of W = 1-16, R = 0-10, t <= 256, and t ≈ 10^3 at modest cost, with a probabilistic certificate.
2. Every deterministic error bound stops between t = 1 and t = 4 for every disorder strength (exact series, polynomial chaos, tensor networks in space and time, moment bounds, SDP). n retained terms resolve t ~ n / bandwidth; "averaged state is not compressible (rank ≈ 11,000 at W = 16, t = 64)".
3. Sampling-free approximations are accurate only at weak disorder or short time, with no trustworthy error estimate: kinetic theory, CPA, self-consistent theory, sigma-model within 0.01-0.02 at W <= 2 up to t = 64; "none of 18 sampling-free methods is within 0.01 in any of the 8 non-trivial cells with W ≥ 8, R ≥ 3, t ≥ 32".
4. The infinite-time limit is uncontrolled below W ≈ 58: plausible plateaux at W = 8 and 16, only a guess at W = 4, no two-sided statement. A September 2026 manuscript claiming a.s. pure-point spectrum at every W is unverified, with no rate or constant (`theory/REGISTER.md` §9).
5. The hard regime is intermediate disorder, box comparable to localisation length, long and infinite time. North star: certified curve for W = 8, R = 10 on [0, ∞] to 0.01.
6. No benchmark of this kind in the literature: no published escape-probability curve with error bars for the 2D Anderson model, and no error bound for the averaged channel other than operator-norm (Wt)-type bounds and kinetic-limit theorems without explicit constants.

README known limitations: one niced core and a modest budget per worker; long-time reference half-widths 0.03-0.11 (W >= 8, t >= 64); workers were language-model agents whose derivations were not independently re-derived (M29's reading of Kurecic-Osborne to be checked by the authors; the session manuscript recovers their Eq. (37), register AM-2); 14 low-priority applicable ideas not run and 39 run only as a close variant (three medium priority: dynamical low-rank evolution, disorder-averaged iPEPS, analytic use of the Hermite block continued fraction at zero frequency); chat-session results (`theory/REGISTER.md`) are Gaussian-disorder, language-model-written, not independently checked; quantum algorithms analysed only. Paper-level recall of the literature sweep "measured at 54–74%".

## 5. Literature database

Counts (README, INDEX header, COVERAGE; line counts of `litdb/methods.jsonl` = 693, `frontier.jsonl` = 240, `refs.jsonl` = 1909 agree):
- 693 method entries; 240 frontier items (open problems, "not found" verdicts, prior-art checks); 1,909 distinct references.
- Reference status (INDEX): 1,695 Crossref-confirmed, 120 agent-confirmed only, 94 unverified pointers (1695 + 120 + 94 = 1909). Crossref confirmation rate 1695/1909 = 88.8%; confirmed by any means 1815/1909 = 95.1% (my arithmetic from the stated counts).
- Twelve entries (`u1-*`, grep-verified: 12) are internal results from the 3-4 December chat session, plus one external claim, "flagged as such" (README).
- Coverage verdicts (COVERAGE): tried 228; partly-tried 39; untried-applicable 14; not-applicable 296; context 116; total 693. 228 entries covered by the 29 workers M01-M29.
- Recall tests (COVERAGE): 74% (essential-paper list) and 54% (citing papers of nine seeds) at paper level; citation-graph harvest of 22,356 citing works, 1,496 screened candidates, added 7 methods and 614 references. One known miss, found by the user and not by the sweep: Kurecic-Osborne (`g0-kurecic-osborne-stochastic-integral`, tried in M29).

Schema in three lines (litdb/SCHEMA.md, sweep-agent brief; the file is a brief for sweep agents):
1. Entry = id, name, aliases, family (one of 22 listed, e.g. perturbative-diagrammatic, rigorous-localisation, direct-numerics, tensor-network, strong-disorder-rg), summary, computes, time_domain, time_regime, disorder_regime, systems, rigor (theorem | rigorous-numerics | controlled-expansion | numerical-statistical | uncontrolled-approx | heuristic | experiment), error_control, cost, limitations, refs, relevance_to_escape_problem, related_ids, keywords.
2. Reference = authors, title, venue, year, arxiv, doi, url, verified (true only if seen confirmed in a tool result), note; "Never invent a reference".
3. Frontier item = id, statement, status (open | partially-solved | folklore | disputed), evidence, year_checked; stored with the entries in `methods.jsonl`, `frontier.jsonl`, `refs.jsonl`, `litdb.sqlite` (full-text table `methods_fts`); INDEX.md columns: id, method, rigor, error control, coverage; COVERAGE adds `coverage_*` fields per entry.

## 6. Phase-1 notation that differs from (H = -J A + sigma diag(g), g standard Gaussian, h = J/sigma, time in 1/J, sup-norm square of radius R)

1. **Disorder strength**: W = full width of a uniform law on [-W/2, W/2]; site potential v_x (not sigma g_x). Conversion sigma = W/sqrt(12), i.e. W = sqrt(12) sigma = 3.464 sigma. In the same units h = J/sigma = sqrt(12)/W.
2. **Hopping**: unit hopping amplitude, no symbol J (J = 1); written as the explicit sum -sum_{<x,y>}(|x><y|+|y><x|); no adjacency matrix A in SPEC. (In METHODS_TABLE M29 the symbols "A" and "Q" in exp(A − σ²t²Q) are used without definition; not necessarily the adjacency matrix.)
3. **Time**: "units of the inverse hopping" (METHODS_TABLE); hbar = 1: same as 1/J. Weak-coupling parameter written as W t (M05, M08, M28 thresholds Wt <= ...), not sigma t or t/h.
4. **Other distributions**: gaussian N(0, W^2/12); cauchy half-width W/2; bernoulli ±W/(2 sqrt 3), all parametrised by W with equal variance. Phase 1 uses the Gaussian only as "secondary"; its main references are uniform.
5. **Gaussian-only symbols already in phase 1**: sigma appears in M29 (exp(A − σ²t²Q)) while the exponent 1 − P_esc ≥ exp(−8πt/W) in the same row uses W; in the `u1-*` INDEX entries the Gaussian error bounds are written (W^2 t^2)^j/j! and lambda = W^2 t^2 (`u1-hermite-block-continued-fraction`, `u1-hermite-kraus-truncation`), so W there seems to denote a Gaussian scale (whether std or width is not stated in the rows read).
6. **Box**: Lambda_R = {x : |x|_inf <= R}, side 2R+1; same as the sup-norm square of radius R. Box side is called "L" elsewhere (ED "L <= 24", "113 x 113", "L = 36", "L = 144", "chebyshev_L112"): L is linear size, unlike R.
7. **Observable name**: P_esc(t; W, R) = 1 - P_in; "P_in", "init A/B/C", "rho0"; return probability = R = 0.
8. **Regime labels** in terms of W and t: weak W = 1, 2; intermediate W = 4; strong W = 8, 16; W->inf means W > 16; short t <= 1, mid 1 < t <= 16, long t >= 32; "core times" 0.25-64; "hard cells".
9. **Spectral scale**: band width 8 + W, ||H|| <= 4 + W/2.
10. **Mean free time ≈ 12 at W = 1; localisation length xi** quoted in sites; "t ~ W^-2" kinetic time. These use W, not sigma.
11. **sigma in other roles**: "sigma-model" (supersymmetric nonlinear sigma model, M13) and sample standard deviation "s" in Bernstein bounds; sigma means a Gaussian std only in M29 and in phase 2.
12. **Moment/series symbols**: "Wt" remainder (Wt)^{n+2}/[2(n+2)!] is in uniform-width units; the equal-variance Gaussian equivalent is sigma t.

## 7. Internal inconsistencies noticed

1. NORTH_STAR.md header says "681-entry literature database"; README, INDEX.md, COVERAGE.md and `methods.jsonl` all say 693.
2. NORTH_STAR §1 states the target for uniform W = 8 and §6 calls the disorder law "an open decision (register lead L2)", while the banner of the same file records a "Decision of 2026-12-04 (phase 2)" to use Gaussian only (σ = 2.309). The banner post-dates the body; §6 was not updated. All rung numbers in §3 are for uniform disorder and have no Gaussian counterpart yet.
3. M22 W = 4, R = 10 box: METHODS_TABLE says "box L = 36 gives 0.82"; NORTH_STAR rung 6 says "a 73 × 73 box gives 0.82". Possibly L is a half-width (2*36+1 = 73), but M22's "113 × 113" (variant `chebyshev_L112`) suggests L = side - 1. Unresolved from these files.
4. Reference half-widths at long times are quoted differently: README "0.03–0.11 at W ≥ 8, t ≥ 64"; NORTH_STAR §6 "0.026–0.08 at t = 64 for W ≥ 8, up to 0.11 at t = 256"; METHODS_TABLE M01 "0.01–0.08 at t = 64, 0.04–0.13 at t = 128–256" (all W). Ranges are over different subsets; M01 REPORT gives W = 16 intervals up to [0, 0.0866] at t = 256.
5. NORTH_STAR §6 says "Three low-rank-type variants were only partly tried"; README says the three medium-priority partly-tried items are dynamical low-rank, disorder-averaged iPEPS and the Hermite block continued fraction (the last is not low-rank-type, per README "a lead for the north star rather than a benchmark method").
6. The scorecard in METHODS_TABLE §3 has no rows for M03, M10 and M23 (26 rows); EVAL.md's primary-variant list and tables omit M01 and M23. M23 produces no P_esc numbers.
7. SPEC §4 fixes "~1 CPU-hour per worker (unless your brief says otherwise)"; METHODS_TABLE reports M01 at 3.3 CPU-h and M21 at 14 CPU-h. Consistent with "unless", but not explained in these files.
8. SPEC §3 describes `reference.csv` as future and `reference_v0.csv` as N = 200, error ~1e-2; the files now in `bench/reference/` are 144 rows with N = 256-32768 (not described in SPEC).
9. Statement "Every deterministic error bound stops between t = 1 and t = 4" (README, METHODS_TABLE) vs "R=0 W=1 certificate [0.9626, 0.9998] at t = 4" and M17 widths <= 1e-3 "through t = 2.0" are consistent; but METHODS_TABLE row M11 ("non-trivial at R = 10 through t = 4") and FRONTIER (det width 0.04 at W = 8, R = 10, t = 4) show certificates in trivial-answer cells reach t = 4, which README's wording glosses over.
10. COVERAGE per-worker "entries covered" column sums to 412, above 228 + 39 = 267, because entries are credited to several workers (e.g. "tried M09,M10"). Not an error, but the column cannot be added.
11. NORTH_STAR §4 "Cost reported" quotes a "17 CPU-hours" figure for plain intervals; METHODS_TABLE M10 quotes the same "≈ 17 CPU-h" for a 1% Hoeffding interval at W = 16, R = 3, t = 64: consistent.
