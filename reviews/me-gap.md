# me-gap

## Verdict

REVIEW58 section 2 (heading "§2A (gap estimate (2.1) at any flux) — correct", lines 94 to 108); section 1 verdict table row 1c (CORRECT) and row 4c (CORRECT); section 4 (lines 384 to 407, the referee's own recomputation of the constants); section 6 statement A2 (lines 457 to 461), "Uses: A1. (reproduced)".

## Repairs

None required. The statement is the referee's A2, which adds the case of distance one at lambda <= .206 (w = .002, bound 18000) and the values lambda_g(2) = .4422, lambda_g(1) = .2097 to the report's statement in 2A; the proof of the distance-one case is the first step of REPORT58 section 6B (referee section 2, section 6B, lines 256 to 263).

## Gaps

The proof does not use independence of the clipped resolvent from the residual: (2.4) is the only probabilistic input (line 103 to 104). The estimate is at a real energy at clean distance delta from the spectrum; it says nothing inside the clean spectrum. No threshold uniform over irrational fluxes follows (line 214, 495).

## Checked

Section 2, lines 96 to 108: (2.2): Jensen lower bound, the two normalising inequalities, the substitution |v| = A' + x/A', the layer-cake bound; recomputed 2.550 <= 2.56 (j = s) and 3.279 <= 3.32 (j = 1+s). (2.3): the folded weight, the factor (cosh k - 1)K_0 + sinh k B_r, the factorisation, Hoelder; re-derived. Step 3 re-derived (identity G = G_c - G_c D G, truncated weight, a priori finiteness, absorption). Step 4: g >= .1 delta - 4k/(1-k) > .0412 delta; K_c <= (25/delta)^{2/3}(158.42/delta)^{4/3} < 7330 delta^{-2}; A' = .9 delta/lambda >= sqrt(2 log(10000/delta^{4/3})) >= 4.07 >= 23/8; bracket < 4 (A')^{s-1}; b_* <= .53 delta^{2/3} e^{-A'^2/2} and e^{-A'^2/2} <= delta^{4/3}/10000, so K_c b_* < .424; B = 16000/delta^2. Section 6B (line 258): outer cuts at distance one, K_c < 9000, e^{-A'^2/2} < 10^-4 at A' = .9/.206, B = 18000, w = .002; lambda_g increases on (0,2], lambda_g(2) = .4422 (line 263), lambda_g(1) = .2097 (statement A2). Closed-form or interval computations; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
