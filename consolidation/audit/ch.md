# Audit of prefix ch (REPORT27, REVIEW27, REVIEW27b): the chain at every disorder

Method: each statement, display and proof step of the eight nodes was compared with REPORT27 and with both referee reports through `consolidation/rename/ch.md`; the digits of the constants (1)-(16) of REPORT27, of the finite-distance table of REVIEW27b and of the static table of REVIEW27 were compared one by one; the review records were compared with REVIEW27 and REVIEW27b; the `\nref` of each statement and proof were compared with the head and with `consolidation/dagrows/ch.md` by script. The earlier nodes cited (u-transfer, u-rate, u-riccati, v-bridge, v-marks, v-pinned, v-curvature, v-crossing, v-riccati, s-remainder, g-marked, g-path, g-clt, l-sqrt) were read for the range of their hypotheses.

## The eight points of the brief

(a) **Modes and ranges.** Every statement is pointwise in xi (or locally uniform in xi on compact subsets of xi>0, quantiles uniform on compact subsets of (0,1)), at one fixed h>0, d to infinity, exactly as REVIEW27 section 5 and section 7 item 4 state. No rate, no uniformity in h, no uniformity in xi beyond that is stated anywhere. The energy sandwich and the effective constants (1)-(6) are bounds for every h>0 with explicit constants and are stated as such.

(b) **Referee's argument passages.** All five remarks were traced. ch-plateau: in REVIEW27 section 2 step 2 (second derivative), marked. ch-marks: in REVIEW27 section 3 (four obstacles, test-function form), marked. ch-local: items (i), (iii), (iv) are in REVIEW27 section 3 and REVIEW27b (a); item (ii) was NOT the referee's: the forms of c_infty, c_a and the Poisson identity for c_a/c_infty = F(a/sqrt(v_h)) are in REPORT27 section 6 (displays and the paragraph "The ratio c_a/c_infty equals"); corrected (B). ch-shear: the N_z/N_0 estimate and the exponent bookkeeping are in REVIEW27b (d), not in REVIEW27 section 4; the multipliers, the endpoint-height enlargement and the integrated-estimate remark are in REVIEW27 section 4 steps 1 to 3 (line 123 to 127); attribution corrected (B). ch-profile: (i) and (ii) are in REVIEW27 section 4 step 4, 5 and REVIEW27b (e); (iii) strict monotonicity of F and the tube argument are in REPORT27 section 7 step 5 (last paragraph) and repeated in REVIEW27 section 4 step 5, not the referee's alone; corrected (B). Nothing is in neither the report nor a referee report except the items listed in Unresolved.

(c) **The transcriber's own readings.** Listed in Unresolved 1 to 9 with location and the answer to (i) where, (ii) whether REPORT27 makes the step, (iii) whether a referee checked it.

(d) **Uses outside the cited node's stated range.** v-marks (b), (d) and v-crossing are stated for h <= 1/16 and are used at every h in ch-leads (f), ch-crossing (steps 1.1, 2.1 to 2.4, 3.1) and ch-shear: REVIEW27 section 1 and section 7 item 1 verify "the specified subarguments of v-marks and v-crossing ... at all h" and give the replacements (the base, the constants (1)-(5)); the report writes out the replaced estimates in section 4, not the unchanged ones; ch-shear now carries this in Reading (vi) (added at audit). s-remainder (a) is stated for eta>0 and is used at eta>=0 in ch-leads (b) (the report asserts it in one sentence; Unresolved 3). u-riccati (c) is stated for any diverging scale and is used with the scale ell_d of ch-profile; REPORT27 section 7 step 5 and REVIEW27 section 4 step 5 make the step (Unresolved 6). v-pinned (E=0, K=1) is cited only by name in ch-marks (c) and ch-local, not used in a proof; ch-marks (c) changed to `\texttt`. u-transfer, u-rate, v-bridge, v-riccati, g-marked, g-path, g-clt, l-sqrt, v-curvature are used within their stated ranges.

(e) **Referee qualifications and tables.** REVIEW27b's two qualifications are quoted faithfully as remarks in ch-local (Second referee's qualifications (i) to (iii), including the 18-step condition), ch-marks and ch-shear (conditional stochastic density, joint-chart meaning). The ch-local statement (b) now also carries the 18-step condition (it omitted it; B). The ch-profile finite-distance table agrees digit for digit with REVIEW27b (f) and is labelled floating point, no certificate. ch-plateau's static table agrees with REVIEW27 section 6 and is labelled the same way. ch-open item (5) carries the caveat; its Scope sentence said "status numerics"; now "floating-point checks that carry no numerical certificate" (REVIEW27b, opening paragraph, Comparison item 5).

