# tt-certificate

## Verdict

Verdict table row 1 (REVIEW48 line 9): "1. Stored trajectory | CORRECT AFTER REPAIR | Use coefficients supported by the cell projection, or test the full coefficient defect directly. Specify the projected state, gauge, basis embedding and rounding rule as below." Audit of §3.1, all six steps (lines 20 to 38) and statement 1 of the statements eligible for the record (line 134): "Finite-coefficient residual certificate ... No implemented exact TT witness is claimed." Status accepted.

## Repairs

1. The split residual (1) of REPORT48 needs coefficients supported by the cell projection; for arbitrary finite Hermite coefficients the full defect h_{i,j} = ||b_{i,j+1} - (δ_i/(j+1)) G b_{i,j}|| is used (REVIEW48 step 2, lines 24 to 28). Applied in the node: part (a) is stated with h_{i,j}; part (b) states the split with the support hypothesis and says what is omitted without it; the remark "Repair".
2. Specification of the projected state (charge one), gauge (D and G = D*[-i(wV-A)]D, step 1, line 22), basis embedding (step 3, line 30) and rounding rule (step 5, line 36; the charge 2δ_i||b_{i,j}||/[C(j+1)] added once). Applied in the Setting and parts (c), (e).
3. For a patch-only generator add the patch probability bound once (line 28). Applied in part (d).

## Gaps

The referee did not prove or review: any implemented exact tensor-train witness (none is claimed); the cost estimate and the streamed suffix rule beyond the conditions stated (line 134: they "can accompany the construction"; kept in remarks, not in the statement); the operator Schmidt rank of the projected physical generator or at a general ring (step 6 gives the rank 2W+2 only on the full hard-core product space for a matching seam; recorded in a remark). The node does not depend on ft-certificate: its proof is self-contained as the referee rederives it (step 1, line 22: "precisely the representation argument in accepted ft-certificate (a)"), and ft-certificate is cited in remarks as a comparison.

## Checked

none. The statement is an analytic result; nothing was recomputed. The referee reproduced the author's exact_cutoffs.py and check_tt.py outputs byte for byte (line 124) but these concern the numerical node tt-numerics.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
