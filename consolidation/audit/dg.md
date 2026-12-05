# Audit of prefix dg (REPORT52, REVIEW52): diagonal Mobius maps, diamond corners and a compressed Abel sweep

Method. The nine nodes `nodes/dg-*.tex`, the nine records `reviews/dg-*.md`, `consolidation/rename/dg.md`, `consolidation/dagrows/dg.md` and the `dg-` rows of `consolidation/NODEMAP.md` were compared with
REPORT52 (248 lines) and REVIEW52 (both read in full; the references below are to sections and steps of those files). Every number of four digits or more in the nodes was compared by a token script with REPORT52 and REVIEW52 and the reverse:
no number of a node is absent from the sources except `0912.0294`, `2006` (literature, see Unresolved), `1000`, `2309` (the decimal `2.309` written as `2309/1000`), and the referee's `0.014443`, `0.034991`, `8.458`, `5.0852` (printed in REVIEW52 section 5 step 2 as "about 0.014443, 8.458e-6 and 0.034991, 5.0852e-5", split by the tokeniser); every number of the sources that is not in the nodes is a token join of a table row or a percentage. Table cells compared by hand with the source tables:
the seven boxes (14 endpoints, seeds, radii), the six independent REVIEW51 intervals (12 endpoints), the 13 per-field times, the 4 x 6 cylinder entries, the 4 x 4 reaggregated entries, the 60 annulus entries, the means, widths and the timing ratios: all identical. Rechecked by computation (scratch script, not in the project): the shell incidence counts `8r+4`
and the Gram norms of the diamond for r = 0..7 (squared norms 4, 5, 4.56, 4.41, ...), the Gram matrix of r = 1 (`3I + A_4`), the cut distances `>= 2m` and `>= 2m+1` for r = 1..13 and every m (enumerated in Cartesian coordinates), the ball counts, and the shift covariance of the recursion on a finite periodic port.
No change of the mathematics of any statement was necessary. Corrections are of notation, of citation, of the record of what the referee reproduced, and of the dependency list of one node.

## The ten points of the brief

**(1) dg-halfplane holds more than its NODEMAP row.** The set estimate (5) is printed in REPORT52 section 3.1 step 4 (display (5)) and refereed in REVIEW52 section 1 item 4 ("set-to-set norm `2e^{-kappa d(X,Y)}/b`, also for infinite sets"; the constants `2/b`, `b/2`, `4J(e^kappa - 1)` agree). The Lipschitz form of the forgetting bound is display (4) of the report and the first line of REVIEW52 section 3 step 1 ("`min{4c^2 b^-2 e^{-2kappa(n-1)}, (c^2/b^2) theta^{n-1}}`", `theta = t_*^2/(b^2+t_*^2)`), proved in REVIEW52 section 1 items 4 and 5; the layered stack with at most four neighbours and hopping `-J` is the transcriber's formalisation of "a bounded 1-Lipschitz graph weight ... both absolute row and column sums at most `4J(e^kappa-1)`" (REVIEW52 section 1 item 4: "layer number in an n-layer stack", "with c the terminal hopping norm"); it is announced in the remark *Comparison* and no constant differs. The hopping on an arbitrary subgraph of the induced graph in (e) is not literally in the report (which says "induced lattice region or cylinder without a terminal load"); the proof covers it and the cut comparisons (REPORT52 3.2 step 2, 3.3 step 3, 3.5 step 2) use it, so it is kept and recorded as a reading (added as item (ii) of the remark *Reading*). Nothing in the statement goes beyond statement 1 of REVIEW52 section 6 together with section 1 of the review (the statement adds the explicit values `i/4`, `i/3` of REVIEW52 section 1.7). The review record now says exactly what was reproduced: the clean symbol derived by an independent whole-line column and method of images and tested by the referee's exact script at rational decaying roots, the two imaginary-part identities on a noncommuting singular-coupling example, `i/4` and `i/3` in closed form; the "12 sine integrals", the "direct dense code checks" and "through radius 320" are the **author's** (REVIEW52, paragraph "Reproduction"), and "through radius 320" belongs to the cut distances of `dg-corners`, not to this node (corrected in the remark *Check*). Not reproduced exactly (now listed in the review record): the exact image (3), (4), (5), the length contraction, measurability, stationarity, uniqueness, covariance. The status `checked` rests on the clean symbol and the two constants.

