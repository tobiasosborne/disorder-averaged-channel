# Audit of prefix tt (REPORT48, REVIEW48): radial Schmidt profile and tensor-train certificate

Method. The seven nodes `nodes/tt-*.tex`, the seven records `reviews/tt-*.md`, `consolidation/rename/tt.md`,
`consolidation/dagrows/tt.md` and the `tt-` rows of `consolidation/NODEMAP.md` were compared with REPORT48 (205 lines) and
REVIEW48 (144 lines), both read in full (line numbers are those of the Read tool). The five "Statements eligible for the record"
(REVIEW48 lines 134 to 142) were compared item by item with the node statements. Every number of three digits or more in the nodes was
compared by a token script with REPORT48, REVIEW48, `review48_scratch/*.out` and `review48_scratch/snake.csv`, and the reverse
(four digits or more). Numbers of the nodes not in these sources: none that is not a token artefact (`4.730`, `14151718`, `4.7678`,
`0002309` are joins of neighbouring tokens). Numbers of the sources not in the nodes: `0.009999983` (the width of the earlier witness,
REVIEW48 line 79; omitted from the item 4 table of `tt-numerics`, harmless), `0.018` (REPORT48 line 159), the other artefacts of line
joins. Scripts and files read: `review48_scratch/exact.py`, `exact.out`, `witness.out`, `spectrum.out`, `snake.csv`,
`radial15_stable.csv`. I recomputed, independently of `exact.py` (Python, exact fractions): for `T = 47/10, 6, 7, 8` the first `L >= 10` with
`8T^{2L-8}/(2L-8)! < 1/1000` and the charges (14, 15, 17, 18; the four charges identical to the nodes); for `T = 4.7, 6, 8` the first
radii `r = 30, 37, 48` with `1024^2 A_r(T) <= 1` and the two ratios at `r-1` and `r` (1.81937/0.16728, 2.00220/0.19967,
1.34051/0.14293); the degree thresholds `331, 532, 937`; `2E+E^2 = 73809/16777216` at `E = 9/4096` and `1025/262144` at `E = 1/512`;
the cubic term `w/6`, the threshold `w/(4 D_4^4)` from `w z^3/6 > (2/3) D_4^4 z^4` and the Taylor constant `16 D_4^4/24`; the
entropy list example (entropy `H_2(a) + a log M`, tail `a(1-(k-1)/M)`, `k >= 1 + M/2` at `a/2`); `36,992,000,000 = 16(170*100)^2 * 8`;
`(5/4)^r/5 < 1` iff `r <= 7`; `1/512 + 1/4096 = 9/4096`.

## The points of the brief

**(1) Statements.** The five statements of REVIEW48 were compared with `tt-certificate`, `tt-patch`, `tt-diamond`, `tt-ranks`,
`tt-vacuum`. Result: identical in every constant, exponent, direction and range, no discrepancy of severity A.

- tt-certificate (REVIEW48 line 134 and step 2, lines 24 to 28): the full defect `h_{i,j} = ||b_{i,j+1} - (delta_i/(j+1)) G b_{i,j}||`, `0 <= j <= m`,
  `b_{i,m+1} = 0`: identical (node Setting). Initial discrepancy, jump norms `||p_{i+1}(0) - p_i(1)||`, `sum_j h_{i,j}` on completed cells,
  `sum_j theta^{j+1} h_{i,j}` on the current cell, "at a junction use the jump if evaluating the right-hand state": node (a), `theta_i = 1` on completed
  cells enters as the sum of (1) over `i < n` with no power of `theta`: identical. Split `h_{i,j} <= a_{i,j} + d_{i,j}` (`j < m`), `h_{i,m} <= c_i + d_{i,m}`
  (node (b)); support hypothesis and "otherwise (1) can omit `Theta_i G (1 - Theta_i) b_{i,j}`": present. Escape charge `2||Qp||E + E^2` and
  `(1 + ||p||)E` (node (d)). Coupling floor `2 delta_i ||b_{i,j}|| / [C(j+1)]`, added once, `theta^{j+1}` on a partial cell, isqrt rule,
  upward roots, charge automaton `0, 1, overflow` (node (e)): identical. "No implemented exact tensor-train witness is claimed" and "A patch-only
  residual requires a separate patch probability charge": both are in the statement (last paragraph and (d)). The missing-hop and top-level squares of
  step 3 (lines 30): identical, including multiplicity two at corners and four at `L = 0`.
- tt-patch (line 136): `8 z^{2L-R+2}/(2L-R+2)!`, `L >= R >= 0`, "samplewise and after Gaussian averaging", radii 15, 17, 18 at `R = 10` through 6, 7, 8, radius 14
  through 4.7: identical. The three charges `102036672/108919435625`, `27368747340080916343/146972106824564736000000`,
  `4611686018427387904/9086380738369043484375` equal REVIEW48 line 46 and `exact.out` lines 2 to 5. **The charge at 4.7**
  (`2766668711962335809450748011342401/30411275102208000000000000000000000000`, `L = 14`) is `exact.out` line 1 character by character, and equals
  my recomputation; the previous charge at `L = 13` (`1252453015827223091648143056289/800296713216000000000000000000000`, about `1.565e-3`) exceeds
  `1/1000`. The remark *Check* quotes the previous-radius charges of `exact.out` correctly.
