# Audit of prefix cw (REPORT31, REVIEW31, REVIEW31b): the bridge-range law on Z^D, D >= 3

Method: each statement, display and proof step of the five nodes was compared with REPORT31, REVIEW31 and REVIEW31b (all three read in full; where REVIEW31b differs it prevails, in particular its section 2 replaces REVIEW31 section 5.4 for the exceptional small-product estimate and its section 9 gives the five clarifications and the final statements) through `consolidation/rename/cw.md`. The constants of the statements were compared character by character. Both transfer tables ("Transfer of the planar steps") were compared with REVIEW31 section 6 row by row. Every earlier node cited was opened (statement and the cited steps) and the use classified as inside its statement or as a use of its proof at other parameters or on another graph. Dependency lists were compared by script (head against the `\nref` of the statement and proof environments, remarks excluded) and statuses against `dag.md`. The review records were compared with REVIEW31 and REVIEW31b (quotations and section numbers).

## The points of the brief

(a) **Statements against REVIEW31 section 8 items 1 to 3 as qualified by REVIEW31b section 9 items 1 to 3.** Identical, character by character, in the four accepted nodes for: the windows (A) `2<=d<=l^{1/(1000D)}`, `L>=10^4(2D+1)^2`; (B) `H_0=100(2D+1)`, `c(D)=1/(1000H_0^2)`, `L>=10^{320}H_0^4`, `l^{1/(1000D)}<=d<=c(D)l`; the time range `0<JT<=h^{-d}` with comparison volume zero for `JT<=1` (cw-window (a), stated; cw-chart (c) lacked the convention, added); the constants `l^{-1/2}` (as `1+2l^{-1/2}`), `l^{-1/6}/4`, `l^{-1/6}`, `l^{-1/20}`, `h^{1/2}`, `h^{1/4}/2`, `1+-h^{1/3}`, `|E|<=5`, `sum w_i^2<=100(d+1)`, `2(d+1)`, `t_* l^{-200(D+2)}`, `10^{303}x^2/l`, `10^{303}/x^2`, `exp[c(D)(log2-gamma)/2]`, `5l^{-1/6}+2Nl^{-1/12}+(N+1)l^{-2}+2h^{d+1}/U_d`, `l^{-1/2}`-excess `36x e^{-.499x}+...`; the normalisations (`U_d=Theta_d k_d V_d(infty)`, `k_d=2^{d-1}pi M^d/sqrt(d+1)`, `a=1` or `2D`, `J_d=(2MhZ)^d I/sqrt(d+1)`, `H_d`, `B_d=sqrt(3pi/8)(2MhZ)^d/(l d^2)`); the limits (`F(sqrt3 xi/2)`, `2F^{-1}(f)/sqrt3`, `S(infty)~a sqrt(3pi/8)(4Mhl)^d/(l d^2)`, `S(infty)~aB_d`). Two statements stated more than the sources (see corrections 1 and 2 below); neither is in a statement of the node (one is a dropped hypothesis of cw-patch (c4), one a range in a proof step of cw-window).
(b) **No profile at fixed h, no uniformity in D.** Verified: cw-patch Scope, cw-window Scope, cw-chart Scope, cw-proportional Scope and cw-open (a) all say the fixed-disorder profile is not proved; no node asserts uniformity in D (the constants carry D through `H_0`, `c(D)`, `L_*`, `N`, `varpi`). "The limit profile does not depend on D" occurred twice without the qualification of REVIEW31b section 8 step 3 (cw-window remark *Fixed-distance layer*, cw-proportional statement (b)); both now carry it ("under the stated fixed-dimension joint windows ... no implication for a fixed-h profile in D >= 3, or for joint sequences outside these windows"). NODEMAP row of cw-proportional still says "The limit profile does not depend on D" (not touched, Unresolved 2).
(c) **cw-chart.** The three qualifications of REVIEW31b section 9 item 3 are in the statement (parenthesis of (a)); the sentence "None of these substitutes for another" was broader than the source ("Neither of the latter substitutes for the other") and is corrected to the source. The bad-sea probability bound is in the definition of "good at the energy E" inside the statement. Definitions: (G1) `|v_j-E|>=2h^{1/4}` for all sea sites (REPORT31 section 5 step 3: "exclude any sea potential within 2h^{1/4} of E"; REVIEW31 5.1 step 3 "bad sea-diagonal test loses at most 4MNh^{1/4}"; strict versus non-strict inequality is a null event, left, Unresolved 3). (G2) `|chi_ij|<=h^{3/2}(A_s h)^{|i-j|}` (the Markov threshold of step 3, square of the threshold `h^{3/4}(4b)^k h^{k/2}` of REVIEW31 step 3 and REVIEW31b 4 step 4), probability `>=1-q_s`, `q_s=[4MN+12b^2(d+1)]h^{1/4}<=l^{3(D+1)}h^{1/4}`: identical. The "chart" (marks of `de_1` with `|E|<=H_0`, `sum v_i^2<=H_0^2(d+1)`, good sea) is the collection of REPORT31 section 5 step 4 ("Keep the axial landing, |E|<=H_0, sum v_i^2<=H_0^2(d+1), and a good sea of step 3"); REVIEW31b 4 step 5 has the same three. The "sea gap at least h^{1/4}/2" is the least singular value (REVIEW31 5.1 step 3: inverse norm `<=2h^{-1/4}`). Both are marked as readings (remark *Reading*) and neither strengthens the statement.
(d) **cw-proportional.** The proof of the exceptional small-product estimate (step 5, sub-steps 1 to 5) is REVIEW31b section 2 steps 1 to 5 and the quadratic bound (step 6) is REVIEW31b section 2 step 6 (which prevails, with the contradiction argument and `S_b/|b_j|<=2+2l^{-879}`); the false sentence of REVIEW31 5.4 ("the indicator then depends only on that run") is quoted in the remark *Repair* and in step 5 sub-step 4 as false, with the counterexample (freeze a run with a candidate 1000x below its own maximum, insert a return excursion 5000x above); the dominating run-local indicator with the enlarged margin `3000x+b_0<=l` for the run containing the terminal copy is as REVIEW31b step 4. Constants compared one by one with REVIEW31b section 2 and section 7 step 7: `epsilon=x^{-32}`, `b_0=24 log x`, `eta_0=10^{208}x^2/l`, `10^{222}/(l x^{10})`, `10^{230}/x^4`, `A_0=2*10^{208}x^{34}/l`, `B_0` with both radicals (`sqrt(4(d+1)10^{222}/(l x^{10}))`, `sqrt(2N t_* l^{-2p}/J_d)`), `10^{70}(1+m)/(l sqrt d)` (from `200[(2m+4)10^{66}+(2m+4)]/(l sqrt d)`), `10^{73} eps b_0 A_1`, `1.6*10^{184}`, `10^{185}`, `10^{181}/(l^2 sqrt d)`, `10^{185}(1+b_0)e^{-b_0}x/l`, `d e^{b_0-6000x}`, `d e^{-3980x}`, `8(1+b_0)e^{-b_0}`, `2*10^5 A_1 8(1+b_0)e^{-b_0}`, `e^{-d/2}A_1/I`, `e^{-d/4}A_1/I`, `10^{185}/(l x^{30})`, `10^{185}/(l x^{22})`, `2*10^{81}/(l x^{29})`, `3.2*10^{14}/(l x^{21})`, `10^{301}/x^2`, `10^{303}`: all copied exactly. The remark *Repair* records both repairs in order and attributes each correctly (REVIEW31 5.4 step 5; REVIEW31b section 2). One attribution detail was inexact (it listed bounds of REPORT31 step 3 as those of step 5); corrected to REPORT31 step 5's own count density `10^{70}(1+m)/(l sqrt d)` and result `10^{220}`, allowed as `10^{222}`.
(e) **Transfer tables and earlier proofs.** Both tables in the nodes agree with REVIEW31 section 6 row by row (Free/Change and the qualification of each): cw-patch 25 rows (w-congruence 1, 2.1 to 2.5, 3 to 7; w-upper 1 to 4; w-retained 1(a) to 7(f)); cw-window 8 rows (w-window 1 to 6, the scalar row, w-crossing); cw-chart 4 rows (m-marks 1, 2/b-soft 1, 3, 4); cw-proportional 18 rows (m-soft 1 to 6, m-geometry 1 to 5, m-marks 5.1 to 6, m-joint 1 to 4) and the last paragraph on w-correction, m-criteria, l-two. The uses are classified in the table "Earlier nodes" below. Uses of a proof at other parameters whose replacement is not a displayed step in a source: see Unresolved 6 and 7.
(f) **Dependencies.** cu-window is a conjecture and occurs only in remarks, always as `\texttt` (cw-patch Scope, cw-window Scope, cw-chart Earlier proofs, cw-open Scope), never in a head. Every dependency of an accepted cw node is accepted, checked or input in `dag.md` (checked: w-congruence; input: in-range; all others accepted; b-soft accepted). Heads against statement and proof now agree for all five nodes. Two disagreements were found and corrected: cw-patch had `g-marked` in the head without a citation in statement or proof (now cited in step 12 as the row identity, as REVIEW31 section 8 item 1 and REVIEW31b section 3 list it); cw-window's proof (step 1.1, "this one and that of `\nref{cw-chart}`") cited cw-chart, which depends on cw-window (the transcriber's addition of cw-window to the head of cw-chart would have closed a cycle): changed to `\texttt{cw-chart}`. No cycle among the cw nodes (patch <- window <- chart <- proportional; open on all four); `tools/dag.py check` reports no error on any cw row.
(g) **Readings.** cw-patch "admissible energy" read as `|E|<=K/4`: in remark *Reading* (i) and used only in (c3) (hypothesis of the inner cube), where REVIEW31 3.1 steps 6-7 ("the potentials are inside K/2 on |E|<=K/4") supports it; the reading narrows the hypothesis and cannot strengthen the statement. The set R is stated explicitly in step 12 and Reading (iv). cw-window: "5l^{-1/6}" is not itemised in either source; the node's itemisation (plateau, retained rows, omitted rows, nonaxial, boundary) is in a proof step and Reading (iii), is marked the transcriber's, the total is the report's; it does not enter the statement. The first crossing read as the first `T` with `S-bar(T)/S(infty)=f` is in the statement of (b) and in Reading (ii); by continuity this is the same as the first `T` with fraction `>=f`; it does not strengthen the statement. cw-proportional: the regular cut "all internal heights below -500x" is in a proof step (step 3), transcribed as printed (it agrees with `m-geometry` statement), Reading (ii); the D-independence claim is in the statement of (b) and in Reading (iii), now qualified as in (b) above.
(h) **Checks.** Labelled deterministic checks of formulas on finite patches (cw-patch remarks *Check*, *Check (second referee)*; cw-window, cw-chart, cw-proportional *Check*): the 54-site rational script (6x3x3 patch, four consecutive axial sites, hopping 1/16, energy zero), the integer sea check `D=1..5` (counts 0, 2, 4, 6, 8; diagonal `2D-2`, `2D-1`), the second referee's exact rational check (constant detuning 1 and 2), the interval check at `D=3,4,10,100,10^6,10^{12}` (70 decimals; all-D proof in REVIEW31b section 7). The coefficient `2(D-1)` is stated at unit detuning only (cw-patch step 3 and both Check remarks; cw-chart Check and Reading). The Perman and Wellner remark (cw-window) is a remark, at the reading level of the report ("consulted the full-text theorem 6(ii), equation (3.8), and remark 3"), with the note that the referee reports no independent check. cw-open's odds (0.8, 0.25) are marked the author's subjective judgements, not refereed.
(i) **Rename table.** Corrected from the node files (see corrections 15 and 16): the K' row (the remark *Earlier proofs* of cw-window used `K'` and the radius `L=40d`, `L` being `log l` in this prefix; both now `K_1`, `m_0`; the row now says so), the sea-block row (inverse-norm bounds and the transcriber's "good sea", "chart" stated), the `e_i, c_j, e_0` row (the nodes had a sans-serif `e_0` for the Schur coefficient and `e_i` in step 4; one letter now in each node), and seven rows added for symbols used in the nodes but absent from the table (`B` patch, `R`, `B` label set, `varrho`, `Xi`, `g`, `varepsilon`, `R_y`). I could not identify which two lines the transcriber meant beyond these; the whole table was read against the nodes.
(j) **Review records.** The Gaps of cw-chart and cw-proportional said "the repair and several arguments are the referee's own". Corrected. cw-chart has no repair of its own; its Gaps now say that several arguments are the referees' own, those of the first referee re-derived or checked by the second, and the second referee's own text in REVIEW31b section 4 has been read by no third party. cw-proportional's Gaps now say: the first referee's repair (REVIEW31 5.4) was read by the second referee, who judged its large-increment charge, pair count and two-rank argument valid and the sentence "the indicator then depends only on that run" false; the second referee's replacement (REVIEW31b section 2 step 4 and the rest of section 2 steps 1 to 7 that the node follows) has been read by no third party. Quotations of REVIEW31 section 1 rows and REVIEW31b section 1 rows and of the verdict on REVIEW31 5.4 are exact.

## Earlier nodes: use inside the statement, or of the proof at other parameters

S = inside the statement as stated; P = proof of the node used at other parameters or on another graph; "node says" = the cw node states it; "source" = where REPORT31 (R), REVIEW31 (V), REVIEW31b (Vb) supplies the replacement.

| earlier node | cited in | use | source of replacement | node says |
|---|---|---|---|---|
| s-distance | cw-patch step 1 | S for (b),(c) on a finite induced graph with standard Gaussians; P for Gaussians of variance two or a mixture, and for the all-ends count | R 3 step 1; V 3.1 steps 1-2; Vb 4 step 3 | yes (Earlier proofs; step 1) |
| cu-fixed-distance | cw-patch step 1 | P (peeling step 2 at fixed energy in a patch, growing d, all ends) | R 3 step 1; V 3.1; Vb 4 step 3 | yes |
| g-path | cw-patch step 8 | S ((a), isolated path) | Vb 3 | yes (added) |
| g-marked | cw-patch step 12, cw-window step 2.1 | S ((a), finite patch; infinite lattice pure point) | V 8, Vb 3 | yes (head fixed) |
| w-congruence | cw-patch steps 1-7 | P (patch radius 32(d+1), Z^2, K=l^{1/100}) | R 3, 5; V 3.1, 5.1, 6 table; Vb 3, 4 | yes (table, steps) |
| w-upper | cw-patch step 8 | S for the bare path (d<=l^{1/1000}, |w_i|<=2K, onset stronger) ; P for the outer image | R 4 step 1; V 3.2 step 1; Vb 3 | yes |
| w-retained | cw-patch steps 9-12 | S for (a)-(d) on the bare path; P for (e),(f) (changed congruence) | R 4 steps 2-5; V 3.2; Vb 3 | yes |
| w-volume | cw-patch, cw-chart, cw-window | S ((a), (b)) | - | yes |
| l-volume | cw-patch step 12 | S ((a)) | - | yes (added) |
| l-axial | cw-patch step 11 | P (step 5, two-endpoint pencil; the Z^2 cavity statement not used) | R 4 step 4; V 3.2; Vb 3 | yes |
| cu-far | cw-window step 2.3 | S (same window, same cube) | V 3.1 | yes (own statement and range) |
| cu-diamond (e) | cw-window step 1 | S (static: s=7/8, sup-norm cube of radius L=40d, N_L=(2L+1)^D, K'>bh free); P (dynamic: unsigned confinement step 1 at theta=l/2, s=7/8) | R 4 step 6; V 4 step 6; Vb 6 | yes (remark (i), (ii)) |
| cu-confinement | cw-window step 1 | P (statement (d) is at s=3/4 and (b) on Z^3 at s=8/9; the use is at s=7/8, theta=l/2, with Duhamel on the cut) | R 4 step 6; V 4 step 6; Vb 6 step 2 | yes (remark (ii)) |
| w-window | cw-window steps 2.1-2.5 | P (Z^2, K=l^{1/100}, patch 32(d+1)) | V 4 step 7, 6 table | yes (table) |
| w-crossing | cw-window step 1.4 | P (steps 1-4 transferred) | R 4 step 8; V 4 step 8, 6 table; Vb 8 step 3 | yes |
| l-bridge (a) | cw-window step 1.3 | S | - | yes |
| l-sqrt | cw-window step 1.3 | S ((1)); invariance principle as in its proof | V 4 step 8 | yes |
| s-coefficient 7.2 | cw-window step 1.3 | S (return density `f_d^step(0)`) | V 4 step 8 | yes |
| in-range | cw-window step 1.3 | input; its statement (b) says "not verified against the source" | R 9 item 3 (Perman and Wellner) | remark *Literature*; see Unresolved 7 |
| b-inputs (a),(b) | cw-chart steps 2, 3 | P (Z^2 statement; larger-dimensional graph, degree b=2D, variance two) | R 5 steps 2-3; V 5.1; Vb 3, 4 step 3 | yes |
| b-soft step 1, (c) | cw-chart step 3, cw-proportional step 8 | P (step 1: b=2D replaces the planar degree); S ((c) expansion `Z=2l+log2-gamma+O(h^4(1+l))`, slope c(D) for 1/100) | R 5 step 3, 7 step 8; V 5.5; Vb 4 step 4 | yes |
| m-marks 1, 2, 3, 4 | cw-chart, cw-proportional | S for (a)(1) (scalar ratio); P for steps 2-4 (patch radius 100(d+1), degree four) | R 5 steps 2-6, 7 step 2; V 5.1, 5.3; Vb 3, 4 steps 5-6 | yes |
| m-marks 5.1-5.4, 6 | cw-proportional steps 5, 6 | P (bare majorant only; the planar physical conclusion not used) | Vb 2 | yes |
| m-soft 1-6 | cw-proportional step 1, 2 | S on the isolated path, `l^{.001}<=d<=c(D)l<=l/100` inside `[l^{.001},l^{3/2}]`, `L>=10^{10}` | R 7 step 1; V 5.3; Vb 3 | yes |
| m-geometry 1-5 | cw-proportional steps 3, 4, 5 | S on the isolated path ((a)-(d)); (e) is S with its congruence hypothesis verified by cw-chart (a) | R 7 steps 3-4; V 5.3; Vb 3 | yes |
| m-joint 2.6, 3, 4 | cw-proportional steps 7, 8 | S for the scalar CDF width (g) at `L>=10^{310}`; P for the limit steps at slope c(D) in place of 1/100 | R 7 steps 7-8; V 5.4 step 7, 5.5; Vb 8 step 2 | yes (remark (ii), (iii)) |

Uses for which no source supplies a replacement as a displayed argument: none beyond two thin ones (Unresolved 6, 7).

## cw-patch: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c4) | REPORT31 3 statement ("On the retained chart, after last-site averaging ...") | the hypothesis "retained chart" (good energy and sea, `|v_i|<=K` on the segment) was dropped: (c4) read as a bound for all marks | A | corrected |
| head, `\nref{g-marked}` | head against body | cited in neither statement nor proof | C | corrected (cited in step 12, REVIEW31 8 item 1, REVIEW31b 3) |
| (2), step 3 statement: `\mathsf e_0` and `e_0` in step 4 and remark | rename table (`e_0` kept) | two letters for the one coefficient | C | corrected (`e_0`) |
| remark *Earlier proofs* | REVIEW31b 3 (last paragraph) | silent on the uses inside statements (g-path, g-marked, w-volume, l-volume, bare w-upper, w-retained (a)-(d)) | B | corrected (sentence added) |
| steps 1, 2, 3, 4, 5, 6, 7 (displays (1), (2); constants `A_b=2eb`, `r_b<=1/2`, `e_0=2h^2(2b/u)^{d+3}`, `12 l^{.251}`, `-3l/2`, `h^{3/2}`, `2dh^{3/2}`, `20(d+1)(K+1)h^{3/2}`, `exp(+-4d^2h^{3/2})`, `3h^{1/2}+4d^2h^{3/2}+(d+1)(K+1)h`) | REPORT31 3 steps 1-7; REVIEW31 3.1 | identical | none | faithful |
| steps 8-12, sub-steps 2.1-2.3 (`3K/h`, `D_0=log(6K/h)`, `16d(2D_0)^{d-2}`, `36(d-1)xU_d/l`, `200d^{5/2}[l^{-1}+(1+beta)l^{-4}]`, `12(d+1)^{7/2}delta`, `2d^2h^delta`, `10(d+1)^3(K+1)(1+l)h^delta`, `4(4l+4)`, `8h^{1/2}`, `4e^{-sqrt l}`, `16e^{-2 sqrt l}`, `1/(3l)`, `e^{-l^{1/3}}`, `9d^{3/2}delta`, `3d^{3/2}delta`) | REPORT31 4 steps 1-5, 4 `<2>1`; REVIEW31 3.2 | identical (index range `1<=k<=i<=n` of `B_{ki}` is the transcriber's, as in w-volume; Unresolved 9) | none | faithful |
| remark *Transfer of the planar steps* (25 rows) | REVIEW31 6 table 1 | identical | none | faithful |
| remarks *Reading*, *Scope*, *Check*, *Check (second referee)* | REVIEW31 7; REVIEW31b 4 step 1, 9 | consistent; unit detuning stated; checks called deterministic | none | faithful |

## cw-window: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1 claim "for 2<=d<=l, L>=10^4(2D+1)^2" | REPORT31 4 step 6 ("one may use ... d<=l ... verifies both errors on the proportional window below as well"); REVIEW31 4 step 6 ("For both windows we have d<=l") | the range was stated as a general window `2<=d<=l` at the small onset; the sources verify it in the two windows | A | corrected (two windows, both with `d<=l`; remark (iii) reworded) |
| step 1.1, "this one and that of `\nref{cw-chart}`" | head | cw-chart depends on cw-window; a cycle if added to the head | C | corrected (`\texttt`) |
| step 1.4, "is 0 at T->0 (S-bar(T)->p_0 summed over the exterior, which is zero)" | REPORT31 4 step 8; REVIEW31b 8 step 3 | a step the sources do not have (not needed: the fraction is below f at T_- by (1)) | C | corrected (replaced by continuity, REVIEW31b 8 step 3) |
| remark *Earlier proofs*, "`L=40d`, `K'=bh+sqrt(80dl)`" | rename table; `L=log l` in cw | `L` and `K'` of REVIEW31b 6 used in the notation of the prefix where `L=log l` | C | corrected (`m_0`, `K_1`); also "with `L=m_0`" in step 1.1 and the expansion note |
| remark *Fixed-distance layer*, last sentences | REPORT31 8 step 3; REVIEW31b 8 step 3 | "no D in its limit" without the qualification of REVIEW31b | B | corrected (qualification added) |
| statement (a), (b), (1); steps 1.2 (2.1-2.5), 1.3; display `5l^{-1/6}+2Nl^{-1/12}+(N+1)l^{-2}+2h^{d+1}/U_d`; four ratios `5e^{-7L/60}`, `3e^{-(1/12-.002-1/20)L}`, `2e^{-(2-.002-1/20)L}`, `450e^{-l+.052L}` (REVIEW31b 7 has coefficient 2 in the second; both recorded); static `4h^{m_0}+4K_1(6+2h sqrt b)b sqrt(8N)h^{s/2+m_0/4}` (the transcriber's expansion `b sqrt(32N)` of `cu-diamond` (4) checked: `2b sqrt(8N)`); dynamic `2b sqrt12 h^{4d}` | REPORT31 4 steps 6-8, (1); REVIEW31 4; REVIEW31b 5 step 1, 6, 7 step 4, 8 | identical | none | faithful |
| remarks *Transfer*, *Literature*, *Scope*, *Reading*, *Check (second referee)* | REVIEW31 6, 7; REPORT31 9 item 3; REVIEW31b 3, 6, 9 | consistent | none | faithful |

## cw-chart: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), parenthesis, "None of these substitutes for another" | REVIEW31b 9 item 3 ("Neither of the latter substitutes for the other") | broader than the source | C | corrected (to the source wording) |
| statement (c) | REVIEW31b 9 item 2, 3 ("0<JT<=h^{-d}", comparison volume zero for `JT<=1`) | `tau` and `V_d(tau)=0` for `tau<=0` not stated in this node | B | corrected |
| step 8, "(by w-volume (2) and step 4, rank N)" | REPORT31 6 step 2 ("by w-volume (2) and 5 step 1") | scales of step 1 omitted from the citation | C | corrected |
| step 5, `\mathsf e_i` | rename table | one letter for the weighted error | C | corrected (`e_i`) |
| remark *Earlier proofs* | REPORT31 5 step 5 | silent that cw-patch steps 4-7 are used with the changed initial error | B | corrected ((v) added) |
| statement (a) to (c), steps 1 to 8, (1) = REPORT31 (5): `H_0`, `c(D)`, `L_*`, `varpi`, `N<=l^{2D}`, `[10^5(H_0+varpi)L]^3`, `c_E`, `4M Theta l^4 4^{-d}`, `2N e^{-l^6/8}`, `q_s`, `A_s=(4b)^2`, `h^{1.4}`, `40(2+3H_0)`, `202(d+1)`, `4d^2h^{1.4}+3h^{1/2}+(d+1)(2+H_0 sqrt(d+1))h`, `1/(1+4b^2h^{3/2})>=1/2`, `6(d+1)U_d l^{-1/12}`, `9e^{-(1/12-.001-1/20)L}` | REPORT31 5, 6; REVIEW31 5.1, 5.2; REVIEW31b 4, 5 step 2, 7 | identical | none | faithful |
| remark *Transfer of the planar steps* (4 rows), *Referee's argument*, *Reading*, *Check (second referee)* | REVIEW31 6; REVIEW31b 3, 7 | consistent | none | faithful |

## cw-proportional: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (b), first crossing | REPORT31 summary item 2-3; REVIEW31 8 item 2 | `T_f` used without definition | C | corrected (defined, as in cw-window) |
| statement (b), last sentence | REVIEW31b 8 step 3 ("independent of D under the stated fixed-dimension joint windows ... no implication for a fixed h profile ... or for joint sequences outside these windows") | the qualification was missing | B | corrected |
| remark *Repair*, item (1) | REPORT31 7 step 5 (5.3: `10^{70}(1+m)/(l sqrt d)`; 5.4: `10^{220}`, allowed `10^{222}`); REVIEW31 5.4 step 5 | listed the bounds of REPORT31 step 3 (`10^{85}`, `10^{66}`, `10^{177}`) as those of the report's step 5, and called them planar | C | corrected |
| remark *Repair*, last sentence | REVIEW31b 1 and 2 steps 6-7 | "confirmed by the second" for steps 6 and 7: the second referee restates both and judges the two-rank argument valid | C | corrected (wording) |
| remark *Scope*, last sentence | REVIEW31b 9 disagreement 3 | "none substitutes for another" | C | corrected (as in cw-chart) |
| statement (a), (1), (2), (b); steps 1 to 8; constants of REVIEW31b 2 (listed under point (d)); `10^{36}d^{-1/32}`, `2 sup[H_d(z+8l)-H_d(z-8l)]+12eta_0+2h`, `4eta_0`, `eta_0+2l^{-10}`, `4l^{-10}`, `m=floor(d^{1/16})`, `3*10^4`, `10^5e^{-l}`, `10^{24}/m`, `10^9 m^3/sqrt d`, `Z=2l+log2-gamma+O(h^4(1+l))`, `B_d/U_d~(Z/(2l))^d` | REPORT31 7; REVIEW31 5.3-5.5; REVIEW31b 2, 5 step 3, 7 steps 5-7, 8 step 2 | identical | none | faithful |
| remarks *Transfer* (18 rows), *Earlier proofs*, *Reading*, *Check* | REVIEW31 6, 7; REVIEW31b 3 | consistent | none | faithful |

## cw-open: open questions

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) "in dimension D >= 2" | REPORT31 10; REVIEW31 1; REVIEW31b 8 step 3 ("no implication for a fixed h profile in D >= 3") | the sources speak of the hypercubic lattice with D >= 3; "D >= 2" is in NODEMAP and the dag row | C | left, see Unresolved 1 |
| (b), (c), remarks | REPORT31 8 step 3, 10, 11; REVIEW31 1, 8; REVIEW31b 8 step 4 | identical; the odds are marked the author's | none | faithful |

## Review records and dagrows

| file | what differed | severity | action |
|---|---|---|---|
| reviews/cw-chart.md, Gaps 1 | "the repair and several arguments here are the referee's own": the repair is in cw-proportional; the second referee's text has been read by no third party | C | corrected |
| reviews/cw-chart.md, Gaps 3 | "none substitutes for another" | C | corrected |
| reviews/cw-proportional.md, Gaps 1 | did not say what each referee read | C | corrected |
| dagrows/cw.md, cw-chart | image "contains" with no condition on the sea; the per-sample rank and the per-energy probability not distinguished | B | corrected |
| dagrows/cw.md, cw-proportional | no "joint limits, not a fixed-h profile", no qualification of the D-independence | B | corrected |
| reviews/cw-patch.md, cw-window.md, cw-open.md | quotations and section numbers correct | none | faithful |
| dagrows heads of all five nodes | equal to the heads after correction | none | faithful |
| consolidation/rename/cw.md | K' row, sea-block row, `e` row, seven missing rows | C | corrected |

## Unresolved

1. cw-open (a), node and dagrows and NODEMAP: "in dimension D >= 2". REPORT31 10 and the referees speak of the hypercubic lattice, REVIEW31b 8 step 3 of D >= 3. Left; the owner decides (NODEMAP is not mine).
2. NODEMAP row of cw-proportional: "The limit profile does not depend on D" without the qualification of REVIEW31b 8 step 3. The node and dagrow now carry it. Not touched (not an allowed file).
3. cw-chart (G1) is written `|v_j-E|>=2h^{1/4}`; REPORT31 5 step 3 excludes the potentials "within 2h^{1/4}" (so good would be `>`). A null event; the least singular value bound is unaffected. Left.
4. cw-chart step 2 (and REPORT31 5 step 2): `w'_i=c/(v_i-zeta)` with `c`, `zeta` undefined in the report; the node writes `c=h(...)` and leaves `zeta` undefined. Left as printed.
5. cw-window step 2.2 and 2.4: the itemisation of the report's coefficient 5 (two `l^{-1/6}`, omitted rows, ...) is the transcriber's and is not in either source; marked in Reading (iii); the total is the report's. Left.
6. cw-window step 1.1, dynamic error: the Duhamel argument on the cut evolution (`2b sqrt12 h^{4d}`) has no displayed derivation in REPORT31 4 step 6 or REVIEW31 4 step 6; REVIEW31b 6 step 2 re-derives it in a paragraph. No earlier node supplies it. The node says so (remark *Earlier proofs*, (ii)). Left.
7. in-range is an `input` whose own statement (b) says "not verified against the source"; cw-window depends on it for F and the scaling, with the report's consultation of Perman and Wellner (REPORT31 9 item 3) and no referee check. The status rule allows it; recorded.
8. The dictionary has `varpi_n` (Abel mass of a slab, `a` and `y` nodes); the cw nodes use unindexed `varpi=100(D+2)`, defined in the statement. `R_y` is used for the scalar range although `R` (`R=d-1`) is reserved; said in the rename table. Not changed.
9. cw-patch step 9 states the index range `1<=k<=i<=n` of `B_{ki}`; REPORT31 4 step 2 does not (REVIEW31 and w-volume do). Consistent; left.
10. cw-chart statement: the preamble assumes `l^{1/(1000D)}<=d<=c(D)l` while (c) says "throughout `2<=d<=l^{.001}`" (by cw-window). Wording; left.
11. The transcriber's note that the symbols table has two stale lines: I found the K' row (cw-window remark), the sea-block row and the `e` row out of line with the nodes and corrected them; I could not tell whether these are the two meant.

