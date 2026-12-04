# Table of methods: what each one delivers for the disorder-averaged escape probability

Benchmark: 2D Anderson model on Z², hopping 1, iid uniform site disorder of width W, particle started on the centre
site, `P_esc(t; W, R)` = disorder-averaged probability of being outside the box `|x|∞ ≤ R` at time t.
Grid: W ∈ {1, 2, 4, 8, 16}, R ∈ {0, 3, 10}, t ∈ {0.25 … 64} plus t = 128, 256 and t = ∞ in selected cells.
Every row below is one dedicated calculation with its own report in `methods/Mxx_*/REPORT.md`.

Conventions used in this table

- **Accurate** means within 0.01 of the reference (M01) on cells where the answer is not trivially 0 or 1.
- **Certified** means the method itself supplies a two-sided interval with a proof behind it. "Deterministic" is a
  theorem-style bound; "probabilistic" is a confidence interval from sampling disorder.
- **Vacuous** means the best interval the method can give is [0, 1].
- Times are in units of the inverse hopping. The band has width 8 + W, so t = 1 is already several oscillation periods
  of the fastest phases at strong disorder.
- The machine-generated numbers behind every statement are in `EVAL.md` (accuracy and certificates by regime),
  `FRONTIER.md` (per-cell frontier) and each method's `results.csv`.

## 1. Sampling methods (draw disorder realisations, propagate, average)

