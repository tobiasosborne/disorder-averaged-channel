# f-measure

## Verdict
Accepted. REVIEW3 table line 21: "(1), general complex matrices and all faces: Correct as written. Multivariate Laplace inversion with the word disintegration fixes cofactor orientation, the boundary atoms and every positive-time slice." Table line 22: "(2), angle constant term and smooth sphere version: Correct as written. A common potential on the two branches gives the Gaussian. External source derivatives implement the adjugates before slicing." Text: REVIEW3 section 5 (lines 97-103).

## Repairs
None required. The referee adds, without calling it a repair, that the resolvent proof extends the BHK identity to complex hopping by strict accretivity at sufficiently large Laplace parameters (line 101); the node records this in the remark Scope and in step 1.

## Gaps
- The referee did not review the exact-arithmetic check of the row-as-source convention (the report's `scratch_bhk/bhk_expand.py`); it is cited, not reproduced.
- The identification with the BHK densities is for a Markov generator; the referee relies on the project's local reference note for the BHK conventions (line 101, link to `LIT_local_times.md`).
- Nothing about the lattice is claimed or reviewed; the four-cycle comparison is a small-system identity check.

## Checked
Line 103: the cubature comparison (four-cycle, orders 6 and 9, against 262,144 sampled fields) "is consistent with the identity within its quoted sampling scale and is presented as a diagnostic". The referee did not rerun it. The referee re-derived the Laplace-inversion, word-expansion and face arguments (lines 99-103) by reading.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
