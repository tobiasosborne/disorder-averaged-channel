# Audit of prefix p (REPORT15, REVIEW15)

Sources read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF.md`, `NODE_BRIEF3.md`, `dictionary-body.tex`, `theory/large_t/REPORT15.md` (243 lines), `REVIEW15.md` (132 lines), the seven nodes `nodes/p-*.tex`, the seven review records `reviews/p-*.md`, `consolidation/rename/p.md`, `consolidation/dagrows/p.md`, the NODEMAP rows, and the example audit `consolidation/audit/a.md`. The cited nodes were opened to check that the named displays and parts say what the step uses: `h-spatial` (c) (2), `h-certificate` (4) and last row, `f-cut` (d) (4), `f-intensity` (b) (2), `f-target` (1), `l-axial` (a), (b), (c), step 1 and its Repair remark, `l-volume` (a), (b), (d), `l-two` (c), `h-time` (c), `t-next` (b), `s-distance` (2), `c-log`. Report line numbers are those of REPORT15.md; "ref. line" is a line of REVIEW15.md. There is no pass-1 inventory; the `from` column of NODEMAP names the sections. The referee's list "Statements that may enter the record as accepted" (ref. lines 125 to 131) agrees with the statements of the nodes except where noted below.

After the corrections `nodes/test.sh p` prints `COMPILED` (25 pages), no overfull box wider than 5 pt, no missing characters (the one "undefined" hit is the LuaLaTeX font-shape warning for `Commissioner-var`, as in the audit of `a`). `tools/dag.py assemble` wrote `dag.md` (191 rows). `tools/dag.py check` reports 76 errors, none on prefix `p` (17 on `d`, 14 on `i`, 14 on `m`, 19 on `u`, 12 on `y`: missing node, review or row files and dependency mismatches of the campaigns that were being written at the same time); not touched.

## Decisions on the six flagged places

1. **Cutoff error `k(n)` against `k(n)/2` (report §5 step 2, line 155; ref. line 87).** The report says the difference of the fractions is at most `2ηnN+2η(nN)² ≤ k(n)`; the referee says `≤ k(n)/2`. Recomputed from `η=k(n)/(8(nN)²)`: `2ηnN+2η(nN)² = k(n)/(4nN)+k(n)/4 ≤ k(n)/2`. The node `p-rate` step 2 now states the referee's `k(n)/2` and says it is at most `k(n)`, as required by (2) of `p-gap-measure`; a new `Repair.` remark records the report's weaker value. Review record updated. Severity C (the stated bound is the referee's, sharper than the report's; nothing downstream changes since (2) needs only `≤ k(n)`).
2. **Schur cutoff `2^15h²/n` against `2^14h²/n` (report §3 step 5, line 74; ref. line 37).** The report states `2^15h²/n`; the referee computes `64·2(4h)²·8/n = 2^14h²/n` and adds "The stated `2^15h²/n` is valid", and her own step 6 (ref. line 44) still uses `M2^15h²`. The node `p-gap-measure` step 5 now claims `2^14h²/n` (the proved bound) and says that `2^15h²/n`, the report's value, is covered by it and is the value that enters step 6 and `C_*` (as in the report and the referee's step 6). The remark Repair (iv) and the review record say so. Severity C.
3. **"The kernel is at least 1/2 for |g| ≤ 1/s" (report §4 step 3, line 116; ref. line 77).** The kernel is `sinc²(sg/2)`, so `w = sg/2` and `|w| ≤ 1/2` on `|g| ≤ 1/s`; then `sin w/w ≥ 1-w²/6 ≥ 23/24` and the square is `≥ (23/24)² > 1/2`. The report's check 4 (line 227) gives the value at `g=1/s` as `4 sin²(1/2) = sinc²(1/2) ≈ 0.919 > 1/2`, which agrees. The node `p-window` step 3 says exactly this ("the kernel is its square with `w=sg/2`"); the factor `D_0 = 2(1+2W_1)` follows. Faithful; no change.
4. **Half-plane against any site set (`p-rate`).** REVIEW15 asserts two things. (i) §3, ref. line 66: the unconditional result "is for finite or cofinite site observations and for a fixed landing. For a general infinite and co-infinite set of sites the implication from fixed-site limits is false without further input", with a counterexample on `ℓ²(Z)` (multiplication by `E` on `L²(dE/2π)`, outside the Anderson model); and "For the report's half-plane bound in the certified range, §5 supplies the missing tightness." (ii) §5 step 4, ref. line 95, last sentence: "The estimate for the half-plane in (10) in fact works for any site set by the same restriction to `B_L`." Nothing else in the referee report bears on it. The two passages are not strictly contradictory: (i) is about arbitrary disorder, where the counterexample is not an Anderson operator and no tightness is available, and (ii) is inside the range `σ/J ≥ 11.85`, where the tightness of `h-spatial` (c) bounds the part of any set outside `B_L` by `U_h e^{-θL/2}` independently of the set. But the referee does not say so, and does not write the argument for a general set; the accepted statement 2 (ref. line 128) lists only the one-landing, fixed-square and half-plane majorants. The node `p-rate` keeps only these three and asserts nothing for other sites sets; its remark now quotes both passages and says the discrepancy is recorded, not resolved (the old remark quoted only (ii)). The review record is updated likewise. Listed in Unresolved 1.
5. **`p-gap-measure` and `f-intensity`.** Verified against the proof steps: no `\nref` occurs in the statement or in any step; the atom is derived in the last paragraph of step 8 ("The atom": `(ω⊗ω)({E=E'}) = Σ_E ω({E})²` by Fubini, expectation, `Π_xa`), which is the referee's "The proof above establishes it directly" (ref. line 64). `f-intensity` (2) occurs only in the Repair remark, where it is said to be recovered and not used. The head `dictionary` and the dagrows entry `none` agree. Faithful. (`f-intensity` (b) (2) is the formula of the plateau `Π^∞_xo`, as the report cites it.)
6. **`p-moments` as a conditional criterion.** The density hypothesis (13) occurs, as (2) of the node, in: the statement of (b) ("Suppose (hypothesis) that..."), with the sentence that it is not proved and that no other singularity is excluded; step 1 ("If (2) holds, `w` is bounded near zero"); step 3 (the proof of (b), under the hypothesis; "the density is real and even" refers to the density of the hypothesis); the final step ("Insert (2)"); the remark Scope (the hypothesis for the lattice "and any sharp late-time equivalent are not" proved); the remark Check. In `p-open` (b) it appears as an open conjecture with the conditional "If (1) holds with c ≠ 0". In no place is it asserted for the lattice. The dagrows row says "hypothesis for the lattice NOT proved". Faithful.

## p-gap-measure: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (1), (2), (3), parts (a), (b), (c) | lines 29 to 42; ref. line 127 | identical up to renamings (`f` to `ψ`, `λ` to `ω`): `A_*`, `z_j`, `k(n)`, `C_*`, `D_a`, `1/n`, `52M²n|I|/k(n)`, `2C_*/n`; the "at most thirteen sites" is the report's and the referee's | none | faithful |
| step 1 | lines 44 to 48; ref. line 19 | `2(1+4h²)/n²+26/n²+26e^{-n²/2}` and the total `(54+8h²)/n²` (the referee's) identical; recomputed `2+8h²+26+26 = 54+8h²` | none | faithful |
| step 2, last sentence of the proof | line 54 ("The case of no neighbours cannot contribute"); ref. line 21 ("The isolated root has no such pair") | the node had changed the report's sentence to "no such neighbour" | C | corrected: the report's wording kept, the referee's added |
| step 2 constants `(2n+4h)√k(n) = hz_7/2`, `|L_a| ≥ 1/(4hn)`, `|r_b| ≥ 1/(16hn) ≥ 1/(4n²) > z_0`, `(n+1)z_7/4` | lines 50 to 55; ref. line 21 | identical; `|L_a| ≥ 1/(4hn)` is the referee's, not in the report | none | faithful |
| step 3 | lines 57 to 61; ref. line 23 | `5(n+1)z_{j+1}`, `4(n+1)z_{j+1}`, `4√(5(n+1)) z_j^{16}`, "at most eight sites", "seven intervals", "at most six other moduli" identical | none | faithful |
| step 4 | lines 63 to 72; ref. lines 27 to 35 | `M^{|S|}(4n/z_j)^{|S|-1}`, `‖B‖ ≤ 4h`, `‖K_S‖ ≤ 4h+n`, `‖(D_S)‖ ≤ 3n+4h ≤ 4n` identical; the chart and Jacobian formula are the referee's repaired version | none | faithful |
| step 4, symbol `J_S` | ref. line 33 (`J_S = S∖{a}`) | `J` is reserved (hopping) | C | corrected: `S^∘`; row added to `rename/p.md` |
| step 5, the claim | line 74; ref. line 37 | the node claimed `2^15h²/n` and put `2^14h²/n` in parentheses | C (flagged place 2) | corrected: the claim is the proved `2^14h²/n`, covered by `2^15h²/n` |
| step 5, symbol `F(E)` | line 74 | `F` reserved (bridge-range law) | C | corrected: `\mathcal F`; row added |
| step 6 | lines 76 to 81; ref. lines 39, 44 | `(2n)^7(4n)^7 4√(5(n+1)) z_j^9 ≤ 2^{26}n^{15}n^{-900} ≤ 1/n`, `4·2^8·2^8·7 = 1 835 008 < 2^{21}`, `2^{21}(1+M2^{15}h²)/n`, `C_* = 2^{60}(1+h²)` identical; recomputed `4·256·256·7 = 1 835 008` | none | faithful |
| step 7 | lines 83 to 87; ref. lines 46 to 48 | `2M²/k(n)`, area `2n|I|`, thirteen sites, `52M²n|I|/k(n)` identical | none | faithful |
| step 7, "and the cutoffs of step ⟨1⟩1" after "the energy tail" | line 87; ref. line 48 ("another `C_*/n` for the energy tail") | the added words are the transcriber's gloss | C | corrected: removed |
| step 7, symbols `A_l(x), B_l(x)`, `A_1B_2-A_2B_1` | line 87; ref. line 46 | `A` is reserved (adjacency matrix) | C | corrected: `α_l, β_l`; row added |
| step 8 | lines 89 to 91; ref. lines 52 to 64 | strong resolvent convergence, products, absolute continuity, signed landing, domination `|D_xa| ≤ (R_a+R_x)/2`, `‖D_xa‖_TV ≤ 1`, atom `Π_xa` all follow the referee's repaired version; no passage omitted. The Riemann-Lebesgue and the escape paragraphs belong to `p-pointwise` (rename table) | none | faithful |
| step 8, "even because ... invariant under `(E,E')↔(E',E)`" and "even" in (c) | line 91 (landing); line 192 (§7: the escape density "is real, even and integrable"); ref. line 111 | evenness of the density of one landing is stated in neither report nor referee; it is a one-line consequence of the symmetry of `E[ω⊗ω]` | C | left in the statement (it is true and the report states it for the sum); a `Reading.` remark added saying it is the transcriber's and used nowhere in (a), (b); see Unresolved 3 |
| provenance | lines 91 | said the node stops before the paragraph "For a signed landing", but steps 8 includes its first part | C | corrected |
| remark Check | lines 224 to 229; ref. lines 117, 118 | "the count of tests ... and the total exceptional length were checked": the report calls them an arithmetic check (§8 item 2); the referee's script checked the Boole identity and the dyadic factor | C | corrected |
| remark Repair (iv) | ref. line 37 | said only "`2^14` proved, `2^15` valid" | C | corrected to match the claim of step 5 |
| dependencies | n/a | head `dictionary`, row `none`, no `\nref` in statement or proof (`f-intensity`, `f-target` only in remarks) | none | faithful |

## p-pointwise: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, (1), the limits | lines 91; ref. lines 64, 66, 127 | `p_t(x)−Π_xo = ∫cos(sg)ψ_xo dg`, the bound `½‖ψ(·+π/s)−ψ‖_1`, `P_R(t) → 1−Σ_{B_R}Π_xo`, `R` fixed finite: identical. The bound for `P_R` with `ψ_R = Σψ_xo` is the same estimate applied to the sum (report: "Summing the finitely many landings ... proves result 1") | none | faithful |
| steps 1 to 4 | line 91; ref. lines 64 to 66 | Riemann-Lebesgue by step functions, the translation by `π/s`, the conservation identity: each is in the report or the referee; the display `∫cos(sg)ψ(g+π/s)dg = −∫cos(sg)ψ(g)dg` and "the transform of an interval indicator is bounded by `2/s`" are one-line details of the report's sentences | none | faithful |
| provenance and review record, "REVIEW15 §3 (last two paragraphs)" | ref. lines 64 and 66 | the passages used are lines 64 and 66, the third and second from last paragraph (line 68 is the last and is about spectral type) | C | corrected to "lines 64 and 66" |
| `reviews/p-pointwise.md`, Checked: "The referee verified the counterexample" | ref. line 66 | the referee states the counterexample; she does not report a check | C | corrected |
| remark Scope | ref. line 66 | the counterexample as stated by the referee; "The report's half-plane statement is in `p-rate`, where tightness is supplied" is the referee's "§5 supplies the missing tightness" | none | faithful; see the decision 4 |
| dependencies | n/a | head `p-gap-measure`, `dictionary`; statement and proof cite `p-gap-measure` only; row agrees | none | faithful |

## p-window: corrected (notation)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2): `s_0, c, a_h, ν = 2.693851 a_h, θ, S_h = 4·3^{51}/(1−ν), U_h, b(s), D_h, H_m, D_0` | lines 97 to 107; ref. line 73 | identical up to `H_m → W_m`, `b → 𝔟` (the `.5464` and `11.85` as in the last row of `h-certificate`; the table row `11.85 | .5464 | ... | .999887` agrees) | none | faithful |
| (a), (b), (c) | lines 108 to 109; ref. line 129 | window bound `min(1, W_m 𝔟(s)²/s)`, `mD_0 r 𝔟(1/r)²`, `α=1/2`, `C_B = 16mD_0√h` identical. The node writes the weight of (b) for finite boxes as `E Σ_{0<|e_i−e_j|≤r}|u_i(a)u_j(a)⟨u_i,Qu_j⟩|`, the form of `f-target` (1); the report says "absolute-weight sum for the same projection" | none | faithful (the node's form is the one of `f-target`, and by the triangle inequality in step 4 it is bounded by the sum over sites) |
| steps 1 to 5 | lines 111 to 124; ref. lines 73 to 81 | `L = ⌈(8/θ)log 2s⌉`, `N ≤ D_h 𝔟²`, `4h√U_h/s` per comparison (`2h√U_h/s` at `v=2s` before doubling), `2Mm^{3/4}D_h`, `Σ(j+1)²/2^j = 12`, `(1+2W_1)𝔟²/s`, `23/24`, `16√r`, `y = 3−log 2`, `1/k(n) ≤ 36h^{-2}n^{2A_*+2}`, `1872 = 52·36`, `16D_0/√n`, `√n_0 v^β ≥ 1`, `p/(p−1)+pB_0^q/(q−p)` identical; recomputed `e^{-θL/4} ≤ (2s)^{-2}`, `vn^{2A_*+3} = 1/n`, `(2A_*+4)β = 1/2`, `|E_y| ≤ min(1/y,(B_0/y)^q)` | none | faithful |
| citations `h-spatial` (c) (2), `h-certificate` (4), last row, `f-cut` (4), `h-time` (c) | ref. lines 73, 75 | checked in the cited nodes: `h-spatial` (c) (2) is `sup_t P_R(t) ≤ U e^{-θd/2}` with `U = 4ρ(0)Γ_hS(4h+1)+4` (so with `R = L−1`, `d=L`, the node's use); `f-cut` (d) (4) is `(N−1)m^{3/4}/(√(2π)σT) = M(N−1)m^{3/4}/v` | none | faithful |
| statement, symbol `F` for the set of `m` sites | line 109 (the report names no set) | `F` is reserved; the set is the transcriber's | C | corrected: `\mathcal F`; row added |
| units | n/a | statement is "σ-units" but the window is written with `e^{itH}` (physical `H`) | C | left, see Unresolved 4 |
| dependencies | n/a | head `p-gap-measure`, `h-certificate`, `h-spatial`, `f-cut`, `dictionary`; each cited in statement or proof; `h-time`, `f-target` only in the remark; row agrees | none | faithful |

## p-rate: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) to (5) | lines 128 to 150; ref. lines 85, 93, 95 | `N, n, η→ε, K`, `V(s), Y(s), Z(s)`, the three bounds identical; `1000N⁴n/(sε²)`, `32M²(K+2)N²/n`, `2U_h e^{-θL/2}`, the thresholds, `s^{-1/[64(A_*+10)]}` identical | none | faithful |
| step 1 | lines 153; ref. line 85 | the spacing cost `16M²N²(Kn+3)/n² ≤ 32M²(K+2)N²/n` is the referee's computation; recomputed | none | faithful |
| step 2, `k(n)` against `k(n)/2` | line 155; ref. line 87 | node had `≤ k(n)/2 ≤ k(n)` with a parenthesis on the two values | C (flagged place 1) | corrected: states `k(n)/2`; Repair remark added |
| step 3 | lines 157 to 159; ref. line 93 | `4n`, `4n√N`, `2`, `(4+8√N)n/ε²`, `2n+4n√N/ε`, `(11+12√N)n/ε²`, `1000N⁴n/(sε²)` identical (the `(11+12√N)` is the referee's) | none | faithful |
| step 3, symbol `F` (vector field `∇g/𝒢²`) | line 159 | `F` reserved | C | corrected: `\mathcal F`; row added |
| step 4 | line 161; ref. line 95 | `8h√U_h/s`, `Y(s)+MN/s`, `W_1𝔟²/s`, `2U_he^{-θL/2}` identical. "Pure point type is part of `h-spatial` (c)": `h-spatial` (c) states that the infinite-volume root measure is pure point throughout the range, as the report's "Pure point type there" says | none | faithful |
| step 5 | line 163; ref. line 97 | `η^{-2} = 64(nN)⁴k(n)^{-2} ≤ 64·6⁴h^{-4}N⁴n^{4A_*+8}`, `n^{4A_*+9} ≤ s^{1/4}`, `N^8 s^{-3/4}`, `(2s)^{-3}`, `𝔟^{9/2}/n`, `s^{-1/[32(A_*+10)]}`, `(2s)^{-4}` identical; recomputed | none | faithful |
| remark on "any site set" | ref. lines 66, 95 | the node quoted only the second passage and said the record keeps the half-plane | C | corrected: both passages quoted, the discrepancy recorded (decision 4; Unresolved 1) |
| dependencies | n/a | head `p-gap-measure`, `p-window`, `h-spatial`, `f-cut`; each cited in the proof; `p-pointwise` only in the remark; row agrees | none | faithful |

## p-single-time: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), `k`, `Y_k`, `B_k` (`𝓑_k`), `Λ_d`, `3·2^{-k}/Λ_d`, `6·2^{-k}/Λ_d ≤ 6h^{d+2}/Λ_d` | lines 170, 179 to 186, 188; ref. line 103 | identical; recomputed `4ehs/k ≤ 1/4`, `es√(2/k) ≤ 1/4` from the specified `k`; `2·2^{-k}+2^{-2k} ≤ 3·2^{-k}`; `2^{-k} ≤ h^{d+2}` | none | faithful |
| step 1 | line 174; ref. line 101 | the paragraph on the companion root, the second derivative and the repaired square summation is the report's; checked against `l-axial` (a) ("The same formula holds instantaneously"), (b) and its Repair remark ("exterior sites other than the four at distance `d`") | none | faithful |
| step 2, "full value at `τ=d−1` (`l-volume` (d))" | line 176; ref. line 101 | the saturation at `τ ≥ d−1` is in `l-volume` (a); (d) holds the table whose `d=2` row gives `V_2(τ) = max(0,min(1,τ))` | C | corrected: (a) for the saturation, (d) for the `d=2` row |
| remarks | lines 176, 235; ref. lines 101, 103 | the inherited results (`l-two` (c), `c-log`, `l-axial` (c), `s-distance` (2), `t-next` (b)) identical to the report; `l-axial` (c) checked: `√π a∫_0^1 J_0(2a√(v(1−v)))²dv`, `√π/2`, `o(h)` at `τ<0`, `a=1` at `τ=0` | none | faithful |
| dependencies | n/a | head `l-axial`, `l-volume`, `dictionary`; both cited in the proof; the others only in remarks; row agrees | none | faithful |

## p-moments: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (15); the bound `[2(4h+√(2k))]^k`; (2) = (13); (3) = (14) | lines 193 to 202, 206 to 213; ref. lines 107, 111 | identical; the formula for `c` by `r log(1/r)+r` as in the report | none | faithful |
| steps 2 and 3 | lines 216 to 218; ref. lines 109, 111 | `2[γ_E+L_s+sa_s]/(1+s²)`, `2(γ_E+L_s)a_s`, `π(γ_E+log s)`, `Si` primitive bounded by 4, limit `π/2`, `2∫|w'|min(6, 2/(sy))`; recomputed the derivative of `2(γ_E+L_s)a_s` and the value `2γ_E` at `s=0` | none | faithful |
| step 1, "for the order zero ... `1−Σ_{x∈B_R}δ_xo = 0`" | line 227 (check 3: "with R=0") | the node states it for every `R` (`o ∈ B_R`); it is the evaluation of (1) at `k=0` | C | left; see Unresolved 5 |
| hypothesis (13) | see decision 6 | conditional throughout | none | faithful |
| review record | ref. lines 11, 105 to 113, 131 | quotations and line numbers checked | none | faithful |
| dependencies | n/a | head `p-gap-measure`, `p-pointwise`, `p-single-time`; each cited in the proof; row agrees | none | faithful |

## p-open: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (c); odds 55%, 20%, 40% | lines 239 to 240 | identical; the 40% is for "the stated estimate at the benchmark" | none | faithful |
| (c) form `C_B(δ/J)^α` | line 240 ("the absolute-weight bound in `f-target`") | the node writes out the form of `f-target` (1), checked in `nodes/f-target.tex` | none | faithful |
| (d), open estimates named in the report | lines 8, 10 (summary 3 and 5), 234 | the node omitted "a benchmark rate at 2.309J" of summary item 3 | B | corrected: added |
| head and row, dependencies | n/a | statement (a) cites `p-gap-measure` but the head and the row did not list it | C | corrected in the head and in `dagrows/p.md` |
| remarks | lines 220, 233 to 235, 239; ref. lines 113, 121 | scalar comparison (`2r[log 2+1+log(1/r)]`, `2/(1+s²)`, `c=1`, `W^{1,1}`) identical; the report's §9 items 1 and 2 (Not refereed) identical; the report's §9 item 3 is in `p-single-time` | none | faithful |

## Unresolved

1. **Half-plane against any site set.** REVIEW15 line 66 (false for general infinite and co-infinite sets without further input; counterexample outside the Anderson model; "§5 supplies the missing tightness" for the half-plane) and line 95 ("in fact works for any site set by the same restriction to `B_L`") are not reconciled by the referee. I read them as about different regimes (arbitrary disorder and a free operator; `σ/J ≥ 11.85` with the tightness of `h-spatial` (c)), which would make them consistent, but the referee does not say this and carries out nothing for a general set. The node asserts only the one-landing, the square and the half-plane, and records the discrepancy in a remark.
2. **Which constant is "the referee's" in step 5 of §3.** The referee both proves `2^14h²/n` and uses `2^15h²/n` in her step 6. The node claims `2^14` in step 5 and uses `2^15` in step 6; both are true and the final constant `C_*` is unaffected.
3. **Evenness of the density of one landing** (`p-gap-measure` (c)). Stated by the report only for the escape density (§7, line 192). The node keeps it with a Reading remark. If the owner wants the statement strictly as the referee accepted it, delete the word "even" from (c), from step 8 and from step 1 of `p-pointwise`; no claim of (a), (b) or of the escape density in `p-moments` depends on the landing statement (`p-moments` takes the evenness of the escape density from the report).
4. **Units in `p-window`.** The window average is written with `e^{itH}` and `T`, in a node whose units line says σ-units; the scaled form is `e^{i s \widetilde H}` with `s = σt`. The report writes `p̄_{v/σ}(a)` in step 3 and `s=σT` in the statement and does not fix the notation. Left as the transcriber wrote it.
5. **Order-zero moment for every `R`** (`p-moments` step 1): the report checks it for `R=0` only. The node's general statement is the evaluation of (15) at `k=0` using `o ∈ B_R`. Left.
6. **Class of the sum in (b) of `p-window`.** The report speaks of the "absolute-weight sum for the same projection" without writing the quantity; the node uses the form of `f-target` (1) on finite boxes and the total variation `Σ_{x∈𝓕}|D_xa|` on the lattice. The two are bounded by the same constant (triangle inequality in step 4), so the statement is no stronger than the report's; left.
7. **Status and scope.** The statuses in `\nodehead` equal NODEMAP for all seven nodes. `p-moments` is `accepted` as a criterion only; the hypothesis for the lattice is not claimed anywhere. No status is raised or lowered here.

## Counts

Displays compared (numbered displays (1) to (15) of the report and the unnumbered displays and constant lists of the steps, against the node and the referee): p-gap-measure 3 + 16, p-pointwise 1 + 3, p-window 3 + 10, p-rate 5 + 11, p-single-time 2 + 8, p-moments 3 + 7, p-open 1 + 3; 18 numbered and 58 in steps, 76 in all.

Corrections by severity: A 0; B 1 (`p-open` (d): the omitted "benchmark rate"); C 24 (`p-gap-measure` 10: step 2 wording, step 5 claim, step 7 gloss, provenance, Check remark, Repair (iv), three renamings `J_S`, `A_l,B_l`, `F` counted once each, Reading remark; `p-pointwise` 2; `p-window` 1; `p-rate` 4: `k(n)/2`, `F`, discrepancy remark, review; `p-single-time` 1; `p-open` 1, the dependency list in head and row, counted once; the review records of `p-gap-measure`, `p-pointwise` and `p-rate` and `rename/p.md` were updated with them). Two of the C corrections replace a stated constant by the referee's sharper bound (`k(n)/2`, `2^14h²/n`); each is implied by the other one the node had, and no statement changed in truth.
- 2026-12-04, owner, after the audit of p: the word "even" removed from part (c) of p-gap-measure and from step 1 of p-pointwise (the audit's unresolved item 3): the referee-accepted text states evenness only for the escape density.
