# fm-numerics

## Verdict

NUMERICS, reproduced; not refereed as mathematics. Verdict table row 6 (REVIEW47 line 12): "6 | NUMERICS, REPRODUCED | Plain sampling had the smaller discrepancy in all 27 comparisons under the specified query charge. An uncompressed eight-level join passed a direct-solve check." Section 6 "Numerical comparison and uncompressed-tree test", steps 1 to 6 (lines 130 to 152); line 199: "The 27-way comparison enters as NUMERICS, with its geometry, tested spaces and query convention given in section 6." The referee's own limits (step 6, line 152): "The test has narrow scope: three specified spaces, seven reductions, three caps and heights, a central B_1 detector and one logical-query metric. It does not settle the R=10 benchmark, a limit in patch size, minimax or expected superiority over all positive rules, or the cost of a parent-observable-adapted test space. For this pilot, matching the chosen features to high precision failed to control the final scalar."

## Repairs

None required. The labelling follows REVIEW47 step 4 (line 148): "These are 27 observed comparisons with a shared reference, rather than 27 independent trials"; the sampled paired change on enlargement ("about 0.0052 at the smallest height, comparable to the small plain discrepancies") is kept beside the tables (step 6).

## Gaps

Everything in the node is a sampled or floating-point number on one finite patch: no certificate, no infinite-volume statement, no R=10 statement, no ordering of all test spaces. The cost charge is a count of requested solves; "The timing or arithmetic cost of LPs, storing witnesses, spectral preprocessing and small versus full solves can differ substantially. The run did not optimize either method's elapsed time" (line 146). Some plain realizations repeat across controls because their seeds and budgets coincide (line 148).

## Checked

Reproduced by the referee (lines 138 to 150). Reference: "Rerunning from the documented seeds gives the following sampled statistics, with centered sample standard errors" (ED means 0.32351569, 0.52788564, 0.66851249; SE 0.00119455, 0.00181203, 0.00215129; paired 24^2-16^2 means over 128 fields 0.000007393, 0.000410667, 0.005205134 with SE 0.000002683, 0.000092028, 0.000574492). Line 148: "I reproduced all 27 inequalities between the observed absolute discrepancies. The signed cap-16 response errors are +0.01663505, -0.15908983, -0.10887105, and the matched plain errors +0.00170018, -0.00183767, +0.00397540. The tree discrepancies are about 3.54, 22.03, 12.65 times the iid RMS scale"; pilot feature residuals below 4e-14; grid versus same-witness-list integrated ED changes any estimate by at most 1.27e-5; "The cap-4 banded direct solves reproduced both estimators at all three heights within 1e-14". Line 150: the referee's full eight-level no-recompression Schur tree on the 16^2 geometry (four leaves with two unequal-weight real values, 16 combinations, direct enumeration and direct full-matrix solves at three shifts per run including unequal energies and an advanced shift): "maximum marked entry discrepancies 3.69e-15, 1.24e-14, 1.12e-13 at the three heights, and maximum weighted observable discrepancies 4.72e-16, 2.44e-15, 2.85e-14" (the referee's log exact_tree.log prints 3.694e-15, 1.238e-14, 1.118e-13 and 4.718e-16, 2.442e-15, 2.842e-14). Scripts and logs (theory/large_t/review47_scratch/): numerics_summary.py and numerics_summary.log (errors, counts, "Lower plain discrepancy in 27/27 comparisons"), exact_tree.py and exact_tree.log, replay/checks.log, replay/banded.log, replay/{patch.py, pilot.py, checks.py, banded.py, tree.log, pilot.log}. Run conditions: "single-thread BLAS, separate allowed CPU affinities and nice level 10" (line 177). All figures are sampled (reference and paired volume tests) or floating point (the rest).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
