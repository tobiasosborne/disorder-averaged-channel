# Audit of prefix u (REPORT16, REVIEW16): the Gaussian chain at fixed disorder

Method: every statement and every display of the proofs of the eleven nodes was compared with REPORT16 and REVIEW16
through `consolidation/rename/u.md`; the review records were compared with REVIEW16 (line numbers checked against the
file); the `\nref` citations were checked against the cited nodes' own text; the arithmetic of the transcriber's
readings was recomputed. "R" = REPORT16, "V" = REVIEW16. Line numbers of R are those of `cat -n`.

## The six points

1. **The bridge profile.** It is stated only in `u-profile` (status conjecture, no proof environment). `u-riccati`
   states the exact identity (2) (R (21)) and the conditional sufficiency (c) (R (22) as a hypothesis, with a constant
   in place of D(xi)); the word "Brownian bridge" occurs there only in a remark that denies it. `u-strong` (b), (c) and
   `u-crossing` mention F only for the joint strong-disorder window (accepted statement 4). No leak. One extra claim was
   found in `u-profile` itself (see its table: the first crossing); removed.
2. **Renaming.** Every display of the statements and the main displays of the proofs were substituted back and compared
   symbol by symbol: Gamma, Lambda, b = 2MhLambda versus the dictionary base 4Mhl (kept apart everywhere; the only
   occurrences of 4Mhl are in `u-rate` (c) and `u-strong`, both as the leading base), Gamma_ij = zeta^{i+j}K_{i-j}(zeta)/sqrt((2i)!(2j)!) with zeta = h^2
   (also the tilted order i-j+theta/2), the constants of (10), (12)-(16), (19), (23). Two errors found (u-rate step 1.5.1, u-late
   step 1.2.1), both in the proofs; the statements are exact. The rename table lacked one display row (u-late (2)); added.
3. **Derived instead of cited.** All of them are the referee's own derivations, not new mathematics: rank-one averaging
   (V <1>1, <1>3 of section 1), Gaussian tail (V <1>6), box gap estimate (V <1>7), one-sided substitution and Duhamel
   propagation (R 5.1-5.2, V section 2 <1>1), high-energy expansion (R 6.2 <1>6, V <1>13), error combination and crossing
   (R 8 <1>3-<1>4, V section 4 <1>1-<1>4). Faithful. Exceptions: u-obstruction step 1.3 and u-late/u-early glosses, see the tables.
4. **Dependencies.** u-separation on u-late, u-transfer: used (constants alpha, q, vartheta_0, A, C_0, the power bound).
   u-early on u-late: used (constants, contours, floor). u-obstruction on u-late: used (the Cauchy-Schwarz omitted-row
   argument is re-run); u-transfer and u-riccati occurred in its statement only as descriptions of what fails: changed to
   `\texttt`. u-rate on b-chain: the limit Z(Lambda-Z) -> pi^2/8 of statement (c) is not derived by R or V; both cite
   b-chain for it, so b-chain is used and stays (the same limit is also printed in g-path (d) (5); redundant, not wrong).
   Mismatches between head and body corrected, see the tables (u-late, u-strong, u-riccati, u-profile, u-transfer).
5. **Readings.** (i) kappa in {1,2} in u-transfer (d): marked; W^{kappa-1} is exactly "multiply the integrand by W";
   fine. The generalisation to a Borel set of energies is immediate, not marked, harmless. (ii) u-late (d) (i)-(iii) and
   "accuracy epsilon": marked; recomputed: the four quantities <= eps/10 give (4 eps/10)/(1-eps/10) < eps (V section 2 <1>8), the
   exponent -a^2 n/(4A) = -100 n log x/d <= x^{-100} for n >= d with K_h = 20 sqrt(A) is right, the onset list equals R 6.1 step 3. Does not strengthen.
   (iii) u-early (c): marked; the chain H <= 2c'sqrt(d/log x), m <= C_m H^2, 2^{-floor((d-1)/m)} <= 2x^{-100},
   (C_*^2/d)^d <= b^d e^{-4d}, the bracket <= 4x^{-40} all recomputed, correct. (iv) u-riccati: a constant in place
   of D(xi): sound (fixed xi), marked. (v) u-profile: unspecified h_0: marked, equivalent to "sufficiently small". (vi) u-obstruction
   H1-H4: marked; the step 1.3 elaboration was not marked as the transcriber's; now marked. (vii) u-strong
   h <= b <= 3 l h: recomputed from u-rate (2) (b >= 4Mhl >= h; b <= 2Mh(2l+0.21+pi^2/(8l)) <= 3lh), also .99 l <= r <= l, D_h <= 4h^{-2}, C'_h <= h^{-2},
   exponents 1.98(d+1)-2 and 15.84(d+1)-d-2: correct; marked in the Reading remark.
6. **u-numerics.** The table, the sample sizes (32 chains of length 1024 at each of sigma/J = 2.309, 6, 12; 93 launch sites
   128, 136, ..., 864), the grid, the thresholds, the bootstrap intervals and the largest-block shares agree with R section 9; everything is labelled sampled; both 0.031 (R) and 0.030 (V rerun)
   are recorded. Faithful.

