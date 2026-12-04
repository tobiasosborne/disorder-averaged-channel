# M23_fv_localisation — computer-assisted finite-volume localisation criteria: an all-time bound at W = 8, 16?

Context. M11 (read `bench/methods/M11_rigorous_bounds/REPORT.md`, especially "Computer-assisted
finite-volume criteria") proved all-time bounds on P_esc from the fractional-moment method, but only
for W >~ 57 (R = 10) to 254 (R = 0), and evaluated the Aizenman–Schenker–Friedrich–Hundertmark (ASFH,
Commun. Math. Phys. 224, 219 (2001)) finite-volume criterion only for a single site and a dimer:
criterion values 96 / 48 (singleton) and ~147 / ~68 (dimer) at W = 8 / 16 where < 1 is required.
The ASFH theorem says: if for SOME finite box the criterion expression is < 1 for all energies in a
spectral interval, then fractional moments decay exponentially there, with dynamical localisation
and explicit constants. For W = 16 the localisation length is a few lattice spacings, so the criterion
SHOULD become true at a moderate box size L. Nobody has evaluated it. This is the most promising
route to a certified bound on P_esc at long/infinite time in the benchmark window, so do it carefully.

Tasks
1. State the criterion precisely for our model (ASFH Thm 1.1 / 1.2 and whichever improved variants
   exist — e.g. Schenker, "How large is large? Estimating the critical disorder for the Anderson
   model", Lett. Math. Phys. 105 (2015); verify) with all constants for uniform disorder, 0 < s < 1,
   taking the constants M11 derived as a starting point and checking them.
2. Evaluate the criterion expression numerically as a function of box size L (as large as the budget
   allows: sparse direct solves for G(0, u; E) on the boundary, many disorder samples) over an energy
   grid covering the whole spectrum [-(4 + W/2), 4 + W/2], for W = 16, 8 (and 32, 4 as controls),
   optimising over s. Report: the smallest L at which the estimated criterion is < 1 for all grid
   energies (if any), with statistical confidence intervals. Fractional moments of resolvents are
   heavy-tailed: use the conditional (rank-one / rank-two resampling) exact integration over one or
   two site potentials to tame the variance, and say exactly what is averaged analytically.
3. Rigour ledger: what is proven vs estimated? Grade the result `rigorous-probabilistic` only if you
   have a valid concentration bound for the sampled averages (bounded or analytically integrated
   integrands), AND a continuity argument in E between grid points (Lipschitz bound in E for the
   fractional moment at fixed L, or complex-energy / Hölder argument). Otherwise
   `a-posteriori-estimate`. Say what remains to turn it into a theorem.
4. Consequence for the benchmark quantity: with the decay rate mu and prefactor that the criterion
   yields, evaluate the resulting upper bound P_esc(t) <= B(W, R) for all t (R = 0, 3, 10) via the
   eigenfunction-correlator bound (as M11 did at large W). Is it non-vacuous? Compare with the
   reference values at t = 64, 256 (W = 16: 0.70, 0.13, 0.003 for R = 0, 3, 10; W = 8: 0.93, 0.59, 0.13).
   Even a bound of 0.5 at W = 16, R = 10 for all t would be new.
5. Scaling: how does the minimal L grow as W decreases (expected ~ localisation length times a large
   log factor)? Extrapolate the cost of certifying W = 8 and W = 4.

Read first: M11 (essential), M12 (localisation lengths from the transfer matrix), M02.
