# Audit of prefix c (REPORT6 / REVIEW6)

Source: `theory/large_t/REPORT6.md`, `REVIEW6.md`. Nodes: c-endpoint, c-resolution, c-plateau, c-log, c-mellin, c-blowup, c-intensity, c-open. After the corrections `nodes/test.sh c` prints COMPILED. The only overfull boxes it lists (59 pt and 64 pt, "while \output is active") are the page footer of the class and are not in a node. The one "undefined" hit is a font-shape warning.

## Settlement of the writer's uncertain points

1. **H1 to H4.** Confirmed: they are named in REPORT6 lines 5, 11, 21, 23 and defined nowhere in REPORT6 or REVIEW6. The remark of c-blowup transcribed this correctly but added that they "come from an earlier prompt that is not part of the record". The report does not say that, so the sentence now reads "their definitions are not available in the record". The remark also cited "\S3 of the referee report" for the table row on H4. The row is REVIEW6 line 32, and the reference is corrected.
2. **(6) versus (5) in the crossover remark.** REPORT6 line 25 says "using (6)" and section 7.2 (line 222) subtracts "(5)". REVIEW6 line 25 and line 88 say (5) is right because (6) has zero width. c-open item (i) and the remark Repair follow the referee. (5) of the report is display (4) of c-endpoint, and the node cites it so. Faithful.
3. **Normalisation of 0.000765333621872.** Report line 128: direct quadrature over the two endpoints gave the value, and "Equation (5) using the depleted matrix and a Voigt density gave the same displayed digits". Report (5) is the formula for $I_\eta(E)$ with its factor $\eta/\pi$ (node c-endpoint (4)). So the number is $I_\eta(E)$ at that sea, $E=0.17$, $\eta=0.35$. It is the quantity compared with the right side of (7), $0.00225687777908$. The value is below that bound; without $\eta/\pi$ it would be $0.0069$ and would violate it. The writer's remark said the report does not state the normalisation in words, which is true. The remark now adds the identification from report (5). The review file c-endpoint records it as an audit note.
4. **$\mathcal P_\eta(B_1^c)$ on a finite square.** Report 4.1 states the claim for $\mathcal P_\eta(B_1^c)$ and then works "on a fixed open square"; section 4.6 concludes "the claimed finite-square Abel asymptotic". On a finite square the sum can only run over landings in the square. c-log (d) writes $\mathcal P_\eta(\Lambda\setminus B_1)$ and (e) writes $\mathcal P_\eta(B_1^c)$ for $\mathbb Z^2$. This is the correct reading; faithful. (Notation not in the report; recorded as C, left.)
5. **Sense of convergence in (11).** Report lines 197 to 202: "This is distributional convergence", for smooth compactly supported tests of the two vectors, with the test evaluated at $(l,l)$ on the right; no total-variation bound. Item (a) of c-intensity says exactly this, with the time average for each sample as in the report. Faithful.
6. **$|p|=he^{uL}$.** Report line 160 has $|p|=he^{uL}$. The referee (line 60) has $|p|=h^{1-u}U^u$. Since $L=\log(U/h)$ the two are equal: $he^{uL}=h(U/h)^u=h^{1-u}U^u$. The node writes both. The limits $h/|p|=e^{-uL}$ and $|p|/U=e^{-(1-u)L}$ and the bound $\eta|p|/h^2\le|p|/U$ are the referee's. Faithful.
7. **`\nref` ids.** The writer's final message names `f-cofactor-measure`, which is an inventory block, not a node. NODEMAP has `f-measure`. It occurred in c-blowup (head, statement (g)) and in `dagrows/c.md`. Corrected in all three places. All other `\nref` ids in the c nodes and the dagrows are in NODEMAP (checked by script).
8. **Cross-node displays.** c-open item (iii) cites c-intensity (1), and report (11) is c-intensity (1): correct. c-mellin (d) cites c-log (3), and report (A) is c-log (3): correct. Every other internal display reference was compared with the rename table: c-endpoint (3), (4), (5) for report (4), (5), (6); c-resolution (1), (3) for (7), (7a); c-log (1), (2), (3) for (8), (9), (A). All correct.

