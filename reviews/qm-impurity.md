# qm-impurity

## Verdict

REVIEW39 summary table, item 5 (E) (line 11): **CORRECT** (``Whole-plane plateau and evolving independent-use blocks, using finite-square plateau comparators''). Audit E.1 to E.6 (lines 81--113): E.1 to E.4 concern the auxiliary Dirichlet-square plateau, E.5 and E.6 the whole plane. Accepted statement 5 (lines 159--164).

## Repairs

None required. The referee fixes the reading of the report's summary at E.6 (line 113): ``Here ``bounded impurity'' in the summary must be read as impurity **bounded below by a positive constant**, as specified in (13)--(14).'' The node follows this (statement (d) and remark *Scope*). The referee's accounting of the exterior probability in E.1 (at most 24 relevant columns, each half moment at most 4, cutoff $192^2$) and of the distance bound $\sqrt2\,2\delta_0/(g_0-2\delta_0)+2\eta_0/128<\eta_0$ is written into step $\langle1\rangle1$.

## Gaps

The node does not bound the regularised capacity over the supremum of all block lengths and inputs (line 113). The coefficient $\beta_h$ is very small and does not improve the order-$rh\log(1/h)$ one-use bound of `qc-mixed` in that node's regime (REVIEW39 novelty, line 143). The constants are explicit expressions of $h$ and were not evaluated.

## Checked

The referee reran the author's script (plateau frame and coefficient in (12)--(14)) and reproduced exactly a rank-two reference filter on two uses: the pair determinant difference and the ordered-pair sum (lines 135--141). The coefficient $[p_*^k/(2\cdot2^k)](9/16)^k100^{-k}=\tfrac12(9p_*/3200)^k$ was re-derived (E.4). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
