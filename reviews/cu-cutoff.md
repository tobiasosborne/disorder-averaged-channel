# cu-cutoff

## Verdict

REVIEW25 summary table, target 10 (Cubic obstruction and growing window, §§8.4, 10): "CORRECT for the obstruction." Audit §6, first paragraph ("§8.4 steps 1–2") and transfer row d-structure 9.1–9.7. Accepted statement 10, first three sentences.

## Repairs

None required. The planar log cutoffs are the earlier argument of d-structure step 9; the cubic part is the Fourier computation, a change of step 9.3.

## Gaps

- The obstruction closes only the diagonal-cutoff proof of bounded scalar fixed observables on Z^3: "The space of cubic bounded fixed observables is undetermined by this argument"; the node gives no nonscalar fixed observable (open, cu-open).
- Step 9.4 of d-structure (recurrence) is therefore unavailable by this route; steps 9.5 to 9.7 give no unconditional cubic fixed-observable result (REVIEW25 transfer row).
- The plateau form in (c) is read as in d-structure step 9.2 (the report states it "by the row/column sums", valid in the pure point regime).

## Checked

REVIEW25 §6: w(k) = 4 sum sin^2(k_j/2) >= 4|k|^2/pi^2; the ball of radius sqrt(3) pi gives int w^{-1} dk/(2 pi)^3 <= pi sqrt(3)/8, recomputed by the transcriber; Fourier inversion at zero and Cauchy-Schwarz; the planar edge count 4(2n+1) and the cutoff sum 8(1+log m)/log^2(m+1). Exact arithmetic only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
