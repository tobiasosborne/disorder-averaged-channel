# cp-numerics

## Verdict

REVIEW51 verdict row 6, "CORRECT AFTER REPAIR as numerical observations and frozen-field enclosures. ... Sample means and SEs have numerical status." Section 8 ("Benchmark audit"): the referee replayed the initial tests, smaller-patch sets, fixed-radius comparisons, shifted-grid rounds, matrix diagnostics and the tilted run. The node states no theorem; the comparator table states that the sampled means do not narrow the population intervals. The four reset decisions are certified for their frozen inputs and all exterior completions; they are four individual draws with no inference about frequencies.

## Repairs

The arithmetic wording of sections 7-8 is used. Where the report's paired-difference table at 0.1J differs from the referee's, the referee's value is given in the node.

## Gaps

Everything is sampled or floating point. Timings are observed costs on a shared machine. The slow-rate values rest on two fields and one field respectively. The 0.03J fixed-radius comparator was not run (1,671,849 sites exceeds the 10^6 budget).

## Checked

Replay of the author's scripts reproduced the numbers within binary floating differences below 5e-14 (wall times omitted); the floating-point matrix diagnostics (diameters 0.0014116267 to 0.0007080474, 0.0013104246 to 0.0009357619, 0.0010915419 to 0.0009259416; centre disagreement below 6.5e-14); the spatial errors of the four reset decisions below 5e-7.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
