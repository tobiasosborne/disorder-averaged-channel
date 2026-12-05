# Audit of prefix i (REPORT18, REVIEW18)

Sources read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF.md`, `NODE_BRIEF3.md`, `dictionary-body.tex`, `theory/large_t/REPORT18.md` (342 lines), `REVIEW18.md` (133 lines), the eight node files `nodes/i-*.tex`, the eight review records `reviews/i-*.md`, `consolidation/rename/i.md`, `consolidation/dagrows/i.md`, the NODEMAP and `dag.md` rows of the eight ids, and the finished audits `audit/a.md`, `audit/p.md` (format). Report line numbers are those of REPORT18.md; "ref. line" is a line of REVIEW18.md. There is no pass-1 inventory. The referee's list "Statements that may enter the record as accepted" (ref. lines 90 to 133) was taken as the final wording where it differs from the report. The statements of REVIEW18 sections 1 and 6 were checked sentence by sentence against the scope table below.

After the corrections `nodes/test.sh i` prints `COMPILED` (38 pages), no overfull box wider than 5 pt, no missing characters (the two "undefined" hits are LuaLaTeX font-shape warnings for `Commissioner-var` and `CutiveMono`, not commands). `tools/dag.py assemble` wrote `dag.md` (197 rows). `tools/dag.py check` reports 6 errors, all of prefix `o` (`nodes/o-*.tex` missing, rows without dagrows; not mine, not touched); no error on prefix `i`, no cycle in the graph of the eight nodes.

The graph of the eight nodes (heads and rows agree after the corrections): `i-multiplet` (dictionary), `i-memory` (dictionary); `i-pair` <- `i-multiplet`; `i-hop` <- `i-multiplet`, `i-pair`; `i-disjoint` <- `i-multiplet`, `i-pair`, `i-hop`; `i-boson` <- `i-multiplet`, `i-hop`, `i-pair`, `i-disjoint`; `i-resonance` <- `i-multiplet`; `i-channel` <- `i-memory`. As transcribed, the statement of `i-multiplet` cited `i-memory`, `i-channel`, `i-boson` by `\nref` (which, counted as dependencies by rule 10, would have made a cycle `i-multiplet` -> `i-boson` -> `i-multiplet`); those citations only point forward ("the chain statements of ...") and are now `\texttt` (see below).

## Scope table (REVIEW18 sections 1 and 6 against the node statements)

"(L)" is the multi-particle localisation input of Aizenman and Warzel 2009 (literature; the proof was not verified by the author, by the referee or by anyone in the project; the referee's extension to the moving couplings `|U|/σ ≤ u_max` is the referee's own reading of that proof, ref. line 23). U = unconditional; (L) = under (L); P = in polynomial windows `JT = h^{-τ}` or fixed `JT`, no input; B = at the plateau, no input, for patches contained in the radius-`L` box `L = max(3, ⌈ℓ²⌉)` and for each fixed finite patch; V = at the plateau in unbounded volume, uniformly over patches, under (L); the sectors of (L) are ordinary bosons, spinless fermions and the 1D open hard-core chain (not hard-core bosons in D = 2, not the on-site model).

| node, assertion | scope | referee |
|---|---|---|
| `i-multiplet` setting, definitions | none (definitions) | -- |
| (a) hypothesis (L) with `|U|/σ ≤ u_max`, sectors as above, (L') with `N!` | conditional; it is the hypothesis | ref. lines 21 to 30, 90; stated as a hypothesis, "proof not verified", not asserted for hard-core bosons in D = 2 or for the on-site model |
| (b) comparison lemma (1) | U (deterministic inequality in terms of `S_L`) | ref. line 36 |
| (b) tail bound (2) | (L) | ref. line 36 ("(2) with the stated `mN!` prefactor") |
| (b) finite-time bound (3) | U (no (L)); needs `L → ∞` for faster-than-power decay | ref. line 37 |
| (c) amplitude bounds (4), (5) | U | ref. line 38 |
| (d) rank bounds | U | ref. line 38 |
| (e) quasimode (6), (7) | U | ref. line 38 |
| (f) one-sided plateau bound (8) | U; hypotheses now include `ε ≤ 1/8`, `8r < G_*` (see A2) | ref. line 39, 133 |
| (g) plateau as atomic sum, `Π_YX` exists | U, fixed `N` | ref. line 32 |
| `i-pair` (a) `p̄_T/(h²ℓ) → e^{-u0²/3}[τ]/√3`, `u = γh^α`, `0 ≤ α ≤ 1`, uniform over patches including `Z^D` | P (all three statistics, D = 1, 2) | ref. lines 43 to 49, 98 ("also on the bounded moving rays in entry 7") |
| (b) plateau, uniform over patches in the box, every fixed finite patch | B | ref. line 90 ("unconditional on each fixed patch"), report line 102 |
| (c) plateau in unbounded volume and fraction `[τ]` | V (spinless fermions D = 1, 2, open hard-core chain; not hard-core bosons D = 2) | ref. lines 21, 30, 90, 49 |
| (d) `limsup Π_YX/(h²ℓ) ≤ e^{-u0²/3}/√3` | U, volume-uniform, all models above | ref. line 131 |
| `i-hop` (a) `p̄_T/h → f(c0)∫ ...` at `JT = a`, and the three regimes of `τ` | P (fixed `a > 0`, `τ < 0`, `τ = 0`, `τ > 0`), `c → c0` finite | ref. lines 51, 99 to 104 |
| (b) plateau `Π_YX/h → πf(c0)` | B; V (spinless fermions and open hard-core chain, `|u| ≤ u_max`); not asserted for hard-core bosons D = 2 in infinite volume | ref. lines 8, 90, 104 |
| (c) `limsup sup Π_YX/h ≤ πf(c0)`; `liminf (1-Π_XX)/h ≥ Σπf(c_{Y,0})`; finite-parameter bound (2) | U | ref. lines 39, 131 |
| `i-boson` (a) windows, display (1) with `B_j(a0,z)` | P, fixed `κ`, nearest-neighbour model, `m ≥ 1` on a bond, any fixed spectators | ref. lines 51, 105 to 110 |
| (b) plateau coefficient, positive, independent of spectators; `limsup Π/h ≤` it | B; V (ordinary bosons, nearest-neighbour, bounded `u`); the upper limit U | ref. lines 9, 30, 90, 131 |
| (c) `N = m = j = 2`: the integral (2), `3√π/16` at `κ = 0` | as (b) (the coefficient is the integral; identity at `κ = 0`) | ref. line 51 |
| (d) on-site model: `κ → -κ` in windows, finite patches and the unconditional upper limit; the infinite-lattice two-sided plateau NOT asserted | P, B, U; the plateau in infinite volume conditional on (L) for that model | ref. lines 9, 30, 90 ("NOT PROVED here") |
| (e) no universal law in the hop distance | P in windows `τ > 1` (the three nodes unconditional); at the plateau in the scopes of (b), `i-pair`, `i-disjoint` | ref. line 110 (last sentence) |
| `i-resonance` (a), (b), (c), display (1) | U (no (L)); a contribution on an event, not an asymptotic for the unconditioned population | ref. line 53, 111 |
| `i-memory` (1) `E‖α_t(n_i)-n_i‖ ≤ min{1, ...}` | U (all `U`, all lengths, any state, no (L)); no all-time statement | ref. lines 63, 112 to 117 |
| `i-channel` (a), (b), (c), (d) diamond error `4E_p + 2E_o`, `o(h)` uniformly on `a ≤ h^{-τ}`, `τ < 1/6`, uniformly in length and `U` | U (no many-body localisation input); finite window only; for `0 < h ≤ 1/4` (the hypothesis dropped by the transcriber, see A1) | ref. lines 65 to 78, 118 to 130 |
| (e) `|C_i - (1-S)| ≤ 2E_p`; `(1-C_i)/h → πΣ...` for `0 < τ < 1/6`, `u → u0`; bulk at fixed `U/J`: `1 - √π h + o(h)` | U, product state of density `ν`, `a = h^{-τ}` with `0 < τ < 1/6` | ref. lines 11, 80, 117 |
| `i-disjoint` (a) `p̄_T/(h²ℓ) → e^{-u0²/4} max(0, min(τ, 1-α))` | P; the plateau factor `1-α`: B and V (moving rays included, `|u| ≤ u_max`) | ref. lines 55, 131 |
| (b) `limsup Π_YX/(h²ℓ) ≤ e^{-u0²/4}(1-α)`; zero normalised coefficient at fixed `U/J` including `U = 0` | U, volume-uniform | ref. lines 55, 131 |
| (c) the distance-two shell (2), 1D, infinite chain or interval with the five landings; shell plateau `4/√3` at fixed nonzero `U/J` | P for the window; B and V (open hard-core chain) for the plateau | ref. lines 57, 131 |
| (d) `1-Π_XX = hΣπf(c_{Y,0}) + o(h)`; non-neighbours `o(h)` | (L) (hard-core sectors, `|u| ≤ u_max`), uniformly in the volume | ref. lines 59, 131 |
| (d) `liminf (1-Π_XX)/h ≥ Σπf(c_{Y,0})` | U (`i-hop` (c)) | ref. line 131 |

Every row was checked against REVIEW18; no assertion of a node statement is stronger than the referee's scope after the corrections A1 and A2 below. The two places where the transcribed statement left the scope unclear (`i-boson` (e) "in the respective scopes", `i-disjoint` (a) plateau sentence under a heading "no localization input") were made explicit (C below).

## i-multiplet: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a) (L) | lines 32; ref. lines 21 to 30 | sectors, `A_*, μ_*, h_*`, absolute moment `2e^{t²/2}Φ(t)`, `E_0 = 1`, `K = e^{1/2}`, `N!`, "proof not verified": all as in the referee. Reading (i): the correlator `E sup_g |<C, g(H)C'>|` with the sup-norm Hausdorff distance is the transcriber's, marked in the Reading remark; it changes only `A_*, μ_*`, does not strengthen | none | faithful |
| (b) (1), (2), (3), `F_0`, `S_L`, `ε ≤ 1/8`, `8r < G_*`, `d_* > 2r + b`, `F_0 ≤ 1/4` | lines 34 to 52 | identical up to renamings (`e → ε`, `V_L → C_L`, `S → \mathcal S`). Reading (ii) (3) as "(1) with `S_L = 0` plus (3)", with the hypotheses taken for the box Hamiltonian: marked, a hypothesis added, not a strengthening | none | faithful |
| (c), (d) (4), (5), rank bounds | lines 64 to 78 | identical (`k h² m_i²/Δ²`, `ω_i`, `(2π)^{-r/2}`, `√(D_g/(2π))`) | none | faithful |
| (e) (6), (7); step 1.7 | lines 80 to 91 | identical: `K`, `Z`, `g_0`, `c_0`, `ε = 2c_0`, `r = 2b³g_0² + c_0(|Δ| + b²g_0)`. The node writes out `‖RB_1‖ ≤ bg_0`, `‖K‖ ≤ |Δ| + b²g_0`, `P B P = 0` (distance two) and the three norms `b³g_0², b³g_0², c_0(|Δ| + b²g_0)`: elementary elaboration of the report's one paragraph, recorded in the review record (Gaps) | none | left |
| (f) hypotheses of (8) | lines 305 to 307; ref. lines 39, 133 | "with `ε + 3r/G_*` finite (no hypothesis on `d_*, F_0, S_L` and no restriction on `ε, r`)": the report says "with the quasimodes of §3" (hypotheses `ε ≤ 1/8`, `8r < G_*` are those of the lemma); the referee states no unrestricted version. The proof does not use the restriction, but the node asserted more than the referee accepted | A | corrected: `ε ≤ 1/8`, `8r < G_*` included; Reading (iii) rewritten |
| (g) plateau as atomic sum | ref. line 32 (not in the report) | the existence of the plateau and the atomic formula are the referee's | none | faithful |
| statement, `\nref{i-memory}`, `\nref{i-channel}`, `\nref{i-boson}` | rule 10 | three forward pointers in the statement made the node (by rule 10) depend on three nodes that depend on it | C | corrected to `\texttt{...}` |
| Setting: `H` and `κ` | dictionary, reserved symbols | `H` is the many-particle Hamiltonian and `κ = U/J` (no argument) a coupling; first use said so only by the sentence "not the one-particle model" | C | corrected: one sentence at the head of the statement |
| (d) rows `a_1, ..., a_r`; step 2.2 `K = e^{1/2}`; step 1.8 (2.2) `ξ` | report line 78 (rows unnamed); line 32 (`K`); line 307 (`v`) | `a` is the window `a = JT` in the same node; `K` is the matrix of (b); `ξ` is a reserved symbol of the dictionary | C | corrected: `β_j`, `K_AW`, `φ`; `rename/i.md` updated |
| provenance, review record | ref. lines 5 to 13, 15, 21 to 39, 133 | quotations and line numbers checked | none | faithful |

