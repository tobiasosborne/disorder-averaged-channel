# qm-vacuum

## Verdict

REVIEW39 summary table, item 7 (G) (line 13): **CORRECT** (``Whole-plane instantaneous field dilation and its tail Schur cost''). Audit G.1, G.2 (lines 125--127). Accepted statement 7 (line 174): ``For windows the Gram projection formula holds in the enlarged field/time space; the vacuum inclusion proved here is instantaneous. Applied in qc-reduction (f), the sufficient gluing test retains that node's square, blank and other terms.''

## Repairs

None required.

## Gaps

``Knowing a contribution to $D_0$ establishes no sign for that test'' (G.2, line 127). The inclusion of the constant vector is proved for the instantaneous law only. No upper bound on the second term of (17) is given.

## Checked

The referee reproduced both terms of the Schur limit for a complex singular exterior Gram matrix in exact algebra (`theory/large_t/review39_scratch/independent.py`, lines 135--141); the strong convergence of $A_E(A_E^*A_E+\varepsilon I)^{-1}A_E^*$ and of the nested projections was re-derived. The infinite-plane statements rest on the analytic arguments.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- QM1 (step 1.1, the Cauchy–Schwarz parenthesis): CORRECT. No change.
