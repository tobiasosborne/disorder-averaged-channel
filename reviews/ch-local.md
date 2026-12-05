# ch-local

## Verdict

REVIEW27 summary table, item 2, "Sharp plateau equivalent": **CORRECT** ("The bounds (6) and the strictly positive coefficient (13), with the boundary-series truncation estimate"); item 3, "Physical range and energy law": **CORRECT**. Detailed verification: §2 "§5 ⟨1⟩1" (the analytic family K_E, g_E and the Doeblin contraction), "§5 ⟨1⟩3" (the boundary function and its truncation) and §3 "§6 ⟨1⟩1" to "§6 ⟨1⟩6" (the three-coefficient chart and the density L_9, the split-block smoothing, the boundary survival and moments, the middle bridge, the two barriers, the range mass). Accepted statements 2 and 3 (REVIEW27 §7).

Second referee (REVIEW27b), §(a), (b), (c): REVIEW27b summary table, item 2, "Sharp plateau equivalent": **CORRECT**. Decisive check: "The physical denominator gives the soft-killed kernel exactly. The boundary series and killed local limit give (13), with a finite positive pairing." For item 3: REVIEW27b summary table, item 3, "Joint physical energy and range law": **CORRECT**. Decisive check: "A second barrier changes only the middle heat-kernel coefficient at each moving energy. Laplace integration in energy and the landing sum preserve this factor." The second referee also states three qualifications, recorded in a remark of the node: essential (full-product-measure) uniformity of the compact conditional-bridge assertion; the partition constant presupposes complementary halves of at least 18 steps and that (12a) has reached its compact lower bound; and the survival estimate is for the specified class of boundary measures (REVIEW27b, "Comparison with REVIEW27", items 1 and 2).

## Repairs

None required.

## Gaps

- The Chernoff estimate 2^{δk_b/2}(1−δ/2)^{k_b} ≤ e^{−δk_b/8} for the split flags, is the referee's (REVIEW27 §3 "§6 ⟨1⟩2"). The Poisson-summation identification c_a/c_∞ = F(a/√v_h) and the forms of c_∞, c_a are in REPORT27 §6 (display and the paragraph "The ratio c_a/c_∞ equals"); the referee displays them (REVIEW27 §3 "§6 ⟨1⟩4–5") and checks them numerically (REVIEW27b §(c)). Corrected at audit: an earlier version of the node called them the referee's.
- The arithmetic of the truncation constant 𝖢_tr (the sum Σ_{j>N} j^{−3/2} ≤ 2/√N and the printed combination) is not displayed in the report; it is the transcriber's reading and has not been rechecked by a referee.
- The constants 𝔏_9, 𝔏_3, C_b, C_F, C_A, C_2, C_3, C_4 and the Haar-chart constants are copied from the report, not recomputed.
- The earlier proofs at other parameters (the v-bridge and g-clt uses) are reused at the new constants as the report states; the node says so in a Reading remark.

## Checked

- The author's exact script (REPORT27 §8 item 1; `theory/large_t/scratch27/check.py`) reproduces the chart and its Jacobian and the Schur cofactors; the referee reran it (REVIEW27 §6): identities only.
- The second referee checked the coordinate change of the static table (REVIEW27b, Comparison item 5); not used in this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item A5 (REVIEW_T3 lines 113 to 154). Verdict: "CORRECT AFTER REPAIR" (no statement change). The referee verified the Doob ratio g_E(theta')/g_E(theta) <= G_r = U/(2a_*), the eighth exponential moment, the corrector bound 12 B C_p, and the three-case defect bound over t.
Replacements applied: (1) step 1.1.3: "and g is bounded by G_r" is replaced by "and the Doob ratio g(theta')/g(theta) is at most sup g / inf g <= G_r by the positive six-step eigen-equation of `v-bridge` (b)"; (2) the explicit comparison on y < -L_*, |y| <= L_*, y > L_* (bounds 5 e^{1/2} C_p, [2(L_*+W_c)+C_p] exp(L_* + e^{2L_*}/2), 1+W_c+C_p, all at most C_tr of (2), and the same with hatted constants on |E| <= 1) is appended to step 1.1.4 (after the sub-steps' conclusion, in the qed step). The referee's "Downstream": "The repair preserves their statements and constants."

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