## i-pair: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (8), `e^{-u0²/3}/√3`, `[τ]_0^1`, `h²ℓ` | lines 95 to 102; ref. lines 92 to 98 | identical. The moving rays `u = γh^α` are not in the report; they are REVIEW18 line 98 ("also hold on the bounded moving rays in entry 7 by the chart argument"), recorded in the Repair remark | none | faithful |
| steps 1.1 to 1.7: `k ≤ 8D`, Gram `≤ 8`, `4√k h²/π`, `8f(0)√k hb`, `h²ℓ`, `D(z) = (2π)^{-1} min(1, 4k(b/h)²/z²)`, `2[|S|(2L+1)^D]^N √(8/(2π)) h^{s/2}`, `2/(z²+4)`, `e^{-u0²/3}/(2π√3)`, `∫2/(z²+4) = π` | lines 104 to 120 | identical; step 1.5 (2.1), (2.2), (2.3) correspond to the report's step 5 with the unconditional upper limit (2.3) from the referee (ref. lines 47, 131) | none | faithful |
| (a), (b), (c), (d) scopes | ref. lines 21, 30, 32, 47, 49, 90, 131 | see scope table: (a) P, (b) B, (c) V in the sectors of (L), (d) U | none | faithful |
| statement | rule 11 | `H` and `κ` | C | corrected (one sentence) |
| review record | ref. lines 7, 43 to 49, 98, 133 | quotations and line numbers checked | none | faithful |

