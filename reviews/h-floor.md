# h-floor

## Verdict

Verdict table rows (REVIEW4 lines 13 and 14): ``§5 steps 4--5, directed and polynomial escape floors: Correct as written. The directed recurrence and the Hermite moment bound control distinct lower estimates'' (line 13); ``§5 steps 6--7, whole-column escape floors: Correct as written. The straight itinerary uses independent columns, and exact moments and a norm remainder certify the displayed floors'' (line 14). Section 4 of the referee text, paragraphs ``Directed escape floor'', ``Polynomial test'', ``Whole-column bounds'' (lines 81 to 89).

## Repairs

None required.

## Gaps

The report does not display the product formula (1) or the final assembly of the whole-column bound; the referee describes the ingredients (lines 81, 87 to 89) and reruns the scripts. The times and degrees chosen for each row of the table are not listed in the report except $Jt=1.62$ at the benchmark; the referee checked ``the chosen time and degree against the displayed lower decimal using interval comparisons'' (line 89).

## Checked

The referee verified the recurrence $Z_d\le a_0Z_{d-1}+Z_{d-2}$ with termination at $0$ and $-1$, the bound at distances $0$ and $1$ and induction, the sum $1+8\sum_{j\ge1}jb_0^{-j}=1+8b_0/(b_0-1)^2$ (line 81), the bracket $\sqrt{N/\beta}+2/\sqrt{1-\beta}$ and its minimum $(N^{1/3}+4^{1/3})^3$ (line 83), the Mehler comparison and the walk count (line 85), the Dirichlet second moment $\sum_j\E l_j^2=2/(d+2)$ (line 87). Reruns: \texttt{probabilities.out}, \texttt{polynomial\_escape.out} (both floors ``round down from the computed ratios''), \texttt{column.out}, \texttt{column\_moments.out}, \texttt{independent.out}; fixed-parameter interval value at $Jt=1.62$: $1.108414202578\ldots\times10^{-15}$ (line 89). Exact finite sums; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
