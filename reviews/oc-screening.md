# oc-screening

## Verdict

REVIEW56 section 1, component table (lines 33 and 34), round 1 of at most 2:
- Lemma 6 (good cores and observation resolvent bound (10)): "**CORRECT**. Minor anti-concentration, simultaneous union over $\le2^{(8Q)^2}$ nets, and overlap counts verified."
- Lemma 7 (cost-distance Combes--Thomas decay and belt comparison): "**CORRECT**. Minor expository note on $a=6$ in Step $\langle1\rangle2$ (absorbs $e^{1/(100D_1)}<2$ into prefactor $16\to100$); statement holds verbatim."
Status in NODEMAP: accepted.

REVIEW56b (round 2 of 2; the magnetic-field stress test, executive finding at lines 12 to 40 and adversarial re-audit at section 5, lines 189 to 204) confirms the round-1 verdicts at flux zero: "the Round-1 verdicts are **confirmed**" (line 32); "The final verdicts stand unchanged" (lines 200 to 204, with Theorem 17, Corollary 18 and Corollary 19 named). Status in NODEMAP as in the node head.

## Repairs

None required. REVIEW56 section 4 (line 227): "No repairs are required." The node applies none and records none.

## Gaps

- Nothing is proved or claimed for the magnetic hopping $A_\phi$ with $\phi\notin\pi\mathbb Z$ (REVIEW56b, lines 14 to 28 and the table of section 3). REVIEW56b (section 3 table, row 14) says that Lemma 6 survives for $H_\phi$ after a repair of the real-vector reduction of step 1.2 and 1.3 and the replacement of $\Xi^{\mathsf t}$ by $\Xi^*$; not in the node.
- No computation is reported by the referee for these two lemmas; `verify_extra.py` checks scale hierarchies for the lemmas it names (4, 5, 12, 16 and Corollaries 18, 19) and not for 6 and 7.
- The expository note on $a=6$ is not a gap: the statement holds verbatim.

## Checked

Read analytically, not computed. REVIEW56 question 3 item 3 (lines 102 to 104): each core's goodness event depends on the $q_x$ in radius $3Q+1$ and on the tile labels with roots in radius $3Q$, hence on $(q_x,U_T)$ within distance $3Q+150<5Q$ of the anchor; same-colour cores modulo 20 have anchors at distance $\ge19Q>10Q$, so their events are independent under the true product law; in step 1.4 of Lemma 6 the minor lower bounds $2^{-Q^8}$ and the null-set exclusions are imposed simultaneously over all $\le2^{(8Q)^2}$ deterministic $l_0$-nets, which avoids a conditioning circularity with the random label-$n$ net. The referee's answer to question 1 (line 51) says that section 5 works in $\mathbb Z^3$ with $l_0=Q^{1/5}$ and $20^3$ colours.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