## i-hop: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (9), regimes `τ < 0`, `τ = 0` (`a = 1`), `τ > 0`; `πf(c0) = (√π/2)e^{-c0²/4}` | lines 124 to 131; ref. lines 99 to 104 | identical | none | faithful |
| hypothesis `c → c0` and uniformity "over all patches containing `X`, `Y` and their neighbourhood" (reading, flagged) | line 124 ("with finite limit `c0` in this paragraph only"); ref. line 90 | marked in the Reading remark; the patches containing the comparison box is a restriction, so the reading does not strengthen | none | left |
| steps 1.1 to 1.3: squared norm 2, `2[|S|(2L+1)^D]^N h^{1/3}/√π`, eigenvalues within `h(|z|+1)`, gap `h√(z²+4)`, `ε = 2b/d_*`, `r = b²/d_*`, majorant `min(1, 4(b/h)²/z²)` | lines 152 to 156 | identical | none | faithful |
| (2) the return-loss bound; `K'`, `δ = h^{1/3}`, `h(K'+1) ≤ δ/2`, `(2/π)K'h[(d_X-1)K'h + (4DN+2)δ]`, `2f(0)K'h 4√2(4b/δ + 3b²/(hδ))`, `ε = 4b/δ`, `r = 2b²/δ`, `G_* ≥ 2h` | lines 307 to 316; ref. line 39 | identical | none | faithful |
| (c) first two assertions | ref. lines 39, 131 | U | none | faithful |
| statement | rule 11 | `H` and `κ` | C | corrected |
| review record | ref. lines 8, 39, 51, 84, 131 | checked | none | faithful |

