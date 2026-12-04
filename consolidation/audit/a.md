# Audit of prefix a (REPORT12, REVIEW12)

Sources read in full: `theory/large_t/REPORT12.md` (298 lines), `REVIEW12.md` (154 lines), the six node files `nodes/a-*.tex`, the six review records `reviews/a-*.md`, `consolidation/dagrows/a.md`, `consolidation/rename/a.md`, the NODEMAP rows, and the nodes cited by the proofs (`h-certificate`, `h-spatial`, `b-upper`, `b-shell`, `b-walk`, `b-inputs`, `b-bracket`, `t-rate`, `t-kernel`) to check that the named displays, parts and steps exist. Report line numbers are those of REPORT12.md; "ref. line" is a line of REVIEW12.md. There is no pass-1 inventory; the `from` column of NODEMAP names the sections of each node. Where the referee's list "Statements that may enter the record as accepted" (ref. lines 123 to 154) differs from the report, the referee's wording was taken as the final one; it agrees with the nodes in every case (the only differences are presentational: the referee writes `(237h/20)^{2(1-s)}` for the report's `(h/h_0)^{2(1-s)}`, which the node records in a Reading remark).

After the corrections `nodes/test.sh a` prints `COMPILED` (23 pages), no overfull box wider than 5 pt, no missing characters (the single "undefined" hit is the LuaLaTeX font-shape warning for `Commissioner-var`, not a command). `tools/dag.py assemble` wrote `dag.md` (146 rows). `tools/dag.py check` reports 9 errors, all on prefix `p` (missing rows, nodes and review files of the `p` campaign, not mine; not touched); no error on prefix `a`.

## a-slab: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), (3), (4); (a) to (c); steps 1.1 to 1.3 | lines 46 to 76 (displays (4) to (7)); ref. lines 15 to 23 | every formula identical up to the renamings (b_n to β_n, T to Θ, P^slab to ϖ): φ_n, Z_n, ν = dE/(πη), a = log(1+η/(8h)), 4h(e^a−1) = η/2, e^{ηu/2}, (j-th term (ηu/2)^j/j!), 2/η, √2, 2e^{−a|y|}, 2e^{−2ad}, D, the kernel k, the convolution inequality, ΣK = D | none | faithful |
| part (b), second weight "distance from the origin" read as |x|_∞ (flagged by the writer) | line 61 ("distance from the origin"), line 147 (§4 step 1.2: `w = a min(‖x‖_∞, L)`), ref. line 17 ("a truncated distance from o") | the report says only "distance from the origin"; `|x|_∞` is the weight the report itself uses in §4 ⟨1⟩2, it changes by at most 1 across an edge, so w changes by at most a, and the half-plane x_1 ≥ d lies in {|x|_∞ ≥ d}; the conclusion Q^A_d ≤ 2e^{−2ad} is the report's. The reading does not strengthen the statement (the graph distance, or x_1, would give the same bound for the half-plane) | C | left; recorded in the node's Reading remark; see Unresolved 1 |
| "in particular Z_n < ∞" in (b) | not displayed by the report | immediate from β_n(y) ≤ 2e^{−a|y|} and the sum over y | C | left |
| dependencies | n/a | head `dictionary`, dagrows row `none`; no `\nref` in statement or proof (a-width only in remarks) | none | faithful |

## a-abel-rate: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| provenance, "\S6 item 3 for display (5)" | report §6 item 3 (lines 275 to 281) holds the finite-distance bound, which is node display (2); node display (5) is (9) of §3 ⟨1⟩7 | wrong display number in the provenance line (rename/a.md already says §6.3 gives node display (2)) | C | corrected to "display (2)" |
| display (2) and step 2.7 of (c) (chain written for display (2), flagged by the writer) | report lines 277 to 279; ref. line 29 ("combining (8), √P ≤ Z_n, submultiplication at i+1, j+1 and the upper mixed-norm comparison gives the advertised B^{5+4+4}D² and index i+j+1") | recomputed index by index: Q_{i+j+1} ≤ B^5 ϖ_{i+j+2} (display (8) with d = i+j+1), ϖ ≤ Z², Z_{i+j+2} ≤ D Z_{i+1} Z_{j+1}, Z²_{i+1} ≤ (L^cmp_{i+1})² ϖ_{i+1} ≤ (L^cmp_{i+1})² B⁴ Q_i (display (8) with d = i), same for j: total B^{5+4+4} = B^{13}. Constants, exponent of D, of L^cmp and the indices agree with the report's display; the chain is the referee's, the intermediate inequalities are not in the report, and the node says so in the Reading remark | none | faithful |
| display (1) = (8), floor (a), L^cmp_n (b), K, q, c_0, B | lines 78 to 98 | identical | none | faithful |
| (d), (3) = (1); (e), (4) = (9a); γ_η | lines 100 to 134 | identical; step cross-references (Fekete of step ⟨1⟩7 → node ⟨1⟩4, lead comparison ⟨1⟩6 → node ⟨1⟩3) correct | none | faithful |
| (f), (5) = (9) | line 100 to 104; ref. line 31; accepted statement 1 | threshold ℓ ≥ exp[(100B_τ)^{1000}], B_τ = 20+2τ_++2/τ_−, tolerance ℓ^{−1/64}, η = he^{−τℓ}: identical; λ(τ) the top eigenvalue of the height kernel of t-kernel is the referee's "height-kernel notation is that of accepted t-kernel" | none | faithful |
| dependencies | n/a | `a-slab`, `t-rate`, `t-kernel` are cited in statement or proof; head and row agree | none | faithful |

## a-width: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1, "passing to the limit (1) of a-abel-rate" | report line 140 ("pass to (1)"); node display (1) of a-abel-rate is report (8), the limit formula is node display (3) | wrong display number | C | corrected to (3) |
| (a), (b), (c), (d), (e); displays (1) to (4); constants s = 6/7, c, α, Γ_h, θ_0, S, K_L, C_h, E_L, 32(h/η)e^{−aL}, 57769, .999887 | lines 138 to 180; ref. lines 39 to 45, 136 to 145 | every constant identical (compared character by character, including 2.693851, .5464, 4·3^{51}, 2K_L C_h h^{s/2} S √(2Γ_h c(8L+4)), 64/3 < 32, (2d²+1)²) | none | faithful |
| citations of h-certificate (a) (4), (b) last row; h-spatial (b), (c) | line 157 ("last row of the checked node h-certificate (4)"), ref. line 43 | checked against `nodes/h-certificate.tex` (display (4) in part (a), table in part (b), μ = 2.693851) and `nodes/h-spatial.tex` (display (1) in (b), sup_t P_R ≤ U e^{−θd/2} and pure point type in (c)) | none | faithful |
| dependencies | n/a | `a-slab` (step 1.2), `a-abel-rate`, `h-certificate`, `h-spatial` all cited; a-obstruction and a-conjecture only in the Scope remark | none | faithful |

## a-bracket: faithful (with the reuse of b-upper, b-shell, b-walk checked)

The writer flagged the reuse of the proofs of b-upper, b-shell, b-walk at the new lengths. Checked against `nodes/b-upper.tex` (steps 1 to 4 discarded terms, step 5 congruence with substeps 5.1 to 5.7, steps 6 and 7 chain integral, steps 8 and 9 two-cut, step 11 volume induction), `nodes/b-shell.tex`, `nodes/b-walk.tex` (parts (a) to (f)) and `nodes/b-inputs.tex` (parts (a) to (c)): every step and part named in a-bracket exists in the transcribed node with the content the report names. The node states the reading in its Reading remark ("a reading of those proofs at changed parameters, not a citation of their statements alone") and in `reviews/a-bracket.md` (Repairs, Gaps); the referee says the same (ref. line 49 and accepted statement 3: "reuses the proofs ... with the new parameters verified in §3 of this review"). The statement of a-bracket contains nothing that the referee did not accept.

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (1), (b), threshold exp[−exp(10000)], m, b_*, 20ς/(m+2), 16/√ℓ, [2000ς²+16]/√ℓ, k < 1/2, k = 2/5 | lines 19 to 26; ref. lines 147 to 152 | identical | none | faithful |
| step 1.1 and display (2) = (13); three error bounds; e^{−√ℓ/2}; large-energy bound (4/ℓ)(8h/ℓ)^m | lines 188 to 205; ref. lines 51 to 53 | identical, including log bounds −ℓ+5ς+√ℓ/10, −ℓ+2ς+log 8+√ℓ/10, −√ℓ+4ς+√ℓ/10 | none | faithful |
| step 2.4 (congruence): e_0 = 2h²(8/α_0)^{m+3}, [40(ℓ+1)]^m, ℓ/2, h^{3/2}, 50ℓ³e^{−3ℓ/2} < log 2, 20(m+1)(ℓ+1)h^{3/2} < ℓ/2 | lines 207 to 213; ref. lines 55 to 62 | identical | none | faithful |
| step 2.5 (chain): 𝒟, g_0, C(2Mh)^m(1+ℓ²)g_0^m(1+16/g_0²)^m, exp[m(5ς/ℓ+4/ℓ²)] < 2, 4C(1+ℓ²)+4 ≤ ℓ^6 | lines 215; ref. lines 64 to 70 | identical | none | faithful |
| step 1.2: θ, [8(m+2)+4]² 2C ℓ^6 h^{2s} b_*^m e^{θ(m+2)} ≤ ℓ^{15} b_*^{m+2} e^{θ(m+2)} = ℓ^{−5}; Υ_* = 4C(2m+3)²e^{θ(m+1)}; K'_d; [8K'_d M h^s Υ_* e^θ + 2]e^{−θd} | lines 217 to 222; ref. lines 72 to 74 | identical | none | faithful |
| step 1.3: p, W, R_0, ζ, Δ, ε, β_* (report t_*), g_*; probability factors; (1+β_*/α_0)^{−2(2d+4R_0)}; the two lower bounds; (3) = (14); (4) = (15) | lines 224 to 255; ref. lines 76 to 86 | identical | none | faithful |
| step 1.4: seven terms, five elementary bounds, 15/w ≤ 16/w | lines 257 to 262; ref. lines 88 to 98 | identical | none | faithful |
| remark Check: 200000000016 e^{−5000}; e^{3ς/8}/(100ς) > 2; 16ℓ^{−1/2} < 10ℓ^{−1/4} | line 281; ref. line 119 | identical | none | faithful |
| Reading remark | report line 293 (end of §7): the report cites Aizenman, Schenker, Friedrich, Hundertmark, arXiv:math-ph/9910022 as context; ref. line 121 says the abstract was checked | the citation was not recorded anywhere in the nodes | B (context only; no statement depends on it) | corrected: one sentence added to the Reading remark |
| dependencies | n/a | head and row list `a-abel-rate`, `a-width`, `b-inputs`, `b-upper`, `b-shell`, `b-walk`; each cited in the proof; `a-slab` not cited | none | faithful |