**(2) Reading (i), shift covariance.** Computed. With `(Sf)(j) = f(j+1)` one has `S^k M_V S^{-k} = M_{V(.+k)}`, and `Gamma` commutes with `S`; so for `V^{(k)}_{(r-j,j)} = V_{(r-j-k,j+k)}` (i.e. `V^{(k)}(j) = V(j+k)` on every layer) one gets `f_r^{V^{(k)}}(S^k g S^{-k}) = S^k f_r^V(g) S^{-k}` and, by the limit of compositions, `g_r[V^{(k)}] = S^k g_r[V] S^{-k}`. A direct recursion on a periodic port (N = 9, depth 12, random layers) gives agreement to 4e-16 for this sign and an error 0.52 for the opposite sign. The formula is therefore true with the sign as written, and it is an instance of "commutes samplewise with simultaneous tangential translation of all the fields and shift conjugation of the port"; it does not strengthen the statement. Remark *Reading* (i) now says that the sign was checked.

**(3) dg-obstruction (a), "at all heights".** What is proved (REPORT52 3.1 step 5 and REVIEW52 section 1 item 5): the one-sided derivative of `f` along `g = i s I` at `s = 0` is `-i Gamma Gamma^*/b^2`, of norm `4J^2/b^2`, at clean resonance (`V = 0`, `E = 0`) and almost surely for a nondegenerate Gaussian layer at each fixed `E`; hence the operator-norm Lipschitz constant of one layer map on the relaxed class is at least `4J^2/b^2`, which is at least one exactly when `b <= 2J` (the report says "fails for `b < 2J`", the referee "Strict contraction fails at `b = 2J` as well as below it"). The referee's statement 2 sentence "No strict ordinary-norm contraction holds at all heights" can only mean (the derivative norm `4J^2/b^2` is below one for `b > 2J`) that a contraction valid at all heights is false; nothing is proved for `b > 2J`. The node's statement says exactly this and nothing more (and "a one-layer operator-norm contraction at all positive heights is false"); the remark *Scope* (i) said nothing is claimed for `b > 2J` but did not quote the referee's phrase: a sentence recording the reading is added there and in `reviews/dg-obstruction.md`. The NODEMAP row (not touched) repeats the referee's phrase; the dagrow says `0 < b <= 2J`. Also in (b) a parenthetical attached "the staggered vector is not in `l^2`" to the unbounded inverse instead of to injectivity; moved (REVIEW52 section 1 item 7: "no nonzero staggered vector in `l^2(Z)`"). Constants `J/(lb)`, `8J^2/(hb^3)`, `4J^2 - 2J^2/l` verified.

**(4) dg-cylinder.** REVIEW52 section 5 item 1: "the plane product uses distances `m, m+1` to inside and outside endpoints. On the cylinder and open strip each seam endpoint is at least `m` from the window." The node's step 3 gives inside endpoints `j_0, j_0+L-1` at distance `>= m` from `W` (and `j_0 - 1`, `j_0 + L` at `>= m+1`), the cylinder seam endpoints at `>= m`; step 4 gives `(2/b)e^{-km}(J)(2/b)e^{-k(m+1)} = 4Jb^-2 e^{-k(2m+1)}` (plane) and `(2/b)e^{-km}(J)(2/b)e^{-km} = 4Jb^-2 e^{-2km}` (cylinder); the sum is exactly `4Jb^-2(e^{-2km} + e^{-k(2m+1)})` and `<= 8Jb^-2 e^{-2km}`. The window `{j_0+m,...,j_0+L-1-m}` is nonempty iff `L >= 2m+1` (the transcriber's condition); the cylinder distance of `j = j_0+L-1-m` to `j_0` is `m+1`, so `>= m` holds. The convergence statement (b) uses `L >= 2m+1+diam W` (added to the remark *Reading* as item (iv)). Faithful.

**(5) dg-circuit.** The supplied passages are routine. (i) On-site terms commute: `n_x n_y = 0` for `x != y` and the oscillator operators act on different tensor factors; `exp(-i tau n_x (x) B) = (1 - n_x) + n_x (x) exp(-i tau B)`. (ii) Three outward bonds of a corner row in three different classes: at the corner `(r,0)` the bonds to `(r+1,0)`, `(r,1)`, `(r,-1)` are in the classes `(1, r mod 2)`, `(2, r mod 2)`, `(2, (r-1) mod 2)`; in general the bonds sharing a site lie in different classes by the matching property of step 2. Also checked: along each of the four edges `x_1 + x_2 = r - 2j` (and its rotations) has the parity of `r`, so the classes are independent of `j` on every edge. (iii) The explicit generator `w sum n_x (x) (a_x + a_x^dagger)` projected, `A = sum A_iota` acting trivially on oscillators, is the generator of `tt-certificate` (statement: "`V` is multiplication by the site variable at the head, `V = a + a^dagger`", wave `exp(-i z (w V - A))`). None is new mathematics. The statement says in (d) and the remark *Scope* that it is circuit geometry at fixed depth, with no Schmidt-rank estimate, no exact finite-step formula for `exp(-itH)` and no equality of site tensors. Dependencies `tt-certificate` (accepted), `tt-diamond` (checked), `dg-corners` (accepted) agree with the `\nref` citations.