## i-boson: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| `K_m(z)`, `B_j(a,z)`, `B_j(∞,z)`, (1), (2) = (10), (11), `4[2κ² + 6(z²+4)]`, `λ³ - κλ² - (z²+4)λ + κz²`, `3√π/16`, `6/(z²+4)²`, `3π/8` | lines 133 to 160; ref. line 51, 105 to 110 | identical. The node states the statement of REVIEW18 item 3 (`m ≥ 1` on the bond, any spectators) with the report's case `m = N`, `k_0 = 0` inside; recorded in the Repair remark | none | faithful |
| (d) on-site model; "no spectator shift" (step 1.7) | lines 150, 152 ("`κj(N-j)` by its negative"); ref. lines 9, 30, 110 | the report states the on-site case only for `N` bosons on the bond; the referee's accepted statement 3 uses `-κ` in `K_m`. "No spectator shift" is the transcriber's remark (an on-site term does not couple neighbouring sites); it is true and does not strengthen beyond the referee's `K_m` | C | left; added to the Reading remark |
| (e), step 1.8 (decision 2 of the writer) | line 7 ("two different answers at configuration-graph distance two"); ref. line 110 | the node cited `i-pair` (b) (box patches or fixed patches) and `i-disjoint` (a) for the plateau as if without (L) and said "in the respective scopes". The referee's sentence names no window. Without (L) the three landings are comparable in the windows `τ > 1` (all three unconditional) and at the plateau in the scopes of the three nodes | C | corrected: (e) and step 1.8 say so; step 1.8 cites `i-disjoint` (b) for the plateau zero (unconditional) |
| dependency on `i-disjoint` | rule 10 | cited in step 1.8 only; `i-disjoint` does not cite `i-boson` anywhere (statement, proof, remarks); no cycle; the step uses only `i-disjoint` (a) at `α = 1` (windows) and (b) | none | faithful |
| (a)/(b) "patches containing the bond and its neighbourhood" | ref. line 90 | restriction of the referee's "patches with the specified local geometry"; weaker, now flagged in the Reading remark | C | corrected (remark) |
| statement | rule 11 | `H`, `κ` | C | corrected |
| review record | ref. lines 9, 51, 105 to 110, 84 | checked | none | faithful |

