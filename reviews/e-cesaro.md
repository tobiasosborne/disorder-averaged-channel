# e-cesaro

## Verdict

"Section 8.3 is correct as written" (REVIEW line 5); "Step 3, finite-count integration and spectral plateau --- correct as written" (line 46); "I found no error or missing estimate in the requested steps" (line 5).

## Repairs

None required.

## Gaps

A rate for the remaining limit T -> infinity depends on close-gap mass and is not supplied (report). No instantaneous plateau rate. The referee did not approximate the infinite-volume plateau numerically (line 77).

## Checked

Referee verification (lines 46-48): inequality h <= ceil(24Jt) equivalent to t > (h-1)/(24J), boundary of zero time measure; time powers t^{h-r-j}; for JT >= 2 the window error is bounded by the finite-count error at a = JT since both terms decrease in a; spectral measure total variation <= 1 by Cauchy-Schwarz over Borel partitions; dominated convergence for the diagonal measure; the same phase argument on (0,T) gives the identical Cesaro plateau; valid with continuous spectral components.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
