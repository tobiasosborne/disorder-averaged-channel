# Audit of prefix v (REPORT20, REVIEW20): the fixed-disorder time scale on the Gaussian chain

Method: every statement and every display of the proofs of the seven nodes was compared with REPORT20 and REVIEW20
through `consolidation/rename/v.md` (constants character by character through the rename table); the review records were
compared with REVIEW20 (line numbers checked against the file); the `\nref` citations were checked against the cited
nodes' own text (`s-remainder`, `u-transfer`, `u-riccati`, `g-path`, `g-clt`); the dependency lists were checked by
script against the `\nref` citations inside `statement` and `proof`. "R" = REPORT20, "V" = REVIEW20. Line numbers are those
of `cat -n`. Where V's list "Statements that may enter the record as accepted" (V 167-268) differs from R, V is final.

## The six points

1. **The physical profile (NOT PROVED).** Display (17) occurs in exactly two nodes: `v-profile` (status `conjecture`, no
   `proof` environment) and `v-riccati` (c), where it is the hypothesis (3) with the sentence "Hypothesis (3) is not proved here
   ... Nothing in this node asserts that (3) holds"; the provenance of `v-riccati` says that (17) is not part of the node.
   `v-pinned` says in its first paragraph, in bold, that the law is auxiliary, "not the physical profile", and lists what the
   physical observable has in addition. `v-curvature` defines `s_h` as `2\sqrt{v_h}` and says in its remark `Check` and in
   `Scope` that the identification with the profile scale is not asserted and is subject to (17). The numbers
   `s_h = 1.308638, 2.291799, 3.054915` occur only in the remark `Check` of `v-curvature` ("Deterministic numerical check, no
   interval certification"; the second column of the table is the angular representation, 3.055182 at disorder 12 as in R
   section 7) and in the review record of `v-curvature` (same labelling); the dagrow says the same. Nothing about `T_f(d)`
   beyond `c\sqrt d <= log(JT_f(d)) <= (C+1)\sqrt d` (`v-crossing` (4), `d >= d_0`, `0<h<=1/16`) is stated anywhere: in
   `v-profile` the statement says "Nothing is claimed about the first crossing" (one phrase, "constants unrelated to `s_h`",
   was a claim; replaced by "constants ... not identified with `s_h`"); `v-crossing` `Scope` says the scale is not identified.
   No leak.
2. **The constants of V's accepted statements 1 and 2.** Compared character by character after substituting back the
   renamings: `b -> b_flat`, `gamma -> gamma_flat`, `C_*`, `u_*`, `R_*`, `K -> sfK`, `G -> frak g`, `a_*`, `U -> sfU`,
   `B -> sfB`, `D -> sfD`, `s=1/2`, `c_s` (Euler Gamma written `Gam`), `a_s = h^s c_s`, `u_h`, `b_0 -> beta_0`, `V`, `V_1`,
   `k_0`; `epsilon`, `A_0`, `J_0`, `c`, `L_0`, `C`, `X_0` and the seven entries of the maximum in `d_0` (`2D+100, X_0,
   [A_0(200+log(4k_0))/eps]^4, 4log(J_0/eps), log(A_0/eps)/|log b|, [500+10log k_0+|log(h/2)|+log(100/eps^3)]^4,
   [4+|log gamma|+log(V/eps)]^4`); `c_E = (1-m_*^2)/(256h^2) int_{|k|<=h/K} k^2|hat phi|^2` and
   `beta e^{-E^2/2} <= lambda_E <= beta e^{-c_E E^2}` (`b e^{-E^2/2} <= mu_E <= b e^{-c_E E^2}`); the three cases of the upper
   bound on `p*_n(E;X)` (`1`, `(H+1)/sqrt n`, `n/H^2+e^{-H/8}`); the two bounds on `P_*` (`2e^{-1/2}V^{-1}b^{d-1}d^{-2}` and
   `V b^{d-1}d^{-3/2}/((1-b)sqrt(d-1)) int_{|x|>=y} e^{-c_E x^2}dx`, `d >= ceil(2D+2)`, `y>=0`); the noncompact static
   contribution `4 pi h M^2 d (gamma/2)^{d-3}/(1-gamma/2) + 2e^{-(d-4h)^2/2}` for `d>K+1`; `Q_d(inf) = Theta_h(b^{d-1}d^{-2})`.
   All identical. One range was overstated in the statement of `v-marks` (c) (see the table). The Euler `Gamma` of `c_s` is
   `Gam` and the matrix `Gamma` never occurs in `v-marks`, `v-bridge`, `v-crossing`.
