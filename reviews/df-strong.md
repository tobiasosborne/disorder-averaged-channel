# df-strong

## Verdict

REVIEW54 verdict row 6, "CORRECT": "The three first-order multipliers, second-order face formula, explicit remainders and 8.36e-5 bound hold in the stated regimes. The two-dimensional patch comparisons are numerical observations." Section 6 steps 1 to 5 and statement 6 of section 7.

## Repairs

None recorded. The referee states the rational enclosure of the first-order l^1 remainder at a = 1/20, h = 1/1000 (replacing pi by 22/7 and the tail from n = 21 by a geometric series of ratio 1/20): 0.0000835481868421..., "the enclosure from (14); the much larger general diamond majorant r does not give that number"; the sum itself is about 0.00008351779902. The report prints only "below 8.36e-5".

## Gaps

The expansions are at fixed hopping time a as h tends to 0, with the Dyson tail (8a)^n/n!; "Neither taking a to infinity in the fixed-a error nor using this effective plateau bound at h = .001 is justified" (the plateau bound (11) needs h <= 2^-64, and D(h) <= h/100 needs h <= 2^-512). The two-dimensional patch comparisons are numerical observations; the plateau column of the sample is the diagonal ensemble of a finite patch with no certified volume error at h = .001. The leading edge coefficient is inherited from d-hopping; the Fourier readout, the explicit face-error estimates and the numerical threshold are the additions of the report.

## Checked

Read analytically: steps 1 to 5 of section 6 (the diagonal of the edge map on the launch projection, the plateau coefficient sqrt(pi) h/2, the face expansion and L(a) = a p(a), the effective remainder (13) with the product-density bound, the small-a check). Numerical: the referee reproduced the 16,000 seed-54900 open 7 x 7 binary64 diagonalisations and their means and standard errors (sampled; see df-numerics) and states the rational majorant above. Transcriber's own recomputation, not the referee's: the sum and the rational majorant at a = 1/20, h = 1/1000 to 30 digits agree with the referee's two numbers.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
