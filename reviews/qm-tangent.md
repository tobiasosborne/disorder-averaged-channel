# qm-tangent

## Verdict

REVIEW39 summary table, item 1 (A) (line 7): **CORRECT** (``Whole-plane bond plateau, closed tangent cone with physical reference''). Audit A.1, A.2 (lines 25 and 27): the reference error is traceless; the repaired direction changes the scaled direction by at most $2b\lambda\le4b\|D\|_\infty$; ``This concerns the *closure* of the radial cone. It provides no length for an actual segment along $\Gamma_s-\Gamma_\infty$.'' Accepted statement 1 (line 151). Opening paragraph (line 3): neither eventual antidegradability nor the late sign of the capacity is decided.

## Repairs

None. The referee (``Conventions and inputs'', line 17) fixes the reading of the support constraint: support *contained* in $W$; requiring the kernel to be exactly $\mathbb Ca_-$ for every feasible point would change the optimisation sets. The node follows this reading (remark *Reading*).

## Gaps

The statement is a closure statement: no positive step size along $\Gamma_s-\Gamma_\infty$ or any other direction, and no neighbourhood of the plateau of extendible states (REPORT39 \S5, comparison channels of `qa-neighbourhood`). The range $0<h\le2^{-64}$ is that of `qa-tests`.

## Checked

The referee re-derived A.1 (that $I/2-D/(2\|D\|_\infty)$ is a state, the new reference error $(1-\lambda)D-\lambda D/a=0$, the bound $2b\lambda$) and A.2 (trace-norm approximants from `qa-tests` (c), closedness of the two defining conditions, support from `qa-tests` (b) and `qa-kernel` (a)). No computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
