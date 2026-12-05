# cp-tilt

## Verdict

REVIEW51 verdict row 4, "CORRECT": "The fixed-height tilt has finite-trial rejection. The finite-patch Gibbs kernel has a detectable common reset with probability (pq)^n per two sweeps." Statement 4 of section 10: the |G_xo|^2-tilted Gaussian field at fixed E, b is sampled exactly by the acceptance b^2 |G_xo|^2 and positive normalizer of section 5; "In finite connected patches the conditional (9), with the explicit Gaussian integral in section 5, admits the two-sweep CFTP reset with p, q of section 5 and probability (pq)^n>0." Steps 2-6 of section 5. The constants depend on the volume. The energy-conditioned tilt, the Abel landing tilt and the finite-time landing tilt differ (REPORT51 section 9, C5).

## Repairs

None.

## Gaps

None recorded. Gibbs sampling is optional where independent rejection works; no entropy estimate of the tilted law is needed or claimed.

## Checked

Acceptance bound 0 <= b^2|G_xo|^2 <= 1, the rejection and refresh kernel, and positivity of the normaliser on the plane (step 2); the Schur deletion and the conditional (9) (step 3); the constant-field amplitude and the interval I (step 4); the Gram bound, p, q and the two-sweep coalescence with (pq)^n (step 5); the integral I_d of the normaliser (step 6): read analytically by the referee. The tilted run is a numerical check (see cp-numerics).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