- tt-diamond (line 138): `A_r = min{4 5^r z^{2r+2}, 5(2z)^{2r+2}}/((r+1)!)^2` written `\mathsf A_r` (node (1)); squared distance `<= A_r` uncapped (a); squared Schmidt
  tail `<= min(1, A_r)` (b); uniform in disorder and volume (c); radii 30, 37, 48, vector error `<= 1/1024` through 4.7, 6, 8 (d); the ratios
  `(1.81937, 0.16728), (2.00220, 0.19967), (1.34051, 0.14293)` in step `<1>6` are those of line 71 and of `exact.out`; the exact test
  `5 * 1024^2 (2T)^{2r+2} <= ((r+1)!)^2` is line 71. The branch crossing (first branch smaller for `r <= 7`, second for `r >= 8`, ratio `(5/4)^r/5`) is line 57.
- tt-ranks (line 140): degrees `< 331, < 532, < 937`; joint error `1/512`; cap `(N_s + 1) C(N_s + d - 1, d - 1)`, "the smaller of the two such dimensions";
  further `1/4096`; `E = 9/4096`; `2E + E^2 = 73809/16777216 < 0.005`: identical. The sentences "a sufficient count, far above the ranks sought numerically" (REPORT48 line 105)
  and "This cap is effective but is not a measured cost" (REVIEW48 line 73) are in the statement (last italic sentence): it says far above the numerical ranks, no measured
  inner rank, no necessary rank, no growth law.
- tt-vacuum (line 142): the entry `<u_y, rho_ext u_0>` with `u_y` as bra and `u_0` as ket equals `i w z^3 / 6 + O(z^4)`: identical, bra and ket as the referee states them.
  I recomputed the sign: the third-order amplitude of `u_y` is `((-i z)^3/3!) * (-1) w (-1) = i w z^3/6`, times the conjugate vacuum amplitude `1 + O(z^2)`. Examples: Bell pair (c) and
  doubled legs (d) with `C_{ij} = delta_{ij}` (rank `D^2`) against `C_{ij} = 1` (rank one), `D >= 2`, outer ends select index 1, `C_{11} = 1`: identical. Tail test (e): identical.
  The tail test in the statement is stated for both directions (necessary rank and sufficient rank): present.

**(2) Scope sentences in the statements.** tt-certificate: both sentences are in the statement (last paragraph). tt-ranks: present (see above). tt-vacuum: the headings of (c) and (d)
say "does not determine", but the statement had no sentence saying that the full ring spectrum alone fixes neither the allocation nor the angular ranks, as REVIEW48 line 142 does:
**added** at the end of (d) (B, corrected; see the table).

**(3) tt-numerics.** No proof environment (a `statement` of items and tables and five remarks; checked). Every item carries its label (floating point or sampled). Compared with the sources:
item 1 (three distances, `check_tt.py`), item 2 (six rows of the REPORT48 table; the referee's digits `0.000460015`, `0.0000154812`, `0.00000969708`, `0.00158777`, `0.00151461`, 16,648/25,172, `0.00535`,
`(0.0122079242 + 0.0000129154)^2`, `0.000146672`, `6.26e-7`), item 3 (radial first mesh point 1/8: `3.39454`, `3.39999`; at 6: rank 8, 33,798, `543.5531`, `557.3285`, `3.2142e-41`, about 310,615;
snake at 6: rank 12, 689,400, `414.9674`, `446.7343`, `7.4868`, `4.71647e-9`, about 199,572; `4.59e58`; the multiplier identity; `(4 + 2 w sqrt 14)/8 < sqrt 8`; the 37 GB shape), item 4 (the four rows exactly as REVIEW48 lines 82 to 86, the endpoints
`0.011817435` and `0.009961368`, the "Repair" remark), item 5 (allowance table, rank table, brackets 17-18, 17-18, `10^-9` no sufficient rank, z = 1 ranks 6,16,18,13 with brackets 6-6, 16-17, 17-18, 12-14, entropy `1.99649`, clipping `0.000464`,
`73, 62, 35, 16 -> 72, 59, 32, 11`, partial-SVD warnings), item 6 (`n-exp3`: 3.505, 49 and 100, 2.828, 128 and 48 fields), item 7 (the five rows, 32 and 48 fields, seeds 480015 and 480021, `0.00181177 +- 0.00019638`, `0.00170907 +- 0.00013484`):
all identical. The referee's reference rank lists at 0.5 (`4,6,3,2,1,1,1,1`; `6,18,17,14,5,2,1,1`; `8,49,73,62,35,16,2,1`) are the three rank columns of the table of item 5. **Snake at the first mesh point**:
`snake.csv` row `time = 0.25`: `compression = 0.7000396771561855`, `state_bound = 0.8738243920266798`; row `time = 0.5`: `11.812272025530687`, `12.220873227281151`; row `time = 6.0`: rank 12, 689,400,
`414.9673985891466`, `446.7343493364824`, escape `4.716469e-09`, projected bound `199571.64`: all equal to the remark *Supplied in transcription* and to REVIEW48 at 6. The sentence "They are below one at z = 0.25, unlike the radial run"
is true of the file (0.70 and 0.87). The same check of `radial15_stable.csv` (row 0.125: `3.3945444739961266`, `3.399985868352064`; row 6: 8, 33,798, `543.5531`, `557.3285`, `310615.09`) agrees. The snake file is the replay with the current charge-one detector (REVIEW48 line 96),
and the remark says so; it says nothing that the file does not. Two statements of the node are the transcriber's inferences, and were reworded (see the table): the identification of REPORT48's `1.20e-4` with the referee's sum `0.00011914845` (which rounds to `1.19e-4`), and the
identification of "this estimated E" with that sum.

