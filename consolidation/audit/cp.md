# Audit of prefix cp (REPORT51, REVIEW51): perfect simulation at positive clock rate

Method. The eleven nodes `nodes/cp-*.tex`, the eleven records `reviews/cp-*.md`, `consolidation/rename/cp.md`, `consolidation/dagrows/cp.md` and the `cp-` rows of
`consolidation/NODEMAP.md` were compared with REPORT51 (240 lines) and REVIEW51 (226 lines), both read in full (line numbers below are those of the files).
The referee's files `review51_scratch/{directed.csv,audit_data.out,exact.out}` were read where a number depended on them. Every number of four digits or more in the nodes
was compared by a token script with REPORT51, REVIEW51 and those three files, and the reverse (five digits or more). Numbers of the nodes not in the sources: `0.015` (= b/J at lambda/J = 0.03, derived),
the radii `66,66,66,74` of the four matched fields (`directed.csv`), the digits `0.0102037023`, `0.0108914003` (`audit_data.out` line 3, truncated), the rest are token joins. Numbers of the sources not in the nodes:
`0.017285` (the sp-escape baseline, deliberately omitted), `1,671,849` (printed as `1{,}671{,}849`), `0.00073380` (token join), citation numbers. Every digit of the tables of
`cp-certificate` (e), (f), (d) and of `cp-numerics` parts 1 to 5 agrees with REVIEW51 lines 166 to 192 and REPORT51 lines 190 to 227, where the two differ the referee's form stands (only the paired table at 0.1J, handled in
the remark *Repair* of `cp-certificate`). I checked by hand: the width budget of `cp-balls` (f) (1/8 + 1/8 + 1/4 + 1/2 = 1 with the referee's K, Delta, w), the constant delta of `cp-minorisation` ((b H_*) (b/(2H_*)) = b^2/2), the ratio `(4J)^{m+1}/[J^m (t-4J)] < 1/4` of `cp-tilt` step 4
(t - 4J >= 1 + 4J + 4(4J)^{m+1}/J^m), the three-term sum 1/3 + 1/3 + 1/4 < 1 of `cp-plateau`, the exponent arithmetic of the remark *Supplied in transcription* of `cp-debias`, the stationarity of the refresh kernel of `cp-tilt` step 3,
and the two unitaries of `cp-minorisation` step 1 (`U = B^{1/2} W (Im W)^{-1/2}` has `U^*U = I` and `(Im W)^{-1/2} W B^{1/2}` has `X X^* = I`).

## The seven points of the brief

**(1) The remarks "Reading" and "Supplied in transcription" of cp-source, cp-tilt, cp-minorisation, cp-debias.** All were read against the sources, see the table "Supplied passages". None is new mathematics: each is
printed (line given) or routine algebra from printed identities; no change of the statements. The remark *Reading* of `cp-source` (d_Q read as the projected residual), of `cp-tilt` ("different laws"; "uniformly in the rest of the patch"
read for arbitrary real values) and of `cp-minorisation` (letters; |Re g| <= 1/b; "block coalescence") do not strengthen the statements.

**(2) cp-cylinder.** The explicit dwell vectors (l_o = s_1 + t - s_2, l_y = s_2 - s_1, l'_o = t; difference (s_2 - s_1)(delta_y - delta_o), squared norm 2(s_2 - s_1)^2) are routine and agree with REVIEW51 line 108, which prints the dwell
difference. The Plancherel computation that (b/pi) int ||G e_o||^2 dE = 1 is printed in REPORT51 line 153 ("of mass one by Plancherel") and REVIEW51 line 43 ("Its identity-detector total is one by unitarity"). No new mathematics.

**(3) Dependencies.**
- *cp-source a dependency of cp-tilt:* right. Proof step 2 of `cp-tilt` uses the source-direction residual test for a detector; REVIEW51 line 112: "use the pointwise source-direction residual test of section 2 on the finite patch, with ||r|| <= (2||C||/b) e^{-kappa L}". Head, dagrows and the citation in step 2 agree (`cp-balls, cp-source, mm-spatial`).
- *cp-sampler and mm-cutoffs under cp-numerics, not cp-certificate:* right. REVIEW51 line 220 (statement 6) assigns "mm-cutoffs (a) for the fixed-radius cost comparator" and "items 1-2 for the certificate and time-domain test"; the fixed-radius comparator and the four landing decisions are in `cp-numerics`
  (parts 4 and 2); the statements and proofs of `cp-certificate` use only `tn-endpoints`, `cp-balls`, `cp-source`.
- *ft-costs (c) and ft-positivity (a):* REPORT51 line 77 ("The bound from ft-costs (c) uses a half-plane entrance of norm J, recursively integrated k times"); REVIEW51 line 204 ("The factorial patch and Taylor enclosures are the deterministic parts of ft-costs (c), with the general finite-time entrance proof rederived in section 3") and line 216 ("Earlier nodes ft-costs (c) and ft-positivity (a) for the finite-time comparison, also rederived").
  What the node files state: `ft-costs` (c) items 1 and 6: for the benchmark squares L = 21, 48 at J|t| <= 6, 16 the cut error `4 sqrt2 T^{L+1}/(L+1)!` and the Taylor remainder `((4+9w)T)^{k+1}/(k+1)!` with the state-to-probability error `2 delta + delta^2`; `ft-positivity` (a): `P_10(t) <= 4 z^{22}/(11!)^2` (annealed, B_10). So the citations **do** name the same factorial estimate (the writer's remark "these do not match the node files" was wrong for `ft-costs` (c)), but only at those parameters and for the averaged escape.
  The proof of `cp-sampler` (steps 2 and 3, from REVIEW51 lines 72 to 83) proves the bound for every L >= 1, t >= 0 and every real field and uses neither node; `cp-debias` uses `cp-sampler` (b) only. They are comparisons, not dependencies. **Corrected:** the remark "Comparison, not a dependency" of `cp-sampler` now says exactly this; the Gaps paragraph of `reviews/cp-sampler.md` likewise.
- *mm-spatial (a), (c), (e), (f):* REPORT51 lines 33, 80, 82; REVIEW51 line 202. `mm-spatial` (a) display (2) is the exterior intensity `||G e_o||^2_ext = (1/b) u^* (Im S) u`; (e) display (6) is Plancherel (the identity detector has total mass one); (f) display (7) is the cost `(b^-3 + 2||C||^2 b^-5) w_1` (coupled mean error; the node rederives the pointwise form, REVIEW51 line 202); (c)(iii) is the shell recursion. All citations of `cp-balls` and `cp-tilt` name the right display. `cp-balls` cites them in its proof (a rederivation); head and dagrows list `mm-spatial`. Kept.
- *tn-cut (c):* REVIEW51 line 203 ("Only its scalar update is used as input for the chain calculation") and line 219 ("Earlier node tn-cut (c) for the scalar recursion"); `tn-cut` (c) states `g_new = (sigma v - z - J^2 g_old)^{-1}`, which is the report's `f_s(g)`. Kept in `cp-minorisation`.
- *tn-endpoints (a), (b):* `tn-endpoints` (a) is the 17-step envelope `U_1 + sum (U_{i+1} - U_i) e^{-a s_i}` (cited by `cp-certificate` (d), REVIEW51 lines 192, 206, 220); (b) has the rows 1 and 0.1 (`0.002323478`, `0.515253234`), the rows 0.3 (`fm-return` (f), contains `0.142633454`) and 0.03 are not in it, as REVIEW51 lines 187 to 190 say. REPORT51 line 227 writes "(a)" for the rows 1 and 0.1; the referee's "(b)" stands and is in the nodes.
- *mm-register:* `cp-cylinder` cites display (1) (weight `W_past (iJ)^k (-iJ)^{k'} w(D + d_f)`, `w(D) = exp(-sigma^2 ||D||^2/2)`): right. `mm-register` does not print the words "Lebesgue ordered-time convention" (the referee's phrase, REVIEW51 line 108); the node's remark *Reading* says so.
- All cited nodes are `accepted` or `checked` (`mm-spatial`, `mm-register`, `tn-cut` accepted; `tn-endpoints`, `mm-cutoffs` checked). For every node, the head, the dagrows row and the `\nref` citations of statement and proof agree (script: cp-balls {mm-spatial}; cp-source {cp-balls}; cp-sampler {}; cp-debias {cp-sampler}; cp-plateau {cp-balls}; cp-cylinder {mm-register}; cp-tilt {cp-balls, cp-source, mm-spatial}; cp-minorisation {cp-balls, tn-cut}; cp-certificate {tn-endpoints, cp-balls, cp-source}; cp-numerics {cp-certificate, cp-sampler, mm-cutoffs}; cp-open {}).

**(4) cp-certificate (status `checked`).** Written into `reviews/cp-certificate.md` (Verdict, Gaps, Checked) and into the remark *Check* of the node, from REVIEW51 lines 156 to 158, 164 to 183, 192:
*verified by the referee's own directed-rounding implementation* (C verifier plus Python driver; a finite recurrence different from the author's; exact rational rate; `a+b = 4`; sparse solves and updates checked with directed binary64 operations): all 50 archived stop intervals (the directed enclosure at the reported radius lies inside the archived interval and each archived interval has width <= 1e-3), "for these frozen inputs and every continuation"; the four matched fields at 0.1J (radii 66, 66, 66, 74, with the four open `B_11` values each enclosed to 1e-13) with the mean bracket `[0.0102037712, 0.0108913304]`;
*verified in exact rational arithmetic, not by directed rounding:* the envelope values at the four rates and the corollary `A_10(0.03J) <= 0.818338148` (exponentials bracketed by alternating Taylor degrees 23 and 24 at `a s_i/32`, 32nd power; the same upward billionth at all four rates); the exact Gaussian-rational Schur check and the plaquette (`5/9 + 73i/81`, `8/81`, `131/255 + 69i/85`);
*floating point only:* the centre and radius formulas of part (c) against a sparse solve (below `6.5e-14`), the fixed-energy matrix scans, the seeded rounding run.
*Not covered:* a different enclosure might have stopped earlier; the open `B_11` values at rates 1, 0.3, 0.03 (replayed within 5e-14, not directed), hence the per-field signs at those rates (0, 11, 2 positive cases) rest on the author's archived intervals (**corrected**: stated in (f) and in the remark *Check*); no sign for every field and no bound on the population patch bias (REVIEW51 line 183).
*Part (c), the disc cross-check:* it is REPORT51 section 7 step 3 (lines 173 to 177) and refereed in REVIEW51 section 7 step 3 (line 156: the referee derives it again and checks the centre and the two radius formulas, floating point for three seeds and rates, exact Gaussian-rational for the radius-one diamond and the plaquette). The NODEMAP row does not list it by name (it says "sections 7 and 8"), but it is inside the `from` column and refereed. Kept. The corollary at 0.03J is stated exactly as REVIEW51 line 220 states it.

**(5) Numbers.** Checked digit for digit (REVIEW51 form where the two differ):
- means `0.00001897(157)` (= `0.00001897 +- 0.00000157`), `0.002533(393)`, `0.02888(480)`, `0.10146(1218)` (= `0.10146 +- 0.01218`; REVIEW51 line 190 also prints `0.1015(122)`, the node prints both forms) at lambda/J = 1, 0.3, 0.1, 0.03 with 32, 12, 4, 2 fields: identical (REPORT51 lines 192 to 195, REVIEW51 lines 187 to 190);
- stopping radii 11 (1), 12 (5), 13 (8), 14 (12), 15 (5), 16 (1); 30 (3), 34 (4), 38 (4), 42 (1); 66 (3), 74 (1); 130 (2); maximum archived and directed widths `0.000994/0.0005050838431`, `0.000919/0.0009185718167`, `0.000969/0.0009684033784`, `0.000335/0.0003330826808`: identical;
- diameter bound `4 c^2 b^-3 (1 + b/(8J))^{-2(n-1)}` (and `4||Gamma||^2 b^-3 e^{-2 kappa (n-1)}`), gamma = `min(log 4, lambda/(2eJ))`, `a_j = (1 - e^{-gamma/2}) e^{-gamma j/2}`, (2) `(2 sqrt2 + 1)^2 4^{-L} + e^{-lambda(L+1)/(2eJ)}`, the tails `e^{-lambda(L+1)/(2eJ)} + (4 sqrt2 + 2) 2^{-L}` and the factor `(2L+1)^2 + 1`, `e_L(t) = min{2, 2 sqrt2 (Jt)^{L+1}/(L+1)!}`, `T_+ Delta_V + M_0 Delta_t`, `4 T_+ Delta_J`: identical;
- metric factor `||T||^2/(b^2 + ||T||^2)`, delta `(b^2/2) phi(|E| + J^2/b + 2H_*) phi(b + |E| + J^2/b)`: identical; acceptance `b^2 |G_xo|^2`, mean trials `1/(b^2 E|G_xo|^2)`, `s_0 = |z| + 1 + 8J + 4(4J)^{m+1}/J^m`, `g = J^m/(2t^{m+1})`, `rho = min(1, b^2 g/2)`, `p` of (10), `q = b^2 (g/2)^2 mu(I)`, `(pq)^n`: identical;
- reset decisions (ages 1.8094, 10.0047, 9.7110, 47.1555; outputs `(-1,3),(0,0),(2,-4),(0,0)`; radii 13, 38, 37, 140; 11, 66, 64, 354 slices; 498 operations; `9e-13`; `1.000001`; `0.0008358`; `1.002e-6`; `5e-7`), the matrix scans (37,37,37,38 / 52,48,49,49 / 66,66,67,69; the three diameter pairs; `6.5e-14`), the paired table, the cutoffs `0.000248979, 0.000255234, 0.000268123, 0.000284480` with a = 1.01, 0.715, 0.56, 0.355, 1,671,849 sites, radii 166 and 142, 520 and 99 s, the heat-bath values `0.07342 +- 0.00105`, `0.07270 +- 0.00155`, `0.06443 +- 0.00155`, `0.06477 +- 0.00130`: identical.
No number differs. The one change of mathematics found is a dropped hypothesis, not a number: see the table of `cp-balls` (d) (`b < J`).

**(6) cp-open (b).** The report does not call it open, but the sources do state the absences: REVIEW51 line 183 ("neither a sign for every field nor a quantitative bound on the population patch bias"), line 196 ("They yield no population cost guarantee or optimum"), REPORT51 line 207 ("the sign of a universal patch bias is not assumed"), line 235 ("Two draws at the slow rate are too few to estimate the tail of the work distribution").
So (b) is not deleted; the remark *Reading* (ii) now cites these lines and says the grouping is the transcriber's and the status `open` the owner's. Does not strengthen the statement.

**(7) Statuses and scope.** Heads, NODEMAP and dagrows agree: `cp-balls`, `cp-source`, `cp-sampler`, `cp-debias`, `cp-plateau`, `cp-cylinder`, `cp-tilt`, `cp-minorisation` accepted; `cp-certificate` checked; `cp-numerics` numerics; `cp-open` open.
No sampled number occurs in the statement of an accepted node. The only floating-point numbers in accepted statements: none (the constants of `cp-tilt` (d) are in physical units, "for instance J = 1", as REPORT51 line 136). `cp-certificate` (checked) holds the directed/rational enclosures and says that each is about the listed fields and every continuation, not the Gaussian mean ((e), (f) and the remark *Scope* (i)); `cp-balls` (f), `cp-source` are per-field enclosures (the statements say "for every real continuation of the one revealed field"; remark *Scope* (iii) says it is not an enclosure of the average).
Each accepted statement is one the referee judged CORRECT or CORRECT AFTER REPAIR (rows 1 to 5 of REVIEW51 lines 9 to 13) with the repair applied (`cp-balls` budget: remark *Repair* and (4); `cp-sampler` finite-bit repair (c); `cp-certificate` arithmetic wording). Row 5's FALSE (one-step minorisation) is stated as an obstruction, not as a minorisation.

## Supplied passages

| node, location | passage | printed (line) / routine / new | new mathematics? yes/no |
|---|---|---|---|
| cp-source, step 1.2 | projection `||Theta K phi|| <= ||phi||` of the Weyl disc | REVIEW51 line 64 ("The projected deviation is at most d"); routine | no |
| cp-source, step 2.1 | `(b/pi) 2K ||C||^2 e^{-2 kappa L}/b^4` from `||phi|| <= ||C|| 2 e^{-kappa L}/b` and n - 1 = L | the bound 2e^{-kappa L}/b is REVIEW51 line 66; the integral is routine algebra | no |
| cp-source, step 2.2 | `||C||^2 (4 m_2/K^2 + 4b/(pi K))/(4b^2)`; "m_2 independent of L >= 1 (all neighbours of o lie in D)" | REVIEW51 line 66 ("bounded by ||C||^2 times the identity-detector bound (4), uniform in L >= 1"); the factor 1/(4b^2) and the remark on m_2 routine | no |
| cp-debias, remark *Supplied* and step 3 | exponent arithmetic of the geometric index law (`c_1 + c_2`, `(1 + e^{-gamma}) e^{-gamma (j-1)} e^{gamma j/2}/(1 - e^{-gamma/2})`) | REVIEW51 line 89 ("the geometric index law with exponent gamma/2 gives a finite sum of second moments"); REPORT51 line 105; routine (verified) | no |
| cp-debias, (b) statement | `E[Z^2 | V] <= c(lambda, J, R)` uniform in the field | follows from (2), which is uniform in V; REVIEW51 line 89 states the error bound for every real continuation; the referee's statement 2 (line 216) says "under iid Gaussian disorder". Routine, left, see Unresolved | no |
| cp-debias, step 4 | `k >= 2 e M T` gives `(M T)^k/k! <= 2^{-k}`; state error `2^{-L-4}` | REVIEW51 line 89 prints `k = ceil(2eMT + L + 4)` and remainder `2^{-k}`; `k! >= (k/e)^k` routine | no |
| cp-tilt, remark *Supplied*, step 3 | refresh kernel `P(V, .) = w(V') mu(dV') + (1 - E w) delta_V` and `nu P = nu` | REVIEW51 line 112 prints the kernel in words and "stationary ... because acceptance regenerates exactly from the target law"; routine algebra (verified) | no |
| cp-tilt, step 2 | "acceptance uniform continuous, so a.s. not equal to `b^2|G_xo|^2`" | REVIEW51 line 112 ("The acceptance uniform is independent, so each trial finishes with finitely many queried sites almost surely"); routine | no |
| cp-tilt, step 4 | `vartheta - 4J >= 1 + 4J + 4(4J)^{m+1}/J^m`, ratio < 1/4; `E|G_xo|^2 >= (g/2)^2 mu_1(I)^n` | ratio and `g` printed (REVIEW51 line 118); the inequality is `vartheta >= s_0 - |z|` (line 118) minus 4J (verified); the lower bound: amplitude >= g/2 on `I^n` (line 118) and positive probability | no |
| cp-tilt, step 7 | chain from the Gram estimate to the second entry of the minimum in (3) | REVIEW51 line 127 prints the Gram bound, normaliser <= `b^{-2}(sigma^2|a|^2 + |h|^2)`; `(|a|^2 + |b|^2)/(sigma^2 |a|^2 + |b|^2) >= 1/max(1, sigma^2)` routine (verified) | no |
| cp-tilt, step 8 / remark *Supplied* | residual kernel `(K - p K(.|I))/(1 - p)` | REPORT51 line 144 ("otherwise sample the residual after subtracting p times that restriction"); routine | no |
| cp-minorisation, step 1 / remark *Supplied* | the two outer factors `(Im W)^{-1/2} W B^{1/2}`, `B^{1/2} W (Im W)^{-1/2}` are unitary; `p -> p/(b+p)` increasing | REVIEW51 line 143 ("the two outer factors including B^{1/2} are unitary by the two identities"; "by diagonalizing T Y T^*"); routine (verified) | no |
| cp-minorisation, step 3 | overlap of two normal densities of equal variance | printed: REPORT51 line 186 and REVIEW51 line 135 (`2 Phi(-J^2 |Re(g-g')|/(2 sigma))` "by splitting at their midpoint") | no |
| cp-minorisation, step 4.4 | product of the two density bounds and the area `b/(2 k_*)` gives delta | REVIEW51 line 137 ("Multiply the two density bounds and the rectangle area 2b/(4H_*)"); routine (verified) | no |
| cp-cylinder, step 1 | explicit dwell vectors of the ket and bra paths | REVIEW51 line 108 prints only the dwell difference; routine | no |
| cp-cylinder, step 4 | Plancherel: `(b/pi) int ||G e_o||^2 dE = 2b int e^{-2bt} ||e^{-itH} e_o||^2 dt = 1` | REPORT51 line 153 ("of mass one by Plancherel"), REVIEW51 lines 43, 110; routine | no |
| cp-plateau, step 3 | `(1/3 + 1/3 + 1/4) epsilon/|D| < epsilon/|D|` | the three contributions are printed (REVIEW51 line 102); the sum is routine | no |
| cp-balls, step 6 | weighted operator differs from M by <= b/2, so inverse <= 2/b | REVIEW51 line 35 ("The weighted inverses have norm at most 2/b"); routine | no |
| cp-balls, step (f).4 and 5 | sum over the mesh `(b/pi)(2K)(2w/b^3)`; widths `1/8 + 1/8 + 1/4 + 1/2` | REVIEW51 lines 45 to 60 (M, B, tail <= eps/2, `S_+ - S_- <= eps/8`); routine (verified) | no |
| cp-sampler, step 6 | `2 e_L(T) <= 4 sqrt2 (J T e/(L+1))^{L+1} <= 4 sqrt2 2^{-L-1}` | REVIEW51 line 87; routine | no |
| cp-sampler, statement "Model of computation" with (E1), (E2) | formalisation of "exact" | the content of REVIEW51 statement 2 (line 216: "the exact conditional law is the infinite-lattice Abel landing law, and the algorithm queries finitely many sites and finite input precision almost surely under the clock and uniform") and of line 85 ("zero residual error in law"); framing, not a claim beyond it | no |

## Per node

### cp-balls: corrected
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), (1), steps 1 to 3 | REPORT51 lines 29 to 35; REVIEW51 lines 19 to 26 | none (8j+4 bonds, relaxed class, load ball, `||M^{-1}|| <= 1/b`) | - | - |
| (b), (2), steps 4.1 to 4.5 | REPORT51 lines 37 to 42; REVIEW51 lines 28 to 33 | none; the port "a subspace of layer 1, any coordinate restriction of norm <= 1" and the stack "layers 1, ..., n" (statement layers are indexed from 0) are the transcriber's indexing of "restriction to the inner port" | C | left, see Unresolved |
| (c), step 5 | REPORT51 lines 42, 48; REVIEW51 line 33 | none | - | - |
| (d), (3), step 6 | REPORT51 lines 44 to 48; REVIEW51 line 39 | statement: "There is no one-step Euclidean contraction: for a scalar matching row at resonance `|f'(0)| = J^2/b^2`", without the hypothesis `b < J` that REVIEW51 line 39 writes ("would already fail at scalar resonance for b < J", `J^2/b^2 > 1`); the proof step 6 had it | A | corrected: "when `b < J` ... `= J^2/b^2 > 1`" |
| (e), step 7 | REPORT51 line 50; REVIEW51 line 41 | none | - | - |
| (f), (4), steps 8.1 to 8.5 | REPORT51 lines 52 to 58; REVIEW51 lines 43 to 60 | none: the referee's K, Delta <= pi b^2 eps/(32 K), w <= pi b^2 eps/(32 K), endpoints `S_- - M - B`, `S_+ + M + B + 4m_2/K^2 + 4b/(pi K)` | - | - |
| remark Repair | REVIEW51 line 45 | the printed budget (mesh `pi b^2 eps/(8K)`, w = `pi b^2 eps/(16K)`, tail eps/2, midpoint eps/4, load eps/4) quoted correctly | - | - |
| dependencies | head `mm-spatial`; dagrows `mm-spatial`; cited in proof steps 1, 7, 8 | agree | - | - |
| review record | REVIEW51 lines 9, 17 to 60, 202, 215 | quotes right (sections, not line numbers) | - | - |

### cp-source: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a), (1) | REPORT51 lines 62 to 66; REVIEW51 line 64 | none (`p_D + d_Q^2`, `(...)_+^2`, `d_Q = d` for `L >= 2R` and for open squares of radius >= R) | - | - |
| statement (b), steps 5 | REVIEW51 line 66 | none; explicit estimates are routine (table of supplied passages) | C | left (not new) |
| step 2.2 | "display (4) of the report" | a display of the report cited in a node proof; `cp-balls` has the tail inside the step (f).2.3, not as a numbered display | C | left, see Unresolved |
| dependencies | head `cp-balls`; cited in proof steps 2 and 5 | agree | - | - |

### cp-sampler: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1), (2), tails, finite-bit part (c) | REPORT51 lines 70 to 91, display (6), (7); REVIEW51 lines 70 to 87 | none | - | - |
| remark Comparison, not a dependency | REVIEW51 lines 204, 216 | said that the part (c) of `ft-costs` is a cubature and that the correspondence "is not settled"; (c) items 1 and 6 state the same factorial cut bound and Taylor remainder at the benchmark parameters, `ft-positivity` (a) the annealed `P_10` bound | C | corrected (see point 3) |
| dependencies | head none; no `\nref` | agree | - | - |
| review record | REVIEW51 lines 10, 72 to 87, 216 | Gaps paragraph rewritten (ft-costs, ft-positivity) | C | corrected |

### cp-debias: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (1), (b), (2), (c) | REPORT51 lines 93 to 105, 213; REVIEW51 lines 89, 160 | none | - | - |
| statement (b): `E[Z^2|V] <= c` uniform in V | REVIEW51 line 216 ("under iid Gaussian disorder") | stronger-looking than the referee's wording, but a one-line consequence of the field-uniform (2) | C | left, see Unresolved |
| review record, section Checked | REVIEW51 line 89 | "weighted Cauchy-Schwarz bound on the expected work": the referee uses weighted Cauchy-Schwarz for the summability of `E|Delta_j|`, the work bound separately | C | corrected |
| dependencies | head `cp-sampler`; cited in statement and proof | agree | - | - |

### cp-plateau: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (c), steps 1 to 4 | REPORT51 lines 109 to 119; REVIEW51 lines 93 to 104 | none (`M_b`, `delta = b epsilon/(4|D|)`, `epsilon/(3|D|)`, Cauchy-Schwarz, `q_n`) | - | - |
| remark Scope (iii) | REVIEW51 line 102 | "The report states that the search for a finite witness is effective" is the referee's sentence (and REPORT51 line 117) | C | left |
| dependencies | head `cp-balls`; cited in statement and proof | agree | - | - |

### cp-cylinder: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (c), steps 1 to 4 | REPORT51 line 123; REVIEW51 lines 108, 110 | none; supplied passages routine or printed | - | - |
| dependencies | head `mm-register`; display (1) cited | agree | - | - |

### cp-tilt: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) to (e), displays (1), (2), (3) | REPORT51 lines 125 to 153, displays (9), (10), (11); REVIEW51 lines 112 to 131 | none (`p`, `q`, `s_0`, `g`, `rho`, `D_0`, envelope, `1 + s^2`, `(pq)^n`, `I_d`) | - | - |
| remark Supplied, Reading | see table above | routine / printed | - | - |
| review record, Checked | REVIEW51 lines 112 to 131 | step numbers of the referee wrong ("conditional (9) with its integral (steps 3 and 5)", "(pq)^n (step 4)", "resolvent identity of step 6"): step 3 is the Schur deletion and (9), step 4 the constant-field amplitude, step 5 the Gram bound and the two-sweep block, step 6 the integral `I_d` | C | corrected |
| dependencies | head `cp-balls, cp-source, mm-spatial`; proof cites all three | agree | - | - |

### cp-minorisation: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (c)(i), (c)(ii), (1) | REPORT51 lines 156 to 165; REVIEW51 lines 135 to 143 | none; `delta` identical; the range `|Re g| <= 1/b`, `Im g <= 1/b` is read (remark Reading ii) and is weaker than `|Re g| <= 1/(2b)` | - | - |
| dependencies | head `cp-balls, tn-cut`; statement cites both | agree | - | - |

### cp-certificate: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (1), (2), c = 1, 4, 4 | REPORT51 lines 169 to 171; REVIEW51 lines 147 to 154 | none | - | - |
| (c) | REPORT51 lines 173 to 177; REVIEW51 line 156 | none (part is in the sources and refereed; not named in the NODEMAP row) | - | - |
| (d) table | REVIEW51 lines 187 to 192 | none | - | - |
| (e), (f) | REVIEW51 lines 158, 164 to 183 | none in digits; the sentence on the per-field signs at the other rates had no indication that the open `B_11` values at 1, 0.3, 0.03 were not enclosed by the directed arithmetic | B | corrected (parenthesis in (f), sentence in the remark Check) |
| review record | REVIEW51 lines 156 to 158, 164 to 183, 192 | the Verdict and Checked said the exact rational evaluation was "reproduced with directed rounding"; it is exact rational arithmetic with Taylor brackets; the Gaps did not say what was not covered | B | corrected |
| dependencies | head `tn-endpoints, cp-balls, cp-source`; cited in statement and proof | agree | - | - |

### cp-numerics: faithful
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| parts 1 to 5, all tables | REPORT51 lines 188 to 227; REVIEW51 lines 164 to 198 | none (every digit compared) | - | - |
| status, labels | | every number labelled sampled or floating point; nothing certified | - | - |
| dependencies | head `cp-certificate, cp-sampler, mm-cutoffs`; cited in statement | agree; `cp-debias` (c), `cp-tilt`, `tn-endpoints` (b), `fm-return` (f) are cited by `\texttt` as comparisons or descriptions | C | left, see Unresolved |

### cp-open: corrected
| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a), (c), (d) | REPORT51 lines 193, 261, 266, 235; REVIEW51 row 7 | none | - | - |
| (b) and remark Reading (ii) | REVIEW51 lines 183, 196; REPORT51 lines 207, 235 | (b) was described as the transcriber's summary of an absence the report "does not state"; the sources state the absences in these lines | C | corrected (lines added; kept) |

## Unresolved

1. `cp-balls` (b): the stack "layers 1, ..., n" and the port "a subspace of layer 1" against the layers `j = 0, 1, 2, ...` of the statement, and `cp-source` step 2.1 which takes `n - 1 = L` for a diamond of radius `L` (root layer 0). The sources say "the inner port" (REPORT51 line 37) and use `n - 1` as the exponent of `n` revealed layers; the two indexings agree if the root layer is the first layer of the stack. Left; consider "layer 0" in (b).
2. `cp-source` step 2.2 cites "display (4) of the report" and the tail inside `cp-balls` (f); the node ids of the rename table give display (4) of `cp-balls` as the budget, not the tail. Left (reference only).
3. `cp-debias` (b): "for every real field ... `E[Z^2 | V] <= c(lambda, J, R)` uniform in V" is stated for every real field, the referee's statement 2 for iid Gaussian disorder. It is a direct consequence of the field-uniform bound (2) and of the arithmetic in the remark; left. If the owner wants the referee's words, delete "for every real field".
4. `cp-certificate` (f): the per-field sign counts `0, 11, 4, 2` are the referee's sentence (REVIEW51 line 183) about the author's archived intervals; the directed enclosures cover the four matched fields at 0.1J only. Now stated so; if the owner wants the checked statement narrower, delete the counts at rates 1, 0.3, 0.03.
5. `cp-numerics` cites `cp-debias` (c), `cp-tilt` (1), (d) by `\texttt`, not `\nref`; these are descriptions of what was run, not proofs. Left.
6. `cp-minorisation` (b) for an infinite row: the referee's proof is a sketch ("measurable, for instance by regularizing inverse evaluation on its range using bounded functions of f^* f"), transcribed as such. Left.

## Counts

Displays, tables and constants compared: 105 (displays (1) to (11) of REPORT51 and their referee forms: 17; formulas of the statements and proofs: 54; table cells and constants of the numerical parts: 34, compared by token script and by eye).
Corrections: severity A 1 (`cp-balls` (d), `b < J`); severity B 2 (`cp-certificate` (f) qualifier, `reviews/cp-certificate.md`); severity C 5 (`cp-sampler` remark and review record, `cp-open` Reading, `reviews/cp-tilt.md`, `reviews/cp-debias.md`).
Left: 6 cases (Unresolved), all C except item 4 (B).
`nodes/test.sh cp`: COMPILED, 45 pages, no overfull box wider than 5 pt, no missing characters. `tools/dag.py check`: no error on a `cp-` row (the remaining errors are the `rp-*` rows of another agent). `dagrows/cp.md` not changed, so `assemble` was not run.

## Owner's decisions (2026-12-05)

1. **The severity-A correction stands** (cp-balls (d): the hypothesis b < J restored, as REVIEW51 line 39).
2. **cp-certificate (f), the sign counts.** The statement of a `checked` node now holds only what the referee's
   directed arithmetic covers: the four matched fields at 0.1J. The sentence about the per-field signs at the
   rates 1, 0.3, 0.03 (the referee's remark on the author's archived intervals, REVIEW51 line 183) is moved to
   the remark "Not refereed." of the node. Nothing is added.
3. **ft-costs (c), ft-positivity (a)** are comparisons of cp-sampler, as the audit found (the proof is for every
   radius and every real field and uses neither).
4. **cp-balls (b), the index of the first layer** and **cp-source step 2.2, "display (4) of the report"**: left;
   the two indexings agree when the root layer is the first layer of the stack.
5. **cp-debias (b), "for every real field".** Left: it follows from the field-uniform bound (2), which the
   referee checked; the review record quotes the referee's own wording.
6. **cp-minorisation (b), infinite row.** Left as the referee's argument, which is the refereed source; the
   node says that the measurability step is given as the referee gives it.
7. **cp-open (b)** stays, as a marked reading with the supporting lines.
8. **NODEMAP.** The row of cp-certificate does not name part (c), the disc cross-check (REPORT51 section 7 step 3,
   refereed at REVIEW51 line 156); the node is right.

The audit's table of supplied passages has no entry of new mathematics. No supplemental referee pass is
commissioned for this prefix.
