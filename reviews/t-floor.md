# t-floor

## Verdict
REVIEW11 row C, section 3 full-plane floor (line 5): "Correct as written" ("The adjacent-sum condition bounds the conductances from below, and the buffered deletion and anchored determinant bounds leave the stated transfer base"). Detailed in REVIEW11 section 2, lines 59-71.

## Repairs
None required.

## Gaps
Steps 2 and 4 of the report are width checks of REPORT10 sections 3 and 4 (t-floor depends on b-shell and b-walk); the referee reviewed them at the new width only (lines 61, 69). The referee does not re-derive REPORT10's own bounds.

## Checked
By hand (no computation): width and buffer (line 61); the count 4Rd + 8R^2 + 4R of detuned sites; 4h(4h/a)^(R-3)/gamma < 1; the Jacobian and form estimates (lines 63-65); the free/anchored difference Laplacian has angles (2j-1) pi/(2n+1), giving s_j(L_0^-1) <= 2n/j (line 65); g = 32 gamma e^(D tau)/h = 64 e^(-4 tau sqrt(ell)) (line 67); the six losses (line 71). The exact rational-arithmetic patch check of REVIEW11 section 1 covers the isolated sea, the Schur determinant and the cofactor identities.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