| id | method | error control | trustable regime (measured) | where it stops | cost |
|---|---|---|---|---|---|
| M01 | Exact-locality Chebyshev propagation + Monte Carlo (the reference) | Probabilistic, rigorous: propagation error ≤ 5e-7 by a locality + Chebyshev tail bound, then Hoeffding / empirical-Bernstein 99.9% intervals | Every W, every R, every finite t on the grid. Half-width 0.001–0.006 for t ≤ 16, 0.01–0.08 at t = 64, 0.04–0.13 at t = 128–256 | No t = ∞. Cost per sample grows as t³ (region t² × steps t). Half-width 0.01 at t = 1000 forecast at 120–1,200 CPU-hours per cell | 3.3 CPU-h for the 144-cell reference |
| M02 | Exact diagonalisation of finite boxes (L ≤ 24) | Probabilistic + deterministic volume-bias bound (Lieb–Robinson type) | Certified volume bias < 0.01 through t = 16 (R = 0) and t = 8 (R = 3, 10). Gives all times and the diagonal ensemble from one eigensolve | Later times are finite-volume numbers. t = ∞ plateau stable in L only at W = 16; at W = 8, R = 10 it rose 0.22 → 0.30 from L = 16 to 24; at W ≤ 4 it drifts by 0.2 | L⁶ per sample |
| M03 | Propagator zoo: Chebyshev, Krylov, Trotter, Crank–Nicolson, KPM, Haydock recursion, resolvent contour | Per-sample: rigorous for Chebyshev (≤ 4.8e-7), a-posteriori for the others | All are per-sample engines; Chebyshev with exact locality is the best. None changes the sampling problem | Same as M01. Spectral (KPM / recursion) routes need a broadening that costs resolution ~ 1/t | t × volume per sample |
| M10 | UQ sampling: quasi-Monte Carlo, multilevel, control variates, stratification, sparse grids | Probabilistic for MC variants; none for collocation | Plain MC works everywhere. Lattice rules gain ≤ 2× in variance; multilevel gains up to 18× per sample but loses at equal work | Smolyak / collocation fails silently: missed by 0.055 with an internal indicator of 0.002 (W = 4, R = 3, t = 2). 1% Hoeffding interval at W = 16, R = 3, t = 64 ≈ 17 CPU-h | as M01 |
| M14 | Strong-disorder expansions: resonant dimer, 4-site linked clusters, nested squares | Dimer / cluster: none (a-posteriori order comparison). Nested squares: sampling error only | 4-site cluster accurate for W ≥ 32. Nested squares (a multilevel sampler) match the reference at W = 8, 16 | Small clusters fail below W ≈ 32 (dimer gives 1.5 at W = 8, t = 1). Infinite-volume limit of the dephased value not controlled | minutes |
| M15 | Real-time path-integral Monte Carlo with the exact averaged influence functional | Probabilistic, rigorous | Half-width 0.01 only to t ≈ 1.25–1.75 | Sign problem: every interval at t = 4 is vacuous; t = 3 would need 10²–10⁷ wall-years | exponential in t |
| M16 | Cavity / Bethe-lattice population dynamics, cactus, typical-medium theory | None for the square lattice (exact only on trees) | Return probability (R = 0) only, within 0.01 for t ≤ 1 | Wrong graph: errors 0.02–0.14 beyond t ≈ 2. Typical-medium theory gives the wrong observable | moderate |
| M23 | Finite-volume localisation criterion (Aizenman–Schenker–Friedrich–Hundertmark), computer-assisted | Would be a theorem if the criterion were certified below 1 | W = 32: criterion below 1 from L = 56. W = 16: 0.80 at L = 144 on one grid, 2.8 on a finer one — not certified | W = 4, 8: never below 1 (scores ~10⁵). Even if certified, first non-trivial escape bound needs R ≈ 790 (W = 16), R ≈ 190 (W = 32) | 97,000 solves |
| M25 | Constructive strong disorder: resonant-block Jacobi rotations, flow-type per-sample diagonalisation, rectangle linked-cluster expansion to order 22 | Probabilistic, rigorous, for the polished (unrestricted) rotations; none for the range-limited ones or the cluster series | Polished = exact diagonalisation: certified 0.01 through t = 1–2, informative through t = 4. Rectangle expansion: 0.2174 ± 0.0027 vs 0.2157 at W = 8, R = 3, t = 4 | Range-limited rotations (the actual "RG") are off by 0.03–0.35 at W ≤ 8 and by 0.01–0.07 at W = 16 beyond t = 2: the resonant block containing the origin exceeds any cap in 100% / 66% / 0% of samples at W = 4 / 8 / 16. Cluster series: standard error 0.19 at t = 64 | heavy |
| M22 | Infinite-time limit by brute force: matched-disorder diagonalisation up to 113 × 113 sites, long-time propagation to t = 1024, tail-law fits, localisation-length scaling | Sampling error + empirical volume indicator only. One rigorous one-sided result: return-escape floors 0.39, 0.30, 0.18 (W = 4, 8, 16) | t = ∞ plateau "plausible" at W = 16 (0.681 ± 0.025, 0.139 ± 0.027, 0.008 ± 0.014 for R = 0, 3, 10) and W = 8 (0.942 ± 0.011, 0.663 ± 0.036, 0.305 ± 0.060). Finite t = 1024: 0.905 (W = 4, R = 10), 0.314 (W = 8, R = 10) | W = 4: a guess (R = 10 indicator spans [0, 1]; box L = 36 gives 0.82 while t = 1024 already shows 0.90). Tail-law fits from t ≤ 64 miss t = 256 by up to 0.12; fitted plateaux at W = 8, R = 10 span 0.28–0.42. No control of the infinite-volume limit | 1 CPU-h; L⁵ per draw |
| M26 | Sampling II: betting confidence sequences, importance / multicanonical / splitting samplers, conditional integration, landscape control variates, compact-domain long-time sampling | Probabilistic, rigorous | Betting intervals are 9–46% of the Hoeffding / Bernstein width on the same draws. Compact-domain route with a certified boundary-flux bound at W = 16, R = 3: [0.133, 0.151] at t = 1024 for 0.41 CPU-h, and [0.101, 0.169] at t = 10,000. One CPU-hour buys half-width 0.01 through much of the grid | Variance reduction is marginal: importance sampling ≤ 6× (1.2× without the largest draw); conditional integration and landscape controls lose at equal work. Finite times only — more samples at finite t cannot certify t = ∞ | W = 16: t = 10⁴ to half-width 0.01 projected at 5 CPU-h. Weaker disorder: t ≈ 10³ feasible, t ≈ 10⁴ approaches 10⁵ CPU-h |

## 2. Methods that work with the disorder average directly (no sampling of realisations)