## c-endpoint: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), "REPORT2 (10) (held in s-distance)" | brief rule 7; rename/s: REPORT2 (10) is s-distance (1) | citation not in the form `\nref{id} (k)` | C | corrected to `\nref{s-distance} (1)` |
| proof step 1.6, "REPORT2 (4), (10)" | same; REPORT2 (4) is s-remainder (4) | same | C | corrected to `\nref{s-remainder} (4), \nref{s-distance} (1)`; s-remainder is now genuinely cited in the proof, so the head list (s-distance, s-remainder, in-averaging) is exact |
| remark Check, last sentence | report line 128 | said the normalisation is not identified | C | identified from report (5); see point 3 |
| dagrows row, "zero-width limit (6) of REPORT2 (10)" | node (5) | used the report's number for a node display | C | reworded |

Statement displays (1) to (5) compared with report (2) to (6): identical. Proof steps 1.1 to 1.6 correspond to report 3.1 to 3.3; steps 1.1 to 1.4 use only the referee's lines 40 and 42 for justification, which the report itself leaves as "exact positive formula". Nothing is missing or added. Status checked equals NODEMAP.

## c-resolution: faithful

Displays compared: (7) with $\pi M^2=\tfrac12$, the rational function of 3.4, (7a), the identity $Y^T[H_1,F]Y=S_z^TF_C-F_CS_z$ and $d|g|=|Y_o^T[H_1,F]Y_x|$. All identical up to renaming. The integral $\pi|g|^2/\sqrt{\eta^2d_0^2+|g|^2d_0}$ is the referee's (line 44, there with the factor $M^2$, which the node's step 1.3 reinstates). The conclusion $I_\eta\le h/d$ is report 3.6, and the node places it in (c); it uses $\pi M^2\kappa^2/\sqrt{\kappa^2+\eta^2}\le\tfrac12\kappa$, which is a one-line step the report leaves implicit. Status accepted equals NODEMAP. Dependency c-endpoint exact. Check numbers (0.4999712515, $4.39\times10^{-10}$, 1,600 cases, 400 at eigenenergy) agree with REVIEW6 line 54.

## c-plateau: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows | proof step 1.1 cites `\nref{c-endpoint}` (3) | c-endpoint missing from the dependency list | C | added in head and in dagrows |

(7b), the example ($K=5.031437819$, $0.05224285681$, $<0.053$), the Withdrawn remark (counterexample of REVIEW6 line 52) and the Repair remark (rate $O_h(\sqrt{\log d}/d)$, lines 30, 88) are faithful. Status accepted.

## c-log: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), second sentence | report line 170: "uniform-in-$E$ bound" | node said "uniformly in $E$ and $\eta$" | B (extra uniformity claim) | corrected to "uniformly in $E$" |
| head and dagrows | no `\nref{s-distance}` in statement or proof | s-distance listed but not cited | C | removed |
| step 7.1, "REPORT2 (4), (5) (s-remainder)" | rename/s | form of citation | C | `\nref{s-remainder} (4), (5)` |