## u-transfer: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1 step 2.3, last sentence | R 3 <1>1 last sentence; V <1>1 last sentence (line 29) | cites g-marked (a) in the proof ("valid ... different chart"), a comparison, not in the head list | C | moved to the `Scope.` remark with `\texttt` |
| `Repair.` remark (iii) | V line 9 | attributes to REVIEW16 a repair "statement (d) for both marks" that the referee does not list; the third item of V's summary row is the full-line correlator (done in u-rate) | C | corrected |
| reviews/u-transfer.md, Repairs 3rd bullet | V line 29 | same attribution | C | corrected |

All other displays (1)-(5), steps 1.1-1.8, constants D_h, W, norms M/(h sqrt 2), the principal determinant zeta^2(K_0^2-K_1^2)/2, c_k, sum c_k^2 = pi^2/8, the reduction (4): identical to R/V.
Statement (d) conditional bound M b^{(n-2)+} and (e): identical. Head `g-path` matches body.

## u-rate: corrected (A, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.5 step 2.1 | R 4.2 (line 91): "probability of modulus above 32"; V <1>10: Pr(|a_j|>32h^2) <= 2M/32 | node says the boundary diagonal resolvent has modulus above 32h^2 with probability <= 2M/32 (false as written: a = h^2 G, the resolvent threshold is 32) | A | corrected: modulus above 32, i.e. |a_j| > 32h^2 |
| (c), (2), step 1.7 | R 4.5, V <1>12 | all constants (2/l^2, 0.21 + pi^2/16, z, c in (0.1,0.2), Z >= 2l, a < 0.01) recomputed and identical | - | none |
| (d), (3); steps 1.1, 1.2 | R 4.1, V <1>7-<1>8 | identical, including 8(1+K)N^2/sqrt S, C_h, C'_h | - | none |
| step 1.7 step 2.5, head b-chain | R 4.5 last sentence; V <1>12 | used (limit not derived); redundant with g-path (d) (5) | - | left, see Unresolved 2 |

## u-separation: corrected (C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.2 | V <1>2 | cited "u-late (2)" for ||K_E^j|| <= b^{j-1}(q/b)^{j-2}; (2) of u-late is the density bound, the operator bound is in u-late (a) | C | corrected to (a) |
| statement (1), steps 1.1-1.4 | R 9 item 2, V <1>13 | identical; arithmetic of step 1.3 recomputed | - | none |

## u-late: corrected (A, C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.2 step 2.1, last clause | R 6.1 <1>1; V <1>7: "the two-tail bound is at most 2 mu^{m-1}/4^m <= 1/2, valid already for m=1" | node: "each tail is at most 2mu^{m-1}/4^m <= 1/4"; false at m = 1 (1/2 > 1/4) | A | corrected to the two tails together, <= 1/2 |
| step 1.2 step 2.1, identity Z^op_m = (Gamma^m)_00 | R 6.1 <1>1; V <1>7; head lists g-path, body never cited it | uncited use of g-path (b), (d) | C | citation added |
| statement (a) second part, step 2.6 | R 6 step 2 (line 147), V <1>2 | operator form of the bound for |E| > E_* is the node's reading of "pairing", correct | - | none |
| (1)-(9), D', B_*, J', C'', (i)-(iii) | R 6, 6.1; V <1>2-<1>8 | identical; recomputed (2^{-j}/pairs, E Z_i <= B_0^{d-i}, omitted-row bounds x^{-77}, x^{-36}) | - | none |

## u-early: corrected (C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.6 step 2.5 | R 6.2 <1>6; V <1>14 | cites "step <1>3 of u-late" for the floor; the floor with B_* is in u-late (3) and step 1.8 step 2.1 | C | corrected |
| (1)-(4), constants, steps 1.1-1.6 | R 6.2; V <1>9-<1>15 | identical; arithmetic of the onset recomputed | - | none |

## u-crossing: corrected (C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.1 | V line 148 | limit of the ordinary mean cited as u-rate (a), (e), which does not state the time limit; head has no u-rate | C | replaced by u-late (c), (4) with L as in u-late step 1.3 step 2.5; head now matches |
| (1), steps 1.2-1.4 | V line 148 | identical in substance (the explicit two-sided inequality is the combination of u-early (c) and u-late (d), recorded as a reading) | - | none |

## u-riccati: corrected (C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, "as in u-late" | - | u-late cited in the statement, absent from head and dagrows row | C | u-late added to head, dagrows row and review record |
| step 1.3 | R 7 <1>3; V <1>2 | plateau limit cited u-rate (e) only | C | u-late (4) added |
| (20)-(22), steps 1.1-1.5 | R 7; V <1>1-<1>2 | identical; the Laplace/moment computation recomputed (2 sigma eta_u = u/T_d, Q^A = int y e^{-y} Qbar(y/(2 sigma eta)) dy) | - | none |

