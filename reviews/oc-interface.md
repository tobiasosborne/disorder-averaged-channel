# oc-interface

## Verdict

REVIEW56 section 1, component table, row Lemma 3 (line 30): "**CORRECT**. All three regimes (Steps $\langle1\rangle3$--$\langle1\rangle5$) and triple parametrization checked; exact symbolic check of block elimination, Schur complement, and $\partial_s e_r$." Round 1 of at most 2. Status in NODEMAP: checked.

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). Status in NODEMAP as in the node head.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- Nothing is proved or claimed for the magnetic hopping $A_\phi$ with $\phi\notin\pi\mathbb Z$ (REVIEW56b, lines 14 to 28 and the table of section 3). For the magnetic hopping the referee's table (section 3, row 7) lists Lemma 3 as surviving after explicit modifications; no such version is in the node.
- The inequalities of steps 1.3 to 1.5 (the polynomial estimate, the three regimes of $U_b$, the count of components) were checked by reading; the referee's exact computations concern identities (below).

## Checked

REVIEW56 section 2 question 7 (line 198); script `review56_gemini_scratch/verify_identities.py`, run as `nice -n 10 python3 -B <path>`, exact `sympy`, no sampling: triple singular values $\{1,\sqrt3\}$; Jacobian $3\sqrt3$; the matrix of the triple quadratic form in the basis $(b_1,b_2,n)$; the block elimination formula of step 1.2; the Schur identity $b^{\mathsf t}G_\eta b=b^{\mathsf t}G_rb+(b^{\mathsf t}u_r)^2/(s-e_r)$ of step 1.5; and $\partial_se_r=-(P_{\mathrm{plane}}G_rp)^{\mathsf t}(P_{\mathrm{plane}}G_rp)$, identically. Legendre $L^\infty/L^2$ constant $9$ (line 202). The referee's table of section 3 of REVIEW56b (row 7) re-audits the uses of symmetry in Lemma 3.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