(f) **Constants.** (1)-(5) of REPORT27 (ch-leads, ch-crossing), (6), (7), (8)-(16): digit for digit identical (one stray double comma in a display of ch-crossing, removed). Origin labels agree: exact rational inequalities at h = 1000/2309 (REPORT27 section 8 item 3), identities rerun by the referee, 𝔠_h by independent floating-point quadrature with uncertified digits; Bessel digits .804631247960 and .428133269387 are in v-curvature and REVIEW20 line 151.

(g) **The author's odds.** 75% and 65% occur only in ch-open, labelled subjective and the author's own; they occur in no accepted node and in no dagrow.

(h) **Dependencies.** Four heads disagreed with the `\nref` of statement and proof; all corrected (table below) and the script reports head = body for all eight nodes. No accepted ch node cites q-open or any node below accepted/checked/input; q-open occurs only in the head and statement of ch-open (an open node). tools/dag.py check reports no ch errors.

## ch-leads: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| provenance and Reading (iii): "first three sentences" | REVIEW27 section 7 item 1 | item 1 covers (b), (c), (d) in its first two sentences; sentences 3 to 5 are the crossing statement | C | corrected ("first two sentences") |
| statement (b) to (e), steps 1.1 to 1.4, constants (1)-(3) | REPORT27 section 3; REVIEW27 section 1 | identical | none | faithful |
| statement (f), step 1.5 item 4 | REPORT27 step 5; REVIEW27 section 1 and section 3 step 5 | the transcriber's assembly (see Unresolved 1) | B | left, flagged |
| step 1.5 item 2: u-riccati (a) for "strong resolvent limit" | REPORT27 step 5 cites no node | citation supplied by transcriber | C | left (Unresolved 2) |

## ch-crossing: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| display (4), line 13 | REPORT27 (4) | a double comma `],,` | C | corrected |
| provenance "fourth and fifth sentences" | REVIEW27 section 7 item 1 | it is the third to fifth sentences | C | corrected |
| constants (1)-(6), statement (a)-(c), steps 1.1 to 3.1 | REPORT27 section 4; REVIEW27 section 1 | identical; replacements at all h as in REVIEW27 | none | faithful (Unresolved 4 for the glosses) |

## ch-local: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| remark Referee's argument (ii); step 1.6 step 2.4 closing parenthesis | REPORT27 section 6, "The ratio c_a/c_infty equals" | forms of c_infty, c_a and the Poisson identity were called the referee's | B | corrected |
| statement (b), partition clause j >= 4k >= 16 | REVIEW27b (a) and Comparison item 1 | the 18-step condition on the complementary halves was only in the qualifications remark | B | corrected (clause added with a pointer to the remark) |
| statement, steps 1.1 to 1.6, (11), (12a), (12b), (12) | REPORT27 sections 5, 6; REVIEW27 section 2, 3; REVIEW27b (a)-(c) | identical | none | faithful |
| step 1.1 step 2.6, Gaps | REPORT27 section 5 step 3 | Sum_{j>N} j^{-3/2} <= 2/sqrt(N) and the C_tr arithmetic are the transcriber's | C | left (Unresolved 5) |

## ch-plateau: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head: v-bridge | statement and proof | not cited in either | C | removed from head and dagrow |
| statement (a) to (d), steps 1.1 to 1.5, constant 𝔠_h, table | REPORT27 section 5; REVIEW27 sections 2, 6 | identical; table digits identical, labelled floating point | none | faithful |

## ch-marks: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrow: g-marked used in the body (total mass 1) | body | not in head | C | added |
| (c): `\nref{v-pinned}` | body | cited by name, not used | C | `\texttt` |
| statement: v_h | head | v-curvature in head, not cited in body | C | `\nref{v-curvature}` added at v_h |
| statement (a) to (c), steps 1.1 to 1.6 | REPORT27 section 5 step 5, section 6; REVIEW27 section 3; REVIEW27b (c) | identical; independence of the cyclic cut sum stated as not established | none | faithful |

## ch-shear: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| remark Referee's argument | REVIEW27 section 4 steps 1-3; REVIEW27b (d) | the N_z/N_0 estimate and exponent bookkeeping were attributed to REVIEW27 section 4; they are in REVIEW27b (d) | B | corrected |
| remark Second referee's qualification | REVIEW27b Comparison item 3 | added "and may not exist with a bounded density"; the referee says only that it "could require division by an arbitrarily small marginal density" | B | corrected (phrase deleted) |
| Reading | REVIEW27 section 7 item 1 | v-marks (b), (d) used at every h was not noted | C | Reading (vi) added |
| statement (1)-(6), steps 1.1 to 1.3, constants | REPORT27 section 7; REVIEW27 section 4; REVIEW27b (d) | identical | none | faithful (Unresolved 8) |

