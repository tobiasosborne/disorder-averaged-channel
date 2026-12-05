# Audit of prefix cu (REPORT25, REVIEW25): the hypercubic lattice and graphs of bounded degree

Method: every statement, display, constant and proof step of the thirteen nodes was compared with REPORT25 and REVIEW25 through
`consolidation/rename/cu.md`, character by character (digits, direction of inequalities, ranges, graph class). "R" = REPORT25, "V" = REVIEW25
(line numbers of `Read`). The review records were compared with V. Every `\nref` set was compared with the `\nodehead` list
(`tools/dag.py check` reports no error on any cu row; the errors it prints concern `sr-*` and `qa-*` rows, which are not touched).
Arithmetic recomputed: A_0 = 120*48^12 = 17950481171770528235520 and 64(A_0+10) = 1148830794993313807073920 (agree with R, V, node, dagrow);
X_row = (4.7114 c_{8/9} 0.5420)^{9/8} = 26.644218339214203132946713... (inside the referee's interval); (X_row/26.65)^{8/9} = 0.99980715512...
(< 0.999807156) and (X_row/26.644219)^{8/9} = 0.99999997795524974... (the referee's 0.9999999779552497..., < 0.999999978): this shows that the
"contraction" of V and R is mu*alpha(h_0) = mu c_s h_0^s Lambda; L_c(40)^4 = (2b)^324; (pi^2/4)(4 pi sqrt3 pi)/(8 pi^3) = pi sqrt3/8;
the layer counts 1+2(D-1)(d+1), 2D[1+2(D-1)(d+1)], 2D+8 binom(D,2), 2(D-1) binom(d+1,2) against the referee's table
(D = 2: 5,7,9,11; 12,28,36,44; 2,6,12,20. D = 3: 9,13,17,21; 30,78,102,126; 4,12,24,40); the reduction of R's k_d to V's
(pi/2)(2/sqrt(2 pi))^d/sqrt(d+1) >= 2^{-d}/sqrt(d+1).

## The ten special points of the assignment

1. **"The proof of X is reused" against the referee's tables (Free / Change / Unchecked).** Every earlier step used by an accepted cu node is
   marked Free or Change in V (§1 table p-gap-measure 1-8, p-pointwise 1-4; §2 h-criterion 1-6, h-certificate 1-4,6 and 5.1-5.3, h-spatial 1 and
   2.1-2.3, s-rate 1, s-remainder 6, p-rate 1-3 and 4-5, p-window 1; §3 d-structure 1-3, 4, 5-8, 10, d-four-site, s-distance 2, s-remainder 1-7,
   d-plateau; §4 s-distance 1-3 and 5, s-coefficient 1-7, s-series 5-6, g-additivity 1-3 (plateau only), l-axial 1-2, 4-5, 6.1-6.4, l-volume 1;
   §5 b-bracket 1-5, b-upper 1-12, b-shell 1-5, b-walk 1-7, b-lower 1-7, a-slab, a-abel-rate 1-4, a-width 1-5; §6 d-structure 9.1-9.3 only). The
   rows marked **Unchecked** are: a-abel-rate 5-6, a-bracket 1-4, t-rate (a) (V line 181); w-congruence (b) 2.1-2.5 for the uniform axial exclusions,
   w-congruence (c) 3-7, w-upper (axial mass), w-retained (c)-(f) (V lines 201-204); d-structure 9.5-9.7 (V line 200). None of them is used by an
   accepted node: the first group is named only in the `Not refereed` remark of cu-rates and in cu-open; the others only in cu-window (a conjecture)
   and cu-open. cu-cutoff uses d-structure step 9.2-9.3 only. **No class A finding of this kind.**
2. **Graph classes and ranges, word by word against V §7.** cu-gap: finite simple graphs, countable locally finite simple graphs under (CORE) or
   (EXT), every J, sigma > 0: as statement 1. cu-pointwise: same class, statement 2. cu-confinement: Z^3 and finite induced cubic patches,
   sigma/J >= 26.644219 (h_0 = 1/26.644219), s = 8/9, Lambda = .5420, mu = 4.7114; countable simple graphs of degree <= b, b >= 2, s = 3/4,
   h < (b c_s)^{-1/s}: as statement 3. cu-structure: countable bounded degree for (a), (b); Z^D, J > 0 and pure point a.s. (hypothesis (PP),
   stated as hypothesis) for the channel conclusions: as statement 6 ("trace preserving exactly when ... almost surely pure point"). cu-diamond:
   countable simple graphs, b = max(2, Delta_max), 0 < h <= (16b)^{-128}. cu-rates: H_1 >= 10000(b+1)^2, b = 2D. cu-far: H_1 >= 10000(2D+1)^2,
   2 <= d <= l^{1/(1000D)}. All as in V.
3. **Constants digit by digit.** s = 8/9, Lambda = .5420, mu = 4.7114, 922 rectangles, 0.458734769, 0.458734815, 0.999807156, the two ends of the
   X_row interval, 0.9999999779552497, 0.999999978, U = 4M Gamma S(6h+1)+4, A_0, 64(A_0+10), gamma, A_Y, A_Z, C_time (all with 2D for b), the
   multiplier 1+2(D-1)(d+1), the count 2(D-1) binom(d+1,2), sqrt(pi) Delta_max h, the D_b(h) closed form (2b)^324[...], 8/(pi sqrt3), the enclosure with
   m = floor(l^{1/(8D)}), p_0 = l^{1/8} and 12/p_0^2, the far bound 12 2^{N/2} (be)^{d+1} 2^d h^{d+1} l^d with ratio <= l^{-2}: all identical to R
   or V. The constants of cu-rates steps 1-6 (e_0, 40(l+1), 20(m+1)(l+1)h^{3/2}, chi_k, epsilon_0, g, the lower base) were compared with R lines
   255-295, and those of §8.3 with R lines 322-359: identical.
4. **in-saw3 in cu-confinement.** Cited by `\nref{in-saw3}` in the statement and in step <2>1, where the bound is used (the node's `\nodehead` lists
   it); what is taken is `lim c_n^{1/n} < 4.7114`, which is what in-saw3 states; the statement, step <2>1, the `Check` remark and the provenance all
   say that the threshold rests on a published bound read at the level of the abstract. Step <1>5 (theta > 0): see Unresolved 3; the mathematics
   it uses is in R and V (monotonicity of alpha, R line 98 and V line 43; the endpoint contraction below 0.999999978, V line 47), and the one
   identification it makes (contraction = mu alpha(h_0)) is verified above by recomputation; it is not stated in R or V in these words.
5. **cu-diamond part (e), display (6.3).** Not in the wording of accepted statement 5 (V lines 245-250). The referee verifies it in §3, paragraph
   "§6 steps 3-4" (V line 88: "In (6.3) use the positive-width root pole with response w. ... the factor h^{s/2} sqrt((2bh^{L/2})(bN_L)(2c_s)) ...
   For graph balls, N_L <= (2b)^{L+1} and K' = bh + sqrt(L) gives a vanishing bound. Testing P_j or (E_ij+E_ji)/2 with input P_i transfers the two edge
   moments, including the signed moment") and again in §4, "§7 steps 1-3" (V line 113, fixed L = 8(m+3)) and §6 (V line 194, K' = bh + sqrt(2L l)).
   The referee does not print the whole display; the prefactor 2K'(6+2h sqrt b) and the term 4e^{-(K'-bh)^2/2} are R's. The node already says
   this in its remark Reading (iv). I added the quotation to `reviews/cu-diamond.md`. Not class A (the referee did review it); left for the owner,
   Unresolved 1.
6. **cu-rates.** The referee's repair is in the remark Repair, and the statement now says only "not asserted (see the remark Repair)": **corrected**
   (the statement had a clause "for D >= 2 it is open (for the chain it is u-rate)"; class C, below). "Outside acceptance" (a-bracket, a-abel-rate (f),
   fixed-h equality in D >= 2) is only in the `Not refereed` remark. Part (c) is read as Z^3, 0 < h <= h_0 for the first sentence (V and R say "the
   certified regime of §4" / "the confinement regime of §4"; the reading is narrower than the referee's, which also covers the all-D unsigned range;
   Unresolved 8), and the second sentence is for the strong-disorder range of (a), as in R and V.
7. **cu-window, cu-far.** cu-window: status conjecture; the statement has the heading "Conjecture", says "There is no proof of the following" and "the joint
   law is not asserted"; (ii) and (iii) are exactly as in V line 196 (also R lines 407); no accepted node depends on it (only cu-open). cu-far is marked as
   the referee's (provenance, Provenance remark) and follows V lines 187-192 in order. The sentence "The geometric series ratio is at most 1/2 here"
   is the referee's (V line 192), stated **without** a justification; the node's remark Reading (iv) says it is not re-derived, and I made it say that
   the referee gives no derivation; the quotation is now in `reviews/cu-far.md`. That the ratio is 2 b e h l is the transcriber's identification
   (trivially true in the range, since h l = l e^{-l} with l >= e^{10000(b+1)^2}).
8. **cu-open** asserts nothing; the odds 85%, 70%, 40% are labelled "the author's subjective estimate" in the statement and in the remark Not refereed.
9. **Dependencies.** In every node the `\nodehead` list equals the set of `\nref` ids of statement and proof (`tools/dag.py check`: no cu error); remarks
   cite only ids already in the list, or cu-/a-/u- ids named as comparison; no accepted node depends on an unrefereed one (cu-window is cited only by
   cu-open). The row of every node in `dagrows/cu.md` has the same list.
10. **Readings.** None strengthens a statement; see cu-rates (c) (narrower), cu-fixed-distance (a) (assembly of R step 3, R step 6 and V statement 7;
   the statement is the referee's "each shortest path ... gives this same static coefficient" summed over the n_x paths), cu-diamond (c) (the
   trace-norm reading, V line 96), cu-confinement (d) and step <1>5 (assembly), cu-pointwise steps 2-4 (expansion of the report's one-line citations).

## cu-gap: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, step <1>3 (the letter `F` = q m 4^m) | R line 30, 48; dictionary, reserved symbols | `F` is reserved for the bridge-range law; the node used it for the choice count, and said "F is not the bridge-range function" | C | corrected: `\mathsf F` throughout (also in cu-rate, dagrows, rename) |
| step <1>8, second paragraph (`T`, `V`) | R lines 64-66 | `T` (exterior block) is the reserved window and `V` (coupling) is the vertex set of the same node | C | corrected: `\mathcal T`, `\mathsf W`, with a parenthesis naming the report's letters |
| statement (1), (2), parts (a), (b), (c) | R lines 26-38, V line 211-215 | none: C, k, z_j, n_0, q, m, B, F, 2C/n + 4BM^2 n|I|/k, domination by (R_x + R_o)/2, atom + L^1 density | - | none |
| steps <1>1-<1>8 | R lines 40-66 | identical up to renaming; the end of step <1>7 (from "By p-pointwise") is in cu-pointwise, as the provenance says; the sentence "No spectral-type assertion..." is in cu-pointwise step <1>4 | - | none |
| remark Transfer | V lines 34-38 | agrees (change / free per step) | - | none |

Verdict: corrected (notation only).

## cu-pointwise: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a)-(c) | R §1 item 1, R line 60 end; V line 217 | none; the modulus bound in (a) is the one of p-pointwise (accepted), expanded by the transcriber (Reading) | - | none |
| steps <1>2-<1>4 | R line 60 | the report's sentences are quoted; the explicit forms after them are the transcriber's expansion, flagged in the remark Reading | C | left (see Unresolved 6) |

## cu-confinement: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (1) | R lines 71-76, V line 219-226 | none (alpha, Gamma, z, theta, S, U = 4M Gamma S(6h+1)+4); "mu z < 1" added to "theta > 0" (equivalent, step <1>5) | - | none |
| statement (b)-(d) | R lines 78-80, V line 227 | none (cube and graph ball of radius d-1; pure point; s = 3/4, theta = -log(b alpha), S = (1-b alpha)^{-1}, U = 4MS(bh+1)+4, h < (b c_s)^{-1/s}, b >= 2) | - | none |
| steps <1>1-<1>3, <1>7 | R lines 82-110 | identical up to renaming (`a` -> `o`, `Lambda_h`) | - | none |
| step <1>4, tables, algorithm | R lines 374-391, V lines 45-47 | all digits identical | - | none |
| steps <2>1-<2>5 (bridges) | R lines 100-106, V line 51 | identical; the displayed (4) adds "exp[sum b_n z^n] <= exp[mu z/(1-mu z)]" which is V's | - | none |
| step <1>5 | R line 76, V lines 43, 47 | transcriber's assembly (flagged in Reading (iii)); recomputed: correct | C | left, Unresolved 3 |
| step <1>8 and statement (d) | R line 80, 106; V line 227 | no separate proof in R; step is the transcriber's, flagged in Reading (vi) | C | left |
| remark Transfer | V lines 72-76 | agrees | - | none |
| remark Transfer, planar comparator (closed endpoint "11.249903") | V line 55 | V says "11.249902 fails" and gives the contraction 0.9999999458515...; 11.249903 is the threshold of z-threshold (same text there) | C | left |

## cu-rate: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, hypothesis (H) | R lines 116, V line 229 | the report's "assume (4.1) on hypercubic patches" and the referee's "use any parameters of statement 3 ..." written as a hypothesis with the two ranges of cu-confinement; flagged in Reading (ii) | C | left |
| statement (a), (b), (1) | R lines 118-127, V lines 229-243 | none (L, N, K, n, epsilon, Y, Z, u_0, the three errors, gamma, A_0 = 120*48^12, the digits) | - | none |
| statement (c): A_Y, A_Z, C_time | V lines 59-67 | none (b = 2D, D_theta renamed) | - | none |
| statement (c): C^half_time | V line 68 | V does not print the formula; the node's is a literal rendering ("same summation with p = 9D and coefficient D_theta A_Z ... add 2U ... maximum with u_0^gamma"), flagged in Reading (iii) | C | left, Unresolved 2 |
| `F` in "the constants of cu-gap" | - | reserved letter | C | corrected: `\mathsf F` |
| steps <1>1-<1>4 | R lines 129-135 | identical | - | none |
| step <1>5 | V lines 59-68 | identical | - | none |

## cu-diamond: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, (1), (2), (b) | R lines 139-152, V lines 92-95, 245-250 | none; D_b renamed E_b | - | none |
| (c), (d) | R line 191, V lines 96, 250 | none; (c) is the referee's "actual distance within D_b(h) of the leading value" | - | none |
| (e), step <1>4 | R lines 179-187 | identical to the display (6.3); not in V's statement 5 | B (scope) | left, Unresolved 1; quotation added to the review record |
| steps <1>1-<1>6, <2>1-<2>4 | R lines 154-191 | identical; step <1>1 is the transcriber's collection (Reading (ii)) | - | none |
| remark Check | V lines 92-95 | agrees | - | none |

## cu-structure: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (b), (c) | R lines 154, 193-197; V lines 82, 98, 252 | none | - | none |
| last paragraph of the statement ("and on Z^2 in the ranges of the planar nodes") | R line 116 (planar certificate in §5), V line 98 | V names "the stated cubic certificate or the all-D sufficient degree range"; the clause about Z^2 is not in V's wording; it is a statement of where (PP) holds, not a claim of the node | C | left, Unresolved 5 |
| steps <1>1-<1>4 | R lines 154, 193-197 | identical | - | none |

## cu-fixed-distance: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>7, first characters | R line 242 | the transcriber's placeholder `@@S 242 1-1@@` stood for the report's first sentences, which were missing | B | corrected: "Only d e_1 is at distance d in the half-space; cube escape has the 2D axial sites, each with a unique path." restored |
| step <1>7, "with step <1>1 at order m = d" | R lines 215, 242 | R: "use m = d+1 for both assertions" | C | corrected: m = d+1 (the report's choice) |
| statement (c), step <1>9, <1>10 (`F_a`, `F`) | V line 254 (kernel named F_a) | `F` is reserved (bridge-range law) | C | corrected: `\mathsf Y_a`, `\mathsf Y`, with the report's letters named in the statement and in Reading (iii) |
| statement (a) | R lines 226, 240; V line 254 | assembly of the n_x paths; flagged in Reading (iv) | C | left, Unresolved 7 |
| statements (b), (c), steps <1>1-<1>11 | R lines 201-242, 299-318; V line 254 | identical otherwise (L = 8(m+3), L = ceil(16(d+tau+4)), k_d, V_d(infinity) = 2^d f_d^step(0)/d, sqrt(pi)/2, cube x 2D) | - | none |

## cu-layer: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>4, "In (7.2)" | rename table: (1) is (7.2) | stale display number of the report | C | corrected: "In (1)" |
| step <1>5, parenthesis "(The report's count: ...)" | R line 242 | the parenthesis is the transcriber's, not the report's; labelled as the report's | C | corrected: "Spelled out by the transcriber from the definitions" |
| remark Check, "times the number of ... paths" | - | unfinished phrase | C | corrected (phrase removed; the formulas are unchanged and were recomputed) |
| statement (a)-(c), steps <1>1-<1>3 | R lines 209-211, 242, 400; V lines 117-119, 256-261 | none (multipliers 1+2(D-1)(d+1), 2D[1+2(D-1)(d+1)], 2D+8 binom(D,2), 2(D-1) binom(d+1,2)) | - | none |

## cu-rates: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), last sentence | V line 146 (repair), V line 263-267 (statement 9) | the sentence "for D >= 2 it is open (for the chain it is the theorem u-rate)" belongs to the referee's repair, which must be in the remark, not in the statement | C | corrected: "The equality r_- = r_+ at a fixed h is not asserted (see the remark Repair)" |
| `\kappa` = ceil(100 p_0) in steps <1>4-<1>6 | dictionary: kappa(tau) reserved, `\varkappa` for such an integer | reserved letter | C | corrected: `\varkappa`, named in Reading (iii) |
| statement (a), (b), (c) | R lines 248-253, 322-329; V lines 263-267 | none (digits identical; the range of (c) is read as Z^3, h <= h_0 for its first sentence) | - | left, Unresolved 8 |
| steps <1>1-<1>6, <1>7-<1>11 | R lines 255-359 | identical (all constants compared, see point 3) | - | none |
| remark Transfer | V lines 170-181 | the Unchecked row (a-abel-rate 5-6, a-bracket 1-4, t-rate (a)) is not a row of the table but is in the remark Not refereed | - | none |

## cu-cutoff: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), last sentence; dagrow | V line 185 ("obstructs the diagonal-cutoff proof of bounded **scalar** fixed observables") | "bounded fixed observables" (R's summary wording) | C | corrected: "bounded scalar fixed observables" in node and dagrow |
| statements (a)-(c), steps, remark Check | R lines 363-370, V lines 185, 269 | none | - | none |

## cu-far: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| remark Reading (iv) | V line 192 | the referee's sentence has no derivation; the node said "it is not re-derived" only | C | corrected: the sentence is quoted and said to have no derivation |
| statement, steps <1>1-<1>5, (1) | V lines 187-192 | identical (12 2^{N/2}(be)^{d+1}2^d h^{d+1} l^d; 6 2^{N/2}; 1+2Ml <= 2l; ratio 12 2^{N/2}(be)^{d+1} 4^d sqrt(d+1) h l, logarithm <= -2H_1) | - | none |

## cu-window: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (conjecture), premises (i)-(iii) | R line 407, V lines 194-196, 271 | none; F(z) is that of the dictionary (w-window) | - | none |
| remarks | V lines 194-205, 271 | quotations identical; the added lower bound V_d(infinity) >= 2^d/(3 d^{3/2}) (w-volume) is a citation, not an assertion | - | none |

## cu-open: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a)(1)-(7), (b)(1)-(3) | V line 273, R lines 404-414 | none; items 1 and 7 come from the node map (flagged); odds labelled subjective | - | none |

## Other files

| file | what | severity | action |
|---|---|---|---|
| `rename/cu.md` | display rows for cu-gap ((1) is the display of C, (2) is the report's (3.1)) and cu-rates ((2) is the report's (8.2)) were wrong or imprecise; new symbol rows for F, F_a, T, V, kappa; the sentence "F ... not reserved" removed | C | corrected |
| `dagrows/cu.md` | F -> 𝖥 (cu-gap), F_a -> 𝖸_a (cu-fixed-distance), "scalar" (cu-cutoff) | C | corrected |
| `reviews/cu-diamond.md`, `reviews/cu-far.md` | quotation of the referee's lines on (6.3) and on the ratio 1/2 | C | corrected (added) |
| NODEMAP, dag.md | still carry "F=qm4^m" (cu-gap in `dag.md`), "F_a" and "bounded fixed observables" wording (cu-cutoff row of NODEMAP) | C | not touched (not mine); regenerate `dag.md` from `dagrows` |

## Unresolved

1. **cu-diamond part (e), display (6.3) (statement of an accepted node).** The wording of accepted statement 5 does not contain it. The referee verifies
   it in V §3 line 88 (quoted in `reviews/cu-diamond.md`), §4 line 113 and §6 line 194, but prints only the Lipschitz bound, the factor
   h^{s/2} sqrt((2bh^{L/2})(bN_L)(2c_s)) and the consequences, not the whole display. The node says in Reading (iv) that it is not in the wording of
   statement 5. Owner: decide whether (e) stays in the statement of an accepted node or moves to a remark; cu-fixed-distance, cu-rates and cu-window cite it.
2. **cu-rate (c), the formula C^half_time.** Inside the statement of an accepted node; the referee gives it only in words (V line 68). Exact text of the node:
   "C^half_time = max{u_0^gamma, w_theta A_Z (1+log 2+9D/gamma)^{9D}/(1-2^{-gamma}) + 2U}". I checked that it follows from the referee's sentences
   (N <= w_theta W^D, p = 9D, the tail 2U e^{-theta L/2} <= 2U (2u)^{-4}); it is not the referee's printed formula.
3. **cu-confinement step <1>5.** Exact text: "By step <1>3 alpha is nondecreasing in h on (0,h_0], and at the endpoint mu alpha(h_0) is below 0.999999978 (step <1>4,
   'the endpoint contraction'). Hence mu alpha(h) < 1, so mu z = sqrt(mu alpha) < 1 and z/alpha = (mu alpha)^{-1/2} > 1, that is theta > 0, and S < infinity."
   R and V never say that the "contraction" is mu alpha(h_0); R line 380 ("mu c_s h_0^s Lambda < 1") and the numbers (recomputed above to 16 digits) make it so.
   The step is elementary, but it is neither in R nor in V.
4. Notation, inherited from the report and left: `Gamma` is the graph (cu-structure, cu-diamond), the Euler gamma function (c_s, step <2>2 of cu-confinement)
   and the scalar c_s h^s/alpha (cu-confinement, cu-rates) within single nodes (cu-confinement, cu-diamond); `U` (cu-confinement, plain) and `U_d`; `t'`
   (cu-confinement, cu-diamond) next to the reserved `t`; `xi_x` in cu-confinement step <1>1 next to the reserved `xi`; `H_+`, `H_1` next to `H`;
   `A_0`, `A_Y`, `A_Z` next to `A`. None is a reserved symbol with the same letter and no subscript except as listed; I renamed only the clear cases (F, T, V, kappa, F_a).
5. cu-structure, last paragraph of the statement, "(and on Z^2 in the ranges of the planar nodes)": a statement of where (PP) is known, not in V's wording of statement 6
   (V line 252 names the cubic certificate and the all-D degree range). Left; the owner may delete the clause.
6. cu-pointwise steps <1>2-<1>4: the explicit forms after the quoted sentences are the transcriber's expansion (flagged); the modulus bound of (a) is that of p-pointwise,
   not of R or V.
7. cu-fixed-distance (a): "Pi_xo = Theta_a [n_x C_a(infinity) + o(1)]" is the transcriber's assembly of R steps 3, 6 and V's "each shortest path to a fixed landing gives this same
   static coefficient"; flagged in Reading (iv); correct as an assembly, not printed by R or V in this form. n_x being the multinomial coefficient is the transcriber's.
8. cu-rates (c): the first sentence is for Z^3, 0 < h <= 1/26.644219 only; V says "in the confinement regime of §4", which also contains the unsigned all-D range. The reading is
   weaker than V, hence safe; the owner may widen it (the proof of step <1>11 uses only the response tail Gamma S e^{-theta L} and the bound c_s S, which cu-confinement (d) also supplies).
9. cu-far: the ratio 1/2 of the geometric series is the referee's assertion without a derivation (V line 192, quoted in `reviews/cu-far.md`).
10. `dag.md` and `NODEMAP.md` carry the old letters F (cu-gap), F_a (cu-fixed-distance) and the old wording of cu-cutoff; regenerate `dag.md` from `dagrows/cu.md` and adjust the NODEMAP text if wanted.

## Counts

Displays, formulas and tabulated numbers compared: about 250 (cu-gap 14, cu-pointwise 6, cu-confinement 45 including the certificate table and the interval, cu-rate 22,
cu-diamond 24, cu-structure 8, cu-fixed-distance 28, cu-layer 18 including the enumeration table, cu-rates 55, cu-cutoff 10, cu-far 14, cu-window 8, cu-open 10).
Corrections: A 0, B 1 (cu-fixed-distance, the placeholder `@@S 242 1-1@@` in step <1>7, the omitted first sentences of the report's step), C 19
(cu-gap 2 notation, cu-rate 1, cu-fixed-distance 2 (the order m, the letter F) plus the remark, cu-layer 3, cu-rates 2 (the letter kappa, the repair sentence), cu-cutoff 1, cu-far 1,
rename 3 (two display rows, one table of symbols), dagrows 1 file (3 rows), reviews 2). No class A in any statement.
After the corrections `nodes/test.sh cu` prints COMPILED (58 pages, no missing character, no overfull box wider than 5 pt; the only message under "undefined references/commands" is the font-shape
warning `TU/Commissioner-var.ttf(5)/b/n` that every prefix prints); `tools/dag.py check` reports no error on a cu row.

## Owner's decisions, 2026-12-05

1. cu-diamond (e) stays in the statement: the referee verifies display (6.3) at three places (REVIEW25 §3, §4, §6), and the
   Reading remark of the node says that the wording of accepted statement 5 does not contain it. The one later use outside
   the cu nodes (REVIEW31 §4 step 6) rederives the instance it needs.
2. cu-rate (c): the formula stays; a remark "Reading; owner's note" says that it is the transcriber's rendering of the
   referee's words and has not been read by a referee as printed.
3. cu-confinement step 5: a remark "Reading; owner's note" says that the step is the transcriber's.
4. Notation left as it is (inherited from the report; no reserved symbol is involved without a subscript).
5. cu-structure: the clause "(and on Z^2 in the ranges of the planar nodes)" deleted from the statement.
6., 7. Left; both are flagged in Reading remarks of the nodes.
8. cu-rates (c) left in the narrower reading.
9. cu-far: a remark records that REVIEW31 §3.1 derives the ratio 1/2 that REVIEW25 asserts.
10. NODEMAP wording of cu-cutoff adjusted; dag.md regenerated.
Also: owner's remarks "Later result" added to cu-window and cu-open (REPORT31; statements and statuses unchanged).

## After REVIEW_T3 (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T3.md` treats some of the unresolved items of this audit and the owner's decisions 2 and 3. Statuses are unchanged. The node files were not changed in mathematics.

| audit item | REVIEW_T3 item | verdict | what was changed, in which node file |
|---|---|---|---|
| Unresolved 2 and owner's decision 2: cu-rate (c), the formula C^half_time | C1 | CORRECT | `nodes/cu-rate.tex`: sentence added to the owner's remark "Reading; owner's note" (marked as superseding its last sentence) |
| Unresolved 3 and owner's decision 3: cu-confinement step 1.5 (theta > 0 from the endpoint contraction) | C2 | CORRECT | `nodes/cu-confinement.tex`: sentence added to the owner's remark "Reading; owner's note" |
| Unresolved 6: cu-pointwise steps 1.2 to 1.4, the transcriber's expansion | C3 | CORRECT | `nodes/cu-pointwise.tex`: sentence added to the remark Reading |
| Unresolved 7: cu-fixed-distance (a), the assembly of the shortest paths and n_x | C3 | CORRECT | `nodes/cu-fixed-distance.tex`: sentence added to the remark Reading |
| Unresolved 1: cu-diamond (e), display (6.3) (= display (4) of the node) | C3 (in part) | the referee verifies the use of the approximation of `cu-diamond` (e), display (4), in `cu-fixed-distance` (error o(Theta_a) in a fixed cube); he does not treat whether (e) belongs in the statement of an accepted node | none |

Still unresolved (not treated by any item of REVIEW_T3): item 1 as to the placement of (e) in the statement (the owner decided it stays); item 4 (notation); item 5 (clause already deleted by the owner); item 8 (cu-rates (c), range); item 9 (cu-far, the ratio 1/2); item 10 (NODEMAP wording).
