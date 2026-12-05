# Audit of prefix jc (REPORT35, REVIEW35): joining at a Gaussian column and a narrower spatial-rate enclosure

Method: the seven nodes, the seven review records, `consolidation/rename/jc.md` and `consolidation/dagrows/jc.md` were compared with REPORT35 and REVIEW35 (both read in full; line numbers are those of `cat -n`), under `consolidation/AUDIT_BRIEF.md`. The statements were compared digit by digit with REVIEW35 section 8 (accepted statements 1 to 6). Dependency lists were compared by script (head against the `\nref` of the `statement` and `proof` environments; remarks excluded). Statuses were compared with NODEMAP and `dag.md`. Corrections were made only in the allowed files; `nodes/test.sh jc`, `tools/dag.py assemble` and `tools/dag.py check` were run at the end. Statements that are the auditor's own reading are said to be.

## The points of the brief

**Statements against REVIEW35 section 8.** Item 1 (jc-enclosure): l >= 10^7, m = floor(l/40), theta = -log b_* - (11/2) log l/(m+2), s = 1 - l^-2, C_s = 4 l^2, H_* (written Upsilon_*) = 4 C_s (2m+3)^2 e^{theta(m+1)}, C_* = 2 + 8 M h^s e^theta H_* (4h + sqrt(2 theta)), theta_0 = -log b_* + 12 log l/l, Delta_h < 232 log l/l: identical. Item 2 (jc-window): the ratio bound with 1024, v_n = 1 + 2M(2n^2+1), C_*^b (1+sqrt n)^b; J_h, Theta = -log b_* + 20 log l/l, delta_h = Theta - theta_0, D_tail = 256 4^5 49 C^dagger/c_-, n_J, the two retained fractions in [1/2, 1]: identical. Item 3 (jc-coupling): 100 t^{1/16}, 0 < h <= 1, |E| <= 2; 16 D_loc + 16 log 7 + 3 E log(1+||K||); h e^{-(A+B+17/8) n^alpha}/(80 16^4 7^16): identical (A, B written sans-serif, see C 10). Item 4 (jc-rectangle): d_det, H_b (written Omega_b), A_b, u_*, b, delta, the box probability, 8 e^{-b^2/2}, M^2/u_*^2: identical. Item 5 (jc-column): the column identity, M^{-1}, Xi_l = rho(4h) 6^{-4l} [h rho(6h)]^{(l+1)^2-1}/5, 2l log(1/(8 sqrt h)) for 0 < h < 1/64: identical. Item 6 (jc-criterion): D(k), C k^{alpha-1}/[2(1-2^{alpha-1})] + log 2048/k, 2W+1, 4W log 2 + log(4W): identical.

**Scope.** jc-window says that the loss is linear in n, that the coefficient b Delta_h is positive at each fixed disorder and that the bound does not give the rate (statement (a) and Scope remark). jc-coupling labels both inequalities of (4) as hypotheses that are not proved, in the statement of (c), in a Not proved remark, and in the one-line row. jc-criterion opens its statement with "Its hypothesis (1) is NOT PROVED ... Nothing here asserts that the lattice spatial rate exists" (the sentence said "(1)", the display of D(k); the hypothesis is (2) with D(k) -> 0; corrected, class C). jc-column has its first sentence and part (c) say that the rate is that of the auxiliary chain of squares, not of the plane. jc-enclosure records l >= 10^7 only; the slack below 10^7 (REVIEW35 lines 67 to 77) is in the Scope remark, "not part of the statement".

## The points of the transcriber

**1. jc-coupling step 9.** Ruling: the step is an application of jc-criterion (a), and the referee says more than the transcriber reported. REVIEW35 line 136: "The log cost for item 5 is U(n) = (A+B+17/8) n^alpha + log(80 16^4 7^16/h), which meets (7.1)." Hypotheses of jc-criterion (a): U >= 0 (the constant log(80 16^4 7^16/h) is positive since h <= 1); (5) holds for all n >= n_* >= n_0 and b = 2, 3, which is the hypothesis (2) of the criterion with that U; D(k) -> 0 because the two terms (A+B+17/8) v^{alpha-1} and (c_0 + log 2048)/v of [U(v)+log 2048]/v are decreasing in v (alpha < 1), so the supremum over v >= 2^j k is at v = 2^j k and the sums are geometric (jc-criterion step 5 with the constant added). The step is correct; the node said "(1) of jc-criterion", which is D(k) not the hypothesis; corrected to "(2)" and the justification written out (class C). The Reading (v) now cites REVIEW35 line 136.

