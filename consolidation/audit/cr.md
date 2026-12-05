# Audit of prefix cr (REPORT34, REVIEW34): finite-distance bounds for the Gaussian chain

Method: the seven nodes `nodes/cr-*.tex`, the seven review records, `consolidation/rename/cr.md` and `consolidation/dagrows/cr.md` were compared with REPORT34 and REVIEW34 (both read in full; line numbers are those of REVIEW34 as printed by `cat -n`). Every display, constant, exponent and range of the statements was compared by eye, and a token script compared every power of H, L, 10^k, every factorial and every integer of three or more digits of REPORT34 with the node text (after the renamings): the only tokens of the report not found in the nodes were the renamed ones (R to R_c, B^{20} in sans-serif) and the example `100 H^{1000} <= L^{1/100}` of REPORT34 section 2 (restored, see B1). The imported constants of (A) were opened in `ch-crossing`, `ch-leads`, `ch-local`, `ch-shear`, `v-bridge`, `u-transfer`. The certificate files were read: `theory/large_t/scratch34/certify.py`, `theory/large_t/review34_scratch/{independent.py, independent.out, author_certificate.out, arithmetic.py, author_check.out}`.

## The points of the brief

**(1) Display (A) and the onset (cr-abel).** L_d = (d-1)^{1/10000}, error L_d^{-1/2} = (d-1)^{-1/20000}, d_1(h,p,P) = 2 + ceil(H^{10^12}) + d_0(h,1/2), L >= H^{10^8} at m >= d-1, A = min(1, p sqrt v/8), U = 8(1+P)(1+sqrt v): all identical to REPORT34 section 2 (A) and REVIEW34 line 184. The list of H: the first bullet of the report (16 numbers: h, 1/h, 1/p, P, 1/A, U, v, 1/v, K, 1/c, 1/b, (1-b_sharp)^{-1}, (1-q)^{-1}, 1/gamma_flat, 1/c_h, c_h) and the second (19 numbers: B, D, G, V, C_*, L, L_c, upsilon_h, C_5, L_9, C_b, C_F, C_A, C_2, C_3, C_4, k_1, W_c-hat, C_tr-hat) are in the node's bullets one for one (checked by counting: 16 + 19); the integral of h rho((h|a|-1)_+)(2+|a|)^4 and the product (1 + A^{-1} + U + 1/v + v)^{20}[1 + sum (1+j)^8 exp{-pi^2 v j^2/(8U^2)}] are identical. Where each constant is defined (opened): K, gamma_flat (= min(1/4, h rho(1+h)/2)), V, C_* in `ch-crossing` (1); c_E = (1-m_*^2)/(256 h^2) int_{|k|<=h/K} k^2 |phi-hat|^2 dk, displayed after (2) there (it is not the c = epsilon/A_0 of (1): the node says so); d_0(h,f) in (2), with d_0(h,1/2) used in (3); B, D in `v-bridge` (1); b_sharp, q, L, L_c, upsilon_h in `ch-leads` (1) to (3) (the node's "(1)--(3)" is right: b_sharp and q in (1), U in (2), L, L_c, upsilon_h in (3)); G_r, L_9, C_b, C_F, k_1, C_A, C_2, C_3, C_4 in `ch-local` (3), W_c-hat and C_tr-hat through (2) and the paragraph after it (hatted constants at energy E); C_5 in `ch-shear` (3); c_h in `ch-plateau` (6). The transcriber's two choices are right: b of the report is `u-transfer` (c), b = 2 M h Lambda (statement (c) and display (1) there), and c of the report is c_E after `ch-crossing` (2), not the c of (1). The exponent of the onset, the powers H^{300}, H^{400}, H^{10000}, L^{-18}, L^{-3/2}, L^{-5/4}, L^{-1}, L^{-35}, L^{-9000}, L^{-4999}, 1000 H^{20}, 4000 H^{20}/c_h are those of the report and of REVIEW34 sections 2.1 to 2.5. Verdict: faithful. No imported constant is undefined or defined in a non-accepted node (every node cited is `accepted` in `dag.md`: ch-leads, ch-crossing, ch-local, ch-plateau, ch-shear, v-bridge, v-pinned, v-curvature, u-transfer, v-marks, s-remainder, g-marked, l-sqrt, u-riccati, g-clt, g-path, ch-profile, cr-discard).

