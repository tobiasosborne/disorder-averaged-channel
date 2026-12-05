# ch-leads

## Verdict

REVIEW27 summary table (line 7), item 1, "Effective first crossing and exterior fractional moments": **CORRECT**. Scope: "Every fixed h>0, with (1)–(5). The resolvent estimate is uniform on each compact energy band, at every nonnegative width and in volume." Detailed verification: §1 "§3 ⟨1⟩1" (the base bound 𝖻 ≤ 1−(1−e^{-k_*²/(2h²)})/16 and the factorization of K_E^j), "§3 ⟨1⟩2–4" (cofactors, absorption, the 1/2 fractional moment) and "§3 ⟨1⟩5" (coupled leads). Accepted statement 1 (REVIEW27 §7), first two sentences: "For each h>0, K≥1, finite interval, pair i,j, deterministic |E|≤K and η≥0, E|G_ij(E+iη)|^{1/2} ≤ L q^{|i−j|} with (1)–(3). The column bound is L_c, the exterior w^{1/4} moment bound is u_h, and the shorter-to-longer coupled column estimate is h^{1/2}√(L L_c) q^{(N−1)/2}." The second referee (REVIEW27b, "Exact statements eligible to remain accepted", item 1) keeps the first referee's acceptance of this item; REVIEW27b has no separate row for item 1.

## Repairs

None required. The referee states the coupled estimate with the Cauchy–Schwarz bound on the coupled disorder, "including correlations across volumes", and the Cauchy limit in the 1/4-moment metric, uniformly on the compact band and in width (REVIEW27 §3 ⟨1⟩5); the node states exactly this.

## Gaps

- Part (f) of the node (identification with the physical marks, via the conclusions of `v-marks` step ⟨1⟩7 at every h) goes beyond the first two accepted sentences; it rests on the referee's remark in §3 ⟨1⟩5 and §7 ⟨1⟩1 that the identities hold "at zero width by the joint physical mark identification". It is the transcriber's assembly of those statements.
- `s-remainder` is used on the chain with the constants (1)–(3); the node says so in a Reading remark.
- The constants 𝖴, 𝔏, 𝔏_c are printed from the report; the referee does not recompute them.

## Checked

- No numerical check is recorded for this node. The base bound and the shell sum are analytic (REVIEW27 §1).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item A1 (REVIEW_T3 lines 25 to 50). Verdict: "FALSE as written" (summary table: "Yes, qualify range atomlessness in (f)"). The antecedent in `v-marks` step 1.7.4 is m = n-1 >= 1; the assertion of part (f) omitted it, and at n = 1 the range is identically zero. The referee's proof: for n >= 2 and a deterministic threshold, conditioning on the leads and on the interior variables through v_{j-1}, R_{j+1}^2 is a quadratic in v_j with leading coefficient D_j^2/h^2 > 0, so every equality |S_j - S_i| = H is a null event, also under the weight of `v-marks` (2).
Replacements applied: (1) in part (f) of the statement, the phrase "zero probability of range equalities" is replaced by "zero mass at every deterministic range threshold for n >= 2"; (2) the range-equality clause of step 1.5.4 (the clause "range equalities have probability zero (step 2.4 there)") is replaced by the referee's block; (3) a remark "Correction after REVIEW_T3" records what the statement said before, that it was false at n = 1, and quotes the referee's "Downstream" sentence ("No constant or other statement changes."). The one-line statement of the row in `consolidation/dagrows/ch.md` does not mention the clause and is unchanged. The status is unchanged.

Item A2. Verdict: "CORRECT". The strong resolvent limit on the lead (step 1.5.2, citation of `u-riccati` (a)): the diagonal multiplication operator is self-adjoint with the finitely supported vectors as a core, the hopping is bounded, the decoupled exterior extensions contribute zero to the column from site 1, and the resolvents are bounded by 1/eta. No replacement; a sentence was added to the remark Reading.

Item A3. Verdict: "CORRECT". The negative moment at real energy: the finite principal depletions have almost surely real boundary values (nonzero polynomial determinants); `s-remainder` (a) at s = 1/2 gives c_{1/2}(h^{1/2}c_{1/2})^r with c_{1/2} = 2^{-1/4}Gamma(1/4)/sqrt(pi); Fatou along eta -> 0; the almost-sure norm boundary value of the infinite lead column at a fixed deterministic energy by spectral dominated convergence. No replacement; a sentence was added to the remark Reading.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