**2. Reading "2+4" and the 872.** The report line 133 reads: "[the expectation] is less than 1+3+6^{3/8}+144.6 < 900, grouping the deterministic norm contribution 2+4". The sum is 1 + 3 + 1.958 + 864 = 869.96. The "2+4" is the deterministic part of ||X||: |E| <= 2 and ||h A_{N_1}|| <= 4, whose sum enters the subadditive bound at exponent 3/8 as (2+4)^{3/8} = 6^{3/8}; the 3 is the three diagonal terms E|v_i|^{3/8} <= 1 and 144.6 the 144 terms with E|G|^{3/8} < 6. This is the auditor's reading (the report does not say it). The transcriber's "<872 so that the grouping fits under 900" is a true inequality (869.96 < 872) but mistakes the role of the grouping; the Reading (iii) now says what the grouping is and that the sum is 869.96... < 900 (class C).

**3. jc-criterion steps 3, 5, 7.** Step 3 (interpolation): compared with `nodes/sr-criterion.tex` step 3 and REVIEW35 lines 218 to 220: every sentence is in one of them (pigeonhole over H_1 + 1 fractional parts; j_1 <= H_1; epsilon = ||j_1 log_2 3|| <= 1/H_1; residues i j_1 log_2 3, 0 <= i <= floor(1/epsilon); n >= k 3^{j_1 floor(1/epsilon)}; length in [n, 2^{1/H_1} n]; monotonicity of L_n; upper limit, then H_1 -> infinity; subsequence for r_-), with the renaming H -> H_1, j_0 -> j_1, delta -> epsilon, exponent of 3 b -> c (rename table). The words "that is by unique prime factorisation" are from sr-criterion step 3, "by irrationality" from the referee: both hold. Step 5 (the two geometric sums): the report says "The two geometric sums for C n^alpha give (7.2)" and the referee gives D(k) = C k^{alpha-1}/[2(1-2^{alpha-1})] + log 2048/k with "the two terms in the supremum decreasing in v"; the node's computation (1/2)[C k^{alpha-1}/(1-2^{alpha-1}) + 2 log 2048/k] is that sum, correct. Step 7: the gloss "(the word has kW scalar inputs)" is not in the sources (report: "the number of real controls"; referee: "kW independent real controls"); removed with its Reading sentence (class C). The sentence of step 6 about the extra log 2/k is REVIEW35 line 220 and statement 6 (sum (1/2) sum_j log 2/(2^j k) = log 2/k, true).

**4. jc-rectangle, the tilted law.** Ruling: the density w_r/E[w_r | exterior] with respect to the original seam law, given the exterior, is the tilt the referee uses. REVIEW35 line 154: the product has conditional mean >= u_*^2 "for every exterior in the perturbation box. This checks the normalization of each of the two possible tilts"; line 166: "The conditional tilted probability is at most 8 e^{-b^2/2} M^2/u_*^2", which is the probability under the density w/E[w | ext] of an event of conditional original probability <= 8 e^{-b^2/2} with w <= M^2 and E[w | ext] >= u_*^2. The conditional law given the exterior of the joint tilted measure is exactly this density, so the definition is the same as "product tilt ... at E with each source-port Gaussian already averaged" (REVIEW35 line 265). The explicit density is the transcriber's reading and is marked as such in Reading; I added the reference to line 154. The far corners: the report says "the corresponding far end sites in the same row" (section 5 statement), the referee "each far corner"; in coordinates the far sites of row r are (1, r) for the port (n, r) and (2n, r) for the port (n+1, r); this is the auditor's reading and was added to the Reading remark (class C). The node's earlier phrase "(the corner of the left block in row r ...)" says the same in words.

