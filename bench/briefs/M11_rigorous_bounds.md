# M11_rigorous_bounds — the tightest two-sided envelope obtainable from THEOREMS with explicit constants

Assemble, with fully explicit constants and numerically evaluated, every rigorous inequality that
constrains P_esc(t; W, R) for our model, and plot the certified envelope [lower(t), upper(t)] against
the reference. No sampling in the bounds themselves (sampling only for comparison).

Candidates (find more):
1. Short times — Lieb–Robinson / path-counting: |<x|e^{-itH}|0>| <= sum_{n >= |x|_1} (stuff) t^n/n!,
   uniform in the disorder, giving P_esc(t) <= explicit function; improved versions. Also exact
   lower-order Taylor terms with remainder (coordinate with what M04 does only by reading its
   REPORT if present; do not duplicate their enumeration — a low-order closed form is enough).
2. All times, large disorder — dynamical localisation via the fractional-moment method
   (Aizenman–Molchanov 1993; Aizenman 1994; Aizenman–Schenker–Friedrich–Hundertmark 2001;
   Aizenman–Warzel, "Random Operators", 2015): E|G(x,y;z)|^s <= C e^{-mu|x-y|} for W > W_s, and the
   eigenfunction-correlator bound E sup_t |<y|e^{-itH}|x>| <= C' e^{-mu' |x-y|}. Work out the constants
   for the uniform distribution on Z^2 (a-priori fractional-moment bound, decoupling constant, the
   optimal s), the explicit threshold W_s, and the resulting bound
   P_esc(t) <= sum_{y not in box} E sup_t |<y|e^{-itH}|0>|^2 <= … . Evaluate for grid W and — because
   the bound is likely vacuous at W = 16 — also for W in {32, 64, 128, 256, 1024}: at which W does a
   theorem first give P_esc(t) <= 0.5 for all t at R = 0, 3, 10? Compare with the true values
   (use `anderson.py`). Cite Schenker, "How large is large? Estimating the critical disorder for the
   Anderson model" (2015) for the best known thresholds (verify).
3. Computer-assisted route: finite-volume localisation criteria (ASFH 2001; multiscale initial-scale
   estimates, Germinet–Klein) — what would have to be verified numerically, with what rigour
   (interval arithmetic + exact averaging vs Monte Carlo), to certify localisation at W = 8 or 16?
   Estimate feasibility; do a toy version if cheap.
4. Rigorous LOWER bounds on P_esc at long times (the particle must leak at least this much): e.g.
   from explicitly bounded resonance events (two-site resonant pairs with isolated surroundings),
   or from time-averaged quantities. And lower bounds on the return probability such as Jensen:
   E|<0|e^{-itH}|0>|^2 >= |E<0|e^{-itH}|0>|^2 = |int e^{-itE} dN(E)|^2 (N = integrated DOS).
5. Weak disorder — what do the theorems give? (Kinetic-limit theorems have no explicit constants;
   Guarneri/Combes/Last-type lower bounds on transport need spectral continuity which fails here.)
   State clearly the regime where NO rigorous non-trivial bound is currently available
   (expected: W <~ O(10), t >~ O(1)) — this "rigour gap" is a key output.

Every bound must be stated as a precise inequality with its hypothesis and source, and flagged
`rigorous` only if every constant is justified. Derivations go in REPORT.md.
