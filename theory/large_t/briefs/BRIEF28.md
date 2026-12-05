# BRIEF 28: does the plateau have a spatial rate on the square lattice? The annealed joining estimate

Read `COMMON3.md` first. Report: `theory/large_t/REPORT28.md`; scratch: `theory/large_t/scratch28/`.

## State (refereed: REVIEW12, REVIEW19, REVIEW22)
Q_d(∞) is the plateau of the half-plane population at distance d on ℤ²; r_− ≤ r_+ are the lower and upper limits
of −(1/d) log Q_d(∞); r^A_0 is the zero-width limit of the Abel rate (`a-abel-rate`, `a-width`).
- For ℓ ≥ 1024: −log b_* − 20ς/(m+2) ≤ r_− ≤ r_+ ≤ r^A_0 ≤ −log b_* + 12ς/ℓ, b_* = 4Mhℓ, ς = log ℓ, m = ⌊ℓ/1024⌋
  (`r-enclosure`; REPORT22, REVIEW22). So the three numbers agree up to O(log ℓ/ℓ). They are not known to agree
  at any fixed h.
- `r-seam`: a sample-uniform planting of a seam fails (two slabs with incompatible energy bands).
  `r-joining`: a uniform o(i+j) joining cost does not force a rate; the ANNEALED estimate
      Q_{i+j}(∞) ≥ (2+i+j)^{−C(h)} Q_i(∞) Q_j(∞)   for all i, j ≥ 1                                  (J)
  would give r_− = r_+ with r_+ ≤ −log Q_k(∞)/k + 6C(h)/√k. (J) is a hypothesis.
- `r-variational`, `r-gap`: variational formulas for r_+, r^A_0 and their difference; a paired-residue
  hypothesis that would force a positive gap r^A_0 − r_+.
- On the chain the rate exists at every h (`u-rate`), by an exact positive transfer operator; `u-obstruction`
  and REPORT22 section 6 step 6 say where that proof stops on the lattice (the Schur complement creates links
  between non-adjacent sites of the segment). On strips of finite width the rate exists at every h (REPORT21,
  REVIEW21; nodes `q-rate`, `q-abel` if present, else the report and the review are the source), by a transfer
  on the quotient of a finite-dimensional cone; the constants are not uniform in the width.
Read REPORT22, REVIEW22, REPORT19, REVIEW19, REPORT12, REVIEW12, REPORT21 sections 3 to 9 and REVIEW21 in full.

## The question
Prove (J), or a weaker annealed supermultiplicativity that still forces r_− = r_+, at fixed h in some explicit
range (small h is fine: ℓ ≥ 1024, or smaller h still), or prove that r_− < r_+ is possible / that (J) fails, or
reduce the existence of the rate to one explicit estimate that is strictly weaker than (J) and say why it is
within reach. Then, if the rate exists: is it r^A_0?

## Targets
A. **The annealed mechanism.** Q_d(∞) = E Σ_λ |ψ_λ(o)|² ‖1_{half-plane at d} ψ_λ‖² is an annealed quantity: one
   may pay for a rare event. REPORT22 section 9 says what an annealed argument could exploit: the probability
   that the two slabs carry their endpoint weight at a common energy. Make this exact. Candidate route: write
   Q_d as an integral over the energy E of a marked density (`g-marked`, `f-measure`: after rank-one averaging
   in one potential the plateau is ∫ dE of an expectation at fixed real energy). At FIXED E, is the marked
   density supermultiplicative up to polynomial factors? (At fixed energy the two slabs are automatically at a
   common energy; the seam counterexample of `r-seam` uses different energies in the two slabs.) If
   q_d(E) ≥ poly^{−1} q_i(E) q_j(E) holds uniformly on an energy window that carries a fixed polynomial fraction
   of each Q_i, then Laplace's method in E gives (J) up to the entropy of the energy window. State and prove the
   fixed-energy inequality that is true (with the surgery at the seam done by resampling a column, or a block of
   columns, and the cost counted in the annealed sense), or find the obstruction at fixed energy.
B. **Is the rate a minimum over energies?** On strips r_W(h) = −log max_E λ(E) (REVIEW21). Prove on ℤ² the
   analogue in the form that survives: a fixed-energy rate r(E) exists (subadditivity at fixed energy for a
   suitable fixed-energy functional: a Green-function fractional moment, or the marked density), and
   r_± are bracketed by inf_E of fixed-energy quantities. Which fixed-energy functional is both
   super- and sub-multiplicative up to subexponential factors? The Abel rate is already a minimum over energies
   of a subadditive functional (`a-abel-rate`): compare, and say exactly which exchange of limits remains.
C. **Width to infinity.** For the strip of width W the rate r_W(h) exists. Is r_W(h) monotone or convergent in W
   at fixed small h, with a limit that is r_+ or r_−? (`q-lattice` compares strip and lattice plateaux at
   h ≤ 20/237 at fixed d.) A proof that lim_W r_W exists and equals both r_− and r_+ would settle the question
   by a different route: say what uniformity in W is needed and whether it can be had in the range ℓ ≥ 1024,
   where the lattice enclosure has width O(log ℓ/ℓ) (so it is enough to control the strip rates to that
   precision, uniformly in W, plus a monotonicity).
D. **If a route closes, record it** as an obstruction with a proof or a counterexample (two-dimensional
   constructions only; no two- or three-site systems except as labelled checks of algebra).

A proof of existence of the rate at fixed h on ℤ² in any explicit range is the main prize. A proved reduction to
a single fixed-energy inequality, stated exactly, is an acceptable end point.
