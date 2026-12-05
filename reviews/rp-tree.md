# rp-tree

## Verdict

Verdict table row 3 (REVIEW49 line 9): "3. Scalar tree identity, fitted tests and obstruction | **CORRECT AFTER REPAIR** | The equality and coefficient one per occurrence hold. For the fitted-test bound require integrability under both laws and use joint essential oscillation." Section 4 ("Replacement for the statement and proof of (2)", lines 96 to 114) and statement 4 of section 7 (line 177), first part. Status accepted.

## Repairs

1. Integrability: each fitted test must be measurable and integrable under both pi_v and nu_v (lines 9, 104). Applied in the hypotheses of (b) and in step 5 of the proof.
2. Joint essential oscillation: osc_v g = ess sup - ess inf over pi_v + nu_v, allowing +infinity (lines 9, 104); the report's oscillation "on the union of the two relevant supports" is replaced. Applied in (b) and step 5.
3. The hypotheses of the replacement statement (independence, deterministic measurable merges, bounded measurable real root test, fixed probability rules per occurrence, learned rules fixed with fresh independent true leaves, independent draws also for copies of the same rule, fixed postorder, frontier definition of the mixed test) are those of lines 96 to 98 and are the statement's setting.

## Gaps

Not claimed: any estimate of the accuracy of fitted tests against the mixed tests (line 114); the continuum energy integral (line 110: it requires a separate quadrature comparison); unbiasedness of a trained output. fm-tree (d) gives a different uniform test-space bound (a comparison, line 114). The identity uses no earlier node (line 177).

## Checked

Exact rational arithmetic by the referee (exact_checks.py): two two-leaf toy cases: f = xy with the point values 2/3 and 0 (residuals summing to 4/9) and the additive f = x + y (both occurrences of a repeated law contribute 2/3). These check bookkeeping and code; the proof is analytic and was audited, not recomputed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
