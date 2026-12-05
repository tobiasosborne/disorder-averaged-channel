# Audit of prefix z (REPORT14, REVIEW14): the improved threshold 11.249903, its obstruction, and the benchmark intervals

Method: every statement, table and proof step of the nine nodes was compared with REPORT14 and REVIEW14 through
`consolidation/rename/z.md`, number by number (digits, direction of each inequality, direction of each rounding). Where a number
is printed by a script and not in the report (walk14.out, pivot14.out, threshold14.out, rank14.out, obstruction14.out, floor14.out,
checks14.out, dos14.out, far14.out, window14.out, boole14.out, matrix_check.out, verify_return.out, front14.out in
`theory/large_t/scratch14/`) it was compared with the log. The review records were compared with REVIEW14 (line numbers checked
against the file). Every `\nref` was checked against the cited node's own text. "R" = REPORT14 (line numbers of `Read`),
"V" = REVIEW14. Arithmetic of the writer's added numbers was recomputed.

## The seven points

1. **Numbers.** All compared. No digit, direction of inequality or rounding differs from R/V: 11.249903; h_0 = 1/11.25; s = 12/13;
   Lambda = .333664; U = .11; mu = 2.683139 (upper bound, the quotient ceiling at scale 10^6 is exact, so ceil <= 2,683,139 gives
   D v <= 2.683139 v); 83,779,155 suffixes (= 335,116,620/4, V line 152); 4*3^54 (4*3^18 first 19 edges times 3^36); nu < .999999945852
   (threshold14.out 999999945852e-12); required loss .666432781, verified .666432851, 8,241, .999994969 (pivot14.out); mu_SAW >= 2.544;
   the three rows of one-step and iterated factors (obstruction14.out, rank14.out, digit for digit); 1.000325 only for 2.693851 at 10.25;
   1.001636 at 10.1; 1.000588 at 11.02 for every multiplier >= 2.683138; the six unconditional points 2.309, 4, 6, 8, 10, 10.1; the
   five escape floors (floor14.out (7376,16) ... (9886,27)); ceiling 3.2310430767e-10 < 3.232e-10 (checks14.out, rounded up); the table of
   R item 3 (all 25 entries, also against boole14.out: 1 - 110403892e-12 = .999889596108 etc.); the matrix benchmark return
   11643517e-12 against the scalar 3398076e-12 and the matrix values at the other four disorders (smaller, e.g. 132993557e-12 at 4);
   the residual 4392098263514198101432558336243264/10^34 (34 digits) -> .43920983; .49032736 (355 terms); .00979720 (dos14.out 979720e-8);
   the 15 finite-time rows, the 4 x 7 table of the other disorders, widths .009992392 < .01 through 4.25 and .019453561 < .02 through 4.44,
   .104198642 through 5, .972088 through 9; clean escape .01357378, .07908677, .76180424 (checks14.out); far-column powers 220, 306, 813,
   3537 with d = 109, 145, 337, 1218 (far14.out) and 1679, 3032, 13452 (window14.out). One wording error about how two numbers arise was
   corrected (z-obstruction step 1.6, see its table); no number changed. Rounding directions are those of V line 79 and are stated in each node.