## i-resonance: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| event `E`, `c_*`, `K_b`, `C_b`, `D_b`, threshold, (1), `JT = 1/h`, `2h² ≤ Γ ≤ h²√(K_b²+64)`, `|K_YX| ∈ [h², 4h²]`, `r ≤ C_b h³`, `c_0 ≤ (2B_0 + 4B_0²)h`, `D_b h`, `1/[4(K_b²+64)]`, `4σ|t|h²` | lines 168 to 182; ref. lines 53, 111 | identical (the node gives `3/[4(K_b²+64)] ≥ 1/[2(K_b²+64)]`, arithmetic checked) | none | faithful |
| step 1.1, parenthesis "(the term `|Δ|` contributes `2h²` and `B_1^* R B_1` contributes at most `(bg_0)² ≤ 4B_0²h²`)" | line 180 ("by (6) and `|Δ| ≤ 2h²`"); ref. line 53 ("the difference of the two diagonal shifts is bounded by `4B_0²h²`") | the justification is not in the sources, and "at most `(bg_0)²`" is not correct as written (an entry of `B_1^* R B_1` is bounded by `g_0 b²`, a difference of two entries by `2g_0b²`; with `g_0 ≤ 2` the conclusion `4B_0²h²` stands, but not by the stated bound) | A | corrected: replaced by the referee's sentence |
| step 2.3 cites `\nref{i-pair}` (two-level formula) | rule 10: `i-pair` not in the head | citation in a proof that the head does not list | C | corrected: the formula is stated with its diagonalisation and `i-pair` named by `\texttt` as a comparison; head unchanged |
| (c) amplitude `→ 0` uniformly in `t ∈ [0, T]` and in the samples of `E` | line 8, 178, 182 ("transfer ... vanishes"); ref. line 53 ("effective amplitude is at most `4σ|t|h² = o(1)` and `2c_0 + σ|t| r = o(1)` uniformly on the same event") | the node states the amplitude (the referee's uniformity), which implies the report's statement for the transfer; marked in the Reading remark | none | left |
| "event in §3" of the referee read as the event of REPORT18 §7 `⟨1⟩1` | ref. line 111 | marked in the Reading remark | none | left |
| statement | rule 11 | `H`, `κ = 1/h` | C | corrected |
| review record | ref. lines 10, 53, 111 | checked | none | faithful |

## i-memory: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (13): `min{1, (4+20a)h/ε + 12f(0)ε}`, `ε = √((4+20a)h/(12f(0)))`, `2√(12f(0)(4+20a)h)`, uniform `o(1)` for `τ < 1` | lines 186 to 195; ref. lines 63, 112 to 117 | identical; steps: `[D,Γ_j] = Ω_jΓ_j`, `hΩ_j = v_l - v_r + u(n_{l-1} - n_{r+1})`, six intervals of length `2ε`, `12f(0)ε`, `‖L_i‖ ≤ 2h/ε`, four sites, five bonds, `20h/ε`, `4h/ε` | none | faithful |
| the bulk autocorrelation `1 - √π h + o(h)` (decision 1 of the writer) | lines 9, 258 to 273; ref. lines 11, 80, 117 | nowhere asserted in `i-memory`: the statement, proof and remarks contain only (13) and the remark Reading points to `i-channel`; the dag row and the dagrow say the same. Placement is a change of the node that holds an accepted statement, not of its status or content | none | faithful |
| statement `\nref{i-multiplet}` | rule 10 | the head lists `dictionary` only; the statement cited `i-multiplet` for notation | C | corrected to `\texttt`; `H` sentence added |
| review record | ref. lines 11, 63, 84 | checked | none | faithful |

## i-channel: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), (3) = (14), (15), (16); (a) `S ≤ min(2a², 4πf(0)h)`, `4πf(0)h ≤ 1`, `νS`, `(1-ν)S`, `d_i√(1-S)` | lines 199 to 214; ref. lines 67, 118 to 130 | identical | none | faithful |
| (4) = (17): `E_p = 12f(0)[(4+20a)²+8]h²/w + (288/π)wδ + 12f(0)w[(16+112a)h/δ + 4h²/δ²]`, `w = h^{2/3}`, `δ = h^{3/8}` | lines 216 to 221 | identical | none | faithful |
| (5) = (18): `L_c`, `k_c`, `η_c = min(2, 96Σ(32a)^m/m!)`, `E_o = η_c + 4h² + max{2n²h^{4/3}, 2exp[-h^{-2/3}/(2n)]}`, `4E_p + 2E_o` | lines 222 to 227 | formulas identical. The hypothesis `0 < h ≤ 1/4` of the paragraph (line 216) was stated for (b) only; (c) as transcribed had no range of `h`, and `G_t` is not defined without it (`S ≤ 1` needs `4πf(0)h ≤ 1`) | A | corrected: "For `0 < h ≤ 1/4`" in (c) |
| (6), (d): `0 ≤ a ≤ h^{-τ}`, `0 ≤ τ < 1/6`; `o(h)` uniformly in length and `U`; powers `4/3 - 2τ`, `25/24`, `31/24 - τ`, `23/12`; `k_c ≥ 200(1+a+ℓ)`, `n ≤ 2003 + 2000(a+ℓ)`, `η_c ≤ 192 h^{100}` | lines 228 to 232, 256; ref. lines 78, 130 | identical | none | faithful |
| (e) range (decision 1) | lines 9, 263 to 269; ref. lines 11, 80, 117 | exactly the referee's: product state of density `ν` (`0 < ν < 1`), bulk (`z_i = 2`), fixed `U/J` (`u0 = 0`), `a = h^{-τ}`, `0 < τ < 1/6`; `C_i` defined as in the report; the whole proof is steps 1.3 to 1.8 using (3), (4) of this node, which is why it is here and not in `i-memory` | none | faithful |
| (e) "uniform in length" | ref. line 11 ("(19a) ... with the latter uniform in length") | omitted by the node | B | corrected: added |
| `z_i ∈ {1, 2}` with `n ≥ 1` | line 199 ("the physical coordination") | a chain of one site has coordination 0 | C | corrected: `z_i ∈ {0, 1, 2}` |
| steps 1.2 to 1.6: recursion `2‖D'‖`, `2Σ∫C`, `S_j = [j-1, j+2]`, six/seven choices, `14`, `96(32a)^m/m!`, `‖F‖ ≤ 4h/δ`, `40h/δ`, `16h/δ`, `(8+56a)h/δ`, `2·4·3²`, `(2/π)wδ`, `exp[-a²/(2nh²)]`, `(2n)²a²/2`, `4h²` | lines 234 to 254; ref. lines 69 to 78 | identical | none | faithful |
| Reading: `1 - C_i` as the sum of the two flip probabilities | line 271; ref. line 80 ("the loss is the sum of the two flip probabilities, with error at most `2E_p`") | marked; the referee says the same; no strengthening | none | left |
| statement `\nref{i-multiplet}` | rule 10 | not in the head (`i-memory` only) | C | corrected to `\texttt`; `H` sentence added |
| review record | ref. lines 11, 12, 65 to 80, 117 to 130 | checked | none | faithful |

## i-disjoint: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (20): `e^{-u0²/4} max(0, min(τ, 1-α))`, `1-α` at the plateau, `u = γh^α`, `0 ≤ α ≤ 1`, `γ ≠ 0` | lines 277 to 283; ref. lines 55, 131 | identical. The plateau sentence stood under "(no localization input)" with the scope only in the preamble | C | corrected: "(windows: no localization input)" and "At the plateau (in the scope of the first paragraph)" |
| wording "where `JT` has the power `|U|/J`" | line 283 ("has the power of `|U|/J`") | garbled: means the same power of `h` | C | corrected |
| steps 1.1 to 1.3: `a_1 = v_1 - v_0`, `a_2 = v_2 - v_3`, `Δ = a_1 + a_2 + u`, Gram `≤ 16`, `√(16/(2π))`, `u/(ζ(ζ+u))`, `f(0)f(u0)`, `4πf(0)f(u0) = e^{-u0²/4}` | lines 285 to 289; ref. line 55 | identical | none | faithful |
| (b) | lines 283, 305 to 307; ref. lines 55, 131 | U; includes `U = 0` at `α = 1` (ref. line 55) | none | faithful |
| (c) = (21): five landings `{-2,1}, {-1,0}, {-1,2}, {0,3}, {1,2}`, `4e^{-u0²/3}/√3 [τ] + e^{-u0²/4}max(0, min(τ, 1-α))`, `4/√3` | lines 293 to 301; ref. lines 57, 131 | identical | none | faithful |
| (d) `1 - Π_XX = hΣπf(c_{Y,0}) + o(h)`; non-neighbours `o(h)` | lines 299, 303; ref. lines 59, 131 | the report's "plateau probability of any displacement" read as `1 - Π_XX` (the referee's wording, ref. line 131): marked in the Repair remark. The node justifies `1 - Π_XX = lim Σ_{Y≠X} p̄_T` by "probabilities sum to one", not in the report | C | left; added to the Reading remark |
| step 2.3 "Sum `\nref{i-hop}` (1)" | line 303 ("Sum (9)") | the plateau needs `i-hop` (b) as well as (1) | C | corrected: "(1) and (b)" |
| step 2.2 constants: `w = h^{9/10}`, `δ = h^{1/3}`, `v_* = h^{11/10}`, `8f(0)b²/w`, `2f(0)v_*`, `(2/π)[2N(2L+1)^D]^N wδ`, `4b/δ`, `2b²/δ`, `δ/2`, `h^{11/10}`, `h^{37/30}`, `2(2DN)²h^{22/15}` | line 303; ref. line 59 | identical (the exponents recomputed: `2 + 9/10 - 1/3 - 11/10 = 22/15`) | none | faithful |
| dependencies | rule 10 | head `i-multiplet`, `i-pair`, `i-hop`, equals the `\nref` in statement and proof; `i-boson` not cited | none | faithful |
| statement | rule 11 | `H`, `κ` | C | corrected |
| review record | ref. lines 13, 55 to 59, 131 | checked | none | faithful |