## Counts

Displays and steps compared (statements, numbered displays, proof steps and sub-steps, transfer-table rows, remark claims): cw-patch 47, cw-window 24, cw-chart 22, cw-proportional 45, cw-open 5; 143 in all. Constants compared one by one: about 330.

Corrections: severity A 2 (cw-patch (c4) dropped hypothesis; cw-window step 1.1 range wider than the sources); severity B 7 (cw-patch remark *Earlier proofs*; cw-window remark D-independence; cw-chart (c) time convention; cw-chart remark (v); cw-proportional (b) D-independence; dagrows cw-chart; dagrows cw-proportional); severity C 16 (head and cycle 2; notation 4; wording and attribution 6; review records 3; rename table 1). Unresolved: 11 (none of severity A).


## Owner's decisions, 2026-12-05

| unresolved item | decision |
|---|---|
| 1. `cw-open` (a), "D ≥ 2" | Changed to D ≥ 3 in the node, the dagrow and NODEMAP: the sources speak of the hypercubic lattice of the report, D ≥ 3. The same question on the plane is open and is recorded in `m-open` and `g-open`; the paper's sentence now cites both. |
| 2. NODEMAP row of `cw-proportional` | The qualification of REVIEW31b section 8 step 3 is now in the NODEMAP row. |
| 3. `cw-chart` (G1), ≥ against > | Left: a null event. |
| 4. `cw-chart` step 2, c and ζ | Left as printed; to the second supplemental referee task (REVIEW_T4). |
| 5. `cw-window` steps 2.2 and 2.4, the itemisation of the coefficient 5 | The itemisation is the transcriber's; to REVIEW_T4. The total is the report's and is what the statement uses. |
| 6. `cw-window` step 1.1, the Duhamel argument | REVIEW31b section 6 step 2 derives it; the node says so. No action. |
| 7. `in-range` not verified against its source | Recorded in the paper's account of the inputs and in the final report to the user as a caveat: the limit law F and its scaling come from an input read at the level each node records. |
| 8. unindexed ϖ, R_y | Left; local and defined in the statements. |
| 9, 10, 11 | Left; wording. |

## After REVIEW_T4 (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T4.md` treats the unresolved items 4 and 5 of this audit. Statuses are unchanged by this record. The repaired node files have not been refereed again.

| unresolved item of the audit | REVIEW_T4 item | verdict | what was done |
|---|---|---|---|
| 4. `cw-chart` step 2, `w'_i = c/(v_i - zeta)` with c and zeta undefined | C1 | CORRECT AFTER REPAIR (no change of statement) | `nodes/cw-chart.tex`, step <1>2: deleted-root part replaced by the referee's Schur-complement text (zeta, numerator, row equation on the right-hand side); Reading (viii) added; the high-energy walk-sum paragraph was already in the step |
| 5. `cw-window` steps 2.2 and 2.4, the itemisation of the coefficient 5 | C2 | CORRECT AFTER REPAIR (no change of statement) | `nodes/cw-window.tex`: final estimate of step <2>2 and assembly of step <2>4 replaced by the referee's text; Reading (iii) supplemented. The total 5 holds |