**5. The checks lines of jc-coupling and jc-window.** jc-window: 8.128 = 1024 (REVIEW35 line 65), 4^{2b-1}(7n^2)^{b-1}.128 n^2.2 sqrt n = 256 4^5 49 n^{13/2} at b = 3 (line 102, the node's evaluation of the referee's D_tail), delta_h = 8 log l/l (line 102), 1 - e^{-u} >= (3/4)u on [0, 1/2] (line 81), the pair fraction > .95 (line 81), 10000/(41.32) > 15/2 (line 83), 25^{40} < (10^7)^{31} (line 85), exp[1/5 + 40 log l/l] < 2 (line 85), e^{-l/300} < l^{-27/8} (line 83): all in the referee's text. jc-coupling: (1+2M/(1-t))^k < 8 at t = 1/8 since 2M < 4/5 (line 108), 2[1 + 2 sqrt 2 M/(5/8)] < 6 (line 110), 1+3+6^{3/8}+144.6 < 900 (line 110), sqrt(900.8) < 100 (line 110), 1 + sqrt(8.4) < 7 (line 114), the Jensen inequality (line 114): all in the referee's text. "40.2 = 80" is not in the referee's text (80 = 2.40, 40 from sr-resampling, 2 from UV/(U+V) >= 1/2, in the report's step 4): the node's provenance and `reviews/jc-coupling.md` now say it is the node's arithmetic (class C).

## Readings

* "Finite open squares of any radius": REVIEW35 line 59, "The bound is uniform in the finite graph". The node says the quantifier is the referee's. Fine.
* jc-window "each retained fraction in [1/2, 1]": REVIEW35 lines 102 and 263 (statement 2); the report says "costs at most a factor of two". The node follows the referee, and says so in Reading. Fine.
* "section 3" of the referee's statement 3 (line 264): the referee numbers his own sections; his section 3 (lines 104 to 136, headed "Local coupling and the change of law, section 4") treats the report's section 4, and its step 4 (lines 116 to 128) defines the weight and the row law. So "of section 3" is the referee's own section 3 and the weight and row law are those of the report's section 4 step 4, as the node has them in (c). The node's remark said that the referee's "section 3" was the report's section 4 by mistake; corrected (class C), also in `reviews/jc-coupling.md`.
* jc-enclosure step 6, right endpoint from REVIEW35 line 61: the node's proof sentence follows line 61 (r-floor (2) at eta = (1/2) e^{-10 l^{3/2}}, a-abel-rate (d), a-width (a), (d)). Fine; the report says only "use the accepted ordering and right endpoint of r-enclosure (d)".

## The passages to check

**(1) enclosure display (4) and step 1.** REPORT35 section 3 step 1: "The proof of r-switch (1) gives at j = m the same multiplier 100 l^2 e^{16(m+1)} and additive error l^{14} e^{-2 l (m+1)}"; display (3.1), printed: "+ l^{14} e^{-l(m+1)} < e^{-l/300}", introduced as "the exceptional s-moment divided by b_*^m". REVIEW35 line 31: "The four relative log bounds are 12x+19(m+1)-l, 10x+19(m+1)-12l/25, 10x-101(m+1), 14x-l(m+1)." Consistent: the additive error of r-switch (1) (checked at `nodes/r-switch.tex` display (1): "+ l^{14} e^{-2 l (j+1)}") is absolute, display (3.1) is relative to b_*^m. Dividing by b_*^m = e^{-l m}(4 M l)^m, with 4 M l > 1, gives l^{14} e^{-2l(m+1)} e^{l m}(4Ml)^{-m} <= l^{14} e^{-l(m+1)-l} <= l^{14} e^{-l(m+1)}; so the printed l^{14} e^{-l(m+1)} is a (weaker) upper bound of the relative error, and the referee's relative bound "14x - l(m+1)" is its logarithm. The same division applied to the other terms gives the other three relative logs (for example 10x - 101(m+1) = log of l^{10} e^{19(m+1)} e^{-120(m+1)}). The report does not write this division; it is the auditor's computation. Both passages are transcribed as printed and the node is faithful; nothing is unresolved except that the report does not show the division (Unresolved 1).

**(2) "2+4".** See point 2 above.

**(3) the tilt and its far corners.** See point 4 above.

