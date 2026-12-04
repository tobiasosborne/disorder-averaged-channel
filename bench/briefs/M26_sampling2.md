# M26_sampling2 — getting the most out of sampling: sharper certificates, rare events, long times

Context. Sampling the disorder with exact-locality Chebyshev propagation (M01, M10) is the only
method that returns a certified (probabilistic) interval in every cell of the grid. Its limits:
(i) Hoeffding / empirical-Bernstein intervals are loose — M01's 99.9% intervals are several times
the CLT standard error; (ii) cost per sample ~ (a t)^3; (iii) small escape probabilities at strong
disorder are dominated by rare realisations (W = 16, R = 10, t = 256: 0.0026 with interval
[0, 0.087]; a 10% relative error at t = 64 was forecast at 203,000 draws / 39 CPU-hours);
(iv) M10 found QMC, MLMC, stratification and control variates give at most ~2x at equal work.
The coverage audit lists techniques nobody tried. Read M01 and M10 reports (sections 3, 5, 6, 7) first.

Tasks
1. Sharper finite-sample certificates on the SAME data: betting / e-process confidence intervals and
   confidence sequences for bounded variables (Waudby-Smith & Ramdas, "Estimating means of bounded
   random variables by betting", JRSS-B 2024; Howard–Ramdas–McAuliffe–Sekhon 2021), Bentkus /
   Anderson / KL (Chernoff–Bernoulli) bounds — verify refs. Apply to M01's stored per-sample values
   if present (`bench/methods/M01_reference_mc/*.npz`), else regenerate modest samples. Report the
   width ratio vs Hoeffding and empirical Bernstein and vs the CLT interval, for small-P, mid-P and
   near-1 cells. How many samples does each need for half-width 0.01 and for 10% relative error at
   P ~ 0.003?
2. Rare-escape cells (W = 16, R = 10 and W = 8, R = 10 at short/mid t): (a) evaluate the OUTSIDE
   probability directly (not 1 - inside) so that tiny values keep relative accuracy; (b) importance
   sampling with a tilted disorder law (e.g. squeeze the potentials along a corridor towards the
   boundary, exponential tilting or a mixture proposal) with likelihood-ratio weights — weights are
   unbounded, so say what certificate survives (e.g. bounded-ratio mixture proposals keep a
   Hoeffding-type bound); (c) large-deviation / multicanonical sampling of disorder realisations
   (Hartmann-style) to map the distribution of the single-sample escape probability; (d) splitting.
   What variance reduction at equal work is achieved for P ~ 1e-3 … 1e-6?
3. Conditional (Rao–Blackwell) averaging: integrate one or a few site potentials analytically or by
   exact 1D quadrature (rank-one updates / Krylov recycling) for each sample of the rest. Does the
   variance drop pay for the extra work?
4. Landscape-function (Filoche–Mayboroda) or other cheap per-realisation predictors as control
   variates / stratification variables for the long-time escape; report the correlation with the
   true per-sample escape probability and the resulting gain.
5. Long times: what limits t? Compare exact-locality (cost ~ t^3) with a compact domain plus the
   realisation-wise certified boundary error (M01 used it at W = 16) — at strong disorder the needed
   domain stops growing with t. Push ONE cell as far as the budget allows (W = 16, R = 3, t = 1024?)
   with a valid certificate, and extrapolate the cost of half-width 0.01 at t = 1e3, 1e4 for
   W = 16, 8, 4.
6. Verdict: the realistic frontier of certified sampling — which (W, R, t, accuracy) are reachable
   on a workstation (1 CPU-hour), on a cluster (1e5 CPU-hours), and which are out of reach in
   principle (t = infinity)?

All intervals: state the confidence level and whether pointwise or simultaneous.
