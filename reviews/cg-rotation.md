# cg-rotation

## Verdict

CORRECT. REVIEW50 verdict table, row 3 (line 9): "Rotation, moving frame and finite-volume obstruction | CORRECT | The exact residual and shell inequalities transport in their original domains. The pinning proof gives (3) with the stated constants on each fixed connected patch. Numerical certification still requires the complete rotated residual. A radius-zero proof detail in the ancillary section 3.6 estimate is repaired below." Section C (lines 43 to 49), Record C (line 45) and steps 1 to 3 (lines 47 to 49). Eligible as accepted (section J, line 144): "C retains the original domain and physical hypotheses for each inherited inequality." Earlier dependency: ft-certificate (a) to (e), "Use in C is exact conjugation. No old integer constants transfer by analogy" (section G, line 107).

## Repairs

No repair of the mathematics. The referee's restrictions are applied in the statement: the transported inequalities hold "under the node's hypotheses"; "The benchmark rounding allowances require a new calculation in the chosen graph and metric"; "A dense infinite rotation can give infinitely many outgoing edges, requiring a bound on the unenumerated part" (step 1); "Commutation alone would not give the benchmark moment caps on an arbitrary open patch" (step 2); the invariant-list rule on stabilisers (step 3). The report's statement that the old 2/C rounding term and the integer range checks "are not rotated constants" is kept.

## Gaps

No certified rotated trial or rounding allowance is computed; the one-step graph and the rounding constants of a rotated problem on the benchmark plane are not supplied. The unenumerated part of the exterior of a dense infinite rotation is not bounded. The symmetry statement concerns an implementation of an invariant list and not the choice of a good list; REPORT38 used only two coordinate reflections.

## Checked

Hand verification by the referee (steps 1 to 3). The code check of the 3x3 patch (cg-numerics): at the control cutoff of all 55 field keys of total degree at most two the site and collective charges coincide (1.1337178183), "as C predicts" (section I, step 5, line 137); a check of code on a nine-site system.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
