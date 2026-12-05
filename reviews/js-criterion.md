# js-criterion

## Verdict

REVIEW36 verdict table, item 4 (line 10): "**CORRECT** as a conditional implication. The joining conclusion and rate follow from (5.5). The mass bound (5.5) is **NOT PROVED**, even at doubling." Detailed verification: section 3 step 4, second half (lines 78-84), from "For every row of the original square ...". Accepted statement 4 (REVIEW36 section 9, lines 215-224): "The displayed mass bound is a hypothesis."

The hypothesis (1) of the node (the report's (5.5)) is NOT PROVED.

## Repairs

None required. The node states the exterior measure lambda (energy, uniform seam row, exterior Gaussians) and the convention that the integrand is zero when m_e = 0 as in the referee's accepted statement. The evaluation of the dyadic sum D(k) = (A_1 + 17/8) k^{alpha-1} / [2(1 - 2^{alpha-1})] + (c_0 + log 2048)/k with c_0 = log(160 x 16^4 x 24^16 / h) and U(n) = (A_1 + 17/8) n^alpha + c_0 is the referee's (line 84).

## Gaps

- The hypothesis (5.5) is not proved, in the report or by the referee, even for b = 2 (line 10, line 163).
- The conclusion r_- = r_+ is conditional on (5.5) and must not be used elsewhere as a result.

## Checked

- 80 x 2 = 160; U V/(U+V) >= 1/2 for U, V >= 1; the two geometric sums sum_j 2^{j(alpha-1)} = 1/(1 - 2^{alpha-1}) and sum_j 2^{-j} = 2; tends to zero also for alpha = 0 (lines 78-84). Exact arithmetic; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- JS1 (step 4, the monotonicity supplied in transcription): CORRECT. No change.
