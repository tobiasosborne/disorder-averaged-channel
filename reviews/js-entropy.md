# js-entropy

## Verdict

REVIEW36 verdict table, item 6 (line 12): "**CORRECT AFTER REPAIR**. The bounded-norm obstruction holds on an open set. Section 6 below supplies the quantitative response estimate throughout that set and completes the entropy calculation." Detailed verification: section 6 "Full repair of the bounded-Schur-norm counterexample" (lines 110-154), steps 1-4. Accepted statement 6 (REVIEW36 section 9, line 232): for each fixed 0 < h <= 1/8 at E = 0 and every u >= max{16/h^4, 8 d''_0/h^4} there is an explicit positive-probability open set on which h^2/2 < ||K|| < 2 h^2 while the relative entropy of the actual conditional capped-mark law is at least (1/4) log(h^4 u/8) - log 2.

## Repairs

The node follows the referee's repaired statement and proof (REVIEW36 section 6), not the report's section 7.1. The report states the obstruction at explicit centres and gives the open-set version only as a sketch (its step 3). The referee: (i) defines the open set (1) explicitly and checks that the centre lies in it (step 1, lines 114-129); (ii) supplies the response and cap bounds throughout the set: |(w_2)_y| < 3, |(w_2)_{z'}| >= hu/3, the squared norm off the detector at most 1 + 4/h^2 + 9, both intensity ratios at least 1/2 (step 2, lines 131-140); (iii) proves Lambda >= h^4 u/8 on the set using u >= 48/h and the mean bound a'_h/Lambda with a'_h = e^{-2} rho(2) rho(4/h) h^4/32 (step 3, lines 142-150); (iv) completes the entropy estimate with Lambda_0(a) = max{256, 4[log(4M/a)]^2} (step 4, lines 152-154). All applied in the node; a Repair remark records this.

## Gaps

- The statement is local: a six-site rectangle at E = 0 with one fresh Gaussian; it makes no large-distance assertion.
- The total marked mass of the open set after averaging over exteriors is not estimated (REPORT36 section 7.1; REVIEW36 line 162: "Neither example estimates its share of the original distant plateau").
- The centre statement of the report (K = h^2 exactly, a_h, Lambda >= h^4 u/2) was verified by the referee (lines 150, 154) and is in a remark, not in the accepted statement.

## Checked

- Exact centre identities: pivots 1/u, u^2, 1; G_0 e_y = (1, h/u^2, h^2/u)^T; (G_0)_{z'z'} = u + h^2 + h^4/u^2. Closed forms: (h^2/2)(h^2 u/3 - 4h) >= h^4 u/8 for u >= 48/h; s >= h^2 u/3 for u >= 9; (hu/3)^2 >= 1 + 4/h^2 + 9 for u >= 16/h^4 and h <= 1/8; 4h^4 + 4h^2 < 1; log(Lambda) <= sqrt(Lambda)/2 for Lambda >= 256.
- The referee's script theory/large_t/review36_scratch/check.py checks both port shifts and the response bounds at a perturbed exterior with (G_0)_{yy} = 3/2 (line 174); the author's script checks the six-site Schur formulas symbolically. Identities and constants on a six-site system; no sampling and no lattice asymptotics.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- JS3 (step 3, the density lower bound ρ(4/h)): CORRECT. No change.
