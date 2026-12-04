# Audit of prefix t (REPORT11, REVIEW11)

Sources read in full: `theory/large_t/REPORT11.md` (169 lines), `REVIEW11.md` (168 lines), the eight node files, the eight review records, `consolidation/rename/t.md`, `consolidation/dagrows/t.md`, NODEMAP rows, and the rename tables of l, w, b, g for the cross-references. Report line numbers are those of REPORT11.md; "ref. line" is a line of REVIEW11.md. After the corrections `nodes/test.sh t` prints `COMPILED` (29 pages), no overfull box wider than 5 pt, no missing characters (the single "undefined" hit of the script is a LuaLaTeX font-shape warning for `Commissioner-var`, not a command).

## t-rate: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (c), ordinary window "at least log(4Mℓ/100) − 2" | REVIEW11 ref. line 99 (`r_-^ord ≥ ℓ − log100 − 2h/η`); report line 164 only has the Abel excess | the "−2" form is the writer's arithmetic; neither the report nor the referee states it | C | corrected: statement now carries the referee's expression with η = h e^{−τℓ} ≥ h and "h ≤ 10^{-3}"; the derived form is in the first Repair remark, marked "derived form, not stated by the report or the referee" |
| head, dependency list | n/a | `t-wall` listed, but not cited by `\nref` in statement or proof (only in remarks) | C | corrected: removed from head and from the dagrows row; see Unresolved (dag.md) |
| proof step 4 | n/a | wording "ordinary excess is t-windows (f)" | C | corrected to "ordinary comparison" |
| statement (1), (2), threshold, error ℓ^{-1/64}, B = 20 + 2τ₊ + 2/τ₋, interval | report lines 3 to 12 | identical up to the rename (u,v to τ₋,τ₊) | none | faithful |
| remark "Size of the threshold" | REVIEW11 ref. lines 162 to 168 | numbers 3000^1000, 10^{3477.12125471966…}, 5.74168061586…×10^{3476}, e^{10000} ≈ 10^{4342.9448}, factor 1.32207×10^{3473} all identical | none | faithful |
| part (b), part (c) values λ = τ/π, log(π/τ), finite and strictly positive | REVIEW11 ref. line 156, report line 14 | identical | none | faithful |
| remark Repair (bridge), Scope | REVIEW11 ref. lines 154 to 158 | identical in content | none | faithful |

The one-page items named in the brief: threshold (1) with B and the letters τ_± (renamed from u, v), error ℓ^{-1/64}, λ(τ) = τ/π for τ ≤ 1, a_1 = 1/2, a_0 ≈ 0.297952, κ = π²/(6(τ/2 + a_0 + a_1)²) + O(τ^{-7/2}) (report display (3), in the report's letters −log ρ(τ) with L = τ/2; it lives in t-wall (2) and is not restated in t-rate), the two repairs (rows F, G) and the remark at [1,4] (log ℓ ≥ 3000^{1000}): all present and identical; the two repairs are applied in (b), (c) and the Repair remarks.

## t-kernel: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| Scope remark, "the referee records that it follows from the lower bound sinc(π/L)" | REVIEW11 ref. line 146: "one at infinity by §2" | the referee says only "by §2"; the sinc route is the writer's identification | C | corrected: quotes the referee and says the sinc lower bound of t-wall step 4 gives it |
| statement (a) to (d), steps 1 to 4, (1), (2), c_*, N, δ, a, I_0 | report lines 24 to 35 | identical up to the renames (H to Ξ, f to ψ, ρ to λ, f_d to f^step_d) | none | faithful |
| "Consequently (V_d/V_d(∞))^{1/d} → λ" | report line 35 ("fixed-height exponential law") | consequence of (2), not displayed by the report | C | left (follows trivially from (2); no change of mathematics) |
| citations `l-bridge`, `w-volume` for REPORT5 §4, REPORT9 §1 | rename l (section 4.2, 4.3 to l-bridge), rename w (sections 1.2, 1.3 to w-volume) | consistent | none | faithful |

## t-wall: corrected (one wording)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, last sentence ("of t-wall") | n/a | the node cited itself with `\nref{t-wall}`, a self-dependency | C | corrected to "of this node" |
| statement (c) `L ≥ 10^{12}`, `10^{13}k³/√L`, `10^{16}L^{-7/2}`, `2π²/(3τ²) − 8π²(a₀+a₁)/(3τ³)` | report lines 48 to 56 | identical | none | faithful |
| Check remark, table, "table at τ ≤ 256 are checks of the formula's form only" | REVIEW11 ref. lines 118 to 135 | all twelve table rows, a₀ digits, a₁ = 1/2, residuals 6.63×10⁻⁶ and 1.96×10⁻⁹ compared and identical; the node already says that (c) holds only for τ ≥ 2·10^{12}, so the table is a check of the form | none | faithful (item 3 of the brief settled: the node says it) |
| proof steps 1 to 4 | report lines 39 to 56 | every constant (3/2, 10⁻⁶, .03, 64k³, 10⁴, 3kq^{⌊(L−5)/2⌋}, 100/√L, 6, 4/√n, e^{−t²/7}, .85, 10⁻⁵L, .007√L, 2·10⁻⁵, −10k, 2·10⁴k, 10⁻⁸√L) identical; the node keeps the report's (x+3)/(D+2) (the referee's (D+3) is only recorded in the review file) | none | faithful |