## a-obstruction: corrected (notation)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, steps 1.3, 1.4, "A_d(η)" for the Abel integral | report §7 step 2 (line 291) gives the integral no name | the writer's name `A_d` uses the reserved letter `A` (adjacency matrix) | C | corrected to `\mathsf a_d(η)`; row added to rename/a.md; Reading remark says so |
| `q_d(u)` and `\mathsf p_d` (flagged by the writer) | lines 289 to 291 | `p_d` of the report is `\mathsf p_d` since `p_t` is the population of the dictionary; `q_d` names the report's unnamed time population. Neither letter is reserved (`q`, `p` unsubscripted-or-subscripted other than `p_t` are local), and `q_d` is not `Q_d`. The node defines each before use and uses each with one meaning | none | faithful; see Unresolved 2 |
| N_j, s(n), p_d = exp[−Σ s(n)], [e^{−2d}, e^{−d}], levels 0, e^{−2d}, p_d, switching d and e^d, envelopes 1 and 2, Abel integral e^{−(2+2η)d} + (p_d − e^{−2d})e^{−2η e^d}, rate 2+2η | lines 289 to 291; ref. lines 102 to 104 | identical | none | faithful |
| the context paragraph on w-gluing, b-criteria (c), g-open (report line 285, 293) | not in the statement | the node mentions w-gluing in the Reading remark; g-open and b-criteria (c) are not mentioned | C | left (context only) |
| status and scope | NODEMAP: accepted, obstruction | the statement is about prescribed time tails, not the lattice; the Scope remark says so | none | faithful |

