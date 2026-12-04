# t-rate

## Verdict
REVIEW11 verdict table (lines 3, 8, 11, 12): row "(2), fixed-disorder Abel and ordinary spatial brackets for compact positive tau" (line 3): "Correct as written" ("The strip floor and two-cut contraction give the Abel brackets, and the two ordinary-window comparisons preserve their accuracy"). Row F, section 7.3 and line 20, zero endpoint and tau <= 0 (line 8): "Correct with a stated repair" ("the one-page claim should identify the observable or include the direct ordinary-window comparison below"). Row G, one-page scope and orders of limits (line 11): "Correct with a stated repair" ("Specify that the cost of changing the Abel time convention vanishes in the disorder limit and that the bridge comparison matches leading coefficients"). Row H, threshold (1) at [1,4] (line 12): "Correct as written". Line 14: "The principal theorem is supported at the printed threshold. The repairs concern the scope and wording of the summary and require no change to (1)-(3)."

## Repairs
1. Line 20 of the report, tau <= 0 (REVIEW11 section 4, lines 97-104, and section 7, line 157): name the observable or include the direct ordinary-window comparison. Applied in part (c) of the statement of t-rate and in the first Repair remark; the comparison itself is in t-windows (f).
2. Line 12 of the report, Abel convention (REVIEW11 section 7, line 157): changing the factor two in the Abel mean shifts tau by log 2/ell and changes the target by O_{u,v}(1/ell); this vanishes as h goes to 0, and the brackets hold at both widths. Applied in part (b) of the statement and in the second Repair remark.
3. Bridge comparison (REVIEW11 section 7, line 155): the substitution z = sqrt(3) tau/(2 sqrt d) only matches leading coefficients per unit distance. Applied in the second Repair remark and in the Scope remark of t-wall.

## Gaps
No instantaneous lower bound at the final time and no existence of a single rate at nonzero disorder (REVIEW11 line 158); both are conjectures in t-next. The threshold (1) is a sufficient proof threshold of size log ell >= 3000^1000 at [1,4] (REVIEW11 section 8, lines 160-168).

## Checked
Threshold arithmetic at [u,v] = [1,4]: B = 30, log ell >= 3000^1000 = 10^3477.12125471966..., ell >= 10^(5.74168061586... x 10^3476), h <= exp[-exp(3000^1000)]; REPORT10 requires log ell >= 10000; the ratio on the log ell scale is about 1.32207 x 10^3473 (REVIEW11 lines 162-168). No other computation.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
