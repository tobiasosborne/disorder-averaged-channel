# sp-escape

## Verdict

CORRECT. REVIEW45 verdict table, row 1 (line 9): "CORRECT | Bound for each real diagonal, at physical killing rate $\eta$. The exponent improves the existing universal fixed-width lower bound on the inverse rate." Section 1 (lines 20 to 30), steps 1 to 3: the operator inequality $\eta f-i[H,f]\ge\eta D$ is proved "also after deleting edges"; the one-coordinate two-sided bound is $2r^{-d}$, the union of the two coordinate tails gives the square exterior, "It holds for every real diagonal, on the full square lattice or a finite open induced patch containing $o$"; "There is no assumption on $\sigma$." Accepted statement 1 (section 9, line 221) is the wording of the node; "Earlier nodes used: none."

## Repairs

None required. The referee's wording of the statement differs from the report's summary in two points, both applied in the node: the potential is an arbitrary real diagonal (the report says "every realization") and the patch is a "finite open induced patch containing $o$" (the report: "an open patch containing the launch"); the node also records the two-sided single-coordinate ceiling $2e^{-2d\operatorname{arsinh}(\eta/(4J))}$ of the accepted statement.

## Gaps

The referee's section 1 step 3 is a comparison with earlier nodes (a-slab (b), a-abel-rate (d), q-abel (b), s-rate, s-cesaro, b-upper, b-lower, b-bracket, b-shell); it is recorded in a remark of the node and is not part of the proof. Not proved and not claimed: any improvement of the plateau exponents of the nodes b-*, since the new lower bound vanishes at zero width.

## Checked

The numerical ceiling (section 1 step 2, line 28): "At $d=11,\eta=J$, the uncapped ceiling $4[(\sqrt{17}-1)/4]^{22}$ is strictly between $0.01728410$ and $0.01728412$, checked by rational bounds on $\sqrt{17}$. The reported interval $[0,0.017285]$ and its midpoint error $0.0086425<0.008643$ are valid." The operator inequality and the derivative and integral steps were checked by reading, not computed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
