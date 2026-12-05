# Audit of prefix sp (REPORT45, REVIEW45)

Method: the twelve nodes `nodes/sp-*.tex`, the twelve review records `reviews/sp-*.md`, `consolidation/rename/sp.md`,
`consolidation/dagrows/sp.md` and the `sp-` rows of `NODEMAP.md` (lines 397 to 408) were compared with REPORT45 and
REVIEW45 (both read in full; line numbers are those of the files as printed by `cat -n`) under `AUDIT_BRIEF.md`,
`NODE_BRIEF.md` and `NODE_BRIEF3.md`. The final wording of an accepted statement is the referee's "Statements eligible
for acceptance" 1 to 10 (REVIEW45 lines 221 to 239), and the referee's written-out steps are part of the source. Every
formula, constant, inequality direction, range and hypothesis of the statements was compared with both sources; the
decimal numbers of the tables of sp-numerics and the quoted sentences of the remarks were compared with REPORT45 section
4; the dependency sets were computed by script (ids cited by `\nref` inside `statement` and `proof` against the fourth
argument of `\nodehead`; `tools/dag.py check` compares only the head with `dag.md`, so it does not see a mismatch between
head and body). The scratch files cited by the sources were opened: `theory/large_t/scratch45/{profile.py,profile.txt,
frame.py,frame.txt}`, `theory/large_t/review45_scratch/{root_witness.py,root_witness.json,root_witness.log}`;
the imported nodes `ch-plateau`, `ft-enclosure`, `z-finite-time`, `f-cut` and the dictionary were opened where the nodes
cite them. The numbers 0.01728410..., 29.0920327..., 0.00051440157553 were recomputed (Decimal, 40 digits): they agree.

## The points of the request

### 1. Statements against the sources, and the referee's repairs

Each node statement is the referee's accepted statement (REVIEW45 section 9) with its steps; all constants agree:
sp-escape 2 e^{-2d theta}, 4 e^{-2d arsinh(eta/(4J))}, 0.01728410 / 0.01728412, 0.017285, 0.0086425 < 0.008643;
sp-words (2), (3), C_n, E s(Z) = sqrt(n(n+1)/(2 pi)), n sqrt(n(n+1)/(2 pi))/(sigma t), nullity n + n' - k + 1,
eigenvalues 4 sin^2(m pi/(2n+2)), determinant n+1, one-hop erf formula, C_2 = pi (J^2 t/sigma)^2/sqrt3, ratio 2/sqrt3;
sp-stationary (4) (5) (6), 2 Im z, 2 Im z', multiplicity 2N, 3(N-1), 1848, (1848,1848), 417, 63, 43;
sp-cubic (7) (8), 10^{10}, 10^{-7}, 6, 0.49, 2.74, 2.5, 1/2, (18 rho + 3 rho^2)/2 = 0.0000090000015, 5 10^{-8}, 5.1 10^{-8},
4/7.75, 7.75, 2.75, 0.921771 < ... < 0.921773, 3(4/7.75)^{|x|_1}, 1849; sp-gaussian 0.00283788560720, 0.00283788766836,
0.00232348403167, 0.00051440, the three upper endpoints and the fourteen horizons (checked against `ft-enclosure` (a),
which has the same fourteen), 2.28e-15, 6.92711118e-9, 0.00002956604256144, 70-term exponential, degree 640, 8^k, 9^k,
20 (180)^{641}/641!, e^{-20}; sp-expansion (10), 12 sqrt m (sigma/eta)^4, 2 sqrt m (sigma/eta)^2, sqrt2, sqrt6, sqrt12, 252,
25200^{1/4} = 12.599407869..., 29.09203277..., 5.331481, 533.1481, 53314.81; sp-frame (11), (12), e^{-1} 7/(6 6!) < 10^{-3},
delta + (sqrt(1 + (sigma T)^2) - 1)/(2D); sp-rare (9), (b - JA) w - w^3 = 0, (1 - 4J/b)^2, I_b <= b^2, the two explicit tails;
sp-annealed (13), (14), log 4, 2 arsinh(eta/(4J)); sp-gap (15), sqrt2 pi, m/delta^2 + 2|c|/delta, (N-1) m^{3/4} M/(2 sigma);
sp-numerics every table entry; sp-open the three quotations of REPORT45 section 6.

The referee's repairs, node by node:

* Item 3 (REVIEW45 lines 48 to 65), repair: the node states uniqueness on the original conjugate-boson contour only
  (statement (b), (d)), the odd equations (c), the deformation (d) and the separate fixed-time classification (e), (f).
  The report's "unique physical stationary point" (REPORT45 line 76) is not in the node statement. Applied.
* Item 4 (lines 67 to 92), repair: the node carries the referee's corrected root statement (four gamma values, ball of
  radius 10^{-6}, decay, positivity, enclosure), his integer witnesses with |c_o| < 2.74 in place of the report's
  ||c||_inf < 3 (remark Repair says so), the exact mode statement, and "NOT PROVED" for the one-loop prediction.
  The report's "about 0.92177" and "FORMAL for its application to escape" are not in the statement. Applied.
* Item 9 (lines 141 to 159), repair: statement (a) is the comparison of annealed masses; r-variational is cited in a
  remark only (attribution); the chain base is in a remark. Applied.
* No repair is listed for items 1, 2, 5, 6, 7, 8, 10; the referee's own sharper figures are in the nodes where he gives
  them (sp-gaussian: the enclosure of the clean value and 0.00051440, in place of the report's coarser 0.00283788 /
  0.00283790 and 0.00051439; sp-words: the pair weight and deficit are the report's with the referee's
  "for every sigma t > 0"; sp-gap: the hypothesis is conditional, "Precisely conditional").

