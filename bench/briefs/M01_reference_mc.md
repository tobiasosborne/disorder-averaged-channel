# M01_reference_mc — production reference: direct sampling + polynomial (Chebyshev) propagation with a rigorous error budget

You own the ground-truth numbers that every other method is judged against, AND you evaluate
"brute-force sampling" as a method in its own right.

Compute allowance (exception to SPEC §4): up to **2 single-threaded processes**, **3 CPU-hours total**,
4 GB RAM. Still `nice -n 19`.

Do:
1. Start from `common/anderson.py` (exact-locality Chebyshev: no finite-volume error when the domain
   half-width L >= K/2 + R). Make it fast (numba stencil; shrinking/growing active window since at
   step k only radius min(k, K-k+R) matters; reuse one run per W for all R with init A, since the
   sub-boxes are nested). Write `ROOT/bench/reference/reference.csv` (SPEC §6 schema plus columns
   `n_samples,stderr`) — you are the ONE worker allowed to write that file. Publish a first version
   within ~20 minutes, then refine. Also keep your own copy in your method dir.
2. Rigorous error budget per number, itemised: (a) Chebyshev tail (theorem); (b) finite volume (zero
   by locality, or — to reach longer t at large W — a smaller domain with the a-posteriori Duhamel
   bound ||psi(t) - psi_L(t)|| <= int_0^t ||Gamma psi_L(s)|| ds, Gamma = boundary hopping; you must
   bound the time integral rigorously, not just sample it); (c) floating point (estimate; say what
   would be needed to make it rigorous); (d) statistics: samples lie in [0,1], so Hoeffding and
   empirical-Bernstein (Maurer–Pontil) intervals are rigorous at confidence 1 - delta. Use delta = 1e-3
   per number and state it. Report also the plain CLT standard error.
3. Tier the sample sizes by cost: many samples at short t (cheap), fewer at long t. Core grid for
   init A is mandatory; extended times (128, 256) where affordable (large W via Duhamel domain);
   inits B and C at lower N if budget allows.
4. Study the sampling distribution itself: histograms of the per-sample P_esc at a few (W,R,t);
   heavy tails / bimodality at large W (rare resonances)? This determines how good Bernstein vs
   Hoeffding is and whether relative accuracy at small P_esc is attainable.
5. Cost model: CPU-seconds per sample as a function of (W, t, R); samples needed for absolute error
   eps and for relative error eps; hence total cost to reach (t, eps). Extrapolate to t = 10^3, 10^4.
6. Note the exact symmetry v -> -v (sublattice gauge transformation maps H(v) to -H(-v), leaving
   |<x|e^{-itH}|0>|^2 invariant up to complex conjugation) and any other exact symmetries useful as tests.

Leave t = inf to M02 (ED); but report the largest t at which your numbers are still clearly moving.
