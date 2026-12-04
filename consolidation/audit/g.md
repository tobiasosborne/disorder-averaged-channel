# Audit of prefix g (REPORT7 / REVIEW7)

Every formula, constant, threshold, range and quantifier of the ten nodes was compared with REPORT7 and REVIEW7. No severity-A or B error was found. All corrections are dependency lists, reference forms, one wrong reference in a statement, and three sentences the sources do not contain. `nodes/test.sh g` prints COMPILED, with no missing characters and no overfull box.

## The writer's five questions

1. **`r_i` and `\Pi_path`** (g-path). REPORT7 §2.1 and §2.3 write "signed amplitude ratios r_i = eps_i e^{y_i}" and "exact bare path plateau" without defining either. The node's reading is consistent with REPORT7. It takes i = 1..d, which is what display (4) needs: rho(E+h r_1), the product to d-1, rho(E+h/r_d). It takes Pi_path = E sum b_j^2 for the ends 0 and d, which is the Pi of §1.1 and matches omega = e^{s_d}/sum e^{2 s_i} and the bound Pi_path >= sqrt(2 pi/(d+1)) I(0). I kept the reading and added a sentence to the Scope remark saying the report does not define the two objects.
2. **"Common-energy exponent"** (§2.6). It is the term +h^2(sum q)^2/(2(d+1)) of §2.2, the exponent left after integrating E. The factor sqrt(2 pi/(d+1)) is (2 pi)^{1/2}/sqrt(d+1), the ratio of (2 pi)^{-d/2}/sqrt(d+1) to the (2 pi)^{-(d+1)/2} removed from I(0). Statement (e) and step <1>6 of g-path agree with §2.6. Faithful.
3. **`o_d(1)`** (§4.5 diamond; §4.2 has `o(1)`). The node reads it as h to 0 at fixed d. This is supported by the report ("Farther shells are lower order at each fixed d", "for fixed d = |x|_1 >= 2") and by the dictionary's iterated limit. The parenthesis "(h to 0 at fixed d, x, tau)" in g-additivity (1) is the node's explicit form of the same reading, and the Scope remark says it is an iterated limit. Faithful.
4. **Step 8 of §3.** Nothing was lost. g-window carries the transfer to infinite volume (step <1>8, and in the statement) and part (c). g-joint carries all of step 8: the coefficient asymptotic, the rotation of the bridge at its minimum, the adjacent-sum bound, the division by sqrt(d/3) with F, "all finite-disorder errors were estimated before d to infinity", "This proves (1)", the equivalent form for Y/(l sqrt d) with scale sqrt3/2, and the transfer sentence. One sentence is duplicated, "The infinite-volume conclusion transfers the populations by step 1; it does not assert an operator-norm pole gap". It stands in g-window (statement and step <1>8) and in g-joint step <1>5. I kept both copies. I corrected both: g-window's statement said "by g-marked" and g-joint said "by g-window step <1>1 and g-marked". The report says "by step 1". The extra reference to g-marked was removed in g-joint, and the statement of g-window now says "step <1>1 of the proof".
5. **Section 5.1 attribution.** REPORT2 line 110, display (7), is the upper bound, stated for sup_t P_R(t). REPORT2 line 119, display (8), is the lower bound P_R(inf) >= (w^3/8) b^{-2d}. (9) is the relative-error statement. The rename table for s gives (7), (8), (9) = s-rate (1), (2), (3). The node's attribution of the upper bound to (7) and the lower bound to (8) is correct. It is now written `\nref{s-rate} (1)` and `(2)`.

`h-spatial` is cited only in the Scope remark of g-bounds, so it is in no head. `f-cut` and `c-resolution` were in the head of g-open but cited only in its remark, so I removed them (rule 6). g-bounds: the statement covers only h <= 1/17.40 (including the `\nref{s-remainder}, \nref{s-threshold}` remark on the contraction range, which s-threshold supports at 17.40). The referee's 11.85 observation is only in the Scope remark and in no statement.

