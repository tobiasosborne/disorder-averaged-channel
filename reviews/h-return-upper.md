# h-return-upper

## Verdict

Verdict table row (REVIEW4 line 15): ``§6 steps 1--3, return upper bounds: Correct as written. The commutator is orthogonal to the stationary component and the polynomial trial residuals are exact.'' Section 5 of the referee text, paragraphs ``Commutator trials'' (lines 93 to 97) and the table (lines 101 to 111). Scoreboard row (line 17): ``All 20 endpoints round outward from the appropriate estimates.''

## Repairs

None required.

## Gaps

The referee does not list the parameters behind the escape upper endpoints at $12$, $6$, $4$, $2.309$; it states which method supports each endpoint (line 101: ``The escape upper uses the band retention estimate at 12, 6, 4 and 2.309''). The report's $\Pi_0$ in (8) is read as the averaged plateau; the referee writes ``the return plateau'' without distinguishing (line 93).

## Checked

The referee reran the polynomial trials (\texttt{review4\_scratch/commutator.out}), the frozen witness in read-only mode (\texttt{adaptive\_return.out}) and an independent evaluator (\texttt{independent.py}): the frozen witness's exact squared norm lies between $.49032735$ and $.49032736$, approximately $.490327351001577$, so $.49032736$ and $.490328$ are valid (line 97); scalar trial values $.91706538295\ldots$ at $21$ and $.87518602637\ldots$ at $12$ (line 95), with the erfc integrals evaluated by a finite alternating series on arguments below one; the final residual numerator and denominator are integers with a final upward decimal round (line 97). At $2.309$ the independent value for the escape upper bound is $0.9999974922757\ldots$ (line 111).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
