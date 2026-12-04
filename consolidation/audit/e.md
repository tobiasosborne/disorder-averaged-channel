# Audit of prefix e (REPORT.md, REVIEW.md of `theory/large_t/`)

Method: every node statement and proof read against REPORT.md and REVIEW.md; the review records against REVIEW.md line numbers; dependency lists against `\nref` in `statement` and `proof`; statuses against NODEMAP. After the corrections `nodes/test.sh e` prints COMPILED, no missing characters, no overfull box wider than 5 pt.

REVIEW coverage (what the referee read): claim (3) and its finite-degree version, section 3 steps 1-5; section 8.3; section 2 steps 1, 2, 3, 5, 6; section 4 steps 1, 2, 3; numerical checks. Not read: sections 1, 5, 6, 7, 8.1, 8.2, 8.4 (apart from the checks it names), 9; section 2 step 4 (examples, partly recomputed); section 4 steps 4, 5.

## e-cone (accepted) -- verdict: faithful (one added remark)

Statement (a) to (f) is covered by REVIEW steps 1, 2, 3, 5, 6 of section 2 (REVIEW lines 52-60). The examples (report step 4) are outside the statement, in a `Not refereed.` remark. Display (3), formulas (4), (5), (6), (7), recurrences, constants `(2\pi)^{r/2}/\sqrt k`, `-(k-1)\sqrt{k(k-1)/(2\pi b)}`, `1/4+\arcsin(1/3)/(2\pi)`, and all numbers of the Check remark (table of nine values, referee values 0.0116729736, 0.0536956787, 0.01050194105, 0.07947285970, 49,152, 4,644, 3,456, 0.304086724, -3.325298834, -3.324607369, 0.047717371, 0.047711337, 0.047636693) compared digit by digit: identical.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| (b), `k=1`: "$I_{pq}=1$ (point mass)" | REPORT 2.2: "The singleton k=1 uses point-mass integration" | value 1 is the transcriber's evaluation (immediate: one site, weights 1); report gives no value | C | left, see Unresolved 1 |
| (f), displayed integral over $(0,\infty)^k$ with $\delta$ | REPORT 2.6 | report only says "normal mass at unit scale in the dropped-coordinate measure" and "Fourier inversion of $\delta(\sum s_ix_i)$"; the display is the transcriber's explicit reading; checked: it gives (7) | C | left |
| (e), "all pairs with the same edge-count matrices have the same $T$" | REPORT 2.5 ("take an ordered pair of such matrices, multiply their M's, hopping monomial and (1)") | restated; true because $I$ depends only on supports and visit numbers | C | left |
| Question (7), word expansion as input | REPORT 2.1 cites [AM-1, AM-3]; REVIEW step 1 re-derives it | node says "The input ... is AM-1 and AM-3 of `x-am-strong`" in proof step 1.2.5 but the remarks did not say the report only sketches it | C | corrected: sentence added to the Scope remark (report labels it P/D, referee re-derived it). `x-am-strong` is in the dependency list and is cited by `\nref` in the proof (step 2.5): correct under rule 6 |

Status accepted = NODEMAP. Review file e-cone.md: line numbers 52, 54, 56, 58, 60, 72-74 correct.

## e-count (accepted) -- verdict: corrected (remark added; mathematics faithful)

