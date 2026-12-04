# g-joint

## Verdict

REVIEW7 table lines 3 and 4, rows "(1), ordinary average and square plateau in the joint limit" and "(1), square prefactor and half-plateau value": both "Correct as written". Reasons: "The uniform errors in (6) are negligible on the coefficient scale, and the excursion cut has the stated bridge-range limit." and "The factor 1/ell follows from the d-1 pivot logarithms, and the range CDF gives xi=1.412762275...". Detailed in REVIEW7 §1, "Relative error and constants, line 130 and (1)" (line 41).

## Repairs

None required.

## Gaps

The referee relies on REPORT5's bridge local limit and invariance principle without re-proving them. The window d <= 10^{-3} log(ell) is a sufficient condition from error estimates; no crossover at its endpoint is claimed or reviewed. The relation to fixed disorder is not reviewed here (see g-bounds).

## Checked

Numerical evaluation by the referee (REVIEW7 line 41, auxiliary run check.py, check.out): solving F(z) = 1/2 gives z = 1.2234880197247818..., xi = 1.4127622750767698...; the numerical square prefactor 4 sqrt(3 pi/8) = 4.341607527349606.... Analytic: C_d(infinity) = sqrt(3 pi/8)(sqrt(8/pi))^d d^{-2}(1-13/(20 d)+O(d^{-2})) grows with d so division preserves convergence of the absolute error; rotation of the zero-sum uniform-step bridge at its minimum; the maximal adjacent sum is within one of twice the range; floor constraint gives tau/sqrt(d) -> xi with tau <= d eventually.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
