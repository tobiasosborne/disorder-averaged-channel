# M15_path_mc — real-time path-integral / diagrammatic Monte Carlo with the exactly disorder-averaged influence functional

Exact representation (no approximation): expanding both branches of e^{-itH} rho e^{itH} in the hopping,

    E P(x,t) = sum over forward path gamma+ and backward path gamma- from 0 to x (continuous-time
               lattice paths with n+ and n- hops, hop times integrated over the simplex)
               (i)^{n+} (-i)^{n-} prod_y phi( tau_y(gamma+) - tau_y(gamma-) ),

where tau_y(gamma) is the total time path gamma spends on site y and phi(s) = E e^{-i v s}
= sin(W s/2)/(W s/2) is the characteristic function of the on-site potential (sign conventions to be
fixed by you). I.e. static disorder acts as a Feynman–Vernon influence functional that depends only on
the difference of the LOCAL TIMES of the two branches — an infinitely long-memory "bath" that punishes
branches visiting different sites. (In real time the closed-time-path functional is normalised, so no
replicas / SUSY are needed.) Equivalent: diagrammatic expansion in the hopping with exact vertex
averaging.

Do:
1. Derive it carefully, validate on a tiny system by brute force (2–4 sites, compare with direct
   disorder averaging to 1e-6).
2. Build a Monte-Carlo sampler over pairs of paths (continuous-time; sample hop numbers from the
   Poisson-like weight (4t)^n/n!, hop directions uniformly, times uniformly on the simplex; the
   estimator is the signed weight) and estimate P_esc(t) for R = 0, 3. Measure the average sign /
   variance as a function of t and W: quantify the dynamical sign problem (expected: cost
   ~ exp(c t), c ≈ 8 from the hopping, i.e. limited to t <~ 2–3) and whether strong disorder helps
   (phi decays => off-"diagonal" path pairs are suppressed => importance-sample pairs with
   gamma+ ≈ gamma-?).
3. Smarter sampling: (a) importance sampling with |weight|; (b) blocking/partial resummation:
   group path pairs by the set of visited sites; (c) inchworm-type or bold-line resummation ideas —
   feasible? (d) the "diagonal" approximation gamma+ = gamma- (a classical continuous-time random walk!)
   plus corrections: what does the diagonal sector alone give, and is it a controlled approximation in
   any limit (large W? this is the incoherent-hopping limit)?
4. Error status: the MC estimator is unbiased with a rigorous a-priori variance bound (weights are
   bounded), so confidence intervals are rigorous-probabilistic but exponentially expensive in t.
   Report the certified reachable t for eps = 1e-2 within 10 CPU-minutes as a function of W.
5. Deterministic alternative: exact summation of all path pairs up to n+ + n- <= N (overlap with M04:
   keep it small, just enough to validate the sampler).
