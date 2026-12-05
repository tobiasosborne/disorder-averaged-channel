# sr-width

## Verdict

REVIEW28 summary table (line 17), item 9: "**CORRECT**. The proposed abstract implication is false. The sufficient uniform convergence condition (16) is unproved." Detailed verification: section 5, paragraphs "§7 ⟨1⟩4" (lines 196-205) and "§7 ⟨1⟩5" (lines 207-209). Accepted statement 9 (REVIEW28 section 7, line 237): "A positive uniform rate enclosure and monotone width rates, even with decreasing spatial tails, all finite-distance inverse exponents in the same interval, and exponentially accurate fixed-distance exhaustion uniformly in distance in absolute error, do not imply a lattice rate. This abstract construction has no node dependency. For the Gaussian strip and lattice at fixed 0 < h <= 20/237 and centred launches, with L(n) defined in section 5 of this review, condition (16) implies existence and equality of the ordered width limit and the lattice rate. [...] Condition (16), width monotonicity of the Gaussian strip rates, and the existence and identification of their limit as W -> infinity remain open."

## Repairs

None required. The referee gives the variant in which the slope a + Delta is appended instead (masses nondecreasing in W, rates a + Delta) and notes that the construction makes no claim about width monotonicity of the actual Gaussian model (line 209).

## Gaps

- (16) is not proved; the uniformity concerns normalised logs over a tail of widths; the enclosure (15) and fixed-distance exhaustion do not prove it (line 205).
- Width monotonicity of the Gaussian strip rates and the existence and identification of the width limit are open.
- The identification of the report's constants C_s, beta, c_h, B_h with the certified m_0 = 1 case of q-confinement (3), (4) is the referee's (line 196).

## Checked

- The abstract example: envelopes a and a + Delta (average at each N_j within Delta N_{j-1}/N_j of the final-block slope); strip masses decreasing, all normalised logs in [a, a + Delta], rate exactly a for every W, monotone in W, absolute error at most e^{-aW}; the variant (lines 207-209).
- L(n) and |Q_{W,n}/Q_n - 1| <= e^{-n}, hence a normalised log error at most 2 e^{-n}/n (using -log(1 - x) <= 2x on 0 <= x <= e^{-1}) (line 200); the Cauchy argument and the identification of the limit (line 205).
- Closed-form arithmetic only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
