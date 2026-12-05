# Audit of prefix ts (REPORT41, REVIEW41): early physical crossings on a Gaussian strip

Method: the seven nodes, the seven review records, `consolidation/rename/ts.md` and `consolidation/dagrows/ts.md` were compared with REPORT41 and REVIEW41 (both read in full; line numbers are those of `cat -n`). The writer's brief `NODE_BRIEF3.md` was read: the final wording of an accepted statement is the referee's list "Statements eligible for acceptance" (REVIEW41 lines 164 to 225), and the referee's written-out repairs (REVIEW41 lines 88 to 108, 114 to 124, 130 to 143) are part of the source. Cross-references were opened: `nodes/q-rate.tex` (statement (a) to (d), proof step <1>13), `nodes/q-gap.tex` ((1), (b), step <1>6), `nodes/q-crossing.tex` ((1), (c), the constants `M`, `34H_+`), `dictionary-body.tex` (reserved symbols). Dependency lists were compared by script (head of `\nodehead` against the `\nref` set of `statement` and `proof`, remarks excluded) before and after the corrections. Every dependency of a node of status `accepted` is `accepted` in `dag.md` (checked by `tools/dag.py check`: no error on any `ts-` row). After the corrections `nodes/test.sh ts` prints `COMPILED` (26 pages), no missing characters, no overfull box wider than 5 pt (the single "undefined" it counts is a font-shape warning, not a reference), `tools/dag.py assemble` and `tools/dag.py check` give no error on a `ts-` row (the 15 errors are on `cx-*` and `n-exp3`, not mine).

## The writer's points, ruled one by one

**1. ts-crossing, the headline.** Every constant was compared character by character with REPORT41 (13), (14) and REVIEW41 lines 88 to 108, 168 to 178.
- `H_-^2 = d/(1000 k B_nu log A_d)`, `A_d = 2+d+N+Lambda^{d-1}/F_poly`: statement and referee's statement 1 agree. `k`, `k_s`, `n_floor`, `F_poly`, `A_d`, `H_+` are those of `q-crossing`/`q-rate`; `B_nu`, `j_H`, `a_0`, `v_nu` of `q-gap` (1) (opened: `q-gap` (1) defines `j_H`, `B_nu = 1+2^18 pi/(a_0 v_nu)` and `H_-` exactly so); `M = (2 pi)^{-1/2}` is the dictionary's and `q-crossing`'s.
- Onset (14) as `d_0`: `2+ceil max{64, W, 4k+4, 2k_s+4, (L_0 B_1)^4, 8[2+log(2/Lambda)]/beta, 2 log(2/Lambda), 32(p+3)^2/(log 2)^2, 4C_*/f}`: identical. (13): `L_0 = sqrt(2000 k B_nu (log a + p))`, `B_1 = max(1, H_c, sqrt(k_s/(k B_nu)))`, `C_D = 2 + 2M/(1-q_0)`, `C_* = 1+2eC_A+3eW sqrt(aC_D)+8a sqrt(U)+aC`: identical (with `a,p` renamed `a_sharp, p_sharp`).
- The referee's closed form (REVIEW41 lines 89 to 100): `c_p = 4(2D_1+3)/p_S^2`, `c_abs = 12 c_p/(a_p^2 s_nu^2 p_W)`, `c_cut = 2+[2(4k+3) a_*^2 C_3^2 D_W c_abs]^{1/eps_W}`, `c_B = e^{B_0/t_0}[8 R_s c_p/p_S]^{1/t_0}`, `c_lift = (1+c_cut) e^{3B_0+1} c_B`, `c_den = 4k+3+2h^2[192(1+M)W]^2`, `c_F = 24 D_p^2 e^{2B_0+1} sqrt(3W) c_abs c_lift^2 c_den/(2 e^{-1/2} h pi) Lambda^{-(4k+1)}`, `p = 7+6/eps_W+4/t_0`, `a = 3+3W+c_F`: identical. The inequalities of step <1>1 (`p_m^{-1} <= c_p X`, `b_abs^{-1} <= c_abs X^2`, `b_cut^{-1} <= c_cut X^{3/eps_W}`, `e^{B_m} <= c_B X^{2/t_0}`, `K_lift <= c_lift X^{3/eps_W+2/t_0}`, `<= c_den X^4`, `sqrt N <= sqrt(3W) X`): identical to lines 101.
- The coefficient `2/[1000 k B_nu (p + log a/log 2)]^{1/2}`: REPORT41 line 181, REVIEW41 line 108; identical.
- Range of `W, h, f`: integer `W >= 2`, `h > 0`, `0 < f < 1`, arbitrary launch row, "uniformly in the launch row": REVIEW41 lines 166, 173 to 178. Same in the node.
- The finite test (a) is the referee's "For every integer `d >= 2` with ..." with the size tests (S), `f_2 < 1`, `(eD_d(2H_-)+f_1)/(1-f_2) < f`; identical.
- The limit: the node states `log log(JT_f)/log d -> 1/2` with the hypotheses of REVIEW41 statement 1 (fixed `W >= 2`, `h`, `f`; "eventually"; combined with `q-crossing` (c)) and no more. The node now also says inside the statement (c) that the sharp scale `sqrt d` is NOT proved (it said so only in the remark Scope; REVIEW41 verdict row 6, line 12). Class C.
- "`2 H_- asymp sqrt(d/log(d+1))`" in (c): the sources give the lower bound `H_- >= X^{1/4}/L_0` and the coefficient (REVIEW41 line 108), and `q-gap` (b) gives `H_-^{-1} = O(sqrt(log(d+1)/d))`; the upper half of `asymp` follows from `A_d >= d+2` and is not printed. Not strengthening; left (Unresolved 2).

