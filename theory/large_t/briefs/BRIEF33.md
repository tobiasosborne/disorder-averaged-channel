# BRIEF 33: strips of finite width: the lower bound on the time scale, and the profile

Read `COMMON3.md` first. Report: `theory/large_t/REPORT33.md`; scratch: `theory/large_t/scratch33/`.

## State
- Chain (W = 1), every h > 0 (REPORT27, accepted by two referees: REVIEW27, REVIEW27b; rows ch-*): two-sided
  bounds c√d ≤ log(JT_f(d)) ≤ (C+1)√d; Q_d(∞) ∼ 𝔠_h β^{d−1} d^{−2}; the joint limit law of energy and range of the
  marked level; the profile log(JT_f(d))/(s_h√d) → F^{−1}(f), F the law of the range of a Brownian bridge.
  The proof: volume-uniform fractional moments of the leads (ch-leads), a local limit theorem with exact
  endpoint for the critical angular walk and the softly killed walk (ch-local), the comparison of positive-width
  with real marks through common real continuants and a shear estimate (ch-shear), a moment (Tauberian) step.
- Strips of width W ≥ 2, every h > 0 (REPORT21, REVIEW21; nodes q-*): the rate r_W = −log Λ exists, Λ the top
  eigenvalue of a real transfer on a quotient, continuous, simple, the only peripheral eigenvalue (q-rate);
  polynomial floor at the exact base and the upper bound log(JT_f(d)) ≤ log h + 34 H_+, H_+ = O(√(d log d))
  (q-crossing); under the annealed squared-mark law the nearest-level distance lies between e^{−d^γ} and
  e^{−d^α}, α < 1/2 < γ (q-gap); the lower bound liminf log log(JT_f)/log d ≥ 1/2 is proved ONLY as an
  implication from the signed complementary-projection estimate (43) of REPORT21, which is not proved
  (q-reduction); width-two obstructions to the chain's scalar arguments (q-ladder): a bounded marked trajectory
  with transfer norm growing like [(3+√5)/2]^n, two marked modes with a small gap and nonvanishing mark, long
  links after row elimination.
Read REPORT21, REVIEW21, REPORT27, REVIEW27, REVIEW27b in full, and the node files named.

## Targets (in order)
A. **The lower bound on strips.** Prove log(JT_f(d)) ≥ c√d (or ≥ c√(d/log d), or the exponent 1/2 in the
   liminf sense) for every fixed W ≥ 2 and h > 0, with explicit constants depending on W and h. Either prove
   (43), or go round it: on the chain the lower bound came from the deep comparison (a shear estimate that
   charges the event "range ≥ H_*" a factor η^{−1}e^{−2H_*}). What is the analogue for 2W × 2W symplectic
   transfer matrices: which functional of the trajectory plays the role of the range (the log of the ratio
   between the largest and the smallest of the top-W singular directions along the path? the q-gap "range" of
   the left quotient log stretch?), and does a shear or a unipotent perturbation of one column give the same
   factor? State and prove what is true.
B. **Removing the logarithm from the upper bound.** The chain needed a local limit theorem to pass from
   √(d log d) to √d. Is the corresponding statement available on the quotient transfer of q-rate (a spectral gap
   for the twisted operators, a density for a block of steps)? Prove log(JT_f(d)) ≤ C√d on strips, or say what is
   missing.
C. **The profile on strips.** If A and B hold: is the limit profile again F (the range of a one-dimensional
   Brownian bridge, with a width-dependent scale s_{W,h} = 2√v_{W,h}, v_{W,h} the second derivative of the
   log of the top eigenvalue of the tilted quotient transfer at zero tilt), or is it the law of a functional of
   a multi-dimensional bridge? Decide, and prove as much as can be proved; a proof modulo one named estimate
   is acceptable if the estimate is stated exactly.
D. **The width.** How do the constants in A to C depend on W (explicitly)? Is there any statement uniform in the
   width, or a growing-width regime W = W(d) in which the √d law survives? One paragraph with proofs only if
   short; say what is not known.

## Rules specific to this brief
- The width-two obstructions of q-ladder are refereed: an argument that would contradict them is wrong; say
  how yours avoids them.
- Anything used from the literature on products of random symplectic matrices beyond what `nodes/in-strip.tex`
  states must be cited exactly with the level of reading, and enters as an input.
- Deterministic computations on strips of width 2 or 3 may be used to discover and to test formulas (label them;
  they decide nothing about the limit).
