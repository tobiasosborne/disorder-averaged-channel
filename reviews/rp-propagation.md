# rp-propagation

## Verdict

Verdict row 2 (REVIEW49 line 8) covers section 4 of the report; the audit of the parts of this node is section 3.3 steps 1 to 3 (lines 71 to 77) and statement 3 of section 7 (line 176): "The exact-arithmetic launch-vector error of Chebyshev/Bessel propagation through degree m is at most 2^{1-m}e^{3aT/4} for |t| ≤ T ... This assertion uses no earlier project node. The uniform additional probability error for passage from B_52 to the plane through J|t| ≤ 16 is at most 4√2·16^53/53! < 0.000009. Earlier nodes for the volume charge: z-finite-time, proof ⟨1⟩6 / ⟨2⟩1, and ft-costs (c). The volume inequality is a specialization of those nodes." Status checked (the patch charge recomputed exactly).

## Repairs

Line 77 replaces the report's last enlarged mean (a sampled quantity; recorded in `rp-numerics`). Line 73: the one-field agreement at 1.1e-14 and the timings are floating point and make no rounding-error claim; the node says that (a) is exact arithmetic. Line 75: the claim concerns the difference of escape probabilities (the report's "squared-probability difference"); the node states it so.

## Gaps

Not claimed: any rounding-error bound of an implementation; the sampled paired differences 105^2 - 25^2 (line 77: they estimate small-box bias and carry sampling and floating-point uncertainty); the plane value of the sampled mean. The referee audited the Chebyshev tail analytically.

## Checked

Exact arithmetic by the referee (review49_scratch/exact_checks.py, output exact_checks.log): (566/100)^2 > 32, so 4√2 < 5.66, and 566/100·16^53/53! < 9/10^6; the printed rational value is 1654419853458582103406571230634832378250515638648832 / 189842953981945752963601037483583040530026044317626953125 (about 8.71e-6). Not recomputed: the Chebyshev/Bessel tail and the half-plane/Duhamel steps (audited analytically); the cited parts of z-finite-time and ft-costs (c) were compared with the node's proof by the transcriber and agree.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
