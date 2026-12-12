# oc-tiles

## Verdict

REVIEW56 section 1, component table, row Lemma 5 (line 32): "**CORRECT**. Preserves true product Gaussian law; conditioning and $\lambda\le L_m^{-32}\le L_{j+1}^{-32}$ verified." Round 1 of at most 2; question 3 items 1 and 2 (lines 85 to 100) give the bookkeeping. Status in NODEMAP: accepted.

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). Status in NODEMAP as in the node head.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- The magnetic hopping: REVIEW56b (lines 14 to 28 and section 3 table, row 13) states that estimate (8) **fails in an essential way** for $H_\phi$, $\phi\notin\pi\mathbb Z$, because step 1.2 invokes Lemma 1 step 1.3 and the omitted quadratic term $-\mathbb E[|\gamma|^2]v_{\rm out}(a)\cdot v_{\rm in}(a)$ gives a positive drift not suppressed by $L^{-15}$. The node states nothing for $H_\phi$.
- No computation is reported by the referee for this lemma; the verdict rests on reading the proof (the referee's computations of question 7 concern other lemmas). REVIEW56b section 5 item 3 re-audits steps 1.2 and 1.3 by reading.

## Checked

Read analytically, not computed. REVIEW56 question 3 item 1 (lines 85 to 92): on each disjoint tile the true Gaussian vector and an independent uniform are drawn; the branch density $g_j\le2L_j^{32}$ and every coordinate on its support satisfies $|q_x|\le2L_j$, where the true density is $\ge(10^{-1}\mathrm e^{-10L_j^2})^{6000}$, so $p(L_j)g_j/g_{\rm true}\le2^{-L_j^3/2}$; the slots $I_j$ of length $2^{-L_j^3/2}$ are disjoint with $\sum_j2^{-L_j^3/2}<1$; the construction preserves the exact original product law and gives $\mathbb P(\mathrm{label}_T=j)=p(L_j)$ independently across tiles with the exact conditional law $g_j$. Item 2 (lines 94 to 100): for a pending tile the $\sigma$-field $\mathcal F_{-T}$ excludes $q_{\rm root}(T)$ and $U_T$, so at every single-root closure the conditional law of the root variable is still the law of Lemma 1; the adaptive data are eliminated by $2c_f^2|\mu_T|m_T(f)$ before Lemma 4 and the same-tile comparison. REVIEW56b section 5 item 3 (line 195): $j\in\{n,\dots,m-1\}$ implies $j+1\le m$, label $j+1$ stays open throughout the pass, and $\lambda\le L_m^{-32}\le L_{j+1}^{-32}=a_0(L_{j+1})$ satisfies the hypothesis of Lemma 4. REVIEW56 question 2 item 1 (line 68): the range $2\le w\le3$, $|E|\le4096$ enters step 1.1 quantitatively.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
