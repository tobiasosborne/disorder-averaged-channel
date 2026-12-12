# mw-obstruction

## Verdict

REVIEW58 section 2, "§9A (obstruction) — correct, with its stated scope" (lines 316 to 326): the two auxiliary operators "share band projections, markers and density of states. They are outside the nearest-neighbour Gaussian family, as the report states; the result is an obstruction to a class of arguments, not a statement about the model." Verdict table row 3c (line 62): "CORRECT, as a statement about auxiliary operators outside the model family (the report says this)". Statement A16 of section 6 (lines 565 to 570), "Uses: A8", is the accepted wording.

## Repairs

None required (section 3, "None is required"). Remarks for the transcription (section 3): item 2 (the constant 96 in the second-derivative bound may be kept; the differentiation gives 80) is applied: the node keeps 96 and a remark records the referee's 80. Item 3 (carry the qualification that the comparison operators are auxiliary, outside the model family) is applied in the statement and in the remark "Scope".

## Gaps

Nothing is claimed about the Hamiltonian of the model: full mass of the site plateau and a positive lower bound on a decay exponent stay open (REVIEW58 section 7, rows 3 to 5; node mw-open). The report gives no values of the constants C, w of the clean band projections that enter the onset R_0; the report's application of 5A needs the nonzero markers of the clean bands (4B), which the referee's "Uses" line for A16 does not list (the node cites mk-test and, for the phase transport of section 6, mk-escape).

## Checked

Section 2 (§9A): determinant modulus 2 sqrt(sin^2 k_1 + 3 sin^2 k_2) recomputed to 4e-15; ||P_j e_0|| >= r/200 (numerically the minimum of the ratio is about 0.149); second-derivative bound: the referee gets 72/n + 80/n^2, the report's 72/n + 96/n^2 is a valid over-estimate; 5e6/r^2, 1e15 v^2, 8e15/N^2, 1e19/R^2 re-derived; lower bound through 5A with L_W = 0. Floating illustration (ref_wannier.py, section 4): m^2 E_W about 0.068 to 0.081 (outer bands) and 0.135 to 0.161 (central band) for m = 8..100, against the lower bound 2/(pi^2 83^2) = 2.9e-5 of 5B. Floating-point formula checks only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