## g-marked: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| head | REPORT7 §1.1-2 | head listed l-axial, s-distance, c-endpoint, c-resolution, in-averaging, but the statement and proof cited none of them (only the remark did). | C | corrected: the report's own citations (REPORT5 §1, REPORT2 (10), REPORT6 (4)-(7a)) are now in the proof, steps <1>1 and <1>3; in-averaging dropped from head (the report does not cite it; it stays named in the remark) |
| remark | rename l, s, c | "REPORT2 (10) (see s-distance)", "REPORT6 (4)-(7a)" not in the form of rule 7 | C | corrected: `\nref{s-distance} (1)`, `\nref{c-endpoint} (3)--(5)`, `\nref{c-resolution} (1)--(3)` |
Statement (1), (2), (c) and steps compared with lines 33-44: identical up to renamings.

## g-companion: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| step <1>5, remark | REPORT7 line 52 | "[REPORT5 (4)]" cited only in the remark as "(see l-axial)"; l-axial was in the head | C | corrected: cited in the proof as `\nref{l-axial} (5)` (rename l: section 1.5 (4) = l-axial (5)) |
Formulas (e_j, Y, the pencil, the bounds 2 beta, sqrt(N beta p/Pi)) identical to lines 46-52. The remark clause "(a vanishing good-set defect nor N beta to 0)" after "supplies neither estimate" is the writer's reading of "neither estimate" (see Unresolved).

## g-path: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| head | REPORT7 lines 56-93 | head listed s-series, s-coefficient, l-volume; the proof cited g-marked (step <1>1) and none of the other three | C | corrected: head = g-marked, s-series, l-volume; the report's citations REPORT2 (3), REPORT5 (5) now in step <1>1 as `\nref{s-series} (3)`, `\nref{l-volume} (3)` |
| remark | line 76 "[REPORT2 (13)-(14)]" | no node display numbers | C | corrected: `\nref{s-coefficient} (1)--(2)` |
| remark | lines 56, 73-76 | `r_i` and `Pi_path` not defined in the report | C | corrected: sentence added to Scope saying so and giving the reading |
Displays (1)-(5), the constants 3/4, 6, (d+1)^{3/2}, pi^2/8, c_k, and the step order (report step 5 = node step <1>4, report step 6 = <1>5) checked; identical.

## g-clt: faithful
Display (1), |Re u| <= u_0 < 1/2, (log Lambda)''(0), T_00 phi_0^2/lambda(0): identical to line 95. Step references to g-path steps <1>4 and <1>5 are correct (report steps 5 and 6). Head = {g-path}, which agrees with the body.

## g-window: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| statement, last sentence | line 130 "transfers the populations by step 1" | node said "by g-marked" | C | corrected: "by step <1>1 of the proof" |
| head | lines 99-130 | listed g-marked and l-bridge (cited nowhere in statement or proof); l-axial cited only in remark; REPORT2 (7) is s-rate (1) and was not listed | C | corrected: head = g-companion, s-remainder, s-rate, s-distance, s-coefficient, l-axial, l-volume; the report's "square summation repair (REVIEW5)" cite put in step <1>2 (l-axial) |
| step <1>1 | line 107 "REPORT2 (6)-(7)" | no node display numbers | C | corrected: `\nref{s-remainder} (6)`, `\nref{s-rate} (1)`; remark likewise, and `\nref{s-coefficient} (2)` for REPORT2 (14) |
All constants of steps 1-7 (32(d+1), 100^d <= l^0.004606, 8a, K_1, (8e)^d, 10(d+1)^4, l^{-6/25}, A_{m+1} = 2A_m^2, H_d, 4l^2+4, 3l^2, l^{-0.119}, l^{1/500}, l^{-1/10}) compared one by one; identical. Step 8 as in question 4.

## g-joint: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| head | statement cites `\nref{g-marked} (2)` | g-marked missing from head | C | corrected |
| step <1>5 | line 130 | "and \nref{g-marked}" not in report | C | corrected: removed |
| step <1>1 | line 130 "[REPORT2]" | form | C | corrected: `\nref{s-coefficient} (2)` |
Formulas (1), F(z), 1.41276, 4 sqrt(3 pi/8), the quoted 1.2234880..., 1.4127622..., 4.3416075... checked against the answer paragraph and REVIEW7 line 41.

## g-additivity: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| head | §4 | listed g-marked, s-distance, s-coefficient; none cited in statement or proof (§4 of the report cites no other report) | C | corrected: head = g-window, g-companion |
Counts d(d+1), 2d, d+1, m_x = binom(d,|x_1|), 4(2^d-1), 2P_half <= P_square <= 4P_half checked against lines 134-142 and REVIEW7 lines 61-67.

