# v-riccati

## Verdict

REVIEW20 summary table item 3 (line 9): "Physical fixed-disorder bridge-range profile" **NOT PROVED**: "Equation (17) is the missing estimate. The bounded positive Riccati representation and the sufficiency of (17) are **CORRECT**." Detailed verification: §4 ⟨1⟩1 "Exact bounded transfer at positive width" (line 107: "This checks I_d(η)=Q^A_d(η) for d≥1 and every h,η>0. It is an exact bounded conjugate of `u-riccati` (2).") and ⟨1⟩2 "Physical profile and precise missing estimate" (line 109; "Exact positive transfer and this implication are proved. The moving-width limit and the physical profile are NOT PROVED."). Accepted statement 3 (REVIEW20 line 235): "Equation (17) with the Brownian CDF remains open."

## Repairs

None required. The node states the exact transfer, the existence and positivity of the denominator and the conditional implication; display (17) is a hypothesis of (c), never a conclusion.

## Gaps

- Whether (17) holds, with the Brownian-bridge range CDF or any profile, is not proved (REVIEW20 line 9 and ⟨1⟩2 line 118: "The moving-width limit and the physical profile are NOT PROVED."). It is recorded in `v-profile` (conjecture).
- The existence of the ordinary plateau outside the fractional-moment range is argued by the report by reflection and the scalar spectral theorem (REVIEW20 ⟨1⟩2, line 116: "One proof uses the reflection identity with the complement of the finite central interval").

## Checked

- Half-line Ward identity, endpoint cofactor and two-lead denominator in exact complex rational arithmetic on a rational 13-site matrix (REPORT20 §7; REVIEW20 §5): identities only.
- The deterministic positive-width tables of REPORT20 §7 were reproduced by the referee as floating-point checks with uncertified discretisation errors; they are not part of this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
