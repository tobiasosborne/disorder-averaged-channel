# sp-gaussian

## Verdict

CORRECT for the enclosure. REVIEW45 verdict table, row 5 (line 13): "CORRECT for the enclosure. NUMERICS for the finite-patch estimates | The infinite-lattice discrepancy is rigorously $>0.00051439$, and the independent check gives $>0.00051440$." Section 5 (lines 94 to 109), steps 1 to 3. Accepted statement 5 (section 9, line 229): "At $R=10,\sigma/J=2309/1000$ and physical rate $\eta=J$ on the infinite lattice, $0.00283788560720<A_{10}^{(0)}(J)<0.00283788766836$, $A_{10}(J)<0.00232348403167$, and $A_{10}^{(0)}(J)-A_{10}(J)>0.00051440$. The clean value is the bare quadratic approximation as in statement 3. Earlier nodes used for the true bound: z-finite-time (b) and ft-enclosure (a)." Status checked: the enclosures are reproduced by the referee in exact rational arithmetic. The finite-patch estimates of the report's item 5 are numerics (sp-numerics).

## Repairs

None required for the enclosure. The node follows the referee's tighter enclosure of the clean value and the sharper excess $>0.00051440$ (the report: $>0.00051439$, from the coarser enclosure $0.00283788<A^{(0)}_{10}<0.00283790$ and $A_{10}<0.00232349$). The report's reference to REPORT43 section 8 for $A_{10}(J)\le0.002323478$ is not used: "The concurrently written REPORT43 item 8 has no status as a proved input" (section 5 step 3).

## Gaps

Nothing about the two narrower widths $\eta/J=0.1,0.01$ on the infinite lattice. The identification of the clean value with the bare Gaussian approximation rests on the marked quadratic integral of statement 3 (sp-stationary (c)). The text of the referee's script exact_checks.py is not reproduced in the review; the error bounds of the sharper clean enclosure are those of its "rational Taylor integration and error bounds".

## Checked

Section 5 step 2 (lines 98 to 101): "The author's expansion of the Bessel series and its integer Taylor integral reproduce $0.00283788<A_{10}^{(0)}(J)<0.00283790$. I recomputed using the single-coordinate characteristic function $J_0(4u\sin(\theta/2))$ [...] This gives an independent integer coefficient calculation. The tail upper bound in the script uses $e^{-20}\le[\sum_{j=0}^{99}20^j/j!]^{-1}$. With rational Taylor integration and error bounds, it gives $0.00283788560720<A_{10}^{(0)}(J)<0.00283788766836$." Step 3 (lines 103 to 109): the upper endpoints $2.28\cdot10^{-15}$, $6.92711118\cdot10^{-9}$, $0.00002956604256144$ of z-finite-time (b) at $u=1,2,3$ and the fourteen of ft-enclosure (a), "The exact table used is in exact_checks.py", give $A_{10}(J)<0.00232348403167$. Run: python3 -B exact_checks.py from review45_scratch (section 8: "The independent clean coefficient and benchmark upper endpoint calculations are in exact_checks.py"). The subtraction gives the excess $>0.00051440$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- SP4 (steps 1 to 3, the exact decimal subtraction 0.00051440157553 and the tail inequality): CORRECT; no change. The referee's "unambiguous wording" for step 2.1 (both exact-arithmetic scripts bound the omitted tail by e^{-20} ≤ (Σ_{j=0}^{99} 20^j/j!)^{-1}) was offered and not substituted.