**(6) Supplied computations.** `dg-corners` step 3: row sums `1+2+2 = 5` (corner), `2+2 = 4` (open site) verified by enumeration (squared norm 5 at r = 1, 4.56, 4.41, 4.34, ... for r = 2, 3, 4: strictly below 5); `Gamma_1 Gamma_1^*/J^2 = 3I + A_4` verified (diagonal 3, off-diagonal 1 for the four neighbouring corners, which share one child, 0 for opposite corners), eigenvalue 5 on the constant vector. `dg-ranks` step 1, case `log(2/(b epsilon)) <= 0`: then `k = 0` and the whole block has norm `<= (2/b)e^{-2 kappa} < 2/b <= epsilon`; step 8: the Manhattan ball of radius `a` has `2a^2 + 2a + 1` sites, so the union of two has at most `2(2a^2+2a+1) <= 2(2a+1)^2` (verified for a = 1..5). Both are routine; see the table of supplied passages.

**(7) dg-sweep.** The table of seven boxes agrees digit for digit with REVIEW52 section 4 (stops 66, 66, 66, 74 at 0.1; 130, 130 at 0.03; 202 at 0.01). The condition (A1) (binary64, round-to-nearest, gradual underflow, correctly rounded square root, no contraction or reassociation, at most `2^20` sites and `2^15` coefficients, fewer than `2^20` rows in each cut multiplication) and (A2) (outward-rounded endpoints of the 45-digit interval calculation, floor and ceiling at `1e-13`, the run passed all checks) are inside the statement of (f). The remark *Repair* matches REVIEW52 section 3: the retraction with divisor `1 + 2bw` (and `min{1 + 2bw, max(1, M)}`, and the exact radial one), the charge `2w`, the repaired underflow count (`2^35` complex squared moduli, `2^36` real squares, `< 2^39` scalar operations, `sqrt(2^40 2^-1022) = 2^-491 < 1e-147`), and the timing convention (the sums of the timed checkpoint evaluations, in `dg-numerics`). "Stopping patch" is the first passing tested radius, `N` the Manhattan radius of the patch (remark *Supplied*, (iii)). The telescoping identity and the Parseval step are routine (table below). Statement (a)(ii) is the transcriber's formalisation of the referee's two sentences; the remark *Supplied* says so. Corrections: the statement (e) cited `\nref{dg-halfplane}` for the shells with four extra corner sites, which `dg-halfplane` does not treat (it is the interface of `dg-corners`); the citation is now the `\texttt` pointer to `dg-corners` only; the remark *Scope* (iii) said the boxes contain the REVIEW51 intervals, but there is none for the box at 0.01 (said now); a remark *Check* was added: replays (four fields at 0.1, two at 0.03), the 0.01 box checked on the archived input, two checkpoint rows and the arithmetic bounds, **not** repeated; rounding constants verified; containments in exact decimals. The letter `kappa_n` (a second use of the reserved `kappa`) became `varpi_n`; `F_i` became `calF_i`; `rho` (the remainder of the disc, reserved density) became `mathsf e`; the units say that `V_r` is the shell potential, not `V_d`.

**(8) dg-numerics.** Every number against REVIEW52 sections 4 and 5 and "Archive as numerics": 3.07 s, 33.36 s (3.069, 33.356 and 538.447 as sums of checkpoint evaluations; 538.68 s whole process; 99,260 KiB); referee 2.91 s, 33.74 s (2.909, 33.743); 18.5 s and 207 s (18.510, 206.879) for REPORT51 (which the node notes is sparse SuperLU, not dense); 6.933/2.983, 117.741/36.386, ratios 2.32, 3.24, 6.03, 6.20; referee's baseline replays 6.774 s and 74.300 s (ratios 2.30, 2.06); ranks `(5,5)` to `(10,10)` at tolerance `1e-3`; Frobenius discrepancies; 576 + 410 + 20 records. That the 0.01 rate rests on one field and one pilot that the referee did not repeat is said in the provenance, the remark *Check* ("did not repeat that long pilot") and the remark *Scope* (i). Correction: the head listed `dg-ranks` among the dependencies but the statement had no `\nref{dg-ranks}`; the statement now cites the absolute `epsilon`-rank of `dg-ranks` where the sampled ranks are defined (the head, the dagrow and NODEMAP are unchanged).