## ch-profile: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head: ch-leads | statement and proof | not cited | C | removed from head and dagrow |
| step 1.1 step 2.3 (band) | REPORT27 section 7 step 4; REVIEW27 section 4 step 4 | the sources say only "use 2M^2 W_m and the open angular range limit of section 6.6, then send delta' to 0"; the displayed limit F(a+d)-F(a-d) is the transcriber's expansion | B | corrected (flagged in the step) |
| step 1.4 and remark Referee's argument (iii): l-sqrt and strict monotonicity | REPORT27 section 7 step 5; REVIEW27 section 4 step 5 | strict monotonicity attributed to the referee; l-sqrt gives the formula for F, not the monotonicity | B | corrected |
| statement (a)-(d), step 1.1 to 1.5, finite-distance table | REPORT27 section 7; REVIEW27 section 4, 5; REVIEW27b (d), (e), (f) | identical; no rate, no uniformity in h | none | faithful |

## ch-open: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head: ch-crossing, ch-leads, ch-shear | body | cited in body, missing in head | C | added to head and dagrow |
| Scope: "retain the status numerics" | REVIEW27b | the referee says floating-point checks with no certificate | C | corrected |
| items (1)-(5), odds | REPORT27 sections 9, 10; REVIEW27 sections 5, 7 | identical; odds marked as the author's | none | faithful |

## Unresolved

1. ch-leads statement (f) and step 1.5 item 4: "zero probability of range equalities". Transcriber's assembly. REPORT27 section 3 step 5 gives only the zero pivot, the Poisson, the double integral and the Wronskian points; REVIEW27 section 1 and section 3 step 5 repeat those. The range-equality clause is in neither. Referee-checked: no.
2. ch-leads step 1.5 item 2: u-riccati (a) cited for the strong resolvent limit; REPORT27 cites no node; not checked by a referee.
3. ch-leads (b) at eta = 0: s-remainder (a) is stated for eta > 0; REPORT27 asserts the eta = 0 case in one sentence; not separately checked.
4. ch-crossing: statement (b) "Theta_h", step 1.1 and the Reading remark (replaced estimates at all h), step 2.3 ("uses no restriction on h"), step 2.4 (Markov derivation and the parenthetical "norm B < 1"), step 3.1 (explicit mu_E <= b exp[-(1-m_*^2) s_E^2/64]) and the test-by-test attribution in step 2.1 mirrored from v-crossing. REPORT27 section 4 gives the replacements; the glosses are the transcriber's; REVIEW27 section 1 checks the replacements, not the glosses.
5. ch-local step 1.1 step 2.6 and Gaps: Sum_{j>N} j^{-3/2} <= 2/sqrt(N) and the arithmetic of C_tr. REPORT27 section 5 step 3 and REVIEW27 section 2 say "These inequalities give the stated C_d" and give the tail bound only. Statement (a): "hat C_p >= C_p since mu_0 = b >= 2 gamma_flat and rho_K >= h rho(h a)" and the hatted constants (hat C_p, hat W_c, hat L_*, hat C_tr), a reading flagged in Reading (i) that only weakens bounds; the glosses "g bounded by G_r" and "the proof uses no restriction on h".
6. ch-profile step 1.3 and Reading: u-riccati (c) at the d-dependent scale ell_d. REPORT27 section 7 step 5 makes the step; REVIEW27 section 4 step 5 and REVIEW27b (e) check it; the node's local-uniformity write-out is the transcriber's expansion of "by compactness".
7. ch-profile step 1.2 step 2.2: ch-shear (2) used on |E| <= K (stated |E| <= 1 <= K); step 2.3: the |E| > d Abel bound at eta_d; the gloss "since 2 gamma_flat <= b". Not in the sources in this form.
8. ch-shear Reading (ii): the Gaussian factors of B_z and B_0 and the form (Pois_{Im c_z} * rho)(Re c_z); step 1.1 "two Gaussians <= M, Poisson <= M". The report quotes REPORT20 (7), (8) in one phrase; REVIEW27 does not display the factors; transcriber's reading. v-marks (b), (d) at all h: Reading (vi), checked by REVIEW27 section 7 item 1.
9. ch-marks step 1.5: the range-tightness sentence; statement "(total mass 1 by g-marked)". Transcriber's gloss; REVIEW27 section 3 gives the test-function argument only.

None of these changes a constant or a limit, and none is removed.

## Counts

Displays and formulas compared: about 140 (eight nodes: statements 8, proof steps and remarks about 90; constants (1)-(16) digit by digit; two tables digit by digit).

