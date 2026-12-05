# Audit of prefix qm (REPORT39, REVIEW39)

Read in full: `CLAUDE.md`, `consolidation/AUDIT_BRIEF.md`, `NODE_BRIEF3.md`, `theory/large_t/REPORT39.md`, `REVIEW39.md` (181 lines, including the list "Statements that may enter the record as accepted"), the eight node files `nodes/qm-*.tex`, the eight records `reviews/qm-*.md`, `consolidation/rename/qm.md`, `consolidation/dagrows/qm.md`, the NODEMAP rows, `nodes/qa-rectangle.tex`, `qa-tests.tex`, `qc-row.tex`, `qc-reduction.tex` (the cited parts).

Method: statements compared with the report and with the referee's accepted list, constant by constant; proof steps compared with the report's steps and the referee's audit; the `\nref` citations of `statement` and `proof` compared with the head by a script (all eight files; only `qm-open` differed); line references of the review records checked against REVIEW39. After the corrections `nodes/test.sh qm` prints `COMPILED: paper/build-test/test-qm.pdf (35 pages)`, no overfull box wider than 5 pt, no missing characters (the "2 undefined" are the LuaLaTeX font-shape warnings `CutiveMono ... m/it` and `Commissioner-var ... b/n`).

## The eight points of the assignment: decisions

