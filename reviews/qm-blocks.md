# qm-blocks

## Verdict

REVIEW39 summary table, item 2 (B) (line 8): **CORRECT** (``Whole-plane antidegradability via unflagged principal-block tests and symmetry reduction''). Audit B.1 to B.5 (lines 31--44): the two-receiver cut loses at most the sum of the two discarded receiver masses; $b_m\ge b_n-2(q_m-q_n)$; the defects increase, are at least $-q_m$ and have a limit in $[0,1]$; at trace one both positive marginal differences vanish and `qc-reduction` (a) gives a plane antidegrader; strong duality on the allowed supports (B.3); antiunitary checkerboard symmetry also after window averaging, and ``No reflection sector of the *target state* has been discarded'' (B.4); dimensions $d_{\nu\eta}$ (B.5). Accepted statement 2 (line 153).

## Repairs

None required. The referee notes (B.2) that for the separate assertion at the thresholds of `qa-rectangle` (a) one applies the union bound to a broadcast of the flagged compression, counting each flag in its marginal with probability $q_m$, and that ``This only gives $w_m\le0$ for that test''; the node states this as part (e) of the statement and in the proof step.

## Gaps

No sign of any defect is established, and neither antecedent of the report's item 1 of \S6 is: ``Neither antecedent is established'' (line 145). Part (e) is the passage of each fixed test separately at the thresholds of `qa-rectangle` (2), not a uniform statement over $m$.

## Checked

The author's script `theory/large_t/scratch39/check_exact.py` was rerun by the referee (line 135) from the project root: for $m=0,1,2$ and $(\nu,\eta)=(++,+-,-+,--)$ the block dimensions are $(2,0,0,0)$, $(42,30,30,30)$, $(240,210,210,210)$; the checkerboard sign was also checked. Exact counting; no SDP was solved and no disorder sampling was used.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
