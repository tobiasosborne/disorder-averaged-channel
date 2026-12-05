# Audit of prefix tn (REPORT43, REVIEW43): Gaussian disorder as a local tensor network

Method. The eleven nodes `nodes/tn-*.tex`, the eleven records `reviews/tn-*.md`, `consolidation/rename/tn.md` and
`consolidation/dagrows/tn.md` were compared with REPORT43 and REVIEW43 (both read in full; line numbers below are
those of `cat -n`, REPORT43 340 lines, REVIEW43 187 lines). Every display, constant, threshold, exponent and range of
the statements was compared by eye, and a token script compared every number of three or more digits of REPORT43 and
REVIEW43 with the node and record text and the reverse (after removing thousands separators): the only numbers of
the sources missing from the nodes were the four fixed-potential direct values of REVIEW43 line 130 and 131 to 132
(restored, see tn-graded) and a ulimit figure; the only numbers of the nodes missing from the sources are the
horizons 4.25, 4.44, 4.75, 4.85 (in `theory/large_t/scratch43/check.py`, table of REPORT43 is by reference to
`ft-enclosure`) and the rate 0.02 (twice 0.01). Scripts read and run (with `python3 -I`, 4 GiB limit):
`theory/large_t/scratch43/check.py` (prints the four billionths 2323478, 515253234, 935186860, 993265433, the planning
table of REPORT43 section 8, and the four "certified time-basis upper counts" 45/726, 357/71029, 3755/7101325,
40515/710130944); `theory/large_t/review43_scratch/exact_checks.py` (Fractions only; its output was regenerated and
is identical to the saved `exact_checks.out`); `theory/large_t/review43_scratch/plaquette.py` and `plaquette.out`
(read; the output file was compared with the node). `theory/large_t/scratch14/threshold14.py` (cited by
REVIEW43 line 156) was not rerun (it belongs to `z-threshold`).

## The points of the brief

**(1) Digits of the two checked nodes.** tn-grid: N = (2L+1)^2 = 3,969; 194,481; 17,816,841; 1,765,764,441 with
L = 31, 220, 2110, 21010 (= ceil(3T+10), T = 7, 70, 700, 7000), V_* = 5.9944, 6.6119, 7.2631, 7.8705, levels 45, 357,
3755, 40515, Hermite column 726, 71029, 7101325, 710130944, radii, error 0.001, patch charge 4 sqrt2 e^{-10} <
0.000257 (recomputed 0.00025682), sigma/J = 2309/1000, R = 10: identical to REPORT43 section 7 and section 8 (lines
84 to 91 of REVIEW43; lines 295 to 315 of REPORT43); I recomputed all four rows in floating point (same counts) and
`exact_checks.out` gives them in exact arithmetic with brackets V_* in [5994432, 5994433]/10^6, [6611873, 6611874],
[7263057, 7263058], [7870475, 7870476]; the node's remark Check quotes these four lines exactly. tn-endpoints:
0.002323478, 0.515253234, 0.935186860, 0.993265433 at CLOCK RATES J, 0.1J, 0.01J, 0.001J and 0.000017371,
0.269269831, 0.874750270, 0.986632353 for resolvent HEIGHTS J, 0.1J, 0.01J, 0.001J (rates 2J, 0.2J, 0.02J, 0.002J),
the two sets kept apart in (b) and (c) and in the remark Convention; the 17 horizons and 18 upper endpoints of the
table of (a) are those of `check.py` (rows) and of `z-finite-time` (b) and `ft-enclosure` (a); the eight brackets at
scale 10^15 are those of `exact_checks.out`; midpoint and radius 0.001161739 = 0.002323478/2. The review records'
quotations of the referee's computations are right: `exact_checks.py` exists, reads the recorded decimals from
`nodes/z-finite-time.tex` and `nodes/ft-enclosure.tex` (asserts 17 rows and monotonicity), brackets each e^{-y} from
both sides by alternating Taylor sums through degree 23 and 24 at y/32 raised to the 32nd power, and prints the four
level counts of tn-grid with the brackets of V_*; `plaquette.py` uses J = 0.37, sigma = 0.45, energies (0.35, -0.4),
heights (3, 3.5), v = (0.6, -0.7, 0.2, 1.0), Taylor degrees 6, 10, 14, Laguerre orders 24, 36, 44 and a Gauss-Hermite
comparison, and its output has the discrepancies 2.48e-15 (fixed) and 9.2e-15 (averaged) and the analytic quadrature
bound 8.4035e-14 ("below 2.5e-15", "9.3e-15", "< 8.41e-14" in the node). The node tn-grid says that the author's
`check.py` "certifies the four level counts": it asserts upper bounds (`<= grid`, `<= herm`); the two-sided statement
is the referee's script. This is as the report says ("certify ... by rational inequalities") and is left.

