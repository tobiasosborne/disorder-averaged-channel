# ch-profile

## Verdict

REVIEW27 summary table, item 4, "Moving-width limit, ordinary profile, and first crossing": **CORRECT** ("REPORT20 (17) holds at each fixed h,ξ,u>0. The ordinary profile is locally uniform in ξ>0, and the first-crossing quantiles converge uniformly on compact sets of fractions in (0,1)."). Detailed verification: §4 "§7 ⟨1⟩4" and "§7 ⟨1⟩5". Accepted statement 4 (REVIEW27 §7): "With s_h=2√v_h, for each h,ξ,u>0 the relative Abel fraction at η=u h e^{−ξ s_h√d}/2 tends to F(ξ). The ordinary relative fraction at JT=e^{ξ s_h√d} tends to F(ξ), locally uniformly in ξ>0. The first-crossing quantiles satisfy log(JT_f(d))/(s_h√d) → F^{−1}(f), uniformly on compact subsets of 0<f<1. [...] The error-rate question and the wider-strip and square profile questions remain open."

Second referee (REVIEW27b), §(d), (e): REVIEW27b summary table, item 4, "Moving-width Abel law, ordinary profile, and first-crossing quantiles": **CORRECT**. Decisive check: "The relative propagator and the integrated shear bound locate the same threshold 2D_m on the log-width scale. The moment argument applies along sequences of scaled times." §(e) verifies that the hypothesis of `u-riccati` (c) is convergence of the Abel ratio at every u>0 for the same reference scale and that it holds along ξ_d → ξ > 0; local uniformity by compactness; the quantile extension for f_d in a compact subset of (0,1) with ε = min(inf f_d, 1−sup f_d)/(100e).

## Repairs

None required.

## Gaps

- The form of the hypothesis of `u-riccati` (c): it is stated at a fixed ξ, with the parenthetical "any diverging scale may replace ξ s_h√d"; the proof here uses ℓ_d = ξ_d s_h √d with ξ_d → ξ, which that parenthesis covers. `v-riccati` (c) states only fixed ξ and is not used for the sequence. The node says so in a Reading remark. No mismatch of substance (REVIEW27 §4 "§7 ⟨1⟩5": "These are precisely the hypotheses needed, including convergence at all multipliers along the same sequence of reference times").
- The quantile argument on compact sets of fractions and the tube argument for the strict monotonicity of F are supplied or detailed by the referee (REVIEW27 §4 "§7 ⟨1⟩5", second paragraph; REVIEW27b §(e)).
- No error bound as a function of distance is proved; no uniformity in h; no statement for strips of width W ≥ 2 or the square (see `ch-open`).
- The finite-distance computation of REVIEW27b §(f) is floating point without a certificate; at d ≤ 48 the fractions remain far above F(ξ) (about .25 and .27 at d = 48 after the grid correction) and do not validate the limit quantitatively. It is recorded in a remark of the node and is not used.

## Checked

- Analytic. The finite-distance quadrature (REVIEW27b §(f)) is a floating-point check with a known grid defect that was found and corrected by the second referee; it is not a certificate and not a check of the statement.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item A6 (REVIEW_T3 lines 156 to 162). Verdict: "CORRECT". The passage from Abel fractions to ordinary averages along sequences xi_d -> xi > 0 (steps 1.4 to 1.5 of `u-riccati` (c); the moment argument, weak convergence to F(xi) dy, the bounded test with one jump of limiting measure zero; continuity of Q_d(t); local uniformity by compactness). No replacement; a sentence was added to the remark Reading.

Item A7 (REVIEW_T3 lines 164 to 238). Verdict: "CORRECT AFTER REPAIR" (no statement change). Replacements applied: (1) the proof of step 1.1.3 (the intervening band) is replaced by the referee's block (cutoff open integral O_m, the identity with the tests f_E and tilde f_E, limit through `ch-local` (d), (e), reversal and continuity of F); (2) the proof of step 1.2.2 (energy and landing integration) is replaced by the referee's block (all-width angular upper bound of `ch-crossing` (c), energy saddle of `ch-plateau` (a), the coefficient (1-b) c_h F(xi), dominated convergence); (3) step 1.2.3: the printed tail bounds are kept and the final comparison sentence is replaced by the referee's block (gamma_flat/2 <= b/4 at E = 0 by `ch-crossing` (c); high-energy Abel term with logarithm -d log d + O_h(d) + O(sqrt d)). In the replaced block the node's notation C_s is written with mathrm. The referee's "Downstream": "The repair gives the same pointwise and energy-integrated limits (1) and (2) of ch-profile. The bare coefficient only multiplies an error sent to zero. The geometric landing factor is essential to the normalization in (2)."

Item A10 (REVIEW_T3 lines 283 to 291). Verdict: "CORRECT AFTER REPAIR" (no statement change; "uses A7 and A8"). A10 has no replacement of its own. It confirms the scope of parts (a) to (e) after A7 and A8: (a) is REPORT27 (16) with the arbitrary log-width sequence; (b) needs only log(2/(u_d h)) = O(1); A7 verifies the energy integral and the landing sum and A8 corrects the interpretation of the discarded mass; (c) follows along every sequence by A6; (d) follows with epsilon = min(min I, 1 - max I)/(100 e) and the compactness and tube arguments; (e) expresses the actual order of limits, and "There is no excess claim in (a)-(e) after A7-A8". The result is confirmed "at fixed h > 0 with the profile scale s_h and no finite-distance error rate". The text of the node file was changed only by the replacements of A7 and, through `ch-shear`, of A8.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
