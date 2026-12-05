# qm-distance

## Verdict

REVIEW39 summary table, item 3 (C) (line 9): **CORRECT AFTER REPAIR of the effectiveness qualifier** (``Whole-plane distance via flagged compressions, computability and terminal-time integral''). Opening paragraph (line 3): ``Item 3 needs a parameter qualification in the summary. The mathematical equivalence in that item survives for every real disorder ratio in the stated interval.'' Audit C.1 to C.5 (lines 48--65). Accepted statement 3 (line 155).

## Repairs

One repair, applied in the statement (parts (f), (g)), in step $\langle1\rangle8$ and in the remark *Repair*: REVIEW39 C.5 (line 63): ``For effective approximation, supply $h$ as a rational, or by certified arbitrarily accurate rational approximations.'' The report's summary says that the coefficients have rational approximations at rational $h,s$ and that the integral has a ``continuous, effectively approximable integrand'' for every real $h$; the node asserts certified approximation of $\mathcal I_h(s_0)$ only for rational $h$ or $h$ given by certified rational approximations, and keeps the equivalence of (f) for every real $h$ in the range. The referee's argument (Duhamel bound $8s|h-h'|$ and five error budgets summing below $\epsilon$) is transcribed as steps $\langle1\rangle6$ and $\langle1\rangle8$.

## Gaps

``The integral has a one-dimensional *domain*; its integrand still contains an optimisation and the exact zero decision is open'' (line 63). The rational approximation of the Choi data is a Hermitian target and need not be positive (C.3). The complexity of the procedures is not claimed (``a finiteness argument with explicit refinement'').

## Checked

The referee reproduced exactly (`theory/large_t/review39_scratch/independent.py`): two distinct returning two-hop paths give paired simplex moments $1/4,1/18,1/48$ at powers $0,1,2$ before the Gaussian Taylor coefficient, and a window integral $1/432$ at power $2$ (lines 135--141); the author's script reproduced selected paired-path Gaussian and time coefficients in exact rational arithmetic. The referee re-derived $\mathbb E\|\widetilde He_i\|^2=1+4h^2$ and the Lipschitz constants $2\sqrt{1+4h^2}$ (instants) and $\sqrt{1+4h^2}$ (windows), and the error budgets of the repair. No SDP was solved.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
