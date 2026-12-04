# h-direct

## Verdict

Verdict table rows (REVIEW4 lines 16 and 18): ``§6 step 4, direct escape and return at 21: Correct as written. The relaxed walk count and static band integrals give $P_{10}<.001949$ and $\Pi_0>.00897$'' (line 16); ``§7, inverse-rate bracket at 21: Correct as written. The tilted matrix has a positive supersolution, and arbitrarily narrow bands suffice for the upper rate'' (line 18). Referee text: ``Disorder 21'' (line 99) and section 6 (lines 115 to 117).

## Repairs

None required.

## Gaps

The sentence ``Neither a limiting rate nor the ratio-two target follows'' is the report's (line 191), not the referee's; the referee gives the bracket $[\log2.26,\ 5.86865]$ with endpoint ratio below $7.20$ (line 117). The rational value of the edge weight used in the tilt computation is not stated by the report or the referee. The statement that the report's earlier sampling interval for the return plateau at $21$ remains more informative is the report's (line 6) and is not discussed by the referee.

## Checked

The referee reran the spatial computation (\texttt{review4\_scratch/side.out}): the upper values for $d=11$ and $5$ are $.00194855968$ and $.272656391$, rounded upward (line 99); the tilt at $z=2.26$ gives $\max(Mv)_i/v_i\le.9997961<1$ (line 115); the upper rate value $5.86864358116\ldots$ (line 117, \texttt{independent.out}). The 20-state count is a valid upper count (``Reversal and three consecutive quarter-turns of the same sign are forbidden in a self-avoiding walk'', line 99). Exact integer and rational arithmetic; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
