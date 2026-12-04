# M22_infinite_time — the t -> infinity limit and the approach to it: scaling, asymptotic laws, extrapolation

Context. The benchmark's weakest spot is long and infinite time at intermediate disorder. Facts so far:
* M02 (finite-box ED, read its REPORT sections 4, 6): the diagonal-ensemble plateau P_esc(inf) is
  stable in box size only at W = 16 (R = 0: 0.722 +- 0.035; R = 3: 0.147 +- 0.021; R = 10: 0.008 +- 0.003).
  At W = 8 it still moves (R = 10: 0.218 -> 0.304 from L = 16 to L = 24; R = 3: 0.633 -> 0.664);
  at W <= 4 the box sizes reached are hopeless (drift 0.2).
* M01 (reference): at W = 4, R = 10 the escape probability is still rising between t = 64 and 128
  (+0.111, interval [0.025, 0.197]); at W = 16, R = 10, t = 256 it is 0.0026.
* M12 (self-consistent theory): t = inf at W = 8, R = 10 is 0.08 or 0.40 depending on calibration.
* M14 (strong disorder): cluster expansions for P_esc(inf) converge only for W >= 32.
* M02 saw the deficit P_esc(inf) - P_esc(t) at W = 8, R = 10 decay roughly like 1/t for t = 64…256
  on an L = 24 box — uncontrolled.
No method gives a controlled value of P_esc(inf; W, R) for W <= 8, and nobody has a law for the approach.

Tasks
1. Bigger boxes, smarter: P_in(inf) = E sum_E |psi_E(0)|^2 sum_{x in box} |psi_E(x)|^2 needs only
   eigenvectors with weight at the origin. Use whatever reaches the largest L within the compute
   rules (dense ED up to a few thousand sites, shift-invert / filtered Lanczos, or long-time Cesàro
   averages of exact-locality Chebyshev propagation with a rigorous statement of what a finite-T
   average bounds). Push the W = 8 plateaus (R = 0, 3, 10) to convergence in L if possible, with
   matched-disorder differences between sizes; report honestly if not.
2. One-parameter scaling as a predictive tool: test whether P_esc(inf; W, R) collapses onto a single
   function of R / xi(W) (xi from M12's transfer-matrix data or your own; note the energy average —
   the initial site populates the whole band, xi depends on E; say how you handle it). Calibrate the
   scaling function where the plateau IS controlled (W = 16, 12, 10, extra R values are cheap) and
   PREDICT W = 8 and W = 4 at R = 3, 10, with an uncertainty from the collapse quality. Then compare
   the W = 8 prediction with task 1. This is the best "known physics" answer to the hardest cells —
   quantify how much one should trust it.
3. Approach to the plateau: derive / collect the theoretical long-time laws — Mott resonant pairs
   (hybridisation at distance r ~ xi log(t) gives corrections ~ log^d(t)/t to return-type quantities;
   cf. Mott's formula for the ac conductivity sigma(w) ~ w^2 log^{d+1}(1/w), and the rigorous
   Klein–Lenoble–Müller bound, Ann. Math. 166 (2007)); weak disorder: diffusion with weak-localisation
   slowing down, log-normal long-time tails from anomalously localised states (Altshuler–Kravtsov–
   Lerner; Muzykantskii–Khmelnitskii; Mirlin's review Phys. Rep. 326 (2000)). Verify references.
   Fit the forms to M01's reference data (t <= 64…256) and to your own long-time data; can any of
   them extrapolate t = 64…256 data to the plateau found in task 1 at W = 16 and 8? Give the
   extrapolated P_esc(inf) with honest uncertainty and test it out-of-sample (fit on t <= 64,
   predict t = 256 where the reference has it).
4. Open-box cross-check (optional if budget allows): resonance widths of the box coupled to its
   exterior (complex eigenvalues of the box Hamiltonian with the exterior's exact or absorbing
   self-energy); the distribution of small widths controls the late-time survival. Does it agree
   with the fitted law in task 3?
5. Deliver: a table P_esc(inf; W, R) for W in {4, 8, 16}, R in {0, 3, 10} with, for each number, the
   method that produced it, an uncertainty, and a grade: controlled / plausible / guess. No interval
   may be labelled rigorous unless it is.

Read first: M02 (essential), M12, M14, M11 (Cesàro lower bounds), M01.
