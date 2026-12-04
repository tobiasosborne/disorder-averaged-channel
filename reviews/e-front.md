# e-front

## Verdict

Not refereed. REVIEW.md does not discuss REPORT sec. 6 (derivation D, numerics N).

## Repairs

None (not refereed).

## Gaps

All of it. Constants c_J are not calibrated; the Airy expansion is proved only for 8/9 < alpha < 1 (leading term for alpha > 7/9), the velocity law for alpha > 2/3, all by the report's own bound (6); standard Bessel and Airy turning-point asymptotics are used without a literature reference.

## Checked

Nothing by the referee. The report's checks (sec. 6.5): clean scaled second coefficient at m = 2t, t = 32, 256, 8192: 0.23663, 0.23598, 0.23484 against 0.23414; open squares of side 69, 109, 185, sigma = t^{-0.97}, 24 Gaussian draws each, escapes 0.18168(19), 0.13825(5), 0.10551(1) at t = 8, 16, 32 (sampled). They test direction and size only, not the sharpness of the exponent in (6).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