## The four points of the writer

1. **The bulk autocorrelation.** In `i-memory` nothing of it is asserted (statement (1) only; the Reading remark says where it is). In `i-channel` (e) it is asserted exactly in the referee's range: product state of density `ν`, `0 < ν < 1`; fixed `U/J` (`u0 = 0`); bulk (`z_i = 2`); `a = h^{-τ}`, `0 < τ < 1/6`; the general limit (7) for `u → u0` finite, uniform in the length (added). The proof uses (3) (the damping kernel) and (4) (the flip error), which are in `i-channel`. Decision approved. The NODEMAP row and the `dag.md` row of `i-channel` state "the bulk autocorrelation `1 - √π h + o(h)`" without the range; the dagrow was completed (see C), the NODEMAP and `dag.md` text is not in my files (Unresolved 2).
2. **`i-boson` depends on `i-disjoint`.** No cycle: `i-disjoint` cites `i-multiplet`, `i-pair`, `i-hop` only. The step (1.8) uses `i-disjoint` (a) at `α = 1` for the windows (coefficient 0) and (b) for the plateau (zero normalised coefficient, unconditional). The step was tightened (C) so that it does not read as an unconditional plateau comparison for `i-pair`.
3. **Readings.** (i) the correlator and the sup-norm: marked in the Reading remark (i), restricts nothing. (ii) (3) as "(1) with `S_L = 0` plus (3)": marked, the hypotheses are those for the box Hamiltonian, which weakens. (iii) the "finite-matrix plateau" `Σθ_j²`: marked, but the transcribed wording "no restriction on `ε, r`" claimed more than the referee: corrected (A2). `i-hop` `c → c0` and the uniformity over patches containing `X`, `Y` and the comparison box: marked, only restrictive. `i-resonance` event: marked. `i-channel` `1 - C_i`: marked, equals the referee's sentence. `i-disjoint` "plateau probability of any displacement" = `1 - Π_XX`: the referee's own wording; marked in Repair.
4. **`κ` and `H`.** No node said that `H` differs from the dictionary's and that `κ = U/J` is a coupling (dictionary: `κ(τ)` reserved, `H` reserved; `κ` without argument is already listed as a local rate in `x-pl-planb`, `x-pl-ko`). Each statement of the eight nodes now carries one sentence. `ξ` (reserved) used for a vector in `i-multiplet` step 1.8 and `a` for rows in (d) were renamed.