## g-bounds: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| remark Scope; reviews/g-bounds.md Verdict | REVIEW7 lines 15, 75 | "came from the referee's brief" is in neither REPORT7 nor REVIEW7 | C | corrected: replaced by "(it states h <= 1/17.40)" |
| steps <1>1, <1>2, <1>4, <1>6; remark | lines 151, 157, 163 | other-report citations not in rule-7 form | C | corrected: `\nref{s-rate} (1)`, `(2)`, `(3)`, `\nref{l-propagation} (1)`, `\nref{s-cesaro} (1)`, `\nref{h-spatial} (1)`, `\nref{f-cut} (1), (2) and (4)` |
Display (7), c, w, l, K_c, b, (2), (3), 13/2+eps, 1/(eb), 2 log b checked against lines 146-163. The statement is limited to h <= 1/17.40. The referee's 11.85 observation is in the Scope remark only, and is marked there as not part of the statement.

## g-strip: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| head | §6 | listed g-window and l-bridge, cited only in the remark | C | corrected: head = g-marked, g-companion |
| statement, gap medians | line 171 | node called Q "the cut variable"; the report does not define Q | C | corrected: "(the report does not define Q)" |
| statement, last paragraph | none | "Only widths 3 and 5 and the listed disorders were run" is not in the source | C | corrected: "The widths used are 3 and 5." |
All table entries and counts (561, 51, 13, 1.85, 29, 36, 4,096, 24,576, 12,288, 600, 64, 0.003826(103), 0.502(8), 0.448, 0.003807(31), 0.448(27), the plateaux, slopes, medians, fits 1.14, 1.00, 8.32, 1.1422, 1.0030) compared; identical. All numbers are called sampled.

## g-open: corrected
| location | source | what differed | sev | action |
|---|---|---|---|---|
| head | line 27, §7 | head listed g-clt, g-strip, c-resolution, f-cut (remark only) and omitted g-companion, g-joint, g-window (cited in the statement) | C | corrected |
| remark | REVIEW7 line 85 "[REPORT6 (7)-(7a)]" | form | C | corrected: `\nref{c-resolution} (1)--(3)` |
Odds 45%, 10%, "better than even", "below 10%" identical.

## Status, scope, review records
Statuses in `\nodehead` equal NODEMAP for all ten nodes. The review records quote REVIEW7 and the line numbers 3-17, 23-41, 45-57, 61-67, 71-75, 79-85 correctly; the only change is the g-bounds sentence above. Dagrows rows were updated to the new dependency lists (seven rows: marked, path, window, joint, additivity, strip, open). Their one-line statements agree with the nodes.

## Unresolved
- **g-open (a).** The node says the median of the splitting variable Y has a square-root scale and the bridge-range shape. The report says only "a square-root scale and the bridge-range shape after a disorder-dependent rescaling" (line 27), and separately "a cube-root scale for the median itself". It is not clear whether the 45% concerns the median of Y or the half-time scale. Left as is.
- **g-companion remark.** The parenthetical "(a vanishing good-set defect nor N beta to 0)" after "supplies neither estimate" is the writer's interpretation of the report's "neither estimate" (line 50). Left.
- **g-window step <1>7.** "REPORT5 §2.1 (l-volume)" is a section citation; rename l has "section 2.1, (5)" = l-volume (3), so a display form could be used. Left as a section citation.
- **g-path (d) "simple"** dominant eigenvalue comes from the referee (line 53), not the report. Kept, since the referee reviewed it.
- **g-strip.** Q in the bridge medians is undefined in the report; flagged in the node, not resolved.

## Counts
- Numbered displays compared: 18 (g-marked 2, g-companion 2, g-path 5, g-clt 1, g-window 2, g-joint 1, g-additivity 2, g-bounds 3), plus every unnumbered formula, constant and table entry of the nodes (all of REPORT7 lines 3-183 were read against the nodes).
- Corrections: severity A 0, severity B 0, severity C 31 (10 head or dependency lists, 6 proof citations added, 9 rule-7 citation forms, 1 statement reference, 3 sentences not in the sources, 2 notes on undefined objects).
