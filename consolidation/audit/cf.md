# Audit of prefix cf (REPORT32, REVIEW32): finite-distance Abel profiles on the Gaussian chain

Method: the six nodes, six review records, `consolidation/rename/cf.md` and `consolidation/dagrows/cf.md` were compared with REPORT32 and REVIEW32 (both read in full; line numbers are those of `cat -n`). Every digit of the fraction tables was compared by script against REPORT32 section 4 (30 rows of 9 columns, benchmark and strong disorder; the plateau tables, 6 rows; the boundary table, 4 rows; the referee's Table 3 and Table 4 by eye): no difference. Dependency lists were compared by script (head against `\nref` of statement and proof, remarks excluded) and statuses against `dag.md`. Two numerical readings were recomputed by the auditor (see the transcriber's points).

## Verdicts

| node | verdict |
|---|---|
| cf-band | corrected (one class A, three class C, one class B) |
| cf-leads | faithful |
| cf-boundary | corrected (class C) |
| cf-shift | corrected (one class A) |
| cf-profile | corrected (class C, B) |
| cf-coefficient | corrected (one class A, class C) |

## Per node

### cf-band
| location | source | what differed | sev. | action |
|---|---|---|---|---|
| `\nodehead` | REPORT32 3.1 (statement cites static density) | statement (a) cites `\nref{v-marks}` (c), which defines $p^\ast_n(E;X)$, but v-marks was not in the head (nor in dagrows). v-marks is accepted | B | added to head and dagrows |
| proof 1.3, step 2.1 | REVIEW32 line 37 | "also $A_->1000$" is in neither source | C | removed |
| proof 1.4, step 2.3 | REPORT32 end of 3.1: "at either $\xi=.8$ or the median" | "at any ordinate" | A | weakened to the report's two ordinates, with the referee's wording |
| remark Repair (i) | REPORT32 3.1 | said the referee's version differs by "the constant $A_-$ with $\mathsf K$"; the report's $A_-$ has $K$ too | C | removed that phrase |
| statement, (1), (2), $A_\pm$, exponents 200, 237/2, $n\ge19$, $0<\varepsilon<1/10$, $N$-free, proof steps | REVIEW32 lines 18 to 41 | none; (2) is the referee's bracket including $6M^2\mathfrak G_{\rm r}C_5n^{-11}$, $3M^2\mathfrak G_{\rm r}n^{-5}$ and $\varepsilon$; statement (b) says no leading correction and no distance for .05 | | faithful |
| formula of $\mathcal O_m(X)$ in statement | `ch-shear` (2), `v-bridge`; REVIEW34 lines 25 to 31 | see Unresolved 1 | | left |

Dependencies after correction: ch-shear, ch-local, v-bridge, v-marks, ch-leads, ch-profile, ch-marks, ch-crossing, ch-plateau; all accepted in `dag.md`.

### cf-leads: faithful
Display (1), constants $q,\mathfrak L,\mathfrak L_{\rm c},\upsilon_h$, $N$, $\mathcal C_{\rm col}=h^{1/2}\sqrt{\mathfrak L\mathfrak L_{\rm c}}$, the three costs $4\upsilon_h\eta^{1/16}$, $2\mathcal C_{\rm col}\eta^{15/16}$, $2MN\eta^{1/4}$, the threshold $(4+2h^2)\eta^{1/8}$ and both proof steps agree with REVIEW32 item 2 (lines 43 to 51); the report's $2h^2\eta/a^3$ and the referee's $2h^2\eta^{1/4}$ are both recorded. $\beta_\bullet$ for the report's $w$ is the transcriber's rename (rename table). Head {ch-leads} equals the `\nref` set. The review record quotes lines 8, 43 to 51 correctly. No change.

### cf-boundary
| location | source | what differed | sev. | action |
|---|---|---|---|---|
| step 2.5 of 1.1 | REPORT32 3.3 step 1; REVIEW32 line 60 | "root spectral measure" undefined in the step (defined only in remark Reading (ii)) | C | the step now says "the spectral measure of $\delta_0$, the launch site" |
| displays (1) to (6), parts (a) to (d), steps 1.1 to 1.4 | REPORT32 (5) to (10); REVIEW32 lines 53 to 66 | none beyond the renamings; the tail term is the referee's $4\eta/(\pi E_{\rm c})$, which is a reading recorded in remark Repair (i) | | faithful |

