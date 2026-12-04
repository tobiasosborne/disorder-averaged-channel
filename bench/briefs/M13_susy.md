# M13_susy — supersymmetry method / nonlinear sigma model (with replica and Keldysh as comparison formalisms)

A serious attempt to compute P_esc(t) with the field-theory machinery: Efetov's supersymmetry method
(Efetov 1983, book 1997), Wegner/Schäfer replica sigma model, Keldysh sigma model
(Kamenev–Levchenko), rigorous SUSY (Disertori–Spencer–Zirnbauer; Shcherbina for band matrices).

Do:
1. Exact starting point. Write the exact SUSY (boson + fermion) integral representation of
   E[ G^R(x,0;E+omega/2) G^A(0,x;E-omega/2) ] for the lattice Anderson model; do the on-site disorder
   average exactly (for a general distribution it gives the characteristic function of a supermatrix
   bilinear; Gaussian -> quartic; Cauchy/Lloyd special). **Validate the exact representation
   numerically on a tiny system** (1–2 sites: do the superintegral by reducing to ordinary integrals,
   compare with the directly averaged Green's-function product) so that "SUSY is exact before the
   saddle point" is demonstrated, and so that what is lost afterwards is clear.
2. Saddle point (= SCBA) + gradient expansion => diffusive supersymmetric nonlinear sigma model
   (orthogonal class AI) with bare coupling g0(E) ~ nu(E) D0(E) computed on the lattice. State every
   condition needed (k l >> 1, q l << 1, omega tau << 1) and check them against our grid:
   at which (W, E) is g0 even > 1?
3. Compute from the sigma model the density propagator and hence P(r,t) and P_esc(t):
   (a) leading order (diffuson) = diffusion; (b) one-loop weak-localisation correction in the time
   domain; (c) two-loop / RG-improved (beta function of the orthogonal class,
   beta(g) = -1/(2 pi^2 g)·[…] in your normalisation — derive and state the convention), giving the
   localisation length xi ~ l exp(c g0) and a scale-dependent D; (d) the known non-perturbative
   long-time results in 2D (anomalously localised states: log-normal long-time tails of relaxation,
   Altshuler–Kravtsov–Lerner 1991; Muzykantskii–Khmelnitskii 1995; Fal'ko–Efetov 1995; Mirlin's
   review Phys. Rep. 326 (2000)) — what do they predict for the long-time tail of our escape/return
   probability, and for which window of t? Integrate over the energy distribution of delta_0.
4. Evaluate numerically on the grid and compare with the reference. Expect it to be meaningful only
   for W in {1, 2} (maybe 4) and R = 10, t >> tau; show the failure elsewhere and explain it
   (lattice-scale observable, ballistic short-time regime, strong disorder: g0 < 1).
5. Non-perturbative options: is there anything exactly computable in 2D? (0D sigma model -> RMT
   return probability; quasi-1D: Efetov–Larkin transfer-matrix solution; H^{2|2} model and its
   exact relation to the vertex-reinforced jump process (Sabot–Tarrès) which CAN be simulated in 2D
   without a sign problem — it is a toy for the Anderson problem, not equal to it.) If cheap, do one
   small non-perturbative computation and say what it teaches.
6. Error status: the exact representation is rigorous; everything after the saddle point is an
   asymptotic expansion in 1/g with no error bound. What rigorous SUSY results exist that bound
   two-point functions (DSZ 2010 for H^{2|2} in 3D; band matrices) and do any apply to 2D lattice
   Anderson dynamics? Also explain: in real time the Keldysh/closed-time-path functional is normalised
   (Z = 1), so quenched averaging needs neither replicas nor SUSY — relate this to the exact
   path-sum/influence-functional representation of the averaged channel.