**(2) The unshifted-CDF correction (cr-abel (d)).** Node: for d >= max{d_1(h,p/2,2P), 1 + (2|log u|/(p s_h))^2}, the bound L_d^{-1/2} with target F(xi - log u/(s_h sqrt d)); with target F(xi) add 100 H(h,p/2,2P)^2 sqrt(v_h) |log u|/(c_infty s_h sqrt d), c_infty = 2/(sqrt(2 pi) v_h^{3/2}) (`ch-local` (7)). REVIEW34 line 193: identical, term by term (the factor sqrt(v_h) is the one of line 61, "bounded by 100 H^2 sqrt v/c_infty"; the report's summary item 2 writes sup|F'| |log u|/(s_h sqrt d)). The proof step (translation of xi by -log u/(s_h sqrt d), the effective argument lies in [p/2, P + p/2] inside [p/2, 2P]) is two lines the report does not print; it is correct and is the referee's "stated extra onset places that argument on the enlarged compact" (line 67). Verdict: faithful.

**(3) The two intervals (cr-scale).** The node's (9) is character for character REPORT34 (9) and REVIEW34 line 208. The printed enclosures were compared with the logs: `author_certificate.out` is one line, `lambda [2.32852425377 +/- 2.33e-12] Ftt [1.21868 +/- 5.23e-6] F_lambda [-1.222450 +/- 6.04e-7] v [0.428133 +/- 9.02e-7] s [1.30864 +/- 3.10e-6]`, and `independent.out` has `lambda = [2.328524254 +/- 4.71e-10]`, `R_tt = [1.218684 +/- 4.02e-7]`, `R_lambda = [-1.22245039 +/- 5.77e-9]`, `v_h = [0.4281333 +/- 4.94e-8]`, `s_h = [1.3086379 +/- 5.76e-8]`; the node copies both exactly (REPORT34 prints the author's line in section 4, REVIEW34 lines 143 to 149 the referee's). Every printed ball lies inside (9): author, v in [0.4281324, 0.4281339], s in [1.3086369, 1.3086431] (the printed midpoint 1.30864 is rounded and Arb's printed radius includes the rounding); referee, v in [0.42813325, 0.42813335], s in [1.30863784, 1.30863796]. The ruling on the point of the brief: 2 sqrt(0.4281320) = 1.3086359..., 2 sqrt(0.4281340) = 1.3086390...; so the lower end of the s_h interval does not follow from the v_h interval (1.3086359 < 1.308636). Both scripts assert the two intervals separately: `certify.py` lines 122 and 123, `independent.py` lines 157 and 158, `assert variance > arb("0.4281320") and variance < arb("0.4281340")` and `assert scale > arb("1.308636") and scale < arb("1.308644")` with `scale = 2*var.sqrt()` evaluated in ball arithmetic from the enclosure of v. So an enclosure of s_h itself is what is asserted, and the node's statement, which claims the two intervals separately and nowhere deduces one from the other, is what the logs support. The node did not say this; a sentence was added to the remark Check (B2). The files named in the node exist: `theory/large_t/scratch34/certify.py` (160-bit Arb, `Fraction` bisection from 22/10 to 25/10, `Fraction` stencil coefficients with the moment assertions), `theory/large_t/review34_scratch/independent.py` (144-bit, imports only `fractions`, `math`, `flint`: "imports no author code" is true), `independent.out`, `author_certificate.out`, `arithmetic.py`; `check.py` and `author_check.out` belong to `cf-profile` and are said to be outside this node. Who certified what: the author, the interval certificate and the exact rational bisection and stencil; the referee, the independent six-index computation with complex Cauchy sums, the exact arithmetic script and the replays of both (REVIEW34 lines 141, 153 to 162). The proof steps 1 to 6 agree with REPORT34 section 3.8 (every constant: 40, 0.2, 10, 6, 36, 10^{-24}, 10^{-22}, 4096, 262144, 2c_K^2/3, 50 T_K/K^2, C_0..C_4, 1/200, 1/50000, 80/s^2, 40(2e_0)^3/[e_0(1-(2e_0)^2)]). Verdict: faithful, one sentence added.