The `Repair` remark was read for sense: item (i) states that the report has $4/(\pi E_{\rm c})$ and the referee $4\eta/(\pi E_{\rm c})$, "no larger for $\eta\le1$": correct. Items (ii) to (iv) are accurate. Dependencies {v-riccati, ch-leads, v-bridge, v-curvature, ch-local}, all accepted, equal the `\nref` set.

### cf-shift
| location | source | what differed | sev. | action |
|---|---|---|---|---|
| statement, last sentence of the conjecture and "is conjectured to have" | REPORT32 (11), summary item 3, section 6 | the node conjectured an error $o(d^{-1/2})$ for $A_d(\xi)$ against the model, and called the effective length $L/2+\delta_h$ "conjectured". The report states no remainder for the profile; $o(d^{-1/2})$ occurs only as supposed relative transfer error (iii); $L/2+\delta_h$ is a supposition (i). The conjecture stated is sharper than display (11) | A | statement weakened: order $d^{-1/2}$ and a constant shift in the model form (1); the effective length is "supposed" (assumption (i)); the remainder sentence now says the report states none. Reading (i) rewritten |
| remarks, odds | REPORT32 section 6; REVIEW32 line 68 | 70% and 55% are the author's, none is the referee's | | faithful |

Dependencies {ch-profile, v-curvature}, accepted; `cf-boundary` and `ch-local` occur only in remarks.