### 2. Supplied passages (not in REPORT45 or REVIEW45)

"Printed" says whether the conclusion of the passage is printed in a source. "Kind": R = routine expansion (a
substitution, a one-line computation or a restatement of a printed step), N = new mathematics.

| node, place | the supplied passage | conclusion printed in a source? | kind |
|---|---|---|---|
| sp-gaussian, step <1>1 (the node's own step; named by the transcriber) | "The one-coordinate retention in {\|x_i\| <= 10} is B_0(2t)^2 + 2 sum_{j=1}^{10} B_j(2t)^2, and the square retention is its square." | yes: the report's escape formula (REPORT45 section 4.1 display) is 1 - [J_0(2t)^2 + 2 sum_{j=1}^{10} J_j(2t)^2]^2 and the referee prints the same (REVIEW45 line 96, "the instantaneous square escape is ..."). The passage only names the factor that is squared: it follows from the printed one-dimensional amplitude i^j J_j(2t) and the printed separation in the two coordinates, since the population in {\|j\| <= 10} is sum_{\|j\|<=10} B_j^2 with B_{-j}^2 = B_j^2 | R |
| sp-gaussian, step <1>3, <2>1 | "by summation by parts for increasing U_i" the step majorant gives A <= U_1 + sum (U_{i+1} - U_i) e^{-T_i}; the labelling T_1..T_17, U_18 = 1 | the sum is printed by the referee (REVIEW45 lines 105 to 107); the labelling is his ("U_18 = 1") | R |
| sp-gaussian, step <1>3, <2>2 | "Evaluated in exact rational arithmetic this is < 0.00232348403167" | printed (REVIEW45 line 107) | R |
| sp-gaussian, step <1>4 | the subtraction 0.00283788560720 - 0.00232348403167 = 0.00051440157553 | the inequality > 0.00051440 is printed (REVIEW45 line 109); the 13-digit difference is recomputed in this audit and agrees | R |
| sp-gaussian, statement, list of the fourteen horizons | 4.25, 4.44, 4.5, 4.6, 4.629085, 4.75, 4.85, 5, 5.5, 6, 6.5, 7, 8, 9 | not in REPORT45 / REVIEW45 ("fourteen upper endpoints of ft-enclosure (a) at u = 4.25, ..., 9"); the list is the table of `ft-enclosure` (a), checked | R (a reference to an accepted node) |
| sp-gaussian, remark Check, "the script uses e^{-20} <= ..." | attribution of the tail bound to "the script" under the report's step | the bound is printed as the referee's recomputation (REVIEW45 line 98); the report says only "at most e^{-20}" | R (attribution, C) |
| sp-stationary, statement (d) and step <1>4 <2>2 (named by the transcriber): "If c != 0 is a holomorphic critical point of the even action ..." | the deformation through c, for every nonzero holomorphic critical point c | The referee prints the argument for "any of the nonzero holomorphic critical points in section 4 below" (REVIEW45 line 61). The argument as printed uses only (i) c != 0, (ii) a smooth path from a point of the contour to c avoiding the origin, (iii) a compactly supported time-dependent vector field, (iv) that a critical point of the ambient action is stationary on the deformed tangent; none uses properties of the section 4 points. The ambient space has real dimension 8N >= 8, so the complement of the origin is path connected. The generalisation from "the points of section 4" to "any nonzero critical point" is therefore a restatement of the same argument with the hypothesis it actually uses, flagged in remark Reading (iii). Strictly it is wider than what the referee wrote | R (scope of a printed argument), with the caveat below |
| sp-stationary, step <1>2 <2>2, pf | "With p~ = conj p, q~ = conj q one has Re S_body = Im z ||p||^2 + Im z' ||q||^2 + (sigma^2/2) sum (|p_x|^2 - |q_x|^2)^2, and the derivative of each term under (p,q) -> lambda (p,q) at lambda = 1 is the corresponding term of (2)" | the derivative (2) is printed (REPORT45 line 93; REVIEW45 lines 52 to 56); the expression of Re S_body is its integral | R |
| sp-stationary, step <1>1 | the order of the sentences (the report's "Fubini holds coefficientwise ..." is merged with the referee's) | all sentences are printed in one of the two | R |
| sp-stationary, statement (f) paragraph and step <1>6 | "(after the two phase quotients)" | printed in REPORT45 summary 3 ("after phase quotients") | R |
| sp-stationary, statement (a): "its normalized energy integral is at most one" | "bounds its normalized energy integral by one" | printed in REPORT45 line 84; the referee mentions the Plancherel step but not the bound | R; left, see Unresolved 4 |
| sp-cubic, step <1>1 | "D_x = p~_x p_x = -i w_x^2/sigma^2, V_eff = -i sigma^2 D = -w^2" | V_eff = -w^2 is printed (REPORT45 line 112, REVIEW45 line 69); the intermediate D_x is one multiplication (e^{-i pi/4})^2 = -i | R |
| sp-cubic, step <1>3 <2>1, pf | "by step <1>2 the diagonal entries have modulus above 6 and the hopping row sum is at most 4, so ||Lv|| >= 2||v||" | conclusion printed (REPORT45 line 124; REVIEW45 line 80: "||L^{-1}||_inf <= 1/2"); the expansion 6 - 4 = 2 is the maximal-coordinate argument | R |
| sp-cubic, step <1>3 <2>2, pf | the reduction of the Lipschitz constant 6||c|| rho + 3 rho^2 <= 18 rho + 3 rho^2 since ||c|| < 3 | printed (REVIEW45 line 80: "6||c||_inf rho + 3 rho^2" and the value q = (18 rho + 3 rho^2)/2) | R |
| sp-cubic, step <1>4 <2>2 | "margin 8 - 0.25 - 4 = 3.75 > 0" | printed as "margin 8 - 0.25 - 4" (REPORT45 line 131) and "7.75 - 4 > 0" (REVIEW45 line 82) | R |
| sp-cubic, step <1>5 | "hence z-bar (of real part -8) is not an eigenvalue and the advanced block is invertible" | printed: "At gamma > 0 it has zero nullity" (REPORT45 line 133) and "the advanced block is invertible at gamma > 0" (REVIEW45 line 84); the node adds the one-line deduction that z-bar has real part -8 <= -7 and z-bar != z | R |
| sp-cubic, step <1>1 | "The launch as centre and Re z = -8 were chosen to study a state separated from the clean band" | printed (REPORT45 line 117) | R (quotation) |
| sp-cubic, statement (f), "bottom -4J of the clean band" | the clean spectrum of -JA is [-4J, 4J] | the referee prints "4J below the bottom of the clean band" (line 86) | R |
| sp-cubic, step <1>2 and remark Reading (iii) (new in this audit) | k = -200 gamma in {0, -100, -10, -1} | not in REPORT45 / REVIEW45; it is read from `review45_scratch/root_witness.json` (keys 0, -100, -10, -1) and from `scratch45/profile.py` (`for k in (0,-100,-10,-1)`, `b = 8 + 1j*k/200`) | R (reading of a cited file) |
| sp-words, statement (a): "p_t(x) is the sum of the pair integrals over all ordered pairs of words with common landing" | the representation of the averaged population | the report says only that (2) is the pair integral from the interaction expansion and "thus (2) also defines the infinite-lattice population" (REPORT45 line 58), the referee that the Duhamel expansion "gives" the simplex volumes and phases (line 34). The sum over ordered pairs of words is the content of "population = sum over ket and bra histories"; it is implicit in both | R |
| sp-words, step <1>2 <2>1 pf | "Zero is attainable at the common launch, by assigning both totals t to the launch site" | printed ("zero is attainable at the common launch", REPORT45 line 60; REVIEW45 line 36: "assigning both totals to the common launch") | R |
| sp-words, step <1>3 <2>3 pf | "the substitution u = Z/(sigma t) in the Gaussian weight" | the result (3) is printed; the substitution is how (3) arises from (2) and the metric I + 11^T, both printed | R |
| sp-words, step <1>3 <2>2 pf | "Direct from the exponent of (1) restricted to the zero-sum hyperplane" | the matrix I + 11^T and its determinant k are printed; the pf only names the source of the matrix | R |
| sp-words, remark Not refereed (i) | "the ratio of C_n to pi^{n/2}(J^2 t/sigma)^n/n!" as the meaning of 2^{n/2}/sqrt(n+1) | the factor 2^{n/2}/sqrt(n+1) is printed (REPORT45 line 70) without saying relative to what; the identification with the ratio to the time-ordered product of independent one-hop rates is consistent with the n = 2 value 2/sqrt3 printed by the referee (line 44) and is checked here: (2 pi)^{n/2}/sqrt(n+1) divided by pi^{n/2} | R (a reading, and marked "Not refereed as separate statements") |
| sp-expansion, step <1>2 <2>1 and <2>3, pf | "sum over the orthogonal matrix units"; "combine steps <2>1, <2>2 and ||R_0|| <= 1/eta" | the bounds sqrt2, sqrt6, sqrt12 sigma^2/eta^2 are printed (REPORT45 lines 159; REVIEW45 line 113); the combination sqrt2 sqrt6 = sqrt12 is arithmetic | R |
| sp-expansion, remark Check | E Delta^2 = 2 sigma^2 and the displayed order-two term 2J^2/K - 4J^2 sigma^2/K^2 | printed (REPORT45 line 321) | R (the line "12 sqrt 441/0.01 = 25200" is arithmetic) |
| sp-frame, step <1>1 | "(a = d/dv acts as -i sigma l on it)"; "for 0 <= l <= t, (l - s)^2 is maximal at an end point, giving max(s, t-s)^2" | the extremal value (sigma t)^2 max(|u|^2, 1-|u|^2)^2 for s = t|u|^2 is printed (REPORT45 line 171, REVIEW45 line 125); the general form sigma^2 max(s, t-s)^2 is the same with s arbitrary | R |
| sp-frame, statement (a), "so six levels suffice" and Reading (iv) | monotonicity of the Poisson tail in the mean: the bound at mean one holds for every mean <= 1 | the sufficiency of six levels is printed (REPORT45 line 293, REVIEW45 line 125: "This verifies the six-level sufficiency"); monotonicity is the standard fact used in that sentence, flagged by the transcriber | R |
| sp-frame, step <1>2 <2>1, <2>2 | the Duhamel formula for dU_t/dv_x; the completion of the square E||(K - s)delta||^2 = E||(K - mu)delta||^2 + (s - mu)^2; the proof of n(mu) <= sigma^2 mu (t - mu) from K^2 <= tK | the identities (11) and the bound are printed (REPORT45 lines 173 to 179; REVIEW45 lines 127 to 137) | R |
| sp-frame, step <1>3 <2>3 | "||K_x - t/2|| <= t/2 gives n <= (sigma t/2)^2" | printed ("n(c) <= (sigma t/2)^2 by the spectrum of K_x", REPORT45 line 186) | R |
| sp-frame, step <1>3 <2>4 | "the times t > T carry the clock weight delta" | printed ("add delta to (12)", REPORT45 line 186; REVIEW45 line 139) | R |
| sp-rare, step <1>1 | "(the denominator is at least 1/N)"; the normal vector (|u_x|^2) of squared norm sum |u_x|^4 | the quotient and compactness are printed (REPORT45 line 144; REVIEW45 line 92); the lower bound 1/N is Cauchy-Schwarz | R |
| sp-rare, step <1>2 | "so in the standard Gaussian coordinates v = V/sigma its probability is Phi_N(-sqrt(I_b)/sigma)" | printed (the bound itself) | R |
| sp-rare, step <1>3 | "(H_0 + diag V)u = -b u reads (b - JA)u - alpha u^3 = 0 and w = sqrt(alpha) u solves (b - JA)w - w^3 = 0" | printed ("w = sqrt(alpha) u solves (b - JA) w - w^3 = 0", REVIEW45 line 92) | R |
| sp-annealed, step <1>2 | "so -d^{-1} log A_{d-1} >= 2 arsinh(eta/(4J)) - d^{-1} log 4" | the inequality "the last inequality follows from (1)" is printed (REPORT45 line 199); the explicit passage from the realization-wise bound by averaging is the transcriber's one-line expansion | R |
| sp-annealed, step <1>3 <2>1 | "q_d <= 1 is a normalized probability average, and q_d > 0 by step <1>1" | printed in substance (REVIEW45 line 143 positivity; REPORT45 line 201 "0 < Q <= 1 by the accepted slab floor and comparison"); the node uses the referee's positivity in place of the report's slab floor | R |
| sp-gap, step <1>4 <2>2 | "(here ||rho_sigma||_inf = M/sigma)" and the passage from f-cut (2) to the factor 1/2 in (N-1) m^{3/4} M/(2 sigma) | the bound (N-1) m^{3/4} M/(2 sigma) and 2 sum E[...] <= (N-1) m^{3/4} M/sigma are printed (REVIEW45 line 175); rho_sigma is the dictionary's | R |
| sp-gap, step <1>3 | the split of the error into (i) local, (ii) outer, (iii) constant tail | printed ("Bound its tail by 2|c| eta^2/delta, use the density tail bound above, and change variables g = eta u for the local error", REVIEW45 line 173) | R |
| sp-numerics, Reading (ii) (extended in this audit) | the Poisson-quantile table is at sigma/J = 2.309 | `scratch45/profile.py` line 56 uses `(2.309*jt*k)**2`, `scratch45/frame.py` line 24 uses `r = 0.9217720862874706` | R (reading of a cited file) |
| sp-open | all statement items | each is a quotation or paraphrase of REPORT45 sections 5, 6, 3 C step 6, 3 D step 4, 3 E step 4, 3 G step 3 or REVIEW45 verdict rows 4, 10 and sections 4 step 6, 7 steps 5, 6 | R |

No supplied passage is new mathematics. The two passages the transcriber named: sp-gaussian step <1>1 is a naming of the
squared factor in a formula that the report and the referee both print (R). sp-stationary part (d) restates a printed
deformation argument for "any nonzero critical point"; the argument as written uses nothing but c != 0, so the wider scope
is correct, but it is wider than the referee's words ("any of the nonzero holomorphic critical points in section 4
below"); see Unresolved 1.

Other things looked for and not found: no inequality direction reversed, no constant altered, no hypothesis dropped
(each of the twelve statements was compared sentence by sentence).

### 3. The three points and the chain base

**(a) NODEMAP row `sp-rare`: "section 3 G, display (9)".** The rename table is right. Display (9) of REPORT45 is in
section 3 D step 5 "The rare spectral event" (REPORT45 lines 135 to 144: `(9)` is printed at line 142); section 3 G
(lines 188 to 221) contains (13), (14), (15) only. The NODEMAP row is wrong; the `dagrows` row (`REPORT45 §3 D step 5, (9)`)
and the node provenance (`REPORT45 \S3 D step <1>5, display (9)`) are right. NODEMAP is not mine to edit (Unresolved 2).

**(b) NODEMAP row `sp-gaussian`: "item 6 of the author's final message".** The node comes from REPORT45 summary item 5, the
second half ("PROVED, integer check. At width J the infinite-lattice Gaussian prediction exceeds the true value by more than
0.00051439", REPORT45 line 14) and section 4.1 (lines 225 to 238), and from REVIEW45 verdict row 5 ("CORRECT for the
enclosure", line 13, whose first sentence on the Gaussian discrepancy is "part of 5", line 3), section 5 steps 1 to 3
(lines 94 to 109) and accepted statement 5 (line 229). REPORT45 has no summary item 6 that contains it (summary 6 is the
disorder expansion, sp-expansion). The author's final message is not a file in the record (searched `theory/large_t/`,
`consolidation/`, `briefs/`: no file contains it), so "item 6 of the author's final message" cannot be checked against any
source; the referee's remark "The commission names some results under different item numbers" (REVIEW45 line 3) suggests
that the final message numbered the items differently from the report. The node does not use that number. The same holds
for "items 5 and 8 of the author's final message" in the row `sp-numerics` (the node comes from summary items 5 and 7,
sampled parts, and REVIEW45 section 8). Recommendation: delete the phrase from both NODEMAP rows.

**(c) The sign of Im b in `sp-cubic`.** REPORT45 and REVIEW45 do not determine it by themselves: the report has
"b = -z" and "b = 8 - i gamma" (REPORT45 line 119), the referee "b = -z", the statement of step 1 with
z = -8 + i gamma, so b = 8 - i gamma, and "the labels k give b = 8 + i k/200" (REVIEW45 lines 69, 71). The scratch files
determine it: `review45_scratch/root_witness.json` has the four keys "0", "-100", "-10", "-1" (read with python, middle
entry of each list: `0 [27282729681, 0]`, `-100 [27307655705, -994262266]`, `-10 [27282980260, -99579950]`,
`-1 [27282732187, -9958150]`), and `scratch45/profile.py` loops `for k in (0,-100,-10,-1): b = 8 + 1j*k/200`; the output
`profile.txt` prints `(8-0.5j)`, `(8-0.05j)`, `(8-0.005j)`. So k = -200 gamma <= 0, b = 8 + i k/200 = 8 - i gamma, and the
referee's label and the statement agree. The node's statement does not depend on the sign (it is in terms of gamma and
b = 8 - i gamma; the witness inequalities are symmetric under complex conjugation of the data, and the real root is
the case k = 0). I corrected the remark Reading (iii) and step <1>2 of the proof of sp-cubic, and the sentence in
`reviews/sp-cubic.md` (Checked), to say so.

**The chain base (`ch-plateau`).** The accepted node `ch-plateau` uses the referee's form: its first paragraph states
"the chain base b = 2 M h Lambda(0) (u-transfer (c)), v_h = (log Lambda)''(0)" (line 5), and its asymptotic
Q_d(infinity) ~ c_h b^{d-1} d^{-2} (line 42). The report's "2 M h lambda_max(Gamma)" is a different notation for the
largest eigenvalue of the angular transfer; the node sp-annealed (remark Comparison) records both and attributes
Lambda(0) to the referee, which is what `ch-plateau` has. Nothing to change.

### 4. Statuses

* sp-cubic `checked`: confirmed. REVIEW45 lines 71 to 78 and 80: the referee's independent `root_witness.py verify` (no
  numerical library, no Newton) checked the integer residuals, the diagonal and norm tests and the intensity endpoints
  0.921771, 0.921773 (log: "Four exact witness checks passed. Real centre intensity is in (0.921771, 0.921773)").
  The floating-point profile table is in a remark and labelled.
