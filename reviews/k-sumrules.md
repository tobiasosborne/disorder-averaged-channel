# k-sumrules

## Verdict

REVIEW8 table: line 15 (row "§1.2, O1"): "Correct as written" ("The first absolute spectral moment permits ordinary integration by parts of the reference-subtracted cumulative measure."); line 16 (row "§1.3, O2"): "Correct as written" ("Projection block norms, a tracial block identity, and the averaged unitary correlation give the three detuning constants."); line 17 (row "§1.4, O3"): "Correct as written" ("The eigenbasis Lipschitz comparison has constant one and passes to expected columns by interior box convergence."); line 18 (row "§1.5, O4"): "Correct as written" ("The open-box gauge curve is isospectral and its occupied curvature gives the displayed positive axial f-sum."). Detailed review: REVIEW8 §4, lines 110 to 118.

## Repairs

None required.

## Gaps

O1: the referee notes that no small-gap truncation estimate follows from the scale 1/T of the kernel (line 110); the truncation to |g-g'| < 1/T needs an error bound that is not given. O4 is correctly kept in finite volume; an infinite-volume zero-frequency version is not established, and a torus flux is a different perturbation (line 118). The finite-dimensional layer-cake input of §1.1 is not used in O1 to O4 and is recorded in `k-entropy`.

## Checked

Lines 110 to 118: Taylor formula for f in C^2 or with locally absolutely continuous f'; integrability of the cumulative from the first absolute moment; domain argument for the commutator identity; block norms and the samplewise 16 J^2; cyclic trace for the 4 J^2; conjugation by U_t is a strongly continuous unitary group on trace L^2, giving 8 J^2; Hilbert–Schmidt comparison with constant one (attained for linear f); interior-box limit and clipping for O3; second-order perturbation and double commutator -(x_j-y_j)^2 H_xy for O4. No numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