### cf-profile
| location | source | what differed | sev. | action |
|---|---|---|---|---|
| `\nodehead`, dagrows | statement (e), (g) cite `\nref{cf-shift}` (1), which defines the "shift model" column and the $\delta_h$ correspondence | cf-shift missing in head | B | added (cf-shift is a conjecture; the node is numerics, not refereed, so no rule-10 closure issue) |
| (d) | REPORT32 section 4 step 1 | $u$ used for $(t^2-\gamma^2)/(t^2+\gamma^2)$ and for the width multiplier in the same node | C | written $\varsigma$ with its definition; rename row added |
| Reading | dictionary reserved symbols | $R$ (reserved $R=d-1$) used for the slope-grid radius, $\gamma$ for a Cauchy half-width: not said in the node | C | stated in remark Reading (iv) |
| (c) cutoff check | REPORT32 "Cutoff checks"; REVIEW32 line 78 | see passage 1 below | B | sentence added, see Unresolved 3 |
| (g) | REVIEW32 line 113 | shifts 3.404 and 7.041 not labelled in-sample in (g) | C | label added there (already in (h)) |
| table captions | brief point 2 | the label "deterministic floating point without certificate" was on the statement head and (e) but not on every table | C | added to each caption (Tables 1 to 4) |
| Tables 1 and 2 (parts (i),(ii)), Table 3, Table 4, all numbers of (a) to (h) | REPORT32 section 4 and REVIEW32 lines 72 to 117 | none (script comparison; the strong-disorder, benchmark and the referee's tables digit for digit) | | faithful |
| Reading (iii) and (g) "inverse shift ... for the fine fraction" | REPORT32 | not in the source; checked | | see transcriber's points; marked as transcriber's reading |

Dependencies after correction {cf-boundary, cf-shift, ch-profile, v-curvature}. Every formula these nodes define what is computed: cf-boundary (1), (2) the transfer; cf-shift (1) the shift model; ch-profile (b) the limit $F$; v-curvature $s_h$. No sentence presents a number as proved or as a bound: the analytic bounds quoted (Taylor remainder, alias, interpolation $3.7\cdot10^{-5}$) are labelled as pricing one part only, in exact arithmetic.

### cf-coefficient
| location | source | what differed | sev. | action |
|---|---|---|---|---|
| (e), the independent static cylinder | REPORT32 section 4 "Independent constant": "gives the finite-distance static density by (10)" | node wrote "by the asymptote of `cf-boundary` (6)" (REPORT32 (10)). In that paragraph (13) and (8) are REPORT27's; REPORT32 (10) is an asymptote at the upper boundary and gives no finite-distance density. The citation asserted more than the source and is very probably wrong | A | now "by (10) of the report (read as REPORT27 (10), `ch-plateau` (4))"; Reading (iv) added. Unresolved 4 |
| (c) | REVIEW32 lines 105, 107 | the half-widths $\pm.10$, $\pm.003$ were labelled author's judgement only in (f) | C | stated again beside the estimates in (c) |
| table captions | brief point 2 | label missing on the tables | C | added to Tables 1 to 3 |
| Tables 1 to 3, all numbers, ratios .9833 and .9819, depth rerun (12.21495; 12.09100 to 12.10386; .0000014; 11.79272 to 11.83666), intervals [11.77588,11.83537] and [.322541,.323486], 11.61242 and 11.59578 | REPORT32 section 4; REVIEW32 lines 103 to 109 | none | | faithful |

Dependencies {ch-plateau, cf-boundary}: ch-plateau defines $\mathfrak c_h$ and the factorisation used; cf-boundary defines the Riccati values compared. The corrected-plateau tables are placed here, not in cf-profile (point 4): REVIEW32 item 5 (lines 103 to 109) holds the $d=1000$ amplitude numbers, the tables divide by the coefficient estimates, and cf-profile says where they are. Acceptable; both nodes are numerics with the same label.

## Rulings on the transcriber's points

1. **$\mathcal O_m(X)$ formula in cf-band.** The node's stochastic form $\int\dd\mathfrak m(\theta_0)\E[\frac{g_E(\theta_0)}{g_E(\theta_m)}W_m1_X]$ is not what REVIEW34 lines 25 to 31 write: $2\mathfrak Z_E\langle\mathfrak t/(g_E\circ\mathcal C_{\rm s}),(\mathcal Q_E^m;X)\mathfrak t/g_E\rangle_{\Upsilon_E}$ (the same bilinear form is REPORT27 section 6 step 6, line 249). The two are different expressions of one quantity (REVIEW34: "integration over the common height ... gives $W_m/2$", whence the factor 2), and I could not verify their equality without the normalisations of $\mathfrak m$ and of the leads. The node is marked as the transcriber's reading; node unchanged. Unresolved 1.
2. **$K_{\mathbb R}g_{\mathbb R}=\mu_Eg_{\mathbb R}$.** Neither source writes it; the report says $g_{\mathbb R}$ is "the right eigenfunction in (7)" and the referee "(7) and its eigenfunction by conjugation", "Tonelli and (7) give the eigenvalue", which uses exactly this equation. Accepted, marked as reading in cf-boundary Reading (i).
3. **Root = launch site 0, $\E v_0^2+2h^2=1+2h^2$.** Correct: REPORT32 section 2 says the launch site is zero, and $\operatorname{Im}G_{00}/\pi$ is the Poisson smoothing of the spectral measure of $\delta_0$; $(H^2)_{00}=v_0^2+2h^2$ for the nearest-neighbour chain, the cross terms vanish. Wording of step 2.5 improved (class C above).
4. **cf-shift conjecture.** Was more than (11): the remainder $o(d^{-1/2})$ was added. Corrected (class A above). Now: order $d^{-1/2}$, constant shift, the model form (1); suppositions (i) to (iii) in the heuristic remark.
5. **776 and 5654 at $\xi=.8$ and the median.** Recomputed by the auditor with $F(x)=1-2\sum(4k^2x^2-1)e^{-2k^2x^2}$ and the report's formula: 775.4 and 5652.6 (benchmark, $s_h=1.308637871050$, $b=3.404$), 498.3 and 3632.8 (strong, $s_h=3.3765064448847$, $b=7.041$); at $\xi=1.6$ one gets 523 and 336. The reading is right.
6. **"The difference of the two published pairs".** REPORT32 fine minus REVIEW27b at $d=48$: $.292859-.27183=.0210$, $.793000-.76996=.0230$. The coarse pair would give .0222 and .0238. Reading right.
7. **$2\operatorname{arsinh}(e^{-2c_0})=2\log2-4c_0+o(1)$.** Correct ($\operatorname{arsinh}X=\log2X+o(1)$); it gives both $-c_0$ and $\tfrac12\log2$ after division by $4g_{\mathbb R}(x)$, consistent with (10) and REVIEW32 line 66. Accepted as a transcriber's step (it is a restatement of the referee's "gives both the slope and the $\log2/2$ term").
8. **Readings in the head**: $4\eta/(\pi E_{\rm c})$ for the report's $4/(\pi K)$ (referee's, line 60; consistent), $K\to E_{\rm c}$, $w\to\beta_\bullet$ (rename table; cf-leads follows the referee): accepted.