## t-floor: faithful

All displays compared (the multiplier display, the six-loss sum, ε, a, D, R₀, β, g, χ_k, the cofactor and determinant bounds, the 2/γ shifts) are identical up to the renames. Dependencies `t-kernel`, `b-shell`, `b-walk` are cited in statement or proof and match the report's [REPORT10 §3], [REPORT10 §4] (rename b: sections 3.x to b-shell, 4.x to b-walk).

## t-chain: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), display (1) | report display (5), lines 103 to 107 | the report displays only the bound `h^{-s}b^{m+1}λ^{m+1}100B²(1+B/(λ−ρ))e^{A(τ+1)} ≤ e^{3BA}(bλ)^m`; the node had put a left-hand expectation (with the indicator) into the display and so asserted a displayed bound for an integral that the report does not display | C (form) | corrected: display (1) is now exactly the report's bound (with ρ→λ, λ→Λ, A→α); the statement says the chain bound for the s-moment of the endpoint modulus is the left side of (1); a sentence at the end of step 4.4 records that the report does not display the integral, which is that of step 1 (report §4.1) |
| step 4.4 | report line 102 to 108 | text referred to "the first inequality" of the old (1) | C | corrected |
| statement (b), (c) and steps 1 to 8 | report §§4 to 5 | every constant checked (20/α, 2B/ℓ, 100B², 3BA, C = e^{2BA}, 2(1+2ℓ²), 4C(8Ch^s)^{m+1}, 2^{(2m+1)²/2}e^{−ℓ²/16}, (4/ℓ)(8h/ℓ)^m, 2M(2m+1)²a·8^{(s−1)(m+1)}C(Ch^s)^m, 10B(m+2)(α+log ℓ)+(2m+1)², e₀, [40(ℓ+1)]^m ≤ h^{3/2}, 2(m+1)h^{3/2}, 20(m+1)(ℓ+1)h^{3/2}, q = ℓ²/h, 2/ℓ + q^{-2}, 1/(2ℓ), (1+3/ℓ)^m, (1+h^{1/2})^{−2(2m+1)²}) identical | none | faithful |
| step 6.1, "The usual depleted-path identity follows by successive one-site Schur expansions" | report line 119 | item 7 of the brief: the report derives the identity in place and bounds its terms with its own moment bound C(Ch^s)^k (from §5.1); it does not cite b-inputs, s-remainder or any other node, so no `\nref` or dependency is required | none | left; recorded in rename/t.md |
| dependencies `w-congruence`, `b-upper` (step 7) | report line 126: [REPORT9 §2, REVIEW9 §2, REPORT10 §2.3, REVIEW10 §1] | rename w (section 2 to w-congruence) and rename b (section 2 to b-upper) | none | faithful |

