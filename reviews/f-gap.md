# f-gap

## Verdict
Accepted, with one repair. REVIEW3 table line 20: "(13), inverse minimum gap, (14), and beta_N: Correct as written. The effective hopping gains a power outside short root and pole intervals, and the polynomial slope estimate controls the oscillatory remainder." Table line 19: "section 6.5 attribution of the power rate to Riemann-Lebesgue: Correct with a repairable gap. This step yields o(1/T). For the power in (4), cite the quantitative argument immediately below it." Table line 18 also records that "the rate in (4) follows from the quantitative part of section 6". Text: section 4 (lines 85-95).

## Repairs
Section 6.5 (line 93, table line 19): Riemann-Lebesgue gives only o(1/T) in the Cesaro average and the ordinary ensemble limit; the power T^{-1-beta_N} comes from the quantitative argument. Applied in the statement (parts (b) and (c), last sentence), in proof step <1>2 (the Riemann-Lebesgue step is credited with o(1/T) only, and the report's phrase "proving (4) simultaneously" is dropped), and in the remark Repair.

## Gaps
- Everything is on a fixed connected finite patch; no bound uniform in N, and the leading nonzero power is unknown (report's own caveat; the referee does not claim more).
- The referee did not rerun the numerical identity check of section 6 (supplied output used as a diagnostic only, line 33).
- The referee writes the Gaussian probability bound as C delta^{2/D_*} (1+M) before the weaker stated O(delta^{1/D_*}); the node keeps the report's weaker statement and records the referee's form in the remark Scope.

## Checked
Lines 85-95, by reading: the second elementary symmetric function of Im G, the Schur complement with Im W >= eta I, the completed square giving the flat integral (pq-v^2)(pq+u^2)/q, the numerator degree m-d+1 with potential-independent leading coefficient J^d, the root and pole intervals of total length at most 4 N eta^gamma and the exponent 1-N gamma > gamma, the resultant argument that gaps are nonconstant, the degree D_* = 2 N (N-1)^2 and exponent 4(N-1), the cost delta^{-4} of the first derivative, and delta = t^{-1/8} giving both exponents including beta_N. The referee ran no sampling.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
