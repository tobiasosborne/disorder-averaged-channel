# mw-weight

## Verdict

REVIEW58 section 2, "§10A, 10B — correct" (lines 328 to 336): "(10.1): |I_loc ∩ [−5−n, 5+n]| <= 10 + 2n, 2n e^{-w'n/2} <= 4/w', Chernoff tail 2e^{-(1+n)^2/(2λ^2)} from E<x|e^{bK}|x> <= e^{4|b| + λ^2 b^2/2}; C_tail = C_loc(1+8/w')^2. (10.2): p_b by min–max on one checkerboard parity; the uniform patch version with the one-sided Chebyshev bound 1/5. (10.3)." Verdict table row 1c (line 53): "CORRECT". Statement A17 of section 6 (lines 572 to 578), "Uses: A1, A2, A3, A4", is the accepted wording.

## Repairs

None required (section 3). No remark of section 3 concerns A17.

## Gaps

The referee's list A17 does not word the last sentences of step 2 of the report (R_u, the inside plateau at that radius, the uniform lower bound on Pi_oo) nor the paragraph on the critical energies of 10A step 3; both are part of section 10A, which the referee found correct, and are kept in a remark and a proof step, outside the statement. The report does not evaluate B_loc and w' for the benchmark rows. The statement gives no lower bound on the continuous mass: "zero from below and the ceiling in (10.2) from above" (REVIEW58 section 7, row 3, open).

## Checked

Section 2 (10A): the quantities listed under Verdict re-derived. No program of the referee concerns this node. The constants of A4 on which (10.1) draws were recomputed in rational and interval arithmetic for the node me-certificate, not here.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
