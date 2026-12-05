# n-exp2

## Verdict
not refereed. The source (EXP2.md and exp2/) was not read by a referee model.

## Repairs
None (no referee report exists).

## Gaps
Everything: no referee reviewed the source. The numbers are sampled and were produced by the report's author model; the estimator (importance sampling with path and endpoint tilts) and its weights were not independently derived or re-run by anyone else.

## Checked
Nothing by a referee. The node writer copied the tables from EXP2.md and compared a selection of numbers with `exp2/distances.csv` and `exp2/fits.json` (profile widths, plateau and crossing at the cited points, field counts, free-exponent intervals, the three $p$-values at $\sigma/J=24$, the minimum gaps and the sum-rule residual); nothing was recomputed.

## Audit (campaign 3)
A second agent compared the node with EXP2.md and with `exp2/distances.csv`, `exp2/fits.json`, `exp2/validation.csv`, the logs and the archive file names: every tabulated value of (a), (c), (d), (e), (f) and the estimator table of (g) agrees with the data files; the field counts were recounted and the owner's unreconciled count is resolved (per-stratum counts in the run commands; see the last remark of the node and `consolidation/audit/n.md`). Qualifications were added so that nothing reads as a law; no number was changed. This is a transcription audit, not a referee report; the status stays `numerics`.

## Scope of this record
No referee read the source report or the node file; the node file is a transcription of an unrefereed experiment.