**(4) jc-criterion (d), the q-rate references.** `nodes/q-rate.tex`: (5) is the constant c of step <1>5 (the lower bound of the density of the k-column law by c nu_0, with [hM e^{...}]^{kW}: kW independent real controls, chart volumes); (6) defines B_s and L_s (the weighted L^p norm of the Haar density); part (c) has l = 2 + 4(1 + k D_g) = 6 + 4 k D_g, k_s = k l; (10) is the contact inequality T_{p+k+q} >= c_J T_p T_q with c_J = c p_epsilon/(4W 2^{4W}) (inserting k columns); D_g = W(2W+1) = dim G_W; D_0 = 4 + W/h, K_0 = 6 + 12h + [8 h^{3/4} D_0/.96]^{4/3}, D_c = 4 + (K_0+W)/h, A_1 = R_s (D_c E V^3)^{k_s}, C_2 = 8 A_1 e^{2(A_1 + 2 G_1)}. `consolidation/rename/q.md` (Displays) agrees: (22) -> q-rate (5) and (39) to (41) -> q-rate (9), (10), (11); the report's "(5)", "(6)", "(10)" are the node's displays of q-rate (the report refers to the node display numbers, as its section 2 says), and "(b)-(d)" are parts (b), (c), (d) of the q-rate statement. All point at what is meant. The node's "q-rate (5) to (10)" is the referee's statement 6.

**(5) jc-open remark (iv).** The node copied the report's constants and the report's sentence that polynomial, exponential or tower upper classifications would need new chart and norm estimates. The referee (REVIEW35 lines 222 to 224) audited: k >= 2W+1, l = 6 + 4 k D_g, k_s >= 4(2W+1)^2 D_g, -log c_J >= 4W log 2 + log(4W), D_0 linear, K_0 = O_h(W^{4/3}), D_c likewise, E V^3 polynomially bounded, A_1 >= 4^{k_s}, C_2 >= e^{2 A_1} ("lower bounds on constants of this proof"), "no upper growth class in W given there", and "It does not imply a lower bound on the true strip mixing time or exclude other growing-width arguments". The node's final sentence of the remark now says what the referee audited and that the report's sentence about upper classifications is the report's own and was not separately assessed (class B). The statement of jc-open was not affected.

## Dependencies, cycles, reserved symbols

Head against statement and proof, by script, after the corrections: jc-enclosure {r-switch, s-cesaro, r-upper, b-upper, y-upper, b-inputs, r-floor, r-enclosure, a-abel-rate, a-width}; jc-window {jc-enclosure, sr-window, r-floor, y-certified, r-upper, b-upper}; jc-coupling {sr-resampling, jc-criterion, sr-window, b-upper}; jc-rectangle {sr-resampling, b-inputs}; jc-column {sr-window, b-inputs}; jc-criterion {sr-window, sr-criterion, jc-window, q-rate, sr-width}; jc-open {jc-criterion, jc-coupling, jc-window, sr-criterion, r-enclosure, a-obstruction}. All equal to the heads and to `consolidation/dagrows/jc.md`. Before the audit: jc-window cited jc-criterion in its statement (a cycle jc-window -> jc-criterion -> jc-window) and listed b-inputs without citing it; jc-rectangle cited jc-coupling in its statement without listing it; jc-enclosure listed s-cesaro and y-upper (REVIEW35 line 253 names them) without citing them in the proof; jc-coupling listed b-upper (REVIEW35 lines 110, 264) without citing it; jc-open listed jc-rectangle, q-rate, sr-width, jc-enclosure that occur only in remarks. No cycle among the jc nodes: jc-coupling -> jc-criterion -> jc-window -> jc-enclosure; jc-rectangle and jc-column have no jc predecessor; `tools/dag.py check` reports none. Statuses in `dag.md` of every dependency of the accepted nodes: accepted (s-cesaro, y-upper, r-switch, r-upper, b-upper, b-inputs, r-floor, r-enclosure, a-abel-rate, a-width, y-certified, sr-window, sr-resampling, sr-criterion, q-rate, sr-width). No dependency on an unrefereed node. Statuses equal NODEMAP and `dag.md` (accepted x6, open).

Reserved symbols (dictionary, end): `A` was a constant in jc-coupling (4), (5) and the adjacency matrix in the same node, and `F_0` a set; `A=24/25` in a remark of jc-enclosure; `P_R` in a remark of jc-column (referee's parity matrix). Renamed (sans-serif A, B, F_0, a; capital sigma_R; rename table rows added). Not changed, listed under Unresolved 2: unsubscripted `t` (path length in jc-enclosure; threshold and exponent in jc-coupling); `J_h` (an interval, subscripted; the report's name); `d_det` (a number); `Q_n` etc. are used with the dictionary meaning.

## Per node

