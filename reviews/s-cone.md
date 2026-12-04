# s-cone

## Verdict

REVIEW2 table line 17 (section 6 step 5, (16), and fixed-time integration by parts): ``Correct as written''. Reason: ``The fixed support norm gives quadratic shell suppression, and differentiation of the delta constraint supplies the total-time term.'' Line 18 (section 6, BHK continuation, cofactor coefficient and cone corollary): ``Correct as written'': ``The factorial majorant also controls the continued integrated cofactor coefficients. The window bound follows by subtraction of Cesaro averages.'' Argument in REVIEW2 section 5, line 106.

## Repairs

None required by the referee.

## Gaps

The corollary rests on the cone count of the earlier report (nodes e-count, e-cesaro), refereed in REVIEW.md, not in REVIEW2. No signed full-lattice extension estimate at the benchmark is claimed.

## Checked

The referee verified the comparison simplex mass $(2v-3/4)^{m+n}/(m!\,n!)$, the word count at most $4^{m+n}$ giving $e^{8Jt(2v-3/4)}\le e^{16Jtv}$, $\|u\|^2\ge4s^2/k$ by Cauchy--Schwarz, the superexponential conclusion with $k=O(\log^2t)$, and the window decomposition (twice the average to $2T$ minus the average to $T$). No numerics.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