**(4) Supplied passages and readings.** Table below.

**(5) Statuses.** REVIEW48 line 124: "`python3 -B "$D/exact.py"` independently scans the factorial inequalities with rational arithmetic, counts shell incidences and maximal Gram row sums through 48, and applies the Hamiltonian three times using **monic** Hermites. ... See `exact.out`.";
line 132: "A checked constant is an exact comparison in the accompanying integer/rational script."; line 46: "the integer comparisons with every smaller allowed radius are in the independent script"; line 73 and statement 4: the degree test.
- tt-patch: referee recomputed exactly (`exact.py`, `exact.out`) the radii 14, 15, 17, 18 and the four charges: verified above. `reviews/tt-patch.md` says it (section Checked) and says what was not recomputed (the half-plane and two-crossing inequalities). OK.
- tt-diamond: referee recomputed exactly the radii 30, 37, 48 (both branches at every smaller radius), the incidence counts and Gram row maxima for `r = 0..48`, and `beta_r(1/2)`, `r = 0..7`: verified (`exact.out` lines 2, 4, 7, 8 to 17). `reviews/tt-diamond.md` says it and says that the entrance recursions and the Duhamel and projection steps were not recomputed. OK.
- tt-ranks: referee recomputed exactly the degree thresholds 331, 532, 937 (`exact.out` lines 2, 4, 7), the denominators of step 3, and `73809/16777216`, `1025/262144` (last line). `reviews/tt-ranks.md` says it and says that (1), the bound `(wz)^j/sqrt(j!)` and any rank were not recomputed. OK.
- tt-vacuum: the referee reproduced exactly one identity: the third-order coefficient, `2309/1000` at power 3 and `2309/6000` after `1/6`, at `w = 2309/1000` only (`exact.out`; the script asserts the value `w`). The statement is for general `w > 0`, with the `D_4` interval and the entry's `O(z^4)`; these, the PEPS statements and the tail test were audited analytically. `reviews/tt-vacuum.md` says exactly that ("Not recomputed: the general-w value, the remainder bound ..."). I leave `checked` to the owner; it rests on the exact reproduction of the cubic coefficient at the benchmark.
- tt-certificate: `accepted`; the review record says that nothing was recomputed (`Checked: none`) and that the outputs of `exact_cutoffs.py` and `check_tt.py` reproduced byte for byte concern `tt-numerics`. OK.
- tt-open: no proof environment (a `statement` only, as the other `*-open` nodes); the odds are labelled "Author's subjective odds" and the referee's "opinions".
- tt-numerics: status `numerics`; checked above.