1. **qm-impurity, step 1.6 step 2.1 and display (4).** Display (4) (`1-Tr ω² < 2(2k log 2+3)√(kC_h/2)(√2/β_h)^k s^{-e_J/4}`) is display (14) of REPORT39 and the formula of REVIEW39 E.6 (line 110--111), identical; the range of $k$ and the bound $s^{-e_J/8}$ are REPORT39 E.6 and REVIEW39 line 113. The threshold $s\ge\max\{2,(DkC_h/(2b_{\rm ent}))^{2/e_J}\}$ and $b_{\rm ent}=\min(1/2,[\zeta/(2(2\log D+3))]^2)$ are in REPORT39 E (statement) and REVIEW39 E.6 (line 108). The inequality $\mathsf f_D(b)\le(2\log D+3)\sqrt b$ is REPORT39 D.3 (for $f_n$) and REVIEW39 D.3 (line 77). What the node adds in step 2.1 ("the first term of (3) is at most $-\zeta$", "the argument of $\mathsf f_D$ is at most $b_{\rm ent}$", "the loss is at most $\zeta/2$") is the one-line algebra connecting these; no constant is the writer's. The expansion is a transcription of a one-line step; it is marked in Reading (iv) and (v). Verdict: faithful.
2. **qm-vacuum step 1.1 (the Cauchy--Schwarz line) and the blocks $\mathsf X_{12},\mathsf X_{22}$.** (a) The parenthesis "the normalised column is $\psi_i+g_i$ with $(\E\|g_i\|^2)^{1/2}\le e_L$ by qc-row (b); the clean part contracts to $\Omega$ and the error part by Cauchy--Schwarz to at most $\|g_i\|$" is not in REPORT39 or REVIEW39. The report says only "the resulting $L^2$ field vector is within $e_L$ of $\Omega$"; the referee (G.1) says "qc-row (b) at $z=1$ bounds the error ... by $e_L$" and uses Cauchy--Schwarz for the convergence of finite row sums. The constant is the report's ($e_L$) and the definition of $g_i$ is that of qc-row (b) (checked in `nodes/qc-row.tex`); the line itself is the writer's justification. Left as it is, listed under Unresolved 1. (b) The report's G statement is "for the split at rectangle $m$" (rectangle $\Lambda_m$, not a square box); the referee's accepted statement 7 is for every finite kept set $C$. The node's $C$ is the referee's; `qc-reduction` (f) requires a finite connected open *square* box. The node transfers only the limit formula defining $\mathcal D_0$; it asserts nothing about the sufficient test (f) for any box. I made this explicit in the statement and in Reading (iv) (correction 6), so that the reading cannot be taken to enlarge the class of boxes of (f).
3. **qm-early.** REVIEW39 D.2 (line 73): `b_0 ≤ 3(1−g_s)/2+24hs, q_0 ≤ 16h²s²`, no restriction on $h$ stated; (line 75) "$w_0\ge5/8-12\cdot2^{-64}-8\cdot2^{-128}>0$" at $h=2^{-64}$, $0<s\le1/2$. REPORT39 D.2: `b_0 ≤ 3/8+12h`, `q_0 ≤ 4h²` for $s\le1/2$ and $h=2^{-64}$ (summary item 4: "For $h=2^{-64}$ and $0<s\le1/2$ ... for each time law"). Node: (1) $\tfrac32(1-g_s)+24hs$, $16h^2s^2$ = referee; (c) $3/8+12h$, $4h^2$, $\mathsf w_0\ge5/8-12h-8h^2$ at $h=2^{-64}$ = the same numbers; range $h=2^{-64}$, $0<s\le1/2$ exactly as the sources. The intermediate bounds are the referee's, as Reading (i) says. The node states (a), (b) with the quantifier "for all $h,s>0$", which neither source writes (they derive the bounds without using a range of $h$ or $s$ before the step $s\le1/2$); I marked this in Reading (iv) (correction 5); listed under Unresolved 2. "Not antidegradable": REPORT39 B ("a positive $w_m$ is a certificate of failure of whole-plane antidegradability"), REVIEW39 D.2 ("Its strict violation applies to the whole plane") and accepted statement 2 ("A positive finite defect certifies failure"). The referee does not write "not antidegradable" for item 4 itself; the accepted statement 4 says "fails the $m=0$ necessary test". Reading (iii) now says exactly this (correction 5). The node's dependency on qm-blocks covers the consequence.
4. **qm-distance.** Lipschitz constants $2\sqrt{1+4h^2}$ (instants) and $\sqrt{1+4h^2}$ (windows): REVIEW39 accepted statement 3 (line 155) states them under "At all $h,s>0$" and without a restriction on $h$; REPORT39 C.5 derives them before the sentence "For $0<h\le2^{-64}$ and integer $s_0\ge1$, define (9)". The node says "for every $h>0$" in (e) (Reading (vi) and Scope (iv) say so): faithful to the accepted statement. The second clause of (e) ($8s|h-h'|$) is REVIEW39 C.5 (line 63), "for either law", no range of $h$. Mesh conditions: REPORT39 C.4 "rounding moves the ambient operator by trace norm at most $\min(\epsilon/4,\epsilon/(16\dim K_{m,\rm flag}))$", REVIEW39 C.4 (line 59) "mesh error per coordinate at most $\epsilon/[16\dim K(1+\sum_i\sum_{pq}|(T_i)_{pq}|)]$ suffices (replace the denominator by a rational upper bound)", "a mesh including both endpoints suffices": node step 2.5 of step 1.5 has both, character for character up to renaming. Weight $\epsilon/8$, cost $\epsilon/4$, eigenvalue gap $\epsilon/(8\dim K)$, error budgets $\epsilon/5$ (four times) and $\epsilon/15$, $2\sqrt{1+4(h')^2}\Delta$, $8(s_0+U)|h-h'|$, $2e^{-U}<\epsilon/5$: identical to REVIEW39 line 63 and REPORT39 C.4--C.5. Verdict: faithful.
5. **qm-ranges.** REVIEW39 accepted statement 6: "Neither complementary state is bounded above by a finite multiple of the other. The same two order failures hold on the full receiver of any $k\ge1$ independent plane uses for each pair of orthonormal pure block inputs, including entangled codewords. The complementary range assertion is for one use." REPORT39 summary 6: "Both receiver and complementary states of the pair fail mutual finite operator domination" and F statement "The same absence of operator domination holds for the two receiver states, even for an orthonormal pair of entangled block inputs at any fixed block length". Node (c) states non-domination of the two receiver states on $k$ uses in both directions, and (b) the complementary non-domination for one use only; there is no complementary statement on $k$ uses. This is not stronger than the referee's sentence; it is weaker or equal on the complementary side (the sentence "The complementary range assertion is for one use" leaves open whether the referee also meant the complementary order on $k$ uses; the node does not claim it). I corrected the sentence in `reviews/qm-ranges.md` Gaps, which attributed to the referee a limit that the referee puts on the *range* assertion (correction 8).
6. **qm-tangent.** The node does not claim $\Gamma_s\in\mathscr F_{\rm tp}$: step 2.3 of step 1.2 shows $\Gamma_s-\Gamma_\infty$ in the closed linear space (zero reference trace, support in $\mathscr W$) and hence in $\mathscr T$ by step 2.1; the Reading (iii) says explicitly that the node does not claim $\Gamma_s\in\mathscr F_{\rm tp}$; the Scope remark says no segment from the plateau towards $\Gamma_s$ is claimed to lie in the extendible set. Faithful to REVIEW39 A.2 and accepted statement 1.
7. **Item 3 of the report (accepted after repair).** The node is `qm-distance`. The repaired statement is accepted statement 3 (REVIEW39 line 155) with the repair of C.5 (line 63): "supply $h$ as a rational, or by certified arbitrarily accurate rational approximations". Node (g) has exactly this qualifier, (f) holds for every real $0<h\le2^{-64}$ ("The zero equivalence itself requires no computability hypothesis on $h$"), and the Repair remark quotes the referee (line 63) and the opening paragraph (line 3), and the record `reviews/qm-distance.md` gives both. The report's summary wording "with continuous, effectively approximable integrand" is not in the statement. The report's claim "rational approximations at rational $h,s$" is kept for (c), (d) (rational $h,s$). Nothing the referee rejected is in the statement. Verdict: faithful; the Repair remark is complete.
8. **NODEMAP item numbers.** The report has seven summary items (1: A, 2: B, 3: C, 4: D, 5: E, 6: F, 7: G); the "from" column of NODEMAP counts one too many for B onward, and has an item 9 for the open node that the report does not have. Correct numbers (NODEMAP not edited):