Digit-by-digit checks (question 1 and the constants): `1.64` (REPORT sec. 3 (3), step 2; REVIEW line 20: `(16-21^2/25)v=-1.64v`; 16-17.64 = -1.64 recomputed) identical; `\beta=24\log(3/e)=24(\log3-1)=2.366694928035\ldots` identical to REVIEW line 26 (report states only `>2.36`; recorded in the Repair remark); `\|C_t\|_1\le1+E(a)` and `\|C_t-p_t\|_1\le E(a)` identical to REVIEW line 32; step-4 numbers `-1.52`, `-7.04`, `16v-6-2(\sigma/J)^2v^2/25`, `10-288/25`, `16-576v/25`, `k\le\lceil24a\rceil+1\le24a+2\le25a`, `e^{-1.52a}/(1-e^{-7.04a/8})+\tfrac32e^{-\beta a}` identical to report and REVIEW lines 36-40. Shell data `L=2v-3/4`, `v=1+j/8`, `L-s\ge s-1\ge0`, `1\le L\le2v`, `(8La)^h/h!`, `N=\lfloor24La\rfloor+1`, `(e/3)^N`, ratio `1/3`, factor `3/2`, `4^h`, `2^h/h!` identical. Numbers in the Check remark (10^{-111.97}, 10^{-5.60}, 10^{-26.90}, 10^{38}, first 64 shells) identical.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| (c), display (2) with numerators `e^{-1.64a\cdot9/8}`, `e^{-\beta a\cdot9/8}` | REPORT 3.3: "The error bound is (3) with the two numerators starting at v=9/8"; REVIEW line 34: "the geometric series now start at v=9/8" | the explicit formula is the transcriber's unpacking, written in neither the report nor the referee report. It is the first-term-removed form of the two geometric series (ratios `e^{-1.64a/8}`, `e^{-\beta a/8}` unchanged), so it is exactly what "numerators starting at v=9/8" means, but the node presented it as the report's formula | C | corrected: remark `Reading of (2).` added. The part stays in the accepted statement because the referee verified the step "subtracting the signed first-shell contribution removes exactly that part of the error, and the series start at v=9/8" |
| (e), clipped count at any $\sigma>0$ | REPORT 3.4 last sentences; REVIEW step 4 (last sentence of the step) | covered by the verdict on step 4 (physical tail estimate with `L=1`); not separately computed by the referee | C | left, see Unresolved 2 |
| (a), "$\sum|\widetilde T|<\infty$" | REVIEW line 30 ("absolute summability of the full pair integrals") | node states summability of the signed pair terms; implied by the referee's bound (integrals of $|B|$) | C | left |

Dependencies `e-cone, dictionary`: correct (`\nref{in-ko}` occurs only in a remark). Status accepted = NODEMAP. Review file e-count.md: lines 3, 9, 16, 34, 36, 42, 26, 32, 77, 72, 20 correct.

## e-tree (accepted) -- verdict: corrected (dependencies, one remark)

