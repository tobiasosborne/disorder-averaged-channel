# Audit of prefix cg (REPORT50, REVIEW50): collective Gaussian modes of the dilated lattice walk

Method. The eight nodes `nodes/cg-*.tex`, the eight records `reviews/cg-*.md`, `consolidation/rename/cg.md`, `consolidation/dagrows/cg.md`, the `cg-` rows of
`consolidation/NODEMAP.md` and of `dag.md` were compared with REPORT50 (272 lines) and REVIEW50 (144 lines), both read in full (line numbers are those of the Read tool).
The scripts `review50_scratch/exact.py`, `exact.log` and `scratch50/spectrum.csv` were read where a number depended on them. Every number of four digits or more in the nodes
was compared by a token script with REPORT50, REVIEW50 and `exact.log`, and the reverse (five digits or more). Numbers of the nodes not in these sources: `1000`, `2309`
(the ratio 2309/1000 of `ft-certificate`), `130321` (= 361^2), `5.331`, `21837.8` (= (sigma t)^2 at Jt = 1 and 64, computed in the remark Reading (ii) of `cg-numerics`), `1216` (a token
join). Numbers of the sources not in the nodes: the floating-point digits of `exact.log` (the nodes print the referee's rounded values), `0.000083` (the report's rounding of
`0.00008284`), `13681815.` (a token join). Every cell of the five tables of `cg-numerics` (nine-time spectra, volume table, hierarchy table, counts table, residual table)
was compared with REPORT50 sections 4.2, 4.3, 5.1, 5.2 and the stability table and replacement wording with REVIEW50 lines 116 to 125: identical. I checked by hand the
arithmetic of the pinning step (1/2 - 1/196 - 1/28 = 45/98; (45/98)^2 > 1/16), the identity `Y = Z/t`, the integral `int_0^t s L'(s) ds + int_0^t L = t L(t)`, and the
two-term expansion of the pair Gram `2 Re <h_x, h_y>`.

## The six points of the brief

**(1) Supplied passages (cg-obstruction).** See the table "Supplied passages" below. None of the four is new mathematics: three are routine algebra whose conclusion is printed
in REPORT50 line 134 and REVIEW50 line 84, the fourth is printed in REVIEW50 line 85. The node already records them in a remark; I added the line references to that remark.

**(2) cg-gram, trace class of `G_s` on the plane.** Not printed. REVIEW50 line 22 says "trace-class raw and centered Grams and admissible full phase shifts `s in l^2`"; REPORT50 line 57 says
"a positive trace-class occupation matrix". The node's statement (c) asserted that `G_s` (any real `s in l^2`) is real symmetric positive semidefinite and trace class. It is a trivial
consequence of `G_s = G + sigma^2 (mu - s)(mu - s)^T`, but it is not printed, so it was **moved** out of the statement (c) to a new remark "Not refereed." The statement now says it for
`G_0` and `G` only. No other node uses the property for `s != 0` (checked: `cg-optimum` (f) uses the centered `G`, `cg-volume` uses `G_0` and `G`).

**(3) Dependency list of cg-volume.** Head: `sp-frame, cg-gram`. dagrows: `sp-frame, cg-gram`. Statement cites `sp-frame (b)` (setting) and `cg-gram` (setting of (b)); the proof cites
`sp-frame` nowhere but in the statement and `cg-gram (1)` in step 3 (centered Gram). The three agree. The same check for the other nodes: `cg-gram` (`sp-frame`), `cg-optimum` (`cg-gram`,
`mm-reached`), `cg-rotation` (`ft-certificate`), `cg-moving` (`cg-gram`, `cg-optimum`), `cg-obstruction` (`cg-gram`, `cg-optimum`), `cg-open` (five) agree between head, dagrows, dag.md and the
\nref citations. `cg-numerics`: head and dagrows list `cg-gram, cg-optimum, cg-rotation, cg-volume`, but the statement cited only `cg-optimum` and `cg-rotation` (`cg-gram` only in `\units`,
`cg-volume` only in a remark): **corrected** by two citations in the statement (see the table of `cg-numerics`).