**(2) The convention eta = 2b.** Each node that contains eta or b defines it in `\units` and again at the first
statement use: tn-dilation (units; A_R(eta) in the setting), tn-graded (units; (b) "the clock rate eta = 2b"), tn-certificate
(units; setting "(clock rate eta = 2b)"; (c) e^{-eta T} = e^{-2bT}), tn-bases (units; (h)), tn-grid (units), tn-cut (units;
statement uses only b), tn-schmidt (units; "(rate eta = 2b)"), tn-time (units; "Fix b > 0 (rate 2b)"; Reading (ii)),
tn-endpoints (units; b = eta/2; remark Convention), tn-rank (units; "(clock rate eta = 2b)"), tn-open (units; "a = eta/J ...
b = a/2"). The dictionary (lines 140 to 147 of `dictionary-body.tex`) states the departure itself ("The nodes of the groups
tn, sp and mm ... write eta for the clock rate lambda and b for the height, eta = 2b"), and says its own width eta is
b/sigma; no node of the prefix uses the dictionary's eta (checked by grep: every eta in a tn node is the rate: e^{-eta T},
eta e^{-eta t} dt, A_R(eta), a = eta/J, T = eta^{-1} log(1/alpha); every b is the height: b e^{-bt}, b/pi, 1/b). No formula
mixes the two: tn-bases (h) uses the probability clock eta e^{-eta t} with T = eta^{-1} log(1/alpha) and, for an
amplitude, b e^{-bt} with T = b^{-1} log(1/alpha) (REPORT43 lines 199, REVIEW43 line 78), both right; tn-schmidt uses
e^{-bT} (an amplitude tail); tn-time uses rates (m+j+1)/t_0. Places where a reader could confuse the two, all found and
treated: (a) the word "width" for the rate (the dictionary's word for b/sigma): tn-bases (h) heading "Soft cutoff at
width eta", tn-grid (c) "at width eta" (the latter left the statement, see below), tn-open (e) "three narrower widths"
and the quoted "the computed interval at width J" in (h), tn-time "Real-width inversion" in head, heading and in the
remark Obstruction ("Four fixed positive widths"), tn-bases remark "(d) the frequency cap at fixed Abel width": changed to
"clock rate" or glossed (REVIEW43 line 182 itself says "real-rate inversion"); the quotations of the report and of the
referee that keep their word are marked as the report's. (b) Still present and left (see Unresolved 4): the dictionary's
`\mathcal A_R(lambda)` has lambda for the rate, and tn-graded (d) uses lambda = sigma^2 t^2 and the Check remark uses
lambda_pm for eigenvalues. (c) NODEMAP (not mine) writes "narrower widths" in the row of tn-open.

**(3) tn-graded (CORRECT AFTER REPAIR).** Statement (c): connected finite patch, equal real energies, zero regulators,
J > 0, "formal action", "no convergence at zero height is asserted"; (d): "local, fixed-test scaling of f-obstructions I(b)",
lambda = sigma^2 t^2, exact integral 1 - (1/2) int e^{-lambda u^2/2 - |u|} du, remaining integral with prefactor <=
sqrt(pi/(2 lambda)), naive factor sqrt(lambda/(2 pi)) diverges "on this fixed test", surviving contact term in every physical
marked strong-disorder limit "would be false", one-site value -> 0 with bound b^{-2}: all as in REVIEW43 lines 39 to 45;
the unscoped claims of summary item 2 (REPORT43 line 6) are not in the statement and are quoted in the remark Repair. The
2x2 comparison is in two remarks Check, labelled "a four-site patch; a check of the formula, not evidence about the lattice",
"All numbers are floating point", "not enclosed against floating-point rounding"; the closed-form checks of REPORT43 section 8
step 2 are labelled "identities only" on one- and two-site systems. Omitted: the fixed-potential direct values of REVIEW43
lines 130 to 132 (restored in the Check remark).

**(4) tn-bases (CORRECT AFTER REPAIR).** The labelled false part is (g): "A uniform estimate for superpositions of
dwells is false" with the referee's argument (orthogonal f has an entire Fourier-Laplace transform vanishing on an interval,
Fourier uniqueness, density, approximate a unit vector orthogonal to a finite-dimensional target and renormalise); the
squeezed bound (sqrt(1+S^2) - 1)/d_y for the ACTUAL joint state U_H(t) Omega with 0 <= D_y(t) <= S I is (f) with the
referee's c = S/2, e^{2r} = sqrt(1+S^2) (REVIEW43 lines 63 to 67), the interference proof is step <1>8, the remark Repair
quotes REPORT43 summary item 4 and the referee's sentence (REVIEW43 line 76). The Reading (ii) "quadratically many levels:
retained weight <= 4/s^2 when d <= s^2/2": the sources say only "A fixed number basis starting at zero therefore needs
quadratically many levels for a long dwell" (REPORT43 line 146) and "Chebyshev on [s^2/2, 3 s^2/2] gives the claimed
quadratic lower scaling for a fixed zero-based number cutoff" (REVIEW43 line 61); the node's quantification is the
transcriber's, marked as a Reading, outside the statement (the statement has "at least the fraction 1 - 4/s^2 of the weight
lies in [s^2/2, 3 s^2/2]", which is printed) and correct (levels below d <= s^2/2 lie below the window; Chebyshev gives
P(N < s^2/2) <= 4/s^2). Left. The radial bound (14) is (3) with the half-plane factorial bound and, "in the certified
disorder range of section 5", sigma^2 t^2 min(1, U nu^{j/2}); the strong-disorder form uses `z-threshold` (c) with
R = j - 1, d = j (checked in `nodes/z-threshold.tex`: "for every integer R >= 0 and d = R + 1, sup_t P_R(t) <=
[4 M Gamma_h S (4h+1) + 4] nu^{d/2}") and the constants (1), (2) there; the dependency list is `tn-dilation, z-threshold,
dictionary`, equal to the set of `\nref` in statement and proof. Two corrections: heading "width eta" and the unreviewed
clause on the potential norm (below).

**(5) Statement 4 of REVIEW43 divided between tn-bases and tn-grid.** Clause by clause of REVIEW43 line 166: "single-dwell
number weights are Poisson with mean s^2 and ... uniform dwell-family approximation dimension is bounded by (12)" -> tn-bases (a),
(b); "one-site vacuum/spectral estimates (14) and corrected squeezed estimate hold at any t, d_y >= 1" and "c = sigma t/2,
e^{2r} = sqrt(1+(sigma t)^2) ... at most (sqrt(1+(sigma t)^2) - 1)/d_y" and "the spectral projection and current-state residual
estimates are as in section 4" -> tn-bases (e), (f); "on an open N-site patch ... V_*, Delta_v, 1 + 2 ceil(V_*/Delta_v) nodes"
and "at the benchmark ... 45, 357, 3755, 40515 ... through JT = 7, 70, 700, 7000" -> tn-grid (a), (b); "the bin bounds (13), (16)
and the soft clock-tail bounds hold with the constants in section 4" -> tn-bases (c), (h); "Only the optional strong-disorder
radial estimate uses z-threshold. The rest is direct" -> tn-bases Scope (v) and tn-grid Scope. Nothing lost. The frequency
grid of tn-bases (d) and the theorem of tn-grid (a) state a_al = 2e^{-(F-S)^2/2}/(1 - e^{-(F-S)^2/2}) (general F, S) and its
value at F - S = V_* in two places; the wordings agree and the tn-grid proof says so ("the report's a of its section 4 step 5, with
F - S = V_*"). The one piece of the report's section 7 that REVIEW43 does not carry (the use of the grid in circuit bound (11) and
the clock tail, REPORT43 line 274) was in the statement of tn-grid as (c); it is not in statement 4: moved to a remark
"Not refereed" (below), which also made tn-certificate a non-dependency of tn-grid.

**(6) tn-schmidt.** c_s = 2^{-6/13} Gamma(1/26)/sqrt(pi) (= 2^{-s/2} Gamma((1-s)/2)/sqrt(pi) at s = 12/13, as REVIEW43
line 98), alpha_h = c_s h^{12/13}[1 - (1 - .333664) min(1, (11.25 h)^{2/13})] (h_0 = 1/11.25, 2(1-s) = 2/13), nu = 2.683139
alpha_h < .999999945852, U = 4 M (c_s h^{12/13}/alpha_h)[4 . 3^{54}/(1-nu)](4h+1) + 4, q_* = C(N_s + d_0 - 1, d_0 - 1) with N_s the smaller
site count in B_L, sigma/J >= 11.249903, the three error terms e^{-bT}, 4JT sqrt(U nu^{L/2}), (sigma T)^{d_0}/sqrt(d_0!): all
identical to REVIEW43 lines 168 to 173 and REPORT43 lines 219 to 231 (a), and to `z-threshold` (1), (b), (c) (checked). "Absolute",
"one marked resolvent", "uniform in the size of the surrounding lattice" are in (a); the sentence that the Schmidt tail along a row
of open legs of the graded integral is not determined was only in the remark Scope and in the row: now also at the end of (a)
(`\texttt`, so no dependency is added). The consequences stated only in the report (rank N q_* of all landings, the choice of T,
L, d_0 making each term <= u) are in a remark labelled "not in the referee's accepted statement 6": right.

**(7) tn-time.** u_* = sqrt(S_2) sqrt(2/pi)/(a c_*) + a^2 e^{-K^2/(2a^2)}/(pi K b c_*) + K Delta/(2 pi c_*) [ (T + K/a^2)/b +
1/b^2 ], c_* = e^{-1/2 - b(T + 1/a)}/sqrt(2 pi) (REVIEW43 lines 176 to 180; REPORT43 lines 237 to 244): identical, with the
two first terms also stated for the continuous reconstruction (REPORT43 line 242), the third for the midpoint sum (line 244). Bias
16 J t_0/sqrt(2m+3) + 4/(2m+3), t_0 = t/log 2, uniform on (0, T] with T/log 2 in place of t_0 (REVIEW43 line 182; REPORT43
line 253), input-error term B_m^{-1} sum_j C(m,j) e_j/(m+j+1), amplification between 2^m C(2m,m) and ((2m+1)/(m+1)) 2^m C(2m,m),
smaller one >= 8^m/(2m+1) (REVIEW43 line 106): all in the statement (c), (d).

**(8) tn-certificate.** The amplification is D_row = sum_j (prod_{j'>j} c_{j'}) sum_i sqrt(eps_ji) with c_j >= ||T_j||_{2->2}
certified, one explicit choice the product of the Frobenius norms of the local tensors of the row (REPORT43 lines 106 to 111,
REVIEW43 line 53; statement 3, line 165: "e.g. the product of local Frobenius norms"): in (b) and step <1>6 (every other
item of those paragraphs: submultiplicativity of Frobenius across a horizontal join, graded signs, the dense finite and suffix
functional alternatives, no nonexpansiveness of the SVD, relative weights, residuals charged against the exact row, "Exact
energies do not imply contractive rows"). One sentence of REVIEW43 line 53, "The potentially enormous multipliers are explicit
finite-array bounds", was missing and is restored. The index renaming ell -> j' is declared.

**(9) tn-rank and tn-open.** Neither has a proof environment (checked by script). tn-rank: the statement is the conjecture of
REPORT43 lines 327 (all hypotheses: J, sigma, b > 0, compact energy window, homogeneous discretisation fixing B, m, k, the
coefficient assignment and the inner product, unmarked or marked rows, "normalised nonzero" boundary vector, tail at rank
ceil(C u^{-p}) at most u^2 for 0 < u < 1/2, C, p independent of strip width, row depth and horizontal bond), marked "of the author ... not a theorem
and not proved; the referee's verdict is NOT PROVED", the odds 1 in 2 labelled the author's; it asserts nothing else. tn-open:
"This node states no result"; the cost log10 about 4214.50 at rate J and the other three sizes (4214.4968, 37344.7428, 455008.4049,
5534569.9746; W = 63, n_E = 5,215,922,562, log10 D = 32.5467931: all in `check.py` output and REVIEW43 line 142) are in (a) to (c), labelled
"ESTIMATE", "an estimate of a specified algorithm", "None of the numbers below is a lower bound on the effort needed by any method,
and none is a measurement", floating point, "No large contraction was run"; the table of (c) equals REPORT43 lines 299 to 302 digit
by digit; the model of (d) with the row bond q is the report's. (a) to (e) re-state the report's description of the algorithm; the
claim of (a) that the parameters make (5) of tn-certificate smaller than 0.01 "in exact arithmetic" is the report's and the
referee's (REVIEW43 line 142). Left as it is.

**(10) Summary-item numbers (NODEMAP lines 386 to 396, REPORT43 lines 5 to 14).**

| node | NODEMAP says | REPORT43 summary item | agrees |
|---|---|---|---|
| tn-dilation | summary item 1 | 1 (dilation, circuit, entropy) | yes |
| tn-graded | summary item 2 | 2 (graded tensor integral) | yes |
| tn-certificate | summary item 3 | 3 (finite contraction, Abel prescription) | yes |
| tn-bases | summary item 4, first part | 4 (Poisson law, dwell family, squeezed basis) | yes |
| tn-grid | summary item 4, second part | 4 (bounded interval grid) | yes |
| tn-cut | summary item 5 | 5 (Schur data, transfers) | yes |
| tn-schmidt | summary item 6 | 6 (absolute Schmidt tail, eq. (18)) | yes |
| tn-time | summary item 7 | 7 (time recovery, eq. (20)) | yes |
| tn-endpoints | summary item 8 | 8 (the four endpoints) | yes |
| tn-rank | summary item 10 | 10 (CONJECTURE) | yes |
| tn-open | summary item 9 | 9 (ESTIMATE) | yes |

The verdict rows of REVIEW43 (lines 7 to 16) carry the same numbers. The statuses in `\nodehead` equal NODEMAP in all eleven nodes: accepted for tn-dilation, tn-graded, tn-certificate, tn-bases, tn-cut,
tn-schmidt, tn-time (7); checked for tn-grid and tn-endpoints (2); conjecture for tn-rank; open for tn-open.

## The table of passages "Supplied in transcription"

For each remark with that heading, the passage, the conclusion it reaches and where that conclusion is printed. "Printed"
means: the formula or constant at the end of the passage is in REPORT43 or REVIEW43 at the line given, so the passage fills in
the derivation of a printed result. No passage has a conclusion that is only the writer's; one passage (tn-grid, closing
arithmetic) contains an intermediate constant (31/60) that is the writer's, with the printed conclusion "< epsilon" at the end.
I recomputed each arithmetic claim.

| node, location | passage (verbatim; long ones by first and last words) | conclusion | printed in | verdict |
|---|---|---|---|---|
| tn-dilation, step <1>3 | "a trajectory pair with dwell times $l_y,l'_y$ carries the phase $\ee^{-\ii\sigma(l_y-l'_y)v_y}$, whose Gaussian mean is (1)" | display (1), $\exp[-\sigma^2(l-l')^2/2]$ | REPORT43 lines 46 to 48 ("Indeed all field phases commute and the Gaussian characteristic function evaluates their product"); REVIEW43 line 24 | printed; sign convention of ket and bra is the writer's and immaterial (the mean is even in the phase) |
| tn-graded, step <1>2 | "(they are $\det K_s(K_s^{-1})_{xo}$ divided by $\det K_s$, with $K_+^{-1}=\ii^{-1}(H-z)^{-1}$ and the complex conjugate for the second branch)" | marked values $-\ii G_{xo}(z)$, $+\ii\overline{G_{xo}(z')}$, prefactor one | REPORT43 line 62; REVIEW43 line 30 | printed; rechecked: $K_+=\ii(H-z)$, $K_-=-\ii(H-\bar z')$ |
| tn-graded, step <1>5 | "$\E\norm{\mathcal Q_IG(E+\ii b)o}^2=\sum_{x\in I}F_x(E+\ii b,E+\ii b)$" and "the right side is $1-\mathcal A_R(2b)$, which is (2)" | identity (2) = REPORT (3) | REPORT43 lines 68 to 70; REVIEW43 lines 32 to 37, statement 2 (line 164) | printed |
| tn-graded, step <1>8 | "(the Gaussian integral $\int\ee^{-\lambda u^2/2}\dd u=\sqrt{2\pi/\lambda}$ bounds it)" and "tends to zero pointwise as $\sigma\to\infty$ for $v\ne E/\sigma$" | $\le\sqrt{\pi/(2\lambda)}$; dominated convergence, bound $b^{-2}$ | REVIEW43 line 45 | printed |
| tn-certificate, step <1>1 | "(completing the square: $-q^2/2+2\abs q\le2$)" | $\exp[-\sigma^2q^2/2+2\sigma^2\abs q+2\sigma^2]\le\ee^{4\sigma^2}$ | REPORT43 lines 83 to 84; REVIEW43 line 49 | printed ($\sigma^2(2+2)$) |
| tn-certificate, step <1>1 | "(each of the $2N$ bosons contributes $\max(1,b^{-1})$)" | absolute mass bounded by $C$ with factor $\max(1,b^{-1})^{2N}$ | REPORT43 lines 78, 85 (definition of $C$ and "bounded by $C$") | conclusion printed; the attribution of the factor to the radial integral of each boson is the writer's reading of the exponent $2N$ (Unresolved 6) |
| tn-certificate, step <1>2 | "and $\abs y\le2J\mathsf B$" | $\gamma=\exp[2\ee J\mathsf B-(m+1)]$ | REPORT43 line 88 | printed; $(2J\mathsf B)^{m+1}/(m+1)!\le\gamma$ rechecked from $n!\ge(n/\ee)^n$ and $n\log(n/a)\ge n-a$ |
| tn-certificate, step <1>2 | "By (1), $p\gamma\le\delta/(8\ee C)$" | $Cp\gamma\ee^{p\gamma}<\delta/4$ | REVIEW43 line 49 (the referee's own inequality: "For (4), $p\gamma\le\delta/(8eC)$") | CONFIRMED as the referee's; rechecked from (1): $\gamma\le\delta/(8p\ee C)$ |
| tn-certificate, step <1>4 | "By (3), $N\beta\le\delta/(16\ee C_{\mathsf B})$" | error $<\delta/4$ | REVIEW43 line 51 ("$N\beta\le\delta/(16eC_B)$ gives $C_Be^{p\gamma}N\beta e^{N\beta}<\delta/4$") | CONFIRMED as the referee's; rechecked from (3) |
| tn-bases, step <1>1 | "the squared coefficients are the Poisson weights $\ee^{-s^2}s^{2j}/j!$ with mean and variance $s^2$" | Poisson law, mean and variance $s^2$ | REVIEW43 line 61; REPORT43 line 146 | printed |
| tn-bases, step <1>4 | "and twice that in probability" | $D_{\rm prob}\le2N\ee^{-V^2/2}+2\sigma TV/m_v$ (13) | REPORT43 line 155; REVIEW43 line 80 | printed |
| tn-bases, step <1>7 | "$\norm{a_yU_{\mathcal H}\Omega}^2=\norm{D_y\Omega}^2$" and "by `z-threshold` (c) with $R=j-1$, $d=j$" | (14) and its strong-disorder form $\sigma^2t^2\min(1,\mathcal U\nu^{j/2})$ | REPORT43 lines 178 to 180; REVIEW43 line 78 ("`z-threshold` at $R=j-1$ gives the optional strong-disorder bound"); $d=R+1$ is in `z-threshold` (c) | printed |
| tn-bases, step <1>11 | "$2N\ee^{-V^2/2}=\alpha$ and $2\sigma TV/m_v\le\alpha$, so (2) is at most $2\alpha$" | "at most $3\alpha$" | REPORT43 line 199 ("at most $3\alpha$"); REVIEW43 line 80 ("each at most $\alpha$") | printed; rechecked from (5) |
| tn-grid, step <1>4 | "$\ee^{-V_\ast^2/2}=u$ and $a_{\rm al}=2u/(1-u)$ and the closing arithmetic ... (with $u\le1/16$ one has $2N[a_{\rm al}+2u]\le2Nu\,(32/15+2)=\tfrac{31}{60}\varepsilon<\varepsilon$)" | $2N(a+2u)<\varepsilon$ | REPORT43 line 274 ("Put $u=\varepsilon/(16N)\le1/16$. Then $a=2u/(1-u)$ and the finite tail term is $\le2u$, proving the claim"); REVIEW43 line 82 ("$2N(a+2u)<\varepsilon$"). The identity $e^{-V_*^2/2}=u$ follows from the definition of $V_*$ (REPORT43 line 261). The constant $31/60$ is NOT printed anywhere | the conclusion ($<\varepsilon$) is printed; the intermediate constant is the writer's, recomputed: $a\le32u/15$, $2Nu(62/15)=124\varepsilon/240=31\varepsilon/60$. Correct; left (Unresolved 2) |
| tn-grid, step <1>2 | "$\sum_{k\ne0}\ee^{-(\abs kF-\sigma T)^2/2}$ ... $\abs kF-\sigma T\ge\abs k(F-\sigma T)=\abs kV_\ast$" | error at most $a_{\rm al}$ | REPORT43 lines 163, 272 ("Indeed $kF-S\ge k(F-S)$"; "at most $a$ of section 4 step 5"); REVIEW43 line 82 | printed; rechecked: $2\sum_{k\ge1}u^k=2u/(1-u)$ |
| tn-grid, step <1>5 | "for $L+1\ge3JT+11$ it is below $\ee^{-10}$ times $4\sqrt2$" | $4\sqrt2\,\ee^{-10}<0.000257$ | REPORT43 line 295 ($L=\lceil3T+10\rceil$; "by $n\log(n/(eT))\ge n-eT$"); REVIEW43 line 91 ($4\sqrt2e^{-10}<0.000257$) | printed; recomputed $0.00025682$; $n-\ee T\ge11+(3-\ee)T$ |
| tn-cut, step <1>1, <1>2 | the two equations with $\Xi_L^*\Xi_R$ and the computation of $w$ | $(I-J^2g_Lg_R)w=\beta_L$ and (1) | REPORT43 lines 207, 209; REVIEW43 line 96 ("the boundary equation $w=b_L+J^2g_Lg_Rw$") | printed |
| tn-cut, step <1>5 | "each half's data being a function of that half's disorder only" | the joint law of the boundary data on each half; independent halves drawn independently | REPORT43 line 209; REVIEW43 line 96 | printed |
| tn-schmidt, steps <1>3 to <1>6 | difference of the generators is the hopping across the cut bonds ... $R=L-1$ ($d=L$); exterior block stays in the vacuum; measure $b\ee^{-bt}\dd t$ of mass at most one | (18) | REPORT43 lines 223 to 231; REVIEW43 line 100 | printed |
| tn-time, step <1>1 | "where $k_a(t-u)\ge a\ee^{-1/2}/\sqrt{2\pi}$ and $\ee^{-bu}\ge\ee^{-b(T+1/a)}$" | $c_t\ge c_\ast$ | REPORT43 line 237; REVIEW43 line 104 | printed |
| tn-time, step <1>7 | "$\abs{\log(2Y)}\le4\abs{Y-1/2}$ on $[1/4,3/4]$ ... $32Jt_0\,\E\abs{Y-1/2}\le16Jt_0/\sqrt{2m+3}$ ... $16\cdot\frac1{4(2m+3)}$" | time displacement $\le4t_0\abs{Y-1/2}$; $16Jt_0/\sqrt{2m+3}$; $4/(2m+3)$ | REPORT43 line 255; REVIEW43 line 106 ("On $[1/4,3/4]$ the time displacement is at most $4t_0|Y-1/2|$, and the $8J$ Lipschitz bound gives $16Jt_0/\sqrt{2m+3}$. Chebyshev bounds the rest by $4/(2m+3)$") | printed; rechecked: $|\log(1+x)|\le|x|/(1-|x|)\le2|x|$ for $|x|\le1/2$ with $x=2Y-1$ |
| tn-time, step <1>8 | "bound the denominators $m+1\le m+j+1\le2m+1$ ... $B_m^{-1}=(2m+1)\binom{2m}m$: the multiplier lies between $2^m\binom{2m}m$ and $(2m+1)\binom{2m}m2^m/(m+1)$. Since $\binom{2m}m\ge4^m/(2m+1)$, the smaller is at least $8^m/(2m+1)$" | the two-sided bound and $8^m/(2m+1)$ | REVIEW43 line 106 (both bounds and "The smaller multiplier is already at least $8^m/(2m+1)$") | printed |
| tn-endpoints, step <1>2 | the summation by parts: "$\sum U_i(\ee^{-as_{i-1}}-\ee^{-as_i})+U_{18}\ee^{-as_{17}}$ ... gives $U_1+\sum(U_{i+1}-U_i)\ee^{-as_i}$" | (1) | REPORT43 lines 280 to 282; REVIEW43 line 112 | printed |
| tn-endpoints, step <1>4 | "$0.002902765+(1-0.002902765)\ee^{-4.25}<0.018$" | upper endpoint below 0.018, radius below 0.009 | REPORT43 line 291 ("already gives radius below 0.009"); REVIEW43 line 121 ("an upper endpoint below 0.018, hence a midpoint radius below 0.009"); `exact_checks.out` last line | conclusion printed; the explicit expression is the writer's and is exactly what `exact_checks.py` evaluates (`interval(1, [rows[3]], 1)`); value $0.0171256<0.018$ |

Passages whose conclusion is the writer's alone (the unresolved kind): none.

## Node by node

### tn-dilation: corrected (B)

| location in node | source (report line) | what differed | severity | action |
|---|---|---|---|---|
| remark Reading | REPORT43 line 33 ("In flat Lebesgue coordinates on a patch the reference wavefunction is $\sqrt{d\mu/dv}$") | the sentence of the report was omitted | B | corrected: restored in Reading, stated not to be used |
| statement (a) to (d), steps 1 to 6 | REPORT43 lines 33 to 48, REVIEW43 lines 22 to 24 | none: $\mathcal H$, norm $4J$, product reference, kernel $\E[U_{xo}\overline{U_{yo}}]$, vacancy projections, entropy $\le\log_2N$, gates, (1), $(4Jt)^k/k!$, twice the remaining terms, domination by one | | none |
| step <1>1, parenthesis "(the adjacency matrix has row and column sums at most 4)" | none (REPORT43 line 40 "norm at most $4J$") | transcriber's explanation of the printed $4J$; correct | C | left |
| review record | REVIEW43 lines 7, 20 to 24, 163 | line numbers and quotation right | | none |

### tn-graded: corrected (B, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| remark Check, averaged direct values | REVIEW43 lines 130 to 132 | the four fixed-potential direct values (return $0.08721337465303+0.01824948429870\ii$, neighbour $0.000977206509806+0.000457614974094\ii$, opposite corner $0.000043772894893+0.000032710303664\ii$) were not recorded | B | corrected: restored (they equal the lines of `plaquette.out`) |
| step <1>6, "$p_t$" | REPORT43 line 70 and REVIEW43 line 37 use $p_t$ without defining it; dictionary: $p_t(x)$ is the population at a site | symbol used before definition, with a possible clash | C | corrected: reading $p_t=P_R(t)$ stated as the transcriber's, in the step and in Reading (iv) |
| statements (a) to (d), displays (1), (2), (3), steps 1 to 8 | REPORT43 lines 50 to 72; REVIEW43 lines 28 to 45 | none: $K_s$, $\operatorname{adj}(K_s)_{xo}$, measure signs, $(\det K_s)^{-1}$, Fubini majorants, angular index is the difference of the occupations "not a bound on their sum", dependencies `e-tree` (b), `s-cofactor` (a,b), `f-measure` (a), `f-superfield` (b), (c), $G(E+\ii b)o=\ii\int\ldots$, Plancherel, Cesaro/dominated convergence, symmetry scoped to the formal action, $U(1,1)$, cone tip scoped to the local fixed-test limit, $\lambda=\sigma^2t^2$, integral, $\sqrt{\pi/(2\lambda)}$, $\sqrt{\lambda/(2\pi)}$, $b^{-2}$ | | none |
| statement (d), "diverges as $\lambda\to\infty$" | REVIEW43 line 45 ("gives divergence on this fixed test") | direction of the limit made explicit | C | left (Unresolved 5) |
| remarks Repair, Check x2, Scope | REVIEW43 lines 39 to 45, 125 to 140; REPORT43 lines 6, 72, 293 | repair recorded; checks labelled as checks on four sites / one site / one bond, floating point; the supplementary bond formula confirmed (REVIEW43 line 140) | | none |
| dependencies | | head = set of `\nref` in statement and proof (8 nodes); row of `dagrows/tn.md` identical | | none |
| review record | REVIEW43 lines 8, 26 to 45, 125 to 140, 164 | line numbers and quotations right | | none |

### tn-certificate: corrected (B)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| step <1>6 | REVIEW43 line 53, last sentence | "The potentially enormous multipliers are explicit finite-array bounds." omitted | B | corrected: restored |
| statements (a) to (d), displays (1) to (7) | REPORT43 lines 78 to 142; REVIEW43 lines 49 to 57, 165 | none: $p$, $C$, $\mathsf B$, $m$, $D$, $d_{\rm loc}$, $C_{\mathsf B}$, $Y$ (equal and unequal energies), $k$, the moment, (4) with $j'$, $D_{\rm box}=\ee^{-\eta T}+4\sqrt2(JT)^{L+1}/(L+1)!$, (5) with all six terms, (6), (7), $8Ju$ | | none |
| proof steps 1 to 11 | REPORT43 lines 85 to 142 | every constant ($\delta/4$ three times, $2NC\ee^{-b\mathsf B}$, $p\gamma\ee^{p\gamma}$, $n!\ge(n/\ee)^n$, 16 odd choices, degree $4m$, $n^3=0$, $(1+2\sigma^2\mathsf B)^2$, $2\sqrt2$, $2(Jt)^L/L!$, $\sqrt2J$, $2J$, $4S_2/K^2$, $4b/(\pi K)$, $2/b^3$, $2K\Delta/(\pi b^2)$, $12J^2$, $16J\sigma\sqrt{d_0}$, $\sigma\sqrt j$) agrees | | none |
| Supplied remark | REVIEW43 lines 49, 51 | the claim that $p\gamma\le\delta/(8\ee C)$ and $N\beta\le\delta/(16\ee C_B)$ are the referee's is correct | | none (confirmed) |
| dependencies | | head `tn-graded, tn-dilation, ft-costs, z-finite-time` = `\nref` in statement and proof = dagrows | | none |
| review record | REVIEW43 lines 9, 47 to 57, 49, 51, 55, 165 | right | | none |

### tn-bases: corrected (B, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c), last clause "its compressed potential has norm at most $\sigma V$" | REPORT43 line 157; REVIEW43 line 80 discusses the clipped state and its rms error, not this clause | a clause of the report that the referee did not review sat inside the statement of an accepted node | B | corrected: moved to a new remark "Not refereed" |
| statement (h), heading "Soft cutoff at width $\eta$" | REVIEW43 line 161 ("Physical rates and heights obey $\eta=2b$") | "width" is the dictionary's word for $b/\sigma$ | C | corrected: "at the clock rate $\eta$" |
| remark addendum, "(d) ... fixed Abel width" | ADDENDUM43_44 (read: candidates (a) to (d) as listed) | "width" of the addendum glossed as the clock rate | C | corrected |
| statements (a) to (h), displays (1) to (5) | REPORT43 lines 129 to 199; REVIEW43 lines 59 to 82, 166 | none: (12), $a_{\rm al}$, $\upsilon$, $N\ee^{8JT}\upsilon$, $2(S^2/2)^{d_g-1}/(d_g-1)!$, (13), $2\sqrt{2N\ee^{-V^2/2}}$, (14) incl. $\min(1,(Ju)^j/j!)$, $\sigma^2\min(t,J^jt^{j+1}/(j+1)!)^2$, $\sigma^2t^2\min(1,\mathcal U\nu^{j/2})$, (15), $c(S-c)$, $\sqrt{1+4\Theta^2}$, $\sqrt{1+S^2}$, (16), $3\alpha$, $\alpha+(\sqrt{1+(\sigma T)^2}-1)/d_y$ | | none |
| remark Reading (ii) | REPORT43 line 146; REVIEW43 line 61 | quantification "retained weight $\le4/s^2$ when $d\le s^2/2$" is not printed; marked as a reading; correct | C | left (Unresolved 3) |
| remarks Repair, Scope, addendum, Reading, Supplied | REPORT43 line 8, REVIEW43 lines 76, 78; REPORT43 line 190 | the report's summary claim ("coherent sum of paths") is recorded as replaced; FALSE part (g) present with the referee's argument; the squeezed bound is for the actual state | | none |
| dependencies | | head `tn-dilation, z-threshold` = `\nref` in statement and proof = dagrows | | none |
| review record | REVIEW43 lines 10, 59 to 91, 166 | quotations and line numbers right (checked each) | | none |

### tn-grid: corrected (B, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (c) "Use in the circuit and at width $\eta$" | REPORT43 line 274 ("In (11) use this probability charge instead of $2D_H$ ... At width $\eta$ put $T=\ldots$"); REVIEW43 statement 4 (line 166) and line 91 do not contain it | not reviewed, inside the statement of a `checked` node; also "width $\eta$" for the clock rate | B | corrected: moved to a remark "Not refereed" (quoting the report), step 6 and its line of the QED step deleted; the head and `dagrows/tn.md` no longer list `tn-certificate` (statement and proof no longer cite it), a consequence the owner should see (Unresolved 7) |
| missing remark Repair | REVIEW43 verdict row 4 ("The grid bounds the true patch observable"), line 82 | the repair was applied (statement, Scope, Reading (iii)) but not recorded in a remark "Repair" | B | corrected: remark added |
| Reading | REPORT43 line 266 ($Q$ the escape projector) | statement allows any projection $\mathcal Q$ onto a set of sites | C | corrected: Reading (v) says so (proof uses only $\norm{\mathcal Q}\le1$, $0\le f\le1$) |
| statements (a), (b), displays (1), table | REPORT43 lines 259 to 274, 306 to 315; REVIEW43 lines 82 to 91, 166 | none: $V_\ast$, $F$, $\Delta_v$, $m_g$, levels formula, $2m_g+1$, table (N, $V_\ast$, levels), $0.001$, $0.000257$, the exterior of $B_{10}$ "within $B_L$" | | none |
| proof steps 1 to 5 | REPORT43 lines 266 to 274 | $\ee^{\sigma T\abs\theta}$, $q=(\abs\omega-\sigma T)_+$, $\widehat g(kF)/\Delta_v$, $a_{\rm al}$, $2[a+2\ee^{-(m_g\Delta_v)^2/2}]$, $u=\varepsilon/(16N)$, all agree | | none |
| remarks Table, Check, Supplied, Reading | REVIEW43 lines 84 to 91, 148; `exact_checks.out`; `check.py` | the quotation of `exact_checks.out` is exact; second column recomputed | | none |
| review record | REVIEW43 lines 10, 82, 84 to 91, 91, 148, 166 | right | | none |

### tn-cut: faithful

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) to (d), display (1), steps 1 to 7 | REPORT43 lines 205 to 213; REVIEW43 line 96 | none: $G_{xo}=J a_R^t(I-J^2g_Lg_R)^{-1}\beta_L$, two energies, $g_{\rm new}$, $x_{j+1}$, density $h\rho(E+h/x_j+hx_{j+1})$, $1/\abs x$, $W(W+1)$, $W(2W+1)$, $\Im G=bG^*G$, no lower bound | | none |
| symbols | | $G_R$, $g_R$, $\Xi_R$, $a_R$ use $R$ for "right"; no escape radius occurs in the node | C | left (Unresolved 4) |
| dependencies | | head `u-transfer, ch-local, q-rate` = citations = dagrows; `u-transfer` (d), (f) and `q-rate` (a) exist | | none |
| review record | REVIEW43 lines 11, 96, 167 | right | | none |

### tn-schmidt: corrected (B)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (a) | REPORT43 line 10 and 217; REVIEW43 line 100 | the sentence that the Schmidt tail along a row of open legs of the graded integral is not determined was only in remark Scope and the row | B | corrected: added at the end of (a) (with `\texttt{tn-graded}`, so the dependency list is unchanged) |
| statement, constants and (1), (b)(i) to (iv), steps 1 to 7, remarks | REPORT43 lines 217 to 231; REVIEW43 lines 98 to 100, 168 to 173 | none (see point 6) | | none |
| remark Related nodes | REPORT43 line 223 | the quotation "Neither is by itself an estimate of field entanglement" is right | | none |
| dependencies | | head `z-threshold, s-rate, tn-certificate, ft-costs` = citations = dagrows | | none |
| review record | REVIEW43 lines 12, 98 to 100, 156, 168 to 173 | right | | none |

### tn-time: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| title, heading (c), remark Obstruction | REVIEW43 line 182 ("the real-rate inversion (20)") | "real-width" and "positive widths" for clock rates (the dictionary's width is $b/\sigma$) | C | corrected: "real-rate", "positive clock rates (the report's `widths')" |
| statements (a) to (d), displays (1) to (3), steps 1 to 8 | REPORT43 lines 237 to 255; REVIEW43 lines 104 to 106, 174 to 182 | none (point 7) | | none |
| remark Reading (i) | REVIEW43 line 176 | the separation of $\Psi$ and $\Psi_\Delta$ is the report's own | | none |
| dependencies | | head `tn-graded, tn-certificate, tn-dilation` = citations = dagrows | | none |
| review record | REVIEW43 lines 13, 102 to 106, 174 to 182 | right | | none |

### tn-endpoints: faithful

Statement (a) to (d), the 17 horizons and 18 endpoints, (1), both tables, steps 1 to 4, the Check remark quotation of
`exact_checks.out` (eight brackets and the 0.018 line), Scope, Convention (REVIEW43 line 121 quoted exactly): no difference.
Rounding upward at 10^{-9} and "lower endpoint zero" are as in the sources. Dependencies `ft-enclosure, z-finite-time` =
citations = dagrows. Record: REVIEW43 lines 14, 108 to 121, 183 right. The two sets of numbers are never mixed.

### tn-rank: faithful

Statement as REPORT43 line 327; remarks quote REVIEW43 line 16 and line 185 exactly; no proof environment; Reading (i)
records that $\xi_{\rm loc}$ is undefined in the source. Dependencies `tn-graded, tn-certificate` = citations = dagrows.
Record right (REVIEW43 lines 16, 142, 185).

### tn-open: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head, provenance | REVIEW43 lines 144, 146 | "the last two paragraphs of section 7 and of section 8 on precedence": the precedence paragraphs are both in section 8 | C | corrected: "of section 8 (lines 144 and 146)" |
| (e), "narrower widths"; (h) quoted "width $J$" | REPORT43 line 12 ("At widths $0.1J,\ldots$") | "widths" for clock rates | C | corrected: "clock rates"; the quotation glossed |
| (a) to (d), table (c), (g), (h) | REPORT43 lines 295 to 315, 331 to 339; REVIEW43 lines 142, 144, 146 | none: parameters, table (all 24 entries), $441n_EW^2D^{2W+3}$, $D^{\lfloor W/2\rfloor}$, orders $k$, bond $q$ model, odds 2 in 3 and below 1 in 4, quotation of REVIEW43 line 146 | | none |
| (e), "No evaluated 0.01-accurate interval ... is in the record" | not printed | reading from the table of intervals (marked Reading (iv)) | C | left (Unresolved 8) |
| dependencies | | head `tn-certificate, tn-graded, tn-endpoints` = citations = dagrows | | none |
| review record | REVIEW43 lines 15, 123 to 146 | right | | none |

## Unresolved

1. **Reserved symbols used with another meaning (C), not renamed** (a rename would touch many formulas and the referee's
   quotations; the dictionary lists such cases under "Known departures"): `r_+, r_-` (dictionary: rate envelopes) are the
   radii $|\phi_s|^2$ in tn-graded (d) and step <1>8 and in tn-certificate (a), steps 1 and 4; `F` (dictionary: reserved) is the
   marked function $F_x(z,z')$ in tn-graded (a), (b), tn-certificate (c), tn-time (b), and the letter $F=\sigma T+V_\ast$ in tn-grid
   (1) and $F=2\pi/\Delta_v$ in tn-bases (d); `H_{ij}` (reserved `H`) is the bond tensor in tn-graded display (1) while $H_m$ of the
   report was renamed to $\Upsilon_m$ for that reason; `T_j` (row tensor) in tn-certificate (b) is a subscripted $T$ (the reserved
   ones are $T$ and $T_f$). The rename table `consolidation/rename/tn.md` does not mention the first three.
2. **tn-grid step <1>4**: the constant $31/60$ in "$2N[a_{\rm al}+2u]\le2Nu(32/15+2)=\tfrac{31}{60}\varepsilon<\varepsilon$" is not printed in the
   sources (REPORT43 line 274 says "proving the claim"; REVIEW43 line 82 "$2N(a+2u)<\varepsilon$"); recomputed correct; the passage
   is the only one of the table whose intermediate constant is the writer's.
3. **tn-bases Reading (ii)**: "retained weight $\le4/s^2$ when $d\le s^2/2$" is the writer's quantification of the printed "needs
   quadratically many levels" (recomputed correct from the printed Chebyshev statement).
4. **Possible confusion of letters**: tn-graded uses $\lambda=\sigma^2t^2$ in (d) and $\lambda_\pm$ for eigenvalues in the Check remark,
   while the dictionary's $\mathcal A_R(\lambda)$ has $\lambda$ for the clock rate; tn-cut uses $R$ as a label "right".
5. **tn-graded (d)**: "diverges as $\lambda\to\infty$" is the writer's explicit direction of the limit; the sources say "gives
   divergence on this fixed test" (REVIEW43 line 45). It is the only reading of the scaling $\lambda=\sigma^2t^2$ of `f-obstructions` I(b).
6. **tn-certificate step <1>1**: the attribution of the factor $\max(1,b^{-1})$ in $C$ to the radial integral of each of the $2N$
   bosons is the writer's reading; the printed conclusion is "the absolute mass is bounded by $C$" with $C$ as defined.
7. **Dependency change in tn-grid** (made by this audit): after (c) left the statement, the statement and proof cite only `ft-costs`;
   the head and the row of `dagrows/tn.md` were changed from `tn-certificate, ft-costs` to `ft-costs`. NODEMAP does not list
   dependencies. `tools/dag.py assemble` and `check` pass (415 rows, 0 errors).
8. **tn-open (e)** "No evaluated 0.01-accurate interval at the three narrower clock rates is in the record of this report" is read
   from the table of intervals, not printed; NODEMAP's row of tn-open still says "narrower widths" (not edited).
9. **References to other reports**: tn-open (g) "REPORT3 sections 1 to 2 and 8" (prefix f) is a section reference; `rename/f.md`
   gives displays, not sections, so it is left as a citation of the report. No other "REPORTn (k)" citation occurs in the
   statements or proofs of the prefix.

## Counts

Displays and constants compared: 69 displays and formula blocks (dilation 2, graded 6, certificate 12, bases 11, grid 7, cut 2,
schmidt 4, time 6, endpoints 4, rank 1, open 14 (tables and cost formulas)), about 330 constants and numbers (token script both
directions, plus by eye). Corrections by severity: A 0; B 7 (tn-dilation 1: flat-coordinates sentence; tn-graded 1: fixed-potential
values; tn-certificate 1: finite-array sentence; tn-bases 1: unreviewed clause moved; tn-grid 2: unreviewed (c) moved, Repair remark;
tn-schmidt 1: along-row sentence); C 15 (tn-graded 1: $p_t$; tn-bases 2: heading, addendum; tn-grid 1: Reading (v); tn-time 1: "rate" for
"width" in three places; tn-open 3: provenance, (e), (h); `rename/tn.md` 5 rows: S_h, three tn-certificate displays and (11)/(8)
renumbering counted as one, tn-bases (6), tn-time (20), tn-grid table; `dagrows/tn.md` 1 row; tn-grid head 1). After the corrections
`nodes/test.sh tn` prints COMPILED (45 pages), no overfull box wider than 5 pt, no missing character (the "1" printed under
"undefined references" is the count of a font-shape warning of the class file, as for every prefix);
`tools/dag.py assemble` and `check` pass.

## Owner's decisions (2026-12-05)

- Corrections B and C of the audit stand, including the two passages moved to remarks headed *Not refereed*
  (`tn-bases`, the compressed-potential clause; `tn-grid` (c), the use of the grid in the circuit bound and the
  clock tail) and the resulting dependency list of `tn-grid` (`ft-costs` only).
- Unresolved 1 and 4 (reserved letters with a local meaning: r_±, F, H_ij, T_j, R, λ): not renamed, as in the
  first edition, because the nodes are transcriptions of refereed text; listed in the dictionary under
  *Known departures*.
- Unresolved 2 (`tn-grid` step ⟨1⟩4, the constant 31/60) and unresolved 6 (`tn-certificate` step ⟨1⟩1, the
  attribution of max(1, b^{-1}) to each of the 2N bosons): sent to the supplemental referee pass
  (`REVIEW_T6b`, items TN1, TN2), with the other supplied passages as one item (TN3) and the two *Not
  refereed* remarks (TN4).
- Unresolved 3, 5: left as marked Readings. Unresolved 7: accepted. Unresolved 8: the row `tn-open` of
  `NODEMAP.md` now says "slower clock rates". Unresolved 9: left.

## After REVIEW_T6b (2026-12-05)

The supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round) ruled on the passages of this prefix that the transcription had supplied or that the audit left unresolved. Statuses are unchanged. The repaired node files have not been refereed again.

| item | node | verdict | what was done |
|---|---|---|---|
| TN1 | `tn-grid` | CORRECT | nothing (31/60 telescope confirmed) |
| TN2 | `tn-certificate` | CORRECT | nothing; the referee's optional rewording of the radial-integration sentence was not substituted |
| TN3 | `tn-dilation` | CORRECT | nothing |
| TN3 | `tn-graded` | CORRECT AFTER REPAIR | last sentence of step ⟨1⟩8 replaced by the referee's (exceptional set "v ≠ E/σ" removed); statement unchanged; marked "corrected after REVIEW_T6b, item TN3" |
| TN3 | `tn-certificate` | CORRECT | nothing |
| TN3 | `tn-bases` | CORRECT AFTER REPAIR | STATEMENT (a) and step ⟨1⟩1: Chebyshev bound for s > 0, unit mass at zero for s = 0, g_0 = |0⟩; step ⟨1⟩7: creation-operator sentence and strong-disorder deduction replaced by the referee's (plane versus finite patch); dependency s-rate added to the node head and to the row in `consolidation/dagrows/tn.md` |
| TN3 | `tn-grid` | CORRECT | nothing |
| TN3 | `tn-cut` | CORRECT | nothing |
| TN3 | `tn-schmidt` | CORRECT | nothing |
| TN3 | `tn-time` | CORRECT | nothing |
| TN3 | `tn-endpoints` | CORRECT | nothing |
| TN4 | `tn-bases` | CORRECT (remark true for the bounded register) | remark "Not refereed" reworded to "Refereed in REVIEW_T6b (item TN4)" with the referee's formulation; stays a remark |
| TN4 | `tn-grid` | CORRECT (remark true) | remark "Not refereed" reworded likewise, with the referee's replacement for the circuit and clock; stays a remark; dependencies unchanged |
| TN5 | `tn-graded` | CORRECT | nothing |
| TN5 | `tn-bases` | CORRECT | nothing |
