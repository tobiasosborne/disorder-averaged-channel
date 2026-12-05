# Audit of prefix r (REPORT22, REVIEW22)

Sources read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF.md`, `NODE_BRIEF3.md`, `dictionary-body.tex` (reserved symbols), `nodes/macros.tex`, `theory/large_t/REPORT22.md` (440 lines), `REVIEW22.md` (213 lines), the nine node files `nodes/r-*.tex`, the nine review records `reviews/r-*.md`, `consolidation/rename/r.md`, `consolidation/dagrows/r.md`, the NODEMAP rows, `consolidation/audit/y.md` (format), and the statements and the cited steps of `b-inputs`, `b-upper`, `y-upper`, `b-shell`, `b-walk`, `y-abel-lower`, `y-certified`, `y-quadrature`, `y-comparison`, `y-conjecture`, `a-width`, `h-spatial`.

Method: every formula of every statement and proof step was compared with the report and with the referee's section 7 statements; the arithmetic that the referee quotes was recomputed where it fixes a constant (the checks are listed under the points below); the dependency lists were compared by script (head of `\nodehead`, `\nref` inside `statement` and `proof`, dagrows cell); the line numbers of every review record were compared with `REVIEW22.md`. After the corrections `nodes/test.sh r` prints `COMPILED` (35 pages), no overfull box wider than 5 pt, no missing character (the "2 undefined" hits are the LuaLaTeX font-shape warnings for `Commissioner-var` and `CutiveMono`, as for prefix `y`). `tools/dag.py assemble` wrote `dag.md` (255 rows); `tools/dag.py check` reports 21 errors, all on prefixes `q` and `qc` (nodes or reviews not yet written), none on `r`.

Summary of the result: no leak of what is open (the annealed joining estimate, REPORT19 (17), hypothesis (11), a single plateau rate, a strict gap: all stay hypotheses or conjectures; no node asserts r_- = r_+, r_+ = r^A_0 or r_+ < r^A_0). Three corrections of severity A/B in the statements (the seam lower bound said two things; the intermediate form of (1) stood in the accepted statement of `r-upper`; the author's odds on (11) were listed as a conjecture with "some" for "any"). Two unsupported justifications removed from `r-variational`. The rest are wording, reference and notation corrections.

## r-switch: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (1); ranges ℓ ≥ 10^7, 1 ≤ j ≤ ℓ/1024, 1 ≤ N ≤ ℓ²; K = e^{−4ℓ(j+1)}, u = K⁴; 100ℓ²e^{16(j+1)}, ℓ^{14}e^{−2ℓ(j+1)}; enlargement F + z1 ⊂ F⁺ for |z| ≤ 3u | 213-216; ref. 153-157 | identical up to F → 𝓕, t → s̃ | none | faithful |
| step 1.1 (S_N = N(1+2M√Nℓ²), tail √2e^{−Nℓ²/4}) | 220; ref. 14 | identical | none | faithful |
| step 1.2, sub-steps 2.1, 2.2 (the interlacing and spectral averaging argument) | 222; ref. 16 | the report cites "the remark of s-cesaro"; the referee writes the finite-matrix argument out (N_I − 1 ≤ N_I^{(i)}, integrate v_i first, (N−1)M|I|, N(N−1)(M|I|)² ≤ (MN|I|)², mesh 4ℓ/K+3, 4M² < 1). The node writes it out in full, as the referee does, and does not rest on the remark as a statement; s-cesaro stays in the head because the step cites the origin of the estimate | none | faithful (point 4 satisfied) |
| step 1.3 | 224-228; ref. 18 | identical (|f| ≤ u^{−1}; u^{−(s−t)} = e^{16(j+1)(1−1/ℓ)}; 2/K inside a pole interval; M√N N[2ℓ²K^s + 2u(2/K)^s]). Recomputed: s − t = ℓ^{−1} − ℓ^{−2}, log(1/u) = 16ℓ(j+1) | none | faithful |
| step 1.4 | 230; ref. 18-23 | identical (|b|/(4u), 3Nu(ℓ+3u) < log 2, 2·2·2^s4^t ≤ 32, factor 100ℓ²). The parenthesis attributed "2/K ≤ K/(4u) because u = K⁴" to REVIEW22; the referee does not give the reason. Recomputed: with u = K⁴ it is 8K² ≤ 1 | C | corrected (attribution removed, reason stated) |
| step 1.5 | 232; ref. 25-30 | the report's expression for the gap event, N(1+2M√Nℓ²)[10(ℓ+1)N²K+2Ne^{−ℓ²/2}], was omitted; the node gave only the referee's four-term bound | B | corrected (the report's expression added; the four terms 40ℓ^{10}e^{−4D_*} + 4ℓ^7e^{−ℓ²/2} + 3ℓ^5e^{−ℓ²/4} + 4ℓ^5e^{−3D_*} are the referee's, unchanged) |
| remark Reading | rename table | the letter u = K⁴ is not the dimensionless time u = σt of the dictionary's Abel average (dictionary line 136) | C | corrected (sentence added) |
| remarks Scope, Check | 232, 425 | consistent with REPORT22 §9, §8 item 1 | none | faithful |
| dependencies | n/a | `s-cesaro` only; head, row and the `\nref` in proof agree | none | faithful |

## r-upper: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| constants C = 4ℓ², s = 1 − ℓ^{−2}, θ, Υ_* (= H_*), C_+; box inputs ℓ⁶b_*^m (|E| ≤ 2, ℓ ≥ 10^7; all E for 1024 ≤ ℓ < 10^7) and ℓ^{−25}b_*^{k_1} (|E| > 2, k_1 = ⌊ℓ/(100ς)⌋) | 236-240; ref. 159-163 | identical | none | faithful |
| statement (c): first inequality `[2+8Mh^sΥ_*e^θ(4h+√(2θd))]e^{−θd}` stated in the accepted statement and for the lattice | 238; ref. 161 (only C_+(1+√d)e^{−θd}) | the intermediate form is the transcriber's reading of step 7 ("the energy interval has length 2(4h+√(2θd)), the density at most M"); it is stronger than the accepted statement and is stated for the lattice too | B | corrected: statement (c) now says only C_+(1+√d)e^{−θd}; the intermediate form is in step 1.7 and said to be the transcriber's (remark Reading); the lattice passage added in the step |
| statement (c) "θ > 0" | 300; ref. 64 | θ > 0 is proved in steps 7, 8, not assumed | C | corrected (said in the statement) |
| step 1.1 (events (2), F⁺ with 1024, 512(m+1), 6u, √512 + 3u < 32) | 242-248; ref. 34 | identical | none | faithful |
| step 1.2 sub-steps 2.1, 2.2; display (3) = report (5) | 250-261; ref. 36 | identical (C_t = 2ℓ, 2C_t(4C_th^t)^{m+1}, N e^{−ℓ/16}/12, 2^{(m+1)/2}e^{−128(m+1)}, 2e/M < 14, 16 + log 14 < 20, 100ℓ²·2C_t·N ≤ ℓ^{10}, the three exponents below −ℓ/100). The remark "c_t ≤ 1 + 2Mℓ ≤ 2ℓ" is the transcriber's evaluation of the constant of b-inputs (a) at 1 − s̃ = 1/ℓ; recomputed (M < .4) | none | faithful |
| step 1.3, 2.1: ‖D^{−1}‖ | 263; ref. 38 | the letter D is the diagonal of the sea here and ℓ + log(4ℓ) in step 4 | C | corrected (D_sea; noted in Reading) |
| step 1.3, 2.1-2.3 (e_0 = 2e^{ℓ/8}h²16384^{m+2}, 40(2+|v_{i+1} − E|), (4e_i+4e_i²), 1440^{m+1}, log 2 + 10(m+2) + 8(m+1) < 3ℓ/8, 32√(m+1) < ℓ/2) | 263-266; ref. 38-43 | identical. Recomputed: log 16384 = 9.70 < 10, log 1440 = 7.27 < 8, 40·36 = 1440 | none | faithful |
| step 1.3, 2.4 (cost of the triangular rescaling), reference "y-upper step ⟨2⟩2" | 267 ("REPORT19 §3 step 4") | the sub-step ⟨2⟩2 is inside step ⟨1⟩4 of y-upper | C | corrected ("step ⟨1⟩4, sub-step ⟨2⟩2") |
| step 1.4 (D, g, (4), ℓ⁶) | 269; ref. 50 | identical | none | faithful |
| step 1.5 (three exceptional bounds, e^{−ℓ/30}, Neumann, 8192, 40(ℓ+1), (k+2)ς ≤ .011ℓ) | 271-277; ref. 52-58 | identical | none | faithful |
| step 1.6 ((3/4)^{⌊(k−1)/2⌋}, (1+32/g²)^k, e^{6ς−k/8}, k ≥ 350ς, .95, .143) | 279-286; ref. 60 | identical (display (5)) | none | faithful |
| step 1.7 (multipliers ℓ^{−10}, ℓ^{−21}, 2C(2m+3)²e^{θ(m+1)}, 4h^se^θ, 2e^{−θd}, cutoff, lattice passage 8√h < 1) | 288-294; ref. 62 | identical; the referee's 1152 recomputed: (12ℓ)²·2C·ℓ^{−20}·ℓ⁶ = 144·8·ℓ^{4+6−20} = 1152ℓ^{−10} (centre); 144·8·ℓ⁴·ℓ^{−25} = 1152ℓ^{−21} (outer) | none | faithful |
| step 1.8 (extension to ℓ = 1024: .041, .020, 4 + 2C(1+ℓ²)e^{(5ς+1)/1024} < ℓ⁶, θ > 0) | 296-300; ref. 64 | identical | none | faithful |
| earlier proofs at other parameters (b-upper steps 5, 6, 7, (b), step 11; y-upper step 2; b-inputs (a)-(c)) | ref. 163 ("at the explicitly checked sizes") | the Reading remark said so, but the steps did not. A sentence added at the head of the proof: the cited steps are those of the proofs of those nodes at the present parameters, with the length-dependent inequalities checked in the citing step; the statements are not claimed to cover them. Compare `y-upper` and `y-abel-lower` (same Reading) | B | corrected |
| letters u (= K⁴), u' (a site), K (three uses), e_i | rename table | u = K⁴ is not the dictionary's time; K, e_i as in the report | C | corrected (Reading) |
| dependencies | n/a | r-switch, b-inputs, b-upper, y-upper cited in the proof; head, row agree | none | faithful |

## r-floor: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| constants p, W, a = v_*, k_0, Δ, ζ, g_*, l_0, t_*, l_1, b_1, c_- and (6) | 306-321; ref. 165-173 | identical up to a = v_* → α_0 = φ_*, k_0 → R_0, t_* → β_*, x → ς (substituted back symbol by symbol); the note g_* = 32ζe^{4W}/h checked (ζe^{4W}/h = e^{−6W+ℓ}) | none | faithful |
| letters α_0, R_0, β_*, φ_* | y.md, y-abel-lower | same objects as in `y-abel-lower`; g_* kept for the report's g because g is the gap in `r-gap`. No reserved symbol is used; α is the edge weight of h-spatial in `r-variational` only (different node) | none | faithful |
| step 1.1 (strip size 4R_0d + 8R_0² + 4R_0 recomputed from Σ_{k=1}^{2R_0}(2d+4k); reconnection error (2/α_0)e^{10W−81pℓ}; t_*; l_1² per deletion) | 317; ref. 68 | identical. "l_1^{4d+8R_0}" is the transcriber's product of the 2d + 4R_0 deletions; consistent with the bracket l_1⁴ per d and l_1^{8R_0} in c_- | C | left (marked in Reading) |
| steps 2.1-2.5 (χ_k, 2ζ, 2ℓ^{−8}, 96h²ℓ², 5ℓ^{−16}, q = e^ℓℓ^{−4}, 3ℓ^{−4} + 98h²ℓ^8, 128h²ℓ⁴(1+4ℓ^{−6})/(1−4ℓ^{−6})³, 2nj^{−1}e^{2W}/√h, g_*(n/j)², π n√g_*, h^ne^W, h|u_n|, 1 − 1/ℓ, b_1) | 317; ref. 70-77 | identical | none | faithful |
| step 2 (conclusion): "chart Jacobian ... bounds of y-abel-lower step ⟨1⟩2" | 317 ("(6) of REPORT19") | REPORT19 (6) is `y-abel-lower` (2) (rename y.md: (5)-(8) → (1)-(4)) | C | corrected |
| step 1.3 (ζ², Cauchy-Schwarz against ζe^{−ζσt}; strong resolvent convergence) | 322; ref. 77 | identical; the displayed ζ²E|G|² is `y-abel-lower` (3) | none | faithful (noted in Reading) |
| step 1.4 (647ℓ^{−3/2}, 4t_*/a, 5ℓ^{−16}, 8ℓ^{−2}, 2π√g_*, 1/ℓ, 8.5ς/ℓ, 1.01/ℓ, 3.5ς, 12ς/ℓ; .45, .304, .37, .016) | 324-329; ref. 79 | identical. Recomputed: 8.5 + 3.5 = 12; 2π√32 = 35.5 ≤ 36 and W ≥ ℓ gives 36e^{−5ℓ/2}; 4t_*/α_0 = 4ℓ²ζ + 64h²ℓ⁴ | none | faithful |
| letter u in ∫log(1+g_*/u²) | n/a | collides in name with the time u = σt of the units line | C | corrected (Reading) |
| earlier proofs at ℓ ≥ 128 | ref. 68, 75, 174 | said in the proof head and in the Reading remark, as in y-abel-lower | none | faithful (point 8) |
| dependencies | n/a | b-shell (b), (c), b-walk, y-abel-lower exist as cited; head, row agree | none | faithful |

## r-enclosure: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| ranges (i) ℓ ≥ 1024, (ii) 128 ≤ ℓ < 1024, (iii) log(237/20) ≤ ℓ < 128 with the pairs (E', B): E_22 = 20ς/(m+2) + 12ς/ℓ, B = C_+/c_-; E' = 1 + log(q_*/b_*), q_* = 8eℓh, θ' = −log q_*, C'_+ = 2 + 2M(4h+√(2θ'))/(1−q_*), B = C'_+/c_-; E' = 2 log K_ζ, B = c_ζ^{−1}, q_v, K_v, c_v | 331-340; ref. 181-191 | identical | none | faithful |
| d_0 = ⌈max{1, 2log⁺(2B)/(ε−E'), 4/(ε−E')²}⌉ (2) | 333; ref. 183 | identical; proof: 1 + √d ≤ 2e^{√d}, log⁺(2B) ≤ γd/2, √d ≤ γd/2 | none | faithful |
| single width η = ζ/2, ζ = e^{−10W}, W = ℓ√ℓ (= exp(−10ℓ^{3/2})) | 309, 331 | identical at all three ranges | none | faithful |
| enclosure (3): −log b_* − 20ς/(m+2) ≤ r_- ≤ r_+ ≤ r^A_0 ≤ −log b_* + 12ς/ℓ, ℓ ≥ 1024, m = ⌊ℓ/1024⌋ | 189-190; ref. 174-179 | identical; the ordering from a-width (a), (d), the rate from a-abel-rate (d) | none | faithful |
| simple tolerance ε > 20492ς/ℓ, **recomputed on the three ranges** | 335, 340; ref. 83, 191 | (i) m + 2 > ℓ/1024 gives 20/(m+2) < 20480/ℓ, so E_22 < 20492ς/ℓ. (ii) E' < 1 + log 14 = 3.64, while 20492ς/ℓ > 20492·log(1024)/1024 = 138.7 for 128 ≤ ℓ < 1024 (ς/ℓ decreasing after e). (iii) K_ζ ≤ q_ζ + 1 ≤ 4/h so E' < 2ℓ + 4 ≤ 260, and the minimum of ς/ℓ on [log(237/20), 128] is at 128 (ς/ℓ increases up to e, then decreases; the values at log(237/20) are .365 and at 128 .0379): 20492·log(128)/128 = 776.8 > 260. The node asserts the simple tolerance on exactly the ranges where the referee asserts it ("on all three ranges"), with the same arguments | none | faithful |
| statement named `y-comparison` (1) for the definition of the comparison | n/a | the comparison at tolerance ε is in the dictionary; `\nref{y-comparison}` in the statement made y-comparison a dependency that the head does not list | C | corrected (reference removed from the statement; it stays in remarks) |
| step 1.2, sub-step 2.1: intermediate `[2+2MK/(1−q_*)]q_*^d` | 337-338 | the report gives only C'_+; the intermediate form was the transcriber's | C | corrected (replaced by the report's C'_+ with its definition) |
| remark Scope: property (∗) | y-comparison | named without a definition | C | corrected (named as the property (∗) of `y-comparison`) |
| provenance "lines 176-191" | ref. 174-191 | the enclosure begins at line 174 | C | corrected |
| remark Open: the referee's closing paragraph | ref. 213 | quoted verbatim; identifications of REPORT19 (17) = `y-quadrature` (4), (11) = `r-gap` (1) correct (rename y.md) | none | faithful |
| dependencies | n/a | r-upper, r-floor, b-inputs, y-certified, a-abel-rate, a-width cited in statement/proof; head, row agree | none | faithful |

## r-seam: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| lower bound for the detached plateaux | report 193, 348; ref. 89, 193 ("at least (n+1)^{−12}") | the statement wrote "7⁴(n+1)^{−12} ≥ (n+1)^{−12}" (two bounds); the accepted statement 3 and the report say (n+1)^{−12}; the referee obtains 7⁴(n+1)^{−12} (corner amplitudes ≥ 7/(n+1)³) as the ground-state term and says it "gives the specified lower bound". Recomputed: (7/(n+1)³)⁴ = 7⁴(n+1)^{−12}; 7⁴ = 2401 | A | corrected: the statement says (n+1)^{−12} only; the proof (step 2.3) shows 7⁴(n+1)^{−12} ≥ (n+1)^{−12}; the remark Reading says which is accepted |
| the 1/121 | ref. 95 | the proof gives N²z² = N²(4/15)^{2n−2}/121 (z = (4/15)^{n−1}/11); the report's and the accepted bound (2n²+n)²(4/15)^{2n−2} omits 1/121 ≤ 1; the statement has the accepted one only | none | faithful (explained in the remark) |
| joined bound for every seam vector, N = 2n² + n, n ≥ 2, every h > 0 | 193, 344; ref. 87-95 | identical; recomputed: (15h)^{−1}Σ_{k≥n−1}(4/15)^k = (11h)^{−1}(4/15)^{n−1}; the gap 4h sin(3π/[2(n+1)])sin(π/[2(n+1)]) ≥ 12h/(n+1)² for n ≥ 2 (sin z ≥ 2z/π on [0, π/2], 3π/(2(n+1)) ≤ π/2); the perturbation 2δ/(g−δ) < (2/1100)(n+1)^{−4} < (n+1)^{−3} | none | faithful |
| entries within h/[100(n+1)⁶] of 0 (left) and 32h (right); positive Gaussian probability | 346; ref. 87 | identical (strict inequalities) | none | faithful |
| sources and landings (bottom corners; the whole far column) | 346 | identical | none | faithful |
| the check 2δ/(g−δ) < (2/1100)(n+1)^{−4} | not in the report | transcriber's arithmetic in step 2.2 | C | left (marked in Reading) |
| review record: "summary table (line 9), item 2" | ref. 8 | item 2 of the table is line 8 | C | corrected; a sentence added that the statement asserts only (n+1)^{−12} |
| dependencies | n/a | none (dictionary) | none | faithful |

## r-joining: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| p_n = exp{−n[2 + ½ sin(log log(n+e))]}, decreasing, e^{−5n/2} ≤ p_n ≤ e^{−3n/2}, derivative L' ≥ 3/2 − 1/2 = 1 | 358; ref. 97, 195 | identical. Recomputed: |zg'| ≤ z/[2(z+e)log(z+e)] ≤ 1/2 | none | faithful |
| joining inequality p_{i+j} ≥ p_ip_j exp[−2√n − n log 2/log n], n = i+j ≥ 4 | 358; ref. 97, 195 | identical. Recomputed: ∫_k^n|g'| ≤ ½log(log n/log k) ≤ log(n/k)/log n for k ≥ √n; Σ(k/n)log(n/k) ≤ log 2 | none | faithful |
| "finite adjustment below 4" | ref. 97, 195 ("with arbitrary finite adjustments for n = 2, 3") | the node reads it as: for the three pairs i + j ≤ 3 the inequality holds with some finite constant in place of the cost (true, since p_1, p_2, p_3 are positive and finite). The reading is marked in the remark Reading (1), is weaker than any alternative reading and changes neither the sequence nor (1) | none | faithful (point 6: the reading is marked and harmless) |
| envelopes 3/2 and 5/2 (rounding exp(exp(2πj ± π/2)) − e) | 358; ref. 97 | identical | none | faithful |
| (b): hypothesis "if there exists a finite C(h) ≥ 0 with Q_{i+j}(∞) ≥ (2+i+j)^{−C(h)}Q_iQ_j for all i, j ≥ 1", 0 < h ≤ 20/237; then r_- = r_+ and r_+ ≤ −log Q_k/k + 6C(h)/√k for every k ≥ 1 | 360; ref. 99, 195 | identical; stated as an unproved hypothesis ("not proved here, not proved in the report, not proved by the referee"); the remark Not proved quotes the closing paragraph | none | faithful (point 1) |
| proof steps 1.4-1.8 (D = 2C(h), 3D/√k, 6D√d, Σ_{b≥1}2^{−b/2} < 3; subsequence along liminf) | ref. 99 | identical to the referee's sequence argument; the node writes it out in full instead of resting on `b-criteria` (c). Recomputed: Σ2^{−b/2} = 2.414 < 3; the join sum ≤ D√(2k)·2^{a_max/2}/(1−2^{−1/2}) = 4.83D√d' ≤ 6D√d' | none | faithful |
| Observation remark (REPORT16 §3 steps 1-3, §4 steps 2-4; plaquette Schur term h³/|(v_1−E)(v_2−E)−h²|; `u-transfer`, `u-rate`) | 362; ref. 101, 195 | identical; the plaquette is called an algebra check | none | faithful |
| dependencies | n/a | y-certified (a), (c), (d3), b-criteria (c) (argument reproduced in the steps); head, row agree | none | faithful |

## r-variational: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (8); (3), (4) = (9), (10); 0 < h ≤ 20/237; box B_{d²}; N = (2d²+1)²; ordered limits (spatial limits at fixed width, then the infimum over widths) | 366-386; ref. 105-127, 197-205 | identical up to U, V → 𝒰, 𝒱, p_ω, a_ω → 𝔭, 𝔞, H → ℋ. The node asserts only identities (no inequality between r_+ and r^A_0 other than g ≥ 0 elsewhere); the Scope remark says that they do not decide r_- = r_+ or r^A_0 = r_+ | none | faithful (points 1, 7) |
| step 2.1 (W_0, s_0, c, h_0, α, Γ_h, θ_0, S_0, C_h) | 391-398; ref. 110-112 | identical; the explanatory parenthesis "(the half-plane is covered by exhaustion with finite subsets)" is not in the report or the referee (REVIEW22: "This holds for the half-plane projection uniformly in L ≥ d"; `h-spatial` (b) is for any site projection) | B | corrected (replaced by the referee's sentence) |
| step 2.2, 2.3: f, b_0 (= b), w, β, floors, d_1 | 400; ref. 112-120 | identical (the threshold ⌈max{1, 2b/β, √(2log⁺(2w/f)/β)}⌉ named d_1 by the transcriber; rename table row added) | none | faithful |
| step 1.5 (e): "A.s. the box spectrum is simple" | ref. 105 ("by summing b_j² over landings and marks") | the simplicity of the spectrum is not in the report or the referee and is not needed | B | corrected (removed; the referee's justification quoted) |
| step 1.3 (Gibbs identity, three partition functions), step 1.4 (ordered limits) | 402; ref. 122-127 | identical | none | faithful |
| rename table, section Displays | n/a | the numbering of the node's displays was wrong ((2) is the constants, (3) = (9), (4) = (10)) | C | corrected in `rename/r.md`; same for `r-enclosure` ((1) ratio, (2) = (7), (3) = (1)) and `r-upper` ((4), (5)) |
| dependencies | n/a | h-spatial, h-certificate, y-certified, y-quadrature, a-abel-rate, a-width cited; head, row agree | none | faithful |

## r-gap: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a): hypothesis stated as a hypothesis ("suppose there are constants a, k > 0 and d_*") with probability 1 − e^{−kd}, gaps ≤ e^{−ad}, Σ‖B_i+B_j‖² + Σ‖B_i‖² ≤ e^{−2ad}p_ω, conclusion min(2a, k) | 404-409; ref. 207-211 | identical (partition of the distinct eigenvalues, as the referee; the report says "projected spectral vectors"; marked in Reading (1)) | none | faithful (point 1) |
| (b1) g > 0, every fixed η > 0, 0 < b < g: limsup d^{−1}log ν_d{𝒱 ≤ b} ≤ −(g−b); (b2) converse, limsup ≤ −k at every η of a sequence η_i ↓ 0, g ≥ min(b, k) | 415-419; ref. 211 | identical, including quantifiers | none | faithful (point 7) |
| steps 2.1-2.3 (|e^{iz}−1| ≤ |z|, 2N e^{−2ad}(1+u²), second moment 1/(2η²), E_{ν_d}e^{−d𝒱} ≤ 2N(1+1/(2η²))e^{−2ad} + Ne^{−kd}) | 411-412; ref. 129 | identical. Recomputed: ∫u²2ηe^{−2ηu}du = 1/(2η²) | none | faithful |
| steps 1.3, 1.4 (b1, b2) | 421; ref. 136 | identical (e^{−bd}ν{𝒱 ≤ b} ≤ E ≤ Nν{𝒱 ≤ b} + e^{−bd}) | none | faithful |
| remarks Not proved, Scope, Reading, Check | 409, 413, 426; ref. 213 | the odds are not in this node; the check is called a kernel check only | none | faithful |
| dependencies | n/a | r-variational, a-width ((a), (d)); head, row agree | none | faithful |

## r-conjecture: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| items (a), (b): rate exists r_- = r_+ (65%), r_- = r_+ = r^A_0 (55%), 0 < h ≤ e^{−6}; subjective | 437-438; ref. 213 | identical; no proof environment; the odds are the author's subjective estimates | none | faithful (point 9) |
| item (c): "(11) holds at some specified h ... under 10%", listed among the author's conjectures | 438 ("I assign under 10% subjective odds to (11) at any specified h") | two defects: "some" for "any" (the odds are for each specified h), and the list read as if the author conjectured (11). The author does not; (11) would imply the negation of (b), not "be" it | B | corrected: (c) removed from the list; a sentence after the list says the author does not conjecture (11), assigns under 10% at any specified h, and that (11) would imply (by `r-gap` (a)) a positive gap |
| the sentence "r^A_0 − r_+ and the existence of the rate are conditional on the two hypotheses" | 194-195 | imprecise: existence follows from the first hypothesis, a positive lower bound for the gap from the second | C | corrected |
| dependencies | n/a | `a-width` cited in the statement but not in the head | C | corrected (head, dagrows row; `dag.md` reassembled) |
| status, "labels the author's odds as subjective" | NODEMAP: conjecture | agrees | none | faithful |

## Decisions on the nine points

1. No leak. `r-joining` (b) states (2) as "Hypothesis (not proved ...): if there exists a finite C(h) ≥ 0 ...". `r-gap` (a) states (11) as a hypothesis ("suppose"), and (b1), (b2) are implications with their premises (g > 0; a limsup bound). `r-variational` asserts identities only (3), (4) and the Scope remark says they decide neither r_- = r_+ nor r^A_0 = r_+. A search of all nine nodes finds r_- = r_+ and r_- = r_+ = r^A_0 only as hypotheses/conclusions of implications (`r-joining`) or as the author's conjecture (`r-conjecture`); r_+ = r^A_0 and r_+ < r^A_0 are asserted nowhere. `r-enclosure`, `r-variational`, `r-gap`, `r-joining`, `r-conjecture` carry the referee's closing paragraph quoted verbatim. Corrected only the wording of `r-conjecture`.
2. `r-enclosure`: all three ranges, pairs, d_0 and width checked as above; the sufficient tolerance ε > 20492ς/ℓ is asserted on exactly the ranges and with the arguments of the referee; 20ς/(m+2) + 12ς/ℓ < 20492ς/ℓ follows from m + 2 > ℓ/1024; the lower ranges rest on E' < 3.64 versus 138.7 and E' < 260 versus 776.8. No severity A. The dependency on `y-comparison` in the statement was a definition available in the dictionary and was removed.
3. `r-upper`, `r-floor`: every constant of statement 2 compared symbol by symbol after substituting back a → α_0 = φ_*, k_0 → R_0, t_* → β_*, v_* → φ_*, x → ς, H_* → Υ_*; identical. The new letters do not collide with a reserved symbol; α_0, R_0, β_*, φ_*, Υ_* have the same meaning as in `y-upper`, `y-abel-lower`. One B correction in `r-upper` (statement (c)).
4. `r-switch`: constants, ranges and the enlargement checked; the interlacing and spectral averaging argument is written out in sub-steps 2.1, 2.2 as far as the referee does; the report's gap-event expression was added (B); the letter u is explained as not the dictionary's.
5. `r-seam`: the statement now says one thing, the accepted (n+1)^{−12}; 7⁴ is in the proof and the remark; the 1/121 is explained in the remark; entry deviations, 32h, the joined bound, n ≥ 2, every h > 0, every seam vector and positive probability are as in the accepted statement 3. One A correction.
6. `r-joining`: sequence, bounds, joining inequality, envelopes, the hypothesis form and the 6C(h)/√k implication are faithful; the reading of "finite adjustment below 4" is marked in Reading (1) and harmless; the Observation remark cites `u-transfer`, `u-rate` as the referee asks.
7. `r-variational`, `r-gap`: identities with ordered limits, range 0 < h ≤ 20/237, box B_{d²}; the hypothesis (11) with 1 − e^{−kd}, e^{−ad}, e^{−2ad}p_ω, min(2a, k); the two marked-probability implications with their quantifiers (limsup, every fixed η, 0 < b < g; the converse with η_i ↓ 0 and min(b, k)). Two unsupported justifications removed from `r-variational` (B).
8. Earlier proofs at other parameters: `r-upper` now says in the proof (not only in the remark) that the cited steps are those of the proofs of `b-upper`, `y-upper`, `b-inputs` at the present parameters; `r-floor` says so in its proof head and in Reading; both match `y-upper` and `y-abel-lower`.
9. Dependencies: head, row and `\nref` in statement and proof agree for all nine nodes (script). `r-conjecture` (status conjecture) has no proof environment, labels the odds as the author's subjective estimates, and now also lists `a-width`.

## Unresolved

1. `r-switch` keeps `s-cesaro` in the head although the finite-matrix argument is written out in sub-steps 2.1, 2.2 (the referee names the remark of `s-cesaro` as the earlier input). Left; if the owner prefers, the dependency can be dropped (the node would then depend on nothing but the dictionary).
2. `r-joining` keeps `b-criteria` in the head although the argument of its part (c) is written out in steps 1.4-1.8 (the referee lists "the sequence proof of `b-criteria` (c)" among the inputs). Left, as in point 1.
3. `r-upper`, `r-floor`: no referee has read the proofs of `b-upper`, `y-upper`, `b-inputs`, `b-shell`, `b-walk`, `y-abel-lower` at the present parameters other than REVIEW22 itself ("at the explicitly checked sizes"); the review records say so. Not a transcription question.
4. `r-variational` (2): the report's W_0 has the factor √(2Γ_hc) times √(8L+4)-type terms absorbed into (2 + √(32/θ_0)); the referee accepts the constant and the node copies it. Not recomputed.
5. The letter K has three uses in `r-upper` (K = e^{−4ℓ(m+1)}, K_{ij}, K_d) and e_i two uses across `r-upper` and `r-variational`; both are the report's and are said in Reading. Left.

## Counts

Displays and formulas compared: about 215 (statements: r-switch 3, r-upper 14, r-floor 13, r-enclosure 14, r-seam 8, r-joining 10, r-variational 22, r-gap 8, r-conjecture 4; proof steps and remarks: about 120).

Corrections by severity: A 1 (`r-seam`, two lower bounds in the statement). B 6 (`r-upper` statement (c) intermediate form; `r-upper` proof head on the proofs used at other parameters; `r-switch` gap-event expression omitted; `r-variational` exhaustion sentence; `r-variational` simple-spectrum sentence; `r-conjecture` item (c)). C 15 (attribution in `r-switch` step 1.4; letters u, K, D, e_i in `r-switch`, `r-upper`, `r-floor`; "θ > 0" in `r-upper`; reference "y-upper step ⟨2⟩2"; reference to `y-abel-lower` (2) in `r-floor`; `y-comparison` reference and intermediate form in `r-enclosure`; (∗) in `r-enclosure`; provenance lines of `r-enclosure`; line number in `reviews/r-seam.md`; display numbers in `rename/r.md` for three nodes; `d_1` row in `rename/r.md`; `a-width` in the head of `r-conjecture`; the sentence on the hypotheses in `r-conjecture`).

## Command output

    nodes/test.sh r
    COMPILED: paper/build-test/test-r.pdf (35 pages)
    --- undefined references/commands:
    2                     (font-shape warnings: Commissioner-var, CutiveMono)
    --- overfull hboxes wider than 5pt:
    --- missing characters:

    tools/dag.py assemble
    dag.md written: 255 rows   (no dagrow for the q and qc rows)

    tools/dag.py check
    255 nodes: 200 accepted, 9 checked, 1 draft, 14 conjecture, 6 open, 11 numerics, 14 input
    check: FAILED (21 errors)   (all on q-* and qc-*: missing node or review files, and dependency lists of q-abel, q-stationary, qc-row; none on r-*)