**(4) cr-uniform (b), "for large h".** The words are the report's (summary item 4, section 3.7 step 2: "For h -> infinity the exact same formula for 1/a_* gives ..., since h rho(1+200h) < 1") and the referee's (line 96, "At the same cutoff for large h"). The node states (b) with those words, claims no threshold, and the remark Reading (ii) says that the only property used is h rho(1+200h) < 1. Left. The limit (8), the 6400, 10^{600}, the power 2000, 70000 = 35 x 20 x 100, 6000 = 100 x 20 x 3, 2^{17} h(1+h) gamma_flat^{-4}, and h^6 loglog D -> 6000 (2^{17} (rho(1)/2)^{-4})^2 are identical to REPORT34 and REVIEW34 line 207. The transcriber's two evaluations are right: 2h/u_* with u_* = gamma_flat^4/[2^{16}(1+h)] gives 2^{17} h(1+h) gamma_flat^{-4}; gamma_flat ~ h g_* gives K ~ 2^{17} g_*^{-4} h^{-3} and K^2 h^6 -> (2^{17} g_*^{-4})^2.

**(5) The reading "p, P fixed" (cr-uniform (a)).** REVIEW34 line 201 (item 4): "Items 2 and 3 hold locally uniformly for h in positive compacts, with p,P or the compact interval of fractions fixed." and section 4 step 1 (line 94): "In (Q) the chosen p stays bounded away from zero and P bounded above on such compacts. This establishes local uniformity for the stated rates." The node reads "p,P fixed" for item 2 and item 3 (a) (p, P given independently of h) and "interval of fractions fixed" for item 3 (b) (p, P then built from f_0, f_1, depending on h through s_h, c_cross, C_cross, and bounded as the referee says). This is the natural reading of the "or"; it does not strengthen the claim: for (b) the node asserts only what line 94 says (p bounded away from zero, P bounded above, hence q_{p,P} bounded below). Ruling: faithful. One gap in the premise of (a), see Unresolved 1.

**(6) cr-conditional.** The hypothesis (O) is labelled in the first line of the statement; the wording was changed from "is not proved" to "is NOT PROVED" as the brief asks (C). The quantifier "uniformly for the T's" is the report's "uniformly for the T's in summary 3", read by the referee (line 166) as T = e^{xi s_h sqrt d}/J, xi in [p,P]; the node writes exactly this. The symbol d_O (the onset of (O)) is the transcriber's; the report says "the onset of (O)" (3.9) and the referee "all d beyond a specified onset" (line 166); the node introduces d_O in the statement and the remark Reading (ii) says how "at the enlarged onset of section 3.6 and the onset of (O)" is read. d_O carries no value and no claim. Verdict: faithful.

**(7) The report's comparison D_* <= h D_op.** Not asserted anywhere: in cr-discard it appears only in the remark Scope, as the report's, "not in the statements eligible for the record and is not asserted here"; in cr-abel step <2>1 of <1>4 the sentence is "The two coefficients are not identified", which is the report's "cannot be identified". By grep, no node of the prefix contains the inequality in a statement or a proof. (The quotation marks around a paraphrase in that remark were removed, C.)

