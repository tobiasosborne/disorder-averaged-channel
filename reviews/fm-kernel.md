# fm-kernel

## Verdict

Verdict table row 7 (REVIEW47 line 14): "7 | CORRECT FOR THE FINITE-PATCH STATEMENT | Any constant tail limit of the effective averaged population kernel is zero. Its time regularity and a logarithmic-size history fit at the benchmark are NOT PROVED." Section 7 "Effective averaged population kernel", steps 1 to 4 (lines 154 to 171). Accepted statement 7 (line 197), "Accepted, finite-patch effective memory": "For J,sigma>0 on a finite open Gaussian patch, the bounded effective population kernel of the averaged evolution satisfies K_eff^(p)=(E B_v^(p))^{-1}-pI and 0<=K_eff^(p)<=p(c^{-1}-1)I with c in section 7. Thus any constant time-tail limit is zero. With a bond the effective kernel differs from the averaged fibre kernel. A supplied exponential kernel approximation of L^1([0,T])-norm error delta gives propagator error at most e^{t delta}-1 for 0<=t<=T. Earlier nodes are x-pl-ko (f) for the fibre identity and o-inverse (a) for the spectral plateau compression; both formulas were also justified in section 7."

## Repairs

None required. Forms taken from the referee: the bound ||K_eff(t)||<=16J^2 (step 1, line 156); the sandwich p^2/(p^2+16J^2) I <= p B_v^(p) <= I and the nonconstancy argument for Y^{-1} (step 2, line 158); the constant c=p_* [1-2(4/45)^2]^2 and the limit K_eff^(p)/p -> (E Pi_v)^{-1}-I (step 3, lines 160 to 169); the Gronwall form of the history estimate (step 4, line 171). The referee's remark that the difference E K_v^-K_eff^ is nonzero positive semidefinite, and that the conserved population direction precludes a positive definite difference on the full space, is in node part (d).

## Gaps

"Constants here depend on N,J,sigma; this argument proves neither an infinite-volume estimate nor existence of a time-tail limit" (line 169). "The assumptions needed to produce the small-m kernel fit in the project have not been established" (line 171). The node file therefore states, in its statement, that the existence of the tail limit and a logarithmic-size history fit are not proved. The comparison with the REVIEW46 statements 1 and 3 time-cut objects is not a result of this review.

## Checked

Nothing was computed; the referee reports no script for this node. The identities and estimates were read in the text of section 7.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