### 2a. Exact expansions with certified remainders

| id | method | error control | trustable regime (measured) | where it stops | cost |
|---|---|---|---|---|---|
| M04 | Exact averaged Taylor series in t (order 22–34) and hopping expansion (16–28 hops) | Deterministic remainder | Certified 1e-6 for t ≤ 0.6 (W = 16) to 1.15 (W = 1) at R = 0. Padé / moment-Chebyshev rearrangement accurate to t ≈ 2 at W ≤ 2 | Radius of usefulness t ~ order / bandwidth. Vacuous from t ≈ 4 | seconds |
| M05 | Bare perturbation theory in the disorder (orders W², W⁴) | Deterministic remainder (Wt)^{n+2}/[2(n+2)!] | Certified 1e-2 for Wt ≤ 0.83 (order 2), 1.55 (order 4). Accurate through t = 64 at R = 0 only because the answer is ≈ 1 there | Secular growth: errors > 1 at W ≥ 4, t ≥ 8 | minutes |
| M08 | Time-convolutionless and Nakajima–Zwanzig master equations (2nd order), cumulants | Deterministic diamond-norm truncation bound | 1e-3 for Wt ≤ 0.52–0.61; accurate to t ≈ 8 at W = 1 | Loses complete positivity; errors 0.04–0.3 at W ≥ 8, t ≥ 2 | minutes |
| M09 | Augmented space = polynomial chaos = ancilla purification, truncated in degree and distance | Deterministic Duhamel certificate | Certified ≤ 1e-3 to t = 1 (W ≤ 4), t = 0.5 (W = 8, 16) | Chaos degree needed grows like Wt; certificate vacuous by t = 4 | seconds–minutes |
| M17 | Moment-problem (Chebyshev–Markov–Krein) bounds from exact moments | Deterministic, optimal for the information used | R = 0: width ≤ 1e-6 through t = 1.43 (W = 1), 0.68 (W = 16); ≤ 1e-3 through t = 2.0, 0.96 | Information limit: n moments resolve t ~ n / bandwidth. Vacuous by t = 4–8 | seconds |
| M18 | Semidefinite bootstrap: averaged equations of motion + positivity | Deterministic (verified dual certificates) | ≤ 1e-3 through t = 1 (W ≤ 4), 0.5 (W = 8, 16). Best certificate anywhere at t = 4: [0.9626, 0.9998] at W = 1, R = 0 | [0, 1] by t = 8 at W = 1 and from t = 2–4 at W ≥ 8. Positivity + equations of motion carry no localisation information | hours |
| M20 | Tensor-train / low-rank compression of the disorder-enlarged state | Deterministic (truncation weight) | Same window as M09 | Not compressible: at W = 16, t = 64 the averaged state has purity 9e-5 (rank ~ 11,000); rank 32 leaves 70% of the weight | minutes |
| M27 | Influence-functional tensor network in time (TEMPO / process tensor) | Deterministic | Single-site problem compresses well (rank 2,049 → 169). Lattice certificate ≤ 1e-3 only through t = 0.5–1 | Equivalent to collocation in the local disorder; all intervals [0, 1] from t = 2 | hours |
| M28 | Diagrammatic Monte Carlo, dressed Duhamel expansion, correlated projectors, two-time Kadanoff–Baym / GKBA | Deterministic stopping rule (Duhamel); probabilistic (DiagMC) | Duhamel certifies Wt ≤ 1.0 (W = 1), 0.65 (W = 16). DiagMC usable to t = 1.0–1.5. Self-consistent Born within 0.01 through t = 8 at W ≤ 2 | DiagMC sign problem by t = 2. Correlated projector extends W = 4 from t = 1 to 2 only. GKBA adds up to 0.075 error | hours |
| M29 | Kurečić–Osborne stochastic-integral representation: completely positive leading channel exp(A − σ²t²Q) + fluctuation corrections | Convergent series for Gaussian disorder (Poisson tail); new inequality 1 − P_esc ≥ exp(−8πt/W), reported as rigorous by the worker and not independently checked | Leading channel is CP and trace preserving at all times. With one correction, accurate through t = 4, 1, 1, 1, 0.25 at W = 1, 2, 4, 8, 16 | Long-time Zeno freezing (0.002 vs 0.59 at W = 8, R = 3, t = 64). ~27,000 correction pairs needed at W = 8, t = 64; 0 of 5 hard cells reached. No stationary equation | hours |

