# Audit of prefix fc (REPORT38, REVIEW38): the certified upper curve, the floors, the Taylor coefficients

Method. The nine nodes `nodes/fc-{curve,budget,relaxation,floor,taylor,hankel,column,tags,open}.tex`, the nine records
`reviews/fc-*.md`, `consolidation/rename/fc.md`, `consolidation/dagrows/fc.md` and the fc rows of `NODEMAP.md` (lines 417 to 425)
were compared with REPORT38 (read in full) and REVIEW38 (read in full; line numbers below are those of `cat -n`, 220 lines).
Every display, constant, range and hypothesis of the statements was compared by eye; the numbers were compared by script
(`python3 -I`, standard library only, written to the session scratchpad, nothing run from the project directories):

* the 18 rows of fc-curve (T as exact rational, U(T) in billionths) against the 26 rows of
  `theory/large_t/review38_scratch/rebuilt-table.out` and against the referee's table (REVIEW38 lines 198 to 209);
* the nine Taylor fractions of fc-taylor: numerator and denominator extracted from the `.tex` (TeX line breaks and the
  `$-$` signs removed, digit strings compared as integers, then as `Fraction`s) against `review38_scratch/taylor38.out`, also
  against `scratch38/taylor38.out` and, for degrees 22 to 30, `independent-taylor.out`;
* the Hankel numbers of fc-hankel against `independent-taylor.out` and, independently, recomputed from the nine fractions
  (m_i = (-1)^i i! beta_i, beta_i = c_{22+2i}/c_22): the 2x2 determinant, the 3x3 determinant, the quadratic form of
  y^2-19y/20+6/29 and n_0 n_2 - n_1^2 are equal as exact fractions to the values of the node; c_24/c_22 = -23/144 - 11 w^2/156
  holds exactly;
* every number with five or more digits (or four decimals) of REPORT38 and REVIEW38 against the text of the nodes and records
  (none missing; the only two strings of REVIEW38 not found are the path `45287457` and the tail `000120` of the
  guard list "4,000,000,17,000,000,120"), and the reverse for the nodes against REPORT38, REVIEW38 and the output files
  (the only numbers not in the two reports: 0.009999983, which is `ft-enclosure`; 124487, which is in `floor.out`; and 0.425155732,
  which is my added note, from `large-rows.out`);
* the three short enclosures against `scratch38/shortrows.out`; the obstruction values against `obstruction.out` and
  `independent-relaxations.out`; the floors against `floor19.out`, `floor21.out`, `independent-aux.out`; the Volterra
  numbers against `virgin.py`, `virgin.out`, `independent-aux.out`.

## The points of the brief

**(1) Numbers.**

*fc-curve.* All 18 rows (T, exact rational, U(T)) are identical to the referee's table and to `rebuilt-table.out`
(script: T as `Fraction`, U x 10^9 as integer; 18 of 18 equal; 4.25 17/4 0.002259666, 4.50 9/2 0.005243724, 4.63 463/100 0.007975348, 4.65 93/20 0.008522385,
4.69 469/100 0.009651514, 4.700 47/10 0.009961368, 4.75 19/4 0.011619926, 4.85 97/20 0.015749792, 5 0.024268878, 5.50 11/2 0.082920867,
5.5915 11183/2000 0.099949184, 6 0.198652972, 6.5 13/2 0.337253176, 7 0.425155670, 8 0.559328336, 9 0.711087438, 10 0.880309656,
10.65 213/20 0.998662466). The 26 rows of the checker's table contain eight horizons that are not in the node (and are not in REPORT38
Table 1 or in the referee's table; the node's remark Check says that eight rows beyond the printed table exist, citing REVIEW38
line 178): 233/50 = 4.66 (0.008783866), 117/25 = 4.68 (0.009342709), 277/50 = 5.54 (0.090110662), 279/50 = 5.58 (0.097687143),
19/2 = 9.5 (0.792977495), 52/5 = 10.4 (0.952215105), 21/2 = 10.5 (0.970634606), 53/5 = 10.6 (0.989266495). None of them changes
a statement of the node: the two below 0.01 (4.66, 4.68) lie before 4.700. The four doubled charges (1073133, 5242661, 47046315,
129062629) and the four-run table (all eight U(5), U(6) entries and the four active/exterior/s triples) are identical to REVIEW38 lines
157 to 162 and 171 to 176 (and to REPORT38 section 5). The winning trajectory of each row, read from the label column of the
output: `wide` (13,681,815 active) for every row except 7 (`closure`, the 8,341,067-active run) and 9 (`base`), as the node states in step <1>5
(see the added note under point 2 below for the one sentence of REVIEW38 that reads otherwise). The guards (2^127, 2^126, 2^120, 2^112, 59, 4S, 256S, 12KS, 180(12KS)^2, 24 contributions, 4(26*2^30)(4S),
6(4*10^6) and 6(2^24) edges, sqrt(4(17*10^6)), sqrt(4(54*10^6))) are as in REPORT38 <2>3, <2>4 and REVIEW38 line 56. Checks: K = 4+5(10+1) = 59;
4(4*10^6)(4S)^2 < 2^127; 4*2^24*(4S)^2 = 2^126; 256S = 2^56, squared 2^112. The three formulas (2), (3), (4), (5) of the node agree with REPORT38 <2>5, <1>3, <1>4 up to the
renamings of the table. 0.070915 = 4.700 - 4.629085.

