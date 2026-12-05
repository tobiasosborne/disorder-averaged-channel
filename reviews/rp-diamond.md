# rp-diamond

## Verdict

Verdict table row 1 (REVIEW49 line 7): "1. Whole-diamond Schmidt tail | **CORRECT** | The stated constant follows from the reported entrance argument. REVIEW48 has a stronger bound at every positive radius before capping at one. The exterior vacuum is an admissible product factor and can fail to be a Schmidt vector." Audit of section 2 steps 1 to 3 and 5 (lines 17 to 27 and 31) and statement 1 of section 7 (line 174), which gives the squared-distance bound 4·6^r z^{2r+2}/[(r+1)!]^2 and says "The preferred already-refereed statement uses A_r(z) of §2 in place of the weaker constant". Status checked (the sufficient radii and the patch charge recomputed exactly).

## Repairs

None required. The node states the report's constant (the weaker one), as statement 1 does, and records in a remark that `tt-diamond` has the stronger bound A_r and is the preferred statement, with the radii 30/31, 39/40, 52/53 against 26/27, 33/34, 43/44 as the referee prints them (line 27). The cubic example for the exterior vacuum (line 29) is the node `tt-vacuum` and is not restated.

## Gaps

Not reviewed or not claimed: any lower bound on a rank; individual virtual-bond spectra (the referee, line 31: "Per-edge spectra or restricted internal PEPS ranks require additional information"); the error of an implementation (evolution and truncations). The comments of REPORT49 section 3 step 5 on `ft-costs` (d) and `sp-frame` (b) (referee, line 33) are comments on other nodes; they are recorded in a remark and no statement depends on them. The referee names tn-dilation (a), (b), equivalently ft-certificate (a), as the earlier nodes; the node cites tn-dilation.

## Checked

Exact arithmetic by the referee (review49_scratch/exact_checks.py, output exact_checks.log): the shell enumeration for r = 0,...,19 asserts that the number of edges from S_r to S_{r+1} is 8r+4 and that the maximal sum of the parent numbers of the children of a site is 4 at r = 0 and 5 for r ≥ 1 (the sharper constant of A_r; the node's own proof uses the cruder bound 6); (5/4)^7 < 5 < (5/4)^8; exact rational scan, over r < 200, of the first radii with the coefficient 4·6^r and with min{4·5^r, 5·4^{r+1}} below the tolerances 0.01 and 0.001 at z = 47/10, 6, 8: "radii 47/10 30 31 26 27", "radii 6 39 40 33 34", "radii 8 52 53 43 44". Not recomputed: the entrance and Duhamel steps, the Cauchy-Schwarz norm bound, the Schmidt overlap argument, the conditioning inequality and the PEPS rank bound (audited analytically).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