## a-conjecture: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependency list | n/a | statement (c) cites `\nref{a-bracket}` but `a-bracket` was missing from the head and from the dagrows row | C | corrected: added to both |
| remark "Passage transcribed as it stands", "by a-width (d), r^A(h,η) ≥ r^A_0" | n/a | r^A ≥ r^A_0 is the definition of the infimum (a-width (a)), not part (d) | C | corrected |
| (a) 75%, (b) comparison and 55%, (c) 60%, ranges h ≤ e^{−6}, d_0(h,ε), η(h,ε) | summary item 5, lines 297 to 298 | identical; the report's phrase "(13) requires m log ℓ below the excluded sea log-detuning" is rendered without the display number | none | faithful |
| remark "Consequence of (b)" | line 297; ref. line 106 | the inference −d^{−1} log Q_d(∞) ≥ r^A − ε − o(1) ⇒ r_- ≥ r^A_0 − ε, equality with r_+ ≤ r^A_0 is a one-line consequence of the conjectured comparison, labelled "not proved" | C | left |
| status | NODEMAP: conjecture | agrees; `Not refereed` in the review record | none | faithful |

## Review records and dagrows

All verdict-table quotes (ref. lines 5 to 9), section and paragraph line numbers (§1 lines 13 to 35; §2 lines 37 to 45; §3 lines 47 to 98; §4 lines 100 to 106; §5 lines 108 to 121; §6 lines 123 to 154) and the quotations in the six `reviews/a-*.md` were compared with REVIEW12. One quotation was wrong: `reviews/a-conjecture.md` quotes ref. line 106 with `η(ε,h)`; the referee writes `η(h,ε)` (corrected). The "Repairs: none" entries are right: the referee required no repair of any statement. Statuses in `\nodehead` agree with NODEMAP for all six nodes. The dagrows row of a-width wrote "−½log(.999887) ≤ r_−, r^A_0 ≤ 2 arsinh(√57769/40)", which reads as a lower bound on r^A_0; corrected to the chain "−½log(.999887) ≤ r_− ≤ r_+ ≤ r^A_0 ≤ 2 arsinh(√57769/40)". The row of a-conjecture now lists `a-bracket`.

