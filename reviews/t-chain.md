# t-chain

## Verdict
REVIEW11 row D, sections 4-5, moment above one and reduction from a square to a chain (line 4): "Correct as written" ("The exact pivot recurrence produces the adjacent-sum cut, while a real congruence bounds the complex determinant and separates the off-axis allowances"). Detailed in REVIEW11 section 1, lines 16-57.

## Repairs
None required.

## Gaps
The probability bounds and the scale of their costs follow from the estimates and were not checked by computation (line 57). The real change of variables of step 7 is taken from REPORT10 / REPORT9 (REVIEW11 line 49 cites REVIEW10).

## Checked
Pivot recurrence, branch formula t_i^s |dr| = h ell e^(Ax) dx / sqrt(1 - e^(2 ell (x-X))) and the singular excess (log 2)/ell (lines 18-32); the forced pair and iteration, error coefficient (20/A + 20B^2/ell)(1 + A/(1000 B^3)) < 1/(10B), extra factors with logarithm below 3BA (lines 34-41); conditional moments, C = e^(2BA) (line 43); depleted paths and the four allowances (line 45); congruence, recursion e_0 [40(ell+1)]^m <= h^(3/2) and log-cost below log 2 (lines 47-49); complex determinant (lines 51-55). Exact rational algebra check on a 5 x 3 square-lattice patch at positive imaginary width: isolated sea, real chain congruence, transformed imaginary metric, Schur determinant and cofactor, two-cut identity (scripts theory/large_t/review11_scratch/check_patch.py, check_patch.out).

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
