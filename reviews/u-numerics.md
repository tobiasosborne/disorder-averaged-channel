# u-numerics

## Verdict

REVIEW16 summary table (line 14), item 5: **CORRECT** ("The sampled numbers reproduce … The sampled numbers have no theorem status"). §5 "Sampled rerun" (line 196): "The produced rerun_results.txt agrees with the submitted text output. The distance-eight log crossings are 3.03, 3.85, 5.98, with single-chain plateau shares 0.05, 0.15, 0.57, in the order σ/J=2.309, 6, 12. All nine submitted arrays and the plotted PNG reproduce exactly. The stated bootstrap intervals at distance eight reproduce, as do the reported RMS residuals 0.020, 0.030, 0.162 from the five rounded weak-disorder entries." REVIEW16 §6 statement 5: "The sampled crossing table may be recorded as sampled evidence."

## Repairs

None. The status is numerics; the node has no proof and every number is labelled as sampled.

## Gaps

- The interpolated crossing at σ/J = 12, d = 32 is NaN and its plateau estimate is about 1.6×10⁻³⁶; bootstrap percentiles of resampled, sometimes finite, grid crossings there "have no useful accuracy interpretation"; the script's absolute truncations and eigensolver resolution limit such tails and roots within each chain are correlated (line 196). The table provides sampled observations "with no inference about the time exponent".
- The report prints the RMS residual 0.031 for √d; the referee's rerun gives 0.030 (line 196); both are recorded in the node.

## Checked

- Rerun of `sample.py` (three disorders), `analyze.py`, `plot_samples.py`, `check_exact.py` and the referee's `referee_exact.py`: the sampled arrays and the table reproduce exactly, and the exact-arithmetic identity checks pass (REVIEW16 §5, lines 184–196). Sample sizes: 32 chains of length 1024 at each disorder, 93 launch sites per chain.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
