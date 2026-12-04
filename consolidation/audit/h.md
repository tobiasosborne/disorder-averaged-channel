# Audit of prefix h (REPORT4, REVIEW4)

Sources: `theory/large_t/REPORT4.md`, `theory/large_t/REVIEW4.md`. Compiled with `nodes/test.sh h`: COMPILED, no overfull box, no missing character.
Line numbers are those of the source files. Severity: A changes the mathematics, B omission or unflagged reading, C notation, reference or wording.

## Special checks requested

| item | finding | action |
|---|---|---|
| (1) `h-floor` display (1) | Product $(m_0/3)\cdot1/[1+(3Z_*/(2m_0))^2]$ is exactly the three ingredients of report lines 138 (mass, exterior fraction, Markov leaves $m_0/3$, continuous mass counts as escape) and REVIEW4 line 81 (Markov removes at most $2m_0/3$). Kept. The old remark said it; now a separate remark headed `Assembled display.` quotes the three ingredients. | corrected (remark) |
| (2) `h-return-lower` display (2) | Pieces all in report line 136 and REVIEW4 line 79: $c_0^2m$, cost $b_l$, cost $2p(v_*)\Pr(\mathrm{Bin}((2l+1)^2-1,p(v_*))\ge n)$, divide by $n$, double. Kept. Remark `Assembled display.` added. The definition of $b_l$ as plateau mass of $I$ outside $B_l$ is a reading of "single-band allowance" / "exterior allowance" (REVIEW4 line 77); now said in the remark. | corrected (remark) |
| (3) `h-bands` (a) | The displayed bound equals `s-energy` (1) (REPORT2 (17)) with $k_{E_0}\to\chi$, $\Lambda_{\mathrm c}\to\mathcal Q=4h^s/\chi$; report line 103 says only "satisfies REPORT2 (17) with these $k,Q,s$". Kept, remark `Assembled display.` added, citation written `\nref{s-energy} (1)`. The reading of $c_s$ as $c$ at the row's exponent is flagged in the old Scope remark (kept). The "$d\ge1$" and "four half-spaces at distance $d$" in (b) are the writer's reading (report line 107 "exterior band contribution", line 112 union bound); now flagged. | corrected (remark) |
| (4) `h-direct` rational weight | The statement (b) wrote the weight as $\alpha=\alpha(h)$ and attached .999797 to it. The report (line 184) says only "weight each transition by $az^{\Delta x_1}$"; the rational value is not given. Statement now says "the edge weight of the 21 certificate as used in the report's computation; the report does not state the rational value". The reading $\alpha<.256225$ is declared the writer's and not used. Proof step 1.4 wrote $\mathsf M$ for the weighted matrix; now $\mathsf M_\vartheta$. | corrected |
| (5) `h-time` | The report (line 218) gives the three times in the paragraph on the smaller time $X$, not as values of (9). The statement (d) places them there; the Scope remark says that the report does not say which certificate row gives $a(h)$ at 21 and 12. Kept; no row is claimed in the statement. | left (faithful) |
| (6) `h-return-upper` $\Pi_0$ | The report writes $\Pi_0$ in (8) as bounded by an expectation; the proof is samplewise (REVIEW4 line 93). The node writes $\Pi_{oo}=\E\Pi^{\mathrm s}_{oo}$ and a Scope remark says so. Kept. | left (faithful) |
| (7) `h-criterion` length-zero path | Not in the report. The referee (line 37) has "$S_y=1$ and $f\le1$ close the diagonal case", which gives $\E|G_{yy}|^s\le c$, the same as the length-zero convention (and `s-remainder` (a) says "including length zero"). Kept, remark `Convention.` added. | corrected (remark) |
| (8) `h-spatial` (2), `h-time` (d) | `h-spatial`: report line 94 says only "squaring the sum of the two square roots in REPORT2 (7) and using $\sqrt{2y}e^{-y/2}\le1$"; the explicit arithmetic comes from REPORT2 (7) and REVIEW4 lines 39 to 41. All formulas of steps 2.1 and 2.2 recomputed against `s-remainder` (6), `s-rate` (1): consistent. Kept, remark `Assembled.` added. `h-time` (c), (d): steps $1+\log x=u+2\log u\le2u$, decrease for $x\ge e$, $y_0\le2K'\log(2K')\le(2K')^2$, $y_0\ge2D'$ are the referee's (lines 123, 125); remark `Supplied by the referee.` added. | corrected (remarks) |

## Certificate numbers, digit by digit

| node | numbers | result |
|---|---|---|
| `h-certificate` | table rows 12, 11.90, 11.85: $\Lambda$ .5522, .5483, .5464; $U$ .70, .70, .65; $N_{\mathrm q}$ 1024, 1536, 3072; required .44975313, .45370547, .45535786; lower sums .44982402, .45379217, .45535811; contraction .999664, .999749, .999887 (report lines 76 to 78). Referee: required .449753122, .453705464, .455357856; lower .449824025, .453792174, .455358116; margins .000070903, .000086710, .000000260 (lines 59 to 61). | all identical |
| `h-return-upper` | .6023290, .5684839, .5480843 (line 176); .49032736 (line 178); .490328 (table, line 10, REVIEW4 line 97); 38, 96, 290 columns; 355 terms; .74733887; endpoints .91707, .87519, .79333, .68201, .490328 at 21, 12, 6, 4, 2.309; escape uppers .96868, .98835, .99867, .99999750; scalar trial .91706538295, .87518602637; witness norm in [.49032735, .49032736], .490327351001577 | all identical |
| `h-return-lower` | .00897 (via `h-direct`), .0006720, .00007190, .000006780, 7.27e-8; independent 7.2725272334e-8; $l=22$, divisor 25 | all identical |
| `h-floor` | escape lower endpoints 6.32e-34, 1.14e-28, 1.78e-22, 2.97e-19, 1.10e-15 (R=10); benchmark $Jt=1.62$, $>1.10\cdot10^{-15}$, referee 1.108414202578e-15; 1.94e-26, 1.99e-24, 2.58e-25, 1.45e-21 | all identical |
| `h-time` | 3.365e10 (21), 3.573e14 (12), 2.249e18 (11.85); referee 3.36499094809e10, 3.57211471004e14, 2.24859010289e18 (round upward) | identical |
| other | `h-bands` table (edges and $(e,s,\chi)$, $Q<.854834$, $Q<.999157$, residuals .0413191, .6623316, $Q\le.9991561$, .8548335); `h-direct` (.001949, .2727, 1/81, .00897, 2.26, .999797, .8153648, 5.868644, 5.86865, 7.20, .00194855968, .272656391, 5.86864358116, $4/3\cdot(3a)^{111}$, 110, 35 iterations, .256225, 1.623473); `h-obstruction` (.390218, .609782, .3902179538198, .6097820461801, 1/2) | identical |

## Per node

### h-criterion: corrected

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| head | n/a | listed `s-threshold`, `in-fm`, neither cited in statement or proof (only in a remark) | C | corrected: `dictionary` |
| proof step 1.3 | REVIEW4 lines 30 to 33 | $a$ used without definition | C | corrected |
| statement (2) | report 39, REVIEW4 37 | length-zero convention unflagged | B | corrected (remark) |

Other displays (1), (2), steps 1 to 4 and the Poisson continuation agree with report lines 18 to 41 and REVIEW4 lines 28 to 37. No omitted proof passage found.

### h-certificate: faithful

Statement (3), (4), the table, steps 1 to 4 and the finite-sum step agree with report lines 43 to 80. Added hypotheses `0<h_0<1`, `0<\Lambda<1` are not in the report (see Unresolved).

### h-spatial: corrected

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| step 1.2 header | REPORT2 (5) to (7) | numbered citation not mapped | C | corrected: `\nref{s-remainder} (5), (6)`, `\nref{s-rate} (1)` |
| head vs body | n/a | `h-criterion` in head but not cited | C | corrected: cited in (a) |
| steps 2.1, 2.2 | report 94, REVIEW4 41 | arithmetic assembled from REPORT2 displays | B | remark added |

Displays (1) and (2) are identical to report (5), (6).

### h-bands: corrected

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| head | n/a | `s-remainder`, `in-fm` not cited in statement or proof | C | corrected |
| (a), remark | report 103 | explicit bound is the writer's substitution | B | remark `Assembled display.`; citation `\nref{s-energy} (1)` |

Display (2) and the table are identical to report (7) and lines 116 to 124.

### h-return-lower: corrected

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| (d) | n/a | cited `h-direct`, which depends on this node (cycle), and absent from head | C | citation moved to a remark |
| (2), $b_l$ | report 136 | assembled display, $b_l$ definition | B | remark `Assembled display.` |

### h-floor: corrected

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| head | n/a | `h-return-lower`, `h-bands` not cited; `h-direct` cited but not in head (cycle) | C | head `s-rate`, `dictionary`; `h-direct` citation replaced by the report's \S7 step 2 wording |
| (b) | report 149 | "with $R=10$" not in report | B | removed; remark says the report gives no $R$ there |
| (d)(ii) | n/a | "as in step $\langle1\rangle7$" pointed at the wrong step | C | now step $\langle1\rangle12$ |
| step 1.14 | report 164 "from §6.3" | pointed at step $\langle2\rangle2$ (Mehler bound) | C | corrected to the report's \S6.3 recurrence |
| display (1) | report 138 | assembled | B | remark |
| step 1.2 | REPORT2 (8) | citation | C | `\nref{s-rate} (2)` |

### h-return-upper: corrected (provenance only)

Verdict row number 14 corrected to 13. Statement, displays (1), (2), numbers agree with report lines 168 to 178 and REVIEW4 lines 93 to 111.

### h-direct: corrected

See item (4). Also: head lacked `s-remainder` (cited in statement), citation of REPORT2 (7) written `\nref{s-rate} (1)`, provenance rows 15 to 17 corrected to 14 and 16.

### h-time: corrected

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| statement preamble | report 195 to 212 | "the error studied" given as an explicit time-average formula; report gives none | B | replaced by the report's wording |
| head | n/a | `h-certificate` not cited | C | cited at "$\sigma/J\ge11.85$" |
| step 1.1 | REPORT3 (24) to (26) | not mapped | C | `\nref{f-cut} (1), (2) and (4)` |
| parts (c), (d) | REVIEW4 123, 125 | referee steps | B | remark added |
| provenance | REVIEW4 table | row 16 to 17 | C | corrected |

(3), (4), $W$, $C$, $X$ and the three times are identical to report lines 198 to 218.

### h-obstruction: corrected

Head listed `h-criterion` (remark only) and `s-threshold` (not cited): `s-threshold` now cited at $\mu=2.693851$, `h-criterion` dropped. Provenance row 17 to 18. Statement and proof agree with report line 228 and REVIEW4 lines 127 to 129.

## Reviews and dagrows

Reviews: all line numbers of REVIEW4 checked; one wrong attribution corrected (`h-direct.md`, the sentence "Neither a limiting rate nor the ratio-two target follows" is the report's, not the referee's). Dagrows `h.md`: dependency lists brought into line with the node heads (h-criterion, h-bands, h-floor, h-direct, h-obstruction); referee row numbers corrected (rows 11 and 12, 13, 14 and 16, 17, 18); one-line statements agree with the nodes.

## Unresolved

1. `h-certificate` statement adds `0<h_0<1` and `0<\Lambda<1` (the report states neither). Left; the table values satisfy them.
2. `h-bands` (b): "$d\ge1$" and "the square of distance $d$" are the writer's reading of the report's "exterior band contribution" (flagged in a remark, kept).
3. `h-direct` proof step 1.3: the report writes (7) for $1.8\le|E|\le8$ without naming the exponent; the node takes the table's second band $(1.8,3/4,.78)$ and uses $g_s$ with $s$ unspecified between 6/7 (central part) and 3/4. Left.
4. `h-time` remark cites "(23) of REPORT3": the rename table of f does not list (23), so the citation stays as text.
5. `h-floor` (a) second paragraph (any positive lower bound $m$, any $K>0$) is the report's \S7 step 2 use of \S5.4, stated by the writer as a general form; left, now with the report's words.
6. `h-return-lower` (d), `h-return-upper` (e): the parameters behind the endpoints are in the report's scripts only; unchanged.

## Counts

Displays compared: 29 numbered or unnumbered displays (report (1) to (9) and the 14 unnumbered ones used) plus 8 tables; about 140 individual constants checked. Corrections: severity A 0, severity B 7, severity C 14.