## u-strong: corrected (A, C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.3 step 2.2 | R 8 <1>2: "the image contains the K/2 cube and is inside the 2K cube"; V: "K/2 cube maps inside the K cube whose image lies in the 2K cube" | node: "the image of the K/2 cube contains it and lies inside the 2K cube" (a different inclusion) | A | corrected to the report's inclusion (image of the physical K cube contains the K/2 cube, lies inside the 2K cube) |
| statement, first sentence; step 1.1 step 2.2 | - | `\nref{w-window}` in the statement and proof, not in the head; comparison only; "squared-lattice" | C | `\texttt`; typo |
| head and body | V line 216 | u-late cited (statement, step 1.4 step 2.4) but missing from head; u-transfer and g-marked in head, never cited | C | u-late added (head, dagrows); u-transfer cited for b, r, D_h in step 1.1 step 2.1; g-marked (a) cited in step 1.4 step 2.3 (V lists it as an input; the time test of w-retained (e), (f) tests the normalised row) |
| (1), (2), steps 1.1-1.5 | R 8; V section 4 | identical; recomputed (static, dynamic exponents; 2*10^4 e^{-(1/12-.002-1/20)10000}; sqrt(3 pi/8) prefactor; strip volume loss 12(d+1)^{7/2} l^{-1/4}) | - | none |

## u-obstruction: corrected (C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement (b), step 1.2 | R 10 item 3; V line 206 | `\nref{u-transfer}`, `\nref{u-riccati}` in statement and proof as descriptions of what fails, not in the head | C | `\texttt` (u-late, used, stays) |
| `Reading.` remark | R 10 item 4; V line 206 | step 1.3 (derivation of o(1) and e^{2H}/S from H1-H4) is the transcriber's elaboration of one sentence and was not marked | C | sentence added to the remark; mathematics unchanged |
| (a), two-site entry h/[(v_1-E)(v_2-E)-h^2], H = C sqrt(d log(d+1)), L = ceil((1+32/r)d^2) | R 10 items 3, 4; V line 206 | identical | - | none |

## u-profile: corrected (A, C)

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, last sentence | R summary item 3, 7 <1>3, 11 item 2; V NOT PROVED | "and then log(JT_f(d))/(s_h sqrt d) -> F^{-1}(f) for every 0<f<1": in neither source, and not implied by pointwise convergence of f_d(T_d) without time monotonicity | A | removed; replaced by an explicit statement that nothing is claimed about T_f(d) |
| head | - | u-late cited in the statement, not in head | C | added (head, dagrows) |
| remark `Not proved` (iv) | R 7 <1>4 | item (iv) is the report's, listed among the referee's findings | C | attributed |

## u-numerics: faithful

| location | source | what differed | severity | action |
|---|---|---|---|---|
| table (21 entries), h = 0.4331, 0.1667, 0.0833, sample sizes, thresholds, grid, intervals [2.96,3.09], [3.56,4.38], [5.76,7.55], shares, RMS 0.020, 0.031 (R) / 0.030 (V) | R 9; V line 196 | identical; "launch sites at distance >= 128 from the ends" is the transcriber's inference from 128 ... 864 on 1024 sites: correct | - | none |

## Unresolved

1. The Gaussian spectral tail 2 exp(-(K-4h)^2/2) is cited by u-rate, u-late (steps 1.3, 1.4) as "step <2>1 of step <1>7 of u-transfer",
   a proof step, because the statement of u-transfer does not print it (V <1>6 proves it). Left; the owner may add it as a part (g) of u-transfer.
2. u-rate head `b-chain`: kept (see point 4); g-path (d) (5) states the same limit.
3. u-obstruction (c): the forms of H1 and H2 ("summed over the landings with x_1 = n", constant p in both) and "Pi_low = the box plateau" are the
   transcriber's readings of R 10 item 4; the conclusion (relative error <= e^{2H}/S + o(1)) is V's sentence.
   Weakest node of the prefix as to faithfulness; no referee text beyond one sentence.
4. u-strong: "unique path of length n to n" (V) and "all four inequalities" (R) are copied unchanged; the notation L_E^{-t} (t = transpose, not time) is the referee's.
5. u-late (d), u-early (c): "accuracy epsilon" and "error epsilon" are read as the relative error of the fraction; the sources do not say.
6. u-strong head still lists g-marked although only a pointer cites it (V lists g-marked (a) as an input).

## Counts

Displays and formulas of statements and proofs compared: about 235 (u-transfer 18, u-rate 24, u-separation 8, u-late 55, u-early 40, u-crossing 6,
u-riccati 14, u-strong 30, u-obstruction 10, u-profile 5, u-numerics 25 numbers). Corrections: A 4 (u-rate step 1.5.2.1; u-late step 1.2.2.1; u-strong step 1.3.2.2; u-profile last sentence), B 0, C 12 (u-transfer 3, u-separation 1, u-late 1, u-early 1, u-crossing 1, u-riccati 2, u-strong 2, u-obstruction 2, u-profile 2, plus the rename-table row; some counted per place).
No A in an accepted statement; the four A errors were in proofs (three) and in the conjecture node (one).
