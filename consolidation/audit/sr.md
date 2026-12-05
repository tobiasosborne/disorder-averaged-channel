# Audit of prefix sr (REPORT28, REVIEW28): joining at a real energy and the spatial rate of the plateau

Method: each statement, display and proof step of the ten nodes was compared with REPORT28 and REVIEW28 (both read in full) through `consolidation/rename/sr.md`; the constants and the exact rational numbers of `sr-coupling` were compared digit by digit with REVIEW28 line 35; the review records were compared with REVIEW28 (line numbers checked against the file); every `\nref` was checked against the cited node's own statement (r-upper, r-floor, r-enclosure, r-joining, r-variational, b-upper, b-inputs, b-shell, b-walk, y-certified, s-remainder, h-spatial, g-marked, q-confinement, q-lattice, q-abel, q-rate, a-width, plus r-seam, u-rate, u-obstruction for the remarks). Dependency lists were compared by script (head against the `\nref` of statement and proof, remarks excluded): all ten agree, and agree with `consolidation/dagrows/sr.md`.

## The points of the brief

**(a) criterion, pointwise, width.** In `sr-criterion` the hypothesis (8) is displayed as "Hypothesis (8) (not proved ...)", the statement says "the implications only; the conclusions of (a) are not asserted unconditionally", and the remark ends "The conclusion of (a) must not be used elsewhere as a result". `sr-pointwise` and `sr-width` (b2) do the same ("not proved", "the statement is the implication only"; Not proved remarks; `sr-width` Scope: "nothing else in the record may use the conclusion of (b2)"). The conclusions (existence of the rate, the bound r_+ <= -k^{-1} log Q_k + 2(C+log 2048)/sqrt(k), the pointwise rate and infimum formula, the ordered width limit) appear elsewhere only (i) in `sr-pointwise`, which uses `sr-criterion` (a), (b) inside its own implication (conditional on its own hypothesis, whose integral gives (1^inf)), (ii) in `sr-open`, which lists them as open with the author's odds, (iii) in remarks of `sr-coupling`, `sr-resampling`, `sr-quarter`, `sr-strips`, `sr-window`, always as "open" or "not claimed". `sr-quarter` states r_- >= min_I gamma, a proved one-sided bound that asserts no existence of a rate. `sr-strips` asserts the existence of r_W(h) for each fixed width (`q-rate`), not of the lattice rate. No dag row (`consolidation/dagrows/sr.md`, and the rows in `dag.md`) states a conclusion as a fact: the rows of sr-criterion, sr-pointwise, sr-width begin "Criterion. Hypothesis ..., not proved" or "(b) Hypothesis (16), not proved", and the sr-open row is "Open: ...". One clause in `sr-width` (a)(iv), "nor that the ordered limits agree", was not in the report or in the accepted statement 9 ("do not imply a lattice rate"); removed (C).

**(b) sr-window repair.** The repair (K = 4n^2 equal bins of length n^{-2} instead of K = n^2, probability >= 8^{-b}(4n^2)^{1-b}) is applied in the statement (e), display (6), and in proof step 8 (sum of p_k^b >= K^{1-b}(sum p_k)^b with sum p_k >= 1/8, K = 4n^2) and recorded in the Repair remark; REVIEW28 line 62 and accepted statement 2 (line 225) agree. The other constants that involve the bin count: none depend on K except (6); the constant 1/8 = (Q_n/4)/(2Q_n) is the referee's. The independent plateau-weighted laws are specified in (e). The dag row and NODEMAP row say 4n^2 and 8^{-b}(4n^2)^{1-b}. No `K = n^2` remains.

**(c) sr-coupling.** The statement is about finite matrices (two-row rectangles of 2n columns, n >= 2); the Scope remark calls the rectangle "a counterexample to a claim of uniformity over samples and rectangles, not evidence for an asymptotic law on the lattice (rule 5)", says that the refutation concerns the mechanism of `sr-resampling` (1), not (J) and not either annealed comparison, and that the size carries no inference about the lattice rate. Numbers: author's example h = 2/5, E = 0: t_L = t_R = 128/315, top potentials 754/19845 and 142/315, g = 0, with h/20 added g = -7938/389755; referee's example h = 3/7, E = 2/9, detunings 4h, 5h / 6h, 7h, magnitudes 60/133 and 18/41, scaled top potentials 29021/98154 and 2950/2583, g = 0, with h/20 added g = -2337/53347. All identical, digit by digit, to REVIEW28 line 35. The node draws no asymptotic conclusion. The bound pi M^2 |g| = |g|/2 is the report's and the referee's. The report's step 4 has no numbers; they come from REVIEW28 (the node marks them as the author's and the referee's, and the "Check" remark says so).