### 2b. Closures, effective media and field theory (no certificate)

| id | method | error control | trustable regime (measured) | where it stops | cost |
|---|---|---|---|---|---|
| M06 | Coherent potential approximation + ladder + Cooperon | None | Accurate through t = 64 (W = 1), 8 (W = 2), 1 (W = 4), 0.5 (W = 8, 16) | No localisation: 0.53 vs 0.14 at W = 8, R = 10, t = 64 | hours |
| M07 | Kinetic theory: linear Boltzmann, diffusion, first passage | None (kinetic-limit theorems give no constants) | Within 0.017 for W ∈ {1, 2}, R ∈ {3, 10}, t = 8–64 | Wrong at t ≲ mean free time (errors ~0.2 at t ≤ 1), at R = 0, and at W ≥ 4 | seconds |
| M12 | Self-consistent theory of localisation + one-parameter scaling, calibrated by transfer matrices | None | Within 0.014 for W ≤ 4 at t = 32–64; the only averaged-class method still within 0.01 at W = 8, R = 0 to t = 64 | Short times wrong. t = ∞ at W = 8, R = 10 ranges 0.08–0.40 depending on calibration | seconds |
| M13 | Supersymmetric σ-model: saddle point, one-loop weak localisation, RG flow | None | Errors 0.005–0.008 at R = 10, t = 64 for W ≤ 4 | Short times wrong; negative probabilities at W ≥ 8 | seconds |
| M19 | Extrapolation in time: transfer tensors, memory kernels, linear prediction, Padé–Borel, matrix pencil | None for extrapolation; 44 deterministic Borel intervals (latest ≤ 1e-3 at t = 1) | Reproduces what it was trained on. One genuine gain: coherence tensors at weak W double a training window of t = 1 | Does not predict beyond its training window at 0.01 for R ≥ 3. Transfer tensors: 0.84–0.86 vs 0.59 at W = 8, R = 3, t = 64 | seconds |
| M21 | Cluster effective medium: molecular CPA / DCA up to 16 sites, typical-medium DCA | None (cluster-size differences understate the error) | Accurate through t = 64, 8, 4, 1, 1 at W = 1, 2, 4, 8, 16 | Converges slowly in cluster size and never localises: 0.47 → 0.34 (Nc = 1 → 16) vs 0.13 at W = 8, R = 10, t = 64 | 14 CPU-h |

### 2c. Rigorous all-time / infinite-time statements

| id | method | error control | what it proves here | where it stops |
|---|---|---|---|---|
| M11 | Lieb–Robinson, fractional-moment localisation with explicit constants, eigenfunction correlators | Deterministic theorem | Short-time ceilings (non-trivial at R = 10 through t = 4). All-time escape ceiling below 0.5 only for W ≥ 254 (R = 0), 67 (R = 3), 58 (R = 10) | Nothing non-trivial for W ≤ 16 at t ≥ 8 |
| M24 | Convex bounds at t = ∞: Cesàro-averaged escape, stationary SDP relaxations, Krein envelopes | Deterministic (151 certificates) | Lower bounds on the time-averaged escape at R = 0: ≥ 0.70 (W = 4), 0.58 (W = 8), 0.37 (W = 16), 0.17 (W = 32) | Upper bounds vacuous for W ≤ 32. Stationary relaxations admit a fully escaped invariant state at every order — the missing inequality is a full-band fractional-moment bound |

## 3. Scorecard by regime

Legend: ✔ accurate and certified by the method itself; ● accurate, no certificate (or certificate much wider than 0.01);
◐ accurate in part of the regime; ✘ fails; · not applicable / not produced. Weak: W = 1, 2. Intermediate: W = 4.
Strong: W = 8, 16. Short: t ≤ 1. Middle: 1 < t ≤ 16. Long: t ≥ 32.

