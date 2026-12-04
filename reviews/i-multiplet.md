# i-multiplet

## Verdict

REVIEW18 summary table (lines 5-13): items 1, 2, 3, 7 "**CORRECT AFTER REPAIR**", the repairs concerning "the localization scope and its parameters, the order of limits, and the use of the finite-time truncation estimate" (line 15). This node holds the common estimates: \S1 (lines 17-32: localization input, sectors, order of limits) and \S2 (lines 34-39: "These estimates fit (1), including the probability-one fallback"; the estimates of \S3 steps 1-4, \S4 steps 1-3 and the one-sided bound of \S11 steps 1-2). \S6 last paragraph (line 133): "The comparison lemmas (1)-(7) and the one-sided spectral and return-loss bounds of \S11 may be recorded with the explicit conditions in \S2 of this review. A numerical triple $(A_*,\mu_*,h_*)$ for the localization input remains missing."

## Repairs

- Moving couplings (REVIEW18 \S1 item 1, line 23, and \S6 line 90): the report's Input (L) was at fixed hopping-unit coupling; the review gives the uniform domain $|U|/\sigma\le u_{\max}$ by starting the induction on a sub-conical domain. Node: statement part (a) and step $\langle1\rangle1$ $\langle2\rangle2$.
- Absolute exponential moment $2e^{t^2/2}\Phi(t)$ instead of $e^{t^2/2}$, and $E_0=1$, $K=e^{1/2}$ (line 21). Node: step $\langle1\rangle1$ $\langle2\rangle1$, remark Repair (i).
- Sectors (line 30): ordinary bosons, spinless fermions, 1D open hard-core chain (increasing-coordinate order); no identification for $D=2$ hard-core bosons; the on-site term is outside the literal formula (1.2). Node: statement (a), step $\langle1\rangle1$ $\langle2\rangle3$, remark Repair (ii).
- Order of limits (line 32): $T\to\infty$ in the full Hamiltonian before $h\to0$; no identification of the infinite-volume plateau with limits of finite-volume plateaux. Node: remark Repair (iv), part (g), setting.
- Finite-time truncation (line 37): the "faster than any power" sentence needs $L\to\infty$; for a contained patch apply (1) with $S_L=0$. Node: remark Repair (iii).
- Chulaevsky--Suhov (line 30): not a second Gaussian input. Node: remark Not refereed.

## Gaps

- The multiscale proof of the cited theorem (Aizenman--Warzel 2009) was not verified: "I read the relevant full-text definitions, Theorem 1.1, the correlator conversion, and the strong-disorder proof and its domain restrictions, and did not independently verify the full fractional-moment induction" (line 30). The moving-coupling domain is the referee's reading of that proof (line 23).
- No numerical triple $(A_*,\mu_*,h_*)$: a two-sided plateau error at specified $h$ in unbounded volume is NOT PROVED (lines 15, 133).
- Part (e) is the referee's one sentence checks of (6)-(7) (line 38); the node writes out the norm bounds of the three residual terms.

## Checked

- Steps of \S3 (line 36): quasimode off-diagonal $2r/G_*$, replacement $2\varepsilon$, local complement $(b+r)/d_*$, exterior $S_L$, atom of mass at least $1-F'$, phase compression error $m(2F'+2\varepsilon+2r/G_*)$, sinc change at most $16r/G_*$ since $|x\operatorname{sinc}'x|\le2$; (2) with the $mN!$ prefactor.
- \S3 step 4 (line 37): shell inversion starting at shell 1, residual $b[b/(d_*-2r)]^L$, the bound $\sqrt m[4\sqrt{F_0}+\sigma Tb(b/(d_*-2r))^L]$ for a column amplitude and twice this for (3).
- \S4 (line 38): (4), (5), the rank bounds and (6)-(7); "$\|Zw\|\ge1$ and normalization give $e\le2c_0$".
- \S11 one-sided steps 1-2 (line 39): disjoint intervals of radius $G_*/3$, replacement error $4\sqrt m(e+3r/G_*)$.
- Existence of the plateau as an atomic sum (line 32).
- No script concerns this node; the exact chart scripts (\S5, lines 82-84) concern later nodes.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
