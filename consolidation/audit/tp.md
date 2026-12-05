# Audit of prefix tp (REPORT33, REVIEW33): two-port current and scalar quotient bridge on an open Gaussian strip

Method: the eight nodes, the eight review records, `consolidation/rename/tp.md` and `consolidation/dagrows/tp.md` were compared with REPORT33 and REVIEW33 (both read in full; line numbers are those of `cat -n`). Cross-references were opened: `nodes/q-rate.tex` (statement, steps <1>9 to <1>11, display (15)), `nodes/q-crossing.tex` ((1), (3), (8)), `nodes/q-gap.tex` ((1), (3), (4), steps <1>5), `nodes/q-confinement.tex` ((2), (5), (8)), `consolidation/rename/q.md`. Dependency lists were compared by script (head against the `\nref` set of statement and proof, remarks excluded): all eight equal. Statuses of every dependency in `dag.md` are accepted (`a-slab`, `q-abel`, `s-remainder`, `q-rate`, `q-crossing`, `q-gap`, `q-confinement`, `ch-profile`, `l-sqrt`, and the `tp-` nodes themselves); `tp-open` is `open` and depends on accepted nodes. Reserved symbols were checked against the end of `dictionary-body.tex`.

## The transcriber's points, ruled one by one

**1. tp-criteria, finite test for the Abel-excess criterion.** Not word for word in the sources. In the sources: (i) the frozen normalised value is at most `e_d^- + 2e^{-H_-}` for `eta >= (h/2)e^{-H_-}` (REVIEW33 line 185; it follows from REPORT33 §4 step 4 by `h e^{-2H_-}/eta <= 2e^{-H_-}`); (ii) `pbar(S) <= e Q^A_box(1/(2S))` (line 185, REPORT33 §7 step 2); (iii) the hypothesis that the positive excess of the true integrated Abel density over the frozen one, divided by `P_box`, tends to zero uniformly for `eta >= (h/2)e^{-H_-}` (REPORT33 §7 step 2; REVIEW33 line 185); (iv) "the same cut comparison finishes" (line 185). Neither source writes an inequality for the Abel version. The node's `(e(e_d + 2e^{-H_-} + Ex_d) + f_1)/(1 - f_2) < f` is the composition of (i) to (iv) with the cut comparison of the (13) version: `Q^A_box/P_box <= E_mark[...] + Ex_d <= e_d + 2e^{-H_-} + Ex_d`, then the factor `e`, then the same `f_1(S_*)`, `f_2`. I re-derived each step and found it valid; it does not exceed what (i) to (iv) give. It is the transcriber's assembly and is now marked as such in the statement itself (it was marked only in the remark `Repair`), and the remark lists precisely what is in the sources and what is composed (class C). Whether the owner wants an unwritten inequality inside an accepted statement is left to the owner (Unresolved 1).