**(9) rename/dg.md** completed from the finished nodes: the symbols of `dg-numerics` and `dg-open` (no new reserved-letter use there), the transcriber's names (`varpi_n`, `k_1`, `k_2`, `R`, `c_R`, `alpha_R`, `N_R`, the divisor `varrho`), the renamed reserved letters (list in the file), the reserved letters used locally and where each node declares them (`h_j` in `dg-sweep`; `V_r` in `dg-halfplane`, `dg-obstruction`, `dg-sweep`; `tau` in `dg-circuit`; `L` is not on the dictionary's list: it is declared local in `dg-cylinder`), and the displays of every node (the old table gave `dg-obstruction` (1), (2), `dg-ranks` (1) to (4) and `dg-numerics` tables 1 to 4 and `dg-halfplane` (6) for the second bound of (4); corrected).

**(10) Statuses and dependencies.** Heads equal NODEMAP and `dag.md`: `dg-halfplane` checked; `dg-obstruction`, `dg-corners`, `dg-ranks`, `dg-sweep`, `dg-cylinder`, `dg-circuit` accepted; `dg-numerics` numerics; `dg-open` open. `\nref` citations of statement and proof against the head (script): halfplane {mm-spatial}; obstruction {dg-halfplane}; corners {dg-halfplane, tt-diamond}; ranks {dg-halfplane, dg-corners}; sweep {dg-halfplane, mm-spatial}; cylinder {dg-halfplane}; circuit {tt-certificate, tt-diamond, dg-corners}; numerics {dg-sweep, dg-cylinder, dg-ranks} (after the correction); open {cp-plateau}. Statuses of the dependencies in `dag.md`: `mm-spatial` accepted, `tt-diamond` checked, `tt-certificate` accepted, `cp-plateau` accepted, and the dg nodes among themselves as above: no accepted or checked node depends on an unrefereed one. The accepted and checked statements contain no sampled number; `dg-sweep` (f) carries floating-point endpoints, labelled as a conditional arithmetic certificate (A1, A2), for frozen fields only. `tools/dag.py assemble` and `check` report no error for any `dg-` row (22 errors for the missing `fb-*` and `df-*` files are not mine). `nodes/test.sh dg` prints COMPILED, no overfull box, no missing character (the single line "undefined" is a font-shape warning of the class, not a reference).

## Supplied passages

