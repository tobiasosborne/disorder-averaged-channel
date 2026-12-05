# ch-crossing

## Verdict

REVIEW27 summary table, item 1, "Effective first crossing and exterior fractional moments": **CORRECT** (scope: "Every fixed h>0, with (1)–(5). The resolvent estimate is uniform on each compact energy band, at every nonnegative width and in volume."). Detailed verification: §1 "§4 ⟨1⟩1" (the cutoffs, the replacements λ_E ≤ b and Pr(max(w_l,w_r)>b_0) ≤ 2u_h/(1+4u_h)<1/2), "§4 ⟨1⟩2" (the relative costs and the early Abel bounds) and "§4 ⟨1⟩3" (the energy constant c_E and the tails). Accepted statement 1 (REVIEW27 §7), second part: "For every h>0 on the line and 0<f<1, c√d ≤ log(JT_f(d)) ≤ (C+1)√d for d ≥ d_0, with (1)–(5). This uses u-transfer, v-bridge, the two-lead subarguments of v-marks and the crossing calculation of v-crossing with the verified all-h replacements, the separate path and spectral-tail parts of s-remainder, g-marked (c), and u-rate. The two-sided mark and tail comparisons of REPORT20 (9), (11), (22), (23) used in this proof hold with the replacements specified in §4." REVIEW27b, "Exact statements eligible to remain accepted", item 1, keeps the first referee's acceptance.

## Repairs

None required.

## Gaps

- The node writes out the replaced estimates because `v-marks` and `v-crossing` are stated only for h ≤ 1/16; the replacement of the small-h constants (REVIEW27 §1 "§4 ⟨1⟩1") is the referee's and the node follows it. A Reading remark says which parts of those proofs are reused unchanged.
- The explicit onset d_0 and the constants c, C are printed from the report (1)–(5); the referee verifies the structure of the inequalities (§4 ⟨1⟩2), not each numerical value.
- The statement does not exclude recrossings; the node is stated for the first equality time T_f(d).

## Checked

- REPORT27 §8 item 3: at h = 1000/2309, the contraction 1−𝖻 ≥ x/[16(1+x)] > 1/11216 by rational inequalities (π>3, 2309/1000>23/10); analytic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item A4 (REVIEW_T3 lines 71 to 111). Verdict: "CORRECT AFTER REPAIR" (no statement change). The referee checked the all-disorder comparisons and plateau constants of REPORT27 section 4 steps 1 to 3 against `v-marks` steps 1.1 to 1.8 and the three proof steps of `v-crossing`: operator tail (1), compact lower base, static (4), Abel (6), the all-width upper bound, late recovery, floor (7), far landings and tails, energy bounds (8), (9), crossing tests and (3). Only the bookkeeping of the early bound needed repair.
Replacements applied: (1) step 1.2.1: the sentence "The three compact terms are each at most epsilon ..." with its bookkeeping parenthesis is replaced by the referee's block (tests of `v-crossing` step 1.1 and step 2.1 of 1.2; 3 epsilon for the through-2d comparison, epsilon for far compact landings, epsilon for the exterior budget); (2) Reading (vi) is replaced by the referee's sentence ("The early bound uses 3 epsilon from the through-2d compact comparison, epsilon from the farther compact landings, and epsilon from the noncompact error budget, as in step 1.2.1."); (3) step 1.3.2: the phrase "using d^{1/2}/sqrt(d-1) <= 2" is removed from the lower-bound sentence and attached to the upper-bound sentence. The referee's "Downstream": "The repaired bookkeeping keeps every threshold, estimate and constant of (1)-(3)."

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
