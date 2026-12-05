# cg-moving

## Verdict

CORRECT. REVIEW50 verdict table, row 3 (line 9) (quoted in the record cg-rotation). Section D (lines 51 to 62), Record D (line 53; the sentence "Direct inputs are A and B. The generator calculation itself needs no earlier node." is line 59) and steps 1 and 2 (lines 61 and 62). Eligible as accepted (section J, line 144).

## Repairs

None required. Step 1 states the sign of the linear term explicitly: "D^*dot D=-i dot c^T q gives the negative linear term after conjugation. The product rule on Schwartz vectors verifies the signs and the factor 1/4." The node follows these signs (cg-moving (1)). The frame matrix of the referee, B, is written Omega in the node (see consolidation/rename/cg.md).

## Gaps

"A moving-frame evolution residual must include the connection and the variation of the coefficients within each cell" (step 2): not computed. The frame follows the total occupation and not a chosen leading subspace through gap closings ("This realizes optimal total occupation without following a leading eigenspace across a gap closure"). The statement is for a finite patch.

## Checked

Hand verification of the generator and of the derivative of the fourth-power map (multiplier b_i^3+b_i^2 b_j+b_i b_j^2+b_j^3>0); the product-rule check of the signs and of the factor 1/4 on Schwartz vectors is the referee's (step 1). No computation was rerun.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