| node, location | passage | printed (line) / routine / new | new mathematics? yes/no |
|---|---|---|---|
| dg-halfplane, Reading (i), (h) and step 9.4 | `g_r[V^{(k)}] = S^k g_r[V] S^{-k}`, with `S^k M_V S^{-k} = M_{V(.+k)}` | REVIEW52 section 1 item 6 prints only "commutes samplewise with simultaneous tangential translation ... and shift conjugation of the port"; the formula with the sign is routine algebra, verified (periodic port, 4e-16) | no |
| dg-halfplane, (d) and (e) | the layered stack (degree at most 4, hopping `-J`) and the subgraph of the induced graph | REVIEW52 section 1 item 4 ("bounded 1-Lipschitz graph weight", "n-layer stack", "terminal hopping norm c") and REPORT52 3.1 step 4 ("induced lattice region or cylinder"); same proof; routine | no |
| dg-halfplane, step 10.2 | `-(1-w^2)w/(c(w^2-1)) = w/c` and `w/c = (beta^2-z^2)/(2c^2(z+beta)) = -2/(z+beta)` | REVIEW52 section 1 item 7 prints "`-(1-t^2)/D = t/c = -2/(z+D)`"; the intermediate lines are routine | no |
| dg-obstruction, step 2.3 | Rayleigh quotient `J^2[4(l-1)/l + 2/l] = 4J^2 - 2J^2/l` | printed (REPORT52 3.1 step 5, REVIEW52 section 1 item 5: "`4J^2 - 2J^2/l`"); the count of `(I+S^-1)xi` is routine (verified) | no |
| dg-obstruction, step 2.2 | `(x - ib)^-1 - (-ib)^-1` modulus `<= |x|/b^2`; two-factor difference `8J^2/(Nb^3)` | printed ("`8J^2/(hb^3)` ... by the two-factor difference and `||W|| <= 1/b`"); routine | no |
| dg-obstruction, steps 3 and 4 | `||Gamma h_l|| <= J/l`; `u_r = (z-V_r)^-1 Gamma h_l`, `||u_r|| <= J/(lb)`, `u_{r+1} = h_l` | printed (REVIEW52 section 1 item 7: "`||T h_l|| <= J/l`", "`u_r = (z-V_r)^-1 T h_l`", "forces `u_{r+1} = h_l`"); the factor `1/b` routine | no |
| dg-corners, step 3 | row sums `1+2+2`, `2+2`; `Gamma_1 Gamma_1^*/J^2 = 3I + A_4`, eigenvalue 5 | row sums printed (REPORT52 3.2 step 1, REVIEW52 section 2 item 1: "5 at corners and 4 otherwise"; "testing the constant vector"); the matrix `3I + A_4` computed (verified) | no |
| dg-corners, step 2.5 | the resolvent identity `G_Omega = G_dec + G_dec C_2 G_Omega` compressed to `W` gives a single product | printed (REPORT52 3.2 step 2: "just one product on the restricted block because the deleted operator is block diagonal"; REVIEW52 section 2 item 2) | no |
| dg-ranks, step 1.1 | the case `log(2/(b eps)) <= 0` (`k = 0`) and `(2/b)e^{-2 kappa (k+1)} <= (2/b) e^{-2 kappa k}` | REPORT52 3.3 step 1 ("substituting item 4's `k` suffices even when its value is zero"); routine | no |
| dg-ranks, step 1.2 | the example of adjacent edges, distance `(a_1 + a_2) + |a_2 - a_1|` | REPORT52 3.3 step 2 and REVIEW52 section 2 item 3 print `a_1 + a_2 + |a_1 - a_2|`; the coordinates are routine (verified) | no |
| dg-ranks, step 1.8 | `|B_a(x) u B_a(y)| <= 2(2a^2+2a+1) <= 2(2a+1)^2` | the exponent `2(2a+1)^2` is printed (REPORT52 3.3 step 3, REVIEW52 section 2 item 4); the ball count is routine (verified for a = 1..5) | no |
| dg-ranks, step 1.5 | the sites `x = e^r_0(floor(r/2))`, `y = e^r_0(floor(r/2) + 1)` | the sources say "adjacent sites across a midpoint cut in an open edge"; the choice is a special case of the bound, which is uniform in the tangential position | no |
| dg-sweep, step 1.2 | telescoping identity `g_1 - F_m(g_{m+1}) = sum [F_{i-1}(g_i) - F_{i-1}(f_i(g_{i+1}))]` and the formula `sum varpi_{i-1} w_i` of (a)(ii) | REVIEW52 section 3 step 1 ("compare the computed output at each site to the exact map of its computed next input. Apply the remaining exact inner prefix to both and telescope"); routine (verified) | no |
| dg-sweep, step 6.5 | tail `c_R ||h_nu||` and Parseval for a vector-valued `u` | REVIEW52 section 3 step 3 ("detector prefixes are orthogonal in coefficient index"); routine | no |
| dg-sweep, step 5 | `Theta phi_N = phi_N` for `N >= 20` (the sites of `phi_N` have `|x|_1 = N+1 >= 21 > 20`) | REPORT52 3.4 step 2 ("All residual sites lie outside `B_10` for `N >= 20`") | no |
| dg-sweep, step 4 | `||g~ - g^|| = ||K|| (varrho - 1)/(2b varrho) <= w` for the divisors `1 + 2bw`, `min{1+2bw, max(1,m)}` and the radial retraction | REVIEW52 section 3 repair paragraph prints the formula `g~` and says the other divisors prove "the same charge"; the computation is routine | no |
| dg-sweep, (f) Reading (iii) | "stopping patch `Lambda_N` with `N` the stopping radius" for "first passing tested radius" | REVIEW52 section 4 and REPORT52 section 4 ("the tests start at radius 10", Manhattan radii) | no |
| dg-cylinder, Reading (ii), (iv) | `L >= 2m + 1` (window nonempty), `L >= 2m + 1 + diam W` | not stated in the sources; elementary count of the window | no |
| dg-cylinder, step 4 | triangle inequality through `r_W G_S r_W^*` | REVIEW52 section 5 item 1 ("adding gives") | no |
| dg-circuit, steps 1, 2, 4 | on-site gates commute; the three bonds of a corner row lie in three classes; the explicit generator and registers | see point (5); sources state only the matching and the parity coloring | no |
| dg-numerics, Table 5, Table 2 | the referee's reaggregation and the REVIEW51 intervals | transcribed from REVIEW52 section 5 item 2 and section 4 (table); no computation | no |
| dg-open, items (a) to (d) | the grouping of the points the sources say are not established | REPORT52 section 5 (D5, D6), section 6, summary item 8; REVIEW52 statement 8 | no |

## Per node

