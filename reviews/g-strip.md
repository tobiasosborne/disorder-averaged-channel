# g-strip

## Verdict

REVIEW7 table line 16, row "§6, measured quantities and numerical interpretation": "Correct as written". Reason: "The archive gives full Abel rows and supports both offset fits over the measured distances." Detailed in REVIEW7 §5, "§6, lines 167–177 and front-page summary" (lines 79-83).

## Repairs

None required.

## Gaps

The referee did not rerun the strip experiment or the bootstraps (REVIEW7 line 19); it read the archived arrays and code. The strip data cannot select a square-root or cube-root asymptotic scale (line 83). The fit concerns marked gap medians, while the reported half times come from the full Abel response. The subjective probabilities are judgments, not results. Thermodynamic limit and arbitrarily fine gap resolution are not certified. The last cell (d=18 at h=1/21) has about 1.85 effective draws.

## Checked

From the saved arrays (lines 79-83): sampler, proposals, likelihoods, ratio normalization, Householder reflection and complement eigendecomposition agree with the text; each 1-K_A is a logistic function of 2(log(JT)-Y_k); grid interpolation finds the first sampled half crossing; draw counts 4,096, 24,576 and 12,288 agree with run.sh; the 600 multinomial block resamples use the same block multiplicities within each observable; effective sample sizes agree with the diagnostics, last width-three cell at h=1/21 gives 1.8468079 effective draws with 73.49 percent of the weight from one draw; largest saved weighted sum-rule residual 2.421e-15; the 64,000-field width-three check matches the cited plateau and Abel fraction; the finite-d bridge sampler medians multiplied by ell = log 21 agree with the report; squared standardized residual sums 1.1422 (alpha = 1/3) and 1.0030 (alpha = 1/2), difference about 0.14 across four degrees of freedom; no-offset regressions and plateau drifts numerically as reported.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
