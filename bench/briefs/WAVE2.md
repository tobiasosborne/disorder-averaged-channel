# Wave 2 — addendum to SPEC.md (read SPEC.md first; everything there still applies)

Wave 1 (methods M01–M16) is finished. Each has `bench/methods/Mxx_*/REPORT.md` + `results.csv`.
The production reference is `bench/reference/reference.csv` (init A, all grid W and R, t = 0.25 … 256,
rigorous-probabilistic intervals). Use it for comparison; never tune to it and then call the result a prediction.

Wave 2 attacks method families that the literature sweep identified as applicable but which wave 1 did
not try. Several are methods that have NEVER been applied to disorder-averaged dynamics; for those a
clean negative result ("the certificate becomes vacuous at t = …, because …") is as valuable as a
positive one. What we most want to learn from each wave-2 method:

1. Can it give a **two-sided certified interval** for P_esc beyond where wave 1's certificates die?
   Wave-1 certified frontier (deterministic, width <= 1e-3), for orientation:
   - series / hopping expansion (M04): t <~ 0.6–1.2 at R = 0, uniform in W;
   - augmented space / polynomial chaos (M09): t <= 1 (W <= 4), t <= 0.5 (W = 8, 16); vacuous by t = 4;
   - perturbative / master-equation remainders (M05, M08): W t <~ 0.5–1;
   - localisation theorems (M11): all t, but only for W >~ 57–254 (R = 10 … 0);
   - sampling (M01, M10): any cell, but only probabilistic (Hoeffding / empirical Bernstein) and the
     cost grows like t^3 per sample.
   Nothing deterministic exists for W in [1, 16] at t >~ 4.
2. If no certificate: how accurate is it against the reference, by regime (weak W <= 2, mid W = 4,
   strong W = 8, 16; short t <= 1, mid 1 < t <= 16, long t >= 32)? Does its own error indicator
   predict its true error?
3. Cost scaling in t, R, W and accuracy.

Before starting, read the wave-1 reports named in your brief (sections 3, 6, 7 are enough) so that you
build on them instead of repeating them. You may READ any file under `bench/methods/` (e.g. M04's
exact series coefficients) but write only inside your own directory.
Same compute rules as SPEC.md: one single-threaded process, `nice -n 19`, <= 2 GB, <= 10 min per run,
about 1 CPU-hour in total. This is a shared desktop.