**2. tp-current step <1>4 (width schedule).** The report has the schedule in §9 D (the node's provenance cites §9 D), so it is not written "from the referee's paragraph alone": REPORT33 §9 D and REVIEW33 line 218 agree (largest `j <= d` with all widths `2 <= w <= j`, all launch rows, finite tests of §3 and `e_d^+ + e_d^- <= 1/j`, zero for the empty set; each finite test eventually passes; `j(d) -> infinity`; no rate). The node's proof is exactly this. Faithful. The provenance and the dagrows source column also cited "§7 step <1>4", which is the full-strip and quantile step and has nothing to do with the schedule; removed (class C). NODEMAP says "section 7 step 6", which does not exist (Unresolved 3).

**3. tp-bridge, no separate step-1 conclusion.** Acceptable. The `qedstep` of <1>1 contains, besides the join of <2>1 to <2>3, the contraction and uniqueness of the stationary law, `||W_0^m - Xi|| <= 2(1-delta)^m`, which REPORT33 places at the start of step 2 (statement (a) uses it). Content and order are the report's; only the placement is irregular. Left (Unresolved 4).

**4. tp-shear (b), height cap.** The arithmetic is correct: `Sigma_m >= -Sigma_sharp` (from `|Sigma_m| <= Sigma_sharp`), `Sigma_i, Sigma_j <= Sigma_sharp - H + k_s log V_sharp`, so `Sigma_m - Sigma_i - Sigma_j >= -Sigma_sharp - 2(Sigma_sharp - H + k_s log V_sharp) = 2H - (3 Sigma_sharp + 2 k_s log V_sharp) = 2H - B`. The sources contain the two ingredients and the value of `B` (REPORT33 §5, after (5); REVIEW33 line 97), not the line of arithmetic; it is the transcriber's expansion, consistent with them and not stronger. Left as it is.

**5. tp-abel <1>3, determinant identity.** `g_z det(D-z) = n_x(z)` since `G_z = adj/det`; `det N_z det M = det(M + VV^t)` with `M = (D-E)^2 + eta^2 I`, from `det(I+AB) = det(I+BA)` at `A = V^t`, `B = M^{-1}V`; `|det(D-z)|^2 = det M` for real symmetric `D`. Each is correct and is the instantiation of what REPORT33 §8 step 1 says ("multiply `det N_z` by `|det(D-zI)|^2` and use `det(I+AB) = det(I+BA)`"). Faithful.

**6. Readings.** (a) tp-abel, static density and Abel density: marked (remark `Reading`); consistent with the sources (the frozen identity `E_mark[...]` and the cancellation of `u_j(x)^2` against the Jacobian require the squared-mark measure; `(eta/pi) E|G_ox|^2` is the Plancherel density of `q-abel`); defines the objects, strengthens nothing. (b) tp-shear, `Y` and `Sigma_j`: marked; consistent; no strengthening. (c) tp-bridge, normalisation of the real tilted column operator for `v(E)`: marked; the ground-state conjugation is in REPORT33 §6 step 2 and REVIEW33 lines 114, 230; consistent; no strengthening. (d) tp-energy, `D_c` replaced by `D_E = 4 + (|E|+W)/h`: marked; `lambda(E) >= 1/D_E` for every real `E` is `q-rate` (b); for `|E| > K_0` the report's `1/D_c` would be a larger lower bound than `q-rate` supplies, so the node's reading is the weaker and correct one; no strengthening. One sentence added: the constants `R_s`, `D_c`, `delta` in the formula for `L_E` and in the contour step are, for `|E| > K_0`, those of the enlarged band of step <2>2 (class C; the report says it only implicitly). (e) tp-criteria, `Y_d`, `p_box`, `Ex_d`: marked; `Y_d(w) = (w/P_box) int e^{-wu} p_box(u) du` was checked (`w int e^{-wu} cos(Delta u) du = K(Delta/w)`, and the moment identity of step <2>2); `Ex_d` is the report's "positive part of the excess of the true integrated Abel density over the frozen one, divided by `P_box`". No strengthening. None of the readings is class A.

**7. Displays (5) before (4) in tp-criteria.** Consistent use: `(3)` = (13), `(4)` = (14), `(5)` = Abel excess, as the rename table says; in the statement (5) is displayed in part (b), before (4) in part (c). No error; I did not renumber (the displays are cited in the node, in `tp-open` and in the rename table). The table now says so in its row.

**8. "(26) of REPORT21" in tp-energy.** `rename/q.md`: (23) to (26) of REPORT21 are `q-rate` (12) to (15), "inside the proof". In `nodes/q-rate.tex`, (15) is displayed in step <1>10, together with the common Gaussian shift (`2e^{-1/2}/sqrt N`, `|s'| <= 1/sqrt N`); (13), (14) are in step <1>9 and (15) is built from them. REVIEW33 line 148 cites "`q-rate` <1>9-10". So the node's "steps <1>9, <1>10" is the referee's citation and is correct as a pair, but (26) itself is `q-rate` (15) in <1>10; the node now says that (class C). The factor `2e^{-1/2}/sqrt N` agrees with `q-rate` step <1>10 digit by digit. Similarly "(34) of REPORT21" is `q-crossing` (8), whose first four terms are exactly the node's `D_out` (`2N e^{-d^2/2}`, `2dM q_0^d/(1-q_0)`, `2e^{-(K_0+d-4h)^2/2}`, `2K_0 W h pi a_*^2 C_3 Lambda^{2d}/(1-Lambda)`).

**9. Factor 8 in `f_1` against the factor 4 of `q-confinement` (5).** `q-confinement` (5): `|Qbar^{V_L} - Qbar| <= 4hS sqrt(U) e^{-beta L/2}`. REPORT33 uses `a_1 = 8hS_u sqrt(U) e^{-beta d^2/2}/F_poly`; REVIEW33 line 177: the factor `8hS_*` "is a valid bound". The node keeps 8 (the report's and referee's constant) and says that 4 is available; weaker, hence safe. The plateau comparison `C e^{-beta L/8}` agrees with (5). One citation corrected: `C` is defined in the statement of `q-confinement`, `beta, U` in its (2) (class C).

## Points 1 to 4 of the brief

**1. Scope of each statement.** tp-criteria: the statement opens with an italic paragraph "(3) and (4) and the Abel-excess estimate (5) are hypotheses; they are not proved"; each hypothesis is headed "Hypothesis (not proved)"; the conclusions are headed "Implication (proved)"; the scale `s` is said to be part of hypothesis (4). It does not read as a theorem about the time law. One clause added: `e_A -> 0` holds "under (4)" (class C). tp-current: the two-sided bound is stated as `Prob_mark{e^{-33H_+} <= c(E_j) <= h e^{-2H_-}} >= 1 - e_d^+ - e_d^-` under the annealed squared-mark law with the normalisation outside the expectation, exactly REVIEW33 accepted statement 1 and lines 23 to 29; not almost surely for every eigenvalue; the only deterministic statements are (a), (b). tp-bridge: opens with the referee's sentence (line 136) that this is an auxiliary walk, with no squared-mark, exterior, join, soft killing or port weight; (e) is for the pinned walk and "block endpoints with interpolation". tp-shear: "The cap is on the real quotient matrix `Y`, not on samples at complex width" is in the statement.

**2. Constants.** Compared digit by digit and exponent by exponent: `33`, `2` (`e^{-33H_+}`, `h e^{-2H_-}`); `32 H_+` for the gap; `66 H_+` in tp-abel; `H_0 = 100 log A_d`, `H_+ = 100 H_0 + sqrt(32768 (C_2+1) d H_0)`, `H_-^2 = d/(1000 k B_nu log A_d)`, `B_nu = 1 + 2^{18} pi/(a_0 v_nu)`; the bracket of `R_d(H)` (`(1+2MN)e^{-H/10}`, `(2d+1) C_3 D_W e^{-eps_W H/10}`, `2^{-floor((d-1-k_s)/(k j_H))}`), `eps_W = 1/[16W^2(W+1)]`; `g_z = 2h^2 z/(1-z^2)`, `det N_{i eta} = 1 + 4h^2/(1+eta^2)`; `2^{b_g} B_{s,2} R_s D_c^{k_s} L e^{B-2H}`, `B = 3 b_0 + 2 k_s log v_0`, `b_g = 2D_g + 6`; `delta`, `L_1`, `r`, `7/delta`, `8/delta`, `14 L_1|z|/delta`, `t_0`, `C_J`, `C_p`, `K`, `10^4 K`, `C_den`, `D_n`, `e^{-delta n/8}` (all as in REPORT33 §6 and REVIEW33 lines 101 to 142); `2K_0 W h pi a_*^2 C_3/((1-Lambda)F_poly)` and exponent `d-1`; `q_0 = 4h^{3/4}/[.96(K_0-5)^{3/4}]`; (11) to (15b) of §7, `D_zeta = 2e/zeta + 4e^2`, `4e zeta`, `2e 3^n`, `4N sqrt(eps/w)/P_box`, `eps = w[min(1,F_poly)/(4Nd)]^2`. No difference found except those listed below.

**3. Dependencies.** Heads equal the `\nref` sets of statement and proof in all eight nodes; the rows of `consolidation/dagrows/tp.md` equal the heads; no accepted node depends on a non-accepted node. Comparisons are in `\texttt` (`q-ladder`, `ch-shear`, `sr-strips`, `sr-width`, `q-confinement` in the scope remarks of tp-current; `ch-shear` in tp-shear).

**4. Symbols.** Clashes with the reserved list, now removed: `V_d` as a column cap in tp-current (the dictionary's excursion volume; the node said so in a parenthesis; renamed `\mathsf V^{col}_d`); `xi_i` as frequency shifts in tp-bridge step <1>4 (the dictionary's `xi`; renamed `\mathsf z_i`). Left: `xi` in tp-criteria (c) is the scaled time `log(JT)/(s sqrt d)` as in `ch-profile`; the dictionary's `xi` has `ell` in place of `s`; a clause now says so. `\mathcal C_d` (cell statistic) is calligraphic, hence a different letter from the reserved `C_d` by the dictionary's own convention; left. Within tp-criteria `\mathsf y` had two meanings (the variable in (0,1) of step <1>3 and the source potential `v_o` of (d)); the first is now `\mathsf z`. `\mathsf m` is `(u_o^2+u_x^2)^{1/2}` in tp-current and the landing centre in tp-criteria: two nodes, each consistent, both in the rename table. In tp-bridge `l`, `l'`, `l_i` are three objects (as in the report); left.

## Per node

### tp-current: corrected (class B, C)
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), finite tests | REVIEW33 line 51 | `V_d` is the reserved excursion volume | C | renamed `\mathsf V^{col}_d` |
| remark Repair | REVIEW33 line 51 | the optional inherited quasimode test `sqrt2 h e^{-19H/10} < e^{-H}` (referee: "may be imposed as well", pair bound suffices) was omitted without a word | B | recorded in the remark; not imposed |
| provenance | REPORT33 §9 D | cited "§7 step <1>4" for the width schedule | C | removed (also in dagrows) |
| statement (a) to (d), (1) to (4), steps <1>1 to <1>4 | REPORT33 §3, §9 D; REVIEW33 (a), (f) | none | | |

