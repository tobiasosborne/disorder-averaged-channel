# ch-shear

## Verdict

REVIEW27 summary table, item 4, "Moving-width limit, ordinary profile, and first crossing": **CORRECT** (REPORT20 (17) holds at each fixed h,ξ,u>0, the profile locally uniform in ξ, quantiles uniform on compact sets of fractions). Detailed verification of the parts used here: §4 "§7 ⟨1⟩1" (common parameterization, exceptional angles with C_5), "§7 ⟨1⟩2" (the relative bound ‖T_ji‖R_i/R_j ≤ 3P_*² e^{2D_m}, then (15)) and "§7 ⟨1⟩3" (‖T‖ ≤ (2h/η)√D, the three-step shear estimate and its prefactor). Accepted statement 4 (REVIEW27 §7): "This uses the static boundary/range result, the three-step shear and shallow comparison of §7, the mark identity with g-marked (c), u-riccati (c) and the identification in v-riccati, and the explicit effective crossing bounds in item 1."

Second referee (REVIEW27b), §(d): REVIEW27b summary table, item 4, "Moving-width Abel law, ordinary profile, and first-crossing quantiles": **CORRECT**. Decisive check: "The relative propagator and the integrated shear bound locate the same threshold 2D_m on the log-width scale. The moment argument applies along sequences of scaled times." The second referee notes that "conditional stochastic density" has the joint-chart meaning of the three-step density relative to d arg(e′) du dz′ (Comparison item 3); a normalized conditional law of the shear is not used. This is recorded in a remark of the node.

## Repairs

None required. (REVIEW27b §(d) says that for the deep estimate there is "no conditional density estimate for the physical shear"; the node follows the unnormalised joint integral.)

## Gaps

- The explicit polynomial prefactor n^{45}(2+n^{12})^6 log(2+n^{12}) is derived in the report and in REVIEW27 by counting factors; the node reproduces the count, which the referee confirms ("give exactly the ... prefactor").
- A deterministic lower bound on the shear for each marked path would be false (affine cancellation can occur); the node asserts none.
- The report's K in P_* is the energy bound; the node works at |E| ≤ 1 (a Reading remark).
- The statement is for |E| ≤ 1 and m ≥ 18; no rate or finite-distance bound.
- The explicit forms of the left Gaussian and the final Poisson–Gaussian factor in the multipliers are quoted from REPORT20 (7), (8) as the report describes them.

## Checked

- REPORT27 §8 item 1 (the author's exact script): the rank-one shear derivative with fixed input and output directions, the two-lead denominator and the chart Jacobian were reproduced by the referee (REVIEW27 §6); identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item A8 (REVIEW_T3 lines 240 to 273). Verdict: "CORRECT AFTER REPAIR", with a statement change in (d) ("Yes, specify the weighted discard cost in (d)"). The referee verified the multipliers of REPORT20 (7), (8), the shallow estimate (5) and the deep estimate (6), and found one statement-level discrepancy: in (d), 3 M^2 G_r n^{-5} bounds the integral with the Abel multiplier, not the probability of the two discarded events; the referee gives a counterexample to the literal probability assertion (at large width the second discard event has probability tending to one under the stochastic path law).
Replacements applied: (1) the definition of the multipliers in the statement is replaced by the referee's block (v_0^z, v_0^0, c_z, c_0, B_z, B_0); the definitions of P_*, Delta are kept; (2) step 1.1: the sentence on the Gaussian bounds is replaced by the referee's sentence; (3) part (d): the parenthesis "probability cost ..." is replaced by "(their total contribution to the integral in (2), before the factor pi h mu_E^m, is at most 3 M^2 G_r n^{-5})"; (4) step 1.5: the sentence on the discarded events is replaced by the referee's ("Their discarded weighted integral is at most 3 M^2 G_r n^{-5} by the two pointwise dominators."); (5) a remark "Correction after REVIEW_T3" records the previous statement, the counterexample and the referee's "Downstream" sentence. The one-line statement of the row in `consolidation/dagrows/ch.md` does not mention the probability cost and is unchanged.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