## The passages to check

1. **Cutoff baseline (cf-profile (c)).** Numbers copied correctly: .06932951 to .06933898 (report), .0693295143 to .069338980 (REVIEW32 line 78), $e^{-24.9641}$, $e^{-32.7440}$, energies .465753 and .532289, .01621. The baseline .06932951 differs from the table's coarse .06862132. Sources: the report says the check is "At the benchmark, $E=0$"; the table entries are "the ratio of two energy sums" (REVIEW32 item 4). The referee's sentence "This diagnostic uses coarse spacing with the SVD and grouped terminal switches" is a statement about the configuration; it does not explain the difference to .06862132, and in the report the SVD and the grouped terminal are features of the fine run. The node copied the sentence in quotation marks and did not claim it as the explanation; I added that the baseline is not the table value, that the check is at $E=0$, and that neither source gives the reason. See Unresolved 3.
2. **"Root" wording**: ruled above.
3. **Stray row** "`H`-free: `p`" in `rename/cf.md`: the row is real (the probability $p$ of cf-band) but the label "`H`-free:" corresponds to nothing; the label was removed, the row kept. A row for $\varsigma$ was added.
4. **Corrected plateau tables in cf-coefficient**: acceptable (above).
5. **`Repair` remark in cf-boundary**: reads correctly.

## Further points of the brief

1. Accepted statements: cf-band, cf-leads, cf-boundary carry the referee's hypotheses and constants (checked against lines 18 to 66). cf-band says that the band gives neither a leading correction nor a distance for .05. For cf-boundary the report's $4/(\pi K)$ is replaced by the referee's $4\eta/(\pi K)$.
2. Numerics: all tables digit for digit; the label is on both heads, every caption (after correction) and the check remarks; ±0.10 and ±0.003 are the author's judgement without coverage guarantee, in (c) and (f)(i) of cf-coefficient and the head row; the shifts are in-sample fits (cf-profile (g), (h)(i), dagrows). The sentence "evidence about finite distances ... not a statement about the limit" stays within REVIEW32.
3. Dependencies: after the three corrections head, `\nref` set and dagrows agree for all six nodes. No accepted node depends on a node that is not accepted, checked or input (v-marks, v-bridge, v-curvature, v-riccati, ch-* all accepted).
4. Reserved symbols: $R$ and $\gamma$ (local, now stated), $u$ (now $\varsigma$ for the rational function). Not changed: $A_-$, $A_+$ (cf-band) and $A_d(\xi)$ (cf-shift, cf-profile) use the reserved letter $A$ (adjacency matrix) with subscripts for constants and the Abel fraction; $M=(2\pi)^{-1/2}$ is the bound of the density of the dictionary (consistent); $\mathsf T_\eta$ avoids $T$. Unresolved 5.

## Unresolved

1. cf-band statement, display of $\mathcal O_m(X)$: "$\mathcal O_m(X)=\int\dd\mathfrak m(\theta_0)\,\E_{\mathcal S_E,\theta_0}[\frac{g_E(\theta_0)}{g_E(\theta_m)}W_m\one_X]$". REVIEW34 lines 25 to 31 write $2\mathfrak Z_E\langle\mathfrak t/(g_E\circ\mathcal C_{\rm s}),(\mathcal Q_E^m;X)\mathfrak t/g_E\rangle_{\Upsilon_E}$. Same object by REVIEW34's own account, but equality of normalisations not verified; needs a referee or the owner. Not changed on REVIEW34's strength.
2. cf-band statement (a), "(the leads of `ch-leads` (d), (e))": whether the leads are inside the expectation of $\mathcal O_m$ is unstated in both sources (already in Reading (i)).
3. cf-profile (c): the difference between the cutoff-check baseline .06932951 and the table value .06862132 is not explained by the sources. Likely cause (the check is at $E=0$, the table is energy-integrated) is the auditor's inference and is not written in the node as a fact.
4. cf-coefficient (e): "by (10)" is read as REPORT27 (10) (= `ch-plateau` (4)). The report does not label it. If the author meant REPORT32 (10), the node now says less than the report, not more.
5. Notation: the reserved $A$ in $A_\pm$ and $A_d(\xi)$ (names from the report and referee). Renaming would change displays in cf-band, cf-shift, cf-profile; left to the owner.
6. NODEMAP row cf-band does not list v-marks among its sources; nothing else. (NODEMAP not editable here.)

