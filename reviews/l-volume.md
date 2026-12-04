# l-volume

## Verdict
REVIEW5 table line 13, "§2.1, equality of cut volumes": "Correct as written. Signed series resistance on the path gives the maximum adjacent-height sum almost everywhere in the limiting measure."
Table line 14, "§2.2–4, finite spline, integer knots, and Euler numbers": "Correct as written. Vertex feasibility changes only at integers, and the first piece scales to an alternating order polytope."
Table line 15, "§2.5 and first-page tables, d=2,3,4": "Correct as written. Exact slice integration reproduces every piece and derivative and agrees with REPORT2 (13)."
Details in REVIEW5 §2 (lines 56 to 70).

## Repairs
None required.

## Gaps
The referee's independent check covers d = 2, 3, 4 only (REVIEW5 line 62). For general d the referee verified the logic of (6) and (7) (face flags constant on open intervals, determinant signs fixed, Lagrange differentiation with the factor r! and the side convention; lines 60) but no computer evaluation of (6) or (7) for d ≥ 5 is recorded. The identification of the two cut volumes is a comparison of two limits of the same marked integral and rests on REPORT2 §5.1 steps 1 to 7.

## Checked
Exact polynomial and derivative recomputation (REVIEW5 line 70, `review5_scratch/check.out`): every piece of the d = 2, 3, 4 tables and every left and right derivative entry of the knot table, including the third-derivative jumps 2 to -1 at d = 4, τ = 1 and -1 to 1 at d = 4, τ = 2. Plateau volumes 1, 1, 4/3 agree with the central cube-slice formula of REPORT2 (13); plateau coefficients 1/sqrt3, 1/sqrt(2π), 8/(3π sqrt5) = 0.3796066898224944…. Sign of (5) and the d = 2 factor 1 + 1/r confirmed analytically (line 58).

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
