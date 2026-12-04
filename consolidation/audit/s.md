# Audit of prefix `s` (REPORT2 / REVIEW2)

Method: every node, review file and dagrow row read against `theory/large_t/REPORT2.md` and `REVIEW2.md`. After corrections `nodes/test.sh s` prints COMPILED (39 pages, no overfull box over 5 pt, no missing character; one font-shape warning only). Status in each `\nodehead` equals NODEMAP (series, remainder, rate, distance, coefficient, cesaro, cone, cofactor, energy: accepted; threshold: checked; numerics: numerics). All line references to REVIEW2 in the review files were checked and are right.

## The seven items the writer flagged

| # | item | finding |
|---|---|---|
| 1 | `\bar q` in (3) | Report leaves it undefined. The node defines it as the mean over all `k` sites, `k^{-1}\sum_{i\in U}q_i`. This is the only value for which completing the square in the common energy gives the report's prefactor `(2\pi)^{-(k-1)/2}/\sqrt k` (REVIEW2 line 76). The node already has a remark `Transcription` saying so. Faithful; it adds no claim. |
| 2 | `X_\theta` (section 3 step 2) | Report: "walks additionally by `e^{\theta x_1}`". The node adds "`x_1` the first coordinate of the endpoint" and "`\theta>0` admissible". Neither is in the report. The reading is the one under which `D_L\le 4e^{-\theta L}X_\theta` can hold and agrees with the row vector in section 3 step 9. It is a restriction of wording, not a strengthening. A `Transcription` remark was added to `s-remainder` and `s-threshold` saying so. |
| 3 | row vector `(e^\theta,1,e^{-\theta},1)` | Identical to the report in `s-threshold` (1). The report does not name the order of headings; recorded in the remark. |
| 4 | index ranges of the pivot polytope | The report gives none. The node's `0<t_i<2`, `S_i>0`, `B_{ki}>0` for `1\le k\le i\le d-1` is the only reading consistent with the report (pivots `p_1..p_{d-1}`, `A_i=i-\sum_{j\le i}t_j`, injection "at `k\le i`", sums over `j` from `k` to `d-1` and `k+1` to `i`). Kept; a `Transcription` remark (i) was added to `s-coefficient`. Listed under Unresolved because the report does not state the ranges. |
| 5 | `\bar C_d` | Report uses `C_d` for generic constants in step 8 and `M` for the cutoff; node writes `\bar C_d` and `\Upsilon`. Every occurrence checked (`e^{\bar C_d\sqrt\ell}` twice, `\Upsilon=\bar C_d\sqrt{\log\ell}`). The coefficient `C_d` of (13) is never confused with it. Rename table has the rows; the node now says so in a remark. |
| 6 | `\mathcal N_b(k)` | Report writes `\tau_b(k)` undefined; referee uses it with "the stated factorial cancellation". The node's definition `\sum_{\mathfrak t\to b}\prod_{ij\in\mathfrak t}k_{ij}` equals the directed-tree sum of `e-cone` and is what `1/(k-1)!=k/k!` gives. It makes the second equality of (2) a restatement and adds no claim. A `Transcription` remark was added to `s-cofactor` (before, the definition appeared only in a parenthesis inside the statement). |
| 7 | `s-rate` part (c) via liminf / limsup | Report: "bracket the lower and upper inverse exponential rates between `\theta` and `2\log b`"; the liminf/limsup form is the report's own display in section 4 step 5. (7) gives `liminf\ge\theta` and (8) gives `limsup\le 2\log b`, and `liminf\le limsup`, so both lie in `[\theta,2\log b]`. Equivalent to the report. A `Transcription` remark was added. |

## Per node

