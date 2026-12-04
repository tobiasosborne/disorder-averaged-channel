# Audit of prefix l (REPORT5, REVIEW5)

Method: every node read against `theory/large_t/REPORT5.md` and `REVIEW5.md`; every display, constant, range and hypothesis compared; dependency lists recomputed mechanically from the `statement` and `proof` environments and checked against NODEMAP; cross-references converted with `rename/s.md`, `rename/f.md`, `rename/e.md`; `nodes/test.sh l` run after the corrections: COMPILED, 23 pages, no overfull box, no missing character (the one "undefined" count is the font-shape warning also seen in other prefixes, not a reference).

## The writer's flagged points

1. **`l-axial`, d = 1, no displayed limit at tau > 0.** Confirmed against the source. REPORT5 line 59 says only "The same proof at tau > 0 uses the separate good-set estimate of REPORT2 section 5.1 step 8"; REVIEW5 line 54 says "When tau > 0 the fast-side proof applies". Page one restricts (1) to d >= 2. The node asserts only that the proof applies and displays no limit (statement (c), remark Scope). Faithful; no change.
2. **`l-alltime` (c), "extra upper bound at all times".** REPORT5 line 177 does not say which observable. The bound quoted is REPORT2 (7) = `s-rate` (1), which is stated in REPORT2 line 107-111 as a bound on `sup_t P_R(t)`, the instantaneous escape (and "also with the supremum inside the expectation"); hence it also bounds the window average. The node statement keeps the report's wording (no observable named). I added the REPORT2 fact to the remark Scope and to `reviews/l-alltime.md` (Gaps). Settled.
3. **`l-alltime` (b), `beta_j`.** REPORT5 line 175: "the fraction of their normalized eigenvectors inside B_l". REVIEW5 line 127 uses sum beta_j^2 <= sum beta_j <= |B_l|, which is the reading beta_j = ||1_{B_L} psi_j||^2 (same as b_E in REPORT2 line 114, `s-rate` (b)). The node uses the report's words and the referee's parenthetical; I added the reading, labelled as such, to the remark Scope.
4. **`l-volume` (c), `D(v)` = `V_d(v)`?** REPORT5 never writes the equation in words. It is used as such: (7) is Lagrange interpolation of the polynomial piece through the nodes `v_jk` with values `D(v_jk)`, and step 2.2 says the barycentric triangulation (6) "follows by coning". The node transcribes (6), (7) exactly and states in step 1.2 that the volume at a positive rational argument is computed by (6) (the report's meaning). No change; see Unresolved 3.
5. **Unnumbered displays that the writer numbered.** In the report the unnumbered displays are: the exponent display in section 1.4 (node `l-axial` (4)) and the display for `b` in section 5.3 (node `l-alltime` (1)). The report's numbered (5)-(7) appear in `l-volume` as (3), (1), (2). All are recorded in `rename/l.md` (Displays) and the references from other nodes (`l-two` cites `l-axial` (2), (5)) agree with it. Numbering an unnumbered display is allowed by the brief; two of them ((4) in `l-axial`, (1) in `l-alltime`) are not referred to in the text. No change.
6. **`|m| >= 1` (report) against `|m| >= 2` (referee), `l-axial`.** No conflict. REPORT5 line 57 says |m| >= 1 on the complex disks of radius c ell^{-6} about the real r; REVIEW5 line 48 says |m| >= 2 on the real axis. The proof keeps the report's statement; the referee's is in the remark "Referee's refinements". Correct as is.
7. **Acyclic graph (`l-volume` depends on `l-axial`).** See "Unresolved" 1: the report's proof of (1) as displayed on page one touches the volume identification; the node avoids this by defining `V_d` in `l-axial` as the volume of the pivot-polytope cut, which is what step 1.6 of the report actually produces. No dependency was dropped: the report's section 2.1 uses section 1's marked measure (so `l-volume` -> `l-axial` is the right direction), and section 1 never cites section 2.
8. **"REPORT sections 2-3" in `l-two` step 1.** REPORT section 2 is `e-cone` (cone expansion, edge-multiplicity count; inventory `e-cone-disintegration` and `e-euler-trail-count`), REPORT section 3 is `e-count` (inventory `e-strong-disorder-l1-bound`, `e-finite-degree-count`). Added `\nref{e-cone}, \nref{e-count}` to the citation, the head and the dagrow.
9. **`\nref{in-range}` in `l-sqrt`.** Cited only in the remark; rule 6 applied: not in the head or the dagrow (they were already without it).
10. **Benchmark numbers in `l-alltime`.** `1 - 2.8e-27`, `omega = Q < .948` (`4/(.96 * 7.2^{3/4})`), `p > 5.89e-18` (`p >= .1 rho(E_0 + .42)`), `b > .1119` with the displayed formula, `L = 900` (report `l = 900`), `E_0 = 5 + 7.2h`, `I = [E_0, E_0 + 10]`, `D_0 = {E_0 + .32 <= v_0 <= E_0 + .42}`, margins `.32`, `9.58`, constant `p b^2 / [4 (2L+1)^2]` and the preliminary `1.8e-71`, `9e-72`, `omega = 4/(.96 * 12^{3/4})`, `m = (3/4) int_{5+16h}^{6+16h}`, `1 - m^2/(8 (2L+1)^2)`, `16.6271/(JT)`, `(2R+1)^{3/2}/(sqrt(2 pi) sigma T)`: all identical to REPORT5 lines 169-177. (REVIEW5 writes `p b^2/[8 (1801)^2]` at line 127; that is the report's constant after the factor 1/2 of step 1, consistent with the node.)

## Nodes

### l-axial: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | REPORT5 section 1 | `s-remainder` listed but not cited in statement or proof | C | corrected (removed) |
| statement (c), steps 1.1, 1.2, 1.5, 2.3, 2.4 | REPORT5 lines 28-59 | "REPORT2 (10), (11)", "REPORT3 (3), (9)" not in the `\nref{id} (k)` form | C | corrected: `\nref{s-distance} (1)`, `(2)`, `\nref{f-expansion} (3)`, `(9)` |
| remark Scope | REPORT5 lines 5-8 versus 59 | the relation between the page-one `V_d` (excursion volume) and the polytope volume produced by step 1.6 was not stated | C | corrected (sentence added), see Unresolved 1 |

Statement, steps 1.1-1.6 and displays (1)-(5) compared character by character with lines 5-59: identical up to the renaming table. The repair of the referee (REVIEW5 lines 6, 28) is applied in step 1.1 and recorded. The review record `reviews/l-axial.md` quotes REVIEW5 lines 5-12, 28, 30, 37, 40-43, 46, 48, 50, 52, 54 correctly.

### l-volume: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | REPORT5 section 2 | `s-distance` listed but not cited | C | corrected (removed) |
| statement (a), step 1.1, step 1.4, remark Check | REPORT5 lines 67, 86, REVIEW5 line 70 | "REPORT2 (13)", "REPORT2 (3)" not in node-id form | C | corrected: `\nref{s-coefficient} (1)`, `\nref{s-series} (3)` |

Formulas (5)-(7), both tables (first page and section 2.5, 4 + 9 rows) compared entry by entry: identical. `reviews/l-volume.md` quotes REVIEW5 lines 13-15, 56-70 correctly.

### l-two: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1 citation "REPORT, sections 2-3" | REPORT5 line 110 | no node id | C | corrected: `\nref{e-cone}`, `\nref{e-count}`, added to head and dagrow |
| head, dependencies | REPORT5 section 3 | `s-coefficient` listed but not cited in statement or proof (the report cites REPORT2 section 5 step 3 = `s-distance`) | C | corrected (removed) |
| step 1.1, step 1.3 | REPORT5 lines 104, 114 | "REPORT3 (8) and (9)", "REPORT2 (10)" | C | corrected: `\nref{f-expansion} (8) and (9)`, `\nref{s-distance} (1)` |

(8), the K(b) argument, steps 3.3-3.6 and the table of the referee compared: identical. `reviews/l-two.md` quotes REVIEW5 lines 16, 17, 72-96, 78-88 correctly.

### l-bridge: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) | REPORT5 line 126 | "for every real tau" is not in the report | C | corrected (removed) |
| statement (c) | REPORT5 line 22 | the parenthetical "that is, with the denominator 4 h^d ell^{d-1} C_d(infinity)" is not in the report | C | corrected (removed) |
| step 2.2 | REPORT5 line 135 | parenthetical "(this gives the matching lower bound ...)" not in the report | C | corrected (removed) |
| step 1.3, remark | REPORT5 line 137, REVIEW5 line 104 | "REPORT2 (14)" | C | corrected: `\nref{s-coefficient} (2)` |

(9), (10), the tilting bounds (`e^{-s tau_d} (sinh s / s)^d`, `e^s / [2 (sinh s / s)]`, `d^2` blocks, `sqrt(3/(2 pi d))`, `k = floor(d/2)`, unit interval from `beta d/2`, `c_beta/sqrt d`) identical. `reviews/l-bridge.md` quotes REVIEW5 lines 18, 19, 98-104 correctly.

### l-sqrt: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | REPORT5 line 153 | `s-coefficient` listed but not cited | C | corrected (removed; dagrow too) |

(11) and steps 4.4 identical. Provenance names "section 6 last paragraph": that paragraph contains the statement "a fixed fraction ... at log(JT) of order ell sqrt d", which the node does not state; harmless, left. `reviews/l-sqrt.md` correct (REVIEW5 lines 20, 106-108).

### l-conjecture: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | REPORT5 line 155 | `l-axial` is cited only in the remark; there is no proof environment | C | corrected (removed; dagrow too) |

Statement identical to line 155 (60 percent, 80 percent, `d = floor(sqrt(ell))`, `t_d = d/rho`, `rho` renamed `theta`). The time argument `h^{-tau_d}/J` of `bar P` is the writer's reading from (10), not written in the report's conjecture sentence; left (see Unresolved 4). The later nodes `g-joint` (`d <= 10^{-3} log ell`) and `w-window` (`h <= exp[-exp(10000)]`, `2 <= d <= ell^{1/1000}`) were checked against `nodes/g-joint.tex`, `nodes/w-window.tex`: the windows quoted in remark Scope agree.

### l-propagation: faithful
(12), the affine bound, the form `1 - (1 - U(a_0)) a_0/a` (the referee's, recorded), and the six benchmark numbers (`4.579e-10`, `0.001921`, `0.44888`, `0.72444`, `0.93111`, `0.99570`) and `b_11 = 4.609436...` identical. The node states `d >= 1`, which the report does not say (it writes (12) for general `d`, `R = d - 1`); harmless, severity C, left. Dependencies `dictionary` only: correct. `reviews/l-propagation.md` correct.

### l-alltime: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | REPORT5 lines 175-177 | `s-distance` listed but not cited; `l-propagation` cited in the closing step of the proof ("the spatial propagation bound (12)") but not listed | C | corrected (dagrow too) |
| statement (a), step 1.1 | REPORT5 line 169 | "REPORT2 section 7 step 4" for the `1.8e-71` constant; the report cites steps 1 to 4 | C | corrected |
| statement (c), step 1.3 | REPORT5 line 177 | "REPORT2 (7)", "REPORT3 (25)" | C | corrected: `\nref{s-rate} (1)`, `\nref{f-cut} (2)` |
| statement (c), step 1.3 | REPORT5 line 177 | `m` used both for the band mass (a) and for the number of cuts (c) | C | corrected: number of cuts is `k`; `rename/l.md` row added |
| remark Scope | REVIEW5 line 123 | "was not recomputed in REVIEW5" is not in the referee | C | corrected: "REVIEW5 records no recomputation" |
| remark Scope | REPORT5 lines 175, 177 | readings of the extra bound and of `beta_j` not recorded | C | corrected (sentences added) |
| `reviews/l-alltime.md` Gaps | REVIEW5 line 123 | same overstatement; observable of REPORT2 (7) missing | C | corrected |
| dagrow statement | none | `|...|` inside a table cell broke the row | C | corrected (`abs(...)`) |

All constants of the proof (see point 10) identical. Status accepted agrees with NODEMAP.

### l-numerics: faithful
Quotation of REPORT5 line 183 verbatim; "open 7x7", "h = 0.01", "Cesaro" in the report; status `numerics`; sampled evidence, patch not lattice, no data in the report: all stated. The statement's "law compared with" (the distance-two logarithm) is the writer's reading of "the law" in the same paragraph (page one and section 6 name `4 h^2/sqrt 3`); left. Dependency `l-two` in the statement. `reviews/l-numerics.md` correct.

## Unresolved

1. **Does the report's proof of (1) use the volume identification?** On page one `V_d` in (1) is the excursion volume; section 1.6 (line 59) ends with "k_d times the volume of (3) with q <= tau", the volume of the pivot-polytope cut; section 2.1 (line 67) proves that this equals the excursion volume and does so with "the marked proof" of section 1. So (1) with the page-one `V_d` needs both sections, and section 2.1 needs section 1. The node avoids a cycle by stating (1) in `l-axial` with `V_d` defined as the pivot-cut volume (which the dictionary identifies with the excursion volume). The statement of `l-axial` is therefore exactly what step 1.6 proves; the form with the excursion volume follows from `l-axial` and `l-volume` (a) together. No dependency was dropped; I recorded this in the remark Scope of `l-axial`. The owner should decide whether the dictionary sentence "it equals the volume of the pivot polytope cut by q < tau" is to be treated as a use of `l-volume` (a) by every node that cites the dictionary's `V_d`.
2. REPORT5 line 177 does not name the observable of the "extra upper bound at all times". Settled from REPORT2 (7) (instantaneous `sup_t P_R(t)`), but the node statement keeps the report's silence.
3. `D(v) = V_d(v)` is never written as an equation in the report (see flagged point 4); it is the meaning of (6) and (7).
4. `l-conjecture`: the time `h^{-tau_d}/J` is not in the report's conjecture sentence; it is the time of (10).
5. `l-axial` d = 1 at tau > 0: the node says the proof applies; the report does not display a coefficient (flagged point 1).

## Counts

Displays compared: 5 numbered in `l-axial`, 3 + 2 tables (13 rows) in `l-volume`, 1 in `l-two` plus the `K(b)` chain, 2 in `l-bridge`, 1 in `l-sqrt`, 1 in `l-propagation` plus 6 benchmark values, 1 in `l-alltime` plus about 20 constants: about 45 formulas and tables, plus all steps.
Corrections: severity A: 0; severity B: 0; severity C: 20 (7 dependency lists and dagrows, 10 cross-reference conversions or reference corrections, 3 added phrases removed in `l-bridge`, 1 symbol clash, and 3 remark and review wording items; the counts overlap by file, one entry per row of the tables above).
