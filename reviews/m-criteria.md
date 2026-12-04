# m-criteria

## Verdict

REVIEW13 summary table (line 6), item 2: "CORRECT AFTER REPAIR. Both static hypotheses hold on the proportional window. The bare-integral hypothesis alone holds through $\ell^{3/2}$. The time hypothesis holds on the specified patch after the row estimate is repaired and the short-window sea separation is made explicit." Verification: REVIEW13 \S3, paragraphs "\S6 step 4 and b-criteria (a)" (lines 69-71) and "\S6 step 5 and b-criteria (b)" (lines 73-82). Accepted statements 2 and 3 (REVIEW13 \S6, lines 117 and 119), whose wording the statement follows: the first estimate of b-criteria (a) for $d\le\ell/100$ on the open square of radius $100(d+1)$; the second through $\ell^{3/2}$; the coupling with $|s_{\rm path}^2/(4\ell^2)-1/3|\le10^5/\ell$ at $L\ge10^{10}$, the mean defect at most $10^{240}/L^4$ for $\ell^{.001}\le d\le\ell/100$ at $L\ge10^{310}$ and at most $10^4(d+1)\ell^{-1/12}$ for $2\le d\le\ell^{.001}$ at $L\ge10^{10}$.

## Repairs

Two, recorded in the node's remark `Repair.`: (1) the absolute-row estimate with the exceptional rows of large endpoint products restored (REVIEW13 lines 50-55, applied in m-marks (f) and used here in step $\langle1\rangle4$ $\langle2\rangle1$); (2) the short-window sea separation made explicit (REVIEW13 line 77): "Here $\beta\le10d^2h^{\ell^{-1/4}}+2h^{1/2}$, and the interior block dominates $10s_*$ since $d^2h^{2\ell^{-1/4}}(\ell+1)\ll1$. The sea block has gap at least $\frac12\exp(-\ell^{1/4})$, which dominates $10s_*$, since $|g_0|=h^{1+q}$ and $\ell^{-1}\le|r|\le\ell$." Both are in the node's steps $\langle1\rangle5$ $\langle2\rangle2$ and $\langle1\rangle4$. The referee also records that the mean defect on the short window is $\ell^{-100}+\beta_0+2\sqrt5B_0\le10^4(d+1)\ell^{-1/12}$ (line 79-80).

## Gaps

- The actual-mass hypothesis (first estimate of b-criteria (a)) beyond $\ell/100$ and the coupling beyond $\ell/100$ remain open (REVIEW13 line 71: "The actual-mass hypothesis beyond $\ell/100$ remains open here"; node m-open).
- The $10^5/\ell$ allowance: the referee notes that even $1600/\ell$ fits (line 73, Cauchy's derivative factor $2!(1/4)^{-2}$).
- The verification is for the patch of radius $100(d+1)$ only; on a larger patch (2) of b-criteria remains a hypothesis (b-criteria's own scope remark).

## Checked

- Referee (line 69): the loss $200\ell d^{5/2}h^{1/8}\to0$ uniformly in the proportional window; the plateau of the patch asymptotic to $B_d(1+o(1))$.
- Referee (line 73): $c_k^2\le1/(2k^{3/2})$ and $\sum_{k\ge1}(k+1)^{2a}/(2k^{3/2})<3$; the $20/\ell$ operator-norm estimate and the $50/\ell$ logarithm estimate.
- Referee (line 82): for each fixed $c_*>0$ the time range lies inside $JT\le h^{-d}$ once $d\ge4c_*^2$, using $s_{\rm path}/\ell\le2$.
- Referee's script: fixed constants evaluated and identities checked on a rational patch (\S5). Nothing was sampled.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
