# qa-rectangle

## Verdict

REVIEW29 summary table, item 2 (line 10): **CORRECT** (``Fixed receiver rectangle'', REPORT29 A, summary item 1): ``Eventual antidegradability of the plane channel followed by rectangle-plus-flag compression, with the time and plateau inradius in (1), (4).'' Audit: REVIEW29 §2 (lines 26–73), A.1 to A.6. Accepted statement 1 (line 265): the channel $\mathcal Z_m\mathcal N_s$ is antidegradable with $Q=0$ for every $s\ge s_m$ of (4), the relative Hilbert–Schmidt ball of radius $r_m=\mu c_N/16$ in the free-reference two-extendible face on $W_m$, the dimensions $(2N-1)^2-1$ and $(2N-1)^2-4$, the margin at least $r_m\|D^0\|_2$ vanishing exactly for scalar compression. REVIEW29 §2 (line 73) adds: ``This is a new plane-output statement in the project. `j-box` cuts the Hamiltonian at the boundary \ldots Here hopping from the retained sites into the plane stays in the Hamiltonian, and all discarded output lands in a flag.''

## Repairs

None required of the mathematics. One reading correction of the referee (REVIEW29 §2, A.1, lines 36): the collar counts of the report's $b=|C|$ are $b=8$ at $m=0$ and $b=8m+6$ for $m\ge1$; ``In (1) the definition $b=|C|$ is the authority.'' The node (statement, constants) uses the definition $\mathsf n_\partial=|\mathrm{Col}|$ and records the referee's counts in the remark `Reading`.

## Gaps

The statement concerns the plane channel followed by a rectangle-plus-flag compression, for a fixed $m$, not the channel of the plane (REVIEW29 §2 line 73; §8 line 248). The constants depend on the observation rectangle; ``even the exponential term in (4) diverges with $m$''. The values of $\gamma$ and $c_N$ were not evaluated (positivity by `j-box`). The comparison of the report's $\theta,\mathcal U$ with those of `d-structure` (c) is not made by the referee beyond the explicit formulas (REVIEW29 §2, line 69); the transcription audit (`consolidation/audit/qa.md`) compared them term for term and found them identical.

## Checked

The referee verified the numerical expressions in (4) term by term: $A_*=100\cdot32^7$, $\delta_J$, $e_J$, $B_1$, $C_h$, $s_m$ (REVIEW29 §2 lines 58–69), and the derivations A.1 (counts, grid, partial-trace adjoint), A.2.1–2 (fractional moment, Markov at $B=(32b)^2$), A.2.3–4 (gap $g=h/(16N^2)$, chart change of variables), A.3–4 (pinching $Y\ge(\mu/8)T_3T_3^*$, right inverses), A.5 (the choice of $L_s$, $N_s$, the factor $152/(\mathrm e e_J)$), A.6 (ball, dimensions, margin). No sampling and no simulation was used; the register constants of REPORT29 §4 were reproduced by exact script (REVIEW29 lines 254–257).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
