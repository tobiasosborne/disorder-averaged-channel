# Audit of prefix zb (REPORT42, REVIEW42): signed thresholds 11.110 and 11.135, the buffered block test, its obstructions

Method: every statement, display, table and proof step of the eight nodes was compared with REPORT42 and REVIEW42 through
`consolidation/rename/zb.md` and the brief `NODE_BRIEF3.md` (the referee's list "Statements that may enter the record as accepted"
and the written-out repairs are part of the source). Numbers were compared digit by digit; direction of each inequality, each range and
each quantifier was compared. Line numbers of the review records were checked against REVIEW42. `in-saw2` was read and not edited.
"R" = REPORT42, "V" = REVIEW42 (line numbers of `Read`). Dependencies were checked by a script: the set of `\nref` inside the
`statement` and `proof` environments of each node against the fourth argument of `\nodehead`.

## The eight points

1. **zb-threshold (`checked`).** Both thresholds, digit for digit against R lines 5-10, 41, 53, 67, 227-236 and V lines 15-23, 31-36, 127-131:
   (a) `σ/J ≥ 11.135` with `μ_SAW ≤ 2.662343` (Couronné; `in-saw2` (i): published abstract, theorem value 2.662342426 rounded upward), `Λ = .355084`,
   required loss upper `.645018109`, attained loss lower `.645018196`, 3775 leaves, `μ_0 α(h_0)` upper `.999898954`, `e^δ μ_0 α(h_0)` upper `.999948951`;
   (b) `σ/J ≥ 11.110` with `μ_SAW ≤ 2.6586513` (Tomar v2, Theorem 1.1, a preprint; `in-saw2` (ii)), `Λ = .354854`, `.645238967`, `.645240382`, 2170 leaves,
   `.999923799`, `.999973797`. Common: `s = 11/12`, `U = .11`, `m = 12`, `δ = .00005`, `ν_0 = .999975`, `e^{80027}` (V: 80025 at both endpoints),
   `(4 + e^{80027}) 0.999975^{(R+1)/2}`. All identical. The statement says for each case which input it rests on, says the whole is conditional on `in-saw2`,
   and says that (b) rests on "the bound of a preprint" (the word "unpublished" is not used; `in-saw2` says "a preprint"; the preprint of Tomar is
   publicly posted and not published: no discrepancy). The review record quotes the referee: the author's certificates rerun (pivot outputs match all
   saved integer fields, scalar output byte for byte), the independent program `independent.py` (829 rectangles at 11.135: required `≤ .6450121`, attained
   `≥ .6450129`, tilted product between `.99994895006` and `.99994895007`; 833 rectangles at 11.110: `.6452421`, `.6452444`, `.99997379612`, `.99997379613`),
   the local rounding check of Tomar's rational, and that the walk bounds were not recomputed (line numbers 19-23, 29, 36, 46, 107, 109 verified).
   Readings of the writer, each against its source passage:
   - `h_0 = 1/w_0`: R says "the reference hopping `h_0`" next to "`w_0 = 11.110`/`11.135`" with `w = σ/J` (V: `w = 1/h`). A renaming (definition by the report's own `w`). Adds no content.
   - `α(h_0) = c_s h_0^s Λ`: R defines `α(h) = c_s h^s L_h`, `L_h = 1 - (1-Λ) r_h^{2(1-s)}`; at `r_h = 1` this is `c_s h_0^s Λ`. Substitution into the report's definition. A renaming. Adds no content.
   - use of `μ_SAW ≤ μ_0` for `B_n^br ≤ μ_0^n`: R states `B_n^br ≤ μ_0^n` after "`(B_n^br)^j ≤ N_{jn}`" and the input "`μ_0` from Tomar or Couronné"; the passage from `N_{jn}^{1/j}` to the bound needs `μ_SAW ≤ μ_0`, which is the hypothesis. Hypothesis restated, no content.
   - "the path bound of `h-criterion` (2) at `h` with weight `α(h)`": R ⟨1⟩2 last sentence "Equation (2) of `h-criterion` now applies on all finite induced graphs with weight `α(h)`", and ⟨1⟩4 "the path bound give". Taken from the report. Adds no content.
   The statement of the node is not stronger than V statement 1 (same two cases, same bound, same spectral type). Faithful.

2. **zb-buffered.** "finite nearest-neighbour template" is undefined in R and V (V writes "finite template"); the node uses only `o ∈ S ⊆ B_r`, the sets `S^+`, `∂_e S`, `∂_e S^+` (R line 83, V line 132), and says so in remark Reading (i). "`q` majorizes (1) at every real `E`" is read as `𝔟_s(S,E) ≤ q` for all real `E` (V line 137: "If `b_s(S,E) ≤ q < 1` for all real `E`, `q > 0`"): same wording, `0 < q < 1` kept; the conclusion (2) has the referee's form `[4 + 16M(4h+1)h^s C_s (2r+3)^2/(q(1-q))] ν^{d/2}`, equal to R's `[4M(4h+1) · 4h^s C_s n_+/(q(1-q)) + 4] ν_B^{d/2}`, `n_+ = (2r+3)^2`. Neither reading makes the statement stronger than the accepted wording. Step ⟨1⟩4 of the node is the writer's: R only says "The spectral-averaging and tail proof of §3.1 ⟨1⟩4-5 with this bound gives (2)"; the node writes out the substitution (`K = 4h + sqrt(2d|log ν_B|)`, `A = 4h^s C_s n_+/[q(1-q)]`, `[4M(4h+1)A + 4] ν_B^{d/2}`), which is the adaptation of R 3.1 ⟨1⟩4 with `ν_0 → ν_B` and `L_h^{-1} S_walk → A` (V line 54: "the resulting `A = 4h^s C_s (2r+3)^2/[q(1-q)]`"; V line 46 for the form of the Minkowski step). Not a transcription error; listed in Unresolved (item 1) because the sentence is the writer's expansion.

3. **zb-radii.** Table of radii digit for digit against R lines 119-126 and V line 143: `11.110: 10^10` (Tomar), `11.135: 10^10` (Couronné), `11.26: 200,000`, `12: 3,000`, `16: 600`, `21: 300`; `s = 11/12` for (a), `s = 12/13` for (b); `ν_0 = 2.683139 α(h)`, `S_walk = 4·3^54/(1-ν_0)`; logs `-169952` and `-26, -43, -62, -51` (V lines 56). Part (a): "for every `r ≥ 10^{10}`" (R: "all centered squares of radius `r ≥ 10^10`"; V: "all `B_r`, `r ≥ 10^10`"); (1) `2(8r+12) h^{2s} C_s c_s S_walk ν_0^r` for `r ≥ 1` as in R (3). Part (b): the single listed radius at each disorder (V: "`r = 200000, 3000, 600, 300` suffices"), no other radius claimed: identical. Part (c): error `C_p^{s/p}[(2n e^{-L^2/2})^χ + (6Mnε)^χ] + (2a/ε^2)^s + ε_arith`, `2a ≤ ε`, cell count `⌈L/a⌉^n` (the referee's, V line 143; R has `O((1+L/a)^n)`, recorded in step ⟨1⟩4), cubic cost per cell, `2^{|S|-1}` depletions (R `2^{n-1}`, `n = (2r+1)^2`): identical; the computable-real extension is V line 62, recorded in Reading (ii). Dependencies: two errors (see corrections 1 and 2). Faithful otherwise.

4. **zb-obstruction.** Hypotheses of the failure statement: at `E = 0`, every `0 < s < 1`, the centred squares `B_r` of the radii of the table (`r ≤ 19, 9, 4, 3, 2, 2, 2, 1, 1` at the nine ratios; at `2.309, 10.1, 11.13` through `19, 2, 1`), the corner-entry `2×2` template (`o ∈ S ⊆ B_1`, `|∂_e S^+| = 16`, two inner exits at `o`) at every listed ratio, the undepleted plaquette term at `10.1, 11.13, 11.249903` (`a = 2/5 > 2h`); the score is the one of `zb-buffered` with its depletion supremum and collar constant `C_s`. The statement says the block test of `zb-buffered` cannot be applied at these radii; the remark Scope says it is an obstruction of a method, not a statement about the model, nothing about larger blocks, nothing about small patches. The sampled estimate of the needed radius (450 to 520) is not in this node: it is in `zb-fits` (as numerics, 446 to 518 for the two exponents) and is quoted in `zb-open` (O1) with the label "sampled". The nine-row table (columns 1-4) compared digit for digit with R lines 240-250 and V lines 68-78: identical (`2.309: 0-19, 1.125043, 30.945787`; `4: 0-9, 1.060906, 22.661041`; `6: 0-4, 1.593634, 15.664681`; `8: 0-3, 1.130836, 11.495014`; `10.1: 0-2, 1.129915, 8.748776`; `10.50: 0-2, 1.028626, 8.345768`; `10.60: 0-2, 1.005183, 8.249726`; `11.13: 0-1, 1.717908, 7.769302`; `11.249903: 0-1, 1.684472, 7.666869`). Display (1)/(6) `D_c`, `B_c^2` and the recurrence, (5) `N_η`, (7) `h^2 K_1(h^2) ≥ ...`, the plaquette bound and `2.748199, 2.445471, 2.413608`, `48 (h^s c_s)^2`, `32 (h^s c_s)^2`, `500` intervals, `N = 256`, mesh `1/2000` on `[0,10]`: identical. One omission restored (correction 3). Faithful otherwise.

5. **zb-grouped.** `2.625622` (R line 204, line 270; V line 21; `in-saw2` (iii)), strict `μ_SAW > 2.625622` as in R and `in-saw2`. The node (b) writes "the lower bound for the product `2.625622 λ_c` (rounded down) is `1.032330` at 10.1 and `1.001896` at 10.60; hence `μ_SAW A_m^{1/m} > 1.032330`, `> 1.001896`". V statement 5 writes "`≥`"; the strict form follows from `μ_SAW > 2.625622` strictly and `A_m^{1/m} ≥ λ_c > 0`, and is derived in Reading (iv): not a transcription error, listed in Unresolved (item 2). The last column of the table is recorded in the remark Check, all nine entries and in the order of the rows: `2.042574, 1.697732, 1.393725, 1.187157, 1.032330, 1.007819, 1.001896, .971774, .965241` (R lines 242-250 and V lines 70-78 compared), and the remark says that at 11.13 and 11.249903 the factor is below one and gives no obstruction. Formulas of (d) against R (5) with the rename `a,b,c → a_x,a_j,a_l`, `K,L_0,N_0 → β_xj,β_xl,β_jl`, `ξ_x → ζ_x`: identical, also the centred specialisation `a = b = L_0 = r_x = r_j = 0`, `K = N_0 = h`, `r_l = 1`, `c` fixed, and the referee's `g_j = (r_j + N_0 r_l/u)/p`. Step ⟨1⟩3 of R is in the remark Open, outside the statement. The referee's "A_m^{1/m}": the grouped series `Σ_j N_{mj} A_m^j` in (c) is the writer's formula (correction 7). Dependencies: two errors (corrections 4 and 5).

6. **zb-fits (`numerics`).** Every number is labelled as sampled evidence, the statement opens "Sampled evidence, not a result and not a certificate": `128` independent Gaussian draws per `(r,E)`, radii `32, 48, 64, 96, 128`, smallest-score central values `18,473, 27,868, 26,315, 20,779, 13,705` ("about"), crossing `446-464` at `s = .80`, `501-518` at `s = .65`, sides `893-1037` (= `2·446+1`, `2·518+1`), `21%` and `.20823` (V line 107) at `s = .80`, `r = 96`, `E = 0`; "the solves and the extrapolation are in floating-point arithmetic" (R line 263). All identical to R lines 263 and V line 107. Sample size is stated once in the method sentence and applies to all numbers. The statement also says what the data do not show. `σ/J = 2.309` as the benchmark is the writer's reading, marked in Reading. Not a transcription error: the sentence "which is a lower bound of the score (the score is a maximum over depletions)" is the writer's one-line consequence of "the benchmark script samples the full-square term of (1)" (R line 263): correct, adds no content.

7. **NODEMAP item numbers.** The report's summary has items 1 to 7 (R lines 5-16); the review's verdict table has the same seven rows. NODEMAP's numbers are off, and its sections are partly off. The correct summary item for each zb row (NODEMAP not edited):

   | node | NODEMAP says | correct report summary item | correct sections of R | REVIEW42 verdict row / accepted statement |
   |---|---|---|---|---|
   | zb-threshold | items 1 and 2 | 1 | §3.1, §4 (certificate table) | 1 / 1 |
   | zb-buffered | item 3 | 2 | §3.2 statement, steps ⟨1⟩1-3 | 2 / 2 |
   | zb-radii | section 3.3, items 4 and 5 | 3 | §3.2 steps ⟨1⟩4-5 (display (3), table) and §3.3 steps ⟨1⟩1-2 | 3 / 3 |
   | zb-obstruction | section 3.3, item 6 | 4 | §3.3 steps ⟨1⟩3-7, §4 table | 4 / 4 |
   | zb-grouped | section 3.4, item 7 | 5 | §3.4, §4 last column | 5 / 5 |
   | zb-energy | section 3.5, item 8 | 6 | §3.5 | 6 / 6 |
   | zb-fits | item 9 | 7 | §4 (sampling paragraph) | 7 / (statement after list: item 7 as numerics) |
   | zb-open | sections 5, 6 and REVIEW42 item 7 | no item of the list; §1 last paragraph, item 5 (the conjecture), item 7, §5, §6 | §1, §5, §6 | closing sentence, not a numbered item |

   The nodes' `\provenance` and the dagrows use the correct numbers. The sentence in the Reading remark of zb-fits ("the owner's map calls it item 9") is correct.

8. **zb-open: the grouping (O1)-(O4).** Each of the report's open items and the referee's closing sentence has a home: the final paragraph of §1 ("A strictly lower threshold obtained by integrating finite-block coefficients directly remains open"), §5 last bullet ("An interval-certified smaller threshold from finite-volume block integration, or from the state-dependent energy test, is missing"), and §1 item 6 ("No lower threshold is certified by changing the energy partition") are in (O2); the referee's "sufficient radius of a directly integrated benchmark box" and §6 item 4 are in (O1); item 5 and the referee's "proposed contracting state-dependent transfer" are in (O3); item 6 (integration of a positive geometric estimate cannot turn rates with essential infimum zero into a positive spatial rate) is in (O4). The four failure statements of §5 and the four odds of §6 are in the two remarks with quotations (checked word by word against R lines 274-284). Nothing is lost or added in the four statements as far as content goes. Two features of the grouping are listed in Unresolved (items 3 and 4): (O2) is headed "by a block or state-dependent criterion" while the author's §6 item 1 route (a sharper pivot weight, quadrature, walk majorant) and §6 item 3 (a deterministic buffered-box certificate at 10.1) are not headed under any (O) item (they are in the second remark). The statement asserts nothing, so no claim is affected.

## Node by node

### zb-threshold: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| all displays (1)-(5), steps ⟨1⟩1-⟨1⟩5, ⟨2⟩1-⟨2⟩2, table | R 41-78, 227-236 | nothing | | none |
| table, last column | V 31-35 (the `e^δ` column is the referee's) | none; node says so | | none |
| review record `reviews/zb-threshold.md` | V 7, 15-23, 25-48, 107-109, 127-131 | line references verified | | none |

### zb-buffered: faithful (one writer's expansion listed)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step ⟨1⟩4 | R 109 ("The spectral-averaging and tail proof of §3.1 ⟨1⟩4-5 with this bound gives (2)"), V 54 | the node writes the adaptation out (`K`, `A`, `[4M(4h+1)A+4]ν_B^{d/2}`); not in R as a formula | C | left, see Unresolved 1 |
| remaining statement, steps, remarks | R 82-109, V 132-142, 52-54 | nothing | | none |

### zb-radii: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead, `h-criterion` | V 147 ("the path bound in `h-criterion`, `z-threshold` and `z-walk` for the four further radii") | listed as dependency but not cited in statement or proof | C | corrected (1): citation added in step ⟨1⟩2, where the path bound is used |
| step ⟨1⟩2, last sentence | R 117 ("Together with (4) they give bounds on the required radius") | the node cited `zb-obstruction` inside the proof (a comparison, not a premise, rule 10) while the dependency list does not contain it | C | corrected (2): sentence now refers to the obstruction node in words and the `\nref` moved to the remark Scope |
| table, (a), (b), (c), enclosure (2) | R 119-126, 134-139; V 143 | nothing | | none |

### zb-obstruction: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step ⟨1⟩4, after "listed disorders" | R 169 ("It brackets the block size from below at those ratios. Equation (3) brackets it from above wherever the signed certificate applies.") | the two sentences were omitted | B | corrected (3): restored (without a citation in the proof: "the upper bound of the node on sufficient radii", see remark Scope) |
| statement, table, steps, remarks | R 145-175, 240-250; V 148, 64-78 | nothing | | none |
| `consolidation/dagrows/zb.md`, row zb-obstruction | R 242-250 | "(lower bounds 1.125043 to 1.717908)" read as a range for all nine ratios; the least `ℓ_1` of the table is `1.005183` (at 10.60) | C | corrected (6): "lower bounds 1.005183 to 1.717908 over the nine ratios of the table" |

### zb-grouped: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead, `z-obstruction` | V 149 ("Earlier nodes: `h-criterion`, `z-obstruction`") | listed but not cited in statement or proof | C | corrected (4): citation added in step ⟨2⟩2 ("itself the compression of `z-obstruction`"), which is how the referee uses it |
| step ⟨1⟩1, "as in `c-endpoint`" | R 181, V 82 ("`c-endpoint` is analogous Schur algebra at positive width") | a citation in the proof of a node not in the dependency list; the referee calls it an analogy (rule 10: a comparison belongs in a remark) | C | corrected (5): proof mentions the node by name without `\nref`; the remark Check carries the `\nref` and the referee's wording |
| statement (c), the series `Σ_j N_{mj} A_m^j` | R 204 ("a constant weight per m-edge group still has walk growth `μ_SAW^m`..."), V 84 ("a constant group-weight susceptibility cannot converge when `μ A_m^{1/m} > 1`") | the series is the writer's formula, not displayed by R or V | C | corrected (7): Reading (v) added saying so |
| statement (b), strict `>` | V 149 `≥` | strict inequality derived from the strict Jensen bound | C | left, see Unresolved 2 |
| all formulas, table last column, remark Check | R 181-204, 238-250; V 70-78, 82-84, 149 | nothing | | none |
| `consolidation/dagrows/zb.md`, row zb-grouped | | "the conditioned two-hop integral (5)" used the report's display number; the node's display is (2) | C | corrected (8): "(display (2) of the node)" |

### zb-energy: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| nodehead and dagrows row, `s-series` | R 3.5 does not cite `s-series`; V 156: "Uses statement 2 and the proof of `s-rate` (a) with root averaging in `s-remainder`" | listed as dependency, not cited in statement or proof | C | corrected (9): removed from nodehead and from the row (it reaches the node through `zb-buffered`) |
| statement (d), last sentence "whatever the weight `g`" | R 223 ("A rate tending to zero near a central energy cannot be made positive by this integration"), V 99 | "whatever the weight" read as quantifying beyond the hypotheses `g > 0` a.e., `g ∈ L^1` | C | corrected (10): "for every weight `g` as in the statement" |
| (a), (b) (1), (c) (2), (d), remarks Repair, Not part of the accepted statement | R 212-223, V 88-103, 150, 156 | nothing | | none |

### zb-fits: faithful

No difference. All numbers of R 263 and V 107 present, labelled sampled or floating point; sample size 128 stated.

### zb-open: faithful

No difference; quotations of R 274-284 verified word by word. Two features of the grouping in Unresolved 3 and 4.

## Cross-references to other reports (check 7)

No `REPORT<n> (display)` citations in the zb nodes. References to nodes outside the prefix are by node id (`h-criterion`, `z-threshold`, `z-walk`, `z-obstruction`, `s-rate`, `s-remainder`, `s-series`, `c-endpoint`, `h-bands`, `k-two-pivot`, `k-weak-tail`, `z-open`); each was found in the node map (the check run reports no unknown node for zb). `\nref{h-bands}` and `\nref{k-weak-tail}`, `\nref{k-two-pivot}`, `\nref{z-open}` occur only in remarks.

## Corrections made (by file)

1. `nodes/zb-radii.tex`, step ⟨1⟩2: "use the path bound of `\nref{h-criterion}` (2) with the weight `α(h)`" (dependency).
2. `nodes/zb-radii.tex`, step ⟨1⟩2 last sentence and remark Scope: obstruction cited in words in the proof, `\nref{zb-obstruction}` moved to Scope.
3. `nodes/zb-obstruction.tex`, step ⟨1⟩4: two sentences of R 169 restored.
4. `nodes/zb-grouped.tex`, step ⟨2⟩2: `\nref{z-obstruction}` added.
5. `nodes/zb-grouped.tex`, step ⟨1⟩1 and remark Check: `c-endpoint` mentioned by name in the proof, `\nref{c-endpoint}` in Check.
6. `consolidation/dagrows/zb.md`, zb-obstruction: range of the lower bounds.
7. `nodes/zb-grouped.tex`, remark Reading: item (v).
8. `consolidation/dagrows/zb.md`, zb-grouped: display number (5) to "display (2) of the node".
9. `nodes/zb-energy.tex` nodehead and `consolidation/dagrows/zb.md`, zb-energy: `s-series` removed.
10. `nodes/zb-energy.tex`, statement (d): wording "whatever the weight `g`".

After the corrections: `nodes/test.sh zb` prints COMPILED (29 pages), no overfull box wider than 5 pt, no missing characters. `tools/dag.py assemble` ran; `tools/dag.py check` reports no error on any zb row or on `in-saw2` (the remaining errors are on the prefixes cx and n-exp3, other agents').

## Unresolved

1. **zb-buffered, step ⟨1⟩4.** The explicit choice `K = 4h + sqrt(2d|log ν_B|)`, the cavity constant `A = 4h^s C_s n_+/[q(1-q)]` and the form `[4M(4h+1)A+4] ν_B^{d/2}` are the writer's expansion of R's one sentence "The spectral-averaging and tail proof of §3.1 ⟨1⟩4-5 with this bound gives (2)". They agree with V 54 (value of `A`) and V 46 (Minkowski step), and with the stated bound (2); I did not recompute. Passage: "With the cavity bound `A ν_B^d`, `A = 4h^s C_s n_+/[q(1-q)]`, this gives `sup_t P_R(t) ≤ [4M(4h+1)A+4] ν_B^{d/2}`". Owner may accept as a renaming of 3.1 ⟨1⟩4.
2. **zb-grouped, statement (b) and (c).** Strict `μ_SAW A_m^{1/m} > 1.032330` and `> 1.001896` where V 149 has `≥`. Follows from the strict `μ_SAW > 2.625622` (Reading (iv)). If the owner wants the accepted wording verbatim, replace `>` by `≥` in (b); (c) needs only `> 1`.
3. **zb-open, (O2).** Headed "A threshold below 11.110 by a block or state-dependent criterion". The author's §6 item 1 (35%) is a route by a sharper one-pivot weight and quadrature, which is neither; it is in the second remark only. No claim is lost, but a reader of the four statements alone would not see it.
4. **zb-open.** The author's §6 item 3 (a deterministic buffered-box certificate at 10.1, 10%) has no (O) item; (O1) is at 2.309 only. It is in the second remark only.
5. **zb-energy, statement (c) and step ⟨1⟩2.** The statement uses `\one_I(H/\sigma)` (V's form) and step ⟨1⟩2 uses `\one_I(H)` (R's form, with energies in σ-units); both as in the sources. The `\units` line says energies are in σ-units. No change made.
6. **zb-radii, statement (c).** "`\widetilde H_D = \diag(v) - hA_D`" is the writer's definition; the dictionary has `\widetilde H = H/σ = diag(v) - hA` (line 15), so this is the restriction of it. Consistent.
7. **zb-threshold and zb-grouped, status `checked` / dependency on `in-saw2`.** `in-saw2` has status `input`; `zb-threshold` (`checked`) and `zb-radii`, `zb-grouped` (`accepted`) depend on it. Under rule 10 an input is not unrefereed, but the owner should confirm that `tools/dag.py emit` does not print "rests on unrefereed" for the Tomar preprint.

## Counts

Displays and numbered formulas compared: 52 (zb-threshold 7 and its table of 14 numbers, zb-buffered 3, zb-radii 3 and the table of 6 radii, zb-obstruction 7 and the nine-row table of 18 numbers, zb-grouped 4 and the column of 9 numbers, zb-energy 3, plus the unnumbered displays of steps). Individual constants compared digit by digit: about 160.

Corrections by severity: A 0; B 1 (correction 3); C 9 (corrections 1, 2, 4, 5, 6, 7, 8, 9, 10). Cases left: 7 (Unresolved), none of severity A or B.

## Owner's decisions (2026-12-05)

- Unresolved 1 (`zb-buffered` step ⟨1⟩4, the explicit K, A and the bound [4M(4h+1)A+4]ν_B^{d/2}): the writer's
  expansion of one sentence of REPORT42, in agreement with REVIEW42; sent with the supplied passages of the
  other campaign-4 transcriptions to one supplemental referee pass (`REVIEW_T6`).
- Unresolved 2 (`zb-grouped` (b), (c), strict inequality): left. The strictness comes from Jensen's strict
  lower bound μ > 2.625622 (`in-saw2` (iii)), not from the inequality for A_m, and Reading (iv) says so.
- Unresolved 3, 4, 5: no action (grouping of open items; the two spellings 1_I(H/σ), 1_I(H) are the
  referee's and the report's; H̃_D follows the dictionary).
- Unresolved 6: `in-saw2` has status `input`; the closure printed by `tools/dag.py emit` concerns unrefereed
  project results, not inputs. The statement of `zb-threshold` names, for each threshold, the input it rests
  on, and says that 11.110 rests on a preprint.
- The item numbers of the `zb` rows in `NODEMAP.md` corrected to the report's seven items.

## After REVIEW_T6a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| ZB1 | `zb-buffered` step ⟨1⟩4 | CORRECT | nothing |
| ZB2 | `zb-grouped` (b), (c) | CORRECT | nothing |