2. **Kind of computation.** Stated in every provenance line in the referee's classification (V section 6 table): exact integer
   (walk14.cpp, return14.py check), exact rational (floor14, checks14, dos14, boole14 moments, rank14 slab elimination), interval arithmetic with
   directed rounding (pivot14, threshold14, obstruction14, rank14 sums, bands14, boole14/matrix14 slices, window14, far14), exact integer
   Bernstein and Sylvester minors (barrier14). Floating point appears only in optional searches (matrix14 scan, return14 SciPy fit, corrector14 fit,
   barrier_fit.py, the float ranking in boole14) and is called a diagnostic in z-retention, z-return-upper, z-finite-time and z-open. The referee's
   sentence (V line 154) "No endpoint in the accepted tables relies on these diagnostics" was not reproduced anywhere; it is now in the
   `Check` remark of z-table and in `reviews/z-table.md`, with its scope (the endpoints of the accepted tables) and the list of the floating-point
   procedures it does not cover. **Status `checked`.** z-walk: the count 83,779,155 was reproduced by an independent bitset DFS (not the turn-word code);
   the supersolution iteration and its 22 records were reproduced by rerunning the report's own walk14.cpp to update 132; no second implementation of the
   quotient check. z-threshold: pivot14.py (8,241 rectangles, losses, .999994969) and threshold14.py were rerun (also threshold14.py on the fresh walk and pivot
   outputs); the Gamma enclosures were checked independently in 256-bit MPFR; no second program recomputed the loss comparison. z-return-upper: the five trials
   were recomputed by an independent expanded-orbit computation (exact benchmark residual, 44,112 coefficients), a genuinely independent check; the mass bound
   dos14.py was rerun only. The three statuses are the owner's (NODEMAP); I did not change them; the scope of each reproduction is now written in the
   `Checked` section of the three review records.