**(4) Numbers of cg-volume and cg-numerics, and their sources.**
- cg-volume (c), step 4: `3.98617e-9` (REVIEW50 line 96, "to upward rounding"; `exact.log` line 4: `3.986161821104636e-09`), `< 2.598e-5` (REVIEW50 line 96; `exact.log`: `2.5976367892807526e-05`),
  `< 2.259e-8` (REVIEW50 line 96; `exact.log` line 6: `2.258548738159331e-08`, the column `6(sigma t)^2 L` at `r = 180, t = 64`). The report prints the looser `4.4e-9`, `2.7e-5` (REPORT50 line 187) and `3e-8` (line 205);
  the node's remark *Repair* says so and carries the referee's values (both are valid upper bounds). The values are double-precision evaluations of a closed form, not interval arithmetic: the statement (c) did not say so,
  **labelled** now ("evaluated in double-precision floating point by the referee; the printed values are the computed values rounded upward"). The size `8 * 361^4` bytes, about 136 GB, is in both sources (REPORT50 line 205, REVIEW50 line 96).
- cg-numerics: the nine-time spectra and ranks, the volume table (including `170/454/788`, `297/756/995`, `505/942/1065`), the hierarchy fractions, the counts and the residual table are the **report's** (lines 177 to 185, 193 to 199, 213 to 215, 234 to 239, 251 to 254), cell for cell.
  From the **referee**: the replacement wording (REVIEW50 line 116: `34.5665 +- 0.1610`, `17.3613 +- 0.0354`, matched crossings `60/149/249` on both squares at 4.7, `408/590/621` and `505/942/1065` at 64); the stability table (lines 119 to 123; checked against
  `scratch50/spectrum.csv` rows 4.7/squeezed/61 and 62: `.8981556` and `.9009304`, so the column is the centered-and-squeezed one the node names); `17.19094129` vs `17.19093791` (line 125); the relative changes and the two kinds of errors (line 127);
  the boundary probabilities `5.57e-5`, `0.05029` and the 40-field numbers (line 128); the hierarchy decimals (line 129); `(m, L) = (513, 347224), (599, 34722537)` (line 133); the score cutoffs, masses, log counts, the exact-zero repair
  and the two integers (line 135); the exterior-charge changes and nonzero ratios (line 137). The report's triple `60/149/249` at 4.7 is for 200 fields on the 33-square against `62/152/251` for 2000 fields on the 25-square; the node says so in the remark Reading (iii).
  The sentence on the deterministic bound at radius 12 (REPORT50 line 187, REVIEW50 line 125) was only in a remark of the node; it is now in the statement (**B**, restored).

**(5) Symbols.** `\mathsf d`: in `cg-optimum` the annihilators `\mathsf d_k` of the squeezed eigenmodes (defined in (b) before use, one meaning); in `cg-numerics` the overlap `\mathsf d_a = \mathsf O_{oa}` (defined in the estimator before use, one meaning;
`\mathsf d^\top W` is the vector of the `\mathsf d_a`). `\mathsf Z`: in `cg-obstruction` the generic Hilbert-Schmidt operator of step 5 (defined at use); `Z` in the same node is the standard normal of the setting (a different, italic letter);
`Z` in `cg-volume` is the array with columns `\partial_{v_y}\Psi/\sigma` (defined in step 1). Within each node each symbol has one meaning, except the following, which I **corrected**:
(i) `cg-obstruction` used `A_x = sum_E P_E n_x P_E` while `A` is the adjacency matrix of the same node and a reserved symbol of the dictionary: written `\overline n_x`;
(ii) `cg-numerics` used `B` for the number of batches and, in the paired-error formula, `B_i` for the 33-square traces, `A_i` (reserved `A`) for the 25-square traces, and `n` for the side of a square and for the number of fields:
the traces are now `\mathsf y_i, \mathsf y_i'`, the side is written in words. Left (see Unresolved): `alpha_x` and `alpha_f` in `cg-obstruction`; `n_x` and `n_k` in `cg-moving`.

