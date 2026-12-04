# M14_strong_disorder — strong-disorder expansions: locator / resonant-cluster theory and (numerical) linked-cluster expansions with exact averaging

Regime W >> 1 (grid: W = 8, 16; also study W = 32, 64 to see asymptotics). The particle mostly stays
put; escape is dominated by rare resonances.

Do:
1. Resonant-pair (two-site) theory for R = 0: P_esc(t) ≈ 4 E_Delta[ (4/(Delta^2+4)) sin^2( sqrt(Delta^2+4) t/2 ) ]
   with Delta = v_0 - v_1 triangular on [-W, W]; closed forms / asymptotics: t = inf value
   ~ c/W with log corrections, and the approach to it. Compare with the reference. Then systematic
   improvement: 3-, 4-, … site clusters; box R > 0: escape through the boundary via resonances
   between boundary-adjacent pairs and longer-range (higher-order, smaller-gap) resonances; contribution
   of n-th order resonances scales as (c/W)^n times combinatorial factors — get the structure
   (Anderson 1958 locator expansion; forward-scattering approximation).
2. Numerical linked-cluster expansion (NLCE; Rigol–Bryant–Singh 2006; disorder-averaged NLCE with
   exact averaging: Tang–Khatami–Rigol 2015 — verify): define the observable as a sum over connected
   clusters containing the origin, with weights by inclusion–exclusion; average each cluster's
   contribution exactly (deterministic quadrature for small clusters) or by cheap MC. Alternatively the
   simpler "ball expansion": P^{(n)} = exact averaged result on the ball of radius n, differences
   Delta_n = P^{(n)} - P^{(n-1)}. Study the decay of the terms with order for each (W, t): the
   convergence rate is controlled by localisation (xi) at long times and by Lieb–Robinson at short
   times.
3. Error control: (a) at finite t the truncation error of the ball/cluster expansion is rigorously
   bounded by polynomial locality (short times) — compute; (b) at all times one would need a
   dynamical-localisation bound with explicit constants (see M11's topic; just state the connection);
   (c) a-posteriori estimate from the geometric decay of successive terms — indicator, not proof.
4. Hopping-perturbation theory in the energy domain diverges at second order because of
   small denominators 1/(v_x - v_y) (resonances): show how the time-domain / degenerate-perturbation
   treatment regularises this, and what the true small parameter is (1/W, with logs).
5. Deliver P_esc(t) for W in {8, 16, 32, 64} x R in {0, 3} x core times and t = inf, with error
   indicators; and the asymptotic formula in 1/W with its measured accuracy.