### dg-halfplane: corrected
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a) to (d), (1) to (4), steps 1 to 6, 8 | REPORT52 3.1 statement, steps 1 to 5; REVIEW52 section 1 items 1 to 5, section 3 step 1 | none (`(2)` ball, `(3)` image, `min{4c^2 b^-2 e^{-2 kappa(n-1)}, (c^2/b^2) theta^{n-1}}`, diameter `min(1/b, 16J^2 b^-3 e^{-2 kappa (n-1)})`, factor `4J^2/(b^2+4J^2)`) | - | - |
| (e), (5), step 7 | REPORT52 3.1 step 4; REVIEW52 section 1 item 4 | the statement allows an arbitrary subgraph of the induced graph; the report says "induced lattice region or cylinder" | C | left; Reading (ii) added |
| (g), (7), step 10 | REPORT52 3.1 step 7; REVIEW52 section 1 item 7 | none (`i/4`, `i/3`, branch, `c_q = 0`) | - | - |
| (h), steps 9.1 to 9.4 | REPORT52 3.1 step 6; REVIEW52 section 1 item 6 | none; the sign of the translation verified (point 2) | - | Reading (i) now says so |
| remark *Check* | REVIEW52 "Reproduction" paragraph | "through radius 320" credited to this node; it is the author's cut-distance enumeration (`dg-corners`) | C | corrected |
| review record, section Checked | REVIEW52 section 1 item 7 and "Reproduction" | did not list what the referee did not reproduce exactly; did not separate the author's 12 sine integrals | B | corrected |
| notation | dictionary, reserved `F`, `h`, `d` | `F` (stack) and `F(n)`, `h` (Jacobi matrix), `d` (distance) used for local objects | C | renamed `\mathcal F`, `\Phi`, `\mathfrak j`, `\operatorname{dist}` (also in `dg-corners`, `dg-ranks`) |
| dependencies | head `mm-spatial`; cited in step 3 | agree | - | - |
| remark *Attribution* | `LIT_moebius.md` lines 10 to 35, 284 (not in REPORT52 or REVIEW52) | the statements about Froese-Hasler-Spitzer, Sadel and `arXiv:0912.0294` come from the literature note, which REPORT52 cites only by name | C | left, see Unresolved |

### dg-obstruction: corrected
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), (1), steps 1, 2 | REPORT52 3.1 step 5; REVIEW52 section 1 item 5 | none; `0 < b <= 2J` is exactly what is proved (point 3) | - | - |
| (b), steps 3, 4 | REPORT52 3.1 step 7 (second paragraph); REVIEW52 section 1 item 7 | none; parenthetical about the staggered vector attached to the wrong clause | C | corrected |
| (c), step 5 | same | none | - | - |
| (d) | REPORT52 section 5 first bullet | none (comparison with the diameter) | - | - |
| remark *Scope* | REVIEW52 statement 2 ("at all heights") | the referee's phrase not recorded | C | corrected: reading added; `reviews/dg-obstruction.md` likewise |
| notation | dictionary, reserved `h`, `xi`; dictionary `\mathsf M` (endpoint matrix) | `h` (integer), `h_l` (indicators), `xi`, `\mathsf M` | C | renamed `N`, `\psi_l`, `\zeta`, `\mathsf X` |
| dependencies | head `dg-halfplane`; cited in statement | agree | - | - |

### dg-corners: faithful (notation corrected)
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), (b), (1), steps 1 to 3 | REPORT52 3.2 step 1; REVIEW52 section 2 item 1 | none (`8r+4`, `4(r+1) - 4r`, `||Gamma_0|| = 2J`, `sqrt5 J`, sharp at `r = 1`) | - | - |
| (c), (2), steps 4.1 to 4.5 | REPORT52 3.2 step 2; REVIEW52 section 2 item 2 | none (`2J`, distances `2m`, `2m+1`, factors `(2/b)e^{-2 kappa m}`, `2J`, `(2/b) e^{-kappa(2m+1)}`, result `8J b^-2 e^{-kappa(4m+1)}`) | - | - |
| remark *Check*, review record | REVIEW52 section 2 item 1, "Reproduction" | the count `r = 0..48` is the script of REVIEW48 (via `tt-diamond`), not a REVIEW52 computation | C | review record corrected; the node already said "exact script of `tt-diamond`" |
| notation | `d` | `d(W, ...)` | C | `\operatorname{dist}` |
| dependencies | head `dg-halfplane`, `tt-diamond`; cited | agree | - | - |