Corrections by severity: A 0. B 8 corrected (ch-local 2, ch-shear 2, ch-profile 3, with the review record of ch-local), 0 left. C 14 corrected (ch-crossing 2, ch-leads 2 with its review record, ch-open 2, ch-marks 3, ch-plateau 1, ch-profile 1, ch-shear 1, dagrows 2) and 3 left (Unresolved 2, 3, 4 glosses as they are). Statuses: none changed.

## Command output

    nodes/test.sh ch
    COMPILED: paper/build-test/test-ch.pdf (52 pages)
    --- undefined references/commands:
    1                     (font-shape warning only: Commissioner-var)
    --- overfull hboxes wider than 5pt:
    --- missing characters:

    tools/dag.py assemble && tools/dag.py check
    dag.md written: 304 rows
    ERROR cw-open: nodes/cw-open.tex missing
    304 nodes: 242 accepted, 8 checked, 1 draft, 15 conjecture, 11 open, 11 numerics, 16 input
    check: FAILED (26 errors)
    (ch lines: none; the 26 errors are on the qa and cw prefixes, which are in progress)

## After REVIEW_T3 (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T3.md` treats the unresolved items of this audit. Statuses are unchanged (the referee: "With the repairs applied, all reviewed nodes can retain their status"). The repaired node files have not been refereed again.

| audit item | REVIEW_T3 item | verdict | what was changed, in which node file |
|---|---|---|---|
| Unresolved 1: ch-leads (f) and step 1.5 item 4, "zero probability of range equalities" | A1 | FALSE as written (false at landing n = 1); correct for n >= 2 | `nodes/ch-leads.tex`: phrase in (f) replaced by "zero mass at every deterministic range threshold for n >= 2"; the range-equality clause of step 1.5.4 replaced by the referee's block; remark "Correction after REVIEW_T3" added |
| Unresolved 2: ch-leads step 1.5 item 2, u-riccati (a) for the strong resolvent limit | A2 | CORRECT | `nodes/ch-leads.tex`: sentence added to the remark Reading |
| Unresolved 3: ch-leads (b) at eta = 0, s-remainder (a) | A3 | CORRECT | `nodes/ch-leads.tex`: sentence added to the remark Reading |
| Unresolved 4: ch-crossing statement (b), steps 1.1, 2.1 (test-by-test attribution), 2.3, 2.4, 3.1 and the Reading remark | A4 | CORRECT AFTER REPAIR | `nodes/ch-crossing.tex`: step 1.2.1 sentence on the three compact terms replaced; Reading (vi) replaced; the phrase "using d^{1/2}/sqrt(d-1) <= 2" moved to the upper-bound sentence of step 1.3.2. The other glosses were examined by the referee (operator tail, lower base, (4), (6), late recovery, (7)-(9), (3)) and found correct; no change |
| Unresolved 5: ch-local step 1.1 step 2.6 and Gaps, sum j^{-3/2} <= 2/sqrt N and the arithmetic of C_tr; hatted constants | A5 | CORRECT AFTER REPAIR | `nodes/ch-local.tex`: step 1.1.3 phrase replaced (Doob ratio); explicit three-case comparison appended to step 1.1.4. The referee checks the tail sum and the comparison C_p-hat >= C_p |
| Unresolved 6: ch-profile step 1.3 and Reading, u-riccati (c) at the d-dependent scale | A6 | CORRECT | `nodes/ch-profile.tex`: sentence added to the remark Reading |
| Unresolved 7: ch-profile step 1.2 step 2.2 (ch-shear (2) on |E| <= K), step 2.3 (|E| > d Abel bound; "2 gamma_flat <= b") | A7 | CORRECT AFTER REPAIR | `nodes/ch-profile.tex`: proofs of steps 1.1.3 and 1.2.2 replaced; the final comparison sentence of step 1.2.3 replaced (printed tail bounds kept) |
| Unresolved 8: ch-shear Reading (ii), the Gaussian factors of B_z, B_0 and the Poisson-Gaussian form; step 1.1 "two Gaussians <= M, Poisson <= M" | A8 | CORRECT AFTER REPAIR (statement change in (d)) | `nodes/ch-shear.tex`: definition of the multipliers replaced; step 1.1 sentence replaced; (d) parenthesis replaced (weighted integral); step 1.5 sentence replaced; remark "Correction after REVIEW_T3" added |
| Unresolved 9: ch-marks step 1.5, range-tightness sentence; "(total mass 1 by g-marked)" | A9 | CORRECT | `nodes/ch-marks.tex`: sentence added to the remark Reading |
| (scope of ch-profile (a) to (e) after A7, A8; not an audit item) | A10 | CORRECT AFTER REPAIR | no node text; recorded in `reviews/ch-profile.md` and in a remark of `nodes/ch-profile.tex` |

Still unresolved: none. Every item of the Unresolved list above is treated by an item of REVIEW_T3.
