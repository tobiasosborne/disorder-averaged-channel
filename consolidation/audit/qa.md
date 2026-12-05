# Audit of prefix qa (REPORT29, REVIEW29)

Read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF3.md`, `theory/large_t/REPORT29.md`, `REVIEW29.md`, the eleven node files `nodes/qa-*.tex`, the eleven records `reviews/qa-*.md`, `consolidation/rename/qa.md`, `consolidation/dagrows/qa.md`, `audit/qc.md` (model), and the cited parts of the earlier nodes: `d-structure` (c), `d-plateau` (a), `d-four-site` (a), `d-windows` (e), `d-hopping`, `d-memory` (a), `j-box` (a), (b), `h-spatial` (c), `s-remainder` (a), `j-definitions` (f), (g), `in-coding` (a), (c), `qc-row`, `qc-mixed` (c), `qc-vacuum`, `qc-reduction`, `qc-conditioned`.

Method: each statement was compared with the report and the referee's list of accepted statements, constant by constant; each proof step with the report step and the referee audit; the `\nref` citations of statement and proof were compared with the head and with the dagrows row by script (after the audit: no difference in the eleven files). Nothing in the mathematics was recomputed beyond elementary arithmetic of constants.

After the corrections `nodes/test.sh qa` prints `COMPILED: paper/build-test/test-qa.pdf (49 pages)`, no overfull box wider than 5 pt, no missing characters, no undefined reference.

The main question (eventual antidegradability, sign of late-time Q) is open in the sources and open in the nodes. No node states it as fact; no node states inequality (1) of `qa-criterion` as fact.

## The nine points of the assignment: decisions

(a) Channel. Whole-plane bond channel N_s: `qa-kernel` (a), `qa-rare`, `qa-tests`, `qa-criterion` (support function s_m over the compressed Gamma_{s,m}), `qa-rank-one` (b) whole-plane variant. Auxiliary channels: `qa-rectangle` (Z_m N_s), `qa-rank-one` tests, `qa-core-tail` (K N_s), `qa-annulus` (conditioned, erasure completion, flagged F_L), `qa-neighbourhood` (comparison channel, not Gaussian), `qa-vacuum` (field factor of the full-field dilation). `qa-kernel` (b): the patch's own Hamiltonian. No channel differs from the source's after the corrections below.

(b) Ranges copied exactly: qa-rectangle, qa-tests, qa-neighbourhood 0<h<=2^-64; qa-rank-one, qa-core-tail, qa-vacuum (c), qa-annulus (e) 0<h<=2^-512; qa-kernel, qa-rare, qa-annulus (a) to (d) all J,sigma>0. Thresholds s_m (2), s_rk, 6 log(9/h) copied. Two errors were in the dagrows file (qa-rank-one range, qa-kernel eigenvalue) and are fixed.

(c) `qa-criterion` is an equivalence plus implication exactly as accepted statement 10; (1) is marked "not proved" in the statement and in a remark. Its conclusion appears as fact nowhere else; `qa-open` (U1)/(U2) say open; the `dag.md` row says "not proved; neither side is decided".

(d) `qa-neighbourhood` says the comparison channels need not arise from Gaussian disorder; the only conclusion is that trace-norm proximity plus the exact kernel does not certify antidegradability. Nothing is concluded about the Gaussian channel. The same disclaimer was added to the comparison-channel sentence in `qa-rank-one`.

(e) `qa-kernel` repair: the two limiting scalar equations are added, not subtracted. Applied in step 1.2 and in the Repair remark; the statement matches the repaired version.

(f) Readings: all are named as the transcriber's. Added or sharpened: `qa-rank-one` (ii) s_m versus s_infty, (iii) ">=0" weaker than "support function zero", (iv) B.5 "below h/2" versus B.6 and referee "<h/4", (vi) positive swap; `qa-vacuum` (iv) time-flagged window dilation (d-memory (a) is fixed-time; the window mass is the flag average), (v) (a) is for a unit bond input; `qa-kernel` (iv); `qa-rectangle` (iv) theta, U identical to `d-structure` (c), (v) homogeneity, (vi) the m'<=m sentence is the referee's. None strengthens a statement.

(g) `qa-open` Scope sentence: kept, and listed under Unresolved 1.

(h) Through input nodes: Winter's lemma (j-definitions (g)(i), in-coding (a)); coding lower bound (in-coding (c)); antidegradable implies Q=0 (j-definitions (f)). In words only (stated as cited from memory): nonnegativity and monotonicity of relative entropy (qa-rare 1.1, qa-neighbourhood 2.3); chain rule and strong subadditivity (qa-rare 2.1); data processing of the Holevo quantity (qa-neighbourhood 2.2, qa-annulus 1.5); concavity of conditional entropy and twirling (qa-annulus 2.2, via qc-conditioned (b)). `in-assisted` is used by no qa node. The qa-rare Reading now lists strong subadditivity.

(i) Citations of earlier nodes were opened and compared with their stated ranges: all consistent. Uses that are methods rather than statements: qc-conditioned (a) checkerboard argument applied to other projections (`qa-annulus` 1.1, `qa-core-tail` 1.2); qc-row (b) applied to the bond with l_0=0.

## Corrections

| location | source line | what differed | severity | action |
|---|---|---|---|---|
| dagrows `qa-rank-one` | REPORT29 B; REVIEW29 | range given as 2^-64; source and node say 2^-512 | A | corrected |
| dagrows `qa-kernel` | REPORT29 F; REVIEW29 F.3 | "eigenvalue >= 2^-k"; node says projection expectation >= 2^-k, no uniform lower eigenvalue | A | corrected |
| `qa-rare` Scope | REPORT29 D.3; REVIEW29 | "(1) separates the Gaussian channel from the comparison channels" overclaimed: the referee says the same coefficient argument applies to the exact-kernel mixtures; only pre-mixture tagged channels can have a positive leading coefficient | B | rewritten |
| `qa-core-tail` (b), Reading (iii), provenance | REPORT29 C | "(unnormalised) Choi matrix" while trace-one normalisation is used | B | corrected |
| `qa-rare` Reading (iv) | REVIEW29 | strong subadditivity omitted from the list of facts cited in words | B | added |
| `qa-criterion` remark Not proved | REPORT29 E.3; REVIEW29 section 8 | quotations altered | C | replaced by exact text |
| `qa-rank-one` remark, dagrows | REPORT29 B | "(9)" read as REPORT29 (9); it is REPORT26 (9) = qc-reduction (d)(1) | C | corrected |
| `qa-rank-one` statement (c) | REPORT29 B.6 | symbol s_m versus s_infty | C | stated; Reading (ii) |
| `qa-rank-one` step 2.2 | REPORT29 B | label "M,N" (M reserved) | C | pairs of labels |
| `qa-rank-one`, `qa-core-tail` provenance | NODE_BRIEF3 | register checks not labelled | C | labelled as checks of formulas, not lattice evidence |
| `qa-rank-one` Readings (iii), (iv), (vi) | REPORT29 B.5, B.6; REVIEW29 | not recorded | C | added |
| `qa-rank-one` comparison-channel sentence | REPORT29 D.3 | non-Gaussian disclaimer missing | C | added |
| `qa-neighbourhood` | REPORT29 D | "(10) below" for the display (1); variable d reserved | C | corrected |
| `qa-annulus` | REPORT29 E | "For F=varpi" (F reserved) | C | "With the flag state varpi" |
| `qa-kernel` | REPORT29 F; REVIEW29 F.1 | F(v) reserved; \nref{qc-vacuum} was attribution (rule 10) | C | renamed phi(v); citation removed; head and dagrows reduced to d-hopping; Reading (iv) |
| `qa-vacuum` | REPORT29 G | "either an instant" wording; tau reserved; Readings (iv), (v) | C | corrected, extended |
| `qa-rectangle` Readings (iv)-(vi); `reviews/qa-rectangle.md` Gaps | REVIEW29 A.1 | comparison with `d-structure` (c) not recorded | C | added |
| `qa-open` (U3)(i), Conjecture 2 | REPORT29 H; D.3 | "fixed finite lists of tests" wording; example is a comparison channel | C | corrected; D.3 sentence quoted |
| dagrows `qa-neighbourhood` | REPORT29 D | "(10)" | C | "(1)" |

## Per-node verdicts

| node | verdict |
|---|---|
| qa-rectangle | corrected (readings) |
| qa-tests | faithful |
| qa-rank-one | corrected |
| qa-core-tail | corrected |
| qa-annulus | corrected (notation) |
| qa-kernel | corrected |
| qa-rare | corrected |
| qa-neighbourhood | corrected (notation, reference) |
| qa-vacuum | corrected |
| qa-criterion | corrected (quotations); faithful in content |
| qa-open | corrected (wording); open question 1 |

Constants verified identical: (1), (2), B_1, C_h, s_m, D_* of qa-rectangle; (5), (6), core-row formula, signed tests of qa-rank-one; (8), (9) and the explicit radius of qa-annulus; A_0, B_0, sqrt(3)p/4, the sqrt(3/2) right inverse and the characteristic polynomial (x-4/3)(x-10/9)^3(x-2/3)^5 of qa-core-tail; the F.3 constants and the 2^-k bound of qa-kernel; B_*, beta, m, u, lambda_mix and the distances eps/8+eps^2/256, 2 sqrt(beta)=eps/4, 2d<=eps/8 of qa-neighbourhood; 9e^{-s/6}, (54+max(1,16k))/s, e^{-s/5}, e^{-s/12} of qa-vacuum. Review-record line references into REVIEW29 were checked and are correct.

## Unresolved

1. `qa-open`, Scope sentence (transcriber's observation, not in the report): by qa-criterion, (1) at a given h and law gives Q=0 for s>=s_0, so Conjecture 1 and Conjecture 2 cannot both hold at the same h and law. It follows from qa-criterion (c) for h<=2^-64 and the same law, but Conjecture 1 says "holds on a terminal interval" and the criterion has an integer s_0; kept, flagged.
2. Subscripted uses of reserved letters left unchanged: A_{P_0} in `qa-kernel`, d_i in `qa-rectangle` step 2.3, R_S/R_T in `qa-core-tail`, 1_J in `qa-rare`.
3. `qa-vacuum` (b): the time-flagged window dilation is the transcriber's reading; `d-memory` (a) is fixed-time.
4. `qa-rank-one`: the exterior space X (rectangle for s_m, plane for s_infty) is not specified by the report (Reading (ii)).
5. `qa-annulus` 1.1 and `qa-core-tail` 1.2 use qc-conditioned (a) as a method for projections other than the row.
6. `qa-kernel`, `qa-vacuum`: the single-column bound (4a)^n/n! is derived but not literally displayed in `d-hopping` (which shows (8a)^k/k!); consistent.
7. `qa-neighbourhood`: unused symbol Gamma^(1); sign conventions of the "+-" are cosmetic.
8. `qa-tests` Reading (v): "the report's test ranges over all Hermitian" is not explicit in the report.

## Counts

Eleven nodes: 1 faithful, 10 corrected. Corrections: class A 2 (both in the dagrows file), class B 3, class C 15 (grouped as in the table). Unresolved: 8.

Build: `nodes/test.sh qa` COMPILED (49 pages). `tools/dag.py assemble` printed "no dagrow for: ft-..." and "dag.md written: 309 rows"; `tools/dag.py check` printed "309 nodes: 245 accepted, 9 checked, 1 draft, 15 conjecture, 12 open, 11 numerics, 16 input" and "check: FAILED (5 errors)"; all five errors are prefix ft (nodes/ft-*.tex missing, another agent's); none on qa.


## Owner's decisions, 2026-12-05

| unresolved item | decision |
|---|---|
| 1. `qa-open`, the transcriber's observation that Conjectures 1 and 2 cannot both hold | Deleted from the node. It is in neither source, and an open node carries no mathematics of the transcriber. |
| 2. subscripted uses of reserved letters | Left. The subscripted symbols are local and defined where used. |
| 3. `qa-vacuum` (b), the time-flagged window dilation | Sent to the second supplemental referee task (REVIEW_T4). Until that report is recorded, the Reading remark stands as the transcriber's. |
| 4. `qa-rank-one`, the exterior space X | Sent to REVIEW_T4. |
| 5. `qa-annulus` 1.1, `qa-core-tail` 1.2, the checkerboard argument of `qc-conditioned` (a) used as a method for other projections | Sent to REVIEW_T4. |
| 6. `qa-kernel`, `qa-vacuum`, the single-column bound (4a)^n/n! | Sent to REVIEW_T4. |
| 7. `qa-neighbourhood`, unused symbol | Left; cosmetic. |
| 8. `qa-tests` Reading (v) | Sent to REVIEW_T4. |

## After REVIEW_T4 (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T4.md` treats the unresolved items 3, 4, 5, 6 and 8 of this audit (the owner's decisions sent them to it). Statuses are unchanged by this record. The repaired node files have not been refereed again.

| unresolved item of the audit | REVIEW_T4 item | verdict | what was done |
|---|---|---|---|
| 3. `qa-vacuum` (b), the time-flagged window dilation | Q1 | CORRECT | no change; `nodes/qa-vacuum.tex`: sentence "Read by a referee: REVIEW\_T4 item Q1, verdict correct" added to the Reading remark, with the referee's qualification (explicit realisation by the direct integral of the fixed-time isometries; adds no bound; no assertion for an arbitrary complementary channel) |
| 4. `qa-rank-one`, the exterior space X | Q2 | CORRECT AFTER REPAIR (statement change: the receiver convention) | `nodes/qa-rank-one.tex`: (c), (d) and their proof (steps <2>1, <2>2, <1>4) replaced by the referee's receiver convention; remark `Repair.` added; Reading (ii) rewritten; formulas (2), (3) unchanged |
| 5. `qa-annulus` 1.1, `qa-core-tail` 1.2, the checkerboard argument used for other projections | Q3 | CORRECT | no change; sentence added to the Reading remark of each node, with the referee's transferred step |
| 6. `qa-kernel`, `qa-vacuum`, the single-column bound (4a)^n/n! | Q4 | CORRECT | no change; sentence added to the Reading remark of each node, with the derivation from `d-hopping` step 1.1 |
| 8. `qa-tests` Reading (v) | Q5 | CORRECT | no change; sentence added to the Reading remark of `qa-tests`, with the referee's note that the brief's quotation is not in the present Reading (v) and that the collar reading agrees with `qa-rectangle` 1.2.2 to 1.2.4 |
