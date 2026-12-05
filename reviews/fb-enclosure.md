# fb-enclosure

## Verdict

REVIEW53 verdict row 3 (line 11), "CORRECT": "Certified computer-assisted enclosure, with exact integer and rational operations and explicitly budgeted outward errors. The bounds through z=7/2, width through 27/8, and strict sub-one-percent interval all hold." Detail in "Item 3" (lines 61-90), "Checks and reproducibility" (line 176); statement 3 (line 195). Certification decision (line 87): "The word certified is deserved. The calculation exhausts the required discrete paths, encloses the analytic truncations, uses guarded exact arithmetic at the grid, and has analytic control between grid nodes."

## Repairs

None.

## Gaps

Not bounded: the instantaneous supremum beyond J|t| = 7/2; the node says so in a remark (Scope). The assets (counts.txt, certify.py, check.py, curve.csv, grid.csv, beam_cells.csv) are part of the certified statement and are listed in part (d).

## Checked

Exact (the status checked rests on these): the full C++ count through 19 hops reproduced all 15,421 aggregated rows byte for byte, SHA-256 3c5bf28bf176734b8ecd8e010ab71be67e786a9899cc8d9330e395b11abc39e0; the author's separate unsymmetrised enumeration through order seven rechecked 21,845 contributions; the re-evaluated grid, node curve, cell polygons, verifier printout and auxiliary check match the archived files (verifier rerun, derived files matching); an independent exact Hermite calculation (Gaussian integers in the product Hermite basis, degree 15 Taylor polynomial at z = 1/4, k = (pi/2, 0)) gives centre 0.7369413045436+0.4289522951428i with exact modulus error below 3.753e-11, lying wholly inside the reported disc of radius 4.81e-6 (exact rational comparison). The referee's report lists nothing that it left unrecomputed. Not exact: the referee's 64x64 float64 sample (384 fields, PCG64 seed 531017; mean -0.20612000+0.12087047i, differences from the disc centre -1.23 and -0.97 standard errors) is a consistency check only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