| row | NODEMAP says | correct |
|---|---|---|
| qm-tangent | section 3 A (summary item 1) | item 1 (correct) |
| qm-blocks | section 3 B (summary items 2 and 3) | item 2 only |
| qm-distance | section 3 C (summary item 4) | item 3 |
| qm-early | section 3 D (summary item 5) | item 4 |
| qm-impurity | section 3 E (summary item 6) | item 5 |
| qm-ranges | section 3 F (summary item 7) | item 6 |
| qm-vacuum | section 3 G (summary item 8) | item 7 |
| qm-open | summary item 9 and sections 5 and 6 | no item 9: the opening paragraph of section 1 (the late-time sign "remains open"), sections 5 and 6 (the "next" items 1 to 3 of section 6 are the conjectures and the "PROVED MODULO" item) |

The `source` column of `consolidation/dagrows/qm.md` is not affected: it says "summary item 1", "§3 B, summary item 2", "§3 C, summary item 3", ..., "§3 G, summary item 7" (correct) and the node `provenance` lines also (correct). The wrong numbers are only in NODEMAP (and the table in the writer's rename file, which already warns about this).

## qm-tangent: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement ($0<h\le2^{-64}$, $\mathscr F_{\rm tp}$, $\mathscr T$, $\Gamma_s-\Gamma_\infty\in\mathscr T$) | REPORT39 summary 1, A statement; REVIEW39 statement 1 | identical up to renaming; the definition of $\mathscr F$ (extension, bond kernel) is the writer's reading, marked in Reading (i), consistent with REVIEW39 line 17 | none | faithful |
| steps 1.1, 1.2 ($a=2\|\Xi\|_\infty$, $\lambda=a/(1+a)$, $\kappa=I/2-\Xi/a$, $(1)$, $2b\lambda\le4\|\Tr_{\mathsf B}X\|_\infty$) | REPORT39 A step 1 | identical | none | faithful |
| step 1.2 steps 2.1 to 2.3 | REPORT39 A step 2; REVIEW39 A.2 | each sentence has its counterpart; step 2.3 writes out the report's last sentence of step 2 | none | faithful |
| Scope remark: "for the compressed channel qa-rectangle (c) does give a Hilbert--Schmidt ball of positive radius $r_m$" | not in REPORT39/REVIEW39 | a comparison with `qa-rectangle` (c) (checked against `nodes/qa-rectangle.tex` line 34); in a remark, not used | C | left (accurate; remark only) |
| dependencies `qa-tests, qa-kernel, qa-rectangle`; dagrows row | head, statement and proof agree; row agrees | none | none | faithful |
| `reviews/qm-tangent.md` | REVIEW39 lines 3, 7, 17, 25, 27, 151 | quotations and line numbers correct | none | faithful |

## qm-blocks: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (1) to (5), parts (a) to (e), dimensions (2,0,0,0), (42,30,30,30), (240,210,210,210) | REPORT39 B; REVIEW39 B.1 to B.5, line 135, statement 2 | identical up to renaming | none | faithful |
| steps 1.1 to 1.5 | REPORT39 B steps 1 to 5; REVIEW39 B.2 (flagged compression, $w_m\le0$ only), B.3, B.4, B.5 | each step has its counterpart; step 1.5 of the node (e) gives the referee's remark (line 33) | none | faithful |
| definition of $b_\infty$: "supported in $\mathscr S$" | REPORT39 B statement: "largest trace of a positive, swap-invariant plane operator with common marginal dominated by $\Gamma_s$" (no kernel); REVIEW39 statement 2 (line 153): "The two bond kernels can be imposed" | the node imposes the kernel; the reading was not marked | C | corrected: Reading (iii) now says so |
| dependencies `qa-kernel, qc-reduction, qa-rectangle` | head, statement and proof agree; row agrees | none | none | faithful |
| `reviews/qm-blocks.md` | REVIEW39 lines 8, 29 to 44, 135, 145, 153 | correct | none | faithful |

## qm-distance: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), (3), (4) and $B_{\rm entry}$; $\mathfrak R_m(x)$; $2\sqrt{q_m}+q_m$; $\min(1,\mathfrak R_m^2)$ | REPORT39 C display (6)--(9); REVIEW39 C.1 to C.3, statement 3 | identical up to renaming; (3) is the total $2\mathfrak R(2+\mathfrak R)+(4n^2+4n)B_{\rm entry}$ (REVIEW39 line 57), the report's $((2n)^2+4n)B_{\rm entry}$ plus twice the hopping error (Reading (iii)) | none | faithful |
| (e): Lipschitz constants for all $h>0$ | REVIEW39 statement 3 ("At all $h,s>0$") | none (point 4) | none | faithful |
| (g) and the Repair remark | REVIEW39 line 3, line 63, statement 3 | none (point 7) | none | faithful |
| steps 1.1 to 1.8 | REPORT39 C steps 1 to 5; REVIEW39 C.1 to C.5 | each step has its counterpart | none | faithful |
| dependencies `qm-blocks, qa-criterion, qc-reduction, qa-rectangle, d-hopping` | head, statement and proof agree; row agrees | none | none | faithful |
| `reviews/qm-distance.md` | REVIEW39 lines 3, 9, 46 to 65, 135 to 141, 155 | correct | none | faithful |

## qm-early: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), range $h=2^{-64}$, $0<s\le1/2$, $1600hs\le g_s^4$, thresholds $e^{-4s^2}/(1600s)$, $e^{-4}/(1600s^5)$ | REPORT39 D; REVIEW39 D.1 to D.3, statement 4 | identical | none | faithful |
| Reading (iii): "as the referee does" | REVIEW39 D.2 (line 75) "Its strict violation applies to the whole plane"; statement 2 "A positive finite defect certifies failure"; REPORT39 B | the attribution of "not antidegradable" to the referee was loose | C | corrected: Reading (iii) now names the three passages and says that the accepted statement 4 itself states only the failure of the $m=0$ test |
| (a) and (b) quantified "for all $h,s>0$" | not written in REPORT39 or REVIEW39 | transcriber's quantifier on the intermediate bounds (the proofs do not use a range of $h$ or $s$ before $s\le1/2$) | C | corrected: Reading (iv) added; left, see Unresolved 2 |
| steps 1.1 to 1.3 | REPORT39 D steps 1 to 3 | each step has its counterpart; the step $b_0\le\tfrac32(1-g_s)+24hs$ is the referee's accounting (Reading (i)) | none | faithful |
| dependencies `qm-blocks, j-zero, j-definitions`; `qa-rank-one` only in a parenthesis ("also the pure core case of") | report says "also the pure core case of qa-rank-one" | comparison only, not a dependency | none | faithful |
| `reviews/qm-early.md` | REVIEW39 lines 10, 67 to 77, 135 to 141, 143, 157 | correct | none | faithful |

## qm-impurity: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1): $\eta_0=1/40$, $g_0=h/64$, $\delta_0=g_0\eta_0/128$, $\mathsf n_\partial=6$, $w=4h\mathsf n_\partial(32\mathsf n_\partial)^2=24h\cdot192^2$, $\mathsf V_\partial$, $p_\ast$, $\beta_h=9p_\ast/3200$ | REPORT39 (12); REVIEW39 E.1 ($w=24h(192)^2$, $V$, $p_*$), E.4, E.6 | identical; $V_\partial$ of the report equals $V$ of the referee | none | faithful |
| (2), (3), (4), thresholds of (c) and (d) | REPORT39 (13), (14), E statement, E.6; REVIEW39 E.5, E.6, statement 5 | identical (point 1) | none | faithful |
| steps 1.1 to 1.6 | REPORT39 E steps 1 to 6; REVIEW39 E.1 to E.6 | each step has its counterpart; constants $10^{-k}$, $(3/4)^k$, $(9/16)^k$, $100^{-k}$, $p_\ast^k/(2D)$, $2c^2\mathsf g/\mathsf N\ge c^2\mathsf g$, $G'\ge2$, $\sqrt{2/5}>2\eta_0$ identical | none | faithful |
| Reading (iv), (v): the expansion of "(13) is at most $-\zeta/2$ once ..." and of "positivity in (13) implies (14)" | REPORT39 E, E.6; REVIEW39 E.6 | marked as the transcriber's one-line steps; no constant is the writer's | none | faithful |
| the Scope remark cites a display "(3)" of this node correctly; but `qm-open` cites "(3) ... (equation (14) of the report)" | see qm-open | (14) is display (4) of this node | C | corrected in qm-open (and the display table of `rename/qm.md`, whose row for E said (12), (13), (14) to (1), (2), (3), but the node has the four displays (1), (2), (3), (4)) |
| dependencies `qa-rectangle, qa-tests, d-structure, j-definitions, qa-rare`; row agrees | head, statement and proof agree | none | none | faithful |
| `reviews/qm-impurity.md` | REVIEW39 lines 11, 79 to 113, 143, 159 to 164 | correct | none | faithful |

## qm-ranges: corrected (review record)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (1), (a), (b), (c), $\epsilon_L=(1+\sqrt2e_L)^k-1$, $(1-\epsilon_L)_+^2$, $\varkappa$, $c_L$ | REPORT39 F, (15); REVIEW39 F.1 to F.3, statement 6 | identical up to renaming | none | faithful |
| steps 1.1 to 1.3 | REPORT39 F steps 1 to 3; REVIEW39 F.1 to F.3 | each step has its counterpart | none | faithful |
| (c) reading of "the same two order failures" | REVIEW39 statement 6 | not stronger than the referee's sentence (point 5); Reading (ii) says so | none | faithful |
| `reviews/qm-ranges.md`, Gaps: "The complementary non-domination is for one use only" | REVIEW39 line 172 | the referee's limit concerns the range assertion | C | corrected |
| dependencies `qa-kernel, qc-row`; row agrees | head, statement and proof agree | none | none | faithful |

## qm-vacuum: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (d), (1) | REPORT39 G, (17); REVIEW39 G.1, G.2, statement 7 | identical up to renaming | none | faithful |
| statement: "$\mathcal D_0(C)$ ... be the Schur cost of qc-reduction (f)" for arbitrary finite $C$ | REPORT39 G ("split at rectangle $m$"); REVIEW39 statement 7 ("every finite kept set $C$"); `qc-reduction` (f): "finite connected open square box" | could be read as enlarging the boxes of (f) | C | corrected: the cost is defined by the limit for every finite $C$; no statement about the test (f); Reading (iv) extended (point 2) |
| step 1.1 parenthesis (Cauchy--Schwarz, $g_i$) | not in REPORT39/REVIEW39 | the writer's justification of "within $e_L$ of $\Omega$"; constant $e_L$ is the report's | C | left, see Unresolved 1 |
| steps 2.1 to 2.4 | REPORT39 G step 2; REVIEW39 G.2 | each sentence has its counterpart | none | faithful |
| dependencies `qc-row, qc-reduction`; row agrees | head, statement and proof agree | none | none | faithful |
| `reviews/qm-vacuum.md` | REVIEW39 lines 13, 123 to 127, 135 to 141, 143, 174 | correct | none | faithful |

## qm-open: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows row: `qc-mixed`, `qa-open` listed; `j-definitions` cited in the statement but not listed | AUDIT_BRIEF check 6 | `qc-mixed` and `qa-open` occur only in the head (not in statement or proof); `\nref{j-definitions}` is in the statement | C | corrected: head and `consolidation/dagrows/qm.md` now list `j-definitions` and not the other two; `dag.md` itself must be edited by the owner (Unresolved 3) |
| Conjecture 2: "(3) of qm-impurity (equation (14) of the report)" | REPORT39 E display (14) = display (4) of `qm-impurity` | wrong display number | C | corrected to (4) |
| (U1) to (U3), conjectures, odds 50% and 30% | REPORT39 §1, §5, §6; REVIEW39 lines 3, 145 | identical in substance; the odds are marked as the author's and not refereed | none | faithful |
| `reviews/qm-open.md` | REVIEW39 lines 3, 145 | correct | none | faithful |

## Corrections made (every file touched)

1. `nodes/qm-open.tex` head: removed `qa-open`, `qc-mixed`, added `j-definitions` (C).
2. `nodes/qm-open.tex`: "(3) of qm-impurity" to "(4) of qm-impurity" (C).
3. `consolidation/dagrows/qm.md`: row qm-open, dependency list as in 1 (C).
4. `consolidation/rename/qm.md`: display table rows for C (note on (8)) and E ((12), (13), (14) to (1), (3), (4)) (C).
5. `nodes/qm-early.tex`, Reading: (iii) rewritten with the exact sources, new (iv) on the transcriber's quantifier, old (iv) renumbered (v) (C).
6. `nodes/qm-vacuum.tex`: statement sentence defining $\mathcal D_0(C)$, Reading (iv) (C).
7. `nodes/qm-blocks.tex`, Reading (iii): the kernel support in $b_\infty$ (C).
8. `reviews/qm-ranges.md`, Gaps (C).

## Unresolved

1. `qm-vacuum`, step 1.1 of the proof, the parenthesis: "(the normalised column is $\psi_i+g_i$ with $(\E\norm{g_i}^2)^{1/2}\le e_L$ by \nref{qc-row}\,(b); the clean part contracts to $\Omega$ and the error part by Cauchy--Schwarz to at most $\norm{g_i}$)". Not in REPORT39 or REVIEW39; the report says "In the instant time law the resulting $L^2$ field vector is within $e_L$ of $\Omega$". Owner: keep as the writer's expansion or delete the parenthesis.
2. `qm-early`, (a) and (b): "For all $h,s>0$" (and "for all $h,s>0$ and both laws") in the statement is the transcriber's quantifier; the sources state the bounds only inside the proof of D (no restriction of $h$, $s$) and the accepted statement 4 has only (c), (d), (e). The mathematics the node uses is the referee's. Owner: keep with Reading (iv) or restrict (a), (b) to $h=2^{-64}$, $0<s\le1/2$ and to $1600hs\le g_s^4$ (the latter needs the bounds for the loss only, not (a), (b)).
3. `dag.md`, row `qm-open`, column "depends on": still lists `qa-open`, `qc-mixed` and not `j-definitions`; `tools/dag.py check` reports "qm-open: dependencies differ; only in node file ['j-definitions'], only in dag.md ['qa-open', 'qc-mixed']". `dag.md` is not a qm file; the owner must edit that row (an `assemble` in a scratch copy with the corrected `dagrows/qm.md` gives the right row; I did not run `assemble` in ROOT, since it rewrites all of `dag.md` and the owner has modified it by hand).
4. `consolidation/NODEMAP.md`, the item numbers of the qm rows (point 8): not edited as asked.
5. `qm-distance`, display numbering: the report's (8) (the definition of $B_{\rm entry}$) has no number of its own in the node (it follows (3)). Noted in `rename/qm.md`; no action needed unless the owner wants the display numbered.

## Counts

- Displays compared: 19 (qm-tangent 1, qm-blocks 5, qm-distance 4 and $B_{\rm entry}$, qm-early 2, qm-impurity 4, qm-ranges 1, qm-vacuum 1, qm-open 0; the report's (10), (11), (16) do not occur), plus the constants of the statements and the referee's lists of accepted statements 1 to 7, compared character by character.
- Verdicts: faithful 3 (qm-tangent, qm-distance, qm-impurity); corrected 5 (qm-blocks, qm-early, qm-ranges, qm-vacuum, qm-open); open questions 0 (the two cases that I left, Unresolved 1 and 2, sit in nodes marked corrected).
- Corrections by severity: A 0, B 0, C 8 (the numbered list above).

## Owner's decisions (2026-12-05)

- Unresolved 1 (`qm-vacuum` step 1.1, the parenthesis with the Cauchy–Schwarz line): kept, to be headed
  *Supplied in transcription*; sent with the supplied passages of the other campaign-4 transcriptions to one
  supplemental referee pass (`REVIEW_T6`).
- Unresolved 2 (`qm-early` (a), (b), "for all h, s > 0"): left as a marked Reading. REVIEW39 D.2 derives the two
  intermediate bounds from the Duhamel estimate ‖U_h − U_0‖ ≤ 4hs "for each field and time fraction", with no
  restriction on h or s; the restricted ranges belong to the consequences, which the node states with them.
- Unresolved 3: `dag.md` is reassembled from the corrected `dagrows/qm.md`.
- Unresolved 4: the item numbers of the `qm` rows in `NODEMAP.md` corrected to the report's seven items.
- Unresolved 5: no action.

## After REVIEW_T6a (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| QM1 | `qm-vacuum` step 1.1 | CORRECT | nothing |
| QM2 | `qm-early` (a), (b) for all h, s > 0 | CORRECT | the opening scope sentence of the statement replaced by the referee's (it had named only the restricted ranges, which belong to (c), (d), (e)); no inequality changed |