| id | method | weak short | weak mid | weak long | interm. short | interm. mid | interm. long | strong short | strong mid | strong long | t = ∞ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M01 | reference sampling | ✔ | ✔ | ✔ (wide) | ✔ | ✔ | ✔ (wide) | ✔ | ✔ | ✔ (wide) | · |
| M02 | exact diagonalisation | ✔ | ◐ | ✘ | ✔ | ◐ | ◐ | ✔ | ◐ | ◐ | ◐ (W = 16 only) |
| M04 | exact series | ✔ | ◐ | ● (R = 0 only) | ✔ | ✘ | ✘ | ✔ (t ≤ 0.6) | ✘ | ✘ | · |
| M05 | bare perturbation theory | ✔ | ◐ | ✘ | ◐ | ✘ | ✘ | ✘ | ✘ | ✘ | · |
| M06 | CPA + ladder | ● | ● | ◐ | ● | ✘ | ✘ | ◐ | ✘ | ✘ | ✘ |
| M07 | kinetic theory | ✘ | ◐ | ● | ✘ | ◐ | ✘ | ✘ | ✘ | ✘ | ✘ |
| M08 | master equations | ✔ | ● | · | ◐ | ◐ | · | ✘ | ✘ | · | · |
| M09 | augmented space / chaos | ✔ | ◐ | · | ✔ | ◐ | · | ✔ (t ≤ 0.5) | ✘ | · | · |
| M11 | rigorous bounds | ✔ (trivial cells) | ✘ | ✘ | ✔ (trivial cells) | ✘ | ✘ | ✔ (trivial cells) | ✘ | ✘ | ✘ (W ≥ 58 only) |
| M12 | self-consistent theory | ✘ | ✘ | ◐ | ✘ | ◐ | ● | ✘ | ◐ | ◐ (R = 0) | ✘ (uncontrolled) |
| M13 | σ-model | ✘ | ✘ | ◐ | ✘ | ◐ | ◐ | ✘ | ✘ | ✘ | ✘ |
| M14 | strong-disorder clusters | · | · | · | · | · | · | ● (W ≥ 32 for clusters) | ● (sampled) | ● (sampled) | ◐ (finite volume) |
| M15 | path-integral Monte Carlo | ✔ | ✘ | · | ✔ | ✘ | · | ✔ | ✘ | · | · |
| M16 | cavity / typical medium | ● (R = 0) | ✘ | · | ● (R = 0) | ◐ | · | ● (R = 0) | ✘ | ✘ | ✘ |
| M17 | moment bounds | ✔ | ◐ (t ≤ 2) | ✘ | ✔ | ◐ (t ≤ 2) | ✘ | ✔ | ✘ | ✘ | · |
| M18 | SDP bootstrap | ✔ | ◐ (t ≤ 4) | ✘ | ✔ | ◐ (t ≤ 2) | ✘ | ✔ (t ≤ 0.5) | ✘ | ✘ | · |
| M19 | extrapolation | ● | ● (trained) | ✘ | ● | ● (trained) | ✘ | ● | ◐ (trained) | ✘ | ✘ |
| M20 | tensor / low rank | ✔ | ◐ | · | ✔ | ◐ | · | ✔ | ◐ | · | · |
| M21 | cluster effective medium | ● | ● | ◐ | ● | ◐ | ✘ | ● | ✘ | ✘ | ✘ |
| M22 | infinite-time brute force | · | · | · | · | ● (sampled) | ● (sampled, to t = 1024) | · | ● (sampled) | ● (sampled, to t = 1024) | ◐ (W ≥ 8 plausible, W = 4 a guess) |
| M24 | convex bounds at t = ∞ | · | · | · | · | · | · | · | · | · | ◐ (one-sided, R = 0) |
| M25 | constructive strong disorder | · | · | · | ✔ (polished) | ◐ | ✘ | ✔ (polished) | ◐ | ◐ | ◐ (finite volume) |
| M26 | sampling II | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ (to t ≈ 10³) | · |
| M27 | influence-functional network | ✔ | ✘ | · | ✔ (t ≤ 0.5) | ✘ | · | ✔ (t ≤ 0.5) | ✘ | · | · |
| M28 | series / projection variants | ✔ | ● | · | ◐ | ✘ | · | ◐ | ✘ | · | · |
| M29 | stochastic-integral representation | ● | ◐ | ✘ | ● | ✘ | ✘ | ◐ | ✘ | ✘ | ✘ |

