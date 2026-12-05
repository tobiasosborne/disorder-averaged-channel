# Audit of prefix js (REPORT36, REVIEW36): sharper enclosure, conditional coupling scale, three obstructions

Method: the eight nodes, the eight review records, `consolidation/rename/js.md` and `consolidation/dagrows/js.md` were compared with REPORT36 and REVIEW36 (both read in full; line numbers are those of `cat -n`), under `consolidation/AUDIT_BRIEF.md` and `NODE_BRIEF3.md`. Statements were compared with REVIEW36 section 9 (accepted statements 1 to 7) and with the report's text. Dependency lists were compared by script (head against the `\nref` of the `statement` and `proof` environments; remarks excluded). Statuses were compared with NODEMAP and `dag.md`. After the corrections `nodes/test.sh js` prints `COMPILED` (24 pages, no overfull box over 5 pt, no missing character; the one "undefined" line of its report is a font-shape warning, not a reference), `tools/dag.py assemble` ran and `tools/dag.py check` reports no error on a js row (its 28 errors are on zb, cx and one `zbt` file). Statements that are the auditor's own reading are said to be.

## The points of the brief

**(1) js-enclosure, parts (a) theta > l/2 and (c) the Abel floor.** (a): the report (section 3 step 4) and the referee (section 1 step 4) prove theta > l/2 for l >= 10^7 from log(4Ml) <= L+1, 41L/[40(m+2)] < 41L/l, m+2 > l/40, log(4M) < 1. The node states "Moreover theta > l/2" inside the statement that fixes l >= 10^7; the same range, the same inequality (strict, with l/2), nothing stronger. (c): report section 4 step 1 and REVIEW36 section 2 step 1: "the original first inequality of r-floor (2) gives Q^A_d(eta) >= c_- e^{-theta_+ d} at its unchanged eta = e^{-10 l^{3/2}}/2", the loss being at most 9L per unit of d for l >= 10^7. The node states: every integer d >= 1, at the width eta = (1/2) e^{-10 l^{3/2}}, c_- the constant of r-floor (1), bound c_- e^{-theta_+ d}. The range d >= 1 and the width are those of r-floor (2) (its statement: "for every integer d >= 1, on the full lattice and at the Abel width eta = zeta/2"); "on the full lattice" is r-floor's phrase, not the report's (Unresolved 4). The proof step 7 is the report's step with the same loss expression 647 l^{-3/2} - log(1-8L/l) - log(1-1/l) + 1/l and the same arithmetic 8.01 L + 647/3000 + 1.01 + 1 < 9L for L > 16. Both promoted parts are identical in hypothesis and range to what is proved; both are labelled in Reading (iv) as proof steps listed as parts of the statement. Faithful.

**(2) js-criterion: the hypothesis is not asserted.** The statement opens with a bold sentence that the hypothesis (1) is NOT PROVED and that nothing asserts it; the hypothesis is stated as "Hypothesis (NOT PROVED; an open estimate)" with "There are A_1, n_*" and not as a claim; the only assertions are (2) and r_- = r_+ under "If (1) holds". The remark "Not proved" repeats it with REVIEW36 line 10. The one-line row says "hypothesis (5.5) NOT PROVED". The node, the review record and the row agree with the verdict "CORRECT as a conditional implication" and with accepted statement 4 ("The displayed mass bound is a hypothesis"). Faithful.