*fc-budget.* The six lines (keys, a, b_0) are identical to REPORT38, REVIEW38 lines 38 to 43 and `independent-current.out` (script, digit for
digit). The eight pairs (A, B) are identical to REVIEW38 lines 47, 48. 24 x 9 = 216.

*fc-relaxation.* 0.012700835, 0.021185342, 0.007272885, 0.014545770 (= 2 x 0.007272885), 19437/500000 = 0.038874 = 0.15^2+0.11^2+0.06^2+0.025^2+0.007^2,
44, 33/8, 29/8, 19/8, degree 62, (2r)^63/63!, a_min = 267121255827/500000000000: identical to REPORT38, REVIEW38 and `obstruction.out`,
`independent-relaxations.out` (units 1e-9: 12700835, 21185342, 7272885; the node's step <1>3 gives the weaker 0.012700835 as "first test", as REPORT38).

*fc-floor.* 10^-61 with amplitude 193209e-21 and lambda = 19 (`floor19.out`: "floor 4 6 19 2048 35 amplitude units 1e-21 193209 probability >= 10^- 61"),
10^-928 with b(6,16,104) > 35852/10^6 (`independent-aux.out`), 1/40, 400 (= 1600/4), lambda >= 60, z/lambda <= 1/8, 0.999944565749 (z-retention (f), z-table, z-finite-time (b)),
24^151/[151!(1-24/152)], (8z)^61/[61!(1-8z/62)], 35 < n <= 150, 1/2048 mesh and 256 cells, 10^-64 scale, 6^k/k!: identical. The lambda = 21 replay
(124487e-21, 10^-68) is in `floor.out` and `floor21.out`.

*fc-taylor.* **Character-by-character comparison of the nine fractions: all nine numerators and all nine denominators of the node, with TeX line
breaks removed, are identical digit for digit to `review38_scratch/taylor38.out` (and to `scratch38/taylor38.out`, which are equal to each other); lengths of the denominators 15, 24, 32, 40, 49, 58, 69, 78, 86 digits;
the signs (degrees 24, 28, 32, 36 negative, 22, 26, 30, 34, 38 positive) agree; the first five also agree with `independent-taylor.out`.**
One misprint in the source: REVIEW38 line 101 prints the degree-30 denominator with three zeros fewer (46 digits) than the file (49 digits); the node
uses the file and says so in the review record (added). The errors (0.00499846052918, 0.00499636271164 through 2.488; 0.00540676987821, 0.00443345465055 through 2.268; sums 0.00999482... and 0.00984022... < 0.01),
the three uniform endpoints (0.009965960299 at 2.539 degree 22; 0.009906921266 at 2.394 degree 34; 0.009990021168 at 2.317 degree 38) and the three
short enclosures (identical to `shortrows.out` after conversion of the units 1e-26: 47475, 85439; 1044445344, 1993021718; 46880704798, 252361377623) are as in REVIEW38 lines 109 and 213. 4/(11!)^2 = 1/398337730560000 = c_22.
The comparison number 0.000002005986354618 is `independent-taylor.out` ("2005986354618 units of 1e-18").
655,421; 7,765,058; 86.02 s; 2,315,356 KiB: REPORT38.

*fc-hankel.* 112328828293167337/7665840000000000000; the 3x3 determinant -N_3/D_3 with N_3 = 35109974033010991466006375790911341700328020208973301 (53 digits) and
D_3 = 13360531450162766688 followed by 39 zeros (59 digits); the form -104473221152208093292021178700083/583064097033600000000000000000000000 (33, 36 digits), -0.000179 bound; -1043621529158593589/7665840000000000000, -0.136 bound; the test polynomial y^2-19y/20+6/29: all identical to REVIEW38 lines 112 to 124 and to `independent-taylor.out`; recomputed from the nine fractions as above (the node's remark records this as the transcriber's check). Signs: 2x2 positive, 3x3 negative, form negative, Stieltjes determinant negative: as in the node.

*fc-column.* 0.009849552720 at cell 478 = 239/64 = 3.734375; 0.040693872816 at z = 4; 1/128; 11N^2; `independent-aux.out` "478 9849552720 10288642752 40693872816"; `virgin.out`: 478/128 9849552720, rows 5 and 6 equal to 10^12 (= the trivial value 1): identical. 0.009739640983206642: `independent-taylor.out`.

*fc-tags.* 0.213645017, 0.197090550 (`independent-relaxations.out`: "tagged barrier 213645017 trial plus charge 197090550"), 18 cells of length (33/8)/18 = 11/48, 55 = 18 x 3 + 1 controls, eight tags, 0.212578587, 2^-96: identical.

*fc-open.* The quoted numbers (0.021185342, 0.007272885, 0.014545770, 0.213645017, 0.212578587, 0.129062629, 2.488, 2.268, 0.009849552720, 239/64, 10^-61, 3,515,612, 13,681,815, 43,216,443, 4.629085, 4.700, 0.070915, 0.030186561, 0.024268878, 0.244507900, 0.198652972, 10^-608, 4.44, 7 min 24 s, 4,119,724 KiB, 9 min 34 s, 6,487,812 KiB, 8:25.12, 4,119,952 KiB, 13:10.55, 6,488,088 KiB, the odds 1 in 2, 1 in 10, 1 in 4, 1 in 2, 4.8) are as in REPORT38 and REVIEW38.

**(2) Repairs.** (a) Shell squares: step <2>3 of fc-curve has "at most 2^112" (REVIEW38 line 56), the remark Repair says that REPORT38 <2>3 says 2^120 and that the weaker statement is also true. Applied. (b) Cubic: fc-tags statement (b) and step <1>4 say "degree three", the remark Repair quotes REVIEW38 line 143. Applied. (c) Kernel: fc-column statement (1) carries the referee's form D + (1-D)(e^{2v}-1) + c^2 v^2/2; it equals the report's form 1 - (1-D)(2-e^{2v}) + c^2 v^2/2 identically (expand: both are 2D - 1 + (1-D)e^{2v} + c^2v^2/2). The node had no remark headed "Repair" for this (the equality was in the remark "Supplied in transcription" (i)); **added** a remark "Repair. None required by the referee ..." (severity B, omission of a remark the brief requires). No other difference between the two sources was found that is not already recorded: REVIEW38 repeats the report's constants in sections 1 to 6; the only differences are wording ("alternating series" etc.) and the added closure details of REVIEW38 line 52 to 58, all transcribed in steps <2>2 to <2>4 of fc-curve.
One sentence of REVIEW38 reads against the data: line 178, "The contiguous-row run at s=2 took 4:27.79 ... Its rebuilt data also verify the winning row 0.425155670 through seven." The contiguous-row run at s=2 is `large` (3,515,612 active), whose row at 7 is 0.425155732 (`large-rows.out`); the row 0.425155670 is labelled `closure` (the alternate closure at s=17/8, 8,341,067 active, `closure-rows.out`), as the node says in step <1>5. The node's remark Check (iv) quotes the referee; I **added** a bracketed transcriber's note there (fc-curve) and a sentence in `reviews/fc-curve.md` (Gaps). Not a change of any statement.

**(3) Supplied passages and readings.** See the table at the end.

**(4) Statuses.** All eight result nodes carry `checked`, equal to NODEMAP; `fc-open` carries `open`, equal to NODEMAP. What the referee did, in the referee's words, and where the record repeats it:

| node | REVIEW38 sentence (line) | record agrees; says what was not recomputed |
|---|---|---|
| fc-curve | line 155: "My independent postprocessor computed the positive Bernstein controls and weights by the earlier referee's de Casteljau method, then independently evaluated the mean-energy mixtures, cover inequalities, backward cross term, continuation charge and completion of squares." and "The regenerated trajectory matched wide.out byte for byte"; line 153 (scalar replay passed) | yes (Checked); Gaps names the proposal stage (selection of lists, correctors, weights; conic search) and the analytic steps read; the eighteen earlier current lines **added** (line 169) |
| fc-budget | line 34: "The six lines below were reproduced by the author's verifier and by independently computing the left and right columns separately, subtracting and then evaluating the exact factorial-weighted quadratic norms." | yes; Gaps names the eighteen earlier lines (line 45) and the read steps |
| fc-relaxation | line 72: "Replayed obstruction.py and independently evaluated the series by iterating the terminal covector and evaluating the rational polynomial by Horner's rule." | yes; Gaps: availability tests (the author's, replayed) and continuity read |
| fc-floor | line 80: "Independently using rational exponential bounds I checked that this displayed lower amplitude gives 4(193209*10^-21)^2 e^{-19^2/w^2} >= 10^-61"; line 87: "Independently with rational positive exponential series and geometric tails I get b(6,16,104)>35852/10^6 ..." | yes; Gaps: the amplitude 193209e-21 itself was replayed as submitted, not recomputed independently |
| fc-taylor | line 93: "I reproduced all nine rows of taylor38.out by exact replay of packed.py 38 and the first seven by its separate tuple-key predecessor taylor.py 34. Independently I computed the first five coefficients through degree 30 in ordinary Gaussian monomials with no Hermite multiplication." | yes; Gaps: degrees 32 to 38 only by replay of the author's code; remainder sums and short intervals replayed, mathematics read |
| fc-hankel | no sentence of section 4 says "I computed"; line 166 lists `independent_taylor.py` as "(monomial coefficients and Hankel determinants)", whose output prints the three fractions | yes (Checked); line 166 **added** to the record. I recomputed all four numbers from the nine fractions: equal |
| fc-column | line 139: "virgin.py replayed exactly. The independent computation replaces decimal exponentials by rational Taylor intervals and accumulates the lag discounts from the constant-one kernel on the full square." | yes; Gaps: kernel estimates read |
| fc-tags | line 164: "I reran the tagged verifier and independently checked the cubic witness using rational tridiagonal elimination, exact trial sector masses, and the same completed-square estimate." | yes; not recomputed: the frozen barrier input, the operator argument (read) |

fc-tags keeps the two apart: the statement headings read "(a) Tags and the charged comparison (accepted)" and "(b) The eight-tag witness (checked)", and the provenance says "part (a) accepted; part (b) checked" (REVIEW38 line 216, "Accepted tagged operator comparison and checked cubic witness"). The head status `checked` is NODEMAP's. fc-open has no proof environment (it has statement and remarks only), labels the odds "the author's assessment (subjective, not a certificate; not examined by the referee)", has provenance "section 6 of the report ... is not commented on by the referee" and its record says "Not refereed". Present, correct.

**(5) Scope.** fc-relaxation: the statement opens "This statement is about a relaxation of the escape problem, not about the model" and says that it asserts no lower bound for the Gaussian escape or for the coordinate tail of the wave. fc-hankel: "This statement is about two integral representations of a normalised function of s = z^2, not about the model", and that it says nothing about other kernels, signed measures, transformations or auxiliary positive functions. fc-taylor (c) carries the three intervals 0 <= z <= 2.539, 2.394, 2.317, (b) carries 2.488 and 2.268. fc-curve: "All intervals are closed", "for every real t with J|t| <= T", "Reality of the fibre Hamiltonians gives equal probabilities at t and -t" (setting), and (b) "The horizon of width 0.01 certified by ft-enclosure was 4.629085 (width 0.009999983); here it is 4.700, an increase of 0.070915". fc-floor: "All statements hold for both signs of t". All present.

**(6) Rule 10.** Script comparing the set of `\nref` inside the `statement` and `proof` environments with the fourth argument of `\nodehead`:

| node | head = body? | action |
|---|---|---|
| fc-curve | equal (ft-certificate, ft-enclosure, fc-budget, z-finite-time, k-moment) | none |
| fc-budget | **ft-enclosure was in the head only** (cited in the remark Check) | **corrected**: statement (d) now says "the eighteen checked lines of \nref{ft-certificate} (e) and \nref{ft-enclosure}", the referee's wording (REVIEW38 line 45) |
| fc-relaxation | equal (fc-budget, ft-certificate, ft-enclosure); fc-tags only in a remark | none |
| fc-floor | **ft-certificate was in the head only** (the proof said "bounded-hopping (Dyson) expansion" without citing) | **corrected**: step <1>1 now cites \nref{ft-certificate} (a) as the source of the infinite-space representation (REVIEW38 statement for the record 4: "with ft-certificate (a) supplying the infinite-space representation") |
| fc-taylor | equal (ft-certificate, fc-floor); z-finite-time only in a remark | none |
| fc-hankel, fc-column, fc-tags | equal | none |
| fc-open | equal (nine ids incl. z-table) | none |

`dagrows/fc.md` has the same list as the head for all nine nodes (compared by script), and the one-line statements agree with the nodes. The corrections do not change the head or the rows. The cited parts exist: ft-certificate (a) to (e), display (7) (d), (8) (e), (10) in step <2>1 of step <1>15, the domain argument of that step (line 108); ft-enclosure (the published list of 2,115,612 orbits, stop 15/8, 4.629085/0.009999983, 0.030186561, 0.244507900); k-moment (a) step <2>2 (the divided difference, step <1>2); z-finite-time (b) (the table entry z* = 3: .00002956604256144; step <1>4 for the sinc majorant 1/(1+x^2/3)); z-retention (f) and z-table (.999944565749); ft-positivity appears only as `\texttt` in remarks (fc-taylor, fc-hankel, fc-column), z-finite-time (a) in fc-column as `\texttt` comparison. Edges among fc nodes and the step that uses each: fc-curve -> fc-budget (step <1>1, the budget f_216 in the continuation; REVIEW38 line 169 "All four scalar calculations use the same verified current budget"); fc-relaxation -> fc-budget (R4, steps <1>2, <2>3; REVIEW38 statement 3 "the verified budget in entry 2"); fc-tags -> fc-budget (step <1>2, k_0 of (1); REVIEW38 statement 8 "the current budget of entry 2"); fc-floor -> fc-curve (statement (a) and last step: the upper endpoint 0.198652972; REVIEW38 statement 4 "The first upper endpoint is entry 1"); fc-taylor -> fc-floor (step <1>3: "the same Gaussian characteristic-function calculation as in step <1>1 of fc-floor, now for a difference"; **named in REPORT38 <1>3 ("step 1 of 3.4"), not in REVIEW38**); fc-hankel -> fc-taylor (steps <1>1 to <1>3; REVIEW38 statement 6 "The proof uses the exact Taylor coefficients of entry 5"); fc-open -> all. No cycle (the order fc-budget, fc-curve, fc-relaxation, fc-tags, fc-floor, fc-taylor, fc-hankel, fc-column, fc-open is a topological order). fc-column depends on no fc node.

**(7) Rule 1.** z = J|t| and w = sigma/J are defined before use in every node (units line, and in the setting of each statement; fc-hankel and fc-open by "As in fc-taylor" / "as in fc-curve" in the units line, with s = z^2 defined there; fc-column defines w in the setting). The dictionary uses z for complex energies in other groups; the rename table gives the decision and every node says "not an energy". No node uses z and a complex energy together. Clashes with reserved symbols found (reserved list, `dictionary-body.tex` line 275 ff.), none changed (the dictionary's own rule: the nodes are transcriptions; to the owner):

| node | symbol | local meaning | reserved meaning | note |
|---|---|---|---|---|
| fc-curve | T | horizon J\|t\| <= T | window | declared in the units line ("not the window of the dictionary") |
| fc-hankel | H = (m_{i+j}) (statement (c), steps <1>2, remark) | Hankel matrix | Hamiltonian H | the report's own letter; the node has no Hamiltonian in this statement; recommend $\mathsf Y$ |
| fc-tags | Pi_{c,j} (statement (a), step <1>3) | projection onto tag c, particle in shell j | plateau Pi_{xo}, Pi_I | recommend $\mathsf Z_{c,j}$ or $\mathsf Y_{c,j}$ |
| fc-taylor | \ell(u), \ell'(v), \ell_u (steps <1>3, <1>4) | normalised dwell profiles | ell = log(sigma/J); the dictionary writes the dwell as l_x ("REPORT writes ell_x") | fc-floor writes l_x; recommend l |
| fc-taylor | \mathrm J_{11}(2z)^2 + J_{12}(2z)^2 (step <2>1) | Bessel function of the first kind | J coupling | roman; as `z-finite-time` (d) |
| fc-curve, fc-budget, fc-relaxation, fc-tags | \mathsf f_{216} | budget | f_d (plateau fraction) | letter f with a number index; as `ft-certificate` (e) \mathsf f; the rename table records it |
| fc-column | \mathsf k_j(v) | kernel | k_d | rename table records it |
| fc-floor | d_* = 11 | target distance | d = R + 1 = 11 | same value; consistent |
| fc-column, fc-floor | v (lag; time), y | time variables | v_x (potential) | fc-column says "the lag v >= 0 is not the disorder"; fc-floor uses y |
| fc-relaxation | \mathcal M(r), \mathfrak M_2 | moments | M | different glyphs, as in `ft` |
| fc-relaxation, fc-hankel | mu | shell masses; measure | (not reserved; rho is) | declared in the rename table |

## Per node

| node | verdict |
|---|---|
| fc-curve | corrected (note in remark Check (iv); no change of mathematics) |
| fc-budget | corrected (dependency made explicit in statement (d)) |
| fc-relaxation | faithful |
| fc-floor | corrected (citation of ft-certificate (a) in step <1>1) |
| fc-taylor | faithful (record: source misprint noted) |
| fc-hankel | faithful (record: line 166 added) |
| fc-column | corrected (remark Repair added) |
| fc-tags | faithful |
| fc-open | faithful |

Corrections made.

| file | place | before | after | source | severity | action |
|---|---|---|---|---|---|---|
| nodes/fc-budget.tex | statement (d), first sentence | "and the eighteen of \nref{ft-certificate} (e), each the pair of upper bounds ..." | "and the eighteen checked lines of \nref{ft-certificate} (e) and \nref{ft-enclosure}, each the pair ..." | REVIEW38 line 45 "Adjoin the eighteen checked lines of `ft-certificate` (e) and `ft-enclosure`" | C | corrected |
| nodes/fc-floor.tex | proof, step <1>1, after "can be exchanged" | no citation | "; the infinite-space representation is that of \nref{ft-certificate} (a) (REVIEW38, statement for the record 4)" | REVIEW38 line 212 "with `ft-certificate` (a) supplying the infinite-space representation" | C | corrected |
| nodes/fc-column.tex | before the remark "Supplied in transcription" | no remark "Repair" | remark "Repair. None required by the referee ... the statement (1) carries the referee's form; the two are equal" | REVIEW38 line 137 vs REPORT38 <1>2 | B | corrected |
| nodes/fc-curve.tex | remark Check (iv), after "through seven" | referee's sentence only | bracketed transcriber's note: label `closure` (8,341,067 active) for the row at 7; contiguous-row run gives 0.425155732 | `rebuilt-table.out`, `closure-rows.out`, `large-rows.out`, REVIEW38 line 178 | C | corrected |
| reviews/fc-curve.md | Gaps | | the eighteen earlier lines; the sentence at line 178 and the data | REVIEW38 lines 169, 178 | C | corrected |
| reviews/fc-hankel.md | Checked | | line 166 names `independent_taylor.py` for the Hankel determinants | REVIEW38 line 166 | C | corrected |
| reviews/fc-taylor.md | Checked | | misprint of REVIEW38 line 101 (degree-30 denominator, 46 instead of 49 digits) | `taylor38.out` line 5, `independent-taylor.out` | C | corrected |

After the corrections: `nodes/test.sh fc` prints COMPILED (38 pages, no missing character, no overfull box wider than 5 pt; the count "5" of the first check is the five LaTeX font-shape warnings for bold of the document fonts, not an undefined reference); `tools/dag.py assemble` writes 433 rows and `tools/dag.py check` passes with 0 errors.

## Table of supplied passages and readings (point 3)

"Source" gives the place where the conclusion is printed. R = routine expansion of a printed step; N = new mathematics (none found); D = read from a script or output file.

| node, step | passage | conclusion printed in a source? | class |
|---|---|---|---|
| fc-budget, <1>4 <2>1 | the line (3) bounds the mean of M_2 over the set of times because the slope A a is nonnegative and (2) holds pointwise | REVIEW38 line 50 "Average one fixed line at a time and take their minimum F(m) after averaging" | R |
| fc-budget, <1>4 <2>2 | pausing: the actual moment at model time v is M_2(z_0), at most the line at z_0^2, at most the line at v^2 | REVIEW38 line 50 "Each slope is nonnegative, so with an evolution stopped at a target z, the same line at the hypothetical unpaused time still bounds the actual moment" | R |
| fc-budget, <1>2 <2>3 | the condition A^{-1} <= 4(1-4/B) restated as 1/(4A) + 4/B <= 1 | REPORT38 <2>1 prints the first form, REVIEW38 line 32 "checked at u = 4" the second | R |
| fc-budget, <1>1 <2>3 | the pair (1,12) is display (10) of ft-certificate (e), from the sinc majorant of z-finite-time (b) step <1>4 | REVIEW38 line 32 "The old pair (1,12) is precisely ft-certificate (e)"; the attribution of the majorant is the node's cross-reference (ft-certificate line 108) | R |
| fc-budget, <1>1 <2>2 | weighted Cauchy-Schwarz with weights A z^2, B, the scalar factor | REVIEW38 lines 28 to 31 (the referee's own) | printed |
| fc-budget, Reading | "mean squared J-time m" and the paused case read as in ft-certificate (e) | REVIEW38 line 210 prints "any time cell with hypothetical mean squared J-time m, including evolution paused at any earlier target" | R (flagged) |
| fc-curve, <1>5 | U(T) = max(early bound, doubled bound (5) of the trajectory with the least row), rounded up; the table of winners (`wide` except 7 `closure` and 9 `base`) | REPORT38 <1>4 "Taking the maximum and then a decimal ceiling proves Table 1"; REVIEW38 line 178 for the base trajectory at nine; labels from `table.out` | R, D |
| fc-curve, <1>3 | "(this is ft-certificate (8) with f replaced by f_216)" | REPORT38 <1>3 (K_0 formula with F) | R |
| fc-curve, <1>1 | "replaces the budget f of ft-certificate (e) in the continuation below" | REVIEW38 line 62 "This is ft-certificate (e) with the verified affine budget above" | R |
| fc-curve, end of proof | "the lower bound 0 is trivial" | P_10 is a probability; statements 1 and Table 1 print "0 <= P_10" | R |
| fc-curve, Scope remark | (ii) no claim that 4.700 is the largest horizon of width 0.01; (iii) O1 recorded in fc-open; (iv) guards | outside the statement | remark |
| fc-curve, Check (iv) note | label of the row at 7 | `table.out`, `closure-rows.out` | D |
| fc-relaxation, statement (R1) to (R4) | formal definition of a relaxed continuation, for any start masses | REVIEW38 line 66 (constraints, caps, pausing); (R1) "impose the true masses at the stop"; the definition for an arbitrary start vector is the node's formal frame, and (a), (b) use only the true masses | R |
| fc-relaxation, <1>1 | the availability tests give amplitudes at least .15, .11, .060, .025, .007 (shells 2 to 6) and the 8-vector | REPORT38 3.2 <1>1, <1>4; REVIEW38 line 68 | printed |
| fc-relaxation, <1>5, Scope (iv) | the model clock runs from 17/8 to 19/8 while physical time runs from 17/8 to 15/8 | REVIEW38 line 70 "actual time is bounded by model time throughout"; REPORT38 "At model time 19/8 this trajectory has exactly the masses at physical time 15/8" | R |
| fc-relaxation, statement (c) | "no bound that follows from (R1) to (R4) alone can be below ..." | REVIEW38 line 72 "These floors bound from below the optimal ceiling in this constraint class" | R |
| fc-floor, <1>1 | the four sites (+-d_*, 0), (0, +-d_*) are disjoint, outside B_10, related by symmetry, so P_10 >= 4 x | REPORT38 <1>5 "four disjoint symmetry-related sites"; REVIEW38 line 80 "four disjoint sites by reflection and coordinate interchange" | R |
| fc-floor, <1>6 <2>2 end | the factor 4 e^{-phi^2/w^2} phi^{-22} (phi^{-d_*} squared) | REPORT38 <1>6 prints the formula | R |
| fc-floor, <1>7 | 4/1600 = 1/400 | REPORT38 prints 1/400 | R |
| fc-floor, <1>1 (added) | citation of ft-certificate (a) | REVIEW38 line 212 | printed |
| fc-taylor, <1>6 | the short intervals are obtained by bounding the signed polynomial monomials individually and paying the remainder at the upper time, with the degree-34 polynomial | REPORT38 section 4 first bullet and "shortrows.out uses the degree-34 polynomial"; the monotone bracketing is not spelled out in either source (the node says so) | R (statement (d) itself is printed in REVIEW38 line 213) |
| fc-taylor, <1>2 <2>1, last sentence | "The pruning is safe: it discards only keys that cannot contribute" | heading "Safe pruning" of REPORT38 <1>2 | R |
| fc-taylor, <1>3 | "proves that P_10 is the restriction of an entire function"; statement (a) "converging absolutely for every complex z" | REVIEW38 line 105: the majorant "proves compact convergence of the complex continuation and identifies these finite coefficients with the Taylor coefficients of escape"; REPORT38 <1>3 "Absolute convergence on any compact complex-time disk" | R (not printed word for word; the statement of (a) is not under a "Not refereed" remark) |
| fc-taylor, <2>1 | "(Bessel functions)", J_11(2z)^2 + J_12(2z)^2 | REPORT38 <1>2 | printed |
| fc-taylor, remark Check, end | "transcriber's check: c_22 = 4/(11!)^2 from the fractions" | REVIEW38 line 103 prints it; I verified c_22 and c_24/c_22 | D |
| fc-hankel, <1>1 | "(-1)^i f^{(i)}(s) -> (-1)^i i! beta_i = m_i because f is analytic at 0 (P_10 entire, c_n = 0 for n < 22)" | REVIEW38 lines 111, REPORT38 <1>6 print m_i = (-1)^i i! d_i; the analyticity is the node's | R |
| fc-hankel, <1>3 | the 2x2 matrix (n_{i+j}) is positive semidefinite (integrate (p_0 + p_1 y)^2), so n_0 n_2 - n_1^2 >= 0, contradicted by -N_S/D_S | REVIEW38 lines 121 to 124 print the moments and the determinant; the positivity sentence is implicit | R |
| fc-hankel, Scope (ii) | conventional Stieltjes form covered | REVIEW38 line 125 (kept outside the statement) | printed, remark |
| fc-column, setting | definitions of phi_j, n_j (j <= 10), n_11 (half-plane part of the full-lattice wave), c_b = 1 for j <= 10, sqrt 2 for j = 11 | REPORT38 <1>1, <1>2, REVIEW38 lines 129, 133, 135 ("c = 1 at a one-sided boundary and c = sqrt 2 in the full plane"); the node's Reading remark flags the assignment to the single steps | Reading (D: `virgin.py`) |
| fc-column, <1>1 | the four half-planes cover the square exterior, P_10 <= 4 n_11^2; the pairing displayed | REPORT38 <1>3 "Four times the final squared bound covers the square exterior"; REVIEW38 line 139 | R (remark Supplied (ii)) |
| fc-column, <1>3 | lags (lower max(0, |k-l|-1)/128, upper (|k-l|+1)/128), kernel set to one when twice the upper lag is >= 1 | `virgin.py`; REPORT38 <1>3 prints "lower lag in 1-D and upper lag in 2 - e^{2v} and in v^2/2" | D (remark Supplied (iv)) |
| fc-column, <2>3 | unitarity of the clean vertical propagation passes from the difference bound to the norm bound k_j | implicit in both sources (remark Supplied (iii)) | R |
| fc-column, Repair (added) | kernel in the referee's form | REVIEW38 line 137 | printed |
| fc-tags, statement (a) | explicit conditions (M), (P), common terminal values g(0) = 1_{j=11} - beta j^2, the formula (1) for the offset and the bound sum_{c,j} G_{c,j} ||Pi_{c,j} psi(s)||^2 + k_0; "arbitrary caps, tagged sets and finite time meshes" | REVIEW38 lines 143 to 147 (matching condition, tridiagonal comparison in each tag, common shift, "common penalty and rates, the charge is the same clipped moment budget", "applies to other finite caps and time meshes"), REPORT38 3.3 (marked column shells); the node's Reading remark flags it | Reading, R |
| fc-tags, <1>1 | "(the raising or lowering of the multiplication by a Gaussian variable at the particle site)" | REPORT38 3.3 <1>1 "A Hermite edge changes only the tag at the particle shell" | R |
| fc-tags, (b), <1>4 | the witness is on the published list of 2,115,612 active orbits at s = 15/8 | REPORT38 section 5 "On the old prefix", the first row of its table (0.212578587, s = 1.875), REVIEW38 lines 147 and 153; not stated in one place and not flagged as a reading | D, R |
| fc-tags, <1>4 | "(the bound 0.00002956604256144 through z = 3 of that node)" for z < 15/8 | REVIEW38 line 147 "use the earlier prefix bound of z-finite-time (b)"; the number is from fc-curve step <1>5 | R |
| fc-open, statement | the list (N)(i) to (viii) in the node's words | REPORT38 sections 1, 4, 5, 6, REVIEW38 lines 218 to 220 | R (remark Reading (iii)) |
| fc-open, O1 to O3 | reading as the three items of ft-open | REPORT38 prints "O1, O2 and O3 remain open" without definition; REVIEW38's last sentence "the general width-0.01 problems at six, at sixteen, and globally in ft-open" | Reading (flagged) |

*The reading c_b = 1 for columns j <= 10 and sqrt 2 for j = 11.* `theory/large_t/scratch38/virgin.py` has `for j in range(1,12): ker=[kernel(i,2 if j==11 else 1) for i in range(N)]` and in `kernel(k,c2)` the term `c2*hi**2/2`, i.e. c_b^2 = 2 for j = 11 and 1 otherwise, and `new` for j = 11 is multiplied by four afterwards (`rows=[min(Q(1),4*Q(r,A)**2) ...]`). The node's statement depends on it in the sense that (b) is the output of that script: with the other assignment the numbers 0.009849552720 and 0.040693872816 would be different. The assignment agrees with both sources (REPORT38 <1>2 "c = 1 for the last column of a half-plane and c = sqrt 2 for a two-sided interface"; <1>1 "the return at column 11 of the full lattice"; REVIEW38 "c = 1 at a one-sided boundary and c = sqrt 2 in the full plane"). What the node adds is only the pairing j <= 10 with "last column of a half-plane" and j = 11 with "full plane", which is what the scripts compute; I checked that the kernel of the script is a valid directed (upper) bound of the node's k_j on each cell pair (D at the lower lag, upper bound; e^{2v} at the upper lag, upper bound; cap at one when twice the upper lag is at least one or when the factor 2 - E is not positive). Recommend: leave as a Reading.

## Unresolved

1. **fc-taylor -> fc-floor.** The only use is "the same Gaussian characteristic-function calculation as in step 1 of 3.4, now for a difference" (REPORT38 <1>3); REVIEW38 does not name it. Keep (without it the proof of the Gaussian factor (2) is not self-contained) or move to a remark and make the step cite `ft-certificate` (a) only. Recommendation: keep; it cannot create a cycle.
2. **Notation clashes** of the table in point 7: H (fc-hankel), Pi (fc-tags), \ell (fc-taylor). Recommended renames: Y for the Hankel matrix, Z (or Y) for the tag projections, l for the dwell profiles. Not changed (they cross several steps of nodes whose letters the ledger and the paper quote). The dictionary's "Known departures" paragraph could list them instead.
3. **fc-tags head status.** The node carries `checked` (NODEMAP), while its part (a) is `accepted` in REVIEW38 (no exact reproduction of an identity or constant); the statement and provenance say so; the paper's margin will show `checked` for the node as a whole.
4. **REVIEW38 line 178** (ambiguous "Its rebuilt data") and **line 101** (three zeros missing in the degree-30 denominator): source slips, recorded in the node (fc-curve) and in the review records; no change of any statement.
5. **fc-tags (b), the prefix identification** (published 2,115,612-orbit list, s = 15/8) is read from "On the old prefix" and from the first row of the table of four runs; neither the node nor REVIEW38 states it in one sentence. The statement of (b) says it; add to the Reading remark if the owner wishes.
6. The eight rows of the checker's table that are not in the node (4.66, 4.68, 5.54, 5.58, 9.5, 10.4, 10.5, 10.6) are in the referee's output files only; the node mentions their existence. Nothing in any statement depends on them.

## Counts

Displays and statements compared: about 120 (fc-curve: 5 displays, the 18-row table, the four-row charge table, the four-run table; fc-budget: 3 displays, the six-line table, the 8 pairs; fc-relaxation: 2 displays and 12 constants; fc-floor: 7 displays; fc-taylor: 3 displays, 9 fractions (18 integers), 6 error values, 3 uniform endpoints, 3 short intervals; fc-hankel: 2 displays, 5 exact fractions; fc-column: 2 displays, 3 numbers; fc-tags: 2 displays; fc-open: 12 quoted numbers). Corrections: severity A 0; severity B 1 (fc-column, remark "Repair"); severity C 6 (two dependency citations, one note in fc-curve, three review records). Left for the owner: 6 (above).

## Owner's decisions (2026-12-05)

1. **fc-taylor → fc-floor.** Kept: the proof uses the Gaussian calculation of that node (REPORT38 names it).
2. **Notation.** The letters are not changed; the dictionary's "Known departures" now lists H (fc-hankel),
   Π_{c,j} (fc-tags) and ℓ (fc-taylor).
3. **fc-tags, status.** `checked` stands for the node (accepted, with the constant of (b) reproduced exactly);
   the statement marks (a) accepted and (b) checked, and the review record says the same.
4. **The source slips** (REVIEW38 lines 101 and 178) are recorded and change nothing.
5. **fc-tags (b), the prefix.** The Reading remark of the node now says where the identification of the prefix
   is read from.
6. **The eight unprinted rows** stay in the referee's files.

The table of supplied passages has no entry of class N (new mathematics); the entries of class D are numbers
read from the referee's or the author's output files, which REVIEW38 reproduced. No supplemental referee pass
is commissioned for this prefix.