**(6) Statuses and floating point.** Statuses in the heads, in NODEMAP and in dag.md agree: `cg-gram`, `cg-optimum`, `cg-rotation`, `cg-moving`, `cg-obstruction`, `cg-volume` accepted; `cg-numerics` numerics; `cg-open` open. No sampled number occurs in an
accepted statement. The only floating-point numbers in an accepted statement are the three evaluations of `cg-volume` (c) (now labelled); `cg-rotation` and `cg-gram` mention the 3x3 check only in remarks labelled as code checks.
Each accepted statement is one of the referee's eligible statements (REVIEW50 line 144: "A, B including B.5, C, D, E including E.4 and the conditional E.5, and F with its radius-zero repair"); the verdict rows are CORRECT (rows 1 to 3), and the one repair
(radius zero, REVIEW50 line 94) and the replacement sentence of B.5 (line 41) are applied (`cg-volume` remark Repair and step 2; `cg-optimum` remark Repair). Two accepted statements contained a sentence not printed by the sources: `cg-gram` (c) (point 2) and `cg-optimum`
(setting: "on a finite patch every such family is implemented by a displacement and a metaplectic unitary of the flat Lebesgue representation"). The second is **moved** to the remark Reading (ii) of `cg-optimum` as "Not refereed" (no proof of the node uses it).

## Per node

### cg-gram: corrected
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1) and all formulas of (a) | REPORT50 lines 33 to 43; REVIEW50 lines 16 to 22 | none: `G_s`, `B_s`, `<a_x>`, `sum mu_x = t`, `G_s = G + sigma^2 (mu-s)(mu-s)^T`, `G 1 = 0`, `G_0 1 = sigma^2 t mu`, `0 <= tr G <= tr G_0 <= (sigma t)^2` identical | - | - |
| (b) | line 45, 57; REVIEW50 line 22 | none (amplitude `-i sigma t/sqrt N`; vacuum after mean displacement) | - | - |
| (c) | REVIEW50 line 22 ("trace-class raw and centered Grams"); REPORT50 line 57 | the statement asserted: `G_s` (all real `s in l^2`) is real symmetric PSD and trace class; only `G_0`, `G` are printed | A | corrected: statement restricted to `G_0`, `G`; `G_s` moved to a remark "Not refereed."; step 4 and Reading (v) reworded |
| step 1 | lines 47 | `tr G = tr G_0 - sigma^2 ||mu||^2` (rank-one identity) and `tr G_0 = sigma^2 sum E||K_x delta_o||^2`: routine consequences of printed identities | C | left (not new) |
| step 2 | line 49 | none | - | - |
| step 3 | lines 51 to 55; REVIEW50 lines 26 to 30 | none; "total area t^2" is the referee's (the report: two triangles of area t^2/2) | - | - |
| step 4 | lines 57; REVIEW50 line 31 | none | - | - |
| proof structure | lines 47 to 57 | no passage of the report's proof omitted; no step added beyond the routine ones above | - | - |
| dependencies | head `sp-frame`; dagrows `sp-frame`; statement and step 1 cite it | agree | - | - |
| review record | lines 7, 14 to 31, 104, 142, 144 of REVIEW50 | all line numbers right | - | - |

### cg-optimum: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (1), (2) | REPORT50 lines 61 to 63; REVIEW50 lines 35 to 37 | none | - | - |
| (c), (3) | lines 65 to 72; REVIEW50 lines 38 to 40 | none: `sum_{k>m} g(n_k)`, equality in the frame of (b), fixed-`s` and passive versions (`sum n_k(s)`, no `g`) as printed | - | - |
| (d), (e) | lines 74, 61; REVIEW50 lines 35, 39 | none (constants `L+1`, `D_k`, one-sided, single time) | - | - |
| (f) | lines 76 to 78; REVIEW50 line 40 | none; "(2) holds" on the plane is implied by "the explicit squeeze frame realizes equality" and by REVIEW50 line 35 ("the centered theorem holds ... on the plane") but is not printed in so many words | C | left, see Unresolved |
| (g), step 5 | lines 82; REVIEW50 line 41 | none (`2G - 2 sigma^2 Cov_v(k)`, `h_x`, `2 Re <h_x,h_y>`) | - | - |
| setting | none in the sources | parenthesis "on a finite patch every such family is implemented by a displacement and a metaplectic unitary ..." not printed | A | corrected: removed from the statement, put in the remark Reading (ii) as "Not refereed" |
| step 1 to 4 | lines 63 to 78 | no passage omitted | - | - |
| remark Repair | REVIEW50 line 41 | quotation exact; the report's sentence is REPORT50 line 262 | - | - |
| dependencies | head `cg-gram, mm-reached`; dagrows same; statement (g) cites `mm-reached` | agree | - | - |
| review record | lines 8, 33 to 41, 35, 37 to 41, 38, 39, 104 to 106 | right | - | - |

