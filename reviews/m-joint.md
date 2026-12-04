# m-joint

## Verdict

REVIEW13 summary table (line 5), item 1: "CORRECT AFTER REPAIR. The soft reference gives the claimed plateau and endpoint correction. The finite time comparison needs to include the large-product exceptional chart rows in its absolute error." Verification of \S6 substeps 2.1 to 2.3: REVIEW13 \S3 (line 61): "Using $m=\lfloor d^{1/16}\rfloor$ gives a sum below $10^{36}d^{-1/32}<L^{-2}$ on the time window. Thus the uniform $2C/L^2$ estimate follows from (2)." \S6 steps 2 and 3 (lines 63-67): the local limit, bridge convergence, the meaning of the limit ("every sequence $0<h\downarrow0$, integer $d\to\infty$, $2\le d\le\ell/100$"), the factor $\exp[(\log2-\gamma)/200]=1.0005798256\ldots$. The final wording is accepted statement 1 (REVIEW13 \S6, line 115), which the statement of the node follows.

## Repairs

The repair of \S5 step 6 and \S6 step 1 (REVIEW13 lines 50-57) enters through m-marks (f): the finite time comparison (2) uses the repaired mean defect $10^{240}/L^4$. The node's step $\langle1\rangle2$ ($\langle2\rangle1$ to $\langle2\rangle5$) contains the referee's restored estimate for the row: with $a=\Pr_\nu(Y\le z_T-\ell)$ and $b'=\Pr_\nu(Y\le z_T+\ell)$ the expectation of the ideal row lies between $(1-h)a$ and $b'+(b'-a)+h+h^2/6$ ("This incorporates the negative sinc lobe", line 57), and the CDF of $Y$ lies between $H_d(z-5\ell)-10^{212}L^2/\ell$ and $H_d(z+5\ell)+10^{212}L^2/\ell$. The thresholds of the statement are the referee's: $L\ge10^{10}$ for (1) and (3), $L\ge10^{310}$ for (2) (line 65; item 1 of \S6).

## Gaps

- The inclusion of $d\le\ell^a$ is arithmetic (line 65: for $a=.999$ it suffices to add $L\ge4605.171$).
- The comparison with w-correction and the attribution to g-joint are comparisons, not dependencies (REVIEW13 line 107: "The attribution to g-joint should preserve its specific square observable, distance $d\le10^{-3}\log\ell$ and floor convention").
- The referee does not recompute the constants $10^{212}$, $3\cdot10^4$, $10^{24}$, $10^9m^3/\sqrt d$ individually; it states that they sum to less than $10^{36}d^{-1/32}$.

## Checked

- Referee's independent script (REVIEW13 \S5, line 103): prefactor $\sqrt{3\pi/8}=1.085401881837401$; first half-crossing coefficient $1.41276227507677$; truncated lower factor $1.000579637174918$ (of w-correction); the limiting ratio $\exp[(\log2-\gamma)/200]=1.0005798256\ldots$ (line 67). Closed forms, not sampled.
- Referee (line 63): the local limit $I\sim(\pi/2)\sqrt{3/(2\pi)}/(\ell d^{3/2})$; tightness from the dyadic fourth-moment estimate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