3. **The writer's four flags.**
   (i) `k`: R prints `k = floor(l/6)-1 >= l/12-1`, V prints `k >= l/8` for `l >= 48`. Both are true (`floor(l/6)-1 >= l/8`
   for `l >= 44`). Downstream only `B^5` in (2) and `j >= l/(30B)` (used for `l >= D` only) occur; both hold with either, since
   `l >= D` makes `l/12-1 >= l/13` and `k delta/2 >= l/(26 B)`. The node now prints V's `k >= l/8` and mentions R's weaker
   version; the review record is changed accordingly. Constants consistent.
   (ii) The six-step bounds at tilt `-1+vartheta` with the shell exponent enlarged by 6: the step is in R (section 6 step 3,
   first paragraph), V accepts it only in the general form (V 120: "the six-step upper/lower bounds with the radial exponential
   moment give a positive eigenfunction bounded away from zero and a stochastic transform with an angular minorization"),
   without the enlargement or constants. The node marks it in the proof step and in `Reading` (iii), and now says that only
   the qualitative conclusion is used; no constant of the enlarged bounds enters. It is in a proof step, not in a statement.
   (iii) `s-remainder` (a), (c), (e), (f): its statement and proof are for the square lattice (a path graph on `Z^2`, root
   with four neighbours, `D_L`, `X`, `mu_SAW` of the animal sums). (a) applies as written, because an interval or half-line is
   an induced subgraph of the lattice with a unique path between two sites. (c), (e), (f) are used by R on the chain with two
   neighbours ("on the line there are only two neighbors"; "its walk bound uses only degree at most four") and V accepts
   that use (V 14); `s-remainder` does not state them for the chain. The node's `Reading` (iv) said "as the report and the
   referee do" and that "the chain is an induced subgraph of Z^2" for all four parts, which suggested that the lattice
   statement covers them. Rewritten: (a) as stated, (c), (e), (f) as R's and V's own application, not a consequence of the
   lattice statement; (b), (d), (g) and the animal sums are not used. The review record has the same sentence.
   (iv) `v-marks` identifies `beta = ||B_g|| = 2Mh Lambda(0)` through `u-transfer` (c) and `g-path` (d), not R's section 6
   step 3 (which is the angular-pressure identification, in `v-pinned` step 1). Checked: `u-transfer` (c) states
   `||B|| = b = 2Mh Lambda` with `B = N I N`, `N` the Gaussian of variance `1/(2h^2)` (= `D_g`), `Lambda = lambda_max(Gamma)`,
   `Gamma_ij = zeta^{i+j}K_{i-j}(zeta)/sqrt((2i)!(2j)!)` (= `Gamma(0)` of `g-clt`); V names "the Bessel partition-function
   identity of g-path (d), equivalently the base identity in u-transfer" among the proof inputs of statement 2. The citation is
   right and is marked (`Reading` (ii), review `Gaps`). It avoids a dependency of `v-marks` on `v-pinned`.
4. **Notation shared with `u`.** `Gamma(vartheta)`, `Gamma_*`, `Lambda`, `Lambda_0 = Lambda(0)`, `b = 2Mh Lambda`, `zeta = h^2`,
   `Z_h = K_0(zeta)`, `v_h`, `s_h`, `varsigma` agree with `rename/u.md`, the dictionary entry "the chain", and `u-transfer`,
   `g-clt`. R's `beta` (section 6.6) is `b` (sfb) throughout `v-marks`; `beta_l, beta_r` (leads) and `beta_0` are lead norms
   and their bound, kept apart from `b`; `b_flat` is the explicit bound. `s = 1/2` is the exponent and `Gam` the Euler
   function in `c_s`; `s_h` and `sfs_E` are different symbols. In `v-curvature` `ell = log(1/h)` was used in the statement
   without definition (it was in the `\units` line only): defined.
5. **Dependencies.** Checked by script: for each of the seven nodes the `\nref` ids of `statement` + `proof` equal the
   fourth argument of `\nodehead` and the "depends on" column of `dagrows/v.md`. `u-early`, `u-late`, `u-crossing`,
   `u-strong`, `g-joint` occur only in remarks (`v-crossing` `Comparison, not dependency`, `v-curvature` `Scope`). `v-marks`
   cites `g-clt` in the statement (definition of `Lambda(0)`), `v-riccati` cites `u-riccati` (a), (1), (2) and step `<1>3`
   (checked: they exist, (1) is the transition `P_z` of R16 (20)). All cited nodes are `accepted`.
6. **Readings.** `v-bridge` `Reading` (i)-(iv), `v-marks` (i)-(v), `v-riccati` (i)-(iii), `v-pinned` (i)-(v), `v-curvature`
   `Reading`, `v-crossing` `Reading`, are marked as the transcriber's and none strengthens a statement. One reading was
   missing: the observable `W_l` in `J_l(W_l)` of (4) (R does not define it on a loop); added to `v-bridge` as (iv).

## v-bridge: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step 1.3 / 2.2 | R 69; V 28 | printed R's `k >= l/12-1` with V's `k >= l/8` in a parenthesis; V is final | B | corrected: V's `k >= l/8` primary, R's weaker version in the parenthesis; remark `Scope` rewritten; both consistent with the later constants |
| step 1.3 / 2.2, the bound `B[4/sqrt(k delta/2)+4/(k delta)] <= B^5/sqrt l` | V 28 | V's sentence, not marked as V's | C | marked (REVIEW20 section 1 <1>3) |
| remark `Reading` | R 84-91 (J_l(W_l) not defined on a loop) | the meaning of `J_l(W_l)` was not stated | C | added as reading (iv): cut weight `W^{(0)}`, equal by cyclic invariance to the cut average of the proof; does not strengthen (4) |
| review record, `Gaps` | V 28 | said the node prints R's `k` | C | corrected; reading added |
| statement (1), (a)-(f), (2)-(5); steps 1.1-1.5 (about 40 formulas, constants `.01`, `.4`, `4`, `200`, `16e`, `.02^4`, `202^6`, `(j+2)^6`, `(j+2)^{18}`, `1/[2(j+2)^6]`, `2B+32B^4`, `4/sqrt(k delta/2)`, `4B^5 sqrt l`, `l/(30B)`, `e^{-B^{15}}`, `1000/j`, `6e^{-j/6}/sqrt j`, `4(1+j)e^{-j}`, `(2H+2j+5)`, `100 e^{-H/8}`, `13 e^{4G}`, `[2a_* m(I)]^2`) | R 33-102; V 18-41 | identical up to the rename table | - | none |
| dependencies | R | `dictionary` only; no `\nref` in statement or proof | - | none |
| status | NODEMAP | `accepted` | - | none |

## v-marks: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), first sentence | R 136; V 56, 211 | "Then for every `E`, conditional on arbitrary leads, `p*_n(E;X) <= 2 pi h M^2 mu_E^m O_m(X)`": the report states it in section 4 step 3 where `O_m` is the critical integral of `v-bridge` (defined for `|E| <= K`); V's statement 2 has `|E| <= K`. Outside the compact the report uses a different bound (`W_m<=1` and (1)) | B | corrected: range `|E| <= K` |
| remark `Reading` (iv) | R 202, 198; V 14 | claimed that `s-remainder` (a), (c), (e), (f) apply on the chain "as the report and the referee do (the chain is an induced subgraph of Z^2 ...)" which suggests that the lattice statement covers (c), (e), (f) | C | rewritten: (a) applies as stated (induced subgraph, unique path); (c), (e), (f) are the report's own application with two neighbours, accepted by V, not a consequence of the lattice statement; (b), (d), (g) not used; review record `Gaps` rewritten with V's sentence quoted |
| remark `Reading` (ii) | R 281, 343; V 233 | cites `u-transfer` (c) and `g-path` (d) instead of R section 6 step 3 | - | checked (point 3 (iv)); right; already marked |
| statement (a)-(g), (1)-(9); steps 1.1-1.8, 2.x (about 90 formulas: all constants of point 2; `2 sqrt(2 u_* h/sqrt(2 pi))`, `gamma^2/16`, `gamma^2/64`, `gamma^2/128`, `2 pi h M^2`, `(1+2 beta_0)`, `e_n`, `P_n = 2k_0(n+1)^{10}e^{4H}`, `eta k_0^5 (n+1)^{28}e^{5H}`, `eta Z_n`, `4(n+1)eta Z_n/(pi eps)`, `e^{-2eps}`, `1-8eps`, `2 h^{s/2}a_s^{L/2}sqrt(c_s(1+2a_s/(1-a_s)))`, `2e^{-(A/2-4h)^2/2}+4eta/(pi A)`, `(1-m_*^2)s^2/64`, `1-cos z >= z^2/4`) | R 105-202, 333-358; V 43-93, 169-233 | identical up to the rename table | - | none |
| step 1.7 (Repair, points 1-4 of V 75-87) | V 75-87 | compared line by line: the four points transcribed; "with the same V" and "no constants change" are V's | - | none |
| remark `Repair` | V 8, 73 | correct; says that result 1 needs no joint radial limit (V 71, last sentence) | - | none |
| dependencies | R; V | head `v-bridge, g-marked, s-remainder, g-path, g-clt, u-transfer` equals the citations in statement and proof | - | none |
| status | NODEMAP | `accepted` | - | none |

## v-crossing: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (1)-(3): `epsilon, A_0, J_0, c, L_0, C, X_0, d_0` (seven entries of the maximum) | R 209-232; V 196-208 | identical (`b -> b_flat`, `gamma -> gamma_flat`, `A_0 -> script A_0`, `J_0 -> script J_0`) | - | none |
| statement, (4) and the sentence on every earlier time | R 5-9, 233; V 99, 189-192 | identical; the definition of `T_f(d)` is V's (R: "the first ordinary-window crossing"), marked in `Reading` | - | none |
| steps 1.1-1.3 (`d >= max(1000, K+1, 16(1+4h+|log gamma|), e^4C_*^2/gamma)`, `J_0 e^{-d/4}`, `3 eps`, `5e eps`, `14 eps`, `2 V^2 u_h n^{-4}`, `(C-10 sqrt2 L_0) sqrt d`, `e^{sqrt d} >= d^2`, `(1+X)e^{-X}`) | R 215-245; V 97-103 | identical | - | none |
| `\nref` in statement and proof | - | `v-marks, v-bridge, g-marked` = head = dagrow; `u-early, u-late, u-crossing, u-strong, g-joint, v-profile` only in remarks | - | none |
| anything about `T_f(d)` beyond (4) | - | none found in any node | - | none |

## v-riccati: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (a) `(a',w')`, `K^surv`, `T_z`, `I_d`, row mass `<= 1`, `0 <= T_z <= M`, (2) | R 251-262; V 107, 235-248 | identical | - | none |
| (b) | R 271, V 116, 248 | existence, positivity, equality with `lim I_d(eta)`: as R and V | - | none |
| (c) and (3) | R 264-273; V 109-118, 248 | the hypothesis (17) is stated as a hypothesis only; quantifier ("`xi` fixed, every `u>0`") is the transcriber's, marked (`Reading` (i)); proof as R 273 with the extra remark `(use (3) at u=k+1)` | - | none |
| steps 1.1 / 2.1-2.3 | R 262; `u-riccati` (a), (1), (2), step `<1>3` | citations checked in `u-riccati` | - | none |
| dependencies, status | | `g-marked, g-clt, u-riccati`; `v-profile` only in remark and `\texttt` | - | none |

## v-pinned: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| remark `Reading` (iii), step 1.1 | R 281; V 120 | tilted six-step bounds at `-1+vartheta` with "shell exponent enlarged": the node said "the enlarged version is the report's" without saying what the referee accepted | C | rewritten (point 3 (ii)); step 1.1 points to the remark; review `Gaps` rewritten with V 120 quoted |
| statement (a)-(c), (1), (2); steps 1.2-1.5 (`delta/4`, `1-delta/2`, `64 B^2/delta`, `128 B^2/delta`, `delta/(256 B^3)`, `3 v_h vartheta^2`, `2|vartheta|^3/r^3`, `l/(20k)`, `x^2/7`, `140k`, `B^{20}m^2`, `6jB^{10}+4 sqrt j B^{10}+B^{10}`, `5B^5 D^{1/3}`, `400 B^{25}D^{1/3}/(k eps^4)`) | R 281-331; V 120, 135-139 | identical | - | none |
| first paragraph of the statement | - | says in words: auxiliary law, not the physical profile | - | none |
| dependencies | | `v-bridge, g-path, g-clt, l-sqrt`; `v-marks, v-curvature` only in remarks | - | none |

## v-curvature: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (b) | R 291; V 263 | `ell` used in `L_e = ell + ...` and in "`ell >= 4`" without definition in the statement (only in `\units`) | C | corrected: `ell = log(1/h) = log(sigma/J)` added |
| statement (a), (b), (1)-(3); steps 1.1, 1.2.1-1.2.7 (`4`, `a`, `1.12`, `3/Z`, `512(1+k^{1/8})`, `256 u^{1/8}`, `4000(1+ell)^2`, `10000(1+ell)^2`, `12/Z^2`, `24000(1+ell)^2/Z^2`, `9375`, `9 zeta^2[...]/Z^3`, `50000`, `100000 sqrt3/L_e`) | R 277-303; V 120-133, 252-268 | identical | - | none |
| remark `Check` | R 364-372, 6; V 147-155, 268 | values `1.308638, 2.291799, 3.054915`; second discretisation `3.055182` at disorder 12; V's values; "no interval certification"; "checks of a formula by two representations, not tests of (3)" (`ell = .837, 1.792, 2.485` are outside `ell >= 4`) | - | none |
| `s_h` as the physical scale | R 13; V 268 | not asserted anywhere in the node | - | none |
| dependencies | | `g-path, g-clt`; `v-profile, u-strong, g-joint` only in remarks | - | none |

## v-profile: corrected

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement, last sentence | R 5-9; V 7-12 | "with constants unrelated to `s_h`": a claim the report does not make | C | replaced by "with its explicit constants `c, C+1`, which are not identified with `s_h`" |
| statement (1), status `conjecture`, no `proof` | R 264-270; V 9, 109-118 | (17) with `F`; "for every `xi, u > 0`"; NOT PROVED | - | none |
| remarks `Not proved`, `Why two-sided comparisons ...`, odds 55 / 80 / 70 %, `d = 9` numerics | R 419-430; V 141-142 | identical; the odds are labelled the author's, subjective | - | none |
| dependencies | | `v-riccati, v-curvature, l-sqrt` | - | none |

## Unresolved

1. `v-marks` (c): R states the comparison `p*_n <= 2 pi h M^2 mu_E^m O_m(X)` without a range of `E`; the node now says `|E| <= K` (V's statement 2). If the owner wants the inequality at every `E`, the definition of `O_m` and `mu_E` for `|E| > K` is needed (not given in R or `v-bridge`).
2. `v-marks` / `s-remainder` (c), (e), (f) on the chain: the application is R's and V's (V 14), not a theorem of the lattice node. The owner may want a chain version of `s-remainder` (c), (e), (f), or a remark in that node; left (not my file).
3. `v-pinned` step 1.1: the shell-exponent enlargement is R's; V accepts the step only qualitatively. Left as marked.
4. `v-marks` (g): `b = 2Mh Lambda(0)` is cited to `u-transfer` (c) / `g-path` (d), as V names it; R derives it in section 6 step 3 (node `v-pinned` step 1.1). Both routes are accepted; the node uses the first.
5. `v-bridge` (e): the meaning of `J_l(W_l)` is the transcriber's reading (reading (iv)).
6. `v-crossing`: the definition of `T_f(d)` is V's (R is less precise); R's "`eta = 1/(2S)`, `S = sigma T`" is written `1/(2 sigma T)`.

## Counts

Displays and formulas of statements and proofs compared: about 290 (v-bridge 45, v-marks 110, v-crossing 25, v-riccati 15, v-pinned 35, v-curvature 45, v-profile 5, plus the tables and numbers of the remarks `Check`). Corrections: A 0, B 2 (v-bridge `k`; v-marks (c) range), C 7 (v-bridge 3 including the review record, v-marks 1 plus review record, v-pinned 1 plus review record, v-curvature 1, v-profile 1; some counted per place). No A, in particular none in an accepted statement beyond the one B range of `v-marks` (c).

## Commands

`nodes/test.sh v`: COMPILED (38 pages), no missing characters, no overfull box wider than 5 pt. `tools/dag.py assemble`: dag.md written, 255 rows; "no dagrow for" rows of prefixes `z`, `q`, `qc` (other agents). `tools/dag.py check` (last run): 20 errors, all on rows `q-*` and `qc-*` (nodes missing or dependency lists differing; other agents); none on a `v` row; the note `f-target: open but has a proof environment` is not mine. The counts change as the other agents write.
