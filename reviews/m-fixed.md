# m-fixed

## Verdict

REVIEW13 summary table (line 7), item 3: "CORRECT. The rate comparison works at each fixed $0<h\le\exp[-\exp(10^{5000})]$, including the supremum over earlier ordinary windows and both half-time bounds." Verification: REVIEW13 \S4 (lines 84-99), paragraphs "\S7 step 1" (lines 86-93) and "\S7 step 2 and substep 2.1" (lines 95-97). Accepted statement 4 of REVIEW13 \S6 (line 121-129; the referee's list numbers it 4, the NODEMAP counts the summary items and calls it accepted statement 3): "$\limsup_{d}d^{-1}\log\sup_{0<JT\le de^{u\ell}}f_d(T)\le-1/[20(1+u)^2]$, $\liminf JT_{1/2}(d)/d\ge e^{u\ell}$, $\limsup d^{-1}\log JT_{1/2}(d)\le-\log(4Mh\ell)+10\ell^{-1/4}$. At this onset, (7) of Report 13 applies for integer $d\ge1$ with $D_->0$, and (7a) applies for $S\ge2$."

## Repairs

None required. The referee fixes the onset: "Its threshold is $x\ge100B=2200+x/5$, which holds for the prescribed $x\ge10^5$, i.e. $L\ge10^{5000}$" (line 86), and the explicit chain $-\log\lambda\ge\pi^2/(8(H_*+2)^2)\ge\pi^2/(32(1+u)^2)>1/(10(1+u)^2)$ with the two errors at most $11e^{-L/64}\le704/L<1/[20(1+u)^2]$ (lines 88-93). The node transcribes the report's $x=(\log\ell)^{1/1000}\ge10^5$ and writes the onset as $h\le\exp[-\exp(10^{5000})]$ as in the referee's statement.

## Gaps

- The referee proves the finite tests (7) and (7a) as consequences of t-summation, t-windows and b-lower; (7) and (7a) are conditional on $D_->0$ and on (7a) being below $(1-f)D_-$ respectively. No value of $d$ is shown to satisfy them (they are tests, not limits).
- The report's remark (REPORT13 line 213) that the use of spatial rate bounds "requires no spatial rate limit" is not commented on in those words by the referee, who derives the upper half-time bound from the plateau rate bound of b-bracket and the uniform absolute error of s-cesaro (REVIEW13 line 93; \S5 line 107: "a crossing consequence of existing plateau and absolute Cesàro bounds").
- No fixed-$h$ limiting exponent is identified (m-open).

## Checked

- Referee: the Taylor bound $\operatorname{sinc}(s)\le1-s^2/8$ and the resulting $-\log\lambda(u)\ge1/[10(1+u)^2]$ (line 88-92); the threshold inequalities at fixed $h$ in the independent script (REVIEW13 \S5, line 103); the identity $2\eta'S=2d/\ell^2$ at $T_d$ (line 95); at mesh $r$ at most $2K_l/r+3$ intervals, giving the bound $10N_l^2(K_l+2)r$ (line 97).
- Nothing was sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
