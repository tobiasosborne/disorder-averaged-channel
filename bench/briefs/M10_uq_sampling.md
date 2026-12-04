# M10_uq_sampling — uncertainty-quantification technology for the disorder integral: QMC, multilevel MC, sparse grids, control variates, stratification / importance sampling

Viewpoint: for fixed t, P_esc(t) is (up to a rigorously bounded Chebyshev tail) a polynomial in the
finitely many v_x inside the polynomial light cone, i.e. a smooth integrand over a high-dimensional
cube [-W/2, W/2]^d. Plain Monte Carlo gives the rigorous-probabilistic Hoeffding/Bernstein error
~ N^{-1/2}. Can modern UQ do better, and what kind of error statement survives?

Evaluate, on a few representative cells (e.g. (W,R,t) = (2,3,8), (4,3,16), (8,0,32), (16,0,64),
(16,3,64)) with equal-work comparisons against plain MC (work = number of H applications):
1. Randomised quasi-Monte Carlo (scrambled Sobol', randomly shifted rank-1 lattice rules), with the
   variables ordered by distance from the origin (anisotropy = decreasing importance). Observed
   convergence rate; error estimation from independent randomisations (CLT-type, not rigorous);
   effective dimension (ANOVA / Sobol' indices by pick-freeze) as a function of (W, t).
   What do the rigorous QMC theories (weighted spaces, Kuo–Schwab–Sloan-type analyses for random PDEs)
   require, and are the weights summable here?
2. Multilevel Monte Carlo: levels = spatial truncation radius and/or Chebyshev order / time; coupling
   by using the same disorder. Variance decay across levels and total-work gain.
3. Control variates: e.g. the exactly averaged second-order perturbative functional, a small-cluster
   functional, or a low-order polynomial surrogate whose mean is known exactly.
4. Stratification / importance sampling for the strong-disorder regime, where P_esc is small and
   dominated by rare near-resonant configurations (|v_0 - v_neighbour| <~ 1): stratify on local
   resonance variables; variance reduction for RELATIVE accuracy.
5. Sparse-grid / stochastic collocation (Smolyak, anisotropic) at short t where the effective dimension
   is small: deterministic error indicators; where does the curse of dimensionality bite?
6. Exact symmetries as free variance reduction or tests: v -> -v leaves the observable invariant
   (so antithetic sign flips give nothing — verify), lattice point-group symmetries.

Deliver: variance-reduction factors / convergence-rate table per technique and regime, and a clear
statement of which techniques keep a rigorous(-probabilistic) error guarantee and which only give
estimates. Keep sample sizes modest (compute rules!).
