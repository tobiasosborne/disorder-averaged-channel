# Audit of prefix rp (REPORT49, REVIEW49): radial PEPS, Chebyshev propagation, scalar tree identity, shifted columns

Method. The eight nodes `nodes/rp-*.tex`, the eight records `reviews/rp-*.md`, `consolidation/rename/rp.md`, `consolidation/dagrows/rp.md` and the `rp-` rows of
`consolidation/NODEMAP.md` were compared with REPORT49 (247 lines) and REVIEW49 (180 lines), both read in full (line numbers are those of the files). The five statements
of REVIEW49 section 7 (lines 174 to 178) were compared item by item with the statements of the nodes. Token check: every number of three digits or more in the nodes was
compared by script with REPORT49, REVIEW49 and `review49_scratch/*.log`. Numbers of the nodes not in the sources: `0.712`, `0.880` (the roundings of 0.71210 and 0.87952 in the
statement of `rp-numerics`), `5.47` (computed, see below), `1,144,040` (a comma artefact of the script), `8.71e-6` (rp-propagation remark Check, the decimal value of the printed rational), `566`
(the rational `566/100` of `exact_checks.py`). The long rational of `rp-propagation` step 8 equals `exact_checks.log` line 4 character by character and equals my recomputation of
`566/100 * 16^53/53!` (numerator and denominator by exact fractions; value 8.7147e-6; `4 sqrt2 16^53/53! = 8.7098e-6`). The four numeric tables of `rp-numerics` (the reference table; the selection table in
its two parts; the 16^2 tree tables in their two parts; the 32^2 tree table) were compared with the report cell by cell by script, in order, row by row (the 16^2 and 32^2 tree tables identical; the
selection and reference tables identical except that the profile names and costs of the last columns were compared by eye against REPORT49 lines 89 to 99). I read
`review49_scratch/exact_checks.py` and `exact_checks.log` (what the referee recomputed: see point 5).

## The points of the brief

