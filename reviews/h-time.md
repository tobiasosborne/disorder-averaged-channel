# h-time

## Verdict

Verdict table row (REVIEW4 line 19): ``§8, explicit time-to-plateau bounds: Correct as written. The finite-patch estimate combines with both explicit truncations and the three examples round upward.'' Section 7 of the referee text (lines 121 to 125): ``The benchmark scope statement agrees with REVIEW3.''

## Repairs

None required.

## Gaps

The one-cut estimate (REPORT3 (24) to (26)) is an input from REVIEW3; the referee ``used'' it after checking (line 24, line 121). The referee does not say which row of the certificate table gives $\alpha(h)$ at $21$ and $12$ in the examples. No benchmark version of (9) is claimed by the report or the referee (line 125).

## Checked

The referee reran \texttt{times.py} (\texttt{review4\_scratch/times.out}): the three examples round upward from $3.36499094809\ldots\times10^{10}$, $3.57211471004\ldots\times10^{14}$, $2.24859010289\ldots\times10^{18}$ (line 125). Verified by hand: $1+\log x=u+2\log u\le2u$ at $x=4B u^2$; the envelope decreases for $x\ge e$; $y_0\le2K'\log(2K')\le(2K')^2$ and $y_0\ge2D'$ (lines 123 to 125); at $21$ the simple count gives $S=4/[3(1-3a)]$ including the trivial path (line 125).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