### cg-rotation: faithful
Statement (a) to (e) against REPORT50 lines 86 to 100 and REVIEW50 lines 45 to 49: the rotated generator, `sigma O_{kx} sqrt j`, `4 + 2N`, the residual inequality (2), `delta sqrt(e_c e_r)`, the transport of `ft-certificate` (a) to (e) with the rounding allowances not transferring,
the `D_4` argument (`r^2 = I`, `r^2 = -I`, signed permutations, negative stabiliser, total degree commutes) are identical. `ft-certificate` has the parts (a) to (e) and the ratio `2309/1000`, so the hypotheses cited exist.
| location | source | what differed | severity | action |
|---|---|---|---|---|
| (e) | REPORT50 line 100 | the Gram matrices `G_0`, `G_mu`, `G_s` are restated in the statement, not cited by `\nref{cg-gram}`, so that the head lists only `ft-certificate`; the proof does use them | C | left, see Unresolved |
| dependencies | head `ft-certificate`; dagrows same | agree with the \nref citations | - | - |
| review record | REVIEW50 lines 9, 43 to 49, 107, 137, 144 | right | - | - |

### cg-moving: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (1) | REPORT50 lines 106 to 114; REVIEW50 lines 53 to 61 | none: `W q W^* = Omega q`, `W p W^* = Omega^{-T}(p + 2c)`, `-(Omega^{-T} cdot c)^T q + (1/4){...}`, `Theta = dot Omega Omega^{-1}` identical up to the renaming `B -> Omega`, `K -> Theta` | - | - |
| (b) | lines 116; REVIEW50 lines 59, 62 | none; the formula `sum_k g(n_k)` for the total occupation of `chi` is derived from the two blocks and is flagged in Reading (ii) | C | left (routine) |
| step 1, 2 | lines 114, 116 | none; no passage omitted | - | - |
| review record `reviews/cg-moving.md` | REVIEW50 line 59 | the quotation "Direct inputs are A and B ..." was attributed to steps 1 and 2 (lines 61, 62); it is in Record D, line 59 | C | corrected |
| dependencies | head and dagrows `cg-gram, cg-optimum`; both cited in statement and proof | agree | - | - |

### cg-obstruction: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), (3), constants `p_Lambda`, `varpi = (1/2) 38^{-D}`, `gamma = p varpi^2/(16 N)`, `Jt >= 1/varpi`, `m <= N-2`, `(N-m-1) g(...) >= (N-m-1)(sqrt(gamma) sigma t - 1/2)` | REPORT50 lines 120 to 129; REVIEW50 lines 66 to 81 | none | - | - |
| (c) | lines 138; REVIEW50 line 86 | none (`sum_{k>m} sqrt(theta_k)`, exactly one zero, no rate) | - | - |
| (d) | lines 140; REVIEW50 line 87 | none (`theta (sigma t)^2/2`, `g(theta (sigma t)^2/2)`, "neither a positive theta nor an effective onset") | - | - |
| steps 1 to 5 | lines 132 to 140; REVIEW50 lines 83 to 87 | none; passages added by the writer: see "Supplied passages" | - | left (routine) |
| (c), step 4 | REVIEW50 line 86 uses `A_x`; `A` is the adjacency matrix in the same node | `A_x` in the node | C | corrected to `\overline n_x`, recorded in the remark Reading (i) and in `rename/cg.md` |
| remark Reading (ii), Supplied | - | Reading (ii) mentioned a "parenthetical" that no longer exists in the step; the remark Supplied had no line references | C | corrected (wording, line references) |
| dependencies | head and dagrows `cg-gram, cg-optimum` | agree | - | - |
| review record | REVIEW50 lines 9, 64 to 87, 81, 85, 142, 144 | right | - | - |