### jc-enclosure: corrected (class B, C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>1, step <1>3 sub-step <2>1 | REVIEW35 lines 25, 37, 253 | s-cesaro and y-upper in the head, not cited in the proof (the referee's list of reused proofs) | B | citations added, with the referee's lines |
| remark Referee's audit | REVIEW35 section 1 | the referee's letter A = 24/25 is the adjacency matrix elsewhere | C | written a (sans-serif) |
| remarks Scope, Not part of this node | rule 10 | `\nref{jc-window}` for a later node | C | `\texttt{jc-window}` |
| remark Scope | reserved t | unsubscripted t in path counts | C | sentence added |
| statement, steps <1>1 to <1>6, (1) to (6) | REPORT35 section 3, REVIEW35 section 1 and statement 1 | none | | |

### jc-window: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), italic sentence | rule 10 | `\nref{jc-criterion}` in the statement (cycle) | C | `\texttt{jc-criterion}` (also in the Scope remark, and `jc-open`) |
| `\nodehead` | proof | b-inputs listed, not cited in statement or proof | C | removed (also in dagrows) |
| statement, steps, (1) to (4) | REPORT35 (3.4), 3.1; REVIEW35 section 2, statement 2 | none | | |

### jc-coupling: corrected (class B, C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>3 | REVIEW35 lines 110, 264 | b-upper (scalar-mean argument at 3/8) in the head, not cited | B | citation added |
| step <1>9 | REVIEW35 line 136 | "(1) of jc-criterion" pointed at D(k); the hypothesis is (2); justification now written | C | corrected |
| statement (c), (4), (5), proofs, remarks | dictionary | constants A, B and set F_0 | C | `\mathsf A`, `\mathsf B`, `\mathsf F_0` |
| Reading (ii), (iii), (iv), (v) | REVIEW35 lines 104, 116 to 128, 136, 264; REPORT35 line 133 | the referee's "section 3" explained wrongly; the 872 remark; the transcriber's claim that the referee gives no U(n) | C | corrected |
| provenance and review record | REVIEW35 lines 106 to 136 | "40.2 = 80" attributed to the referee | C | marked as the node's arithmetic |
| remark Check | rule 10 | `\nref{jc-rectangle}` | C | `\texttt` |
| statement (a) to (c), steps <1>1 to <1>8, (1) to (5) | REPORT35 section 4, REVIEW35 section 3, statement 3 | none | | |

### jc-rectangle: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| Setting, `\nodehead`, dagrows | REPORT35 section 2 table (g from sr-resampling) | g defined "of jc-coupling" with `\nref` in the statement, not in the head | C | `\nref{sr-resampling}` in statement, head, dagrows; `\texttt{jc-coupling}` |
| remark Reading | REVIEW35 lines 154, 166 | tilt normalisation and far sites not grounded | C | added |
| statement, steps <1>1 to <1>5, (1) to (3) | REPORT35 section 5, REVIEW35 section 4, statement 4 | none | | |

### jc-column: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| remark Referee's audit | REVIEW35 line 188; dictionary | `P_R` (reserved) | C | sigma_R (also in the review record) |
| statement, steps <1>1 to <1>4, (1) to (4) | REPORT35 section 6, REVIEW35 section 5, statement 5 | none | | |

### jc-criterion: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>7, remark Reading | REPORT35 section 9 item 3; REVIEW35 line 222 | gloss "(the word has kW scalar inputs)" | C | removed |
| statement, first sentence | node display numbers | "hypothesis (1)" was D(k); the hypothesis is (2) with D(k) -> 0 | C | corrected |
| statement, steps <1>1 to <1>6, (1) to (3), remarks | REPORT35 section 7; REVIEW35 section 6, statement 6 | none | | |

### jc-open: corrected (class A, B, C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement item (3), last sentence | REPORT35 section 10 item 3 | "At each fixed h the width of the enclosure (3) is strictly positive, and neither equality nor strict inequality between r^A_0 and r_+ follows": in neither source | A | removed |
| remark What failed, (iv), last sentence | REVIEW35 lines 222 to 224 | did not say what the referee audited and what is the report's own | B | rewritten |
| `\nodehead`, dagrows | rule 10 | jc-rectangle, q-rate, sr-width, jc-enclosure only in remarks | C | removed |
| constants A, B of (4.3) | dictionary | | C | `\mathsf A`, `\mathsf B` |