Displays (8), (9), (A) and all estimates of sections 4.1 to 4.6, 5.1, 5.2 compared line by line (exponents $1/4$, $3/4$, $7/4$, $3/2$, $4-3/4$; ranges $|p|\le h^2$, $h^2<|p|\le1$, $|p|>1$ with $2Mh^2$, $4Mh^2\log(1/h)$, $h^2$; $2^{|\Lambda|/2}e^{-E^2/16}$; $n=40$, $K=h^{-4}$, $\beta=1/2$, $C_h=3M+2h\|\rho'\|_\infty$, $O(h^{25/4})$; $1+4h^2$, $4(1+4h^2)/K^2+4\eta/(\pi K)$; $\eta=c/(2\sigma T)$): identical. The parenthesis "(Then $L\to\infty$ automatically.)" in the statement is true ($U/h=\min(1/h,h/\eta)$) but is the writer's, not the report's (the report lists $L\to\infty$ in the display). The sentence "$\bar P_1(T)=N_h\mu_h([0,1])$" in step 8.4 is an identity the report does not write. Both are left (C, harmless). Repair remark quotes REVIEW6 line 14 and §2 line 62 correctly. Status accepted.

## c-mellin: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows | proof step 1.2 cites `\nref{c-blowup}` (1) | c-blowup missing | C | added |
| statement (d), proof step 1.5, "REPORT2 (13)" | rename/s: (13) is s-coefficient (1) | citation form | C | `\nref{s-coefficient} (1)` |

(10), the Mellin integral, the asymptotics $2\rho(E)/\bar\omega+O_E(\bar\omega^{-3})$, the dilation identity and the static count compared: identical. Step 1.2 spells out the Gamma integrals ($\Gamma(1/2)(\delta\pm ip)^{-1/2}$) that the report cites as "elementary Gamma integrals"; the computation is correct and is not in the report (C, left). The sentence "At $d>2$ ... unproved" is kept out of the statement and recorded in Not refereed. Status accepted.

## c-blowup: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head, statement (g), dagrows | NODEMAP | `f-cofactor-measure` is not a node id; the node is `f-measure` | C | corrected in all three |
| head and dagrows | statement (i) cites `\nref{c-endpoint}` | c-endpoint missing | C | added |
| REPORT3 citations (19), (1), (3), (5), (9) in statement, proof and remarks | rename/f: (19) f-superfield (2); (1) f-measure (1); (3), (5), (9) f-expansion (3), (5), (9) | citation form | C | rewritten as `\nref{id} (k)` |
| proof step 1.2 | report line 38 | writer added "Disertori--Spencer--Zirnbauer type" and "cited by the report without authors". The report gives only the link "Supersymmetric Green functions" (arXiv math-ph/0310021). | B (unsupported attribution) | removed |
| remark Not refereed | REVIEW6 line 32 | "\S3 of the referee report" was the wrong place for the H4 row | C | now "REVIEW6 line 32" |
| remark Not refereed | H1 to H4 | "they come from an earlier prompt" is not in the source | C | reworded; see point 1 |

Statement parts (a) to (i) compared with report sections 1.1 to 1.5 and 2.1 to 2.4 including (1), the face weight (2) and the dilation identity (3): identical, with the repairs applied ($\nu\,\mathrm{Im}\,z_\nu>0$; reference "(3)" is REPORT3 (3); the $1/s$ contact refers to unit-time fields). The two negative sentences of 1.3 ("neither fact gives ...", no singularity between $1/17.40$ and $1/2.309$) are in the Scope remark and not in the statement, which is acceptable. Status accepted.

## c-intensity: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows | step 3.2 cites `\nref{s-distance}` for REPORT2 §5 | s-distance missing | C | added |
| statement (a), proof 2.1, step 4.1 | rename/f, rename/s | citation form for REPORT3 (19), (12), (18) and REPORT2 (4) | C | `\nref{f-superfield} (2)`, `\nref{f-density} (1)`, `\nref{f-superfield} (1), (2)`, `\nref{s-remainder} (4)` |

(11), (12), the biased measure, the limits $h^{2u}[(1+r)^2/(1+r^2)+o(1)]$, $n=60$, $K=h^{-4}$, the clipped mark with $h^4$, and the referee's constants ($O_f(h^{-4}/\log(1/h))$, $O_f(h^{29/4})$) compared: identical. Units of (a), (b): the node says "physical units". The report writes $H+\mathrm{diag}(f)/t$ in section 6.1 without stating units while its preamble (line 27) works in $\sigma$-units; see Unresolved. Status accepted.

## c-open: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head and dagrows | statement cites `\nref{c-log}` (items (i), (iii)) and `\nref{c-resolution}` (item (iv)) | both missing | C | added |

Items (i) to (iv) compared with report line 25 and sections 5.4, 7.1 to 7.4; odds ("about even", "below 10%") correct and labelled as the author's subjective estimates. The (6) versus (5) repair is applied. Status conjecture equals NODEMAP.

## Unresolved

1. c-intensity (a), (b): "physical units" is the writer's reading. REPORT6 section 6.1 does not state units for $H$ and $t$ there. Left.
2. c-log: the parenthesis "Then $L\to\infty$ automatically" and step 8.4's identity $\bar P_1=N_h\mu_h([0,1])$ are additions not in the report (true, harmless). Left.
3. c-mellin step 1.2: explicit Gamma computation not in the report. Left.
4. REPORT3 citations by section ("REPORT3 \S5", "\S6", "\S8") in c-intensity and c-blowup: the rename tables give displays, not sections, so these stay as text.
5. NODEMAP status of c-endpoint is `checked` on the basis of one 3x3 identity check (a check of formulas only); not changed.

## Counts

Displays compared: 5 (c-endpoint) + 5 (c-resolution) + 1 (c-plateau) + 3 (c-log) + 1 (c-mellin) + 3 (c-blowup) + 2 (c-intensity) = 20 numbered displays, plus 11 unnumbered displays and constant lists (rational function, commutator identity, comparison bound, dilation identity, tail bounds, and others).

Corrections: severity A: 0. Severity B: 2 (c-log uniformity in $\eta$; c-blowup unsupported attribution). Severity C: 17 (dependency lists 6, `f-cofactor-measure` id 1 occurring in 3 files counted once, citation forms 6 nodes, wording 3, dagrows rows 7 edited).
