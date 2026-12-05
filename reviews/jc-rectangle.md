# jc-rectangle

## Verdict

REVIEW35 verdict table, item 3 (line 11): "**CORRECT**. The proposed conditional probability floor is **false**, including under either specified detached mark tilt." Detailed verification: section 4 (lines 138-168), steps 1-5. Accepted statement 4 (REVIEW35 section 8, line 265): for every h > 0, E real, n >= 2, epsilon, p > 0, on the open 2 x 2n rectangle with the two fresh central columns, the exterior box of radius delta with centres E +- h[1 + 2 cos(pi/n)] has the displayed positive Gaussian lower bound; pointwise on the box the conditional probability of max over rows |g| > epsilon is < p, under the original law and under either row's product tilt by the two detached far-site squared-mark densities at E with each source-port Gaussian already averaged; at the centre g vanishes simultaneously on both rows for every fresh seam vector. Line 168: "This refutes a positive probability lower bound uniform in the exterior for finding even one working row at a prescribed energy after resampling the two seam columns. The conclusion survives the indicated detached distant endpoint mark tilts." 

## Repairs

None required. The node states the obstruction as what is true (the conditional probability smaller than any p on a set of positive probability; exact vanishing at the centre) and says in part (c) and the Scope remark what it refutes. The referee's independent symbolic derivation of the cancellation (line 142), the box probability (lines 161-165) and the letters lambda, varrho are recorded in the remark "Referee's audit" and in the Reading remark.

## Gaps

- The example tests a conditional mechanism only. It controls neither the annealed joining ratio on the original squares nor the share of the joint, uncut marked law in (4.3) of jc-coupling carried by these exteriors (line 168).
- The tilts are the detached ones (b-inputs (b)); the statement is not about the uncut marked weight.

## Checked

- Exact symbolic and rational checks of identities, not of inequalities: the author's script (2x4 and 2x6 rectangles, both rows, nonzero energy, unequal seam values, detached slopes, two-sided bordered determinant) and the referee's script (symbolic seam diagonals, n = 2, 3, both rows; one- and two-sided determinants; detached slopes; line 142 and line 233). The arithmetic sin(pi/n) >= 2/n; 4h sin(3 pi/(2n)) sin(pi/(2n)) >= 12h/n^2; 8 e^{-b^2/2} M^2/u_*^2 <= p_0/2. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item J4.** Verdict: CORRECT (section J4). Statement change: no.

- Repair and where it landed: None required. A remark `Read by a referee` added; no wording corrected (the referee's observation that the conclusion is the same whether the joint change of measure reweights the exterior marginal or not is recorded there).
- Checked by the referee: The referee checked that w_r is a function of the four fresh variables, constant in the two source-port coordinates, 0 ≤ w_r ≤ M^2 and E[w_r | exterior] ≥ u_*^2 throughout 𝔅; the affine dependence of the detached amplitude on v_c with slope of modulus 1/h; the far amplitude at least 1/(4h); and the symbolic small-rectangle checks (coupling of `sr-resampling`, cancellation, far-amplitude slopes at both rows) in `check.py`. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
