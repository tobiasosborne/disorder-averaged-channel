# s-numerics

## Verdict

Not refereed as a numerical claim, with one exception. REVIEW2 table line 20 (section 8.2 step 1, energy-proposal description for the two-site base and paired levels): ``Wrong''. Reason: ``\texttt{two\_site.py} uses $N(0,0.9^2)$ on the full line. The truncated Gaussian--uniform mixture is used by \texttt{cavity.py}.'' REVIEW2 section 7 (lines 122--136): the aggregate table and the bounded-IID interval endpoints were reproduced from the supplied raw draws; the large production simulations were not rerun.

## Repairs

The description of the sampler in section 8.2 step 1 of the report was replaced: the node states the Gaussian--uniform mixture on $[-9,9]$ only for the one-site (cavity) levels (part (c)) and does not state a mixture for the two-site estimator; the remark \emph{Withdrawn} records the referee's correction and the referee's bound on the omitted high-energy part.

## Gaps

The numbers of the tables are sampled and were not rerun, apart from the aggregation. The trimer quadrature, the two-site importance sampler, the periodic references, the radius slopes and the $95\%$ intervals were not independently reproduced. The projective, trimer and other small-graph checks concern the formulas on those graphs.

## Checked

The referee reproduced the aggregate table and the bounded-IID interval endpoints from the supplied raw draws (\texttt{review2\_scratch/tables.out}); checked that the radius-$96$ spatial allowance is below $0.001143$ and the one-box energy allowance below $0.0000190$; did not rerun the large production simulations. The referee's own $7\times7$ axial computation is recorded in s-coefficient.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