**(d) sr-bond and sr-resampling.** Single bond: (2h/5) e^{-17h^2/8}, every h > 0, every real E, uniform in the rectangles; U + 4V <= 5UV, r^2 + r^{-2} <= 17/4 on [1,2], pairing of +-r, interval of length one. Resampling: 1/(40 * 16^4) = (1/2)(1/16^4)(1/20), every h > 0; radii removed: 4/15 and 1/8, retained 73/120 > 1/2; denominator <= r^2(1+r^2)(U+V) <= 20(U+V). All identical to REPORT28 lines 44-58, REVIEW28 lines 27, 31, 226, 227. The geometry is as in the sources: a in the left rectangle, S in the right; sr-bond has exactly one cross-bond; sr-resampling has all edges. One remark added (C): the continuous versions of the densities used for the "every E" statement are the referee's (sample-mean smoothing applies to the finite graphs of REVIEW28 section 1), while `sr-window` (c) is written for the box and for l >= 10^7.

**(e) sr-quarter.** Range 0 < h < 1/64 for (a) to (c); (d), (e) at l >= 10^7. gamma(E) = lim -n^{-1} log F_n(E) with F_n the supremum over finite deterministic induced graphs of E|G_ab|^{1/4}, b_1 - a_1 = n. Conclusion r_- >= min_I gamma > 0, I = [-2,2] in sigma-units (K = 2 in (13)). The bound Q_n <= 64 M h^{1/4} N e^{-(g_I - epsilon)(n-1)} is in REVIEW28 line 161 only (REPORT28 line 204 says only that Q_n/4 <= int_I q_n lets N drop from the exponent). The node gave it without attribution; now marked "the referee's, REVIEW28 section 4 step 6" (C, corrected). The factor 64 = 4 * 4 * 4 (Q_n <= 4 int_I q_n, int_I q_n <= |I| max q_n, q_n <= 4 M h^{1/4} N sup F) is consistent.

**(f) sr-strips.** REVIEW28 accepted statement 8 (line 231): "For every l >= 1024, every finite width W >= 1, and every launch row, the plateau rate lies in [-log b_* - 20 varsigma/(m+2), -log b_* + 12 varsigma/l], m = floor(l/1024). The finite-distance plateau upper bound uses C_+ ...; the strip Abel lower bound at zeta/2 uses the c_- there. The same interval contains r_-, r_+, r^A_0." Compared clause by clause: range l >= 1024 equal; W >= 1 and every launch row (open edge, W = 1) equal; interval equal and identical to `r-enclosure` (d) (3) (checked: same endpoints, same m, same 12 varsigma/l); "the same interval contains r_-, r_+, r^A_0" equal, cited as `r-enclosure` (d). The node adds (a) and (b), the finite-distance bounds, with exactly the constants of REVIEW28 section 5 (C_+, c_-, B_-) and states them for every d >= 1 and every W and a; this is the referee's own "explicit constants independent of both W and a" (line 194): equal, not stronger. The restriction of (a) "to the clipped box (any size) and the infinite strip" is not stronger than REVIEW28 lines 171-175 (Q^box_{W,d}(infty) for the finite clipped strip, then Q_{W,d}(infty) by q-confinement (b), (d)); it is the same two cases; weaker only in not naming a statement for a non-clipped finite strip. The use of the certified range h <= 20/237 (true at l >= 1024) and the exclusion of the all-disorder q-confinement (a) are the referee's and marked. The geometry part (steps 1.2, 1.3) is the referee's (marked "referee's argument for uniformity in W and in the launch row; the report's text is shorter", which is true: REPORT28 lines 233-235 give the shell counts and the bounds, REVIEW28 lines 177-181 give the cofactor, gradient, chart and b_1 estimates).

