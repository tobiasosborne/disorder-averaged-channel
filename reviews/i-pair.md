# i-pair

## Verdict

REVIEW18 summary table (line 7), item 1: "**CORRECT AFTER REPAIR**. Equation (8) and the coefficient $1/\sqrt3$ hold. The plateau on the fixed-disorder-unit ray follows from the uniform high-disorder part of the cited proof, with the sector restrictions below." Detailed: \S3 $\langle1\rangle1$ (line 43: charts, Gram determinant at most 8, $k\le8D$, costs $4\sqrt k\,h^2/\pi$ and $8f(0)\sqrt k\,hb$, Jacobian $h^2\ell$) and $\langle1\rangle2$ (lines 45-49: common and noncommon charts, plateau cost of $S_L>h^4$, two-level transfer, density $\ee^{-u_0^2/3}/(2\pi\sqrt3)$, "For a nonzero leading plateau this also proves the fraction $[\tau]_0^1$", "no claim about the order-$h^2$ boundary layer" at $\tau=1$). Accepted statement 1 (REVIEW18 \S6, line 92).

## Repairs

- Localization scope (\S1, lines 21-30): the two-sided plateau in unbounded volume uses (L) in the sectors of the cited theorem; the report's summary says "PROVED MODULO (L)". Node: statement (c), remark Repair.
- Moving rays (\S6 line 98): "These constants also hold on the bounded moving rays in entry 7 by the chart argument." Node: the coupling $u=\gamma h^\alpha$ in the statement.
- Order of limits (line 32). Node: statement (c).
- Fixed volume or box: no input (REVIEW18 \S6 line 90). Node: statement (b).

## Gaps

- The two-sided plateau for hard-core bosons in $D=2$ and for unbounded volume outside the sectors of the cited theorem is not asserted; only the unconditional upper limit (d).
- The leading coefficient at $\tau=1$ carries no claim about the order-$h^2$ boundary layer (line 49).
- No numerical $(A_*,\mu_*,h_*)$, so no finite-$h$ two-sided plateau error in unbounded volume (line 133).
- The effective prescription (REPORT18 step $\langle1\rangle7$) is recorded in a remark; the referee's \S3 $\langle1\rangle2$ confirms its ingredients (line 47: "The finite-parameter enclosure in step 7 is valid with the probability-one fallback on failed tests and the unconditional exterior charge for the plateau").

## Checked

- Author's exact script (REPORT18 \S12 item 1) re-run: chart-count pair $(12,1)$ for the adjacent translation, integer Gram determinants of every chart rank (REVIEW18 \S5, line 84). Independent script of the referee enumerates the 1D shell and its dependent rows, evaluates the Gaussian determinants and shift quadratics.
- Covariance $\begin{psmallmatrix}2&1\\1&2\end{psmallmatrix}$, determinant $3$, density $\ee^{-u_0^2/3}/(2\pi\sqrt3)$ (line 49), sum $\int2/(z^2+4)\,\dd z=\pi$ giving $\ee^{-u_0^2/3}/\sqrt3$.
- Clipped dominated-convergence argument with envelope $2/(z^2+4)$ (line 47).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