* sp-gaussian `checked`: confirmed. REVIEW45 lines 98 to 109: the clean enclosure was recomputed by the referee by a
  different integer method (the characteristic function B_0(4u sin(theta/2))) and the upper bound by exact rational
  arithmetic; `exact_checks.py` is cited. The decimals 0.00283788560720 etc. are in the statement as rational
  inequalities, not floating-point values.
* sp-numerics `numerics`: confirmed; every number in the statement carries "sampled, 96 paired draws" or "sampled,
  32 draws" or "deterministic floating point", the shift 0.02714 +- 0.00182 stands beside 0.161434 +- 0.006812 (REVIEW45
  line 196). No sampled number is used as a result in any other sp node (sp-gap and sp-open mention sp-numerics in
  remarks only; sp-gaussian says the sampled patch value is not compared with the enclosures).
* sp-open `open`: confirmed; no proof environment, every item attributed.
* The other eight carry `accepted`, equal to NODEMAP. Two of them contain a constant that the referee reproduced by
  exact computation: sp-escape (c) ("checked by rational bounds on sqrt17", REVIEW45 line 28; recomputed in this
  audit: 4[(sqrt17-1)/4]^22 = 0.017284108336...) and sp-expansion (b) (25200^{1/4}, "strictly between 29.092 and 29.093",
  line 123; recomputed: 29.0920327708...). By the definition of `checked` ("an identity or a constant in it was reproduced
  by exact or closed-form computation") both could be `checked`. NODEMAP fixes them `accepted`; see Unresolved 3.

### 5. Rule 10 (dependencies), rule 1 (symbols), the rate convention

Dependency sets before the audit: equal to the head for ten nodes; unequal for two:

* sp-gaussian: `\nref{sp-stationary}` occurred in the statement (parenthetical identification of A^(0) with the bare
  quadratic approximation) and in step <1>1; the head and the dagrows row list only z-finite-time, ft-enclosure, and
  REVIEW45 line 229 lists as "earlier nodes used for the true bound" only those two. The identification is a comparison
  and is not used to prove (1) or (2). Corrected: both citations are now `\texttt{sp-stationary}`, with a clause in
  step <1>1 saying that the identification is a comparison not used in the proof. Head and dagrows unchanged.
* sp-numerics: `\nref{sp-frame}` occurred three times in the statement, head and dagrows say none. Corrected:
  `\texttt{sp-frame}`. (Alternative, if the owner prefers the node to depend on the definition of n(s_x): list sp-frame
  in head and dagrows; sp-numerics is `numerics`, so the closure is not affected.)

After the correction the script gives: sp-escape, sp-expansion, sp-frame, sp-rare, sp-numerics: none; sp-words: e-cone;
sp-stationary: a-slab, f-density, f-stationary, f-superfield; sp-cubic: sp-stationary; sp-gaussian: ft-enclosure,
z-finite-time; sp-annealed: a-abel-rate, a-slab, sp-escape; sp-gap: f-cut, p-gap-measure, p-moments; sp-open:
sp-annealed, sp-cubic, sp-expansion, sp-gap, sp-stationary. Each equals the head and the dagrows row, and `dag.md`
(`tools/dag.py check`: passed, 0 errors). Every `\nref` names a node of NODEMAP. No cycle: sp-stationary does not depend on
sp-cubic (the statement cites sp-cubic with `\texttt`).

Rule 1. One reserved letter was used with another meaning: `T(w)` for the frozen Newton map in sp-cubic (the referee's
letter; `T` is reserved for time/window). Corrected: `\mathfrak N`, entered in the rename table and in remark Reading (v).
Left: `C_n` in sp-words (the weight of an n-hop word; the dictionary reserves `C_d` with index d, a different object
indexed by the same kind of integer: remark in the node, not changed, C); `R_x`, `I_x` in sp-cubic (integer residual
components, subscripted x; `R` unsubscripted is reserved: referee's letters, C); `b` (binding parameter) next to `b_r`,
`b_i`, `b_x` (real and imaginary parts and the integer coordinates of the witness) in sp-cubic, defined at use, C.
The other local letters are in the rename table.

Convention for eta (dictionary entry "Abel average of the escape at a clock rate" and its warning). Every sp node that
uses eta says so in its `\units` line or in its statement:

| node | convention stated |
|---|---|
| sp-escape | `\units`: "eta the physical Abel clock rate (the resolvent height is eta/2)"; statement: "eta is the physical Abel clock rate"; the dictionary width appears only in a remark as y = eta/(2 sigma) |
| sp-stationary | `\units`: "the Abel clock rate is eta and the resolvent height gamma = eta/2"; statement (a): "gamma = eta/2" |
| sp-gaussian | `\units`: "clock rate eta = J (resolvent height eta/2 = J/2)"; statement: "physical Abel clock rate eta = J" |
| sp-expansion | `\units` and statement: "eta is the physical Abel clock rate" |
| sp-frame | `\units`: "eta the physical Abel clock rate where it appears"; (c): "clock rate eta" |
| sp-annealed | `\units`: "eta is the physical Abel clock rate, y = eta/(2 sigma) the dictionary width"; the dictionary's width is always written y, never eta |
| sp-gap | `\units`: "the clock rate eta in the unit of energy"; statement: "eta > 0 the physical Abel clock rate" |
| sp-numerics | `\units`: "the clock rate eta in units of J (resolvent height eta/2)" |
| sp-open | `\units`: "Abel clock rates eta/J = 1, 0.1, 0.01 (resolvent height eta/2)" |
| sp-words, sp-cubic, sp-rare | no eta in statement or proof (sp-cubic uses gamma, the resolvent height in units of J; sp-rare uses b for a level) |

No sp node can be read as using the dictionary's sigma-unit width for the letter eta. Two places where a reader could
confuse height and rate: sp-cubic uses gamma in {0, 1/2, 1/20, 1/200} for the height, and the report's eta/J =
1, 0.1, 0.01 correspond to heights 1/2, 1/20, 1/200 (stated in sp-stationary remark Check: "|e| <= eta/2"); the
node sp-cubic itself does not name eta. The dictionary's `\gamma_y(E)` is used with its argument in sp-annealed.

## Node by node

### sp-escape: faithful

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (b), (c); steps <1>1 (<2>1 to <2>4, <3>1 to <3>3), <1>2 (<2>1 to <2>4) | REPORT45 lines 5 to 10, 41 to 47; REVIEW45 lines 22 to 30, 221 | none | | none |
| remark Comparison | REVIEW45 line 30 | none (2 log(1 + y/(8h)) = 2 log(1 + eta/(16J)) rechecked) | | none |

### sp-words: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (e), steps <1>1 to <1>4 | REPORT45 lines 11, 51 to 72; REVIEW45 lines 34 to 44, 223 | none | | none |
| (c), "R^{n+1}" for the hyperplane | REPORT45 line 62 "the Euclidean zero-sum hyperplane" | ambient space written explicitly (k = n+1) | C | left |
| statement symbol `C_n` | dictionary reserved `C_d` | see point 5 | C | left |

### sp-stationary: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (f), last sentences | REPORT45 line 106 ("Equivalently integrate sum_j ...", "A single chosen full-support intensity ... has measure zero"); REVIEW45 line 65 (only the integral and "all eigenrays with the expected counting density") | two sentences of the report that the referee does not repeat were inside the statement of an accepted node | C (status hygiene; rule 7 and AUDIT_BRIEF check 3) | corrected: removed from (f), added to the remark "Not refereed" as (iv) |
| statement (d), "If c != 0 is a holomorphic critical point" | REVIEW45 line 61 ("any of the nonzero holomorphic critical points in section 4 below") | scope wider than the referee's words, argument unchanged | C | left, see Unresolved 1 |
| statement (a), "its normalized energy integral is at most one" | REPORT45 line 84; REVIEW45 line 50 | report only (the Plancherel step is the referee's) | C | left, see Unresolved 4 |
| statement (b), "phase symmetries fix the origin, leaving no Goldstone modes" | REPORT45 line 93 | report only; consistent with the referee's "no quadratic zero occurs for gamma > 0" | C | left, see Unresolved 4 |
| all displays (1), (2), (3), steps <1>1 to <1>6 | REPORT45 lines 78 to 106; REVIEW45 lines 50 to 65 | none | | none |

### sp-cubic: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| proof steps <1>3 <2>2, <2>3 | REVIEW45 line 80 ("T(w) = w - L^{-1}F(w)") | `T` is a reserved symbol (time, window) | C | corrected: `\mathfrak N`; rename table row and remark Reading (v) |
| remark Reading (iii); step <1>2 | REVIEW45 lines 69, 71; `root_witness.json`, `profile.py` | the sign of the label was left "not resolved here" | C | corrected: k = -200 gamma in {0, -100, -10, -1} (see 3(c)) |
| `reviews/sp-cubic.md`, Checked, last sentence | same | said "not resolved by the sources" | C | corrected: resolved by the scratch files |
| statement (a) to (f), steps <1>1 to <1>6, table | REPORT45 lines 112 to 133, 242 to 251; REVIEW45 lines 69 to 86, 227 | none; every number of the profile table compared with `profile.txt` (2.728272968..., 0.37958912..., 0.92177208..., 0.85094400, 5.20388025, 1.3957e-17; 2.7307655..-0.0994262..i; 0.9223433; 0.8519801; 0.92177785; 0.8509544; 0.9217721; 0.8509441) | | none |

### sp-gaussian: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, parenthesis; step <1>1 | REVIEW45 line 229 ("Earlier nodes used for the true bound: z-finite-time (b) and ft-enclosure (a)") | `\nref{sp-stationary}` in statement and proof, not in head / dagrows | C (rule 10) | corrected: `\texttt{sp-stationary}` and a clause saying the identification is not used in the proof |
| statement (1), (2), steps <1>1 to <1>4, remarks | REPORT45 lines 227 to 238; REVIEW45 lines 94 to 109, 229 | none | | none |
| remark Check, "the script uses e^{-20} <= ..." | REVIEW45 line 98 | the tail bound is the referee's recomputation, remark places it under "the script" ambiguously | C | left |

### sp-expansion: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (c), steps <1>1 to <1>5, remarks | REPORT45 lines 148 to 165, 321; REVIEW45 lines 113 to 123, 231 | none | | none |

### sp-frame: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (c), steps <1>1 to <1>3, remarks | REPORT45 lines 169 to 186; REVIEW45 lines 125 to 139, 233 | none; (1) is the referee's notation (Reading (i)) | | none |

### sp-rare: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (c), steps <1>1 to <1>5, remarks | REPORT45 lines 135 to 144; REVIEW45 lines 88 to 92, 235 | none; display (9) is in section 3 D step 5, as the node and the rename table say (NODEMAP differs, see point 3(a)) | | none |

### sp-annealed: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (c), steps <1>1 to <1>4, remarks | REPORT45 lines 190 to 207; REVIEW45 lines 143 to 159, 237 | none; the repair (comparison of annealed masses; Gibbs attribution to r-variational) is applied and recorded | | none |

### sp-gap: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| remark Scope, the reference for "The benchmark density hypothesis is open" | REVIEW45 line 177 (the paragraph after step <1>6) | attributed to step <1>5 | C | corrected |
| statement (a) to (c), steps <1>1 to <1>4 | REPORT45 lines 208 to 221; REVIEW45 lines 161 to 177, 239 | none | | none |

### sp-numerics: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (d), three `\nref{sp-frame}` | rule 10 | citations in a statement, head says none | C | corrected: `\texttt{sp-frame}` |
| remark Reading (ii) | `scratch45/profile.py`, `frame.py` | "not independently identified" | C | extended with the scripts' sigma = 2.309 and centre values |
| every table entry, every quoted number | REPORT45 lines 244 to 303; REVIEW45 lines 185 to 194 | none (all sixty-odd entries compared, including the three squeezed occupations 5.22155 / 3.86740 / 17.62167 in the referee's order original, fitted, localized, against the report's "5.22, 17.62, 3.87" in the order fixed, localized, mean-dwell) | | none |

### sp-open: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (f), three quotations | REPORT45 lines 325 to 335, 133, 165, 219; REVIEW45 lines 12, 18, 86, 177 | none | | none |

### Other files

| file | what differed | severity | action |
|---|---|---|---|
| `consolidation/rename/sp.md`, displays table | rows "(5), section 3 C step 2 (radial derivative)" and "stationary-point equations of section 3 C step 3": in REPORT45 display (5) is the body equations (C step 2, line 91) and the radial derivative is unnumbered (C step 2, line 93); step 3 of C is the CPA remark | C | corrected: two rows rewritten; `T` row added to the symbols table |
| `consolidation/dagrows/sp.md` | every row agrees with the node (statements, dependency lists, sources) | | none |
| `reviews/sp-*.md` | line numbers of REVIEW45 and the quotations checked; all agree (sp-cubic Checked sentence corrected above) | | none |

## Unresolved

1. sp-stationary (d): "If c != 0 is a holomorphic critical point of the even action" is wider than the referee's "any of the
   nonzero holomorphic critical points in section 4 below". The printed argument uses only c != 0 and path connectedness
   of the complement of the origin, so the wider statement is true by the same proof; but the referee reviewed the
   narrower one. Recommendation: either leave it (Reading (iii) says so) or restrict (d) to "a nonzero holomorphic critical
   point, for instance one of those of sp-cubic", which is the referee's scope. I left it.
2. NODEMAP rows `sp-rare` ("section 3 G, display (9)": should be section 3 D step 5), `sp-gaussian` ("item 6 of the author's
   final message") and `sp-numerics` ("items 5 and 8 of the author's final message") are wrong or unverifiable
   (point 3(a), (b)); I may not edit NODEMAP.md. Recommendation: correct the first, delete the other two phrases.
3. Status `checked` for sp-escape (the number 0.01728410 .. 0.01728412 by rational bounds on sqrt17, REVIEW45 line 28) and
   sp-expansion (25200^{1/4}, 29.092 < ... < 29.093, REVIEW45 line 123). Both qualify by the definition in CLAUDE.md
   and in the dictionary, the referee computed a constant of the statement exactly. NODEMAP says `accepted`. A status is
   raised only with a referee report that says so; the referee says "checked by rational bounds" for the first. Recommendation:
   raise sp-escape to `checked`; sp-expansion is a closer call (the constants are evaluations of a closed form, no
   independent method), leave it `accepted` or raise it, the owner's choice.
4. Report-only sentences inside accepted statements, left: sp-stationary (a) "its normalized energy integral is at most one"
   and (b) "the phase symmetries fix the origin, leaving no Goldstone modes there"; both follow from steps the referee
   cites (Plancherel; the Hessian of the clean quadratic coefficients) and are not of the kind that could be wrong
   unnoticed, but they are not in the referee's text.
5. sp-numerics versus sp-frame: the node now cites sp-frame in `\texttt`; if the owner wants the sampled evaluation of n(s_x)
   to be a dependency, add sp-frame to the head and to `consolidation/dagrows/sp.md` and run `tools/dag.py assemble`.
6. sp-words `C_n` and sp-cubic `R_x`, `I_x`, `b_x`: subscripted uses of letters whose reserved meaning is unsubscripted;
   left as the referee's.

## Counts

Displays compared: 61 (the twelve nodes' numbered displays (1) to (3) etc. and the unnumbered statement formulas,
including the rename-table display rows and the sampled tables of sp-numerics as 5 tables). Statement and proof steps
compared: all (about 120 steps). Corrections: severity A: 0; severity B: 0; severity C: 11 (sp-stationary statement (f) moved
two sentences; sp-cubic `T` -> `\mathfrak N` (two steps), remark Reading (iii) and (v), step <1>2 label, review record;
sp-gaussian two citations; sp-numerics three citations and Reading (ii); sp-gap remark reference; rename table (two rows
rewritten, one added)). Left: C: 6 (Unresolved 1 to 6). After the corrections `nodes/test.sh sp` prints COMPILED
(47 pages, no overfull box wider than 5 pt, no missing characters) and `tools/dag.py check` prints "check: passed (0 errors)".

## Owner's decisions (2026-12-05)

- The eleven corrections of the audit stand.
- Open point 1: the rows `sp-rare`, `sp-gaussian`, `sp-numerics` of `NODEMAP.md` corrected (display (9) is in
  section 3 D step 5; the references to the author's final message, which is not on disk, removed).
- Open point 2: `sp-escape` raised from `accepted` to `checked`: REVIEW45 section 1 step 2 says that the number
  at d = 11, η = J was "checked by rational bounds on √17" (`STATUS_CHANGES.md`). `sp-expansion` stays
  `accepted`: the referee does not say that the threshold was recomputed.
- Open point 3 (`sp-stationary` (d), "any nonzero critical point c" against the referee's "nonzero critical
  points of §4") and open point 4 (two sentences of the report inside the statement of `sp-stationary`:
  "normalized energy integral ≤ 1" in (a), "no Goldstone modes" in (b)): sent to the supplemental referee
  pass (`REVIEW_T6b`, items SP1, SP2), with the report-only sentences already moved to the remark *Not
  refereed* (SP3) and the thirty-five supplied passages as one item (SP4).
- Open point 5: `sp-numerics` does not depend on `sp-frame`; a numerics node asserts nothing.
- Open point 6: the local letters are listed in the dictionary under *Known departures*.

## After REVIEW_T6b (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| SP1 | `sp-stationary` | CORRECT | nothing; the optional Scope wording not substituted |
| SP2 | `sp-stationary` | CORRECT | nothing |
| SP3 | `sp-stationary` | (i) CORRECT AFTER REPAIR; (ii), (iii) CORRECT; (iv) equivalence on connected patches, singleton claim false at N = 1 | remark reworded to say what was refereed and with what verdict; the referee's replacement of (i) to (iv) inserted; stays a remark |
| SP4 | `sp-gaussian` | CORRECT | nothing; the referee's wording for step 2.1 not substituted |
| SP4 | `sp-stationary` | CORRECT AFTER REPAIR | STATEMENT (f): connected patch; plateau sentence replaced by the referee's; first line of step ⟨1⟩6 replaced; Scope remark notes connected patches |
| SP4 | `sp-cubic` | CORRECT AFTER REPAIR | step ⟨1⟩1: the reference to equation (2) of sp-stationary replaced by the referee's sentence; Scope remark: "the four energies at real part −8J"; statement unchanged |
| SP4 | `sp-words` | CORRECT AFTER REPAIR | STATEMENT (b), (d): the nonnegative Gaussian cost σ²‖l−l'‖²/2 named; step 3.2 justification replaced; comparison remark specifies the sector |
| SP4 | `sp-expansion` | CORRECT | nothing |
| SP4 | `sp-frame` | CORRECT | nothing |
| SP4 | `sp-rare` | CORRECT | nothing |
| SP4 | `sp-annealed` | CORRECT | nothing |
| SP4 | `sp-gap` | CORRECT | nothing |
| SP4 | `sp-numerics` | CORRECT (parameter reading) | nothing |
| SP4 | `sp-open` | CORRECT (transcription of open items) | nothing |
| SP5 | `sp-cubic` | CORRECT | review record notes exact replay: all four witnesses at b = 8 − iγ; Scope remark wording as in SP4 |