## t-summation: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (d), "once the sum of errors is below −log λ(τ)" (item 1 of the brief) | report line 145; REVIEW11 ref. line 89 | the report names no errors in that clause; the preceding sentence names "both errors" (the lower-rate deficit 10000B⁵/α + 20Bα/(m+2) and the upper-rate loss ℓ^{-1/4}, each below ℓ^{-1/64}/4). Whether the plateau bracket's error is part of the sum is not said; the referee only says the comparison holds "at sufficiently small h for each fixed positive finite τ since −log ρ(τ) > 0" | C | statement (d) now says the errors are not specified; Scope remark lists the two named errors and says the inclusion of the plateau error is not stated; left see Unresolved |
| statement, introduction of λ(τ) | n/a | `t-kernel` was in the head but never cited in statement or proof | C | corrected: the statement now introduces λ(τ) as the top eigenvalue of `\nref{t-kernel}` |
| statements (a) to (c), (1), proof steps 1 to 3 | report §6 | θ, D_*, 5BA, 20BA/(m+2), 2(2m+3)², 2d(πη)^{-1}(20/√d)^{2d}, (20√d)^{2d}, 5^d, (2d)^{d/2}, 10000B⁵/α all identical | none | faithful |

## t-windows: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (b), last sentence "The same holds for JT_d/d = e^{τℓ}ℓ^k … with τ replaced by τ + k log ℓ/ℓ" (item 4) | report line 155 ("with the corresponding explicit change in error"); REVIEW11 ref. line 93 | "The same holds" after the sentence with ℓ^{-1/64} read as a proved bound with that number for the ℓ^k variant; "k ≥ 0" is the writer's | A | corrected: statement says the same comparison applies with the shift, that the change in error is not quantified in the report, and that no bound (in particular not ℓ^{-1/64}) is claimed; "k ≥ 0" replaced by "a specified fixed k"; step 1.3 quotes the report's phrase and says it is unquantified; Scope remark already said so |
| statement (f), "excess ≥ log(4Mℓ/100) − 2" | REVIEW11 ref. line 99 | writer's derived form | C | corrected: statement has the referee's `r^ord_- ≥ ℓ − log100 − 2h/η`; new remark "Derived" gives the derived form and marks it as derived (also the bounds at τ = 0 in (e) as display (2) at η = h) |
| proof step 1.2, `\nref{t-rate} (2)` | n/a | citation of t-rate from a node t-rate depends on: a dependency cycle | C | corrected: cited as display (2) of the one page, `\texttt{t-rate}` in text (not a `\nref`) |
| proof step 1.2, "[REPORT5 §5], [REVIEW7 §5]" (item 6) | report line 157; rename l (section 5.1, (12) to l-propagation (1)); `REVIEW7.md` §4 "Crossing and radius, lines 153 to 163" (the referee's treatment of REPORT7 §5, with the Duhamel bound (Jt)^d/d!); `nodes/g-bounds.tex` step 4 quotes that sentence | the writer mapped only REPORT5 §5 | C | corrected: written `\nref{l-propagation} (1)` and `\nref{g-bounds}`, step 4; `g-bounds` added to the head and to the dagrows row. The rename table of g maps REPORT7 sections, not REVIEW7 sections, so the REVIEW7 to g-bounds mapping is by content; see Unresolved |
| statements (a), (c) to (e), (g), (1), (2), (3), proof | report §7, REVIEW11 §4 | 2η₊S, e^{−2η₊S}, 4ℓ, 2ℓ, 4 log ℓ/(τ₋ℓ), (Jt)^d/d!, 100h²/η, c = 10⁻⁷, 32πMh²/η, .2, 1/25, .48η, (5η)^{d+1}, 1.2288×10⁻⁶, 20h, 20e^{−38d}Q^A_d(h), ℓ + 38 − log 100, ℓ + log(20/c) identical | none | faithful |
| other dependencies `t-summation`, `t-floor`, `t-chain`, `t-kernel`, `l-volume` | report §7 cites `[REPORT5 §4/§5]` | each cited in the proof or statement | none | faithful |

## t-next: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (b), parenthesis "(first o_d(d) as d → ∞ at fixed h, then o_h(1) as h ↓ 0)" | report line 169: "with the two errors controlled in that order" | the report does not say which limit comes first; the expression lists o_h(1) first, so the writer's gloss may contradict "that order" | A | corrected: gloss removed, replaced by "the report does not say which limit is taken first" |
| head, dependency `t-windows` | n/a | cited only in the Scope remark | C | corrected: removed from head and dagrows row |
| statement (a), "as in b-criteria" | report line 168 `[REPORT10 §7.5]`; rename b (section 7.5, (14) to b-criteria (3)) | the table gives the display | C | corrected to `\nref{b-criteria} (3)` |
| odds 70 and 45 percent, (1), (2), "sufficiently small h" repair | report lines 168, 169; REVIEW11 ref. line 157 | identical | none | faithful |

## Review records and dagrows

All verdict quotes, section numbers and line numbers in the eight `reviews/t-*.md` were compared with REVIEW11 and are correct (table lines 3 to 12; sections 1 to 8 at lines 16, 59, 73, 91, 106, 137, 152, 160; quoted lines 99 to 104, 118, 135, 146, 150, 155 to 158). No change was needed. The dagrows were changed in three rows: t-rate (dependency `t-wall` removed), t-windows (`g-bounds` added; the statement now gives the referee's ordinary-window expression and says the ℓ^k variant is unquantified), t-next (`t-windows` removed). Statuses in `\nodehead` agree with NODEMAP for all eight nodes.

## Unresolved

1. t-summation (d): the report does not say which errors constitute "the sum of errors". The node now says so. Candidate readings: the two errors of §6.3 only, or those plus the plateau-bracket error of REPORT10. The source does not settle it.
2. REVIEW7 §5 (t-windows step 1.2): mapped to `g-bounds` step 4 by content (REVIEW7.md §4, "Crossing and radius", is the referee's text on REPORT7 §5 and the Duhamel bound (Jt)^d/d!); the rename table of g gives REPORT7 sections only. If the owner prefers the table's rule, remove `g-bounds` from the head of t-windows and from its dagrows row.
3. `dag.md` (owner-maintained, not touched) still has the old dependency lists for t-rate (with t-wall), t-windows (without g-bounds) and t-next (with t-windows). `tools/dag.py check` may report the mismatch with the node heads.
4. t-rate does not state the expansion (3) (κ with a₀, a₁); the one page states it, but it lives in t-wall (2). Left: a node that says less than the report is acceptable. The dependency on t-wall was therefore removed; if the owner wants the expansion in t-rate it must be added with the `\nref` back.
5. t-kernel: "Consequently (V_d(τ)/V_d(∞))^{1/d} → λ(τ)" is a one-line consequence of (2) that the report does not display. Left.
6. t-windows (e): the bounds at τ = 0 (`ℓ − log100 ≤ r_- ≤ r_+ ≤ ℓ + log(1/c)`) are display (2) at η = h, not displayed by the report ("the rate is ℓ + O(1)"). Left and marked in the Derived remark.

## Counts

Displays and formula groups compared: about 80 (t-rate 6, t-kernel 7, t-wall 12, t-floor 10, t-chain 17, t-summation 8, t-windows 16, t-next 3, plus the review-record quotes).

Corrections: severity A: 2 (t-windows (b) ℓ^k variant; t-next (b) order gloss). Severity B: 0. Severity C: 12 (t-rate (c) derived form; t-rate dependency; t-rate wording; t-kernel Scope wording; t-wall self-citation; t-chain (1) form; t-chain step 4.4 wording; t-summation (d) errors; t-summation missing citation; t-windows (f) derived form and Derived remark; t-windows cycle and g-bounds; t-next dependency and b-criteria (3)). Files also changed: `consolidation/dagrows/t.md` (3 rows), `consolidation/rename/t.md` (5 rows added).