### dg-ranks: faithful (notation corrected)
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a) to (c), (1), steps 1 to 4 | REPORT52 3.3 steps 1, 2; REVIEW52 section 2 item 3 | none (`[ceil(log(2/(b eps))/(2 kappa))]_+`, `2[ceil(log(2/(b eps))/kappa)]_+`, `(2/b)e^{-2 kappa (k+1)}`, `(2/b)e^{-kappa(k+1)}`, bandwidth `4e^{-alpha(k+1)}/[b(1-e^{-alpha})]`) | - | - |
| (d), (2), (3), steps 5 to 8 | REPORT52 3.3 step 3; REVIEW52 section 2 item 4 | none (`V_*`, `132J`, `g_*`, `a`, `delta_*`, `p`, `16J b^-2 e^{-kappa(2a+1)}`, `g_*/4`, `r >= 4`) | - | - |
| notation | `d` | `d(X, ...)` | C | `\operatorname{dist}` |
| dependencies | head `dg-halfplane`, `dg-corners`; cited | agree | - | - |

### dg-sweep: corrected
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), (1), (2), steps 1 to 4 | REPORT52 3.4 step 1; REVIEW52 section 3 step 1 and repair paragraph | none; (ii) is the transcriber's formalisation (remark *Supplied*) | - | - |
| (b), (3), step 5 | REPORT52 3.4 step 2; REVIEW52 section 3 step 2 | none | - | - |
| (c), (4), step 6 | REPORT52 3.4 step 3; REVIEW52 section 3 step 3 | none | - | - |
| (d), (5), (6), step 7 | REPORT52 3.4 step 5; REVIEW52 section 3 step 5 | none | - | - |
| (e), (7), step 8 | REPORT52 3.4 step 4; REVIEW52 section 3 step 4 | the statement cited `\nref{dg-halfplane}` for the shells with four extra corner sites | C | corrected (pointer to `dg-corners`, not a dependency) |
| (f), table, steps 9.1 to 9.6 | REPORT52 3.4 step 6, section 4; REVIEW52 section 3 step 6, section 4 | none: seven boxes digit for digit; (A1), (A2) in the statement; repaired underflow count | - | - |
| remark *Scope* (iii) | REVIEW52 section 4 | "the boxes contain" the REVIEW51 intervals: six, not seven | C | corrected |
| (missing) remark *Check* | REVIEW52 section 4 | what was replayed and what not (the 0.01 box) not recorded in this node | B | added |
| notation | `kappa_n`, `F_i`, `rho`; `V_r` undeclared | reserved letters | C | `\varpi_n`, `\mathcal F_i`, `\mathsf e`; units declare `V_r` |
| dependencies | head `dg-halfplane`, `mm-spatial`; cited in statement and proof | agree | - | - |

### dg-cylinder: faithful (reading extended)
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a), (1), steps 1 to 5 | REPORT52 3.5 steps 1, 2; REVIEW52 section 5 item 1 | none (point 4) | - | - |
| (b) | REPORT52 3.5 step 2 (last sentences); REVIEW52 section 5 item 1 | the condition `L >= 2m+1+diam W` is the transcriber's | C | recorded as Reading (iv) |
| dependencies | head `dg-halfplane`; cited | agree | - | - |

### dg-circuit: faithful (notation corrected)
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a) to (d), steps 1 to 4 | REPORT52 3.6 step 1; REVIEW52 section 5 item 3 | none (four bond stages, one on-site stage, classes by parity of the smaller layer label, regular edge incidence, three-bond corner rows, no rank estimate) | - | - |
| notation | reserved `kappa`, `Pi`, `d` | `kappa` (class index), `\Pi_x`, `d_x` | C | `\iota`, `\mathsf p_x`, `N_x` |
| review record | REVIEW52 section 5 item 3 | the count `r = 0..48` credited as if new | C | corrected |
| dependencies | head `tt-certificate`, `tt-diamond`, `dg-corners`; cited | agree | - | - |

### dg-numerics: corrected
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| Tables 1 to 6 and the paragraphs | REPORT52 section 4; REVIEW52 sections 4, 5 and "Archive as numerics" | none (all numbers, point 8) | - | - |
| dependencies | head `dg-sweep`, `dg-cylinder`, `dg-ranks`; the statement cited only the first two | head and body disagreed | C | corrected (citation added in the statement) |
| status, labels | `numerics`; every number labelled floating point or sampled | none | - | - |

### dg-open: faithful
| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| (a) to (f) | REPORT52 sections 5, 6 (odds 0.97, 0.75, 0.02, 0.55); REVIEW52 verdict row 8, statement 8 | none; (a) to (d) are the transcriber's grouping (Reading (ii)) | - | - |
| dependencies | head `cp-plateau` (accepted); cited in (e) | agree | - | - |

