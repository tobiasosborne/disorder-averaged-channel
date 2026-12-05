# js-scale

## Verdict

REVIEW36 verdict table, item 3 (line 9): "**CORRECT**. Both tails, the entropy bound, and the conditional weighted estimate hold." Detailed verification: section 3 steps 1-4 (lines 70-76): affine comparison (70), coefficient norms and the two moments (72), conditional entropy (74), the capped weight (76). Accepted statement 3 (REVIEW36 section 9, lines 196-213).

## Repairs

None required to the claim. The referee's wording differs from the report in the use of epsilon for the threshold (the report's t) and in recording (accepted statement 3, line 213) that the conditional tilt entropy is at most log(H_e/m_e) on m_e > 0; both applied in the node. That the right side of the entropy inequality may be infinite ("Truncation permits an infinite right side") is the report's sentence (REPORT36 section 5 step 4); the referee handles it by bounded truncations and monotone convergence (line 74). The referee also records that the bridge case gives g = h and P = D_p (line 72), which is in the remark Scope.

## Gaps

- The statements concern the joint uncut graph. Nothing is claimed about the size of A_rat, of m_e, of D_loc or of E log^+(1/A_rat) under any changed law; the mass bound that would make (4) useful is js-criterion (1), NOT PROVED.
- The measurability of m_e and H_e is recorded by the referee (line 76), for instance {H_e > r} = {P_e(W > r) > 0} for rational r.

## Checked

- 1 + 2M/(1 - 1/8) < 2; 2 M z e^{-z^2/8}/(1 - 1/8) < 2 since max z e^{-z^2/8} = 2 e^{-1/2}; (2^k)^{1/16} < 2 for k <= 3; sqrt(2 x 4^3) < 12; E_e max(1, h A_rat/|g|)^{1/16} <= 13; H_e x 12 eps^{1/16} = m_e/2 at eps = (m_e/(24 H_e))^16 (lines 70-76). Analytic bounds; the scripts of section 8 check constants only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
