# cp-debias

## Verdict

REVIEW51 verdict row 2, "CORRECT AFTER REPAIR" (the repair concerns the sampler's finite-bit verification): "The random-level estimator has finite second moment and finite expected real-arithmetic work under the stated schedule." Statement 2 of section 10: "the random-level construction (8) with gamma = min(log 4, lambda/(2eJ)) is an unbiased Abel escape estimator with finite second moment and finite expected real-arithmetic work under iid Gaussian disorder. The stratified rounding identity in section 7 applies to certified enclosures independent of its fresh uniform." Steps 4-6 of section 3. It is an unbiased ESTIMATOR, not a landing sample.

## Repairs

None specific to this node beyond the sampler repair on which it depends.

## Gaps

None recorded. Retrospective sampling (an exact event) and random-level debiasing (an estimator) are distinct constructions; only (8) together with a cost bound gives finite variance and mean work (REPORT51 section 9, C3).

## Checked

Second moment as the sum in (8), weighted Cauchy-Schwarz summability of E|Delta_j|, the finite expected real-arithmetic work, and the rounding identity: read analytically by the referee (steps 4-6 of section 3; section 7).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
