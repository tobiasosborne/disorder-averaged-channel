# h-return-lower

## Verdict

Verdict table row (REVIEW4 line 12): ``§5 steps 1--3, spectral mass, retention and sparse-site return: Correct as written. Min--max, positive definiteness and mass transport give the three successive estimates.'' Section 4 of the referee text, paragraphs ``Spectral mass'', ``Retention'', ``Sparse-site return'' (lines 75 to 79). Scoreboard row (line 17): ``All 20 endpoints round outward from the appropriate estimates.''

## Repairs

None required.

## Gaps

The report does not display the final formula of the sparse-site bound or the parameters $(e,K,v_*,l,n)$ chosen by the search; the referee states that ``the search used to select parameters is followed by interval evaluation'' (line 79) and checked the fixed-parameter values, but does not list the parameters. The referee does not state the distance used for the allowance $b_l$. The node writer wrote the bound (2) of the node from the report's description of the steps; this is not a formula that the referee displays.

## Checked

The referee reran the sparse-site computation (\texttt{review4\_scratch/rare.out}) and fixed-parameter checks (\texttt{independent.out}). At $2.309$ the independent fixed-parameter value of the return lower bound is $7.2725272334\ldots\times10^{-8}$ (line 111). The Chernoff bound with an upper mean is valid because the bound increases in the mean up to $n$ (line 79). At $2.309$ the selected $l=22$ gives divisor $25$ (line 77). The Mills substitutions were checked (line 75). All are evaluations of explicit formulas on the model distribution; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