### tp-abel: faithful
Statement (a) to (e), (1) to (4), the quadratic `a_2 y^2 + 2 g_1 g_2 y + a_2 a_1^2 + a_1(g_1^2 - g_2^2)`, its completed square, the prefactor `pi c_z^2/sqrt(c_z^2 + eta^2)` (recomputed from `a_1a_2 - g_2^2 = eta^2 det N`, `a_1 a_2 + g_1^2 = eta^2 det N + |g|^2`), (16), the bound `pi M^2 h^2 e^{-2H}/eta`, and the two bounds of (e) (monotonicity of `c/sqrt(c^2+eta^2)` used on both sides) agree with the sources.

### tp-ladder: faithful
`g_z`, `c(0) = 0`, `det N_{i eta}`, the continuity argument and the referee's quoted sentence (line 80) agree; the `W = 1` sentence is correctly kept out as `Not refereed`.

### tp-shear: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <2>1 of <1>2 | REPORT33 §5 step 2; rename table | `Y_L`, `Y_R` used without definition | C | defined (prefix, suffix) |
| remark Repair; `reviews/tp-shear.md` Repairs | REVIEW33 line 93 | the review put in quotation marks a sentence the referee did not write; the remark attributed "second power" to the referee | C | review rewritten with the referee's exact sentence in quotes; remark reworded |

