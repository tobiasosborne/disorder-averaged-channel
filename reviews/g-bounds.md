# g-bounds

## Verdict

REVIEW7 table line 14, row "§5, spatial inequality, first crossing and both growing-radius regimes": "Correct as written". Reason: "The cited spatial estimates apply at 17.40 and the two time estimates can be divided by the positive spatial lower bound." Detailed in REVIEW7 §4, "Spatial estimates, lines 146–151" (line 71) and "Crossing and radius, lines 153–163" (line 73). Separately, table line 15, row "§5, proposed literal extension to 11.85 with the original REPORT2 walk tail": "Wrong". Reason: "The old unweighted contraction does not reach that threshold. REPORT4 supplies a replacement tail with a bare first-hop factor." (REVIEW7 §4, "Threshold 11.85", line 75). REPORT7 itself states only h <= 1/17.40; the extension to 11.85 is not a statement of the report.

## Repairs

No repair of the stated result is required. For the extension to h <= 1/11.85 the referee's repair (line 75): use REPORT4 §3 with q = mu a(h) < 1, theta = -log q and D'_j = A_h[4*3^51/(1-q)] e^{-theta j}, A_h = c h^s / a(h) (REPORT4's notation, bare first-hop overhead); replace D_j by D'_j in (7) and in the choice of l; use REPORT4 (5) for plateau truncation; same b, possibly different c, admissible exponential rate theta; the log finite-square radius argument of REPORT2 §6.2-3 still applies; the first-crossing and growing-radius statements then extend throughout h <= 1/11.85. The node file does not contain the extension in its statement; it records it in the Scope remark as a referee observation, with the node h-spatial named.

## Gaps

No radius is obtained for a prescribed intermediate fraction (the report says interpolating the radii lacks a justification); the referee does not supply one. A closed exponential base at fixed h is unknown. The rate brackets after taking the spatial rates (liminf/limsup of the negative log plateau per step) are cited from REPORT2 §4.5 and not rechecked here.

## Checked

Analytic re-derivation of the Duhamel bound (Jt)^d/d! per half-space, squaring and summing over four sides to 4 (JT)^{2d}/[(2d+1)(d!)^2]; Stirling and logarithms for the liminf and limsup; the Markov argument giving c = w^3/8; the finite-square comparison giving the stated relative error for L = ceil(Cd); the REPORT3 one-cut estimate with m = (2R+1)^2 has exactly the quoted constant (line 73). No numerical run.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
