# h-criterion

## Verdict

Verdict table (REVIEW4 lines 3 to 5): rows ``§1 steps 1--2, conditioning and signed allocation: Correct as written. The same-sign total dominates both the net modulus and every selected term'' (line 3); ``§1 step 3, two-site Schur complement: Correct as written. Eliminating the doubly depleted graph gives off-diagonal entry $-K$, and the source components are independent of $v_j$'' (line 4); ``§1 step 4, path bound and continuation: Correct as written. The new weight is the weight of the next deleted row, and Poisson continuation applies after the real estimate'' (line 5). Section 1 of the referee text (lines 26 to 37): the allocation inequality, both Schur identities ``including the sign of the indirect link $K$'', the case $S_j=0$ (``its allocated term vanishes and $B$ is unnecessary''), null sets of poles, the iteration to $y$ where ``$S_y=1$ and $f\le1$ close the diagonal case'', and the subharmonic Poisson continuation (``This argument uses real signed summands only on the real axis'').

## Repairs

None required. The referee's verdict is ``Correct as written'' for every step.

## Gaps

The referee did not review the report's remark that a form of (1) with a quantitative loss on an interval gives the whole half-line in disorder (report line 27); the node keeps it out of the statement. The report's sentence that, if $\mu c h_0^s\lambda<1$, ``both S1 conclusions follow'' is reviewed in the referee's section on spatial constants (REVIEW4 lines 39 to 41) and is carried by \texttt{h-spatial}, not by this node. The walk constant $\mu=2.693851$ is taken from REVIEW2 (referee line 24: ``I used the specific walk, spatial comparison and finite-box spacing results from REPORT2 and REPORT3 after checking their formulas and the corresponding referee verdicts''). The passage from finite induced graphs to the infinite lattice is not part of the referee's section for this node.

## Checked

The referee reran the exact rational $5\times5$ lattice identity check (``The rational identity rerun agrees with the algebra'', line 37; \texttt{review4\_scratch/pivot\_identity.out}); this checks the two Schur identities, not the inequality (1). Nothing else was recomputed for this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