### tp-bridge: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>4 | REPORT33 §6 step 4 | `xi_i` reserved symbol | C | `\mathsf z_i` |
| statement, steps <1>1 to <1>7, (1) to (8) | REPORT33 §6; REVIEW33 (d) | none (all constants identical) | | |

### tp-energy: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <2>1 of <1>3 | REPORT33 §6 step 7 <2>3; rename/q.md | "(26) of REPORT21 ... steps <1>9, <1>10" | C | now `q-rate` (15) in <1>10 with (13), (14) of <1>9 |
| step <2>1 of <1>4 | REPORT33 <2>4; `q-rate` step <1>11 | "summing over the at most `W(d+1)` near landings" is not in the sources and would give an extra factor `(d+1)` that (1) does not have; (1) comes from `W` landings per column and the geometric series | C | reworded (statement unchanged) |
| step <2>3 of <1>2 | REPORT33 <2>2 | `delta` not defined in this node | C | "`delta` of `tp-bridge` (1)" |
| remark Reading | REPORT33 <2>2 | constants `R_s`, `D_c` in `L_E` for `|E| > K_0` | C | sentence added |

### tp-criteria: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (b), finite test for (5) | REVIEW33 line 185 | inequality not in the sources (see ruling 1) | C | marked as the transcriber's inside the statement; remark Repair lists what is in the sources; display split to avoid an overfull box |
| statement, definitions | `q-confinement` | "`U, beta, C` of (2)": `C` is in the statement | C | corrected |
| (c), `e_A -> 0` | REPORT33 §7 step 3 | stated without "under (4)" | C | added |
| (c), step <1>3 steps <2>2, <2>3 | rename table | `\mathsf y` also the source potential in (d) | C | `\mathsf z` |
| (c), `xi` | dictionary | scaled time with `s` in place of `ell` | C | clause added |
| statement (a) to (d), (1) to (8), steps | REPORT33 §7; REVIEW33 (e) | none (the integral `int y(2+6y^2)/(1+y^2)^3 = 2`, the moment identity, the choice of `epsilon` re-derived) | | |

### tp-open: faithful
All thirteen `\nref` are cited in the statement; items I to VIII agree with REPORT33 §9, §10 and REVIEW33 (f), (g); the odds 65%, 50%, 35% are the author's and labelled so. Omitted (not a change of mathematics): the report's remark that `q-crossing` (d) already gives a diagonal late schedule for `log(sigma T) >= d^gamma`, and the sentence that on the chain `ch-shear` prices absorption on the same path.