Files changed: `nodes/a-abel-rate.tex` (provenance), `nodes/a-width.tex` (one display number), `nodes/a-conjecture.tex` (head, one reference), `nodes/a-obstruction.tex` (symbol), `nodes/a-bracket.tex` (Reading remark), `reviews/a-conjecture.md` (one quotation), `consolidation/dagrows/a.md` (two rows), `consolidation/rename/a.md` (one row).

## Unresolved

1. a-slab (b): the report says only "distance from the origin". The transcriber's |x|_∞ is consistent with the report's own use in §4 ⟨1⟩2 and gives the stated bound for the half-plane; if the report meant graph distance the bound is the same. Left as the transcriber's reading, marked.
2. a-obstruction: the names `q_d(u)` and `\mathsf p_d` are the transcriber's (the report's `p_d` is renamed to avoid `p_t`). If the owner prefers to avoid the lower-case `q` next to the reserved `Q_d`, the time population could be renamed; no mathematics depends on it.
3. a-abel-rate (c), display (2): the chain behind B^{13} is the referee's check (ref. line 29) and is not displayed by the report; the node writes it out in step 2.7 and says so in the Reading remark. Recomputed and found consistent; left.
4. a-bracket: the proofs of b-upper, b-shell, b-walk are used at lengths other than those of their statements; the only authority is the referee's §3 of REVIEW12 (no separate referee report on those nodes at the new lengths). The node marks this as a reading; it is as the referee accepts it.
5. `tools/dag.py check` reports 9 errors on prefix `p` (not mine, not touched).

## Counts

Displays and formula groups compared: about 120 (a-slab 14, a-abel-rate 22, a-width 18, a-bracket 40, a-obstruction 10, a-conjecture 6, plus the review-record quotations).

Corrections: severity A: 0. Severity B: 1 (a-bracket, literature citation of §7 recorded). Severity C: 7 (a-abel-rate provenance display number; a-width display number; a-conjecture dependency; a-conjecture wording of the inequality's source; a-conjecture review quotation `η(h,ε)`; a-obstruction reserved letter `A`; dagrows a-width chain). No change to a constant, sign, hypothesis or range.
