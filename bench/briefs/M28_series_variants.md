# M28_series_variants — untried variants of the series / projection / two-time approaches

Context. The coverage audit of the literature database flagged four medium-priority approaches that
are close relatives of wave-1 methods but contain a distinct ingredient nobody ran. This worker
closes them. Each sub-task is small; do all four, at modest depth, and be quantitative about whether
the extra ingredient changes the wave-1 verdict.

A. Diagrammatic Monte Carlo of the disorder-averaged series (Prokof'ev–Svistunov-type sampling; for
   disorder: e.g. "diagrammatic Monte Carlo for disordered systems" — verify refs). M04 enumerated the
   averaged Taylor / hopping series EXACTLY to order 22–34 (cost x14–16 per two orders); M15 sampled
   real-time paths and found an exponential sign problem. Untried: stochastic sampling of the series
   terms to much higher order (in t, in hopping, or in W with dressed propagators), with
   order-by-order sign/variance diagnostics. Question: does sampling extend the usable time window
   beyond M04's t ~ 0.6–1.2 at fixed cost, or does the average sign collapse at the same place?
   Measure average sign vs order and vs t for W in {1, 4, 16}, R = 0.

B. Renormalised Duhamel expansion with a certified stopping rule (the structure behind the
   Erdős–Salmhofer–Yau proofs: expand in the potential around a self-energy-dressed free propagator,
   stop the expansion on a combinatorial criterion, bound the remainder by unitarity). M05 did the
   BARE Dyson series with remainder (W t)^{n+2}/[2 (n+2)!]; M06 did the infinite ladder resummation
   without a bound. Untried: dressed propagators + rigorous remainder. Does dressing enlarge the
   certified window W t <~ 0.5–1.5? Implement at second and fourth order with the remainder bounded
   honestly (state clearly which steps are rigorous).

C. Correlated projection superoperators for static disorder (Breuer, Gemmer & Michel, PRE 73, 016139
   (2006); Fischer & Breuer, PRA 76, 052119 (2007); Hilbert-space average method, Gemmer–Michel).
   M08's TCL2/NZ2 used the plain ensemble-average projector and broke down at W t ~ 1 with loss of
   positivity. Untried: a projector that keeps correlations with a coarse-grained label of the
   disorder (e.g. the potential of the origin and its neighbours binned into m classes, or energy
   shells). Implement TCL2 with such a projector for R = 0, 3 and compare with M08 against the
   reference: is the secular breakdown delayed?

D. Two-time Kadanoff–Baym equations with the self-consistent Born (and, if cheap, T-matrix/CPA)
   self-energy solved directly in time, and the generalised Kadanoff–Baym ansatz (Lipavský–Špička–
   Velický). M06 solved the equivalent conserving approximation in frequency space. Untried: the
   direct two-time solution. Check it reproduces M06 (`bench/methods/M06_cpa_ladder/`) and report
   whether the time-domain formulation offers any error handle that the frequency one does not;
   test the GKBA's additional error.

For each of A–D: results on the grid where meaningful, error vs reference by regime, any bound, cost,
and a one-paragraph verdict "changes / does not change the wave-1 picture, because …".
Read first: M04, M05, M06, M08, M15 reports (sections 3, 6, 7).