**(8) Dependencies.** By script, the set of ids cited by `\nref` in statement and proof was compared with the head: before the audit it differed in four nodes; after the corrections it equals the head in all seven (cr-open: every head id is cited in its statement). `dagrows/cr.md` has the same lists as the heads (checked row by row). Differences found and cured: cr-ordinary listed `l-sqrt` in the head but cited it nowhere (the proof does use the Gaussian series of F; the citation was put at the place where the series is differentiated, so the head stays that of the referee's node list, line 200); cr-uniform listed `ch-shear` and `v-curvature` and cited neither (cited now at C_5 and at v_h, both real uses; `v-curvature` is in the referee's node list for item 4, line 207); cr-scale listed `g-clt` and did not cite it (cited at the analytic branch Lambda(theta), `g-clt` (b), as `v-curvature` does); cr-conditional cited `cr-ordinary` in step <1>1 as a comparison ("as in cr-ordinary step <1>1") without listing it (the \nref was changed to `\texttt{cr-ordinary}` and the change of variables is attributed to `u-riccati` (c), which is in the head). Statuses of all dependencies: accepted (cr-scale: checked; cr-open: open depends only on accepted nodes). Heads agree with NODEMAP (accepted, accepted, accepted, accepted, checked, accepted, open).

**(9) Reserved symbols.** Rename table decisions are consistent (H -> bb H, A,U -> underline a, overline a, R -> R_c, t -> frakt, varsigma, vartheta, Gamma_Eu -> Gam). One departure that the rename table does not mention: the dictionary's xi is log(JT)/(ell sqrt d); in all cr nodes xi is log(JT)/(s_h sqrt d) (every formula writes e^{xi s_h sqrt d}), as in `ch-profile`, `u-riccati` and the `u`, `v`, `ch` nodes. No cr node defines xi with ell. See Unresolved 3. lambda (spectral parameter in cr-scale) is used without argument, the reserved lambda(tau) has an argument; kappa_h and v_h carry subscripts; T in cr-conditional is a window time, as reserved. No other clash.

**(10) cr-abel, cr-ordinary: the remark on the computed fractions.** Both carry it, with `\texttt{cf-profile}` (exists in `dag.md`, status numerics): cr-abel, remark "Comparison with the computed fractions" (REVIEW34 line 175 quoted, the numbers 0.065499512 and 0.6152822 against 0.021648925 and 0.5 from REPORT34 section 4, and the shift 300 log(1002)/(s_h sqrt 999) = 50.1166 reproduced by `author_check.out`); cr-ordinary, same remark. In cr-ordinary the clause "the logarithmic rate 100 N^{-1/4} is far larger than 1 there" was replaced by the true statement that N = 0 at d = 1000 (log L_d = log 999/10000 gives N = floor(0.0000790) = 0), marked as the transcriber's (C).

**(11) cr-open.** Asserts nothing (statement says "Nothing here is a result"); (a) is the conjecture, with the report's "subjective odds 60%"; the odds 60, 65, 45 are labelled the report author's and subjective in (e) and in Reading (ii); the three quotations were compared word for word with REPORT34 section 6. One error: (a) glossed "the logarithmic time variable" as "the variable xi = log(JT)/(s_h sqrt d)". The report and the referee say only "logarithmic time variable" and speak of an "order-one logarithmic-time shift" (section 6 item 1); a bounded displacement in the scaled variable xi is a different (and weaker) statement from a bounded displacement in log(JT). The gloss changed the conjecture and was removed (A2).

## Node by node