## Rename table and dagrows (class C)
`consolidation/rename/jc.md`: display numbers (7.1) (the hypothesis is (2) of jc-criterion, D(k) is (1)), (6.2) (display (4) of jc-column; (2) is the product bound), the displays of jc-window ((2) fractions, (3) mass outside J_h, (4) relative loss) corrected; rows added for A and B, F_0, t, A = 24/25, P_R. `consolidation/dagrows/jc.md`: dependency lists of jc-window, jc-rectangle, jc-open set to the heads. One-line statements agree with the nodes.

## Unresolved
1. REPORT35 section 3 step 2 states (3.1) as "the exceptional s-moment divided by b_*^m" but prints the fourth term as l^{14} e^{-l(m+1)}, while the additive error of r-switch (1) (quoted in step 1) is l^{14} e^{-2 l (m+1)} absolute; REVIEW35 line 31 has "14x - l(m+1)". I find them consistent (the relative form follows by dividing by b_*^m = e^{-lm}(4Ml)^m, 4Ml > 1; the printed term is an upper bound), but the report does not write the division and I have not put it in the node. Owner may wish a one-line remark.
2. Reserved `t` (time) is used unsubscripted for a number of sea sites (jc-enclosure) and for the small-ball threshold and a moment exponent (jc-coupling (1), step <1>2), as in REPORT35, REVIEW35 and the accepted statement 3 (`P(|g| <= ht) <= 100 t^{1/16}`). Not renamed, to keep the accepted statement digit for digit; owner to decide a rename or a "Known departures" entry in the dictionary. Likewise `J_h` (reserved `J` is the hopping).

## Counts
Displays compared: 29 numbered displays of the nodes (jc-enclosure 6, jc-window 4, jc-coupling 5, jc-rectangle 3, jc-column 4, jc-criterion 3, plus the displays of jc-open none, unnumbered displays 4) and the six accepted statements of REVIEW35 section 8, character by character. Corrections: class A 1, class B 3, class C 17 (counting each node file, review record, rename and dagrows edit once per kind).

## Owner's decisions, 2026-12-05

1. **`jc-enclosure` step 1, display (4), the fourth term ℓ^{14}e^{−ℓ(m+1)} against the switch error
   ℓ^{14}e^{−2ℓ(m+1)}.** Left as printed in both places. The audit finds them consistent (one is the other
   divided by b_*^m, which the report says and does not display); REVIEW35 section 1 accepted the bound with
   the relative form "14x − ℓ(m+1)". The division is put to a supplemental referee report (REVIEW_T5) with the
   open items of the `cf` and `cr` audits.
2. **Unsubscripted t and J_h.** Left as in the sources; local, declared in `consolidation/rename/jc.md`. The
   reserved time t does not occur in these nodes.

The class A correction of this audit removed from the open node `jc-open` a sentence that asserted something
(a strictly positive width of the enclosure) which neither source asserts.

## After REVIEW_T5a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T5a.md` (items J1 to J4) treats the passage left open by this audit (Unresolved 1; Owner's decision 1) and three passages of mathematics supplied in transcription. Statuses are unchanged by this record. No node file of this prefix was changed in statement or proof; each of the four received a remark `Read by a referee`.

| unresolved item of the audit | REVIEW_T5a item | verdict | what was done |
|---|---|---|---|
| 1. `jc-enclosure` step 1, display (4): fourth term ℓ^{14}e^{−ℓ(m+1)} against the switch error ℓ^{14}e^{−2ℓ(m+1)} | J1 | CORRECT (no change of statement) | `nodes/jc-enclosure.tex`: remark `Read by a referee` added with the referee's qualification that (4) is an upper bound and the division by b_*^m (ℓ^{14}e^{−2ℓ(m+1)}/b_*^m ≤ ℓ^{14}e^{−ℓ(m+2)} ≤ ℓ^{14}e^{−ℓ(m+1)}) |
| (not in the audit's list; passage supplied in transcription) `jc-coupling` step 9 and the arithmetic of step 3 | J2 | CORRECT (no change) | `nodes/jc-coupling.tex`: remark `Read by a referee` added |
| (not in the audit's list) `jc-criterion` steps 3 and 5 | J3 | CORRECT (no change) | `nodes/jc-criterion.tex`: remark `Read by a referee` added |
| (not in the audit's list) `jc-rectangle`, the tilted law and the far sites | J4 | CORRECT (no change) | `nodes/jc-rectangle.tex`: remark `Read by a referee` added |
| 2. unsubscripted t and J_h | not treated by REVIEW_T5a | | nothing done |
