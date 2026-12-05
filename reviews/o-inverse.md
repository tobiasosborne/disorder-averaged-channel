# o-inverse

## Verdict

REVIEW24 verdict table, row 3 (line 9): "**CORRECT**. Closed form on the support of the plateau and strong convergence of the extended resolvents. The Gaussian lattice plateau has spectral infimum zero." Detailed audit: §3 paragraphs "⟨1⟩1. Monotonicity and the form domain" (line 62), "⟨1⟩2. Operator and strong limits" (line 64), "⟨1⟩3, ⟨2⟩1. Gaussian lattice spectral infimum" (line 66). Accepted statement 3 (lines 119 to 123).

## Repairs

None required in the mathematics. The statement follows the referee's accepted statement 3. In step ⟨1⟩3 the referee gives the total estimate $\eta/4+\eta/8+\eta/8+\eta/8=5\eta/8<\eta$ (line 66); the node writes the same sum with the terms in the order of the report.

## Gaps

- Injectivity of $\Pi_V$ on the Gaussian lattice is not decided; the argument of step ⟨1⟩3 "also applies in the pure point range, where it leaves injectivity undecided" (REVIEW24 line 66).
- For the deterministic sample comparison the fixed-field path majorant is taken from the pre-average expansion of `x-am-strong` (a) (REVIEW24 line 15).

## Checked

- REVIEW24 §5 (line 87): on the clean $4\times4$ torus with $J=1$ the external mode has $T_s=s^2/(s^2+4)$ and $T_s^{-1}-1=4/s^2$. Identity check on a two-dimensional patch.
- REVIEW24 line 64: on the earlier constant even torus every gap at external momentum $(2\pi/L,0)$ is proportional to $\sin(2\pi j/L-\pi/L)$, which can vanish only if $2j-1$ is a multiple of $L$, impossible for even $L$.
- REVIEW24 line 66: the arcsine bound with $4/\pi<2$; the choices $r=J(\eta/16)^2$, $s=r\sqrt{\eta/8}$ give the clean return at most $\eta/8+\eta/8=\eta/4$; the cylinder probability is strictly positive at every $\sigma>0$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