**(6) Rule 10.**
- tt-certificate: head `dictionary`, no `\nref` anywhere. `ft-certificate` (a), (b) is named three times in the proof and remarks as "the representation argument of `ft-certificate` (a)"; REVIEW48 line 22 says the preceding proof works for arbitrary `w > 0`, and statement 1 (line 134) says "the arbitrary-coefficient/jump proof and general positive-w domain argument are given here". Step `<1>1` states the argument (self-adjointness of multiplication by `v_x`, `||A|| <= 4`, bounded-perturbation series with terms `(4u)^k/k!`, finite branching) and every later step uses only these facts. The one sentence that leans on the earlier node is "Consequently the squared norm of a spatial projection of `psi` equals the averaged site probability", the identification of the fibre evolution with the averaged wave, which REPORT48 and REVIEW48 both attribute to `ft-certificate` (a). It is a parenthetical attribution (`\texttt`), as in the sources. **Decision: dependency `dictionary` kept; the proof is as self-contained as the referee's; flagged to the owner (Unresolved 1).**
- tt-patch: head `dictionary`, no `\nref`. Step `<1>1` proves the half-plane entrance in full (compression, unitarity of the decoupled half-plane dynamics for unbounded diagonal, Duhamel, iteration, the face estimate); `ft-positivity` (a) and `ft-costs` (c) occur only in the remark *Comparison*. No step uses them. Self-contained. Kept.
- tt-diamond: head `\nref{tt-certificate}, \nref{tt-patch}`; matches the `\nref` in statement and proof: `tt-certificate` in the Setting and in step `<1>1` (unitarity and self-adjointness on `Dom V`, the Hermite form of the generator), `tt-patch` in step `<1>3` (the compression and forced-Duhamel entrance argument, initial data vanishing, partial translation). Dagrows row: same list. Both are `accepted`/`checked`.
- tt-ranks: head `tt-certificate, tt-patch, tt-diamond`; used in step `<1>1` (`tt-diamond` (1), (d)), step `<2>1` (`tt-certificate` step `<1>1`), step `<2>2` (`tt-patch` step `<1>1`). The `\nref` in the statement and proof are exactly these three. The remark *Per-round budgets* cites `tt-certificate` and `tt-patch` (remarks, not dependencies). **`tn-certificate` (d)**: REVIEW48 (statement 4, "Dependencies: statement 3 and `tn-certificate` (d)", and line 73 "This is already `tn-certificate` (d)") names it. In the node, steps `<2>1` to `<2>3` derive the bound `f_j <= w sqrt(j) \int f_{j-1}`, `f_j <= (wz)^j / sqrt(j!)` and the boundary term `(wz)^d/sqrt(d!)` from the generator, citing only `tt-certificate` and `tt-patch` (the referee: "This proof uses only a finite trial for the forcing estimate"). No step takes a result from `tn-certificate`. **Decision: comparison, as the transcriber made it** (remark *Comparison*). (`tn-certificate` and `ft-certificate` are both `accepted` in `dag.md`, so adding either as a dependency would be admissible.)
- tt-vacuum: head `\nref{tt-certificate}`: used in step `<1>1` (finite Hermite vectors lie in the domain of every finite power) and the Setting. The statement (a) contained a second `\nref{tt-diamond}` in the clause "even when an exterior-vacuum product is a good approximation": not in the head and not used by the proof: **corrected** (see the table; the clause now refers to the remark *Scope*, which cites `tt-diamond`).
- tt-open: head lists six nodes, all cited by `\nref` in the statement. The other open nodes of the fourth campaign do the same: `fm-open` (head six `fm-` nodes, all `\nref`ed in the statement and the remarks), `fc-open` (eight nodes, `dictionary`), `cg-open` (five), `mm-open` (five), `sp-open` (five, plus three more in remarks), and `tn-open` (three). So `tt-open` is consistent with them and with the dagrows row; I leave it unchanged. (If the owner prefers the strict reading of rule 10, all the `*-open` nodes would change together.)
- Statuses: `tt-diamond` depends on `tt-certificate` (accepted) and `tt-patch` (checked); `tt-ranks` on these two and `tt-diamond` (checked); `tt-vacuum` on `tt-certificate`. All are accepted or checked in NODEMAP and `dag.md`. `tools/dag.py check` reports no error for a `tt-` row (the errors of the run are the `cp-` rows being written by another agent).
- Dagrows: the dependency lists of the seven rows equal the heads; the one-line statements agree with the nodes. Word counts of the statements: 55, 12, 52, 61, 69, 61, 45; the brief says at most 60. `tt-ranks` (61), `tt-vacuum` (69) and `tt-numerics` (61) exceed it by one, nine and one words (left, owner's call; the extra words carry the constants).

**(7) Rule 1 against `dictionary-body.tex`.** Reserved list (lines 276 to 280): `J, sigma, h, ell, M, rho, v_x, o, A, H, tilde H, E, Prob, t, T, tau, xi, d, R, p_t, pbar_T, Pi, P_R, Q_d, f_d, T_f, U_d, V_d, k_d, C_d, F, base, r_pm, lambda(tau), kappa(tau), Sp, treepoly, tps, Q^A_d, r^A, r^A_0`.
- `h_{i,j}` (tt-certificate): the dictionary's `h = J/sigma`. Used with two subscripts for the referee's full defect and defined in the statement; the units line of the node says `delta_i` is not `h`; the rename table records it under "Reserved letters that could not be avoided". The two readings cannot meet in one formula (`h` without subscripts does not occur in the node). Accept; for the owner: it would be cleaner to write `\mathsf h_{i,j}`, but the referee's letter is `h_{i,j}`. Left.
- `T` as a horizon (tt-patch, tt-diamond, tt-ranks): the dictionary's `T` without subscript is the time window. Each node says in its units line that it is a horizon (as the `ft`, `fc` nodes do). Accept.
- `E = 9/4096` (tt-ranks): `E` is not a reserved letter, only `\E` the expectation and an energy elsewhere; the number is local and the rename table says so. In tt-certificate the state error is `\mathfrak E`. Accept.
- `\mathsf A_r` (tt-diamond): the dictionary's `A` is the adjacency; `\mathsf A_r` is a different letter and the units line says so. `\mathsf d`, `\mathsf d_{i,j}`, `\mathsf D_x`, `\mathsf D_{\max}`, `\mathsf d_{\mathrm p}`, `\mathsf M`, `\mathsf C`, `\mathsf O`, `\mathsf V`, `\mathfrak t_k`, `\varrho_{\mathrm{ext}}`, `\mathsf H_2`: sans-serif or fraktur letters, different from the reserved ones. Accept.
- `R` as a general detector radius `L >= R >= 0` (tt-patch), not tied to `R = d - 1`: same use as the `ft` nodes. `D` as the gauge phase in tt-certificate and as the block `D_c` in the remark *Compression and streamed products* (the same node, two meanings; not a reserved letter): left (C), the blocks are the report's `D_c` and the remark is conditional. `D_4` and `D_e` in tt-vacuum are local. `\Lambda_r` (diamond): the dictionary uses `\Lambda` for `lambda_max(Gamma)` in chain nodes, a local letter there, so no clash in the reserved list. `p` as the stored polynomial is written `\mathsf p`; `\Pi_1` is written `\Xi_1`. No other clash found.

## What I corrected

| file | place | before | after | source | sev. |
|---|---|---|---|---|---|
| `nodes/tt-certificate.tex` | remark *Scope*, second sentence | "REPORT48 \S4 states that an enclosure beyond z = 4.700 would require freezing ..." | "REPORT48 \S3.1 step <1>5 states ..." | REPORT48 line 58 (the sentence is at the end of step 5 of 3.1; section 4 does not contain it) | C |
| `nodes/tt-certificate.tex` | remark *Comparison*, "the general positive-w domain argument is given in step <1>1 (REVIEW48 step 6)" | "(REVIEW48 step 6)" | "(REVIEW48 step 1: 'The preceding proof works for arbitrary w > 0'; step 6 for the identity-norm argument)" | REVIEW48 line 22 (domain argument) and line 38 (identity-norm argument) | C |
| `nodes/tt-diamond.tex` | step <1>1, end | "the exterior vacuum is unchanged by the evolution with the cut links removed (step <1>3)" | "(step <1>4, substep <2>1)" | step <1>3 of the node is the entrance recursion; the vacuum statement is in <1>4 <2>1 (REVIEW48 line 52) | C |
| `nodes/tt-vacuum.tex` | statement (a), last sentence | "... is a good approximation (\nref{tt-diamond})." | "... (see the remark *Scope*)." and the remark *Scope* now begins with a sentence naming `tt-diamond` (as a `\texttt`) | rule 10 (a `\nref` in the statement that the proof does not use; head lists only `tt-certificate`) | C |
| `nodes/tt-vacuum.tex` | statement (d), end | (no concluding sentence) | "Hence the full ring spectrum alone specifies neither the allocation of the virtual dimensions among the crossing edges nor the angular (doubled-leg) boundary ranks of a given contraction; the two examples prove the two distinctions separately, and no converse PEPS construction is claimed." | REVIEW48 line 142 and line 65 ("without a converse PEPS construction") | B |
| `nodes/tt-open.tex` | statement (f), last sentence | "These numbers are not results and are not supported by any computation of this project." | "These numbers are not results; the referee: 'The odds in \S6 are opinions.'" | REVIEW48 line 116; the first formulation asserts an absence the sources do not state | C |
| `nodes/tt-numerics.tex` | item 5, "The computed norm charge ..." | "is 1.20e-4 (the sum 0.00011914845 above)." | "is 1.20e-4 (REPORT48; the referee's table gives the sum 0.00011914845 at z = 0.5, which rounds to 1.19e-4; the two sources are not reconciled here)." | REPORT48 line 146; REVIEW48 line 102 | C |
| `nodes/tt-numerics.tex` | item 5, brackets | "With the estimated state error E ~ 0.00011914845 the ..." | "With the referee's estimated state error E (taken here to be the sum 0.00011914845 of the table at z = 0.5: the transcriber's identification) the ..." | REVIEW48 line 108 says only "With this estimated E" | C |
| `nodes/tt-numerics.tex` | remark *Scope* | "the sample counts 32 and 48 are small, and the standard errors ..." | "the sample counts are 32 and 48, and the standard errors ..." | the sources do not call them small | C |

After the corrections: `nodes/test.sh tt` prints `COMPILED` (30 pages), no overfull box, no missing character (the "2 undefined" line is the two font-shape warnings of the log, none of references or commands); `tools/dag.py assemble` and `check`: no error on a `tt-` row (the 11 errors of the run are the unwritten `cp-` nodes of another agent).

Nothing was changed in the dagrows, the rename table or the review records: the dependency lists agree, the quotations of REVIEW48 and the line numbers (9 to 14, 20 to 38, 40 to 46, 50 to 57, 59 to 67, 69 to 75, 77 to 118, 124, 128, 134 to 144) are correct, and each record carries the prescribed scope sentence.

## Table of supplied passages and readings (point 4)

"Printed" means that the conclusion is stated in REPORT48 or REVIEW48 (place given). "Routine" means a short expansion of a printed claim. "New" would mean mathematics not in either source: none found.

| node, step | passage | printed in | class | strengthens the statement? |
|---|---|---|---|---|
| tt-certificate, Setting | `\partial_z D^* psi = G D^* psi`; "the stored vector is `D^* psi`" | REVIEW48 line 22 (`G = D^*[-i(wV-A)]D`, store `D^*psi`) | routine | no |
| tt-certificate (e) | `C >= 1` an integer; "frozen rationals (for example dyadics)" | REVIEW48 line 36 (frozen as rationals; floor to multiples of `1/C`) | reading of `C` as an integer (the source says positive scale) | restricts, does not strengthen |
| tt-certificate, <1>2 <2>3 | "the norm of the integral of the `theta^j` term, taken in the variable z, is `theta^{j+1} h_{i,j}`" | REVIEW48 line 28 (`\int_0^theta (j+1) v^j dv = theta^{j+1}`) | routine | no |
| tt-certificate, <1>3 | the orthogonal split into the `Theta_i` part (norm `a_{i,j}`) and the `(1 - Theta_i)` part (norm `d_{i,j}`), `j = m` with `c_i` | REVIEW48 line 28 ("Splitting the coefficient orthogonally ... `h <= a + d` for `j < m`, `h_{i,m} <= c_i + d_{i,m}`") | routine | no |
| tt-certificate, <1>4 | "since `||Q|| <= 1` and the gauge `D` is unitary and commutes with `Q`" | not stated; needed to pass from `D^*psi` to `psi` | routine (D is a diagonal phase in the basis `|x,m>`, Q diagonal in x) | no |
| tt-certificate, <1>5 <2>3 | "(raises keep the head position, hops move it), so their squared norms add" | REVIEW48 line 30 ("These two leakage images are orthogonal") | routine | no |
| tt-certificate, <1>6 <2>1 | "each row and each column has at most two nonzero entries" | REVIEW48 line 36 | printed | no |
| tt-certificate, remarks | *Compression and streamed products*, *Cost*, *Operator Schmidt rank of the hard-core MPO* | REVIEW48 lines 32, 34, 36, 38; REPORT48 `<1>4`, `<1>5`, `<1>6` | printed; remarks, not statement | no |
| tt-patch (a) | "with any `sigma >= 0`", "for every `z >= 0`" | REVIEW48 line 136 ("any real diagonal ... samplewise and after Gaussian averaging") | routine (the bound holds for every real diagonal, so for every `sigma`) | no |
| tt-patch (b) | the row `T = 4.7`, `L = 14` with its exact charge | REVIEW48 line 136 (radius 14 through 4.7) and `exact.out` line 1 (the charge) | printed in the script output, not in the text of REVIEW48 | no |
| tt-patch, <1>1 | "for `k >= 0`", "supported at `x_1 <= 0`" for the launch | REVIEW48 line 42 ("arbitrary data on the starting side ... either signed coordinate") | routine | no |
| tt-patch, <2>4 | "`||1_{B_R} psi_L||^2 - ||1_{B_R} psi||^2` costs at most twice the norm of the difference" | REVIEW48 line 44 ("costs at most twice the projected vector difference") | routine (`|a^2 - b^2| <= (a + b)|a - b| <= 2|a - b|`) | no |
| tt-patch, <1>3 | "hence for the average of the absolute difference, hence for the difference of the averages" | REVIEW48 line 44 ("holds samplewise, hence after averaging, uniformly up to a horizon") | routine | no |
| tt-diamond, Setting | the factorisation across the cut (particle position and oscillators inside; empty exterior = no particle outside; vacuum = oscillators outside in their vacuum) | REPORT48 line 93, REVIEW48 line 59 ("empty exterior", "exterior vacuum") | **Reading** (transcriber's, flagged in the remark *Reading*) | no: it fixes the meaning of "rank-one" and the exterior vacuum; the bounds do not depend on it |
| tt-diamond, <1>1 | "the oscillator at a site couples only to an occupied site (the generator acts on the oscillator at the head)" | REVIEW48 line 52 ("its vacuum is unchanged because the oscillator couples only to an occupied site") | printed | no |
| tt-diamond, <1>5 | "since `phi_r` lies in the range of `P`, `||psi - P psi|| <= ||psi - phi_r||`" | REVIEW48 line 57 ("costs at most the distance to `phi_r`") | routine (orthogonal projection onto a subspace containing `phi_r`) | no |
| tt-diamond, <1>5 | "`1 - s_1^2 <= ||psi - P psi||^2`" | REVIEW48 line 57 ("The best unnormalized rank-one approximation ... loses squared norm `1 - s_1^2`") | routine | no |
| tt-diamond (b) | "first branch smaller for `r <= 7`, second for `r >= 8`; at `r = 0` the bound is `4 z^2`" | REVIEW48 line 57 ("The second branch first beats the first at `r = 8`"; "At `r = 0` ... the smaller branch") | routine (`4 5^0 z^2 = 4 z^2`; ratio `(5/4)^r/5`, recomputed) | no |
| tt-diamond, <1>6 | "(every smaller radius fails)" for the three radii | REVIEW48 line 71 ("the script also tests the other branch at every smaller radius") | printed | no |
| tt-ranks (a) | "(1/1024 for the radius, 1/1024 for the degree)" | REVIEW48 line 73 | printed | no |
| tt-ranks, Setting, (a) | "the approximant keeps the open-diamond wave `phi_r` restricted to total oscillator degree `< d`" | REVIEW48 line 73 ("restrict total Gaussian degree to `< d`"; "embedded truncated evolution"), REPORT48 line 105 ("degree-truncated solution") | the wording "restricted" is the transcriber's; the proof (<2>3) speaks of the truncated evolution | no, but ambiguous (Unresolved 2) |
| tt-ranks, <2>2 | "also for the evolution with the cutoff" | REPORT48 line 103 | printed | no |
| tt-vacuum, Setting | "the launch cut is `r = 0`: the inside is the site `o` with its oscillator, the exterior is everything else" | REVIEW48 line 59 ("with the cut just outside the origin") | **Reading** of "cut just outside the origin" (the inside contains the oscillator at `o`; the oscillators at the neighbours are outside) | no |
| tt-vacuum, <1>1 | the Leibniz formula `m^{(a)}(0) = sum_b C(a,b) <psi^{(b)}(0), X psi^{(a-b)}(0)>`, `X = |u_0><u_y| \otimes 1_in` | REVIEW48 line 59 ("differentiate the bounded partial-trace matrix element three times") | routine | no |
| tt-vacuum, <1>2 | "`m(0) = m'(0) = m''(0) = 0`", "`m'''(0) = i w`" | REVIEW48 lines 59, 61 | routine | no |
| tt-vacuum, <1>3 and (a) | "`|m(z)| >= w z^3/6 - (2/3) D_4^4 z^4`" | REVIEW48 line 63 (`16 D_4^4`, "nonzero for `0 < z < w/(4 D_4^4)`") | routine (Taylor remainder `16 D_4^4 z^4/24`; the threshold recomputed) | no |
| tt-vacuum, <1>4 | "if `u_0` were an eigenvector, the entry would vanish since `u_y \perp u_0`" | REVIEW48 line 63 ("fails the eigenvector test for a Schmidt vector") | routine | no |
| tt-vacuum (c) and <1>6 | the two oscillators of the pair are those at the endpoints `a` (inside) and `b` (outside) of the chosen bond, levels 0 and 1, equal weights, `1/sqrt2, 1/sqrt2` | REVIEW48 line 65 ("a two-level Bell oscillator pair across one chosen bond") | **Reading** (transcriber's, flagged in the remark *Reading*); the equal weights are what "Bell" means | no: it specialises an example |
| tt-vacuum (d) and <1>7 | "the first index for the first bond, the second for the second"; unfolding with rows `(i,i')` and columns `(j,j')`; "`C_{11} = 1`" | REVIEW48 line 65 ("ring tensor on the two nontrivial doubled legs is `C_{ij} \bar C_{i'j'}`, of unfolding rank `D^2` across those legs") | **Reading** (flagged in the remark *Reading*; the assignment of the indices is in the statement, not flagged separately but immediate) | no |
| tt-vacuum, <1>8 | "(the Eckart-Young property)" | REVIEW48 line 67 ("by the Schmidt expansion") | wording | no |
| tt-vacuum, Scope | the vacancy-product observable and the angular statements | REVIEW48 line 65; REPORT48 `<1>4` | printed | no |
| tt-vacuum, Scope (added by me) | "The exterior vacuum may still be a good rank-one approximation ... the bound of `tt-diamond` controls a distance to the vacuum product of the open-diamond wave, not the Schmidt vectors of the reduced state" | REVIEW48 line 142 ("even when an exterior-vacuum product is a good approximation"); `tt-diamond` remark *Comparison and scope* | printed (restates the clause that was in the statement) | no |
| tt-numerics, Supplied remark | snake figures at `z = 0.25` and `0.5` | `review48_scratch/snake.csv` (checked above), REVIEW48 line 96 ("replaying all 24 snake steps with the current charge-one detector preserves the archived evolution columns") | file data, not in REVIEW48's text | no; numerics |
| tt-numerics, item 5 | identification of `E` with the sum `0.00011914845` | REVIEW48 line 108 ("With this estimated E") | the transcriber's inference, now labelled | no |
| tt-numerics, item 6 | "`Jt = 4`" for `z = 4` | REPORT48 line 167 | printed | no |
| tt-numerics, item 4 | "the frozen prefixes `large` and `wide`", `witness.out` | REVIEW48 lines 88, 127 | printed | no |
| tt-open (a) to (e) | the wording of each open item | REVIEW48 lines 14, 116, 144; REPORT48 lines 12, 197, 201 to 203 | paraphrase of printed statements | no (no claim is made) |
| tt-open (d) | "The enclosure through 4.700 is that of `fc-curve`" | REVIEW48 line 88 (`fc-curve` upper endpoints; 4.700 witness) | printed | no |

No passage of a proof is new mathematics. Three readings: `tt-diamond` (the cut factorisation), `tt-vacuum` (c) (where the Bell pair sits), `tt-vacuum` (d) (indices and unfolding), and a fourth that the node does not flag: `tt-vacuum` Setting, the placement of the oscillator at `o` inside for the cut `r = 0`; none strengthens a statement. The node `tt-vacuum` flags (c) and (d) only; the placement for the cut is the report's own wording ("with the cut just outside the origin").

## Counts

Displays compared: 7 numbered displays (`tt-certificate` (1), (2); `tt-patch` (1); `tt-diamond` (1); `tt-ranks` (1); `tt-vacuum` (1), (2)); the statement parts compared: tt-certificate (a) to (e) with the setting, tt-patch (a), (b), tt-diamond (a) to (d), tt-ranks (a) to (c), tt-vacuum (a) to (e), tt-open (a) to (f): 27; four exact charges, three radii pairs, ratios, thresholds and the cubic coefficient recomputed; about 150 numbers of `tt-numerics` compared with the sources, 11 with `snake.csv`.

Corrections: 9 (severity A: 0; B: 1; C: 8). Verdicts: tt-certificate `corrected` (C), tt-patch `faithful`, tt-diamond `corrected` (C), tt-ranks `faithful` (with Unresolved 2), tt-vacuum `corrected` (B, C), tt-numerics `corrected` (C), tt-open `corrected` (C).

## Unresolved

1. tt-certificate, step <1>1: the identification of the fibre evolution with the averaged wave is attributed to `ft-certificate` (a), as in both sources; the node has no `\nref` and no dependency. If the owner reads the sentence as a use, `ft-certificate` (accepted) would be added to the head, to the proof as a `\nref`, and to the dagrow. I recommend leaving it: the referee says the proof "works for arbitrary `w > 0`" and that the general argument is given in the report.
2. tt-ranks, Setting and (a): "the open-diamond wave `phi_r` restricted to total oscillator degree `< d`" does not say whether this is the projection of `phi_r` or the evolution with the degree cutoff (the proof, <2>3, uses the "embedded truncated evolution"; both satisfy the bound `(wz)^d/sqrt(d!)` and the rank count, since the tail estimate `f_d <= (wz)^d/sqrt(d!)` also bounds the projection). I did not rewrite it. Recommendation: the owner may replace "restricted" by "the evolution of `phi_r` with total oscillator degree restricted to `< d`".
3. tt-vacuum: `checked` rests on the exact reproduction of the cubic coefficient at `w = 2309/1000` only; the general-`w` coefficient, the `D_4` interval and the `O(z^4)` remainder are the referee's analytic argument (the record says so). Leave the status to the owner; recommendation: keep `checked`, since the coefficient is an identity in `w` and the script asserts the value `w` at power three.
4. tt-numerics item 5: REPORT48 prints `1.20e-4` for the total norm charge at 0.5, the referee's sum is `0.00011914845` (`1.19e-4`). The sources are not reconciled; the node says so. Recommendation: leave.
5. tt-numerics, item 5: the sentence "Ring 1 ... 1.99649 bits" has the referee's value for the snapshot; the REPORT48 table gives the entropy of ring 1 at 0.5 as 0.706 bits (a different time). The node keeps them apart ("At z = 1"). No action.
6. Word counts of the dagrows of tt-ranks, tt-vacuum, tt-numerics (61, 69, 61) exceed 60 words (the brief's limit); left.
7. `D` (the gauge phase) and `D_c` (the blocks of the streamed projection) in `tt-certificate`: one letter, two objects, in one node; the second only in a conditional remark. Left.
8. The status `accepted` of `tt-certificate` and the verdict "CORRECT AFTER REPAIR": the repair is applied in (a) and (b) and in the remark *Repair*. I found nothing in the statement that the referee did not review (the cost and streamed-suffix material is in remarks marked conditional).

## Owner's decisions (2026-12-05)

1. **tt-certificate, dependency.** No dependency is added. Step <1>1 proves the fibrewise agreement of the
   bounded-perturbation series in place; the mention of `ft-certificate` (a) is an attribution in a remark.
2. **tt-ranks, the truncated object.** The Setting now says in a parenthesis that the object of the proof is the
   open-diamond evolution with the degree cutoff, embedded (REVIEW48 line 73). No bound changes.
3. **tt-vacuum, status.** `checked` stands: the cubic coefficient was reproduced exactly at the benchmark
   w = 2309/1000, which is what the definition asks (an identity or a constant of the node reproduced by exact
   computation); the review record says that the general-w statement and the remainder are the referee's
   analytic argument.
4. **tt-numerics, 1.20e-4 against 1.19e-4.** Left as the node now has it: the report's printed value and the
   referee's sum are both given and not equated.
5. **Dagrow word counts** (61, 69, 61) and **the letters D, D_c** in tt-certificate: left.
6. **NODEMAP.** The row of tt-numerics was corrected earlier (snake run wording).

The audit's table of supplied passages has no entry of new mathematics; the readings are marked. No
supplemental referee pass is commissioned for this prefix.