**(g) Departures from NODEMAP.** (i) `sr-criterion` also holds the first paragraph of step 6 (the finite-square/lattice transfer): it is inside REVIEW28 accepted statement 1 ("The same hypothesis can be posed for the lattice density by allowing the threshold n_1 and increasing C by log(16 * 4^5 * 49) + 4 in the transfer"), is stated with its inequality chain in REPORT28 lines 142-147 and derived in REVIEW28 lines 111-115; the node's proof step 5 reproduces both. (ii) `sr-width` (b) includes (b1), |Q_{W,n}/Q_n - 1| <= e^{-n}: it is REPORT28 line 241 ("REPORT21 (16) and the floor give ...") and REVIEW28 line 200, inside the verdict on item 9 ("section 7 steps 4-5") and inside accepted statement 9 through "uses q-lattice (a), q-confinement (b)-(d)"; the report states it with a one-line justification, the referee with the inputs, and the node derives it from `q-lattice` (a) first line and `q-confinement` (c) (checked against both nodes). Both are inside an accepted statement and proved as transcribed.

**(h) Citations.** See the table below. The two inferences flagged by the transcriber check out: `b-upper` (b) is the two-cut expansion (statement of b-upper, at l >= e^{10000} and radius m; r-upper's step 7 itself uses it "at every integer radius" and the referee names it, REVIEW28 line 39); `y-certified` (c) gives Q_d(t) <= D_d Q_d(infty), Q_d(infty) >= Q^A_d(eta)/D_d for 0 < h <= 20/237 and every eta > 0, and (d) opens "Using D_d <= 128 d^2": exactly the comparison D_n <= 128 n^2 that is used.

| cited | part used | range of the cited node | use in sr | verdict |
|---|---|---|---|---|
| r-upper (a) | l^{-25} b_*^{k_1}, |E| > 2, box radius k_1 = floor(l/(100 varsigma)) | l >= 10^7 | sr-window step 1 (j = k_1), same range | agrees |
| r-upper step 7 | two-cut contraction, weight changed | l >= 1024 (l >= 10^7 for this step) | sr-window step 1, sr-strips step 2.1 | agrees; multiplier 1152 l^{-21} and 1152 l^{-10} as in r-upper step 7 |
| r-upper (c), Upsilon_*, C_+, theta | (1) | l >= 1024 | sr-strips (a) | formulas identical (C_+ = 2 + 8 M h^s Upsilon_* e^theta (4h + sqrt(2 theta))) |
| r-floor (1), (2) | c_-, B_-, floor c_- B_-^d >= c_- b_*^d e^{-12 varsigma d/l} | l >= 128 (the case l >= 1024) | sr-window step 3, sr-strips (b) | identical constants |
| r-enclosure (d) | (3) enclosure | l >= 1024 | sr-strips (c) | identical interval |
| r-joining (b) | hypothesis (2) of (J) | 0 < h <= 20/237 | sr-criterion (c) | identical: Q_{i+j} >= (2+i+j)^{-C} Q_i Q_j, i, j >= 1; r-joining says "hypothesis, not proved" |
| r-variational (a), (c) | positivity; d_1 at eta = 1/2; static comparison with the same threshold | 0 < h <= 20/237 | sr-window steps 3, 4 | agrees; "its static comparison has the same threshold" is REPORT28 line 89 |
| b-upper (b) | two-cut expansion | stated at l >= e^{10000}, radius m | sr-window step 1 (identification is the referee's, marked) | accepted; range wider than the statement, as in r-upper step 7 (Unresolved 2) |
| b-inputs (a), (b), (c) | path bound; root formula; h < 1/64 constants | (c): 0 < h < 1/64 | sr-quarter, sr-window, sr-bond | agrees; (a) states c_s <= 1 + 2M/(1-s); for s = 1/2 the report uses c_{1/2} < 2 which is (c) (Unresolved 3) |
| b-shell (b), b-walk (b)-(f) | Neumann/deletion and chart bounds | stated at l >= e^{10000}, other parameters | sr-strips steps 1.3 | used as in r-floor, through the bounds only (REVIEW28 line 179, 181); Unresolved 2 |
| y-certified (c), (d) | D_d <= 128 d^2 | 0 < h <= 20/237 | sr-window step 3 | agrees |
| s-remainder (c)-(e) | comparison (d), Lipschitz (e), at s = 1/2 | any h with X < infty | sr-window step 5 | agrees; e_L recomputed from C_h h^{1/4} sqrt(2 D_L (8L+4) c_{1/2} X) with c_{1/2} < 2, X <= 1/(1-z_h), D_L <= z_h^L/(1-z_h): gives (7a) |
| h-spatial (c) | pure point root measure, h <= 20/237 | sigma/J >= 11.85 | sr-window step 6 | agrees |
| g-marked (b) | measure (2) with |g| rho rho / D(r) | any finite patch | sr-bond, sr-resampling, sr-coupling | agrees (D(r) = ||p + r z||^2) |
| q-confinement (b), (c), (d); (3), (4), (5) | certified confinement, floor, static comparison | h <= 20/237, m_0 = 1 | sr-strips step 2.3, sr-width (b1) | agrees; REPORT21 (10), (11), (12), (16) = q-confinement (3), (4), (5), q-lattice (1) (rename/q.md) |
| q-lattice (a) | |Q_W - Q_lat| <= 2 C e^{-beta L/8}, 1 <= L <= b_edge | h <= 20/237 | sr-width (b1) | agrees; b_edge = ceil(W/2) - 1 for the centred row |
| q-lattice (c) | older strong-disorder bracket, l >= e^{10000} | | sr-strips remark/step 1.2 | comparison only; numbers (2000 varsigma^2 + 16)/sqrt(l) agree |
| q-abel, q-rate (b), (d) | rate exists for every row; r_W = inf_eta r^A_W | every W, h > 0 | sr-strips step 1.4 | agrees |
| a-abel-rate, a-width | (d), (e); (a), (d) | | sr-open (3) | agrees (rate form of y-certified (d4)) |
| r-seam, u-rate, u-obstruction | remarks only | | | named in remarks, consistent with REPORT28 section 9 |

## sr-bond: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (b); steps 1.1 to 1.4; displays (1), (2), (3) | REPORT28 lines 5, 30-49; REVIEW28 lines 23-29, 226 | identical (constants, ranges, pairing of +-r, factor hXY/(U+r^2 V)) | none | faithful |
| step 1.4, "everywhere" statement via continuous versions of sr-window (3) | REPORT28 line 58 (last sentences); REVIEW28 line 27, 55 | sr-window (c) is written for the box and l >= 10^7; the node is at every h > 0; the extension is the report's and the referee's remark | C | corrected (remark Reading) and listed |
| dependencies | head and dag row | g-marked, b-inputs, sr-window: used in statement and proof | none | faithful |

## sr-resampling: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, display (1); steps 1.1 to 1.6 | REPORT28 lines 51-58; REVIEW28 lines 31, 227 | identical (1/(40 * 16^4), 4/15, 1/8, 73/120, 20(U+V), 16^4); Fatou step identical | none | faithful |
| step 1.6 continuous version | as above | same remark as sr-bond | C | corrected (remark Reading) |

## sr-coupling: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (b), (c); steps 1.1 to 1.4 | REPORT28 lines 60-62; REVIEW28 lines 33-35, 228 | identical (8h, t_L, t_R >= h, v_{c_2} = s_R + h, v_{c_1} = s_L + (h^2 - t_L t_R)/h, det = -t_L t_R, g = 0, g'(0) = -h^2/(t_L t_R), pi M^2 |g| = |g|/2) | none | faithful |
| Check remark, the nine rational numbers | REVIEW28 line 35 | identical digit by digit | none | faithful |
| review record, quotation of the script's output line | REVIEW28 lines 213-218 | the string "All rational calculations and shell-count checks passed" is printed by the script check_exact.py (line 98), not quoted in REVIEW28 | C | corrected (reviews/sr-coupling.md) |

## sr-window: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| notation, (1) n_0, (2) B, Upsilon, (3), (4) e_L, (5) n_1, v_n | REPORT28 lines 66-117; REVIEW28 lines 39-76, 225 | identical up to the renamings (H -> Upsilon, t -> vartheta) | none | faithful |
| (e), (6), step 8 | REPORT28 line 96 (K = n^2); REVIEW28 line 62, 225 (K = 4n^2, 8^{-b}(4n^2)^{1-b}) | repair applied and recorded | none | faithful |
| step 1, identification of the cuts, inputs of step 3 | REVIEW28 lines 39, 53 | marked as the referee's | none | faithful |
| (c) "0 < h < 1/64" under the standing l >= 10^7 | REVIEW28 line 225 | the node is narrower (l >= 10^7) than the continuous-version statement (any h for the box) | C | left, see below (weaker, harmless) |

## sr-criterion: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| hypothesis (1), (a), (b), (c), (d); steps 1.1 to 1.8 | REPORT28 lines 121-147; REVIEW28 lines 80-122, 224 | identical (e^{-C sqrt n}, 2048 = 2 * 4^5, D/(2 sqrt v), 2D/sqrt(k), 288 n^4 (5n)^{2 C_J}, C = log 288 + 4 + 2 C_J (1 + log 5), C' = log(16 * 4^5 * 49) + 4, 19/10 and 21/10) | none | faithful |
| (d)(ii) liminf 19/10, limsup 21/10 | REPORT28 line 137 ("distinct rates"); REVIEW28 line 101 | values computed by the transcriber (sin = +-1 at 2^{j +- 1/4}); consistent | C | left, see below |
| hypothesis labelled not proved; "implications only" | REPORT28 line 121; REVIEW28 lines 124, 224 | present | none | faithful |

## sr-pointwise: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| hypothesis, statement, steps 1.1 to 1.4 | REPORT28 lines 149-151; REVIEW28 lines 117-122, 230 | identical (one C, one n_*, uniform in E; extended sense; r <= r(E); Q_k/16; infimum not attained) | none | faithful |

## sr-quarter: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (e), displays (1) to (7), steps 1.1 to 1.7 | REPORT28 lines 155-218; REVIEW28 lines 126-165, 229 | identical (z_0, z_1, C_1, p_*, A_0, B_0, K_1, D_0, h^{2s'} = h^{1/2}, 6, 5 D_0 sqrt(v), 3 D_0/sqrt(k)) | none | faithful |
| step 1.6, bound Q_n <= 64 M h^{1/4} N e^{-(g_I - eps)(n-1)} | REVIEW28 line 161 only | given without attribution | C | corrected (marked as the referee's) |

## sr-strips: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (b), (c); steps 1.1 to 1.4 | REPORT28 lines 224-235; REVIEW28 lines 169-194, 231 | equal in range, quantifiers and constants; (a), (b) are the referee's explicit intermediate results; not stronger | none | faithful |

## sr-width: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a)(iv), final sentence "nor that the ordered limits agree" | REPORT28 line 10; REVIEW28 line 237 ("do not imply a lattice rate") | clause not in either source | C | corrected (removed) |
| (a)(i) to (iv), (b1), (b2), L(n), (16); steps 1.1 to 1.5 | REPORT28 lines 237-249; REVIEW28 lines 196-209, 237 | identical (N_j = 2^{2^j}, e^{-aW}, 2 e^{-n}/n, 8/beta, 2 log B_h + 1) | none | faithful |
| reading: slope a on odd blocks, centred row ceil(W/2) | | transcriber's readings, marked, not strengthening | none | faithful |

## sr-open: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| items (1) to (4); odds 60%, 75%, 50%, 60% | REPORT28 lines 261-268; REVIEW28 lines 124, 239 | identical; labelled the author's, not assessed by the referee | none | faithful |

## Corrections made

| file | what | source location |
|---|---|---|
| nodes/sr-quarter.tex, proof step 1.6 | the explicit bound Q_n <= 64 M h^{1/4} N e^{...} is marked as the referee's | REVIEW28 line 161 (REPORT28 line 204 has no such display) |
| nodes/sr-width.tex, statement (a)(iv) | removed "nor that the ordered limits agree" | REPORT28 line 10, REVIEW28 line 237 |
| nodes/sr-bond.tex, remark Reading | added: the continuous versions on rectangles and the joined graph rest on the referee's statement that the smoothing applies to finite graphs; sr-window (c) is stated for the box at l >= 10^7 | REVIEW28 line 55; REPORT28 line 58 |
| nodes/sr-resampling.tex, remark Reading | same, pointing to sr-bond | same |
| reviews/sr-coupling.md, Checked | the string printed by the script is no longer given as REVIEW28's text | REVIEW28 lines 213-218; check_exact.py line 98 |

## Unresolved

1. `sr-window` (c): the continuous version (3) is stated at 0 < h < 1/64 inside the standing hypothesis l >= 10^7, for the box only. `sr-bond` and `sr-resampling` use the same smoothing at every h > 0 on rectangles and on the joined graph, on the authority of REPORT28 line 58 and REVIEW28 line 55. Noted in the Reading remarks; no change to a statement (the proof of (3) uses no property of h and of the graph, but that is not written in the node).
2. `sr-window` step 1 and `sr-strips` steps 2.1, 1.3 cite `b-upper` (b), `b-shell` (b), `b-walk` (b)-(f), whose statements are at l >= e^{10000} (other parameters); the use is of their proofs at the parameters of `r-upper` and `r-floor` (as those nodes themselves do, with the Reading remark of r-upper). The identification of the cuts with b-upper (b) is the referee's (REVIEW28 line 39). Left as the sources have it.
3. `b-inputs` (a) states c_s <= 1 + 2M/(1-s) (2.6 at s = 1/2); `sr-quarter` step 1.1 uses the single-site cost c_{1/2} < 2 (REPORT28 line 162, "<2"), which is `b-inputs` (c) (c_{1/2} = E|v|^{-1/2} < 2) and `s-remainder` (a). The node cites (a) and (c) as the report does; whether the conditional cost of (a) is bounded by c_{1/2} (the supremum over shifts of E|v - xi|^{-s} is attained at xi = 0) is not argued in the sources. Not changed.
4. `sr-criterion` (d)(ii): the values 19/10 and 21/10 for liminf and limsup of L_n/n are computed by the transcriber from sin(2 pi log_2 n) = +-1 along n near 2^{j +- 1/4}; the sources say only "distinct rates". Left (harmless, consistent).
5. `sr-window` (e): the node's "K" for bins and `sr-quarter`'s band half-width "K" never meet (different nodes); noted in rename/sr.md.

## Counts

Displays compared: sr-bond 3 (+ the factor c(h)), sr-resampling 1 (+ the constants 4/15, 1/8, 73/120, 20), sr-coupling 1 (+ 9 exact rationals and the Schur data), sr-window 8 ((1) to (7b) incl. (6)), sr-criterion 2 (+ 7 constants), sr-pointwise 2, sr-quarter 12 ((9) to (14), (10), (12), the inequality of step 4, (7a) etc. of the references), sr-strips 1 (+ C_+, c_-, B_-, b_1, chi_k), sr-width 3 ((16), L(n), the example), sr-open 4 items: about 55 displays and families of constants.

Corrections: severity A 0; severity B 0; severity C 5 (sr-quarter step 1.6 attribution; sr-width (a)(iv) clause; sr-bond and sr-resampling readings; reviews/sr-coupling quotation). Left: 5 notes (Unresolved), all severity C.

## Owner's decisions, 2026-12-05

1., 2. Left: the uses are of proofs at other parameters, on the referee's authority, and the Reading remarks say so.
3. A remark "The single-site cost; owner's note" added to sr-quarter: the constant c_{1/2} = E|v|^{-1/2} < 2 at real
   energy is not what b-inputs (a) states (c_s <= 1 + 2M/(1-s)); s-remainder (a) states it at complex energy. The step
   goes to a referee with the other transcriber's and unargued steps of the third campaign (REVIEW_T3).
4. Left: the two values are the transcriber's and are marked; they illustrate "distinct rates" and are not used.
5. Left.

## After REVIEW_T3 (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T3.md` treats the unresolved items of this audit and the owner's decision 3. Statuses are unchanged. The repaired node files have not been refereed again.

| audit item | REVIEW_T3 item | verdict | what was changed, in which node file |
|---|---|---|---|
| Unresolved 1: sr-window (c) continuous version used at every h > 0 in sr-bond and sr-resampling | B2 | CORRECT (finite-volume smoothing lemma, independent of h and of the graph) | `nodes/sr-bond.tex`, `nodes/sr-resampling.tex`: sentence added to the remark Reading |
| Unresolved 2: sr-window step 1 and sr-strips steps 2.1, 1.3 cite b-upper (b), b-shell (b), b-walk (b)-(f) at other parameters | B4 | CORRECT (the reduced thresholds are proved through r-upper (a), (b) and r-floor; the original statement thresholds do not enter) | `nodes/sr-window.tex`: remark "Supplemental referee report" added; `nodes/sr-strips.tex`: sentence added to the remark Reading |
| Unresolved 3 and owner's decision 3: sr-quarter step 1.1, single-site cost c_{1/2} < 2 at real energy | B1 | CORRECT AFTER REPAIR | `nodes/sr-quarter.tex`: the proof of step 1.1.1 replaced by the referee's block (cites `s-remainder`); `s-remainder` added to the node head and to the "depends on" cell of the row in `consolidation/dagrows/sr.md`; the owner's remark updated (it now says that B1 examined the passage and that the step carries the referee's proof) |
| Unresolved 4: sr-criterion (d)(ii), the values 19/10 and 21/10 | B3 | CORRECT | `nodes/sr-criterion.tex`: sentence added to the remark Reading |
| Unresolved 5: notation K in sr-window (e) and sr-quarter | none | | none |

Still unresolved: item 5 (notation, noted in `consolidation/rename/sr.md`; the owner left it) is not treated by any item of REVIEW_T3.
