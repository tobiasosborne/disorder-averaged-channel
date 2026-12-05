# zb-fits

## Verdict

Verdict table row 7 (REVIEW42 line 13): "7. Benchmark fits | CORRECT as NUMERICS | Reproduced sample statistic and extrapolation. No theorem about a sufficient radius at the benchmark." Line 158: "Item 7 may be recorded as sampled numerics." The status of the node is numerics: the referee's verdict is on the reproduction, not on a proof.

## Repairs

None.

## Gaps

No theorem about a sufficient radius at the benchmark (line 13, line 158). The fit is an extrapolation of sampled widths at one energy and two exponents; the referee does not assess whether the fitted decay persists, and does not address the depletion maximum. "No sample enters items 1-6" (line 107).

## Checked

Line 107: "Both seeded benchmark commands reproduce every displayed statistic apart from timings. The fit command reproduces the saved output exactly. It gives 446-464 at s=.8 and 501-518 at s=.65, at E=0 for the full-box term. The s=.8, r=96 largest-sample share is .20823." Outputs: review42_scratch/benchmark.out, benchmark-large.out, fit_benchmark.out. Sampled evidence; floating-point arithmetic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