## Counts

Displays compared: cf-band 2 (plus $A_\pm$), cf-leads 1, cf-boundary 6, cf-shift 1, cf-profile 5 numerical tables and 4 formula displays (about 180 rows of numbers), cf-coefficient 3 tables (about 30 rows): 17 displays and 9 tables.
Corrections: class A 3 (cf-band "any ordinate"; cf-shift sharper conjecture; cf-coefficient wrong cross-reference). Class B 3 (v-marks in cf-band head; cf-shift in cf-profile head; cutoff-baseline note in cf-profile). Class C 12 (cf-band "also $A_->1000$", Repair (i); cf-boundary root; cf-profile $\varsigma$, Reading $R,\gamma$, in-sample label, captions; cf-coefficient half-width statement, captions; rename stray label, $\varsigma$ row; review cf-profile gap).

Checks after the corrections: `nodes/test.sh cf`: COMPILED (26 pages), no overfull box wider than 5 pt, no missing characters. `tools/dag.py assemble`: 337 rows written. `tools/dag.py check`: errors only on cr- rows; none on cf- rows.

## Owner's decisions, 2026-12-05

1. **The display of 𝒪_m(X) in `cf-band`.** Left, marked as a reading. It writes the report's words ("the open
   angular integral with W_m 1_X after taking out λ_E^m and retaining the undoing factor g_E(θ_0)/g_E(θ_m)
   against μ(dθ_0)P_E^m") as a formula. That it equals the form 2ℨ_E⟨𝔱/(g_E∘𝒞_s), (𝒬_E^m; X)𝔱/g_E⟩ now in
   `ch-profile` step ⟨2⟩3 (after REVIEW_T3 A7, and in REVIEW34 section 1) is put to a supplemental referee
   report (REVIEW_T5).
2. **Whether the leads are inside the expectation of 𝒪_m.** Left in Reading (i); to REVIEW_T5 with item 1.
3. **`cf-profile` (c), the baseline .06932951 against the table's .06862132.** Left as the audit left it: the
   node states both numbers and no cause. Both are floating point without certificate.
4. **`cf-coefficient` (e), "by (10)".** Left; under either reading the node says no more than the report.
5. **A_±, A_d(ξ).** Left: subscripted, local, the names of the report and of the referee; `consolidation/rename/cf.md`
   records them.
6. **NODEMAP row of `cf-band`.** The `from` column names sources, not dependencies; no change. The dependency on
   `v-marks` is in the node head and the dagrow.

The three class A corrections of this audit were all weakenings to the sources: a claim about every ordinate
where the report speaks of two; a conjecture stated more sharply than its author stated it; a citation of a
formula that cannot give what was claimed for it.

## After REVIEW_T5b (2026-12-05)

| unresolved item | REVIEW_T5b | verdict | done |
|---|---|---|---|
| 1, 2. the display of 𝒪_m(X) in `cf-band`; the leads | F1 | CORRECT: the three forms are the same object, independent of the leads; both bounds hold as printed | sentence added to Reading (i) |
| (transcriber's steps in `cf-boundary`) | F2 | CORRECT | sentence added to the Reading remark |
| (the conjecture of `cf-shift` after the audit's weakening) | F3 | CORRECT AFTER REPAIR: three sentences reworded | applied by the owner in the referee's words |
| 4. "by (10)" in `cf-coefficient` (e) | F4 | CORRECT: the code uses (10) of REPORT27 | sentence added |
| 3. the baseline .06932951 against .06862132 in `cf-profile` (c) | F5 | CORRECT, clarification: energy integration accounts for the difference | the referee's clarification replaces two sentences of (c) |