## Unresolved

1. **Reserved letters with subscripts or primes.** `F_0`, `F'` (`F` is the bridge-range law), `d_*`, `d_H`, `d'` (`d` is the distance), `c_0`, `g_0`, `g` and `t'` (a time) are local objects of REPORT18 that I left, as defined in the node where they are used; the dictionary's "known departures" does not mention them. The owner may add `F_0`, `d_*` to the list or rename.
2. **`dag.md` / NODEMAP text of `i-channel`.** Both say "the bulk autocorrelation `1 - √π h + o(h)`" without "product state, fixed `U/J`, `0 < τ < 1/6`". As a one-line row it can be read as stronger than the referee's statement. `dagrows/i.md` was corrected; `dag.md` is regenerated from NODEMAP and the dagrows by `assemble`, and the NODEMAP text is not mine. `tools/dag.py assemble` was run, so `dag.md` carries my dagrow; the "source" column text of the row is from NODEMAP and still lacks the range.
3. **(L) is not a node.** Statements of `i-pair`, `i-hop`, `i-boson`, `i-disjoint` that rest on (L) say so, but there is no `in-` row for Aizenman and Warzel 2009 in the graph, so `tools/dag.py` cannot show "rests on" for these statements. All eight nodes are `accepted` and (L) is a hypothesis, not a result; the owner may want an `input` node. The extension of (L) to the moving couplings `|U|/σ ≤ u_max` (step 2.2 of `i-multiplet`) is the referee's own reading of the literature proof, not verified.
4. **Elaboration of one-line steps.** `i-multiplet` step 1.7 (the norms `‖RB_1‖`, `‖Z - P‖`, `‖K‖`), `i-hop` step 1.3 (2.1) (cancellation of the first-order residual), `i-multiplet` step 1.1 (2.1) have wording beyond the report's one sentence; the referee checked the results (ref. lines 38, 51), and the review records list them in Gaps. Left.
5. **`i-resonance` (c)** states the amplitude, not the averaged transfer; follows from ref. line 53, but a reader of the report's sentence "transfer vanishes" sees the weaker form. Left.
6. **`i-channel` (a), (c)** use `G_t`; the CPTP property needs `4πf(0)h ≤ 1`, which follows from `h ≤ 1/4` (`2√π/4 < 1`); I checked the arithmetic, the report does not state it.
7. **Status and scope.** The statuses in `\nodehead` equal NODEMAP (`accepted`) for all eight nodes. The scope table shows that the accepted statuses of `i-pair`, `i-hop`, `i-boson`, `i-disjoint` cover their (L)-dependent parts only as conditional on (L), as the statements now say; no status is raised or lowered here.

