# M08_tcl_master — open-system view: Nakajima–Zwanzig / time-convolutionless master equations for the disorder-averaged state

The disorder average is a projection P rho = E[rho] on the space of (realisation-indexed) states, so the
averaged state obeys an exact, non-Markovian, generalised master equation (Nakajima–Zwanzig, with a
memory kernel) or its time-local form (TCL), whose generators have perturbative expansions in the
disorder strength in terms of ordered cumulants (van Kampen; Kubo). Canonical modern reference for
exactly this viewpoint: Kropf, Gneiting, Buchleitner, "Effective dynamics of disordered quantum
systems", PRX 6, 031023 (2016); also Gneiting et al. on "disorder-dressed" evolution / perturbative
master equations for disorder ensembles (verify exact titles yourself).

Do:
1. Derive TCL2 (and NZ2) for the single-particle density matrix rho(x,y) of our model with
   H0 = hopping, V = disorder: K2(t) rho = -(W^2/12) int_0^t ds sum_x [n_x, [n_x(-s), rho]] in the
   appropriate picture. Exploit translation covariance of the averaged channel: it is block diagonal
   in the centre-of-mass quasi-momentum q, each block acting on the relative coordinate.
   Solve numerically and compute P_esc(t) on the grid.
2. TCL4 (needs kappa_4 = -W^4/120 as well as the Gaussian pairings) if feasible; else cost estimate.
3. Compare TCL2 vs NZ2 vs bare 2nd-order PT (they agree to O(W^2) but resum differently) against the
   reference. Which one stays physical (complete positivity, trace, P in [0,1]) and for how long?
   Static disorder = infinite bath memory: the TCL generator does not converge to a constant at long
   times — show what happens (secular growth? singular generator when the map becomes non-invertible?).
4. Structure theory: the exact averaged channel E_t is a mixed-unitary (random-unitary) channel, hence
   unital and completely positive, but (E_t)_{t>=0} is NOT a semigroup and is in general not
   CP-divisible. Quantify the non-Markovianity for a small instance (e.g. a few sites exactly).
5. Error status: is there a rigorous bound on || E_t - E_t^{TCL2n} ||? (Known convergence radius
   results for TCL expansions are of the form t ||V|| < const.) State what is proven and compute the
   resulting certified window, vs the empirical accuracy window.
