# M29_stochastic_integral — the Kurečić–Osborne stochastic-integral representation of disorder-averaged dynamics

Paper: I. Kurečić and T. J. Osborne, "Stochastic integral representation for the dynamics of
disordered systems", Phys. Rev. A 107, 042213 (2023), arXiv:1809.04341. Abstract: "The dynamics of
interacting quantum systems in the presence of disorder is studied and an exact representation for
disorder-averaged quantities via Ito stochastic calculus is obtained. The stochastic integral
representation affords many advantages, including amenability to analytic approximation,
applicability to interacting systems, and compatibility with existing tensor network methods. The
integral may be expanded to produce a series of approximations, the first of which already includes
all diffusive corrections and, further, is manifestly completely positive. The addition of
fluctuations leads to a convergent series of systematic corrections. As examples, expressions for
the density of states, spectral form factor, and out-of-time-order correlators for the Anderson
model are obtained."

This method was missed by the literature sweep and by all earlier workers. It is an EXACT
channel-level representation whose leading approximation is completely positive — exactly the
property the master-equation approaches (M08: TCL2 / NZ2) lose at W t ~ 1. Give it a full, careful,
faithful implementation. FIRST obtain and read the paper in full (https://arxiv.org/abs/1809.04341 ;
the TeX source is at https://arxiv.org/e-print/1809.04341 — put downloads in their own
sub-directory `paper/`). Implement what the paper actually says, not a guess from the abstract;
quote equation numbers in your report.

Tasks
1. Restate the representation for our problem: single particle on Z^2, on-site disorder, observable
   P_esc(t; W, R), init A. Which disorder laws does the construction cover? If it needs Gaussian
   disorder, use the SPEC's secondary distribution N(0, W^2/12) and generate your own Gaussian
   reference with `bench/common/anderson.py` (`dist="gaussian"`); ALSO state precisely whether and
   how uniform disorder can be handled (e.g. as a different driving process), and do it if possible —
   the main grid is uniform. Report results for both where available, clearly labelled in `dist`.
2. Leading approximation ("includes all diffusive corrections, manifestly completely positive"):
   derive its explicit form for our model, implement it, verify complete positivity and trace
   preservation numerically, and compute P_esc on the grid (R = 0, 3, 10; all W; t up to 64, and 256
   where affordable). Which Taylor order in t, and which order in W, does it reproduce exactly?
   Relate it to M06 (CPA + ladder), M07 (Boltzmann), M08 (TCL2/NZ2) — is it the same as one of
   them, or genuinely different?
3. Fluctuation corrections: implement the first correction (and the second if affordable). Measure
   the convergence of the series at fixed (W, t): how many terms for 1e-2 and 1e-3, as a function of
   W t and t? Does the corrected series reproduce LOCALISATION (bounded escape at W = 8, 16, long t),
   which no weak-disorder method in the benchmark does?
4. Error control: the abstract says the series is convergent. Is there an explicit remainder bound
   for the truncated series (in the paper, or derivable — e.g. from Itô isometry / hypercontractive
   or Wiener-chaos norm estimates)? If yes, evaluate it and report certified intervals with the
   window in which they are non-vacuous; compare with the wave-1 certified frontier in WAVE2.md.
   If no, say exactly what is missing, and use the size of the last computed term as an
   a-posteriori indicator, testing it against the true error.
5. Direct stochastic evaluation: if the representation can be sampled (SDE simulation), do that as
   a second variant; variance vs t (is there a sign/phase problem like M15's?), cost, and comparison
   with plain disorder sampling (M01).
6. Tensor-network compatibility (claimed in the abstract): describe concretely how it would be
   exploited here and how it relates to M20 / M27; implement only if cheap.
7. Regime table and verdict: trustable regime by (weak / mid / strong W) x (short / mid / long t);
   cost scaling; what a rigorous version would need.

Read first: the paper (essential); then M08, M06, M09, M15 reports (sections 3, 6, 7).

## The real target: the regime that defeats every other method

After tasks 1–4 establish a validated implementation, spend the larger part of your effort here.
The benchmark has identified a regime where everything else fails:
* CERTIFICATION: no deterministic two-sided bound survives past t ~ 1–4 for any W in [1, 16]
  (series, augmented space, perturbative remainders all go vacuous); localisation theorems need
  W >~ 57–254.
* ACCURACY without sampling: at strong-but-not-extreme disorder, long times and a box bigger than
  one site, the best non-sampling method is off by 0.05–0.10:

      cell (uniform disorder, init A)     reference P_esc     best non-sampling |error|
      W = 8,  R = 3,  t = 64              0.591               0.06
      W = 8,  R = 10, t = 64              0.132               0.05
      W = 16, R = 3,  t = 64              0.133               0.10
      W = 16, R = 0,  t = 64              0.700               0.05
      W = 4,  R = 10, t = 64              0.651               0.009   (easier, for contrast)

  Weak-disorder theories (kinetic, CPA + ladder, sigma model, self-consistent theory) have no or only
  qualitative localisation; strong-disorder expansions need W of several tens.
* t = INFINITY at W = 4–8 is uncontrolled even by brute force (finite-box ED at W = 8, R = 10 moves
  from 0.22 to 0.30 between the two largest boxes).

Questions to answer, in order of value:
(a) Can the stochastic-integral series (leading term + fluctuation corrections, or a resummation /
    self-consistent closure of it that you devise, or its tensor-network / sampled evaluation) get
    within 0.01 of the reference in the five cells above? Report every attempt, including failures.
(b) Because the representation is exact and the leading term is completely positive, is there a
    route to a TWO-SIDED BOUND at t >~ 4 that the other methods lack — e.g. a remainder controlled by
    Itô isometry, by complete positivity / contractivity of the leading semigroup, or by a
    variational (upper/lower) principle? Even a non-vacuous certified interval at W = 4, R = 3,
    t = 4 (reference 0.563; everything else is vacuous there) would be a first.
(c) Does anything in the representation survive t -> infinity (a stationary equation for the
    plateau P_esc(inf; W, R))?
You are encouraged to extend the paper's ideas — new closures, new ways to organise the fluctuation
expansion, hybrid schemes with other benchmark methods — as long as every step is stated, tested
against the reference, and honestly labelled (exact / controlled / heuristic). Do not tune on the
reference and then call it a prediction.