3. **The obstruction.** Statement (d)/(e) has exactly the referee's form: unconditional at 2.309, 4, 6, 8, 10, 10.1 with the proved mu_SAW >= 2.544
   (factors >= 1.988883 ... 1.007798, >= 1.001636 at 10.1); at 11.02 only "for every prescribed multiplier m_walk >= 2.683138, factor >= 1.000588", and the
   substitution of the true connective constant there is stated as conditional on a separate proved bound mu_SAW >= 2.683138 "not proved here". The
   `Repair` remark records it, with the proved-bound value .948701 (rank14.out) below one. No sentence in any z node or review record says or suggests that
   localisation fails or that the true threshold is at or near any of these values: statement (e) speaks of "the criterion", the `Scope` remark (now extended)
   says the obstruction is about the method, not the model, and z-open (O4) says the sharpness is undecided. Two phrases that could be read loosely were
   changed: the dagrows row of z-obstruction said "the criterion fails at ..." (now "cannot hold with a convergent constant-weight walk susceptibility ...; an obstruction to this
   method, not a statement about the model"); the `Scope` remark now says so in the node. Observation for the owner (not written into any node): by z-walk
   mu_SAW <= 2.683139, so the hypothesis "mu_SAW >= 2.683138" of the conditional reading would confine mu_SAW to [2.683138, 2.683139]; the conditional form is therefore
   logically correct and the case it covers is extremely narrow.
4. **S.** `h-spatial` (statement, first line): S = 4*3^51/(1-nu), the bound on the sum of alpha(h)^|gamma| over self-avoiding paths from a site, with
   endpoint sum at distance >= d at most S e^{-theta d} and prefactor 4 rho(0) Gamma_h S (4h+1) + 4: the same object, the same normalisation, only the prefactor
   (15-edge suffix, 3^36) differs from z-threshold's 4*3^54 (19-edge suffix, 3^36). The rename `C -> S` is in `rename/z.md` (row "C=4*3^54/(1-nu)"). In the dictionary S occurs only as
   "a set S" in the definition of p_t(S) (line 34) and is not in the reserved list. In the z nodes S occurs as the susceptibility only in z-threshold; `S_N` in z-obstruction is a different,
   subscripted, local object (rename row), and z-obstruction contains no susceptibility symbol; z-floor writes Sigma_o for the report's S_o; the report's C also does not occur in any other
   z node (the sans-serif row kernel `\mathsf C_{ij}` of z-obstruction is another letter and is in the rename table). No collision.
5. **Readings.** Each is marked in a remark and none strengthens a statement.
   - z-walk (assembled bound c_n <= 4*3^54 mu^n for n >= 19 and elementary count below 19): forced for n >= 19 (R line 86 "first 19 edges at most 4*3^18 choices", "at most 3^36 mu^k extensions";
     V line 23 "including n < 19 by the elementary count"); the count 4*3^{n-1} (n < 19) is the transcriber's one-line elementary bound and is correct (a first step has 4, each later at most 3
     choices, and 4*3^{n-1} <= 4*3^54 mu^n): reasonable.
   - z-threshold ("for all integers R >= 0"; U = .11): forced (V line 160 states "all integers R >= 0"; R lists U among the parameters). New in this audit: part (a) reads "the stated a" of R <1>7 as the constant Lambda_h = alpha(h)/(c h^s)
     of (3) at h; reasonable (it is how h-criterion's alpha_* is formed), now listed as Reading (i).
   - z-floor (joining the per-bin bound and the total ceiling by sum m_I <= 1): reasonable; R says "summing over any disjoint bins gives a ceiling below 3.232e-10", V gives (1 + L_11(0) + L_10(0))^{-1} < 3.232e-10, N is a probability measure.
   - z-retention (D_all for return, D_out for retention): forced by R <1>1 (return root weight rho p_E; retention landing fraction >= 1/(1+|q_out|^2)) and <2>2.
   - z-return-upper (real antisymmetric trials): forced by the hypothesis of h-return-upper (a) and by R <1>2 (antisymmetrization); the J-unit form by rescaling B is added to the remark.
   - z-table (last column = sup_t E[...]): forced: R summary item 3 says "the supremum outside the expectation"; V line 63 gives the formula. The remark now cites both.
   - z-finite-time (which rows come from which method): reasonable, not forced: R <2>1 (rows 1, 2, 3 from the shell mesh), R <2>2 (N = 100 for 4.25, 4.44, N = 80 for the "other polynomial rows" in the command list 4, 4.2, 4.3, 4.4, 4.5, 5, 5.5) and V line 97 ("rows through 5.5 use the shell certificates and apply at all five disorders; the later benchmark rows ... come from (9)"). Row 4.4 of the command list has no table row.
   - z-open (grouping O1 to O4; "w = 10" read as sigma/J = 10): the grouping is the transcriber's, reasonable; "w = sigma/J" is in the notation table of R (line 26): forced.
6. **Dependencies.** Head versus `\nref` in statement and proof was checked by script; five heads were wrong (see tables): z-walk (s-threshold only in a remark: now `dictionary`), z-threshold (s-threshold only in a remark),
   z-obstruction (s-threshold in a remark, z-threshold and z-walk cited in the statement and proof only to name a multiplier or compare weights: made `\texttt`, moved to the remark),
   z-retention (s-remainder not cited in statement or proof), z-return-upper (h-bands cited only to compare: moved to the remark; head was already right). Cited parts checked against the cited node:
   h-criterion (1), (2) (hopping h_0 := h, f, Lambda, alpha_* = c h^s Lambda; finite induced subgraphs of Z^2) -- as used in z-threshold step 1.1 and z-obstruction step 1.1, 1.2; h-certificate (Theta(k), paired allocation, Kummer series,
   running infimum, steps <2>1, <2>2 of its <1>5; the node is stated at s = 6/7 and its own constants, so z-threshold uses its construction only, as R says) -- citation made precise;
   h-spatial (c) (stated at s = 6/7, mu = 2.693851, S = 4*3^51/(1-nu); only the squaring arithmetic is used) -- remark added; s-rate (1) (arbitrary s admissible in the sense of s-remainder (b)); s-series (a) (plateau identity, finite-rank Cesaro);
   s-remainder (c), (f) (Poisson density, energy tail) in z-floor; in-averaging (input, "not verified against the source") in z-floor, z-retention; h-bands (a) (energy-resolved bound for I inside {E >= e}, chi, Q < 1, every s) in z-retention --
   note that s-energy (1) is stated at s = 3/4 only, the extension to every strictly contracting row is h-bands (a); the citation of the report's "(17) of REPORT2" was made `\nref{s-energy} (1)`; h-floor (d) (i), (ii), (4)
   (itinerary norm bound and E cos(zY) >= 1 - w^2 z^2/(d+2)) in z-finite-time; k-moment (a) (the averaged identity; the instantaneous kernel is in its proof, line 49 of k-moment: wording corrected); h-return-upper (a) (real antisymmetric finitely supported B). The comparisons with 11.85 are in remarks only
   (z-threshold Scope and the new h-spatial remark).
7. **z-open.** Status `open`, no proof environment (dag.py: no note). Its statement contained assertions of what is proved (widths, the floor, the mass .00979720, "this limitation is proved", what z-obstruction "shows only"); rewritten so that each item names the open question and
   points to the node that records what is obtained, with no number and no claim. The remarks quote the report ("in its words, not refereed") and keep the author's odds (60%, 35%, 25%, below 5%) marked as subjective.

## z-walk: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | V line 23 ("The method is from s-threshold") | `\nref{s-threshold}` is cited only in remarks (attribution); no result of it is used | C | corrected: `dictionary`; dagrows `none` |
| statement (1), mu, 4*3^54, 2^57, 83,779,155, 2,683,147 / 2,683,139 | R lines 86; V lines 23, 130, 152 | identical | - | none |
| steps 1.1 to 1.6 | R <2>1 of <1>7 (line 86) | one-to-one (encoding, D_walk, updates 36 / thereafter floor(3 Dv/8), quotient check, 3^36 bound, 4*3^18 choices); the referee's repairs: none | - | none |
| step 1.4, value 10,743,508,835,439,096 | not in R or V; walk14.out update 132 (max_input 10743508835439096) | correct, but its source is the log | C | corrected: source named |
| step 1.6, c_n <= 4*3^{n-1} for n < 19 | V line 23 "elementary count" | transcriber's (Reading remark exists) | C | left, marked |
| remark `Check` | V lines 130, 152 | "reproduced by the referee" is true for the count (independent) and the iteration (rerun of the same program) | C | scope written in reviews/z-walk.md |
| reviews/z-walk.md `Checked` | V lines 130, 152 | scope of the reproduction not stated | C | corrected |

## z-threshold: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | V line 160 lists s-threshold among the "earlier nodes ... supply the cited estimates and methods", but the proof cites it only through z-walk | `\nref{s-threshold}` absent from statement and proof | C | corrected: removed; dagrows likewise |
| statement: h_0, s, Lambda, U, mu, alpha(h), nu, S, Gamma_h, (b) .999999945852, (c) prefactor | R lines 35-40, 84; V line 160 | identical (S for C, Gamma_h for Gamma, alpha(h) for a) | - | none |
| statement (a) "Lambda_h = alpha(h)/(c h^s)" | R <1>7 "gives the stated a" | the node's formulation of the report's sentence | C | marked: Reading (i) added |
| steps 1.1 to 1.5 (Schur, weight f, W (4), Theta, slope integral (5), first moment) | R <1>1 to <1>5 | every formula identical; referee's glosses (d_1, d_2 minimisation; M in subtracted term only; first moment 2pU/(m+1)) inside parentheses | - | none |
| step 1.6 (Kummer 181, tail 2y^181/181!, 72/182 < 1/2, (6) with 15!!, 4x/5, 25/9, grid .001 / 1.01, .0005, 16384) | R <1>6, V line 19 | identical | - | none |
| steps 2.1 to 2.3 of 1.6 (cells, 10^15, 10^9, 3(10^9)^2 < 2^63, 35 decimals, 8,241, .666432781 / .666432851, 2.683147, .999994969) | R <2>1-3 | identical; the 36-update multiplier 2.683147 is the one of the first pivot run (R <2>3), not the final mu | - | none |
| step 1.6 citation "proof <2>1 and <2>2" of h-certificate | h-certificate steps <2>1, <2>2 of <1>5 | imprecise reference | C | corrected |
| steps 1.7 (r h_0, r^{2(1-s)}, derivative sign s - (2-s)(1-Lambda) r^{2(1-s)} > 0, 1-Lambda = .666336 < 6/7; h >= h_0) | R <1>7; V line 25 | identical; 1/11.249903 > 1/11.25 so min = 1 there | - | none |
| steps 1.8 to 1.10 (4*3^54 mu^n, S, S nu^d, Gamma_h, K = 4h + sqrt(2 theta d), squaring, pure point) | R <1>7 end, V line 27 | identical | - | none |
| citation of h-spatial (c) at s = 12/13 | h-spatial statement is at s = 6/7, mu = 2.693851, S = 4*3^51/(1-nu) | scope of the citation not stated | C | corrected: remark added |
| remarks `Scope`, `Not refereed`, `Search outcome`, `Check` | R line 379 (failed 11.235), V lines 25, 27, 154 | faithful; 2.7074e-8 and 2.9e34 are the referee's, kept out of the statement; 11.85 only in remarks | - | none |
| review record | V lines 7, 21, 25, 27, 131, 132, 150, 152, 154, 160 | line numbers correct; scope of the reproduction (rerun of the report's scripts, MPFR independent) not stated | C | corrected |

## z-obstruction: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | proof of (a) to (e) uses h-criterion only; s-threshold, z-walk, z-threshold name multipliers or compare weights | head had `s-threshold`; statement (d) and step 1.2 cited `z-walk`, `z-threshold` by `\nref` | C | corrected: head `h-criterion`; the two citations made `\texttt`, comparisons in `Scope`; dagrows `h-criterion` |
| statement (a), (b) (1), (c) | R <1>8, <2>2, <2>4; V lines 31, 33, 35 | identical (4Mh int ... >= 2MhK_0; S_N; mu_SAW >= 2.544; sum c_n z^n = infinity) | - | none |
| statement (d) table: 1.688554 ... 1.014721; 1.681845 ... 1.010689; 1.988883 ... 1.007798; 1.000325 at 10.25 only for 2.693851; 1.001636 at 10.1; 1.000588 at 11.02 for m_walk >= 2.683138 | R lines 93, 119; V line 37; obstruction14.out, rank14.out | identical | - | none |
| statement (e), the logical form at 11.02 | V line 37, V line 161 | exactly the referee's: unconditional at six points; at 11.02 only for the prescribed multiplier; true-constant substitution conditional | - | none |
| step 1.6 "Their products with 2.544 are the third row and the value 1.001636; the product of the 11.02 value with 2.683138 is 1.000588" | rank14.py line 58, rank14.out | false for the printed (rounded-down) edge weights: .393724 * 2.544 = 1.001633..., .372916 * 2.683138 = 1.000585...; the script rounds down the products of the unrounded interval bounds | C | corrected (numbers of the statement unchanged) |
| steps 1.1 to 1.5 | R <1>8, <1>9, <2>1-<2>4 | identical; matrix (2) with 2Mh h^{2i+2j}; Bessel recurrence; bound e^{-h^2}(1-e^{-h}) + e^{-h-h^3/2}; z = 1/2.544, row sum z(1+z)/(1-z) < 1; B_m recursion; 2 sum_{m<=7} B_m - z > 1.000114 | - | none |
| step 1.6 arithmetic "1.010689 * 2683139/2683147 > 1.010685" | writer's own | true (1.0106860...) | C | left |
| remark `Scope` | R line 119 and section 9; V line 37 | comparisons to z-walk, z-threshold, s-threshold named here; the model/method distinction stated | C | corrected (extended) |
| step 1.5 <2>4 "(referee)" for "any susceptibility with constant edge weight diverges if 2.544 alpha > 1" | R line 117 (also in the report) | attribution | C | left |
| review record, Repairs (2) | V line 37 does not contain "no necessity for localization itself" (that is R line 93) | misattribution | C | corrected |

## z-floor: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (1), n_r = 8r, (2), (b) D_w(b), (d) five floors, (e) 3.232e-10 | R lines 140-141, 152-162, 168-173; V lines 41-45, 73; floor14.out, checks14.out | identical | - | none |
| steps 1.1 to 1.6 | R <1>1 to <1>5 | identical, including [(1-zt)(1-t/z) - Et]^{-1}, binomial coefficients, Boole identity, 8/a, 8/(w|G|), paired bins 1/20, 60, 1/32 up to 5, F_n(0) = n + 1, 1/[(1-t)^2 - w^2 t] | - | none |
| generating-function variable t (statement (e), steps 1.2, 1.6, `Check`) | dictionary: t is time and reserved | reserved letter with another meaning | C | corrected: `\mathsf u`; rename table row added |
| poles t_i (step 2.2 of 1.3) | dictionary: t_i is the pivot exponent, reserved | reserved symbol | C | corrected: `\vartheta_i`; rename table row added |
| head dependencies s-series, s-remainder, in-averaging | statement/proof cite exactly these | match | - | none |
| join of per-bin ceiling and total (Reading (ii)) | R line 173, V line 45 | transcriber's one-line step, marked | C | left |

## z-retention: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| head, dependencies | s-remainder is not cited in statement or proof | extra | C | corrected: removed; dagrows likewise |
| statement (a) to (e), (2), (3), U_b, D_all, D_out, l_varpi | R <1>1 to <1>8 | identical | - | none |
| statement (e) "Let r >= 1" | R <1>8: "This radius is freely chosen for return and may exceed 10" | added hypothesis r >= 1 (not in R) | B | corrected: "free radius" |
| statement (c) "0 < e < K", "a > 0" | R <1>3 | explicit forms of I = [e,K] and the allowances | C | left, marked (Reading (v)) |
| statement (f) rows: 84 = 3 x 28, m = 5, 8, 12, e = i/20, i = 30, 34, ..., 138, the three older rows, grids, b = e - j/20, a = 1/50 ... 20/50, z = 1/20 ... 19/20; table of 15 numbers | R <1>7 and summary; V lines 65, 67, 71-79; bands14.out, boole14.out, matrix_check.out | identical; supremum after the expectation (V line 63) | - | none |
| step 1.6 "(17) of s-energy" | rename of REPORT2 display; h-bands (a): "(17) of REPORT2 (s-energy (1))" | citation by report display | C | corrected: `\nref{s-energy} (1)` |
| step 1.9 values 3398076e-12, 132993557e-12, 11643517e-12 | boole14.out, matrix_check.out | correct; not in R or V | C | left (logs named) |
| Repair remark | V lines 63, 67, 69, 152 | faithful (one row selected per slice by float ranking, used only if Q < 1 by interval comparison; strict contraction chi^m > 4^m h^{m-1}; matrix witness frozen) | - | none |
| review record | V lines 9, 10, 57-79, 136-138, 148, 150, 152 | line numbers correct | - | none |

## z-return-upper: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (d); .43920983, .60942578, .74339746, .82440525, .87449616; .49032736; 3,059; 160 representatives; 3.46^2; (x - 1.35)/(b - 1.35) cubed; .00979720 | R lines 248-256; V lines 47-53; verify_return.out, dos14.out | identical | - | none |
| step 2.3, citation of h-bands | V line 53 ("distinct ingredients") | comparison cited inside the proof | C | corrected: moved to `Scope`; head already without it |
| Reading remark | h-return-upper (a) is for real antisymmetric B in sigma-type units | J-unit form not explained | C | corrected: rescaling added |
| review record | V lines 47-53, 139, 140, 150 | scope of the reproduction (independent for the five trials; dos14 rerun only) not stated | C | corrected |

## z-table: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| table, 25 entries, directions of rounding | R lines 9-15; V lines 71-79 | identical | - | none |
| steps 1.1 to 1.4 | R item 3; V lines 63, 79 | faithful; the check ceiling > escape upper endpoint in each row is true (.999944565749 > .999889596108, ...) | - | none |
| `Check` | V line 154 | the referee's floating-point sentence "No endpoint in the accepted tables relies on these diagnostics" was missing | C | corrected: quoted with its scope |
| `Reading` | R line 7 | only the referee cited | C | corrected: R item 3 added |
| review record | V lines 7-9, 63, 71-79, 148 | scope sentence on floating point added | C | corrected |

## z-finite-time: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), (3), B_d, q_d, the benchmark powers | R lines 262-264, 300-305, 341-345 | identical | - | none |
| tables of (b): 16 rows, 4 x 7 | R lines 267-293; V lines 99-122; front14.out | identical | - | none |
| (c), (d): widths, .01357378, .07908677, .76180424 | R lines 335; V lines 93, 97; checks14.out | identical | - | none |
| steps 1.1 to 1.7 | R <1>1 to <1>6 | one-to-one; N = 100 at 4.25, 4.44, N = 80 for the others; delta = 1/20000, 10^30; degree 4, 10^11; .700320, .173787; the worked check (5) at z = 6 -> .4512 and table .451190 (recomputed: 2/121 (36 * .700320 + 12 * .173787) = .45119...; table from unrounded norms) | - | none |
| step 1.4, "By k-moment (a), the instantaneous ..." | V line 91: "from the proof of k-moment (a)" | k-moment (a) states the averaged identity | C | corrected |
| reserved d and F_lin | dictionary d = R + 1 | d >= 11 any landing distance; F_lin local | C | corrected: Reading (iv), rename |
| head dependencies | statement and proof | match | - | none |

## z-open: corrected

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (O1) to (O4) | R lines 18, 379-389 | contained assertions of what is proved and "this limitation is proved" | B | corrected: items name the open question and point to the nodes; no number, no claim |
| remarks (i) to (v), odds 60%, 35%, 25%, below 5%; "w = 10" | R lines 379-388 | quotations faithful; marked unrefereed and subjective | - | none |
| proof environment | - | none present | - | none |

## Unresolved

1. Status `checked` of z-threshold and z-walk rests on rerunning the report's own programs plus independent checks of the Gamma values (MPFR) and the walk count (bitset DFS) only; there is no second implementation of the loss comparison (z-threshold) or of the supersolution quotient check (z-walk). Statuses unchanged (NODEMAP).
2. z-threshold uses `h-spatial (c)` and `s-rate (1)` at s = 12/13 with S = 4*3^54/(1-nu); both nodes are stated at s = 6/7 / admissible s of `s-remainder` (b). The report does not verify admissibility of X and D_L at s = 12/13 beyond the susceptibility S; left as the report has it (remark added for h-spatial).
3. In z-obstruction step 1.6 the figure 1.010685 for the product of 1.010689 with 2683139/2683147 is the writer's own arithmetic (correct, 1.0106860...); the statement uses only "> 1".
4. rank14.out also prints values at 11 and 11.05 (factors .949785 and .947081 with 2.544); they are in neither R nor V and are not used.
5. In-averaging (input) is "not verified against the source" in its own node; z-floor and z-retention (accepted) rest on it. Permitted by NODE_BRIEF3 rule 3 (input), reported.
6. Observation (point 3): the conditional hypothesis mu_SAW >= 2.683138 at 11.02 and z-walk (mu_SAW <= 2.683139) leave only [2.683138, 2.683139]; not written into any node.
7. Reserved letters used with other subscripts or in other type: `U_b`, `V_site` (z-retention), `k` (plain, z-retention (e)); the dictionary reserves U_d, V_d, k_d only. Left.
8. Rows 4.4 of the barrier command list and the surplus horizons have no row in the table; the correspondence of the table rows to methods (z-finite-time Reading (i)) is reasonable, not forced.

## Counts

Displays, formulas and tabulated numbers compared: about 420 (z-walk 12, z-threshold 62, z-obstruction 70, z-floor 40, z-retention 75, z-return-upper 25, z-table 25 table entries and 5 directions, z-finite-time 100 including the 15 + 28 table entries, z-open 8 quotations).
Corrections: A 0, B 2 (z-retention statement (e) "r >= 1"; z-open assertions), C 24 in nodes, reviews, dagrows and rename (z-walk 3, z-threshold 3, z-obstruction 4, z-floor 2 (variables), z-retention 3, z-return-upper 2, z-table 2, z-finite-time 2, reviews 5, dagrows 4 rows, rename 3 rows).
No A in any statement. After the corrections `nodes/test.sh z` prints COMPILED (43 pages, no missing character, no overfull box wider than 5 pt); `tools/dag.py check` reports no error and no note on a z row.
