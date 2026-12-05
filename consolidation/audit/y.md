# Audit of prefix y (REPORT19, REVIEW19)

Sources read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF.md`, `NODE_BRIEF3.md`, `dictionary-body.tex`, `theory/large_t/REPORT19.md` (339 lines), `REVIEW19.md` (164 lines), the six a-nodes (`a-slab`, `a-abel-rate`, `a-width`, `a-bracket`, `a-obstruction` heads, `a-conjecture`), the eight node files `nodes/y-*.tex`, the eight review records `reviews/y-*.md`, `consolidation/rename/y.md`, `consolidation/dagrows/y.md`, the NODEMAP rows, and the statements and relevant proof steps of every cited node (`b-inputs`, `b-upper`, `b-shell`, `b-walk`, `h-certificate`, `h-spatial`, `h-floor`, `h-time`, `s-energy`, `a-slab`, `a-abel-rate`, `a-width`). The examples `consolidation/audit/a.md` and `p.md` were read for the format.

Method: every formula of every statement and of every proof step was compared with the report and with the referee; the arithmetic that the nodes or the referee quote was recomputed (the checks are listed under the points below); dependency lists were compared by script (head of `\nodehead`, `\nref` inside `statement` and `proof`, dagrows cell): they agree for all eight nodes. After the corrections `nodes/test.sh y` prints `COMPILED` (30 pages), no overfull box wider than 5 pt, no missing character (the "2 undefined" hits are the LuaLaTeX font-shape warnings for `Commissioner-var` and `CutiveMono`, not commands). `tools/dag.py assemble` wrote `dag.md` (197 rows). `tools/dag.py check` reports 6 errors, all on prefix `o` (rows without node files), none on `y`.

Summary of the result: no severity A or B discrepancy. Six wording, reference or notation corrections (severity C). The main risk (a leak of the all-tolerance comparison (*) or of the lower-tail estimate (17) into an accepted node) was searched sentence by sentence and does not occur.

## y-upper: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1) constants m, s, C, θ, Υ_*; statement (2) = report (4); (3) = report (3) | lines 41-50, 55 | identical up to ς = log ℓ, Υ_* = H_*; the node states θ > 0 in the statement, the report proves it in step ⟨1⟩5 (line 81) and the referee at line 49 | none | faithful |
| step 1.1 | lines 53-57; ref. line 15 | identical: simple sea sequences, e^{ℓ/8}1024^n, N e^{−ℓ/16}, √1024 = 32; the referee's e^{−ℓ/16}(2/32)^n and N e^{−ℓ/16}/12 recomputed (Σ_n 4^{n−1}(1/4)^n = 1/12) | none | faithful |
| step 1.2, e_0 = 2e^{ℓ/8}h²8192^{m+2} | lines 59-63; ref. line 17-22 | identical; the referee's sum recomputed: h^k 2^{k−1}1024^{k−1}4^k = (8192h)^k/2048 | none | faithful |
| step 1.3 | lines 65; ref. lines 24-35 | identical, including the three costs and the three logarithms | none | faithful |
| step 1.4 (2.1 to 2.3) | lines 67-76; ref. lines 37-47 | identical: 40(ℓ+1), h^{3/2}, 100ℓ⁴e^{−3ℓ/2} < log 2, g_0 = 2𝒟e^{𝒟/ℓ²}, C(2Mh)^m(1+ℓ²)g_0^m(1+16/g_0²)^m, m(5ς/ℓ+4/ℓ²) < log 2, ℓ⁶, 4C(1+ℓ²)+4 ≤ ℓ⁶ | none | faithful |
| step 1.5 (2.1 to 2.4) | lines 78-82; ref. lines 49-53 | identical: [8(m+2)+4]²2Cℓ⁶h^{2s}b_*^m e^{θ(m+2)} ≤ ℓ^{−5}; (b_*e^θ)^{m+2} = e^{−20ς} = ℓ^{−20}; 1152ℓ^{10} ≤ ℓ^{15} (recomputed: 12²·2·4 = 1152); H_* = 4C(2m+3)²e^{θ(m+1)}; K = 4h+√(2θd); 2e^{−θd}; passage to the lattice with cutoff 4h+√L, 8√h < 1 (b-inputs (c) needs h < 1/64) | none | faithful |
| last line of step 1.5: 4h+√(2θd) ≤ (4h+√(2θ))(1+√d) and 2 ≤ 2(1+√d) | not in the report (line 49 states "≤ C_+(1+√d)e^{−θd}" without proof) | transcriber's one-line justification, flagged in the remark Reading. Recomputed: 4h ≤ 4h(1+√d) and √(2θd) ≤ √(2θ)(1+√d). It gives the second inequality of (2) with the report's C_+ and does not strengthen anything | C | left (marked) |
| citations | n/a | b-inputs (a), (b), (c) and b-upper step 5, (b), steps 6-7, step 11 exist as cited; b-upper (c) has the same volume induction with the factor 2 (H_* = 2 × local constant) | none | faithful |
| status, units, review record | NODEMAP: accepted; ref. lines 7, 13-53, 145, 149 | all quotations and line numbers agree | none | faithful |

## y-abel-lower: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) constants and c_− | lines 86-96 | identical up to a→α_0, k_0→R_0, v_*→φ_*, t_*→β_*, x→ς; c_− recomputed from the factors (strip l_0^{4R_0d+8R_0²+4R_0}, deletions l_1^{4d+8R_0}, segment e^{−W}(1−φ_*)^d b_1^{d+1}, squared Green h^{−2}e^{−2W}(1−φ_*)^{2d}e^{−2(d+1)(φ_*+π√g)}, times ζ²): equals (1) and the per-step bracket of (3) | none | faithful |
| (2) = (6), (3) = (7), (4) = (8) | lines 110-130 | identical | none | faithful |
| steps 1.1 to 1.5 | lines 99-127; ref. lines 57-67 | identical, including χ_k, 2ζ, 3ℓ^{−8}, 5ℓ^{−16}, q = e^ℓℓ^{−4}, hq = ℓ^{−4}, 4hq/α_0 = 4ℓ^{−2}, 3χ_0/(hq), 128h²α_0^{−2}(1+z)/(1−z)³ with z = 4ℓ^{−6}, g(n/j)², π√g, 16MR_0α_0 + 4β_*/α_0 + 9ς/ℓ + 2/ℓ + 5ℓ^{−16} + 6φ_* + 2φ_* + 2π√g, 1616ℓ^{−3/2}, 36e^{−5ℓ/2}; the referee's parentheses (lines 57-67) are quoted correctly | none | faithful |
| citations | n/a | b-shell (b), (c), b-walk (c) (the shifted diagonal conjugation is in the proof step 1.3 of b-walk, the part (c) is its statement), (d), steps 1.6 and 1.7 exist as cited; their statements are for p = ℓ^{1/8}, α = e^{−√ℓ}, Δ_* = ℓ − 4√ℓ, used here at other values: flagged in the remark Reading, as in a-bracket, and accepted by REVIEW19 line 3 | none | faithful |
| review record, "Accepted statement 1 ... dependencies" | ref. line 149 | the record gave in quotation marks "the proofs of b-shell and b-walk at the verified parameters", which is not a verbatim part of the referee's list ("b-inputs (a)-(c), the proofs of b-upper, b-shell and b-walk at the verified parameters") | C | corrected: the full list quoted and the relevant part marked |

## y-comparison: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| definition (1) of the comparison at tolerance ε; property (*) | summary line 5-8; line 12 | the report states (*) as one display for all ε; the node separates the single-tolerance property (1) from (*), says that (*) is not asserted, and asserts (1) only for ε > E(h). Marked Reading | none | faithful |
| (2), (3), (4) = (1), (9), (10); ℓ ≥ max{e^{10000}, (40024/ε)²} | lines 12-17, 132-140; ref. lines 67, 145-149 | identical. Recomputed: m+2 > ℓ/(1000ς) so 20ς/(m+2) < 20000ς²/ℓ; with ς ≤ ς² ≤ √ℓ (ς ≥ 10000: ς² ≤ e^{ς/2}) E(h) < 20012/√ℓ ≤ ε/2 for ℓ ≥ (40024/ε)²; 1+√d ≤ 2e^{√d}; d_0 makes log⁺(2C_+/c_−) ≤ γd/2 and √d ≤ γd/2 | none | faithful |
| (c) enclosure; proof of r_+ ≤ r^A_0 | lines 181; ref. lines 82, 149 ("the plateau ordering in item 2") | the report and referee obtain r_+ ≤ r_{A,0} from the all-time bound (12), which is in y-certified; the node takes it from a-width (d) (same inequality, accepted, range h ≤ exp[−exp(10000)] lies in h ≤ 20/237) to avoid a cycle y-comparison ↔ y-certified. Disclosed in the remark Reading; no claim beyond the referee's | C | left (marked) |
| remark "Comparison with a-bracket" | ref. line 139 | recomputed: m = ⌊ℓ/(1000ς)⌋ > m_12 = ⌊√ℓ/(100ς)⌋ because ℓ/(1000ς) − √ℓ/(100ς) = (√ℓ/(100ς))(√ℓ/10 − 1) > 1; hence θ(new) = −log b_* − 20ς/(m+2) is strictly larger than a-bracket's; 12ς/ℓ < 16/√ℓ. The node says "strictly larger decay exponent ... with its own h-dependent prefactor" as the referee does | none | faithful |
| head, provenance "§5 step ⟨1⟩4 (the first sentence)" | lines 181 | the enclosure is in the third and fourth sentences of §5 step ⟨1⟩4 (the first is a definition of r_{A,0}) | C | corrected |
| head, provenance "\S2 (lines 67)" | ref. line 67 | typing | C | corrected to "line 67" |
| dependencies | n/a | y-upper, y-abel-lower, a-abel-rate (d), a-width (a), (d) cited in the proof; head and row agree; y-certified, y-conjecture only in remarks | none | faithful |

## y-certified: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1) = (11) first part; q_υ, K_υ, c_υ | lines 153-156 | identical | none | faithful |
| constants s_0, c, α, Γ_h, θ_0, S_0, 𝒰; range h ≤ h_0 = 1/11.85 = 20/237 | lines 144-152 | identical; matches a-width (c) and h-certificate (b) last row (1/h_0 = 11.85, Λ = .5464, μ = 2.693851); h_0 = 20/237 is a reading, marked | none | faithful |
| (2) = (11), coarse comparison, υ and d_0 | lines 169-175; ref. line 76 | identical; recomputed: the radicand is positive iff ε+θ_0/2 > 2 arsinh(√(1+4h²)/(2h)) = 2 log K_0; υ = ½ × the width solving 2 log K_υ = ε+θ_0/2, so 2 log K_υ < ε+θ_0/2 | none | faithful |
| (3) = (12), D_d, right inequality for all h > 0 | lines 158-162; ref. lines 78, 145-157 | identical; D_d = 4((2d−1)^{2/3}+1)³ from h-floor (c) with |B_{d−1}| = (2d−1)² and P_{d−1}(∞) ≤ 4Q_d(∞) | none | faithful |
| step 3.2: the two window inequalities Q^A ≤ 2ηS Q̄ + D_dQ_d(∞)e^{−2ηS} and Q^A ≥ 2ηS e^{−2ηS}Q̄ | line 177 gives only "both sides of (12)" | transcriber's expansion, flagged in Reading. Recomputed: on [0,S] the weight lies in [e^{−2ηS}, 1] and 2η∫_0^S Q = 2ηS Q̄; tail ≤ D_dQ_d(∞)e^{−2ηS}. Both give exactly (3). Not stronger | C | left (marked) |
| (d1), (d2), thresholds | line 179; ref. line 80 | identical; recomputed: D_d ≤ 128d² (d = 1: 32; general ≤ 69d²), 2D_d ≤ e^{bd} for d ≥ 16/b² and d ≥ 2 log 256/b, 4bd ≤ e^{bd} for bd ≥ 4; the ε > b variant: log(4b) + √d ≤ (ε−b)d for d ≥ max{1, 4/(ε−b)², 2 log⁺(4b)/(ε−b)}; (d2): 2ηS = bd at η = b/(2c) | none | faithful |
| (d3) | lines 181; ref. line 82 | identical | none | faithful |
| (d4) equivalence | lines 18, 179, 181; ref. lines 8, 80, 82, 157 | stated at each fixed h in (0, h_0] as an equivalence of the three properties (i) (*), (ii) the ordinary-window property, (iii) r_− = r_+ = r^A_0; none of the three is asserted (checked sentence by sentence: the statement, the proof steps 7.1 to 7.3 and the Scope remark). The direction (iii) ⇒ (i) is labelled "no effective modulus" as in the report | none | faithful |
| proof step 2.4, "as in step ⟨1⟩4 of \texttt{y-abel-lower}" | line 169 ("as in (7)") | the Cauchy-Schwarz time-transform argument is the same; cited by \texttt, not \nref, so y-abel-lower is not in the head; it is a use of method, the argument is spelled out in the node. No cycle (y-abel-lower does not cite y-certified) | C | left |
| notation: c in (b) (Gaussian moment) and in (d), steps 1.5, 1.7 (time per step) | lines 146, 179, 185 | one symbol with two meanings in one node (rule 5); the report does the same (c and c′) | C | corrected: sentence added to the remark Reading |
| dependencies | n/a | y-comparison (definition of the comparison at tolerance ε, used in (b), (d1), (d4)), h-certificate, h-spatial (c), h-floor (c), a-abel-rate (d), a-width (a) cited; head and row agree | none | faithful |

## y-order: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (1) | lines 185-189; ref. lines 86, 159 | identical. "For every such c′" is read as 2ηc > 2 log K_{2η} (marked Reading); recomputed: e^{−2ηcd} ≤ Q^A_d(η)/2 iff log(2/c_{2η}) ≤ (2ηc − 2 log K_{2η})d (c_υ < 1 so the log is positive); then Q̄ ≥ Q^A/(4ηcd). The node's reading is exactly the referee's "for all sufficiently large c′" | none | faithful |
| (b), (2) | lines 190-193; ref. lines 86, 159 | identical; the sandwich inequalities along subsequences realising r_− and r_+ recomputed (limsup(y−x) ≥ a_− − r_− along a subsequence with x → r_−; ≤ a_+ − liminf x = a_+ − r_−; likewise for liminf) | none | faithful |
| (c) | lines 183; ref. lines 82, 159 | identical; also recomputed from (a): limsup(x_d − y_d) ≤ r_+ − a_− ≤ r_+ − r^A_0 = −β | none | faithful |
| remark "Comparison" | lines 183 | identical (g-joint range d ≤ 10^{−3} log ℓ, ξ > 0; t-rate, t-kernel); not used in the proof | none | faithful |
| dependencies | n/a | y-certified (1), (3), (b), (c), (d3); a-abel-rate (d); a-width (a); head and row agree | none | faithful |

## y-isolation: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| constants s′, U, K, δ, D, n, p_0, G_0; (1), (2) | lines 197-230; ref. lines 94-113, 161 | identical. Recomputed: with U = h[(4/.96)e^{b+1}]^{1/s′}, q(5+U+y) = e^{−(b+1)}(1+y/U)^{−s′}, ∫_0^∞(1+y/U)^{−s′d}dy = U/(s′d−1); 4MU/(s′d−1) ≤ 8MU for d ≥ 2; n ≥ L²/25 for L ≥ 3; p_0n/2 ≥ 8L ≥ 6L+5 when d² ≥ 400/p_0 | none | faithful |
| steps 1.1 to 1.3, 1.5 | lines 212-216, 231; ref. lines 94-107, 113 | identical | none | faithful |
| step 1.4, first sentence ("every grid interval of width 6δ contains at least two levels, so every level in [−K,K] has another level within 6δ < η") | line 214 ("at least p_0n/2 levels within 4δ < η") | transcriber's connection of the crowding event with the definition of I^L_d; consistent with the report (a level within δ of the grid point lies in [e−3δ, e+3δ], so the other level is within 4δ ≤ 6δ < η) | C | left |
| (d), last clause "for every b′ > 0, taking b = b′+k ... at most 2(1+8MU)f^{−1}e^{−(b′+1)d}" | line 231 ("finite exponential floor, as quantified in §7"); ref. line 113, 161 ("the isolated fraction there also has infinite inverse rate"; "item 5's box floor") | the inference "infinite inverse rate" is the referee's; the explicit constant is the transcriber's arithmetic from (2), Q_d(∞) ≥ fe^{−kd}, Q^{d²}_d(∞) ≥ Q_d(∞)/2 (recomputed, correct) | C | left, marked in the remark Scope (sentence added): "explicit bound ... transcriber's arithmetic" |
| review record, gap on "negligible endpoint amplitudes" | report line 231; ref. line 113 | the quoted phrase is the report's, not the referee's; attributed to "REVIEW19 lines 113" | C | corrected |
| remarks Hoped, Structure, Check, Scope | lines 231, 321, 323, 331 | the two-pole ratio Δ²/(Δ²+4η²) (inverse rate 2c for Δ = e^{−cd}), the §10 paragraphs: identical; flagged as spectral-kernel computations, not lattice evidence | none | faithful |
| dependencies | n/a | b-inputs (a), (b), s-energy (b), y-certified (a), (c), y-quadrature (b); head and row agree. The uses of y-certified and y-quadrature are uses of results (floor, box transfer), not comparisons | none | faithful |

## y-quadrature: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| Setting, (1) = (15), (2) = (16), (3) = (18) | lines 235-247, 273-283 | identical up to p, q, t, L_0, v_j′, c′, P_v renamed to 𝗉, 𝗊, ω, Λ_0, s_j, z_0, 𝒦_c (rename/y.md) | none | faithful |
| E_{ν_L} X = Q^L_d(∞)^{−1} E Σ_{y_1≥d} Σ_j b_j² X (explicit formula) | line 242 (positive joint probability measure weighted by b_j², normalized by the box plateau) | transcriber's formula (marked Reading (1)); recomputed: it is the measure described, and it gives Q^A/Q = E_ν D_j by step 1.1 | C | left (marked) |
| (4) = (17) | lines 247-251 | stated only as hypothesis (H_b); (H′_b) the expectation version; "it is not asserted here" | none | faithful |
| step 1.1 and 1.2 | lines 254-270; ref. lines 117-119 | identical, including the residue −i|𝗉/𝗊|²/(ηS), clockwise indentation −iπ, the identity ∫𝒦_η log[(ω−z_0)²+w²] = log[(e_j−z_0)²+(w+η)²], (2η)², B_j with its two sums, "at most N pole indices" | none | faithful |
| step 1.3 | lines 272-283; ref. line 121 | identical (f = ĉ/128, k = 2 log K_1 + 2, W_0, C_0, d_box); recomputed θ_0d²/8 ≥ (k+2)d and ≥ log⁺(16C_0/f) ⇒ C_0e^{−θ_0d²/4} ≤ (f/16)e^{−(k+2)d} ≤ e^{−2d}Q_d(∞)/16 | none | faithful |
| (c1), (c2), (c3), final equivalence (reorganised from REVIEW19 §5 ⟨1⟩4 and the report's step 4) | lines 285; ref. line 127, 163 | recomputed: 4N ≤ 36d⁴ ≤ e^{bd} for d ≥ max{(8/b)², 2 log 36/b}; e^{−3bd}/2 − e^{−2d}/16 ≥ e^{−4bd} for d ≥ log 4/b, b ≤ 1/8; (c2) factor 4 and Q ≤ 4e^{bd}Q^A ≤ e^{2bd}Q^A for e^{bd} ≥ 4; (c3) (15/17)e^{−bd/2} ≥ e^{−bd}. The node takes b = min(ε/2, 1/8) for (c2) where the referee writes "the same b" (min(ε/4, 1/8)); the node's choice is valid and no weaker than needed. Marked Reading (5) | C | left (marked) |
| no assertion of (17) or of the expectation test | summary item 4, line 252, 285; ref. lines 10, 127 | the node proves implications and an equivalence at each fixed h ∈ (0, 20/237]; the remark Conditional says that (4) and the expectation test are not proved | none | faithful |
| dependencies | n/a | y-comparison (definition and (*)), y-certified (1), (3), h-spatial (b), (c), h-time (b); no \nref to y-isolation, so no cycle with y-isolation although the report's §7 refers back to §6 ("as used to interpret (14)"); head and row agree | none | faithful |

## y-conjecture: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) 60%, (b) 35%, (c) 50%; ranges 0 < h ≤ e^{−6}, h ≤ 20/237 for (17) | summary item 5 (lines 21, 337, 338) | identical; each number attached to the statement to which the report attaches it; labelled "the report's author's subjective odds", and in the remark Not proved "they are not evidence"; the review record says the referee did not review the odds | none | faithful |
| remark "What was proposed" and "Reading" | lines 331-338 | identical; the comparison with the (log ℓ)²/ℓ item of a-conjecture is the transcriber's, correct (E(h) < (20000ς²+12ς)/ℓ achieves it) and in a remark | none | faithful |
| dependencies | n/a | y-comparison, y-certified (d4), y-quadrature (c1), a-width in the statement; y-isolation, y-order, y-upper, y-abel-lower, a-conjecture in remarks only; head and row agree | none | faithful |

## Review records and dagrows

All verdict-table quotations (ref. lines 7-11), section and paragraph line numbers (§1 lines 13-53; §2 lines 55-67; §3 lines 69-90; §4 lines 92-113; §5 lines 115-127; §6 lines 129-141; §7 lines 143-163) and the accepted statements 1 to 5 in the eight `reviews/y-*.md` were compared with REVIEW19. Two quotations were corrected (y-abel-lower, y-isolation). The scope sentence is the prescribed one in all eight. The eight dagrows rows have the dependency lists of the heads and one-line statements that agree with the nodes (checked constants: m = ⌊ℓ/(1000ς)⌋, E(h), 40024, 20/237, 4b and 2b, ¾d−1, 35%/60%/50%).

## Decisions on the seven points

1. **Main risk: no leak.** `y-upper` and `y-abel-lower` contain no comparison. `y-comparison` defines the single-tolerance property (1), says that (*) is not asserted, and asserts (1) only for ε > E(h) and d ≥ d_0 of (4) at width η = ½exp(−10ℓ^{3/2}) (statement (b), proof step 1.2, remarks Scope and Reading). `y-certified` asserts (b) only for ε > 2 log K_0 − θ_0/2 and (d4) only as an equivalence of three properties at each fixed h ∈ (0, 20/237], none of which is asserted (statement, steps 7.1 to 7.3, remark Scope: "does not say that any of them holds"). `y-order` asserts limits of ordinary-window envelopes, not (*). `y-isolation` is an obstruction. `y-quadrature` states (4) = (17) only as hypothesis (H_b), the expectation test as (H′_b), "not asserted here", and proves implications. `y-conjecture` is the only node with (*) and (17) as claims, status `conjecture`. Dagrows and NODEMAP rows say the same.
2. **Recomputed.** E(h) = 20ς/(m+2) + 12ς/ℓ < (20000ς²+12ς)/ℓ and the threshold ℓ ≥ max{e^{10000}, (40024/ε)²} (see y-comparison); the strictly larger decay exponent than a-bracket's, throughout h ≤ exp[−exp(10000)] (m > m_12 since (√ℓ/(100ς))(√ℓ/10−1) > 1; 12ς/ℓ < 16/√ℓ); at ς = 10000 the width bound is 2 000 000 120 000 e^{−10000} and the Abel loss 120 000 e^{−10000}. Displays (4), (8), (10), (11), (12), (13), (14), (16) correspond to y-upper (2), y-abel-lower (4), y-comparison (4), y-certified (1)-(2) and (3), y-isolation (1) and (2), y-quadrature (2) as in `rename/y.md`; every symbol agrees through the renamings.
3. **Transcriber's additions.** (i) 4h+√(2θd) ≤ (4h+√(2θ))(1+√d): correct, marked. (ii) The two window inequalities of y-certified step 3.2: correct, marked, not stronger than (12). (iii) "For every such c′" as 2ηc > 2 log K_{2η}: the referee's "for all sufficiently large c′", marked. (iv) The formula for E_{ν_L}: correct, marked. (v) The final "infinite inverse rate" sentence of y-isolation (d): the inference is in REVIEW19 (line 113 and accepted statement 4); the explicit constants are arithmetic; now marked in the remark Scope. (vi) (c1) to (c3) of y-quadrature: recomputed; the choice b = min(ε/2, 1/8) in (c2) is the transcriber's and valid.
4. **Section 8.** Every use of §8 in the report's proofs is covered: (a) existence of r^A(h,η) and the formula sup_n(−(2/n) log DZ_n): `a-abel-rate` (d) (3); (b) monotonicity (nondecreasing; the limit η ↓ 0 equals the infimum): `a-width` (a); (c) the weighted resolvent bounds and Q^A ≤ 2e^{−2ad} (stated in §8 but not used by any y-proof): `a-slab` (b); (d) the floor and lead attachments (§8 step 3, B^{−4}P_{d+1} ≤ A_d ≤ B^5P_{d+1}): `a-abel-rate` (c); (e) the comparison √P_n ≤ Z_n ≤ L^cmp√P_n and the submultiplicativity of DZ_n: `a-abel-rate` (b), `a-slab` (c). The floor c′K_{2η}^{−n} of §8 step 4 uses the floor (11) of §5, which is `y-certified` (1) (used for the same purpose in `a-abel-rate` (a) with a different constant); no y-proof needs the c′ of §8. Nothing of §8 is used that the a-nodes do not state.
5. **y-order (c).** The content (a strictly positive r^A_0 − r_+ would bound the upper envelope of d^{−1} log[Q̄/Q_d(∞)] by its negative at every fixed c) is the third sentence of REVIEW19's accepted statement 3 (line 159) and the last sentences of its §5 ⟨1⟩4–5 (line 82). The words "necessary time signature" are the report's label; the node's sentence "a necessary consequence of a strict gap, not an assertion that it occurs" adds nothing. Kept in the statement.
6. **Dependencies.** y-isolation uses y-certified (floor Q_d(∞) ≥ fe^{−kd} through (1) and (3)) and y-quadrature (b) (box transfer Q^{d²}_d(∞) ≥ Q_d(∞)/2), which REVIEW19 accepted statement 4 states ("also uses item 5's box floor"); y-quadrature uses y-comparison (definition and (*)), y-certified (1), (3). y-quadrature does not cite y-isolation (the report's §7 back-reference "as used to interpret (14)" is in the Reading remark (6)), y-certified does not cite y-quadrature or y-isolation, y-comparison does not cite y-certified (the plateau ordering is taken from a-width (d)). The graph is acyclic; `tools/dag.py check` reports no cycle.
7. **y-conjecture.** The three odds are labelled the report's author's subjective odds, are attached to the statements to which the report attaches them, and the remark Not proved says "they are not evidence".

## Files changed

`nodes/y-comparison.tex` (provenance: sentence reference and a line number), `nodes/y-certified.tex` (remark Reading: the two meanings of c), `nodes/y-isolation.tex` (remark Scope: the explicit constants in (d) are the transcriber's arithmetic), `reviews/y-abel-lower.md` (one quotation), `reviews/y-isolation.md` (one attribution). No mathematics of a statement or a proof was changed.

## Unresolved

1. The statements of `b-upper`, `b-inputs`, `b-shell`, `b-walk` are for the lengths and widths p = ℓ^{1/8}, α = e^{−√ℓ}, Δ_* = ℓ − 4√ℓ; `y-upper` and `y-abel-lower` use their proofs at m = ⌊ℓ/(1000ς)⌋, p = √ℓ, α_0 = ℓ^{−2}, Δ = ℓ − 8ς. The only authority is REVIEW19 §1, §2 and its line 3 (no separate referee report on those nodes at the new parameters). The nodes mark this as a reading (as `a-bracket` does). Left as the referee accepts it.
2. `y-comparison` (c): the plateau ordering r_+ ≤ r^A_0 is taken from `a-width` (d) instead of the all-time bound of `y-certified` (the referee lists "the plateau ordering in item 2"). Same inequality, accepted node; marked. If the owner prefers the report's route, `y-comparison` would depend on `y-certified` and `y-certified` would have to drop its dependency on `y-comparison` (which it has only for the definition of the comparison at tolerance ε).
3. `y-certified` step 2.4 cites `y-abel-lower` by `\texttt` ("as in step ⟨1⟩4"), not by `\nref`; the argument is spelled out, so the dependency was not added.
4. `y-quadrature`: (c2) is proved with b = min(ε/2, 1/8), the referee wrote "the same b"; valid, marked.
5. Local symbol clashes inherited from the report: b is the inverse rate in `y-isolation` and a tolerance in `y-quadrature` while b_j are the marks; k is a summation index in (1) of `y-quadrature` and the constant 2 log K_1 + 2 in (b); c in `y-certified` (corrected by a sentence). No mathematics depends on them.
6. `tools/dag.py check` reports 6 errors, all on prefix `o` (missing node files); not touched.

## Counts

Displays and formula groups compared: about 80 (y-upper 12, y-abel-lower 12, y-comparison 8, y-certified 14, y-order 6, y-isolation 10, y-quadrature 12, y-conjecture 4, plus the review-record quotations).

Corrections: severity A: 0. Severity B: 0. Severity C: 6 (y-comparison provenance sentence reference; y-comparison line-number typo; y-certified two meanings of c; y-isolation (d) marking of the transcriber's arithmetic; y-isolation review attribution; y-abel-lower review quotation). Cases left and marked (severity C, no change): 8 (y-upper one-line justification; y-comparison plateau ordering route; y-certified window inequalities and \texttt citation; y-isolation step 1.4 connection; y-quadrature E_{ν_L} formula, (c2) choice of b; y-order reading of "such c′").
