# e-square

## Verdict

Not refereed. REVIEW.md does not discuss REPORT sec. 5 (derivation D, numerics N).

## Repairs

None (not refereed).

## Gaps

All of it: the horizontal-word comparison, the column-by-column transfer, the second Brownian bridge, the complex saddle, the Stirling step, the small-delta expansion. The coefficient of the first finite-d correction at fixed delta > 0 is not derived (report); domination deteriorates as delta_d -> infinity.

## Checked

Nothing by the referee. The report's own sampled finite-volume diagnostics (sec. 5.7): delta = 0.04, 0.15, 0.4 at d = 128: 0.7443(19), 0.3245(26), 0.04505(86) against 0.74194, 0.31352, 0.03941; sigma = 2.309, delta = 0.4: F = 0.03941(3), ratios 0.05043(103), 0.04505(86), 0.04296(72), 0.04076(38) at d = 64, 128, 256, 512; clean outputs agree with exact Bessel tails to 1e-13. The report calls this a finite-volume diagnostic, not a certified error estimate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
