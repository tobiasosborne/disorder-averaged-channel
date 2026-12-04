# l-propagation

## Verdict
REVIEW5 table line 21, "§5.1, (12), affine bound, and benchmark numbers": "Correct as written. Half-space recursion yields a clipped power bound, and the six quoted decimals are upper roundings." Details in REVIEW5 §5 (lines 112 to 121).

## Repairs
None required. The referee notes that the average is in fact at most 1 - (1 - U_d(a_0)) a_0/a for a ≥ a_0, which implies the affine bound in log a; the node statement contains this form.

## Gaps
None stated. The bound is pathwise and is an upper bound only.

## Checked
Independent recomputation of the closed formula at d = 11 (REVIEW5 lines 112 to 121), with b_11 = 4.60943603797094…: U_11(2) = 4.57805097252249e-10, U_11(4) = 0.00192017375062550, U_11(8) = 0.448871778068692, U_11(16) = 0.724435889034346, U_11(64) = 0.931108972258586, U_11(1024) = 0.995694310766162; each quoted decimal of the report is an upper rounding. The iteration of the norm Duhamel inequality to a^d/d! and the covering of the exterior by four half-spaces were reread.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
