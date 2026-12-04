# M02_ed — exact diagonalisation of finite domains (+ sampling), including t = infinity

Method: sample disorder on a finite domain (Dirichlet and periodic), fully diagonalise, get P_esc(t) for
ALL t at once from the spectral decomposition, and the t = inf value from the eigenfunction-correlator
formula (SPEC §1). This is the workhorse of the physics literature.

We are compute constrained: full ED of an N-site domain costs O(N^3); stay at N <= ~2500 sites
(50 x 50) and modest sample numbers. The point is to characterise limitations, not to push sizes.

Do:
1. Implement dense ED sampling; P_esc(t) on the core + extended grid and t = inf, for a sequence of
   domain sizes L (e.g. half-widths 8, 12, 16, 24). Init A mandatory.
2. Finite-size error is THE issue. (a) For finite t give the rigorous statement: by polynomial
   locality / Lieb–Robinson, the finite-domain result agrees with infinite volume up to an explicitly
   bounded error as long as t <~ c(L - R); compute that bound and show where the ED data become
   untrustworthy for each (W, L). (b) For t = inf there is no a-priori control without a localisation
   bound: study convergence in L empirically, relate to the localisation length, and state for which
   W the t = inf number is credible at feasible L (expect: W = 8, 16 yes; W = 4 marginal; W = 1, 2 no).
   Dirichlet vs periodic difference as an error indicator.
3. Approach to t = inf: how does E P_esc(t) converge to P_esc(inf)? (power law / log? related to
   level-spacing statistics of nearly degenerate localised pairs — Mott resonances). Quantify.
4. Exactness beyond sampling on tiny systems: (i) Bernoulli disorder: exhaustive enumeration of all
   2^N configurations for small N; (ii) uniform disorder: tensor Gauss–Legendre quadrature on a few
   sites. For short t, P is (by the Chebyshev/Taylor argument) nearly a low-degree polynomial in each
   v_x, so quadrature converges super-exponentially and only the few sites inside the "polynomial
   light-cone" matter. How far in t can a deterministic, sampling-free, rigorously-bounded disorder
   average be pushed this way? (Give the scaling; it is a limitation result.)
5. Also evaluate Lanczos/shift-invert partial diagonalisation: is there any use for it here given the
   initial state spans the whole band?
6. Complexity table: cost vs (L, t, eps), memory, and the largest (W, R, t) cell that is trustworthy.
