# z-floor

## Verdict

Verdict table rows 3 and 4 (REVIEW14 lines 9 and 10): "3. Plateau and instantaneous table | CORRECT AFTER REPAIR | All the printed endpoints. Specify the strictly contracting band test and the finite selection used in the proof."; "4. Mechanisms and tail-mass obstruction | CORRECT AFTER REPAIR | The recursions, scalar and matrix excursion bounds, return trials, and tail-mass ceiling." Section 3 paragraphs "4.1--4.2" (line 41) and "4.3--4.5" (lines 43 to 45). Accepted statement 3 (line 162): "Escape floor uses `s-series` and the spectral averaging of `s-remainder`"; accepted statement 4 (line 163): "Formula (4) with the column second moments (3) and their $F_n(0)=n+1$ specialization implies the method ceiling below $3.232\cdot10^{-10}$ at the benchmark."

## Repairs

No repair concerns the recursion, the density bound or the floor itself (the repairs of rows 3 and 4 concern the band inputs and the finite selection of the retention and return bounds, see `reviews/z-retention.md`). The ceiling statement of line 45 is stated for "that annealed second-moment method" (applied in the node's statement (e) and remark "Scope.").

## Gaps

None noted by the referee for the floor. The node's reconciliation of the report's per-bin form with the referee's numerical form (remark "Reading.") is the transcriber's.

## Checked

Line 135: `floor14.py` "All five escape floors match." Line 145: `checks14.py` "All logged values match." Line 45: $F_n(0)=n+1$, $L(t)=[1-(2+w^2)t+t^2]^{-1}$, ceiling $(1+L_{11}(0)+L_{10}(0))^{-1}<3.232\cdot10^{-10}$. Line 41: counts of starting sites by shell, $1,8,16,\dots,80$; the Laurent coefficients are nonnegative in $E$. Line 79: "The escape floors are downward interval endpoints from (3)--(4)." Exact rationals and interval arithmetic with downward rounding; no sampling. The report gives 20.2 s for the escape-floor computation (REPORT14 section 8).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