**(1) rp-residual, the general definition of the all-current-sibling test.** The sources define the test only through the two-leaf example: REPORT49 line 166 ("Both current-sibling pullbacks vanish
identically", summary line 7 "zero residual on every all-current-sibling test"), REVIEW49 line 9 and line 112 ("Both tests integrating the other leaf under its current `delta_0`"), statement 4 line 177 ("Vanishing residuals on
every test computed with all siblings already numerical do not imply zero root error for general bounded tests"). The general definition (path to the root, siblings `s_j`, `D_{u_j} = m_{u_j}(D_{u_{j-1}}, D_{s_j})`) is
not in the sources; the node used it in the statement and its (a) said "for general finite binary trees". **Corrected (severity A):** the statement is restated in the referee's wording (the implication "vanishing
residuals on every test computed with all siblings already numerical imply zero root error" is false for general bounded root tests; the two-Gaussian counterexample; the test of a leaf integrates the other leaf under its numerical law);
the general definition stays only in the remark Reading, which now says it is the transcriber's, is not in the sources, is not used in the statement or the proof and does not strengthen (a) or (b). The record `reviews/rp-residual.md` (Gaps) was
reworded accordingly. The mathematics of the proof (steps 1 to 4, the Gaussian integral `E exp(-X^2/2) = 1/sqrt2`, `(1-1/sqrt2)^2`, `h_X = (1-1/sqrt2) g`, `h_Y = 0`) is identical to REVIEW49 line 112.

**(2) rp-contraction.** The statement says "if all nonzero directions are kept in exact arithmetic" (the definition of an exact sweep, REVIEW49 line 45 replacement) and ends with "What this does not give": no error bound for a truncated contraction, no rank
estimate (present). The range `1 <= k <= r-1` and `1 <= k' <= r`, the transposed stencil with its end entries `g(0)`, `g(r)` (the neighbouring axis sites), the reason that every noncentral site has a predecessor and the wording of the induction hypothesis are
supplied; none is new mathematics (table "Supplied passages"); all five are recorded in the remarks Reading and Supplied in transcription. The sentence of (c) "for the exact dilated wave `Psi = Psi_t` ... the exact vacancy contraction equals `P_R(t)`" is conditional on the contracted
vector being `Psi_t`; it is not claimed that the finite network represents `Psi_t` (see Unresolved 2). No change.

**(3) rp-columns.** The retained set, `H` real symmetric, the mesh of spacing at most `b/2` and the rename `K -> script K` (retained set), `K = H - z -> Z = H - zeta` are in the remark Reading and in `rename/rp.md`. The constants of statement 5 were compared digit for digit with REVIEW49 line 178, REPORT49
lines 212 and 214 and the steps of the proof: `e_K = (2/b) e^{-(K+1) arsinh(b/a)}/(1 - e^{-arsinh(b/a)})` identical; `(2+2K) e_K + (1+2K) 4^{-40}/[b(1-1/4)]` identical; `(32/pi)(19e + 9be^2)` identical, and the derivation
`e + 9 b (2e/b + e^2) = 19 e + 9 b e^2` is REVIEW49 line 141. `sum |c_l| <= 1 + 2K` identical (report line 214, `L = K+1` nodes, `K` for the degree). No discrepancy.

**(4) rp-propagation.** The constants: `2^{1-m} e^{3aT/4}`, `a = 4J + max|sigma v_x|`, `m = ceil((3aT/4 + log(2 x 10^15))/log 2)`, `4 sqrt2 16^53/53! < 0.000009` through `J|t| <= 16` for `B_52` (`L = 52`, `105^2`) and `R = 10`: identical to REVIEW49 lines 71 and 75, 176. What the proof takes
from the cited nodes: `nodes/ft-costs.tex` (c) item (1) states the cut error `4 sqrt2 T^{L+1}/(L+1)!` only for `L = 21, 48` at `T = 6, 16` (statement line 19 to 21); the general inequality (for every `L` and every `z <= T`: half-plane norm `<= z^j/j!`, layer
norm `<= 2 z^L/L!`, cut norm `<= sqrt2`, state error `2 sqrt2 z^{L+1}/(L+1)!`, probability error twice that) is in the proof step `<1>3`, sub-step `<2>1` (ft-costs line 45). `nodes/z-finite-time.tex`: the general `L` inequality is likewise only in the proof step `<1>6`, sub-step `<2>1`
(lines 98 to 99; the statement gives the tabulated times). The statements of neither node contain it for general `L`. The proof of `rp-propagation` does not use them: its steps 5 to 8 reprove the inequality for general `L` and `z`, as REVIEW49 line 75 does (the referee, step 3). The sentence of step 5 now says so and
names the sub-steps (corrected, severity C). The heads and the dagrows rows still list `z-finite-time`, `ft-costs` because step 5 cites them by `\nref`; both are `accepted`, so there is no closure problem (see Unresolved 1).

**(5) rp-diamond.** Constant `4 6^r z^{2r+2}/[(r+1)!]^2` (REVIEW49 line 174 and report line 30 with `z = J|t|`: `[2 J (sqrt6 J)^r |t|^{r+1}/(r+1)!]^2`): identical; `8r+4` edges (4 at `r = 0`): identical; radii `30/31, 39/40, 52/53` against `26/27, 33/34, 43/44` for tails `0.01/0.001` at `z = 4.7, 6, 8`:
identical to REVIEW49 line 27 and to `exact_checks.log` lines 1 to 3. What `exact_checks.py` recomputed (read from the script): (i) for `r = 0,...,19` the number of edges from `S_r` to `S_{r+1}` equals `8r+4` and the maximal sum, over the sites of `S_r`, of the parent numbers of their children is 4 at `r = 0` and 5 for `r >= 1`
(the sharper constants of `A_r`; the proof of the node uses the cruder bound 6, which the script does not test); (ii) `(5/4)^7 < 5 < (5/4)^8`; (iii) the first radius below each tolerance, scanned for `r < 200` with exact rationals, with the coefficient `4 6^r` and with `min{4 5^r, 5 4^{r+1}}`;
(iv) `(566/100)^2 > 32` and `566/100 * 16^53/53! < 9/10^6`. The script does not recompute the Duhamel steps, the Cauchy-Schwarz bound, the Schmidt overlap, the conditioning inequality or the PEPS rank bound. The review record
(section Checked) and the node (remark Check) say exactly this; no change was needed. (The leading-word and tree-telescope checks of the script are not used by this node.)

**(6) rp-numerics.** 5.47: the two numbers `0.1549446` and `0.0283450` are printed in REVIEW49 line 67 (the referee's replacement of the cost claim); the report prints `0.15494` and `0.02835` (lines 85, 116). The ratio `5.47` is printed in neither source (`0.1549446/0.0283450 = 5.4663`).
**Corrected (severity C):** the node now says "computed by the transcriber from the two figures ... printed in REVIEW49 line 67; the value 5.47 itself is printed in neither source". The `0.01` column of the selection table (the report's, REPORT49 lines 89 to 99) was not recomputed by the referee (REVIEW49 line 55 reports the `0.001` selections only):
**corrected (C)**, now stated in item 3. The ratio column of the 16^2 tree table (REPORT49 lines 184 to 192, three digits) was recomputed by the referee only in the cap-16 response row (REVIEW49 lines 10 and 155, 0.41555, 0.04554, 0.29510): **corrected (C)**, now stated before the table in item 9 (the remark Scope already said that the cap-16 response row was recomputed).
The other numbers named in the point were compared and are identical: 4,096 fields; the per-time winners (`C/8, C/8, C/4, C/4, C/8, F/16, C/16, C/16`, REVIEW49 line 55); no profile at 10, 12, 16; C/16 at `Jt = 8`: `0.006982423489`, reference `0.006463132905 +- 0.000060662069`, `P_1 = 0.8795183104`, squared norm `0.03895024694`; at `Jt = 4`: `-0.001466590421, 0.6972631478, 0.5205366012`
(REVIEW49 lines 57 to 60, 53); `0.03879799 +- 0.00042332` (line 77); `25/27, 5/27, 2/27`; `6.10, 6.82` (and `6.10310, 6.82301`, `0.0799664181, 0.0131025864; 0.0487974234, 0.0071518861`, line 150); `0.41555` (line 155). The referee's replacement wordings (time-through-eight, error attribution, cost, last enlarged mean, tree wording) are in the node
as quotations and agree with REVIEW49 lines 55, 65, 67, 77, 155 character by character (checked by script on the numbers; by eye on the words). `8.414e-12` (line 155) replaces the report's `8.42e-12` (remark Repair). Everything is labelled sampled or floating point.

**(7) Statuses and labels.** The heads equal NODEMAP: `rp-diamond` checked, `rp-contraction` accepted, `rp-propagation` checked, `rp-tree` accepted, `rp-residual` accepted, `rp-columns` accepted, `rp-numerics` numerics, `rp-open` open. No sampled or floating-point number is in the statement of an accepted or checked node
(the statements of `rp-propagation` have the exact-arithmetic wording; the floating-point remarks are in remarks). Each accepted statement is one of the five of REVIEW49 section 7 with the repairs applied: statement 2 -> `rp-contraction` (with the repair of line 45 and the "if" of line 175); 4 -> `rp-tree`
and `rp-residual`; 5 -> `rp-columns`; 1 -> `rp-diamond`; 3 -> `rp-propagation`.

## Verdicts and tables

### rp-diamond: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) | REPORT49 lines 28, 34; REVIEW49 line 17 | none (4 at `r = 0`, `8r+4` for `r >= 1`; at most `8r+4` on a patch) | - | - |
| (b), (1) | REPORT49 lines 30, 36; REVIEW49 lines 19, 174 | none (`4 6^r z^{2r+2}/[(r+1)!]^2`; `2J(sqrt6 J)^r |t|^{r+1}/(r+1)!`; also at `r = 0`) | - | - |
| (c) | REPORT49 line 38; REVIEW49 line 21 | none (loss `<=` distance squared; `1 - s_1^2 <= min{1, ...}`) | - | - |
| (d) | REPORT49 line 44; REVIEW49 line 21 | none (the convex-combination proof of the node expands the printed one-line argument; the cross terms vanish since `E` commutes with `Q_out`) | - | left |
| (e) | REPORT49 line 42; REVIEW49 line 31 | none | - | - |
| (f) | REPORT49 line 44; REVIEW49 line 27; `exact_checks.log` | none (30/39/52 and 31/40/53 at 4.7, 6, 8) | - | - |
| steps 1 to 7 | REPORT49 lines 34 to 44; REVIEW49 lines 17 to 21 | none; the node splits report steps 1 and 2 into three | - | - |
| dependencies | head `tn-dilation`; dagrows `tn-dilation`; cited in the statement and step 2 | agree | - | - |
| review record | REVIEW49 lines 7, 17 to 27, 31, 33, 174 | right; Checked says what the script asserts | - | - |
| Reading/Scope remark on `tt-diamond` | REVIEW49 lines 23 to 27 | none; `tt-diamond` is the preferred statement | - | - |

### rp-contraction: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), definition of an exact sweep | REVIEW49 lines 45, 175; REPORT49 lines 54 to 56 | none: "all nonzero singular directions in exact arithmetic ... no numerical threshold" (REVIEW49 line 45); the node adds "no cap on the dimension and no randomised range finder", which is the contrast with REPORT49 line 56 (caps, power iteration) and is not a weakening | - | left |
| (b) formula (1) | REPORT49 line 122; REVIEW49 lines 81, 175 | none: `-J[f(k) + f(k+1)]` | - | - |
| (b) range of `k`, `k'`, transposed stencil with end entries | REPORT49 line 122 ("along the open stretch"), REVIEW49 line 81 ("The transpose has the reverse incidence") | the ranges and the end entries are not printed | - | left, routine (see Supplied passages) |
| (b) Schur term | REPORT49 line 122; REVIEW49 line 81 | none; invertibility and "inverse is the `Lambda_r` block" follow the kernel argument of REVIEW49 line 132 (routine) | - | left |
| (b) counts `|S_r| = 4r`, `|S_{r+1}| = |S_r| + 4`, 4 around the launch | REPORT49 lines 34, 122 | none | - | - |
| (c) | REVIEW49 lines 43, 175 | none | - | - |
| "What this does not give" | REVIEW49 lines 41, 47, 175 | present | - | - |
| steps 1 to 7 | REPORT49 lines 54 to 56, 122; REVIEW49 lines 43, 45 | step 2 (reason for a predecessor) and step 3 (induction hypothesis) supplied, see table | - | left |
| dependencies | head `tn-dilation`; dagrows `tn-dilation` | agree | - | - |
| review record | REVIEW49 lines 8, 41 to 47, 81, 168, 175 | right | - | - |

### rp-propagation: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (1) and `m` | REPORT49 line 114; REVIEW49 lines 71, 176 | none | - | - |
| (a) readout `2 eps + eps^2` | REVIEW49 line 71 | none | - | - |
| (b) | REPORT49 line 118; REVIEW49 lines 75, 176 | none (`2 sqrt2 z^{L+1}/(L+1)!`; `4 sqrt2 ...`; `< 0.000009`) | - | - |
| step 5 | REVIEW49 line 75; `ft-costs` (c) proof `<1>3`, `<2>1`; `z-finite-time` proof `<1>6`, `<2>1` | the sentence "This is the argument of ... reproduced" did not say that the statements of the cited nodes give only `L = 21, 48` (ft-costs) or tabulated times, and that the general inequality is only in their proof steps | C | corrected (wording; the proof was already self-contained) |
| step 8 rational value | `exact_checks.log` line 4 | none (digits identical) | - | - |
| dependencies | head `z-finite-time, ft-costs`; dagrows same | agree with the `\nref` of step 5 (attribution of a reproved argument, see Unresolved 1) | - | left |
| review record | REVIEW49 lines 8, 71 to 77, 176 | right | - | - |

### rp-tree: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| hypotheses, (1), (2) | REPORT49 lines 153 to 160; REVIEW49 lines 96 to 110, 177 | none (integrable under both laws; joint essential oscillation; coefficient one) | - | - |
| steps 1 to 5 | REPORT49 lines 162 to 164; REVIEW49 lines 98 to 110 | the node's hybrid-configuration notation `Phi_i`, `G_v` expands the printed argument (routine, see table) | - | left |
| remark Scope (i) | REVIEW49 line 102 | `t_X`, `t_Y` of the additive example are supplied (routine); the contribution `(pi - nu) g` is printed | - | left |
| remark Scope (ii) | REVIEW49 line 110 | the node added "so for one occurrence the coefficient one cannot be lowered in general", which the referee does not say (he says only that either endpoint difference can be attained by point masses) | C | corrected (inference removed) |
| remark Comparison | REVIEW49 lines 114, 177 | `fm-tree` (a), (c), (g) described correctly (checked against nodes/fm-tree.tex) | - | - |
| dependencies | `none` in head, dagrows, citations | agree | - | - |
| review record | REVIEW49 lines 9, 96 to 114, 177 | right | - | - |

### rp-residual: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| Setting, (a) | REVIEW49 lines 9, 112, 177; REPORT49 lines 7, 166 | the general definition of the all-current-sibling test (path to the root, `D_{u_j}`) was supplied and (a) said "for general finite binary trees" | A | corrected: statement in the referee's wording; general definition moved to the remark Reading |
| (b) | REPORT49 line 166; REVIEW49 line 112 | none (`delta_0` rules, `g(x) g(y)`, `(1 - 1/sqrt2)^2`) | - | - |
| (c) | REVIEW49 line 112 | none (`h_X = (1 - 1/sqrt2) g`, `h_Y = 0`, the first mixed residual is the full error) | - | - |
| steps 1 to 4 | REVIEW49 line 112 | the Gaussian integral is computed (routine) | - | left |
| remark Scope | REPORT49 line 166; REVIEW49 line 112 | none | - | - |
| review record Gaps | - | said the node's general definition is in a remark: now says it is not used | C | corrected |

### rp-columns: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) | REPORT49 line 206; REVIEW49 lines 132, 178 | none (retained set = marks and endpoints in `A`, `B`; Reading remark) | - | - |
| (b), (1), (2) | REPORT49 line 212; REVIEW49 lines 134, 178 | none (`q`, `s`, `|q| <= e^{-u}`, `a|s| >= b`, `e_K`) | - | - |
| (c), (3) | REPORT49 line 214; REVIEW49 lines 141, 178 | none (`(2+2K) e_K`, `(1+2K) 4^{-40}/[b(1-1/4)]`, 40 terms, spacing `<= b/2`) | - | - |
| (d) | REPORT49 line 214; REVIEW49 line 141 | none (`(32/pi)(19e + 9be^2)`) | - | - |
| steps | REPORT49 lines 206 to 214; REVIEW49 lines 132 to 141 | step 2.4 (dependence on regions) and step 1.6 (`|G| <= 1/b`) are routine expansions | - | left |
| remark Scope (iii) | REVIEW49 line 141 | none (the FFT difference count `M_b + B - 1`) | - | - |
| dependencies | `none` everywhere | agree | - | - |
| review record | REVIEW49 lines 10, 122, 130 to 141, 178 | right | - | - |

### rp-numerics: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| item 1 table | REPORT49 lines 65 to 77; REVIEW49 line 53 | none | - | - |
| item 3 tables | REPORT49 lines 87 to 99; REVIEW49 line 55 | none; the statement that the `0.01` column was not recomputed by the referee was missing | C | corrected |
| item 4 | REVIEW49 lines 57 to 65 | none (`0.006982423489`, `0.8795183104`, `0.03895024694`, `-0.001466590421, 0.6972631478, 0.5205366012`, `0.005062295949`) | - | - |
| item 5 `5.47` | REVIEW49 line 67 | label: computed by the transcriber, printed in neither source | C | corrected |
| item 6 | REPORT49 line 118; REVIEW49 line 77 | none (`0.03879799 +- 0.00042332`) | - | - |
| item 9 table, ratio column | REPORT49 lines 184 to 192; REVIEW49 lines 10, 155 | the statement that only the cap-16 response row was recomputed by the referee was in the remark Scope but not at the table | C | corrected |
| items 9, 10 | REVIEW49 lines 143 to 155; REPORT49 lines 218 to 232 | none | - | - |
| item 11 and What the data do not show | REVIEW49 lines 168, 180 | none | - | - |
| head | `dictionary` | agrees with NODEMAP and dagrows | - | - |
| review record | REVIEW49 lines 8, 10, 51 to 67, 77, 79 to 92, 116 to 128, 143 to 164, 168, 180 | right | - | - |

### rp-open: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) to (e) | REPORT49 lines 9, 243 to 246; REVIEW49 lines 11, 170 | none; the 15% and 20% are marked as the author's | - | - |
| remark Not refereed | REPORT49 lines 243 to 245 | none | - | - |
| dependencies | head and dagrows: the seven nodes | agree with the `\nref` of the statement | - | - |

## Supplied passages

| passage supplied by the writer | printed in REPORT49 or REVIEW49 (line) | routine algebra? | new mathematics? yes/no |
|---|---|---|---|
| rp-residual remark Reading: the general all-current-sibling test (path, siblings, `D_{u_j}`) | not printed; the example only: REVIEW49 lines 112, 177 | it is a definition suggested by the example; moved out of the statement by this audit | no (not used in statement or proof) |
| rp-contraction (b): range `1 <= k <= r-1` of a regular stretch, `1 <= k' <= r` | REPORT49 line 122 ("along the open stretch"), REVIEW49 line 81 | yes: sites `(k, r-k)` with both coordinates positive; neighbours `(k+1, r-k)`, `(k, r-k+1)` have `k' = k+1, k` in `1..r` | no |
| rp-contraction (b): transposed stencil `(C^* g)(k') = -J[g(k'-1) + g(k')]` with `g(0)`, `g(r)` the neighbouring axis sites | REVIEW49 line 81 ("The transpose has the reverse incidence") | yes: the inward neighbours of `(k', r+1-k')` are `(k'-1, r+1-k')` and `(k', r-k')`, labelled `k'-1`, `k'` | no |
| rp-contraction step 2: why every site of `A \ {o}` has a predecessor (a step of one coordinate towards `o` stays in the square and the diamond) | REVIEW49 line 43 ("each included noncentral site in the clipped diamond has a retained predecessor"); REPORT49 line 54 | yes: decreasing `|x_i|` of a nonzero coordinate decreases `|x|_1` by one and keeps `|x|_inf <= L`, `|x|_1 <= m` | no |
| rp-contraction step 3: the induction hypothesis (`M_r` represents `P_r`, the partial contraction) | REVIEW49 line 43 ("Induction over the shell and then the radius proves that the result represents the partial contraction") | yes | no |
| rp-contraction (b)/step 5: invertibility of `H_Lambda - zeta - C G C^*` and identification with the `Lambda_r` block of the resolvent | REVIEW49 line 81 ("Solving the exterior equation and substituting gives the inward block"); kernel argument REPORT49 line 206, REVIEW49 line 132 (same elimination) | yes: Schur complement of a block with nonreal shift | no |
| rp-tree proof: the hybrid configurations `D^{(i)}`, the map `G_v`, step 2.2 (ancestors are not yet replaced; siblings independent of `D_v`) | REVIEW49 lines 96 to 98 (frontier, "independence of all other factors from the descriptor at `v`"); REPORT49 line 162 | yes | no |
| rp-tree remark Scope (i): `t_X(x) = g(x) + pi g`, `t_Y(y) = nu g + g(y)` | REVIEW49 line 102 (the contribution `(pi - nu) g` of each occurrence) | yes | no |
| rp-propagation step 1: pairing `k` and `-k` (`(-1)^k i^k = (-i)^k`); step 3: `m` gives `2^{1-m} e^{3aT/4} <= 10^{-15}` from `(m-1) log 2 >= 3aT/4 + 15 log 10`; step 8: monotonicity of `z^{L+1}/(L+1)!` in `z` | REVIEW49 lines 71, 75 | yes | no |
| rp-propagation step 5: the cut norm `<= J` "each inner site has one outgoing edge across the cut, each outer site one incoming edge" | REVIEW49 line 75 ("with cut norm at most `J`"); reason not printed | yes: Schur test on a straight cut | no |
| rp-diamond step 5: cross terms `<Q Psi, E (1-Q) Psi> = 0` since `E` commutes with `Q`; `<Psi,E Psi> - p_1 = (1-w)(p_2 - p_1)` | REVIEW49 line 21 ("mixture of the conditional probabilities") | yes | no |
| rp-columns step 2.4, step 1.6 (`|G_{yo}| <= 1/b`, `|\hat G| - |G|` bound) | REVIEW49 lines 132, 141 (the bound `2e/b + e^2` printed, the reason `|G| <= 1/b` not) | yes: `||G|| <= 1/b` for nonreal `zeta` | no |
| rp-numerics items 3, 9 layout; item 5 `5.47` | REPORT49 lines 87 to 99, 182 to 192; the two figures: REVIEW49 line 67 | yes | no |

## Unresolved

1. `rp-propagation` lists `z-finite-time`, `ft-costs` in its head and dagrows row because step 5 cites them by `\nref`. The proof reproves the volume inequality completely (steps 5 to 8); the cited nodes state the general inequality only in proof steps (their statements give the tabulated times, respectively `L = 21, 48`). By rule 10 a citation that only attributes belongs in a remark, in which case the head would read `none`. I left it because head, dagrows, NODEMAP and dag.md agree with each other as they stand; both nodes are `accepted`, so no closure problem arises. The owner decides.
2. `rp-contraction` (c) ends with "for the exact dilated wave `Psi = Psi_t` of `tn-dilation` the exact vacancy contraction equals the escape `P_R(t)`". It is conditional on the contracted vector being `Psi_t`; REVIEW49 line 175 says only "the exact normalized vacancy equals escape in the one-particle sector". Left (it is the definition of the quotient applied to the one-particle vector).
3. `rp-tree` remark Comparison cites "the unit-ball criterion of REVIEW47" without a node id; it is the criterion of `fm-tree` (d) (sup-norm charge), but the rename table of `fm` was not consulted for a display. Left.
4. `rp-numerics` item 9 uses the report's phrase "ratio new/old (report)" for the rounded ratio column; the referee's raw ratios are given only for the cap-16 response row. Nothing else is recomputed. Left (labelled).
5. `rp-open` and `rp-numerics` do not reproduce the description of the figures and the file links of REPORT49 (lines 101 to 103, 138, 149, 196, 232); the data files are named in the provenance. Left.

## Counts

- Formula displays compared: 31 (`rp-diamond` 5 formulas and the radii; `rp-contraction` 4; `rp-propagation` 6; `rp-tree` 3; `rp-residual` 4; `rp-columns` 8 including `e_K`, (1) to (3) and the observable; `rp-numerics` 0; `rp-open` 0), plus the formulas inside the steps (about 60).
- Tables compared cell by cell by script: 9 (about 560 entries: the reference table 77, the selection tables about 130, the profile tables of items 3, 8 about 50, the 16^2 tree tables 135, the 32^2 table 81, the repeat table 8, the control table); stated numerical constants of the prose compared by the token script: about 450 in `rp-numerics`, 20 in the other nodes.
- Corrections: 7. By severity: **A: 1** (`rp-residual` general definition of the all-current-sibling test moved out of the statement), **B: 0**, **C: 6** (`rp-propagation` step 5 wording; `rp-tree` Scope (ii) inference removed; `rp-numerics` the `5.47` label, the `0.01` column, the ratio column; `reviews/rp-residual.md` Gaps).
- Files touched: `nodes/rp-residual.tex`, `rp-propagation.tex`, `rp-tree.tex`, `rp-numerics.tex`, `reviews/rp-residual.md`, this file. `consolidation/dagrows/rp.md` unchanged (so `tools/dag.py assemble` was not run). `nodes/test.sh rp`: COMPILED, no overfull box, no missing character (the one "undefined" line of its output is a font-shape warning of the class). `tools/dag.py check`: no error for an `rp-` row (only the missing `dg-` files of another agent).

## Owner's decisions (2026-12-05)

1. **The severity-A correction stands** (rp-residual: the statement is in the referee's wording, for general
   bounded root tests with the two-Gaussian example; the general definition of the test is a marked reading).
2. **rp-propagation, dependencies.** `z-finite-time` and `ft-costs` stay in the head: step 5 cites the proof
   steps of those nodes in which the general inequality is derived, and the node repeats the derivation. Both are
   accepted; the head, the dagrow and the citations agree.
3. **rp-contraction (c).** Left: the sentence is conditional as written ("for the exact dilated wave").
4. **rp-tree, "the unit-ball criterion of REVIEW47"** without a node id: left as an attribution in a remark.
5. **rp-numerics.** The labels the audit added stand: the ratio 5.47 is computed from two printed timings; the
   0.01 column of the selection table and the ratio column of the 16² tree table are the report's, not
   recomputed by the referee.

The audit's table of supplied passages has no entry of new mathematics. No supplemental referee pass is
commissioned for this prefix.