## Unresolved

1. `NODEMAP.md` (not touched), row `dg-obstruction`, repeats the referee's "no strict ordinary-norm contraction at all heights"; the node and the dagrow say `0 < b <= 2J`, which is what is proved (point 3).
2. `dg-halfplane`, remark *Attribution*: the readings of the hypotheses of Froese-Hasler-Spitzer, Sadel and `arXiv:0912.0294` (and the citation "J. Funct. Anal. 230 (2006)") are taken from `LIT_moebius.md` (lines 10 to 35, 77 to 83, 284); REPORT52 and REVIEW52 cite the note, not those hypotheses. Consistent with the note; left. The remark is outside the statement.
3. `dg-halfplane` (e): the extension to an arbitrary subgraph of the induced graph is the transcriber's formulation (the proof covers it; recorded as Reading (ii)); `dg-halfplane` (d): the formulation of the layered stack with degree at most four is likewise the transcriber's (Reading (ii) of the old numbering, now (iii)).
4. `dg-sweep` (a)(ii): the summation formula `sum varpi_{i-1} w_i` is the transcriber's formalisation of two sentences of the referee; routine, left.
5. The explicit tensor-product model of the registers in `dg-circuit` (head register and oscillator of a site) is the transcriber's reading of the generator of `tt-certificate` (remark *Reading* (i)); nothing in the statement depends on it.

## Counts

Displays compared: the eight numbered displays (1) to (8) of REPORT52 and the unnumbered displays of its sections 3.3 and 3.4 (the probability bound of 3.3 step 3, the definitions of `U_*`, `B_*`, the selected-inverse recurrence, the residual-formation bound, the retraction and the `eps_j` identities): 13 displays; the node displays: 7 (`dg-halfplane`), 1 (`dg-obstruction`), 2 (`dg-corners`), 3 (`dg-ranks`), 7 (`dg-sweep`), 1 (`dg-cylinder`), 0 (`dg-circuit`), tables 1 to 6 (`dg-numerics`): 27 displays and tables. Numbers compared digit for digit: about 230 (tables) and about 60 (scalars).
Corrections by severity: A: 0. B: 3 (`reviews/dg-halfplane.md` lacked the list of what was not reproduced; `dg-sweep` lacked the remark *Check*; `rename/dg.md` completed from the finished nodes). C: 25 (dg-halfplane 6: the misattributed "radius 320", the renames of `F`, `F(n)`, `h`, `d` (also in `dg-corners`, `dg-ranks`), Reading (ii); dg-obstruction 7: the parenthetical in (b), the reading of "at all heights", the renames of `h`, `h_l`, `xi`, `M`, the review record; dg-corners 1: review record; dg-sweep 5: the citation for the shells, "the boxes contain", `kappa_n`, `F_i`, `rho`/`V_r` declaration; dg-numerics 1: the dependency citation; dg-circuit 2: the renames, the review record; dg-cylinder 1: Reading (iv); dagrows 2: the check columns of `dg-halfplane` and `dg-corners`). No severity-A correction.

## Owner's decisions (2026-12-05)

1. **Severity A.** None found; nothing to decide. The three severity-B additions (what the referee did not
   reproduce exactly, in `reviews/dg-halfplane.md`; the `Check` remark of `dg-sweep`; the completed
   `rename/dg.md`) stand.
2. **dg-obstruction (a), "at all heights".** The node says what is proved: the derivative of one layer at g = 0
   has norm 4J²/b², so the map is not a strict operator-norm contraction for 0 < b ≤ 2J, and a contraction valid
   at all heights is false; nothing is claimed for b > 2J. The NODEMAP row is reworded to match.
3. **dg-halfplane (d), (e): layered stacks and hopping on a subgraph.** Left: the proof covers them, REVIEW52
   section 1 item 4 gives the layered form, and the generality is marked as a reading. The status `checked` rests
   on the clean symbol (independent derivation, exact tests at rational decaying roots), the two imaginary-part
   identities and the two closed-form values, as the review record now says; the bounds themselves were read,
   not recomputed.
4. **dg-sweep (a)(ii), dg-cylinder (L ≥ 2m+1), dg-circuit (the register model).** Left as marked readings; none
   strengthens a statement.
5. **Attribution in dg-halfplane.** The readings of Froese–Hasler–Spitzer and of Sadel come from
   `LIT_moebius.md` (a search note, reading levels stated there) and stay in a remark, outside the statement.

The audit's table of supplied passages has no entry of new mathematics. No supplemental referee pass is
commissioned for this prefix.
