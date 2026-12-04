# h-obstruction

## Verdict

Verdict table row (REVIEW4 line 20): ``§9, obstruction at disorder 8: Correct as written. The required loss exceeds .609782, while the pointwise lower envelope at $k=A=0$ integrates to at most $1/2$.'' Section 8 of the referee text (lines 127 to 129): ``This proves an obstruction to the lower-envelope verification (3), with its stated $s$ and contraction target.''

## Repairs

None required.

## Gaps

The referee states that the obstruction ``imposes no necessary condition on (1) itself or on localization of the lattice Hamiltonian at disorder 8'' (line 129); the node keeps this in its scope remark. The remarks in the report's last paragraph about the central interval at $2.309$ and finite-torus values are not discussed by the referee.

## Checked

The referee recomputed independently: strict walk contraction at $s=6/7$, $h_0=1/8$ requires $\lambda<.3902179538198\ldots$ and (3) at $b=0$ requires $L>.6097820461801\ldots$ (line 129, \texttt{independent.out}); for $k=A=0$ the pole displacement vanishes and $f(0)=1$ forces any admissible $g(0)\le0$, so $W(u)=H(0)=1$ and the one-sided normalised integral is at most $1/2$ for every $U$ (line 129). Closed-form numbers; no integer certificate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