## 4. What the table says, in five sentences

1. **Sampling works at every finite time on the grid, with a probabilistic certificate.** Its cost grows like t³/ε² with
   exact locality, or like t/ε² in a fixed box whose boundary flux is bounded per sample at strong disorder. At W = 16
   even t = 10⁴ is cheap (about 5 CPU-hours projected for half-width 0.01); at weaker disorder t ≈ 10³ is feasible
   and t ≈ 10⁴ approaches 10⁵ CPU-hours.
2. **Every deterministic certificate dies between t = 1 and t = 4.** Of the 70 non-trivial cells with t ≥ 1, a
   deterministic interval of width ≤ 0.01 exists in 9 of the 13 cells with t ≤ 2 and in none of the 57 cells with
   t ≥ 4; in non-trivial cells with t ≥ 8 every deterministic interval is [0, 1]. Series order, chaos degree, tensor rank, moment count and
   SDP level all hit the same wall, because they all resolve times of order (number of retained terms) / bandwidth.
3. **Sampling-free approximations are accurate only where the physics is simple.** Weak disorder at long times
   (diffusion: kinetic theory, CPA, self-consistent theory, σ-model) and any disorder at short times (series). None
   comes with an error estimate that can be trusted: cluster-size differences and internal indicators understated the
   true error wherever we could check.
4. **No sampling-free method reaches the localisation-dominated cells.** In all 8 non-trivial cells with W ≥ 8,
   R ≥ 3, t ≥ 32, zero of the averaged-class methods is within 0.01 (and 12 of the 26 non-trivial cells with t ≥ 32
   have none). Typical misses are 0.05–0.4.
5. **t = ∞ is not controlled by anything below W ≈ 58.** Brute force gives plausible plateaux at W = 8 and W = 16,
   a guess at W = 4, and nothing rigorous: the finite-volume localisation criterion fails by five orders of magnitude
   at W = 8, and the stationary convex relaxations cannot exclude complete escape.

## 5. Weak-disorder and strong-disorder limits

| limit | what works | with what control | what is missing |
|---|---|---|---|
| W → 0 at fixed t | Bare perturbation theory, master equations, dressed Duhamel | Certified: remainder (Wt)^{n+2}/[2(n+2)!], i.e. Wt ≲ 1 | Nothing certified at the kinetic time t ~ W⁻² (mean free time ≈ 12 at W = 1). The kinetic-limit theorems in the literature carry no explicit constants |
| W → 0, t ~ W⁻² and beyond | Kinetic theory, CPA + ladder, self-consistent theory, σ-model: within 0.01–0.02 through t = 64 at W = 1, 2 | None | Weak-localisation corrections and the localisation time (ξ ≳ 45 sites at W = 4 and far larger below, beyond the boxes we can diagonalise) |
| W → ∞ at fixed t | 4-site clusters accurate for W ≥ 32; resonant-pair theory | A-posteriori only; the new inequality 1 − P_esc ≥ exp(−8πt/W) from M29 is reported as rigorous by the worker (derivation not independently checked) | A certified expansion in 1/W uniform in time: resonances make every finite-order bound fail at t ~ W |
| W → ∞, t = ∞ | Fractional-moment bounds: escape ceiling < 0.5 for W ≥ 58–254 depending on R; finite-volume criterion satisfied at W = 32 | Rigorous for W ≳ 58; computer-assisted (uncertified) at W = 32 | Usable constants: even a certified criterion at W = 16 gives a non-trivial escape bound only for R ≈ 790 |
| W ≈ 4–16 (ξ between 2 and 50 sites) | Sampling only | Probabilistic, finite t | Everything else — this is the hard regime; see `../NORTH_STAR.md` |
