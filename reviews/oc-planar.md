# oc-planar

## Verdict

REVIEW56 section 1, component table, row Proposition 10 and Corollary 11 (line 36): "**CORRECT**. All 8 steps checked; uniformity in $N$ and $E$, $N$-free estimates in Step $\langle1\rangle7$, and true-system identification in Step $\langle1\rangle8$ verified." Round 1 of at most 2; question 4 (lines 121 to 138) gives the detailed checks. Status in NODEMAP: accepted.

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). Status in NODEMAP as in the node head.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- The magnetic hopping: REVIEW56b (lines 14 to 28; section 3 table, row 16) states that Proposition 10 (steps 1.2, 1.3, 1.5) and Corollary 11 **fail in an essential way** for $H_\phi$, $\phi\notin\pi\mathbb Z$, downstream of Lemma 1 step 1.3 and of (8), (15); the algebraic and analytic identities (steps 1.7, 1.8) survive after replacing $H_c^0$ by a symmetrised first variation. The node states nothing for $H_\phi$.
- Dimension: REVIEW56 question 1 (lines 56 to 58) records, as the referee's reading, that three places of the argument have $r^{d-2}=1$; this is not a statement of the node.
- The exact computations of the referee are identities on $3\times3$ and $4\times2$ patches; the inequalities of steps 1.2 to 1.8 (the probabilities of (20), the bound (23), the subharmonicity argument, the change of measure) were checked by reading.

## Checked

REVIEW56 section 2 question 7 (lines 200 and 207); scripts `verify_identities.py`, `verify_extra.py` in `review56_gemini_scratch/`, `nice -n 10 python3 -B <path>`, no sampling. Exact `sympy` on $3\times3$ and $4\times2$ patches: the internal trace identity of sub-step 2.1 of step 1.7; $h_c(z)=\det S(z)\,H_c(z)$ and $|\det S(z)|=1$ on the circle; the commutator identity (21); and the first-variation cross-term identity $\mathcal E_{S'}(f+t'\psi)=\mathcal E_{S'}(f)+(t')^2\mathcal E_{S'}(\psi)-2t'r^2\sum_D\mathbf 1_{\mathcal P_D}|H^0_{c,D}|$ (line 207). Read analytically, REVIEW56 question 4 (lines 124 to 138): the bound (15); uniformity in $N$ and $E$ in steps 1.4, 1.7; the two-sided bound (20) on $\mathcal G$ ($K\le10^{-10000}$ failing with probability $\le10^{-10000}$; $J_c\ge10^{-2003}$ with probability $\ge0.99$; $J_c\le M_0$ failing with probability $\le0.01$; $\|\mathsf F_\nu T_c\|_2^2\le M_0^6$ failing with probability $\le0.01$; $\mathbb P(\mathcal P^c)<r^{-10}$; so $\mathbb P(\mathcal G)\ge1/2$); the lower bound $|h_c(0)|\ge10^{-2005}$ in (23); the subharmonicity ($p=1/8$) giving $\mathbb E[\mathbf 1_{\mathcal G}\int|H_c|^{1/8}dm]\ge\tfrac12(10^{-2005})^{1/8}>10^{-252}$ against the upper bound $<10^{-1000}$; that the contradiction concerns the unmodified numbers $d_n^\circ,d_m^\circ$ (probe-free); and Corollary 11 ($L_{n_j}\ge\delta_*^{-1}$, $L_{n_{j+1}}\ge S_{n_j}^\circ M_0^{1000}$ at every step, $j_*\delta_*=2D_*$). REVIEW56 question 3 item 4 (lines 106 to 111): the change of measure $\exp(|\mathcal C|\lambda^2u^2/(2w^2))\le\exp(M_0^{224})$ by completing the square. REVIEW56b section 5 item 4 (line 196): $|\psi(u)-\psi(v)|_2\le1+2\sqrt2<5$ on every edge, hence Lipschitz constant $10$, $\mathcal E_{S'}(\psi)\le100\mathcal E_{S'}(f)$, $c_f\le11$; every factor in step 1.7 is independent of $N$; $\mathcal P_D$ depends only on the uniforms, so $H_c(z)=H_c^0(q+\lambda u\mathbf 1_{\mathcal C_D})$ on $\mathcal P_D$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