(1), (2), (3), (4), the density `D_S`, `q_T=\delta_0-\delta_x-\operatorname{div}T`, `i^{f}J_f(2a\sqrt{l_il_j})`, `2^{|S|}`, `\prod l_i^{q_i/2}`, and the `Not refereed.` text on items 4 and 5 (`(2\pi a)^{-(k-1)/2}`, `\exp[ia\phi+i\pi\,\mathrm{sgn}/4]`, "minus twice the rooted weighted Laplacian", aligned maximum, checkerboard minimum) compared with REPORT sec. 4: identical. Check remark numbers (-0.00009761-0.00104210i, 0.00000027, 0.00000020, -0.00009733-0.00104223i, 1.25e-15, 8.67e-16) identical.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| `\nodehead` dependencies `e-cone, x-pl-ko, in-ko` | rule 6 | `x-pl-ko` and `in-ko` are cited only in the `Not refereed.` remark; statement and proof cite only `e-cone` | C | corrected: dependencies are `\nref{e-cone}`; dagrows row corrected |
| (a), exponent "$\sum^{\rm oriented}$ over all ordered pairs" | REPORT 4.1 writes `\sum_{i\sim j}^{\rm oriented}` without definition; in 4.2 "orient each undirected edge once" applies to the product on the right | node's gloss "all ordered pairs" is the transcriber's reading (needed for the Fourier series `\exp(i2a\sqrt{l_il_j}\cos(\theta_i-\theta_j))` and for the factorial cancellation with both directed counts per edge); consistent | C | left, see Unresolved 3 |
| Scope remark | REPORT 4.2: "Use (4) at zero occupations" | omitted (only the referee's "gives the face values directly" was present) | B | corrected: quoted in the Scope remark |
| (b), "sum in (2) is absolutely convergent at positive occupations" | REVIEW line 66: "The regrouping is absolute at positive occupations" | node states convergence of the sum; the referee states the regrouping is absolute, which implies it | C | left |
| (c), integral over "the product of the two simplices" | REPORT 4.3 | zero extension of `l, l'` to the union of supports (as in `e-cone`) not repeated | C | left |

Question (7): `e-tree` (a) does not cite `x-am-strong`; it depends on `e-cone` (6) (the word count), which carries `x-am-strong`; dependency `e-cone` suffices. Status accepted = NODEMAP. Review lines 64, 66, 68, 75 correct. Referee coverage: steps 1, 2, 3 cover (a) to (d); items 4, 5 are in the remark only. Correct.

## e-cesaro (accepted) -- verdict: corrected (dependency)

Statement against REPORT 8.3 and REVIEW lines 46-48: integration limits `\max(T,(h-1)/(24J))` to `2T`, `p=h-r-j\ge0`, `(2T)^{p+1}` over `T(p+1)`, bound `e^{-1.52JT}/(1-e^{-7.04JT/8})+\tfrac32e^{-\beta JT}` for `JT\ge2`, `\sigma\ge12J`, `|\mu_x|(\mathbb R)\le1`, countably many atoms: identical. All of the statement is covered by REVIEW lines 5, 46-48.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| `\nodehead` dependencies `e-count, dictionary` | rule 6 | proof step 1.1 cites `\nref{e-cone}` (degree of $B$ at most $\nu-r$) | C | corrected: `e-count, e-cone, dictionary`; dagrows corrected |
| (c) "$=\sum_{x\in\mathcal B}\Pi_{xo}$" | REPORT 8.3 ("which can then be averaged over disorder and summed over a fixed finite box") | identification with the dictionary's $\Pi_{xo}$ (dictionary line 46) is correct | C | left |

Status accepted = NODEMAP. Review lines 5, 46, 77 correct.

## e-saddle (draft) -- verdict: corrected

Display (1), the minimum `\varphi^*_n=\sqrt{\mathsf b}\chi_n`, (2), (3), (4), `|\zeta_j|^2=2`, 31.992, 32.014, 31.9995 for N = 1024, 8192, 131072 identical. Node says plainly "not refereed".

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| proof step 1.1 last sentence | REPORT sec. 1 item 1: inputs KO (20)-(31), supplement (44), (69)-(72); AM-1, PL-7-13 | node wrote "the word expansion of x-am-strong (AM-1), identified there with the bridge measure of in-ko" and "the bridge-mode representation PL-13": an identification the report does not state (review record e-saddle.md itself lists it as unreviewed) | C (wording of an input, no mathematics in the statement) | corrected: now "the report cites as inputs KO, AM-1, PL-7 to PL-13", dependencies unchanged (all three still cited in the proof) |
| statement (a), "normalised fluctuation determinant is one" | REPORT findings page ("unit normalized fluctuation determinant") | sourced in the summary, not in sec. 1 | C | left |

## e-square (draft) -- verdict: faithful

(5), `c_{d,l}=(Jt)^{2l}d!/[l!(d+l)!]`, ring `4d+1`, `2\sum(2Jt)^j/j!`, `O((1+\log d)^{3/2}t^3/d^2)`, `2\delta u,2\delta u,\delta u`, `e^{-2\sigma^2\delta}`, `\dot D^*=-2i\delta(\chi-\int\chi)`, `-\tfrac23J^2\sigma^2\delta^2`, `E[u(1-u)]=1/6`, `4J^2`, `2t^2/(d+2)`, `t^2/(d+1)`, `O(\delta_d^{3/2})`, `-1/(12d)` identical; check remark numbers (0.7443(19), 0.3245(26), 0.04505(86); 0.74194, 0.31352, 0.03941; 0.0533; 0.05174(150); 0.94361(41), 0.94282, 0.94135; 0.05043(103), 0.04296(72), 0.04076(38)) identical. Not-refereed statement plain.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| Check remark, last clause "ratios ... are above $\Psi$ at all four values" | REPORT sec. 5.7 / summary | arithmetic observation on the listed numbers, not in the report | C | left, see Unresolved 4 |

Dependencies `in-ko, dictionary`: correct (`in-ko` cited in proof step 1.4). Status draft = NODEMAP.

## e-front (draft) -- verdict: corrected

(1), (2), (3), `C_J\sigma^2 s\log(2+s)`, `3\sigma^2`, `\epsilon(s)\le\sigma s`, `\Theta\le C\sigma^2s^2`, `\Theta(2s)\le2\Theta(s)+\epsilon(s)^2`, `n\Theta(L)+\binom n2\epsilon(L)^2`, `n=\max(1,\lceil\sigma t\rceil)`, `4\Theta(t)`, `2\Theta(t)`, ranges `\alpha>2/3`, `8/9<\alpha<1`, `\alpha>7/9`, check numbers (0.23663, 0.23598, 0.23484, 0.23414, 0.18168(19), 0.13825(5), 0.10551(1), -0.01123, -0.00532, -0.00236) identical. I checked the thresholds by substituting (2): `t^{1-2\alpha}`, `t^{2-3\alpha}` against `t^{-1/3}`, `t^{-2/3}` give 7/9, 8/9, 2/3.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| header: dependencies `x-ch-dilation, x-ch-series, dictionary` | rule 6 | the two register nodes occur only in the `Not refereed.` remark | C | corrected: dependency `dictionary`; dagrows corrected |
| header: "$C$ is an absolute constant" | REPORT 6.1: $C$ in `\|E D_s\|\le C\sigma^2s^2` | report does not say the constant is absolute | C (hypothesis added) | corrected: "a constant (the report does not say on what it depends)" |
| (b), projector written `\Pi` | dictionary reserves $\Pi$ (plateau kernel) | reserved symbol with another meaning (the explicit inequality is also the transcriber's unpacking of "expanding the quadratic observation against any projector") | C | corrected: `\Sp` |
| (d), "one-sided clean 1D tail $=\sum_{y\ge d}\mathcal J_y(2a)^2$" (question 3) | REPORT 6.4 does not display the sum | reading checked: the Euler-Maclaurin endpoint term $\tfrac12 f(d)=\tfrac12a^{-2/3}\mathrm{Ai}(z)^2$, the integral $a^{-1/3}I(z)$ and the square `1-(1-2\,{\rm tail})^2` reproduce (7) exactly | C | corrected: reading flagged in the Scope remark |
| (b), "weak-disorder large-time regime" (question 3) | REPORT 6.2 uses the same words undefined | transcribed as written; consistent with the substitution of `e-split` (needs `\sigma<1`, `t\ge1/(1-\sigma)`, so that `1\le L\le1/\sigma`) | C | left, flagged in the Scope remark and Unresolved 5 |
| review file | "standard Bessel/Airy asymptotics are used from memory" | the report says only that no literature reference is given | C | corrected |

Status draft = NODEMAP; not refereed stated plainly.

## e-gap (draft) -- verdict: corrected (remark)

(1), (2), (3), (4), `(2\pi/t)^{c/2}`, `\sqrt{|\det H_\perp|}`, `c=N-q\ge N/2`, `i\operatorname{tr}(D\partial_y^2w')/(2t)`, `O(t^{-2})`, `O(t^{-c/2-2})`, and the check numbers (2.000000, 7.3e-15, 50/28/22, 1.46e-4, 1.57660054, 1.57660074, 0.0416655543, 0.0416655540) identical.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| (c) (4), "$\dd S$ the measure on the stratum" (question 5) | REPORT 7.3 writes `dS` without definition | the gloss is the transcriber's reading; the report does not say which measure (nor which metric enters $\det H_\perp$) | C | corrected: remark in `Not refereed.` |
| (b) "stationary iff $\psi_i^2=\psi_j^2$ at every site" | REPORT 7.2 "stationarity ... means" | "iff" and "simple spectrum" are the Hellmann-Feynman reading; correct | C | left |

Dependencies `dictionary`: correct. Status draft = NODEMAP.

## e-split (draft) -- verdict: corrected

(a) `O_{\mathsf b}(t^{-1}\log^2t)`: substituting `\sigma=\sqrt{\mathsf b}/t` into `\sigma^2t\log^2(2+t)+\sigma^3t^2\log(2+t)` gives `\mathsf bt^{-1}\log^2+\mathsf b^{3/2}t^{-1}\log`, so the substitution is right (question 2). (b) `\exp(2|\mu|b)`, `\exp[(|1-\mu|-1+\re\mu)b]`, `e^{4rb}`, `e^{4rb}r^{-K}/(r-1)` identical to REPORT 8.1; as a check, `2rb+2rb=4rb` and the tail sum `Mr^{-K}/(r-1)` agree.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| statement, last sentence "The bounds hold in the norm used by the report's estimates (trace-norm ...)" (question 2) | REPORT 8.1 never names a norm | asserted a norm the report does not name | C | corrected: "The report does not name the norm of these bounds; its argument uses ..." |
| header: dependency `x-ch-dilation` | rule 6 | cited nowhere in the node (not even in a remark) | C | corrected: `e-front, x-pl-ko`; dagrows corrected |
| proof step 1.1 "the weak-disorder large-time regime of e-front" | REPORT 8.1 | the report does not discuss whether `\sigma=\sqrt b/t` lies in that regime; it does (large t), see above | C | left |

Status draft = NODEMAP; "not refereed" stated.

## e-reference (numerics) -- verdict: corrected

Table: all 24 entries identical to REPORT sec. 9. `d=11` and the benchmark cell are in the dictionary (line 23).

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| statement, "what the data show": "At early times ($t=4,16$)" | REPORT 9: "At early times the two larger patches agree within sampling error" | the report does not say which times are early; the node fixed them | C | corrected: parenthesis removed |
| statement, tabulated quantity read as $P_R$ at $R=10$ (question 4) | REPORT 9 names no quantity ("independent open-square Gaussian samples at $\sigma=2.309,R=10$") | node says explicitly "the transcriber's inference"; review file says the same. Plausible: values at $t=4$ are of order $5\cdot10^{-5}$, and the figure caption concerns "fixed-square finite-size dependence" | C | left, see Unresolved 6 |

Status numerics = NODEMAP.

## e-obstructions (draft) -- verdict: corrected

`2.99\cdot10^{-6}` at `\mathsf b=3` (question 6): REPORT 8.2 says "at b=3 the direct integral divided by the leading approximation is 2.99 10^{-6}"; `27.08/\sqrt b` as first relative correction; identical in the node and in the dagrows row. The node says that the report does not say how it was computed. The six-row table, the four odds (85%, below 20%, even, below 10%), `\sigma/J=21,12,6,2.309`: identical.

Dependencies (rule 6): the node has only a statement; it cites by `\nref` exactly `e-count, e-cone, e-gap, e-split, e-saddle, e-tree, e-square, e-front` (e-cone in (a), e-square in (c) and the table, e-split in (d), e-count and e-tree in (e), e-saddle, e-front and e-gap in the table). So the eight dependencies are correct under rule 6 and the dagrows row agrees; nothing changed.

| location | source | what differed | sev. | action |
|---|---|---|---|---|
| (e) "There is no all-time absolute sum over lattice animals and no uniform absolute tail in the animal size" | REPORT 4.3: "An all-time absolute sum over lattice animals does not follow"; 3.5: "Whether an ordering by support gives a time-uniform tail in the support size is open"; table: "no uniform absolute animal-size tail" | the node asserted nonexistence; the report says it does not follow / is open | A (strength of a claim) | corrected: now "does not follow", "is open", and the table's phrase quoted as the report's obstruction; heading "No uniform absolute tail established" |
| (a) "needs $\sigma/J\ge21$ (12)" | REPORT 8.2: "its stated ratio of scales" | node supplies the thresholds of sec. 3 | C | left (consistent with REVIEW line 3) |

Status draft = NODEMAP; "not refereed" plain.

## Unresolved

1. e-cone (b): value `I=1` for `k=1` (transcriber's evaluation of "point mass").
2. e-count (e): the clipped-count claim for every `\sigma>0` is inside the accepted statement because step 4 is "correct as written"; the referee does not recompute it separately (it follows from the `L=1` factorial tail). If a stricter reading is wanted, it moves to a `Not refereed.` remark.
3. e-tree: meaning of `\sum^{\rm oriented}` in the report's (4) (both orientations in the exponent, one orientation in the product of (2)); the node's gloss is a reading.
4. e-square: the closing clause of the Check remark ("above Psi") is not in the report.
5. e-front (b): "weak-disorder large-time regime" is undefined in the report; transcribed as written.
6. e-reference: the tabulated quantity ($P_R$ at $R=10$) is an inference, as the node says.
7. The node cites "PL-7, PL-10, PL-13" through `x-pl-ko` and "AM-1, AM-3" through `x-am-strong`; I confirmed the mapping in CROSSWALK but not the content of those x- nodes (outside my files).

## Counts

Displays compared (numbered displays and unnumbered formulas, statement and proof, 11 nodes): about 150, plus the tables (24 entries of the e-reference table, 6 rows of the obstruction table, 9 numbers of the cone table) and about 90 numbers of check remarks.

Corrections: severity A: 1 (e-obstructions (e)); severity B: 1 (e-tree, "Use (4) at zero occupations"); severity C: 15 (e-tree dependencies; e-cesaro dependency; e-front dependencies, constant `C`, projector symbol, reading remark, review wording; e-split dependency and norm sentence; e-saddle input sentence; e-reference "(t=4,16)"; e-gap `dS`; e-count reading of (2); e-cone input remark). Dagrows row edits: 4 (e-tree, e-cesaro, e-front, e-split).