## Files `reviews/tp-*.md`, `rename/tp.md`, `dagrows/tp.md`
Section and line numbers of all eight reviews were checked against REVIEW33 (verdict rows 7 to 11, sections (a) to (h), accepted statements 254 to 260); the quotations are verbatim except the one in `reviews/tp-shear.md` (corrected). `rename/tp.md`: the Displays table was wrong for several nodes (tp-current (2), (3), (5); tp-abel (2), (3), (4), (5); tp-bridge (1) to (8); tp-energy (1), (2)); it was rewritten from the nodes; rows added for (26), (34) of REPORT21, `\mathsf V^{col}_d`, `\mathsf z_i`, `\mathsf z`. `dagrows/tp.md`: one source cell corrected; statements, dependencies and checks agree with the nodes.

## Unresolved
1. tp-criteria, statement (b): the displayed finite test for (5), `(e(e_d + 2e^{-H_-} + Ex_d) + f_1)/(1 - f_2) < f`. It is valid and marked, but it is written in neither source. The owner may prefer to delete the display and keep only the words of REVIEW33 line 185.
2. tp-criteria: display (5) stands before (4) in the statement (see ruling 7).
3. `consolidation/NODEMAP.md` row `tp-current` says "section 7 step 6 for the width schedule"; REPORT33 §7 has no step 6; the schedule is §9 D. Not an allowed file.
4. tp-bridge, `qedstep` of <1>1 holds `||W_0^m - Xi|| <= 2(1-delta)^m` and the stationary law, which REPORT33 puts at the start of step 2 (placement only).
5. `ch-profile`'s `xi` (with `s_h`) and the dictionary's `xi` (with `ell`) differ; tp-criteria follows `ch-profile`.
6. tp-current: `q-gap` "step <2>2" (REPORT33's wording) is step <2>2 of <1>5 of `q-gap`; kept as the report writes it.

## Counts
Displays compared: tp-current 4 (plus 3 untagged), tp-abel 4 (plus the quadratic and the identities), tp-ladder 1, tp-shear 2, tp-bridge 8 (plus `D_n`, `C_den`, `q_sharp`, `C_J`, `C_p`, `K_4`), tp-energy 2 (plus `q_0` and the high-energy bound), tp-criteria 8 (plus the finite test and `D_zeta`): about 45.
Corrections: class A 0; class B 1; class C 18 (tp-current 3 incl. dagrows, tp-shear 3, tp-bridge 1, tp-energy 4, tp-criteria 6, rename 2, review quote counted in tp-shear).

## Owner's decisions, 2026-12-05

1. **The Abel finite test of `tp-criteria`.** Moved out of the statement into the remark *Repair*, where it is
   labelled the transcriber's composition. A statement of an accepted node holds what the referee accepted; a
   display composed in transcription is not that, even when the audit finds it valid. It is put to the
   supplemental referee report REVIEW_T4.
2. **Display (5) before (4) in `tp-criteria`.** Left; the rename table says so.
3. **NODEMAP row of `tp-current`.** "section 7 step 6" corrected to "section 9 D".
4. **The qed line of `tp-bridge`.** Left; placement only.
5. **ξ in the dictionary and in `ch-profile`, `tp-criteria`.** Left: each node defines its scaled variable in its
   statement; the dictionary's entry is the one of the strong-disorder window. Recorded here.
6. **"step ⟨2⟩2" of `q-gap`.** Left as the report writes it.


## After REVIEW_T4 (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T4.md` treats the unresolved item 1 of this audit and the transcriber's readings put to it. Statuses are unchanged by this record. The repaired node files have not been refereed again.

| unresolved item of the audit | REVIEW_T4 item | verdict | what was done |
|---|---|---|---|
| 1. `tp-criteria`, the finite test for the Abel-excess hypothesis (the transcriber's composition, moved out of the statement by the owner) | T1 | CORRECT (statement change: the finite Abel implication returns to the statement) | `nodes/tp-criteria.tex`: the referee's sentence inserted in statement (b) after the finite cell test, replacing the parenthesis saying that no single display exists; proof step <2>4 of <1>2 replaced by the referee's proof; remark `Repair.` updated |
| ruling 2 of the transcriber's points (`tp-current` step <1>4, the width schedule) | T3 | CORRECT | no change; sentence added to the Scope remark of `nodes/tp-current.tex`, with the referee's qualification (eventual threshold, no quantitative growth bound; not an impossibility assertion) |
| the height-cap arithmetic of `tp-shear` (b) | T2 | CORRECT | no change; sentence added to the Reading remark of `nodes/tp-shear.tex` |
| the transcriber's readings in `tp-abel`, `tp-bridge`, `tp-energy`, `tp-criteria` | T4 | CORRECT | no change; sentence added to the Reading remark of each node |