## Counts

Displays compared (numbered displays (1) to (21) and (19a) of the report against the nodes and the referee, and the unnumbered displays, constants and step-by-step bounds of the steps): `i-multiplet` 8 + 18, `i-pair` 1 + 12, `i-hop` 2 + 10, `i-boson` 2 + 9, `i-resonance` 1 + 14, `i-memory` 1 + 8, `i-channel` 7 + 24, `i-disjoint` 2 + 14: 24 numbered and 109 in the steps, 133 in all.

Corrections by severity: A 3 (`i-multiplet` (f) hypotheses; `i-channel` (c) dropped `h ≤ 1/4`; `i-resonance` step 1.1 unsupported bound), B 1 (`i-channel` (e) "uniform in length"), C 22 (dependency citations: `i-multiplet`, `i-memory`, `i-channel`, `i-resonance` 4; head and statement notation `H`, `κ` in all eight nodes 8; renamings `β_j`, `K_AW`, `φ` in `i-multiplet` 1; `z_i` range 1; `i-boson` (e) and step 1.8 1, Reading remarks of `i-boson` and `i-disjoint` 2; `i-disjoint` scope parentheses, wording, citation of `i-hop` (b) 3; `dagrows/i.md` row of `i-channel` 1; `rename/i.md` 1). The three A corrections change a statement or a proof step; the others are scope wording, references and notation.