### cg-volume: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (a), (b) | REPORT50 lines 144 to 149; REVIEW50 line 91 | none (`c_a = 2 J sinh a`, `L_r = 2 sqrt2 J e^{-ar}(e^{c_a t} - 1)/c_a`, `2L`, `6L`, `r >= 0`) | - | - |
| (c) | REVIEW50 line 96 | numbers right; floating point not stated | C | corrected (label) |
| step 1, 2 | REPORT50 lines 151; REVIEW50 lines 93, 94 | none; the node adds "using `W delta_o = delta_o`", "Schur test", "each side carries" (routine, the node's remark Reading (iv)) | C | left |
| step 3 | REPORT50 line 153; REVIEW50 line 95 | "Dividing by `sigma t`": the array `Z` has columns `partial Psi/sigma`, `Y = Z/t`; the division is by `t` | A | corrected |
| step 4 | REVIEW50 line 96 | none | - | - |
| dependencies | head `sp-frame, cg-gram`; dagrows same; statement cites `sp-frame (b)` and `cg-gram`; step 3 cites `cg-gram (1)` | agree | - | - |
| review record | REVIEW50 lines 9, 89 to 96, 91, 94, 96, 144 | right | - | - |

### cg-numerics: corrected
| location | source | what differed | severity | action |
|---|---|---|---|---|
| A (system, estimator, uncertainties), (1) `W_{ax}` | REPORT50 lines 159 to 167; REVIEW50 lines 115 to 127 | none (jackknife formula, `B = 20`, `B = 4`, 2000/200/40 fields, seeds) | - | - |
| tables B, C, D (counts), E | REPORT50 lines 177 to 185, 193 to 199, 213 to 215, 234 to 239, 251 to 254 | none, cell for cell | - | - |
| replacement wordings, stability table, exact-zero repair | REVIEW50 lines 116, 119 to 125, 133 to 138 | none | - | - |
| A, "Open `n x n` squares with `n = 25, 33, 41`" and the paired-error formula with `A_i`, `B_i` | REVIEW50 lines 117, 127 | `n` for the side and for the number of fields; `B` for batches and for traces; `A` reserved | C | corrected |
| A (estimator), B (volume) | REPORT50 line 187, REVIEW50 line 125 | the statement cited neither `cg-gram` nor `cg-volume` though the head and dagrows list them; the report's sentence on the radius-12 bound was only in a remark | B | corrected: restored in the statement with the citation |
| omissions | REPORT50 lines 217 (figure maps), 219 (list of CSV and figure files), 272 (reproduction) | not reproduced (descriptive; the scripts and files are named in the head) | B | left |
| dependencies | head and dagrows `cg-gram, cg-optimum, cg-rotation, cg-volume` | now agree with the statement | C | corrected |
| review record | REVIEW50 lines 10 to 12, 113 to 138, 142, 144 | right | - | - |

### cg-open: faithful
Items (a) to (f) against REPORT50 lines 258 to 270 and REVIEW50 lines 87, 128, 138, 144: the odds (about 15% at 4.75 with up to `5e7` keys; below 5% at 6 and `1e8`; below 1% at 8), the next test, the horizon `4.700`, the floor `0.014545770`, the interval `0.000009658` are identical.
No proof; no sampled number inside a result. Dependencies (head, dagrows, \nref in the statement) agree; `fc-curve` and `fc-relaxation` are not dependencies (Reading (iii)). Review record: right.

## Supplied passages (cg-obstruction)

| passage supplied by the writer | printed in REPORT50 or REVIEW50 (line) | routine algebra? | new mathematics? yes/no |
|---|---|---|---|
| Step 1.2 (i): one of the two extreme sites meets `\|(Xi_f)_{kk} - alpha_f\| >= varrho_f/2`, because the two extreme diagonal entries are `+-varrho_f/2` and `alpha_f` is one number | the conclusion: REPORT50 line 134 ("One of the extreme sites `k` satisfies ..."), REVIEW50 line 84 ("Select the deterministic extreme site `k` with `\|F_kk - a\| >= R/2` before drawing the pinning event"); the reason is not printed | yes: if both `\|R/2 - a\|` and `\|-R/2 - a\|` were `< R/2`, then `a` would lie in `(0,R) cap (-R,0) = empty` | no |
| Step 1.2 (ii): the same-energy part of `<varphi, (X_f - alpha_f) delta_o>` is `varphi_o (<varphi, Xi_f varphi> - alpha_f)` | the magnitude bound: REPORT50 line 134 ("the diagonal term has magnitude at least `b_Lambda R_f (1/2 - 1/196)`"), REVIEW50 line 84 ("the same-energy contribution has magnitude at least `bR(1/2 - 1/196)`"); the explicit form is not printed | yes: `delta_o = varphi_o varphi + delta_perp`, `X_f varphi` projected on `varphi` equals `<varphi, Xi_f varphi> varphi` (time average of a constant), the cross term with `delta_perp` carries the multiplier `t^{-1} int e^{is(E_0 - E)} ds`, which the report bounds separately (I rederived: the identity holds exactly, with `alpha_f` subtracted from the `varphi`-component only) | no |
| Step 1.2 (iii): `f^T G f = (sigma t)^2 E\|(X_f - alpha_f) delta_o\|^2`, from (1) with `sum_x f_x K_x = t X_f` up to the shift | REPORT50 line 134 ("By (1), `f^T G f` divided by `(sigma t)^2` is the expected squared norm of `(T_f - a_f) delta_o`"), REVIEW50 line 84 ("`f^T G f = (sigma t)^2 E\|(T - a) e_o\|^2`"); the intermediate `sum f_x K_x` is not printed | yes: `sum_x f_x (K_x - mu_x) delta_o = t (T^full - a^full) delta_o`, and the midrange shift cancels from `T^full - a^full` (the report says "This leaves the centered dwell unchanged") | no |
| Step 1.3: the sum `sum_{k>m} g(n_k)` contains the zero eigenvalue (so only `N-m-1` terms are bounded below) | REPORT50 line 136 ("Apply 3.2 step 2 to the `N-1` nonuniform eigenvalues and the exact uniform zero"), REVIEW50 line 85 ("B allows the discarded set to include the one zero, accounting for the factor `N-m-1`") | the statement is printed, not supplied | no |
| other passages of the node not in the sources, found by this audit: `cg-obstruction` step 1.1 `sigma v_j <= J`, `-E_0 <= 37J` giving the denominator bound `38J` (the report prints the bound `38J`); step 1.4 `G_infty >= gamma (I - 11^T/N)` by passing to the limit in (2) (the report: "By the explicit lower bound exactly one `eta_k` vanishes"); `cg-gram` step 1 `tr G = tr G_0 - sigma^2\|mu\|^2`; `cg-moving` `chi-dot` computation and `(1/4) tr(2(I+4G)^{1/2} - 2I) = sum g(n_k)`; `cg-volume` "`W delta_o = delta_o`", "Schur test", the monotonicity of `L_r(s,a)` in `s` | each follows in one line from a printed identity | yes | no |

## Unresolved

1. `cg-rotation` (e) restates the matrices `G_0`, `G_mu`, `G_s` of `cg-gram` in its statement instead of citing `\nref{cg-gram}`, so that its head lists only `ft-certificate`. The proof does rest on them (the commutation with `D_4`). Citing `cg-gram` would make the dependency honest and is harmless (`cg-gram` is accepted); I left it because head, dagrows and dag.md agree with each other as they stand. The owner decides.
2. `cg-optimum` (f): the sentence "(2) holds" for the plane frame (the squeezed eigenmodes of the countable product) is not printed in these words; REPORT50 line 78 ("The explicit squeeze frame realizes equality") and REVIEW50 line 35 ("The centered theorem holds at each finite time on the plane for finite `m` in implementable field Gaussian frames") support it. Left as is.
3. `cg-obstruction` uses `alpha_x = E<delta_o, \overline n_x delta_o>` in (c) and `alpha_f = E<delta_o, X_f delta_o>` in step 2 (the report's `\alpha_x` and `a_f`); different subscripts, same kind of object, different objects. `cg-moving` uses `n_x` (particle projector) and `n_k` (occupation eigenvalue) as the report does. `cg-obstruction` has `Z` (standard normal) and `\mathsf Z` (Hilbert-Schmidt operator). All three are within the node, defined where used; left.
4. `cg-obstruction` (b): "One mode (the uniform one) can be kept exactly in vacuum by `cg-gram` (b), which accounts for the factor `N-m-1`": the referee attributes the factor to B allowing the zero eigenvalue in the discarded set; the report (line 130) says the uniform vacuum permits freezing one mode. Both are in step 3; left.
5. `cg-numerics` omits the description of the figure maps and the list of output files and the reproduction paragraph (REPORT50 lines 217, 219, 272). Left (the scripts are named in the head).

## Counts

- Formula displays compared: 29 (`cg-gram` 6, `cg-optimum` 9 including the covariance blocks, the occupation, the bound and the pair Gram, `cg-rotation` 3, `cg-moving` 3, `cg-obstruction` 6, `cg-volume` 5, `cg-numerics` 1), plus the formulas inside the steps (about 60).
- Tables compared cell by cell: 5 (about 330 entries); stated numerical constants of the prose compared by the token script: about 140.
- Corrections: 12. By severity: **A: 3** (`cg-volume` step 3 divisor; `cg-gram` (c) trace class of `G_s`; `cg-optimum` metaplectic parenthesis), **B: 1** (`cg-numerics` statement restored with the radius-12 bound), **C: 8** (`cg-volume` (c) label; `cg-obstruction` `A_x`; `cg-obstruction` Reading and Supplied wording; `cg-numerics` `n`, `A_i`, `B_i`; `cg-numerics` citations of `cg-gram` and `cg-volume`; `cg-moving` review line reference; `rename/cg.md` two rows; `cg-gram` Reading (v) reworded with the A-correction).
- Files touched: `nodes/cg-gram.tex`, `cg-optimum.tex`, `cg-obstruction.tex`, `cg-volume.tex`, `cg-numerics.tex`, `reviews/cg-moving.md`, `consolidation/rename/cg.md`, this file. `nodes/test.sh cg`: COMPILED, no overfull box, no missing character. `tools/dag.py check`: no error for a `cg-` row (only the missing `cp-` files of another agent).

## Owner's decisions (2026-12-05)

1. **The three severity-A corrections stand** (cg-volume step 3: the divisor is t; cg-gram (c): the claim about
   G_s on the plane for general s in l² is a remark marked "Not refereed."; cg-optimum: the metaplectic
   parenthesis is in the Reading remark as not refereed). Each removed something the sources do not state; no
   statement of an accepted node lost a refereed part, and no other node uses the removed sentences.
2. **cg-rotation (e), dependency.** No dependency on `cg-gram` is added: the node restates the definition of the
   matrices, and the commutation with D_4 is proved in place (relabelling of the Gaussian law, symmetric launch).
   A restated definition is not a use of a result.
3. **cg-optimum (f)** ("(2) holds on the plane"): left; REPORT50 line 78 and REVIEW50 line 35 support it.
4. **Letters** inside cg-obstruction and cg-moving: left, each defined where used.
5. **cg-obstruction (b)**, the origin of the factor N − m − 1: left; both readings are in step 3 and give the same
   count.
6. **cg-numerics**: the figure descriptions, the list of output files and the reproduction paragraph stay in the
   report; the node names the scripts.

The audit's table of supplied passages has no entry of new mathematics. No supplemental referee pass is
commissioned for this prefix.