**(3) js-entropy against REVIEW36 section 6, character by character.** Compared: the setting (full rectangle {0,1,2} x {0,1}, E = 0, 0 < h <= 1/8; ports the bottom sites of columns 0 and 1; source x = (0,1) the only fresh site; detector column 2; exterior order y = (1,1), t' = (2,1), z' = (2,0); the referee's t' is written \hat y, a rename); step 1 (centre potentials 1+h^2/u^2, u^2+h^2u, 1/u; pivots 1/u, u^2, 1; G_0 e_y = (1, h/u^2, h^2/u)^T; (G_0)_{z'z'} = u + h^2u^2(1/u^2 + h^2/u^4) = u + h^2 + h^4/u^2; K, b', s'; the five strict inequalities of the open set; h^2/2 < ||K|| < 2h^2; s' >= h^2(u/2-3/2) >= h^2 u/3 as u >= 9; at the centre K = h^2, h^2 <= b' <= 2h^2, s' >= h^2 u); step 2 (l = b'/(v-K); w_1, w_2; shifts h^2 l/b' and s'+b'l; g = h(1+l); l_0 = -1-1/h; cap l_0 <= l <= l_0+2/h; |1+l| <= 1/h; |(w_2)_y| <= h|(G_0)_{yz'}| + h|1+l||(G_0)_{yy}| < h+2 < 3; |(w_2)_{z'}| >= hu/2-1 >= hu/3; squared norm off the detector <= 1+4/h^2+9; (hu/3)^2 >= 1+4/h^2+9 after multiplication by h^6 and h <= 1/8; source ratio [1+(b'/(hl))^2+h^2||G_0e_y||^2]^{-1} >= 1/2 for |l| >= 1/h since 4h^4+4h^2 < 1); step 3 (Lambda = b'(s'+b'l_0); |b'l_0| <= 4h; Lambda >= (h^2/2)(h^2u/3-4h) >= h^4u/8 using u >= 48/h; at the centre h^4u/2; the factor e^{-Lambda(l-l_0)-(b')^2(l-l_0)^2/2}; interval [l_0, l_0+1/Lambda] for Lambda >= 256 gives >= e^{-2} and 1/h <= |l| <= 2/h; |h^2l/b'| <= 4/h; |K+b'/l| <= 2h^2+2h^3 <= 2; rho(K+b'/l) b'/l^2 >= rho(2) h^4/8; a'_h = e^{-2} rho(2) rho(4/h) h^4/32; at the centre the constants rho(2)h^4/4 and a_h = e^{-2}rho(2)rho(2/h)h^4/16); step 4 (Lambda_0(a) = max{256, 4[log(4M/a)]^2}; tilted probability <= M Lambda e^{-sqrt Lambda}/a <= 1/4 by log Lambda <= sqrt Lambda/2 and sqrt Lambda/2 >= log(4M/a); p >= 3/4; q <= 2Mh^4/sqrt Lambda <= 1/sqrt Lambda; p log(1/q) - log 2 >= (1/4) log Lambda - log 2; u >= max{16/h^4, 8 Lambda_0(a'_h)/h^4} gives (1/4) log(h^4u/8) - log 2; centre u >= max{16/h^4, 2 Lambda_0(a_h)/h^4}); the closing consequence. Accepted statement 6 (REVIEW36 line 232): a'_h, d''_0 = max{256, 4[log(4M/a'_h)]^2}, u >= max{16/h^4, 8 d''_0/h^4}, h^2/2 < ||K|| < 2h^2, entropy >= (1/4) log(h^4u/8) - log 2: identical (d''_0 is written Lambda_0(a'_h), said so in the statement). The report's own sketch (section 7.1 steps 1 to 3) agrees with the referee's repair in every constant the node uses, except that it gives the centre constants; the node's Repair and Centre remarks say that. Two sentences of the node are not in REVIEW36 verbatim: in step 3 "and the first density is at least rho(4/h)" (the referee has |h^2l/b'| <= 4/h in the same step and a'_h with rho(4/h); the report line 246 says the first density is at least rho(2/h) at the centre) and in step 5 "while (2) tends to infinity with u" (trivial). Both are consequences of the displayed formulas and are listed under Unresolved 2 only for completeness. No difference found. Faithful.

**(4) NODEMAP item numbers for the js rows.** The report's summary (REPORT36 lines 5 to 17) has eight items: 1 enclosure and finite-distance bound; 2 joining (4.1); 3 conditional scale (5.1) to (5.4); 4 criterion, PROVED MODULO (5.5); 5 density cap (6.1); 6 bounded-norm entropy obstruction (section 7.1); 7 reverse quarter moment (section 7); 8 conjecture. Correct citations for NODEMAP, row by row (the node `provenance` lines and the dagrows already use these numbers):

| row | NODEMAP says | correct |
|---|---|---|
| js-enclosure | summary items 1 and 2 | item 1 (item 2 is the joining bound, the node js-window; section 4 step 1 belongs to item 1) |
| js-window | summary item 3 | item 2 |
| js-scale | summary item 4 | item 3 |
| js-criterion | summary item 5 | item 4 |
| js-cap | summary item 6 | item 5 |
| js-entropy | summary item 7 | item 6 |
| js-quarter | summary item 8 | item 7 |
| js-open | summary item 10 | item 8 (item 4 is the one that carries (5.5)); the report has no item 10 |

NODEMAP was not edited.

**(5) Writer's own commentary.** Every remark of the eight nodes was read for mathematics that neither REPORT36 nor REVIEW36 contains. Remarks headed Reading (js-enclosure, js-criterion, js-quarter, js-cap, js-window, js-open, js-scale, js-entropy) contain only renamings, references and glosses, all marked as the transcriber's. In the unheaded remarks one sentence of the writer was found that neither source contains: js-window, remark Scope, "Thus (1) does not give the hypothesis of jc-criterion." The preceding sentences are REPORT36 line 118 and REVIEW36 line 66 (the dyadic series diverges; each tail supremum is bounded below by a positive constant), which already say it; the added sentence is the writer's gloss and was deleted (class C). All other unheaded remark sentences were traced: js-enclosure Scope (REVIEW36 lines 58, 158, 160, 163; REPORT36 step 4 "uniform under clipping"), Referee's audit (i) to (viii) (REVIEW36 lines 22 to 64, one-to-one), Check (REPORT36 section 8, REVIEW36 section 8); js-window Scope (REPORT36 line 118 and summary item 2; REVIEW36 lines 66 and 160), Check; js-scale Scope (REPORT36 lines 133, 155, 180; REVIEW36 line 72), Check; js-criterion Not proved (REVIEW36 line 10; REPORT36 line 180), Scope (REPORT36 lines 12, 13, 180; REVIEW36 line 161); js-cap remark on the actual tilt (REPORT36 section 6 step 4; REVIEW36 lines 94 to 96), Scope (REVIEW36 lines 162, 94; REPORT36 step 3); js-entropy Repair, Centre, Scope (REVIEW36 lines 150, 154, 158, 162; REPORT36 sections 7.1 and 9); js-quarter Scope (REPORT36 section 7 step 2 and section 9; REVIEW36 lines 108, 163), Check; js-open Scope, What the referee says is open (quoted verbatim, REVIEW36 lines 10, 14, 163), What failed (REPORT36 section 9, one-to-one; "as (7) of js-enclosure shows" is the report's "(3.4)" renumbered).

## Dependencies, cycles, reserved symbols

Head against statement and proof by script, before the corrections: js-criterion cited `sr-criterion` in its Setting ("as in sr-criterion") without listing it; js-open listed `js-cap, js-entropy, js-quarter, a-abel-rate, y-certified`, cited only in remarks. After the corrections: js-enclosure {jc-enclosure, b-upper, b-inputs, sr-window, r-floor, a-abel-rate, a-width}; js-window {js-enclosure, sr-window, r-floor, y-certified}; js-scale {jc-coupling}; js-criterion {js-scale, jc-coupling, sr-resampling, jc-criterion, sr-window, sr-criterion}; js-cap {jc-coupling, b-upper, js-enclosure}; js-entropy {jc-coupling, sr-resampling}; js-quarter {sr-quarter, js-enclosure}; js-open {js-criterion, js-scale, js-window, js-enclosure, jc-criterion}. All equal to the dagrows. Statuses in `dag.md` of every dependency of the accepted nodes: accepted (jc-enclosure, b-upper, b-inputs, sr-window, r-floor, a-abel-rate, a-width, y-certified, jc-coupling, sr-resampling, jc-criterion, sr-criterion, sr-quarter). No dependency on an unrefereed node. No cycle among the js nodes (js-criterion -> js-scale, js-window is not cited by js-criterion; js-window -> js-enclosure; js-cap -> js-enclosure; js-quarter -> js-enclosure; `tools/dag.py check` reports none). Statuses in `\nodehead` equal NODEMAP and `dag.md` (accepted x7, open x1). Cross-references to other reports ("REPORT2 (10)" form): none in the js nodes.

Reserved symbols: the renamings of `rename/js.md` (L -> varsigma, H_* -> Upsilon_*, H(y_m) -> J, A_rat sans-serif, W -> W_mark, t -> epsilon, c,d' -> bold c_i, c_x, xi_x -> omega_x, b',s',d' -> sans-serif b, s, Lambda, t' -> \hat y) were checked in every node and are used consistently. Left as in the table (not reserved by the report's usage, listed in Unresolved 5): unsubscripted `t` in js-enclosure (none found), `D` (the cutoff log(4l/h), as jc-window), `K` (Schur matrix in js-cap, js-entropy; `K` also an isolation scale in jc-enclosure, not met here).

## Per node

### js-enclosure: faithful
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (constants theta, theta_+, Upsilon_*, vartheta, j, B, C; parts (a), (b), (c)) | REPORT36 lines 5-10, 92-101, 116; REVIEW36 lines 178-187 | none (compared digit by digit with accepted statement 1) | | |
| steps 1 to 6, displays (4), (5), (6), (7), (1) = (3.1), (3.2), (3.3), (3.4), (3.5) | REPORT36 section 3 steps 1-6 | none | | |
| step 7, display (3) and (2) | REPORT36 section 4 step 1; REVIEW36 line 64 | none | | |
| remarks | REVIEW36 lines 22-64 | none | | |
| review record | REVIEW36 lines 7, 16-64, 178-187 | line references correct | | |

### js-window: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| remark Scope, last sentence of the second sentence group, "Thus (1) does not give the hypothesis of jc-criterion." | REPORT36 line 118; REVIEW36 line 66 | a sentence of the writer's; the sources say the dyadic series diverges and each tail supremum is bounded below by a positive constant | C | deleted |
| statement (1), steps 1 to 3 | REPORT36 (4.1), section 4 step 2; REVIEW36 lines 66, 189-194 | none (1024, v_n, C^b(1+sqrt n)^b, n_1, b = 2, 3, common energy) | | |
| review record | REVIEW36 lines 8, 64, 66, 158, 189-194 | none | | |

### js-scale: corrected (class C, review record)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| reviews/js-scale.md, Repairs | REVIEW36 lines 74, 213; REPORT36 line 155 | said the referee records that the right side of (2) may be infinite; that sentence is the report's ("Truncation permits an infinite right side"); the referee has bounded truncations and monotone convergence (line 74) and the entropy bound log(H_e/m_e) in accepted statement 3 (line 213) | C | corrected |
| statement (a) to (c), steps 1 to 6, (1) to (4) | REPORT36 (5.1) to (5.4), section 5 steps 1-4; REVIEW36 lines 70-76, 196-213 | none | | |

### js-criterion: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` fourth argument, dagrows | rule 10 | sr-criterion cited in the Setting (limits r_-, r_+ "as in sr-criterion") but not listed | C | `\nref{sr-criterion}` added to the head and the row |
| statement (hypothesis (1), implication (2), r_- = r_+), steps 1 to 4 | REPORT36 (5.5) and the conclusion after it; REVIEW36 lines 78-84, 215-224 | none; the hypothesis is not asserted anywhere | | |
| step 4, "each term ... is nonincreasing in v" | REVIEW36 line 84 | the justification of the supremum is not in REVIEW36 (it is in REVIEW35 for jc-criterion); true, kept | C | left, Unresolved 1 |

### js-cap: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, last paragraph | REPORT36 section 6 step 4 ("untilted Wegner tail"); summary item 5 | "Wegner-type tail" | C | "Wegner tail" |
| statement (a), (b), steps 1 to 4, remarks | REPORT36 section 6, (6.1); REVIEW36 lines 92-96, 226-230 | none | | |
| last paragraph of the statement as a whole; step 2, description of the scalar-mean proof | REVIEW36 lines 94, 230; line 49 | not verbatim in the cap sources (see Unresolved 2, 3) | | left |

### js-entropy: faithful
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, Claim (1), (2); steps 1 to 5; remarks Repair, Centre | REVIEW36 lines 112-154, 232; REPORT36 section 7.1 | none (see point (3)) | | |
| review record | REVIEW36 lines 12, 110-154, 162, 174, 232 | line references correct | | |

### js-quarter: faithful
| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) (1), (b) (2); steps 1, 2 | REPORT36 section 7; REVIEW36 lines 99-108, 234-239 | none; log(2 pi) < 2 by 2 pi < 44/7 < e^2, log 2 < 1; the chain through theta is the referee's | | |
| review record | REVIEW36 lines 13, 99-108, 163, 234-239 | none | | |

### js-open: corrected (class C)
| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` fourth argument, dagrows | rule 10 | js-cap, js-entropy, js-quarter, a-abel-rate, y-certified listed but cited only in remarks | C | removed from head and row |
| statement (1) to (3), remarks | REPORT36 summary item 8, sections 9, 10; REVIEW36 lines 10, 14, 163 | none; odds recorded as the author's | | |

## Unresolved

1. js-criterion, proof step 4: "each term (U(v)+log 2048)/v = (A_1+17/8) v^{alpha-1} + (c_0+log 2048)/v is nonincreasing in v, so the supremum is attained at v = 2^j k". REVIEW36 line 84 says only "the dyadic sum ... equals ... (A_1+17/8) k^{alpha-1}/[2(1-2^{alpha-1})] + (c_0+log 2048)/k". The monotonicity is the argument of REVIEW35 for jc-criterion (b) and is true (alpha < 1, constants positive). Left as the writer's justification; the owner may want it marked "Supplied in transcription".
2. js-cap, proof step 2: the description of the scalar-mean proof ("condition on all other sites and on the difference of the two potentials ... sum of the two scalar estimates with density supremum sqrt 2 M gives at most 2(1+4 sqrt 2 M) < 7; a coincident site uses one pole") is not in REPORT36 section 6 or REVIEW36 section 4; it is the argument of js-enclosure step 5 (REVIEW36 line 49) at exponent 1/2 (1 + 2 sqrt 2 M/(1-1/2) = 1 + 4 sqrt 2 M), as the report's "(the distinct-site bound is 2(1+4 sqrt 2 M) < 7)" requires. Same kind: js-entropy step 3, "the first density is at least rho(4/h)", derived from |h^2 l/b'| <= 4/h (REVIEW36 line 146) and used in a'_h.
3. js-cap, statement, last paragraph ("In particular an estimate that uses only an exponential-in-n density cap, an untilted Wegner tail and zero fresh-site entropy cannot imply a sublinear bound for the logarithmic moment of ||K|| under the tilt"): the report's section 6 step 4 and summary item 5 say this; REVIEW36 line 94 says "This establishes the counterexample to the proposed inference from an exponential density cap", and accepted statement 5 says only "This concerns the constructed exterior tilt." The sentence is therefore at the edge of what the referee accepted; the owner decides whether it stays in the statement or goes to a remark.
4. js-enclosure (c): "on the full lattice" is r-floor's phrase; neither REPORT36 nor REVIEW36 writes it in the Abel floor of section 4 step 1 ("Q^A_d(eta) >= c_- e^{-theta_+ d}"); it is the setting of r-floor (2). Consistent, not stated by the sources of this prefix.
5. Reserved-symbol notes, not changed: `D = log(4l/h)` (a deleted graph in jc-coupling) and `K` (Schur matrix here, isolation scale in jc-enclosure) are local to nodes that do not meet; `j = floor(l/(100 varsigma))` in js-enclosure is not the `j_1` of jc-enclosure; `delta = 12 l^{-3/2}` is not the `delta = 8 varsigma/l` of sr-window (said in the rename table).
6. NODEMAP item numbers: corrections given under point (4) above, for the owner.
7. The item-4 phrase of the report's summary reads "PROVED MODULO (5.5)", while the report's section 5 step 4 gives the conclusion after (5.5) with "R_I >= ... " and does not itself write "r_- = r_+"; the referee's accepted statement 4 does (line 222). The node follows the referee (r_- = r_+). No difference in the mathematics; noted.

## Counts

Displays compared: 41 (js-enclosure 7 numbered and 6 unnumbered; js-window 1; js-scale 4 and 1; js-criterion 2 and 2; js-cap 1 and 2; js-entropy 2 and 7; js-quarter 2 and 1; js-open 1 and 1; plus the accepted statements 1 to 7 compared as wholes).

Corrections by severity: A 0; B 0; C 5 (js-window sentence deleted; js-criterion dependency sr-criterion added; js-open dependency list reduced to the statement; js-cap "Wegner-type" to "Wegner"; reviews/js-scale.md attribution of the "infinite right side" sentence). Files touched: `nodes/js-window.tex`, `nodes/js-criterion.tex`, `nodes/js-open.tex`, `nodes/js-cap.tex`, `reviews/js-scale.md`, `consolidation/dagrows/js.md`, this file. Unresolved: 7 (of which 1 to 4 concern sentences the owner may want marked, none a difference of mathematics).

## Owner's decisions (2026-12-05)

- Unresolved 3 (`js-cap`, last paragraph of the statement): moved out of the statement into a remark headed
  *Not refereed*, as the author's consequence; REVIEW36 accepted statement 5 covers the constructed tilt only.
- Unresolved 6: the item numbers of the `js` rows in `NODEMAP.md` corrected to the report's eight items.
- Unresolved 1 and 2 (`js-criterion` step 4, monotonicity in v; `js-cap` step 2, the scalar-mean description;
  `js-entropy` step 3, the density lower bound ρ(4/h)): passages not in REPORT36 or REVIEW36. Sent with the
  supplied passages of the other campaign-4 transcriptions to one supplemental referee pass (`REVIEW_T6`).
- Unresolved 4, 5, 7: left as they are (a phrase of `r-floor`; local symbols declared in `rename/js.md`; the
  node follows the referee's accepted statement 4).

## After REVIEW_T6a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| JS1 | `js-criterion` step 4 | CORRECT | nothing |
| JS2 | `js-cap` step 2 | CORRECT | nothing |
| JS3 | `js-entropy` step 3 | CORRECT | nothing |
| JS4 | `js-cap`, the remark *Not refereed* and part (b) | the consequence is true; (b) corrected | the remark now carries the referee's wording and says that it was refereed; in (b) "the three fresh sites" replaced by the referee's clause with k = \|N_1\| ≤ 3 (an outermost seam row has two fresh sites). The statement of an accepted node changed by this correction: see `STATUS_CHANGES.md`. |