### s-series: corrected

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| statement (b), first sentence | 36 ("For a finite set U ... zero if an endpoint is missing, and zero if the endpoints are disconnected") | node said "for a finite set `U\ni o`", which leaves `\Omega_U` undefined for `U\not\ni o` although (2) sums over all `U\subseteq S`; "and" for the two zero cases | B | corrected; remark added |
| proof step 1,1 | 34 (Wiener's theorem) | dependency `in-rage` listed in `\nodehead` but never cited by `\nref` in statement or proof | C | corrected (`\nref{in-rage}` added at "Wiener's theorem") |

Displays (1), (2), (3) and the path formulas compared character by character: faithful. `\bar q` settled (item 1). Plaquette numbers 0.08186(6), 0.08202(15) correct and called sampled. Referee lines 9, 10, 72-76 correct. Report's "Section 2 gives an eigenvalue-free tree formula" and the M14/M25 sentence are in remarks (Not refereed). Nothing from the proof omitted.

### s-remainder: corrected (remark only)

Displays (4), (5), (6) and the bounds `C_h=3\|\rho\|_\infty+2h\|\rho'\|_\infty`, `2e^{-(K-4h)^2/2}`, `4e^{-(K-4h)^2/2}`, `2KC_hh^{s/2}\sqrt{2D_L(8L+4)c_sX}` identical. Proof steps 1 to 7 all present. Dependencies right.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (b) "`x_1` the first coordinate of the endpoint", "`\theta>0` admissible"; (d) "Assume `X<\infty`"; (g) "`K>4h`, sites in `B_L`, `R<L`" | 68, 76, 91-93 | wording not in the report; each only restricts or clarifies | C | left in the statement, `Transcription` remark added |

### s-threshold: corrected (remark only)

Every number compared: `2.693851` (statement (a), (b), steps 1,2 and 1,3), `1,604,149`, `17.39754`, `0.67057`, `17.40`, `15` steps, `16` stored vertices, `35`, `17`-step blocks, `31,164,683`, `s=2/3`, `e^\theta=1.43`, `0.3275`, `X<17`, `X_\theta<205`, `K=9`, `L=224`, `4\cdot10^{-13}`, `L=12`, ratio above `14`, `1+\sqrt2`, `z(1+z)/(1-z)`; all identical to report lines 95-102. Display (1) identical. Referee numbers in the Check remark (`0.6705704147`, `17.3975350869`, `17.3994187502`, `14.7415307503`, `3.590\cdot10^{-13}`, `5.62031\cdot10^{-17}`, `6\cdot10^{-17}`, `0.3789836`, `2^{64}`, iteration 36, slope 96) identical to REVIEW2 lines 86-90. The comment in `exact_cert.py` is correctly recorded as `Withdrawn` and does not appear in the statement.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (d) "extensions of an east edge by 17 steps" | 97 (says only "the number of extensions of an east edge"), REVIEW2 line 90 | "by 17 steps" comes from the referee | C | `Transcription` remark added |
| (d) `B` in `(I-B)v\ge\mathbf 1` | 102 | `B` undefined in the report; node does not define it either | C | recorded in remark, see Unresolved |

### s-rate: corrected (remark only)

Displays (7), (8), (9) and the unnumbered display: `[\sqrt{2K\|\rho\|_\infty D_d}+\sqrt2e^{-(K-4h)^2/4}]^2`, `(w^3/8)b^{-2d}`, `K_0=4h+3`, `2K_0\|\rho\|_\infty D_{l+1}<1/4`, `b=3+(K_0+\sqrt{2/\pi})/h`, `c>4\log b/\theta`, `0<\delta<c\theta/2-2\log b`, `\ell-\log\ell-\log(e\sqrt{2/\pi})+O(1/\ell)`, `2\ell+2\log(3+\sqrt{2/\pi})+O(h)`, `2+2\cosh\theta`, `s=1-1/\ell`, `a_s=e\sqrt{2/\pi}h\ell[1+O(1/\ell)]`, `0.3577`, "below 9": all identical. Proof steps complete. Referee numbers (`0.3576744`, `8.92619`, `b=7+(3+\sqrt{2/\pi})/h`) identical (line 98).

| location | source | what differed | severity | action |
|---|---|---|---|---|
| (c) liminf/limsup; hypotheses "admissible", `K>4h` in (a); `\|\rho\|_\infty=M` | 121, 130-136 | wording not in the report (item 7) | C | `Transcription` remark added |
| Check remark "for small `h`, `b=7+...`" | REVIEW2 line 98 | the identity `b=7+(3+\sqrt{2/\pi})/h` holds for every `h` given `K_0=4h+3`; "for small `h`" was misleading | C | corrected |

### s-distance: corrected (notation)

Displays (10), (11), (12), the trimer display and the first-order results compared: identical (`4\cdot3^{n-1}`, `4^n`, `h^{d+1-\alpha d}`, `0<\alpha<1/(d+1)`, `[h^\alpha,1]`, `[2,3]`, `4h^{1-\alpha}<1`, `(\sqrt\pi/2)h`, `1-2\sqrt\pi h`, `1/(2\pi\sqrt3)`, `\pi/\sqrt{1+2(h/u)^2}`, `2h^2/|u|`, `h^2\log(1/h)/\sqrt3`). All steps present. Referee lines 6-8, 28-42 right.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| step 1,6 / 2,2 "`\abs u=h^v`" | 170 | `v` is a potential in the same node (`v_0`, `v_x`, `v_{\mathrm{mid}}`); rename table already renames the same letter elsewhere | C | corrected to `\nu`; rename table row added; `Transcription` remark added |
| (d) "containing the axial segment" | 161 | added wording | C | recorded in the remark |

### s-coefficient: corrected

Checked: display (13) for `C_d` (`2^{d-1}\pi/((2\pi)^{d/2}\sqrt{d+1})`, `1/d!`, sum to `\lfloor d/2\rfloor`, `(-1)^j\binom dj(d-2j)^{d-1}`): identical. Recomputed from that formula (only to confirm the transcription of the printed values): `C_4=0.3796067`, `C_{11}=1.4473699`, `C_1=\sqrt\pi/2`; the ratio in (14) at `d=50` is 0.98717 against `1-13/(20d)=0.987`. Display (14): `\sqrt{3\pi/8}`, `(\sqrt{8/\pi})^d/d^2`, `1-13/(20d)+O(d^{-2})` identical; `f_d(0)=\sqrt{3/(2\pi d)}(1-3/(20d)+O(d^{-2}))`, `\log(\sin u/u)=-u^2/6-u^4/180+O(u^6)` identical. Error order `O_d(\ell^{-1/4})` and all step-8 exponents (`\ell^{-3}`, `\sqrt{20\log\ell}`, `e^{-\sqrt\ell}`, `\ell^{-1/3}`, `\ell^{-2}\le|r|\le\ell^2`, `m=d+2`, `e^{\bar C_d\sqrt\ell}`, `e^{-c_d\ell^{2/3}}`, `|\varsigma_d|\le3\log\ell`, `\sqrt{\log\ell}`) identical to lines 215-217. Sampled numbers (0.7701(87), 0.6043(94), 0.5830(98); 0.823(17), 0.452(14), 0.386(16); 24,576; referee 0.6243(28), 0.61327(66), 0.60186(52)) identical and called sampled. Steps 1 to 8 all present.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| statement, second paragraph: "the combinatorial factor is the volume `2^df_d(0)/d` of the central slice of `[-1,1]^d` divided by `d`" | 213 ("the relevant volume is `1/d` times the central slice ... this volume is `2^df_d(0)/d`") | the central slice has measure `2^df_d(0)`; the node, read literally, divides `2^df_d(0)/d` by `d` again, and "which equals" had no clear antecedent | A | corrected: "`1/d` times the central slice, that is the volume `2^df_d^{\mathrm{step}}(0)/d`; this volume is the finite sum ... in (1)" |
| Check remark and `reviews/s-coefficient.md` Gaps | REVIEW2 line 40 (neighbour limit `\sqrt\pi/2`) | node and review said the referee "checked `C_1=\sqrt\pi/2`" / "consistent with (13)"; the referee computed the neighbour limit `\pi\int\rho^2=\sqrt\pi/2` for `d=1`, not `C_1` of (13) | C | corrected in both |
| (no node text) | 189 (separate argument for the replacement of the full 2D graph by the straight animal; omitting it only computes a term) | passage not in the node | B | recorded in the new `Transcription` remark (iv) |
| polytope ranges | 207 | no index ranges in the report (item 4) | C | `Transcription` remark (i) |

### s-cesaro: faithful

(15) with `(1+\log T)^{13/2}/T`, `T\ge2`, `L=\lceil(8/\theta)\log(T+2)\rceil`, `4hT`, `(1+L)^{1/4}e^{-\theta L/2}`, `N=(2L+1)^2`, `\sqrt N\min(1,2/(Tg_{\min}))`, `1-2Ne^{-(K-4h)^2/2}`, `C(K+1)N^2r`, `K=4h+\sqrt{8\log(T+2)}`, `R(T)=o(\log T)` identical. All steps present. Referee lines 102-104 right.

### s-cone: corrected (references)

(16) `\sum_{j\ge0}\exp(16Jtv_j-2(\sigma t)^2v_j^2/k)`, `v_j=1+j/8`, `(2v-3/4)`, `e^{16Jtv}`, `4v^2/k`, (2) `O_h((1+\log\sigma T)^{13/2}/(\sigma T))+r(T)`, `17.40`, `21`, `12` identical.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| proof step 1,2 | 261 ("confirmed REPORT.md (3), the finite-degree variant at 12 and section 8.3") | cited as "the cone count of `e-count` ... of `e-cesaro`" without the displays given by `rename/e.md` | C | corrected to `\nref{e-count} (1)` and `\nref{e-cesaro} (1)--(3)`; the finite-degree variant is left unnumbered, see Unresolved |
| proof step 2,1 "`s=\sum_iu_i^+` as in `e-cone`" | 245 (`s` undefined) | definition supplied by the node (it agrees with `e-cone` and REVIEW2 line 106); not stated by the report | C | `Transcription` remark added |

### s-cofactor: corrected (dependencies, remark)

(1), (2), (3), `s_i=\sqrt{l_i}e^{-i\theta_i}`, `C_{ij}=K_{ij}s_j/s_i`, `\Xi=-K+\diag(\sum_jC_{ij})`, exponent `d_i-1+\delta_{ib}`, `\delta_a-\delta_b`, `z(A-D)`, `e^{z\sum D_il_i}`, integration by parts identical.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead` and dagrow | 253 | statement (b) and proof step 1,3 cite `\nref{s-series} (3)` but the dependency list had only `in-bhk, e-cone` | C | corrected in `\nodehead` and in `dagrows/s.md` |
| (2) `\mathcal N_b(k)` | 253 | definition not in the report (item 6) | C | `Transcription` remark added; also `A` = adjacency matrix |

### s-energy: faithful

(17) `|I|C_hh^{s/2}\sqrt{2(8L+4)/k_{E_0}}/(1-Q)\,Q^{L/2}`, `k_E=.96(|E|-5)^s`, `20e^{-a^2/4}`, `19`, `Q=4h^s/[.96(12h)^s]<.647`, `I=[5+12h,6+20h]`, `m=(3/4)\int_{5+16h}^{6+16h}\rho`, `3.1\cdot10^{-33}`, `l=177`, `m^2/(4|B_l|)`, `1.8\cdot10^{-71}`, `\Lambda_{\mathrm c}=4/(.96\cdot12^{3/4})` identical. Referee numbers `0.6462533744`, `3.1186431`, `3.11834`, `8.98904`, `355^2` identical. Dependencies right. (`\Lambda_{\mathrm c}` independent of `h` for `s=3/4` is arithmetic, not a claim beyond the report's `Q=4/(.96\,12^{3/4})`.)

### s-numerics: corrected (dependencies)

All 20 entries of the summary table and all 20 entries of the section 8.1 table compared digit by digit with the report: identical, including the signs of the 2.309 row. All numbers of sections 8.2 steps 1-6, 8.3 and the intervals `[0.7090,0.9036]`, `[0.0211,0.0446]`, `[0,0.0127]`, `[0,0.0084]` identical. The sampler description in part (c) follows the referee's correction (mixture only for the one-site levels). Sampled values are called sampled; the three-site terms are called embedded lattice terms and not evidence from a three-site system.

| location | source | what differed | severity | action |
|---|---|---|---|---|
| `\nodehead`, dagrow | 288, 298 | statement cites `\nref{s-distance} (1)` and `\nref{s-coefficient} (1)` but they were not in the dependency list | C | corrected in both |

## Unresolved

1. `s-coefficient` polytope index ranges: inferred (item 4), not stated by the report. Kept with a remark.
2. `s-cone`: "the finite-degree variant at 12" of the earlier report is not given a display number; `rename/e.md` lists `e-count (3)` for the finite-degree bound but the report does not say which display it means.
3. `s-threshold`: the matrix `B` in `(I-B)v\ge\mathbf 1` is undefined in the report.
4. The report itself gives `7.74(68)\,10^{-6}` in the table and `7.73(68)\,10^{-6}` in section 8.2 step 3 for the 33 x 33 estimate of `P_{10}` at 12; `s-numerics` copies each as printed.
5. Symbols reused with two meanings, as in the report: `u` (eigenvector component and `v_{\mathrm{mid}}-E`) in `s-distance`; `K` (energy cutoff and couplings `K_{ij}`) and `p_i` in `s-coefficient`; `b` and `b_E` in `s-rate`. Left as in the report; none is reserved in the dictionary.
6. `s-rate`: the referee's `b=7+(3+\sqrt{2/\pi})/h` equals the report's `b` only with `K_0=4h+3` (checked); the report does not write it.

## Counts

Displays and tables compared: 38 (series 3 plus path formulas, remainder 3, threshold 1, rate 4, distance 4, coefficient 2 plus polytope and `B_{ki}`, cesaro 1, cone 2, cofactor 3, energy 1 plus part (d), numerics 4 tables); about 70 numerical constants compared individually.
Corrections by severity: A 1, B 2, C 15 (7 `Transcription` remarks, 2 dependency lists, 1 dagrow pair counted with them, `in-rage` citation, `\nu` rename, `s-cone` citations, `C_1` wording in node and review, `s-rate` Check wording).
Files changed: `nodes/s-series.tex`, `s-remainder.tex`, `s-threshold.tex`, `s-rate.tex`, `s-distance.tex`, `s-coefficient.tex`, `s-cone.tex`, `s-cofactor.tex`, `s-numerics.tex`; `reviews/s-coefficient.md`; `consolidation/dagrows/s.md`; `consolidation/rename/s.md`.