### cr-discard: corrected (C only)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, list of objects | REVIEW34 line 23 ("since N_z >= D") | `\mathfrak D` listed as an object "of ch-shear (1)"; it is not in (1): it is the first sum of N_z, `\mathfrak D=\sum|D_i(z)|^2` (rename/ch.md; used so in ch-shear (d) and its remark) | C | corrected: defined in place |
| remark Scope | REPORT34 section 3.4 step 1 | a paraphrase printed in quotation marks | C | corrected (quotation marks removed) |
| statements (a), (b), (c), (2), (3) | REVIEW34 lines 19 to 29, 183 | none: 10 C_b log n/sqrt(n-1), n >= 19, |E| <= 1, 2M^2 G_r n^{-5} + M^2 G_r n^{-5} = 3M^2 G_r n^{-5}, 4 pi h M^2 Z_0 c_infty B_op^2, 0 < P_h < M B_op | | | none |
| statement (c), the band {(a-delta')sqrt m < rg_m < (a+delta') sqrt m} and F((a +- delta')/sqrt v_h) | REVIEW34 line 29 gives only "coefficient times the CDF difference" | the parametrisation of the band is that of the installed `ch-profile` step <2>3 (opened: same expressions); not in the sources | C | left, see Unresolved 4 |
| steps <1>1, <2>3 (expansions of W_m <= e^{-|S_m|} and B_z <= M^2 R_1^2 e^{S_m}/D) | REVIEW34 lines 19, 23 | transcriber's one-line expansions, marked in Reading (iv), (v); both correct (checked: S_0 = 0, e^S/(1+e^{2S}) <= e^{-|S|}; rho, Pois*rho <= M; N_z >= D since the lead terms are non-negative) | | none |

Review record: line numbers right (7, 3, 17 to 31, 19 to 23, 25 to 29, 183). Faithful.

### cr-abel: corrected (B)

Every display (1) to (7), (A) and every constant of the steps <2>1 to <2>5 of <1>1, the three blocks of <1>2, the six steps of <1>3, the three of <1>4 and the four of <1>5 were compared with REPORT34 sections 3.1 to 3.5 and with the referee's additions (100/delta and 40/delta, H^{300} over |z| <= r^{1/2+1/16}, -925 and -2350, 6 H^{26} L^{-4849}, 832 n^{-363/2} log n, 2 L_d^{-5}, c_h^{-1} in the Abel ratio): all identical after the renamings.

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| remark Scope | REPORT34 section 2 ("Below, for example, 100 H^{1000} <= L^{1/100}") | example omitted | B | corrected: restored |
| remark Scope / step <2>4 of <1>5 | REPORT34 end of 3.5 step 3 ("Its large coefficient and the error in (4) preclude identification of a centring constant") | omitted | B | corrected: restored in Scope |
| statement, "F ... read as 0 for xi <= 0" | none | the series is not defined at 0; the reading only lowers the left bracket of (7) where xi - Delta_d <= 0; marked in Reading (i); at the onset the arguments are positive (section 3.4 step 2) | C | left, marked |
| step <1>3, list of tests "of ch-plateau (2) and (4), a_E and its swap" | report: "the two physical tests of ch-plateau (4)" | identification added (the node's own) | C | left |
| step <1>6 | summary item 2, REVIEW34 line 67 | the inclusion [p/2, P + p/2] inside [p/2, 2P] is the node's arithmetic (correct since p < P) | C | left |

Review record: lines right (8, 33 to 73, 73, 175, 177, 184). Faithful.

### cr-ordinary: corrected (A, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>1, statement of the step | REPORT34 3.6 step 1 and REVIEW34 line 77: "each moment discrepancy is at most 2 L_d^{-1/2}" | the node had "at most 2 L_d^{-1/2}/(k+1)", stronger than the sources (true, by division of both sides by k+1, but not stated in them); step <2>3 had "(after division by k+1 >= 1)" | A | corrected: weakened to the source in both places |
| step <2>2 of <1>3 | REVIEW34 line 200 (l-sqrt in the node list) | `l-sqrt` in the head, uncited in the text | C | corrected: cited at "the original Gaussian series" |
| remark Comparison | REVIEW34 line 175 | "the rate 100 N^{-1/4} is far larger than 1" not in the sources | C | corrected: N = 0 at d = 1000, marked the transcriber's |
| statement (a), (b), (Q), N, p, P, epsilon | REVIEW34 line 194 to 199; REPORT34 3.6 | none; "evaluate (1),(2) at the common epsilon" read as f -> f_star = min(f_0, 1-f_1) in epsilon = min(f,1-f)/(100e) of ch-crossing (1) (checked: f_star <= 1/2 so min(f_star,1-f_star) = f_star; REVIEW34 line 81 says the same) | | none |
| statement, "rate of order (log d)^{-1/4}" | not in either source verbatim (N = floor(log L_d/(8 log 3)) is of order log d) | derived reading; it asserts only an upper bound of that order | C | left |
| step <2>4 of <1>2, 3^N <= L_d^{1/8} | REVIEW34 line 79 (4e 3^N L_d^{-1/2} <= 4e L_d^{-3/8}) | the inequality itself is the transcriber's; correct from N <= log L_d/(8 log 3); Reading (ii) | | none |

Review record: lines right (9, 75 to 88, 194 to 200, 81, 83 to 88). Faithful after the correction.

### cr-uniform: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| steps <2>1, <2>2 of <1>1 | rule 10 of CLAUDE.md | `ch-shear` and `v-curvature` in the head, uncited | C | corrected: cited at C_5 (ch-shear (3)) and at v_h |
| statement (a) | REVIEW34 line 201 | "(a) to (d) of cr-abel" without the premise that the extra onset of (d) is bounded | C | left, see Unresolved 1 |
| statements (b), (c), (8) | REPORT34 3.7; REVIEW34 lines 96 to 98, 207 | none | | none |

Review record: right (10, 90 to 98, 201 to 207, 96 to 98). Faithful.

### cr-scale: corrected (B, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| remark Check | REVIEW34 lines 141 to 151; the two scripts | did not say that each interval is asserted separately and that the s_h interval is not a consequence of the v_h interval | B | corrected: sentence added |
| step <1>1 | `v-curvature` statement | `g-clt` in the head, uncited | C | corrected: cited at the analytic branch Lambda(theta) |
| statement (9), steps <1>1 to <1>6, remarks Check and Truncation remainders | REPORT34 3.8, section 4; REVIEW34 section 5 | none | | none |

The review record `reviews/cr-scale.md` already carries the point about 2 sqrt(0.4281320) (Gaps) and lists the file names; verified that the files exist. Faithful.

### cr-conditional: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| first line of the statement | brief | "is not proved" | C | corrected: "is NOT PROVED" |
| step <1>1 | rule 10 | `\nref{cr-ordinary}` in the proof, a comparison | C | corrected: `\texttt{cr-ordinary}`, with `u-riccati` (c) as the cited source |
| step <2>3 | REVIEW34 line 173 ("use the Abel fraction at mean 2T, also on the enlarged compact") | "cr-abel (d) with u = 1/2" is the transcriber's identification (Reading (iv)); the extra onset of (d) is not verified in the node, see Unresolved 2 | C | left |
| statement and conclusion | REVIEW34 lines 166 to 173, 209 | none: L_d^{-1/2} + 3 K_0 d^{-beta} + 100 d^{-4}, T d^{-2} <= t' <= T d^2, 3 e d^{-4}, 8 e^{-d^2/2}, 2e(d^2+1)e^{-d^2} | | none |

Review record: right. Faithful.

### cr-open: corrected (A)

See point (11). One severity A (removal of the gloss in (a)); everything else faithful. The review record is right (7 to 13, 175, 177, 181).

## Unresolved

1. **cr-uniform (a):** "Hence the statements (a) to (d) of `cr-abel` and (a) of `cr-ordinary` hold ... for all h in [h_-, h_+] simultaneously". The onsets listed as bounded are d_1(h,p,P), d_0(h,1/2), d_1(h,p/2,2P); part (d) of cr-abel has the further onset 1 + (2|log u|/(p s_h))^2 for fixed u, which is bounded on a compact because v_h is bounded below (step <2>2), but neither source says so (REVIEW34 line 201 says "Items 2 and 3"; item 2 contains (d)). The owner or a referee should decide whether to add it.
2. **cr-conditional step <2>3:** the Abel fraction at mean time 2T is taken from `cr-abel` (d) with u = 1/2, which needs d >= 1 + (2 log 2/(p s_h))^2 as well; this is below d_1(h,p/2,2P) (H >= 1/p and H >= 1/v, so the threshold is at most H^2), but the node does not say so and the sources say only "also on the enlarged compact". The effective argument xi + log 2/(s_h sqrt d) lies in [p/2, 2P], so `cr-abel` (b) at (h,p/2,2P) would do directly, as in `cr-ordinary` step <2>3. Left as the transcriber's identification (marked).
3. **The meaning of xi.** Dictionary: xi = log(JT)/(ell sqrt d). All cr nodes (as `ch-profile` and the `u`, `v`, `ch` nodes before them) use xi = log(JT)/(s_h sqrt d), written explicitly in every formula. The dictionary entry or the nodes need a note; not decided here.
4. **cr-discard (c):** the band is written with the parameters a, delta' of `ch-profile` step <2>3 and the arguments (a +- delta')/sqrt v_h; the referee (line 29) writes only "the limiting coefficient of the band upper bound is 4 pi h M^2 Z_0 c_infty B_op^2 times the CDF difference". The parametrisation agrees with `ch-profile`; left.
5. **`ch-shear` (d)** (outside the prefix) uses `\mathfrak D` and the events {R_1^2 e^{S_m}/D <= n^{-5}} without defining D in its statement; the definition is in `rename/ch.md`. cr-discard now defines it in place.

## Answers to the transcriber's points

Steps not in the sources: cr-discard expansions of W_m and B_z: correct and marked (Reading (iv), (v)); cr-abel F = 0 for xi <= 0: marked, harmless; "u = 1/2 in a tail step": it is in cr-conditional, not cr-abel, marked in its Reading (iv), see Unresolved 2; cr-ordinary 3^N <= L_d^{1/8}: correct, marked (ii); "evaluate at common epsilon": the reading is the referee's own (line 81); cr-uniform gamma_flat ~ h g_* and 2h/u_* = 2^{17} h(1+h) gamma_flat^{-4}: correct, marked (iv); cr-scale printed enclosures inside the intervals: verified against the logs (point 3). Readings: d_1(h,p/2,2P) for the sup over [p/2,2P]: right (the effective argument is a translate of xi, so (b) on [p/2,2P] is what is used); "p, P fixed": point 5, does not strengthen; D_* <= h D_op: not asserted (point 7).

## Counts

Displays compared: (1) to (7), (A), (Q) of REPORT34, (8), (9), (10), (11), (O), the display of g_E/g_0, the three displays of 3.3 step 3 to 5, the three of 3.4 step 3, the four of 3.6 step 2, the two of 3.7 step 3, the three of 3.8 step 5 and 6, plus the statements 1 to 6 of REVIEW34 section 7: about 45 displays and about 250 constants, exponents and inequality directions (the token script covered every power, factorial and integer of three or more digits of the report).
Corrections: class A: 2 (cr-ordinary moment bound weakened; cr-open (a) gloss removed); class B: 3 (cr-abel two omitted sentences restored; cr-scale Check sentence on the separate assertion of the s_h interval); class C: 9 (cr-discard 2; cr-ordinary 2; cr-conditional 2; cr-uniform 2; cr-scale 1). Unresolved: 5.

Tools after the corrections: `nodes/test.sh cr`: "COMPILED: paper/build-test/test-cr.pdf (34 pages)", no missing characters, no overfull box wider than 5 pt (two font-shape warnings only, counted as "2" by the script's grep); `tools/dag.py assemble`: "dag.md written: 337 rows"; `tools/dag.py check`: "337 nodes: 266 accepted, 10 checked, 1 draft, 16 conjecture, 15 open, 13 numerics, 16 input" and "check: passed (0 errors)" (one note on a row not of this prefix: "f-target: open but has a proof environment").

## Owner's decisions, 2026-12-05

1. **`cr-uniform` (a), the further onset of `cr-abel` (d).** Left as written and put to a supplemental referee
   report (REVIEW_T5): the referee's item 4 says "Items 2 and 3", and item 2 contains the extension to a fixed
   width multiplier; whether its onset is bounded on compact sets of h is one line, but no referee wrote it.
2. **`cr-conditional` step ⟨2⟩3, `cr-abel` (d) at u = 1/2.** Left, marked as the transcriber's; to REVIEW_T5.
3. **ξ.** The dictionary entry for τ, ξ now says that the nodes at fixed disorder on the chain and on strips
   scale by s_h and write the scaling in their formulas.
4. **`cr-discard` (c), the parametrisation of the band.** Left; it is that of `ch-profile` step ⟨2⟩3.
5. **𝔇 in the statement of `ch-shear` (d).** Outside this prefix; the definition is in the proof of `ch-shear`
   and in `consolidation/rename/ch.md`. No change to an accepted statement without a referee.

The two class A corrections: a proof step of `cr-ordinary` claimed a moment discrepancy smaller by the factor
k+1 than the sources give (the statement was not affected), and the open node `cr-open` glossed the conjecture
of the report in a way that changed it.

## After REVIEW_T5a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T5a.md` (items R1 to R6) treats the unresolved items 1, 2 and 4 of this audit and three passages supplied in transcription. Statuses are unchanged by this record. The repaired node files have not been refereed again.

| unresolved item of the audit | REVIEW_T5a item | verdict | what was done |
|---|---|---|---|
| 1. `cr-uniform` (a), the further onset of `cr-abel` (d) | R2 | CORRECT AFTER REPAIR (statement changed) | `nodes/cr-uniform.tex`: statement (a) replaced by the referee's text (D_comp, s_-, the onset 1+(2\|log u\|/(p s_-))^2 for fixed u, common error, additional uniform error); last sentence of step <2>4 of <1>1 replaced; remark `Repair.` added; no dependency added |
| 2. `cr-conditional` step <2>3, `cr-abel` (d) at u = 1/2 | R3 | CORRECT (no change) | `nodes/cr-conditional.tex`: remark `Read by a referee` added (the estimate follows from `cr-abel` (b) on [p/2, 2P]; the conditions of (d) at u = 1/2 are also met) |
| 4. `cr-discard` (c), the parametrisation of the band | R5 | CORRECT AFTER REPAIR (no change of statement) | `nodes/cr-discard.tex`: step <1>5 replaced by the referee's text (the bare tests are bounded by 𝔊_r 𝔱, not 𝔱); remark `Repair.` added; the parametrisation and Readings (iv), (v) confirmed in a remark `Read by a referee` |
| (not in the audit's list) `cr-ordinary` steps <1>1 to <2>3, the moment bound and 3^N ≤ L_d^{1/8} | R1 | CORRECT (no change) | `nodes/cr-ordinary.tex`: remark `Read by a referee` added |
| (not in the audit's list) `cr-uniform` (b), (c), Reading (iv) | R4 | CORRECT (no change) | `nodes/cr-uniform.tex`: remark `Read by a referee` added |
| (not in the audit's list) `cr-abel` display (A) | R6 | CORRECT (no change) | `nodes/cr-abel.tex`: remark `Read by a referee` added |
| 3. the meaning of ξ; 5. 𝔇 in `ch-shear` (d) | not treated by REVIEW_T5a | | nothing done |