**2. Steps <1>3 and <1>8 of ts-crossing ("Supplied in transcription"), and step <1>5.**
- <1>3: the conclusion `T_f > S_max/sigma` and `log(JT_f) > 2H_-` is printed (REPORT41 line 149 "then `log(JT_f)>2H_-`"; REVIEW41 line 86 "`T_f>S_max/sigma` and `log(JT_f)>2H_-`"). Supplied line, verbatim from the node: "so $\log(JT_f(d))>\log(hS_{\max})=2H_-$". It uses `JT = hS` (REVIEW41 line 18) and `S_max = e^{2H_-}/h` (REPORT41 line 140): a transcription of two definitions.
- <1>8: the conclusion is printed (REPORT41 line 181 "Together with `q-crossing` (c) this proves the limit claimed in §1"; REVIEW41 line 108 "Together with `H_+ = O_{W,h}(sqrt(d log(d+1)))` this proves the claimed limit of `log log(JT_f)/log d`"). Supplied sentence, verbatim from the node: "Taking logarithms in $c_1\sqrt{d/\log(d+1)}\le\log(JT_f(d))\le\log h+34H_+(d)$, with $H_+=O_{W,h}(\sqrt{d\log(d+1)})$, gives $\log\log(JT_f(d))/\log d\to1/2$." Two faults: `c_1` was not defined (now defined as the coefficient of (b), class C), and the remark said the two conclusions were "stated without writing"; it now says which lines print the conclusions and which two connecting lines are the transcriber's (class C). The arithmetic is not judged.
- <1>5 against (11): REPORT41 (11) displays, after the definitions of `f_1`, `f_2`, exactly the seven size conditions `d^2 >= W`, `d^2 >= n_floor+1`, `n_floor-1 >= 2k_s`, `d-1-k_s >= d/2`, `H_- >= 1`, `2H_- >= H_c`, `k_s <= k B_nu H_-^2`. (S) of `ts-abel` (4) has all seven and `d >= 2` (the referee's statements 1 and 2, lines 173, 180). So no condition of (11) is absent from (S). What is outside (11) is "`f_2 < 1` and `(eD_d(H)+f_1)/(1-f_2) < f`", which REPORT41 states in the statement of §3.5 (line 149) and which the node has in ts-crossing (a). The remark Reading (ii) of `ts-abel` described this wrongly ("(S) is (11) without the two conditions on `f_1, f_2, f`"); corrected (class C). The justification that (S) follows from the onset is REPORT41 line 181 ("All size tests (11) follow, since `d <= n_floor <= d+4k+1`") and REVIEW41 line 103 ("the size tests (11) follow from `d >= W, 4k+4, 2k_s+4`, `n_floor >= d`, and `H_- >= B_1`"); step <1>5 writes exactly this list, plus the transcriber's clause "the last holds because ...", now named as such in the remark.

**3. ts-gap step <1>1.** Source (REPORT41 line 192): "Its two terms are `C_A Lambda^{d-1} 2^{-J(d,H)}` and `N sqrt(U_d^tail P_box)`. The box plateau has `d`-th root tending to `Lambda` because ... The limsup of the `d`-th root of the sum is therefore at most `max{Lambda 2^{-1/b_H}, sqrt(q_0 Lambda)}`." (REVIEW41 line 112: same; "`j(d,H)/d -> 1/b_H` and `N^{1/d} -> 1`".) Node (before): "In the second, `N^{1/d} -> 1`, the `d`-th root of `U_d^tail` tends to at most `q_0` (the Gaussian term is superexponentially small), and the `d`-th root of the box plateau `P_box` tends to `Lambda`". The sources never write the `d`-th root of `U_d^tail`; the claim is the transcriber's reading of "`sqrt(q_0 Lambda)`" from `U_d^tail = 2 d M q_0^d/(1-q_0) + 2 e^{-(K_0+d-4h)^2/2}`. It is consistent with the source and not stronger (the exact `limsup` is `q_0`; "tends to at most" was loose). Corrected to "the limsup of the `d`-th root of `U_d^tail` is at most `q_0`" with a pointer to a new remark Reading (class C). Not class A: the final bound is the source's.

**4. ts-abel, limits "along integers satisfying (S)".** REVIEW41 line 189: "Under the distance tests in statement 1, `D_d(2H_-) -> 0` as `d -> infinity` at fixed `W, h`", and line 194 "Both tend to zero". The distance tests of statement 1 (line 173) are the list (S). A limit along the integers satisfying (S) is implied by the limit under the tests and is not stronger; because (S) holds for every `d >= d_0` (ts-crossing (b), steps <1>4, <1>5), the limit along (S) is the limit as `d -> infinity`. The explicit onset is where the node says: remark Reading (iii) of `ts-abel` points to `ts-crossing` (b), and `ts-crossing` (b) states "every integer `d >= d_0` satisfies (S)". Faithful. (The parenthesis in step <1>11, "`H_-^{-1} = O_{W,h}(sqrt(log(d+1)/d))` (`q-gap` (b))", is the pointer for REVIEW41 line 84 "the bound on `H_-` below"; checked in `q-gap` (b).)

**5. Items 4 and 5 after repair.**
- Item 4 (REVIEW41 row 4, "CORRECT AFTER REPAIR"; line 10) is carried by `ts-contraction` (block estimate, "holds with its printed constants": no repair of its statement) and `ts-gap` (the rate gain; the repair is the replacement of §3.6 step <1>2 by the Fubini ordinary-to-Abel computation, REVIEW41 lines 114 to 119, and the explicit small-`eta` bound, lines 119 to 123). `ts-gap` has the Repair remark; its steps <1>2, <2>1, <2>2 and <1>4 are the referee's text: `zeta int e^{-zeta u} p(u) du = zeta^2 int S e^{-zeta S} pbar(S) dS`, `zeta^2 int S^2 e^{-zeta S} dS = 2/zeta = 1/eta`, Abel difference `<= (4h/eta) sqrt(U) e^{-beta d^2/2}`, and (2) with `min{log 2/(k_s+kB_nu), (1/2)log(Lambda/q_0)}/(1+log^2(h/(2 eta)))`: identical. Statement (1): identical to REVIEW41 lines 216 to 217.
- Item 5 (row 5, line 11) is carried by `ts-exterior`. The referee's physical-port version (lines 130 to 143) is transcribed in (c) and steps <1>4 to <1>7: columns `0, ..., n+1`, both potentials `E+2h`, marks on row 1, `A_+ = (1 -1; 1 0)`, `A_- = (3 -1; 1 0)`, the eigenvalue lists `E+h-2h cos(pi k/(n+3))` and `E+3h-2h cos(...) > E`, `v_0 = ((2I-A_perp)e_2, e_2)` of norm `sqrt 6`, `w_i^+ = A_+^i (1,1)^t`, `w_i^- = A_-^i (3,1)^t`, the quotient-projection norm, `||w_i^-|| >= sqrt 10`, initial projection `sqrt(5/3)`, interval `[1/sqrt 2, sqrt(6/5)]`, the join, the covector `(1, -1/r)`, the bound `r^{n+1}/sqrt(12(1+r^{-2}))`, the relaxed bounds `[1/2, 2]` and half. All identical. The Repair remark states what the report had (free input flag) and what the referee supplied.

**6. ts-contraction.** The constant: REPORT41 line 98 "`L_I <= 2e^{3H} ||t_I||` for `h/zeta <= e^H`", REVIEW41 line 51 "`L_I <= 2e^{3 H} ||t_I||`"; the node has `2 e^{3H}` and says (remark Reading (iii)) that it has not recomputed it. Large-displacement part `4 B_s R_s D_c^{k_s} C_T e^{-H} <= 1/4` (line 98, line 53); small part `1/8`; total `3/8 <= 1/2` (REVIEW41 line 55): identical. Block-kernel reading: the report says "multiply the real path integrand by `L_I(E,zeta)`" and "this nonnegative block kernel `K`"; the node's `b_H`-fold composition of the kernel `V_E` of `q-rate` (3), whose integrand `H(T_E(v)F, T_E(v)^{[F]}.theta)/||T_E(v)^{[F]} e_theta|| prod rho(v_i) dv_i` is the "real path integrand", with the weight `varkappa` of the tested `m_H` columns, after `k_s` free ones. In `q-rate` (3) the kernel is exactly that for one column, `k_s >= 1` (`k_s = k l`, `l >= 2`), `D_c = 4+(K_0+W)/h`, `D_c^{-1} <= lambda(E) <= Lambda` (`q-rate` (c)). The reading is marked as the transcriber's (Reading (i)) and used as the sources use it (`V^{k_s} e_E = lambda^{k_s} e_E`, the prefix smoothing by (7)). Faithful.

**7. ts-exterior.** The interval `[1/sqrt 2, sqrt(6/5)]`: REVIEW41 lines 141 and 225; identical. Display (16)/(1): `||g^{[F]} e|| = ||(wedge^2 g)(v wedge e)||/||g v||`: REPORT41 (16) and REVIEW41 line 223; identical (`v -> f`, `e -> sf e` renamed). Part (b), the report's own example (`n = 6j`, numerator `r^n`, quotient one, `r = (3+sqrt 5)/2`): identical.

## Statements of the other points

Status: the status in each `\nodehead` equals the status in NODEMAP (six `accepted`, `ts-open` `open`). Sampled numbers: none; the checks (`check41.py`, `check_review41.py`) are identity and constant checks and are called so; the 2x14 ladder and the width-two rectangle are called checks of formulas; the ladder example of `ts-exterior` is called "a check of a formula, not evidence about the lattice". Reserved symbols: `kappa(u)` was used in `ts-abel` for the sinc majorant (reserved: `kappa(tau)`); renamed `varsigma(u)` (class C). `M = (2 pi)^{-1/2}` is the dictionary's. `varkappa_I`, `Sigma`, `Phi`, `mathsf K_blk`, `mathbf G`, `varrho`, `mathsf f` are not reserved.

## Per node

### ts-transmission: faithful
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (b), (1), (2); steps <1>1 to <1>9; (3) | REPORT41 lines 33, 49 to 55, 59 to 78; REVIEW41 lines 24 to 37, 196 to 207 | none: `s = 3/4`, `K_t = (24/25)(K_0-5)^s`, `q_0 = 4h^s/K_t < Lambda/2`, `C_T = 2 W R_s + W^2 (2h)^s/(Lambda K_t (1-q_0))`, `varkappa = min(1, (h/(2 zeta))(1+h/zeta)^2 ||t||)`, the identities (5), `(I - i h G^L_bb) G^LR_ba (I - i h G^I_aa)`, `1 - 20e^{-25/4} > 24/25`, `(K_0-5)^{3/4} > 8h^{3/4} D_0/.96` (from `K_0` of `q-rate` (b)), `Lambda >= 1/D_0` (`q-rate` (b)) agree | | |
| step <2>1 of <1>3 | REPORT41 line 53 | "(at most four neighbours, `q_0 = 4h^s/K_t`)" is the transcriber's explanation of the 4 | C | left (not a change of statement) |

### ts-contraction: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), (3); steps <1>1 to <1>4 | REPORT41 lines 38 to 41, 82 to 98; REVIEW41 lines 41 to 55, 209 to 214 | none (constants `2^16 pi (1+H)^2/(a_0 v_nu)`, `16 B_s R_s D_c^{k_s} C_T`, `4 sinc^2(S_I/(8H))`, `16H int e^{-j a_0 v t^2/4} dt = 32H sqrt(pi/(j a_0 v)) <= 1/8`, `2e^{-4H}`, `2e^{3H}`, `4 B_s R_s D_c^{k_s} C_T e^{-H} <= 1/4`, `1/8 + 1/4 = 3/8 <= 1/2`) | | |
| statement | NODE_BRIEF3 item 2 | the statement drops the referee's remark that this is "correct after repair" (the repair concerns the rate, see ts-gap); the review record says so | | none needed |
| proof, end of step <1>2 and <2>3 | REPORT41 line 96 | the sentence on `L_I` held fixed appears (as in the report) in step <2>3, and "The averaging order is essential" is REVIEW41 line 55 | C | none |
| proof, `\nref` in the remark | | none: all `\nref` are of nodes in the head | | |

### ts-abel: corrected (class C)
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step <2>1 to <2>4 of <1>10 | rename table row `l(u)`; dictionary (reserved symbols) | `kappa(u)` for the majorant of the squared sinc: `kappa(tau)` is reserved | C | renamed `varsigma(u)`; rename table row corrected |
| remark Reading (ii) | REPORT41 (11), line 149; REVIEW41 lines 173, 180 | said (S) is (11) "without the two conditions on `f_1, f_2, f`"; (11) contains no such conditions (they are in the §3.5 statement and in `ts-crossing` (a)); (S) also has `d >= 2` from the referee | C | rewritten, listing the seven conditions of (11) and `d >= 2` |
| provenance, check field | REVIEW41 line 59, node display numbering | "identity (4)" is the node's (S); the row identity is (7) | C | corrected |
| statement (1) to (6), (S), (F); steps <1>1 to <1>11 | REPORT41 lines 102 to 133, 151 to 161; REVIEW41 lines 59 to 86, 180 to 194 | none (`j(d,H)`, `C_A`, `U_d^tail`, `D_d(H)`, (R1), `100 log A - 1`, `2 C_A A_d^{1-100 log 2}`, `e D_d(2H_-)`, `(4/pi)[e D_d(2H_-) + N e^{-H_-}]`, `4N/(pi w S_max)`, `h pi a_*^2 C_3 Lambda^{n-1} 2^{-floor((n-1-k_s)/b_H)}`, `C_3 = (1+B_s) R_s D_c^{k_s}`) | | |
| steps <1>3, <2>1 of <1>3 "(`k_s >= 1`)", <1>5 "nondecreasing in `n`" | REPORT41 line 126, 133 | short justifications added by the transcriber (`k_s = k l >= 2`, monotone exponent) | C | left (consistent with `q-rate`) |

### ts-crossing: corrected (class C)
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows row | statement (b) cites `q_0` of `ts-transmission` (1); step <2>1 and <2>4 cite `ts-transmission` (a) | `ts-transmission` cited in statement and proof, missing in the list of dependencies | C | added to the head and to the dagrows row |
| statement (c) | REVIEW41 row 6; task point 1 | "sharp scale `sqrt d` not proved" only in a remark | C | one sentence added to (c) |
| step <1>8 | REPORT41 line 181; REVIEW41 line 108 | `c_1` undefined | C | defined as the coefficient of (b) |
| remark Supplied in transcription | REPORT41 lines 140, 149, 181; REVIEW41 lines 18, 86, 103, 108 | said the conclusions were "stated without writing"; they are printed; the connecting lines were not located | C | rewritten with the line numbers and the two supplied lines |
| statement (a), (b), (c); (1) to (4); steps <1>1 to <1>8 | REPORT41 lines 138 to 181; REVIEW41 lines 75 to 108, 168 to 178 | none (see ruling 1) | | |

### ts-gap: corrected (class C)
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>1 | REPORT41 line 192; REVIEW41 line 112 | the `d`-th root of `U_d^tail` is not stated in the sources (ruling 3) | C | wording fixed, remark Reading added |
| statement (1), (2); steps <1>2 to <1>4; Repair, Scope | REPORT41 lines 185 to 194; REVIEW41 lines 110 to 124, 160, 214 to 219 | none | | |

### ts-exterior: corrected (class C)
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, first line | dependency rule | `\nref{q-confinement} (1)` in the statement: `q-confinement` was not in the dependency list; the sources cite only `q-rate` (a) and `q-ladder` (a) (REVIEW41 line 225) | C | the citation is now `\texttt{q-confinement}` (a pointer to where `T_E(v)` is defined, as in `q-rate`) |
| step <1>3 ending | dependency rule | `\nref{ts-contraction} (3)` in the proof, a comparison only (REPORT41 line 207: "It gives no obstruction to the normalized, word-averaged test in (7)") | C | now `\texttt{ts-contraction}` |
| statement (a) to (c); steps <1>1 to <1>7; remarks | REPORT41 lines 198 to 207; REVIEW41 lines 126 to 143, 221 to 225 | none (ruling 7) | | |

### ts-open: corrected (class C)
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows row | statement | `ts-gap` in the dependency list but not cited | C | removed |
| items II and VI (2) | node numbering of `ts-abel` | "signed row identity (4) of `ts-abel`": (4) is (S); the row identity is (7) | C | corrected (twice) |
| item III | REPORT41 line 234 | "gives neither the comparison of lifted port weights nor the pricing of the partial-quotient maximum": "lifted port weights" is not in the sources; the report says "the auxiliary CLT of `tp-bridge` gives neither comparison", the two comparisons being those of item IV | C | replaced by "neither of the two comparisons of item IV" with the two listed |
| items I, II, IV, V, VI; odds 75%, 35%, 45% | REPORT41 lines 15, 219 to 234; REVIEW41 line 162 | none | | |

### Review records and dagrows
Line references of the seven `reviews/ts-*.md` were checked against REVIEW41 (verdict lines 7 to 12, audit sections, accepted statements 1 to 5 at lines 168 to 225): all correct; the scope sentence is exact in all seven. The dagrows rows agree with the nodes after the two dependency corrections; the one-line statements agree.

## Unresolved

1. `consolidation/NODEMAP.md` (not touched): the `from` column cites "REPORT41 summary items 5 to 10" (rows ts-transmission, ts-contraction, ts-gap, ts-exterior, ts-open); REPORT41 has six summary items. The nodes, review records and dagrows use the report's own numbering (items 1 to 6). The NODEMAP text should be corrected by the owner (it has no mathematical content).
2. ts-crossing (c): "`2H_- asymp_{W,h} sqrt(d/log(d+1))`". Only the lower half is printed (REVIEW41 line 108, via `H_- >= X^{1/4}/L_0`); the upper half follows from `H_-^2 = d/(1000 k B_nu log A_d)` and `A_d >= d+2`. Not strengthening anything, not in a source; the owner may delete "`asymp`" for "`>=`" if a literal reading is wanted.
3. ts-abel step <1>11: the citation of `q-gap` (b) for `H_-^{-1} = O(sqrt(log(d+1)/d))` is the transcriber's pointer; the sources say "the polynomial floor and the bound on `H_-` below" (REVIEW41 line 77, 84). The bound is true for every `d` by `A_d <= a X^p` (ts-crossing step <1>1), so nothing depends on the onset.
4. ts-contraction (remark Reading (iii)): the constant `2e^{3H}` in `varkappa <= 2 e^{3H} ||t||` for `h/zeta <= e^H` is as in the sources; I did not recompute it (instruction: recompute nothing). It is used in the accepted proof.
5. The node statement of `ts-abel` (S) contains `d >= 2` and the seven conditions; the referee's accepted statement 1 also lists `d >= 2` but the report's (11) does not. Included from the referee; no conflict.

## Counts

Displays and formulas compared: about 40 (ts-transmission: (1), (2), (3), the contact identity, the `1 - 20e^{-25/4}` bound; ts-contraction: (1), (2), (3), the Fourier display; ts-abel: (1) to (7), the cell identity, the integration by parts, `Ex_d`; ts-crossing: (1) to (4), the eleven constants of the closed form, the coefficient, the limit display; ts-gap: (1), (2), the Fubini display, the rate bound; ts-exterior: (1), `A_pm`, the projection-norm display, the bound `r^{n+1}/sqrt(12(1+r^{-2}))`; ts-open: `I_d(c)`).
Corrections: 0 of class A, 0 of class B, 15 of class C (ts-crossing 4: dependency, sharp-scale sentence, `c_1`, Supplied remark; ts-abel 3: `kappa`, Reading (ii), provenance display; ts-gap 1: step <1>1 with a new Reading remark; ts-exterior 2: two `\nref` made comparisons; ts-open 3: dependency, display numbers (twice, counted once), item III; rename table 2: display table (five rows) and the `varsigma` row).
Cases left: 5 (Unresolved 1 to 5), none of class A.

## Owner's decisions (2026-12-05)

- Unresolved 1: the item numbers of the `ts` rows in `NODEMAP.md` corrected to the report's six items.
- Unresolved 2 (`ts-crossing` (c), "2H_- ≍ √(d/log(d+1))"): the statement now has only the printed half,
  2H_- ≥ c √(d/log(d+1)); the other half is mentioned in the Scope remark as not printed in the sources.
- Unresolved 3 (`ts-abel` ⟨1⟩11, the pointer to `q-gap` (b)) and the two connecting lines of `ts-crossing`
  ⟨1⟩3, ⟨1⟩8: sent with the supplied passages of the other campaign-4 transcriptions to one supplemental
  referee pass (`REVIEW_T6`).
- Unresolved 4, 5: no action.

## After REVIEW_T6a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| TS1 | `ts-crossing` steps ⟨1⟩3, ⟨1⟩8 | CORRECT | nothing |
| TS2 | `ts-abel` step ⟨1⟩11 | CORRECT | nothing |
| TS3 | `ts-crossing` (c) | CORRECT; the upper half is true | the referee's two-sided display for 2H_- added to (c), its one-line proof to step ⟨1⟩7, the Scope remark reworded. The statement of an accepted node gained an inequality on a referee's word: see `STATUS_CHANGES.md`. |
