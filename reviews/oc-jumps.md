# oc-jumps

## Verdict

REVIEW56 section 1, component table, row Lemma 8 and Corollary 9 (line 35): "**CORRECT**. Wide and narrow cases checked; planar logarithmic cutoff (14) verified." Round 1 of at most 2; question 4 (line 124) checks the definition of $d_n^\circ$ and bound (15). Status in NODEMAP: accepted.

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). Status in NODEMAP as in the node head.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- The magnetic hopping: REVIEW56b (lines 14 to 28; section 3 table, row 15) states that Corollary 9, display (15), **fails in an essential way** for $H_\phi$, $\phi\notin\pi\mathbb Z$ (it rests on (8) of Lemma 5), while Lemma 8 survives after explicit modifications. The node states nothing for $H_\phi$.
- Dimension: REVIEW56 question 1 (lines 52 to 60) records, as the referee's reading, that (14) is where dimension two enters and that the argument does not prove the analogous statement in $\mathbb Z^3$. This is not a statement of the node.
- No computation is reported by the referee for this node; the verdict rests on reading the proofs.

## Checked

Read analytically, not computed. REVIEW56 question 4 (line 124): $d_n^\circ=\mathbb EX_i$ is defined on a finite open square of radius $2\mathscr B_n$ with $X_i\in[0,\mathscr B_n^2]$, every symbol defined before use, uniformly in $w\in[2,3]$ and $|E|\le4096$, with no infinite-volume limit; Corollary 9 compares $N^{-2}\mathbb E\mathcal E_S(f)$ at stages $n$ and $m$ on a square of side $N\ge S_m^\circ$ through (12) and (8), giving $d_m^\circ\le d_n^\circ+10^6b_n(1+d_n^\circ)$ and $0\le d_n^\circ\le\mathscr B_0^{100}=D_*$. REVIEW56 question 1 (lines 53 to 55): $\sum_{s'=r}^{M_0^2r/4}8s'\cdot100/(s'\log M_0)^2=O(1/\log M_0)$ uniformly in $r$, the planar estimate underlying (14). REVIEW56b section 3 table, row 15 (line 114) re-audits Lemma 8 step 1.4 ("By symmetry one may count outgoing terms from the support twice").

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
