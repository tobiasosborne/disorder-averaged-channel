# Audit of prefix fm (REPORT47, REVIEW47): boundary-law quadrature and Abel widths

Method. The nine nodes `nodes/fm-*.tex`, the nine records `reviews/fm-*.md`, `consolidation/rename/fm.md` and
`consolidation/dagrows/fm.md` were compared with REPORT47 and REVIEW47 (both read in full; line numbers below are those of
`cat -n`: REPORT47 306 lines, REVIEW47 201 lines). Every display, constant, threshold, exponent, inequality direction and range of
the statements was compared by eye against the seven "statements eligible for the record" (REVIEW47 lines 191 to 197) and the
report, and a token script compared every number of three or more digits of the nodes with REPORT47, REVIEW47 and
`scratch47/escape30.log` and the reverse (4 digits or more). Numbers of the nodes not in these sources (all explained): the
seventeen horizons and upper endpoints of the table of `fm-return` (f) (they are the table of `tn-endpoints` (a), which I compared
with `nodes/ft-enclosure.tex` (a), `nodes/z-finite-time.tex` (b) and with what the referee's `clock_envelope.py` reads: identical),
`162121` and `925817/200000` (transcriber's checks, true), the referee's script outputs `5.21, 1.28, 2.13, 6.96, 2.34, 5.50` and
`2.842` (verified in `review47_scratch/numerics_summary.log` and `exact_tree.log`), the expansion of the square polynomial
(`361/400+12/29`, `57/145`, `36/841`; recomputed), `0.00017918`, `0.13614` (transcriber's decimals, within the printed bounds),
`136, 33, 85, 288` (`D_p` and `d_a`; recomputed); `145, 400, 841` are the fractions of that expansion; `4228.3` and `85288` are
artefacts of the token script (line joins). Numbers of the sources not in the nodes:
the report's rounded headline values (`0.0166, 0.1591, 0.1089, 0.0017, 0.0018, 0.0040`: restored in `fm-numerics` (ii)), roundings of
the paired table, the ulimit and the arXiv number. Scripts read: `review47_scratch/independent_bounds.py` and its log,
`clock_envelope.py` and its log, `exact_tree.py`/`.log`, `numerics_summary.log`, `scratch47/escape30.py` and `.log`, and
`review47_scratch/replay/escape30.py` (identical to the author's, `diff`). I recomputed (Python, exact fractions where relevant):
the sufficient orders 65, 168, 575 (formula of (d)), the base-ten logarithms 70.26, 125.38, 228.31 of `binom(136+d_a,d_a)^2` with
`d_a = 33, 85, 288`, the query budgets 56,576 / 165,632 / 548,096 and the plain allocations (264 and 80, 258 and 512, 256 and
1792), `(162122/10^6)^10 > a^3 > (162121/10^6)^10` for `a = 0.002323478`, `a^{0.3} = 0.1621219`, the Fourier-window constant
`4/(7 pi k)`, the epsilon splitting of `fm-ladder` (b) including the case `m = 1`, `32V < epsilon`, and the sign test of all 27
comparisons of the table of `fm-numerics`.

## The points of the brief

**(1) Statements.** All seven statements of REVIEW47 section 9 were compared with the node statements. Result: identical, with
one exception (A, corrected). The items asked for:

- fm-tree: `(1+\|V\|/b)^2` (statement (b), step 2); test charge `r+2a+(1+a)\sum e_i` under the sup-norm pullback hypothesis (d);
  "at most `m` positive atoms" (c: "supported on at most `m` of the candidates"); `(b^{-3}+2\|C\|^2 b^{-5}) w_\Sigma` (f), the
  Wasserstein charge `r_transport + (1+\|V\|/b)^2 \sum w_i` (e). **Discrepancy (A, corrected):** statement (g) wrote
  `\mathcal A_R(\lambda)=(b/\pi)\int\|1_{B_R^c}G(E+ib)o\|^2 dE` without the disorder average; REVIEW47 line 23 has
  `(b/\pi)\int_{\mathbb R}\mathbb E\|1_{B_R^c}G(E+ib)o\|^2 dE`, and the dictionary's `\mathcal A_R` is an average. Inserted `\E`, and a
  gloss "the disorder average of the escape".
- fm-reflection: `q=\sqrt{1-b/(J+2b)}`, `(1/\sqrt2+J/b)q^k <= (1/\sqrt2+J/b)e^{-kb/[2(J+2b)]}`, the derivative bound
  `2\sigma\min\{|t|,J^j|t|^{j+1}/(j+1)!\}` with `j=\|y-o\|_\infty` (the single-intensity form `\sigma\min\{|t|,\dots\}` for the wave,
  REVIEW47 lines 51 to 56), `e_k=(1/\sqrt2+J/b)q^k/(2b)`, squared-norm error `e_k(2/b+e_k)`, `bL_E/\pi`, orders 65, 168, 575 at
  absolute error 0.01, `q_0=\sqrt{1-4bJ/D^2}`, tail `q_0^k/(1-q_0)`, `\sqrt{2\log(2N/\delta)}`, `0<\delta<1`, moment bounds
  `\sqrt2\varphi_*\log(\sigma/b)`, `2(M/\sigma)[1+\log(\sigma/b)]+1/\sigma`, `2^{1-p/2}\varphi_*b^{1-p}`: all identical.
- fm-leaf: `(2/a)(2^{-k}+e^{-a\sqrt{k/e}})` with `k=n-1>=1`; the sufficient `k`; the lower bound `n >= 1/[a(\pi M+\epsilon)]` for
  common real **probability** rules (the repair of item 3); `6\lceil t\rceil+1` nodes at error `6e^{-2t}`, `t>=1`, `c=\sqrt t`,
  `|j|<=\lceil3t\rceil`; twice the nodes at `6e^{-2t}/a` for an opposite-side pair; `t=\max(1,\frac12\log(6/\epsilon))` and
  `\max(1,\frac12\log(6/(a\epsilon)))`: identical. The repair of item 3 is applied in (c), (d) and recorded in the remark Repair.
- fm-return: the three intervals `[0.331734,0.496239]`, `[0.050619,0.440237]`, `[0.005999,0.434563]` at clock rates `J, 0.3J, 0.1J`
  (REVIEW47 lines 81 to 85); the table of REPORT47 lines 119 to 128 (24 pairs) is identical to the node; moments through gap order
  28 (`\mathsf d_m=14`; lower rule order 26, upper rule order 28: REVIEW47 line 87); masses `(\sqrt m\pm1)/2=11,10`; TV at most 21
  (stay) and 22 (escape); `0.162122`; `0.142633454` (the referee's, REVIEW47 line 93; REPORT47 line 164 has only `0.162122`).
- fm-positivity: `-177405113808353917979/5323500000000000` is `u_2-u_1^2`, the variance of a putative positive Stieltjes law with
  moments `u_i=(-1)^i(22+2i)!c_{22+2i}/(22!c_{22})` of `f_A(y)=A_{10}(\lambda)/(c_{22}22!y^{11})`, `y=(J/\lambda)^2` (REVIEW47
  line 105); also the Laplace square `-104473221152208093292021178700083/583064097033600000000000000000000000 < -0.000179` and
  `a_2-a_1^2=-1043621529158593589/7665840000000000000 < -0.136`: identical, and `independent_bounds.py` asserts all three.
  The five coefficients `c_22,...,c_30` of the Setting are in neither report (REPORT47 line 166 refers to `escape30.log`); I compared
  them digit by digit with `scratch47/escape30.log` (and `diff` of the replay log): identical.
- fm-ladder: `2Vd_*^{2m}+(4+H_{m-1}/d_*)\delta`, `d_*=\tanh(1/2)`; `4\delta+10V2^{-m}+6V(15/16)^m` (= `4\delta+5a_m+...`, `a_m=2V2^{-m}`;
  REVIEW47 line 196 versus line 121, they agree); odd `k`, `T=2\pi k/\Omega`, plateau `1/4`, `\cos(\pi/8)`, `4k!(g/\Omega)^k<=4\cdot2^{-k}`,
  Abel difference `<=2^{1-k}`, `\varpi` uniform on `[0,\pi/(8T)]`: identical.
- fm-kernel: `\widehat K_{\rm eff}(p)=(\mathbb E\widehat B_v(p))^{-1}-pI`, `0 <= \widehat K_{\rm eff}(p) <= p(c^{-1}-1)I`, `c=p_*[1-2(4/45)^2]^2`,
  `p_*=\prod_i[(JM/\sigma)\exp(-((50i+1)J/\sigma)^2/2)]` (REVIEW47 lines 160 to 168), `\|K_{\rm eff}\|<=16J^2`, `e^{t\delta}-1`:
  identical. (The brief says "the explicit `c` of REPORT47 section 7 or 8": it is REPORT47 section 8 step 2 and REVIEW47 section 7
  step 3; both print the same `p_*` and the same `[1-2(4/45)^2]^2`.)

**(2) Scope sentences inside the statements.** fm-ladder: present (end of the statement: "These pairs lie outside the Gaussian lattice model ...
an obstruction for a method that uses only the stated spectral shape ..."; parts (c), (d) are headed "abstract"). fm-kernel: present
(first sentence "FINITE open patch ... not a statement about the infinite lattice", and the paragraph "Not proved": tail limit and
logarithmic-size history fit). fm-reflection: present in (b) ("Raw uniform contraction is false") and (g) ("a finite-time bound ... does
*not* determine the rank ... at the small benchmark widths"). fm-return: the statement said nothing about the referee; **B, corrected**:
the heading of (f) now reads "(the referee's sharpening; REPORT47 states only the bound 0.162122 of (e))"; the inputs
`tn-endpoints`, `ft-enclosure`, `z-finite-time` are cited inside (f); the remark Repair already said so.

**(3) fm-numerics.** No proof environment; the first sentence of the statement says "sampled and floating-point ... never a proof and
never a certificate"; every section is headed "(sampled)" or "Floating-point checks (not sampled)". Sample counts: 4096 reference
fields, 128 paired fields; standard errors `0.00119455, 0.00181203, 0.00215129` (REVIEW47 line 142 to 144; the brief's
`0.001195, 0.001812, 0.002151` are REPORT47 lines 231 to 233), paired SE `0.000002683, 0.000092028, 0.000574492`: identical. Patch (open
`16^2`, launch `(8,8)`, `B_1`, `R=1`), heights `b/J = 0.3, 0.1, 0.03` with `M_b = 214, 640, 2134`, charge `rM_b` and `rM_b+P`: identical, and
the budgets and plain allocations recomputed. The table of nine rows (54 numbers) is identical to REPORT47 lines 249 to 257 (token
script). All 27 comparisons: the claim "the matched plain estimate has the smaller absolute discrepancy" holds in all 27 cells
(recomputed from the table; `numerics_summary.log` ends "Lower plain discrepancy in 27/27 comparisons"). The cap-16 discrepancies:
`0.01663505, -0.15908983, -0.10887105` against `0.00170018, -0.00183767, +0.00397540` (REVIEW47 line 148); the report's rounded
headline values `0.0166, 0.1591, 0.1089` and `0.0017, 0.0018, 0.0040` (REPORT47 line 10) were not in the node: **B, corrected**
(inserted beside the 8-digit values). The two figures for the uncompressed tree: REVIEW47 line 150 prints `2.85 x 10^{-14}`;
`exact_tree.log` prints `2.842e-14` (which rounds to 2.84, not 2.85: a slip of the referee, not of the transcriber); the node
(Floating-point checks (4)) states `2.85 x 10^{-14}` as the referee's text and says that the log prints `2.842 x 10^{-14}`, the review record
likewise. Left as it is (nothing in the node depends on the third digit). The comparison with `a-slab`: see (6).

**(4) Supplied passages and readings.** Table below.

**(5) Statuses.**

*fm-return (`checked`).* The sentence of REVIEW47 (line 79): "I reran the author's exact integer rotation/reflection and head-swap
recurrence and the rational solves. I also computed all 14 moments independently in the divided Hermite basis `H_\alpha/\alpha!` ... The
independent program uses different site packing, the maximal rather than minimal representative, signed orbit weights, exact division
by the target orbit size ... I evaluated the Gauss values again by bordered determinant ratios in fractions. All final rational
endpoints agree exactly with the replay before rounding". Scripts: `review47_scratch/independent_return.cpp` (log
`independent_return.log`, the 14 integer moments) and `independent_bounds.py` (reads those integers, computes `s d_7(\mu)` and
`1-d_7(x\,d\mu)` for the three rates with determinants over `Fraction`, asserts equality with the author's replayed `certificate.json`
and the three outward pairs, and asserts `(162121/10^6)^10 < a^3 < (162122/10^6)^10`); `clock_envelope.py` (exact, reads the table of
`ft-enclosure.tex`, prints 2323478, 515253234, 142633454 billionths and asserts the first two and the comparison). So the independent
recomputation covers the **last row** (`\mathsf d_m=14`) of the table, the moments, and the three clock bounds. The earlier rows (1 to
13) and the polarized enclosures are the author's script replayed by the referee (REVIEW47 line 87: "The replay also reproduces the
earlier rows"; line 89 "The replay reproduces the reported broad polarized intervals"); the grouped/ungrouped agreement of ten
moments is the author's. `reviews/fm-return.md` (Checked) says exactly this, including "Not recomputed independently". The node
head and the remark Check agreed with it, except that the Check remark called `(162121/10^6)^{10} < a^3` "the transcriber's check";
`independent_bounds.py` asserts it too: **C, corrected**. The status stands.

*fm-positivity (`checked`).* What REVIEW47 says: line 95, "The degree-30 reproduction is self-contained ... The five rationals
through degree 30 reproduced REPORT38's corresponding outputs. The derivation and arithmetic of this test use no unrefereed statement
from REPORT38 and check neither the subsequent coefficients nor its claimed time horizon", with the link
`review47_scratch/replay/escape30.log`; line 184 lists `escape30.py` among the "Author arithmetic replay" programs (compile or run
"in `replay/`"). `replay/escape30.py` is `diff`-identical to `scratch47/escape30.py` and the log is identical. The script computes
the five coefficients, **asserts `coeff == REPORT38's taylor38.out`** and then the two variances. So **the referee only replayed the
author's program** for the five coefficients; he wrote his own programme only for the three obstruction numbers
(`independent_bounds.py`: reads `replay/escape30.log`, asserts `c_22=4/(11!)^2` and `c_24/c_22=-23/144-(11/156)(2309/1000)^2`,
asserts the square `< -179/10^6` and the time variance `< -136/1000`, and asserts the clock-averaged variance equals
`-177405113808353917979/5323500000000000`), and he gave `c_22` and `c_24/c_22` as closed forms himself (line 95); the remainder
bound `21K_{32}` is proved in his text (line 105), not by script. `reviews/fm-positivity.md` says all this correctly ("a rerun of the
author's script ... not a separately written program"; "Not recomputed independently by the referee: the coefficients by a program
other than the author's"). The node files did **not**: the head `\provenance` said "reproduced exactly by the referee's independent
degree-30 program", the proof step <1>2 said "reproduced in exact arithmetic by two independent programs", and the remark Check said
"by an independent replay". **Corrected** (C, but it bears on the status): head, step <1>2 and Check now say what the record says.
**Status left for the owner.** My reading: the exact numbers of the obstructions (the negative square and the two variances) were
reproduced independently from the coefficients; `c_22` and `c_24/c_22` are independent closed forms; `c_26, c_28, c_30` (and the
rational `c_24`) rest on the author's script, whose output equals an earlier program of the same author model (REPORT38, itself
unrefereed). If `checked` means "an identity or constant reproduced by exact computation", the replayed script plus the independent
arithmetic meets it; if it means an independently written program for every constant, it does not. The three obstruction
statements are only as strong as `c_26`; the signs would change only if those coefficients were wrong. I recommend keeping
`checked` with the sentence now in the head, or lowering to `accepted`; this is the owner's decision.

*fm-open.* No proof environment (checked). The odds are labelled "the author's, subjective" in (d) and in the heading of the
quotations, the referee "states nothing about the odds" (REVIEW47: none; checked by search for "probab" and "odds": none).
The costs: heading of (b) says "The costs of a full ambient dictionary. The author's counts; not necessary ranks" and the text "are
costs of a full ambient dictionary: they are not lower bounds on any rank ...", as REPORT47 line 297 ("These are costs for a full
ambient dictionary, not necessary ranks or an escape certificate"). The magnitude "dimension `10^{70}` to `10^{228}`" was a loose
rounding of the report's "about 70.3, 125.4, 228.3" base-ten logarithms (`10^{228.3}` is twice `10^{228}`): **C, corrected** in the
node and in `dagrows/fm.md` to "about `10^{70.3}` to `10^{228.3}`". (`NODEMAP.md` row `fm-open` has "10^70 to 10^228": the
owner's; recommended to change likewise. `reviews/fm-open.md` has the same phrase in `## Gaps`; it is a record of the node's text and
I changed it too, see the list of corrections.)

**(6) Rule 10, dependencies.** A script compared the head list with the set of `\nref` in the statement and proof environments of each
node: equal for all nine (kernel: `x-pl-ko`, `o-inverse`; reflection: `ft-positivity`; return: `p-gap-measure, p-pointwise, tn-endpoints,
ft-enclosure, z-finite-time`; tree: `a-slab`; open: the six nodes; ladder, leaf, positivity: `dictionary`). After my corrections the head
of `fm-numerics` is `dictionary` and `dagrows/fm.md` agrees (`—`); `dag.md` regenerated. Cited parts, checked in the node files:

| citation | where | exists with the cited content |
|---|---|---|
| `a-slab` (a), display (3) | fm-tree step <1>8 | yes: Plancherel identity `\int\|\eta\mathcal P G e\|^2 d\nu = 2\eta\int e^{-2\eta u}\|\mathcal P e^{-iu\tilde H}e\|^2du`, `\sigma`-units; conversion in step 8 verified by me (`\eta=b/\sigma`, `u=\sigma t`) |
| `ft-positivity` (a), proof step <1>1 | fm-reflection (g) | yes: half-plane norm `<= z^j/j!`, every sample; stated there on `\mathbb Z^2` (that the argument covers an open induced patch is REVIEW47's; noted in the node's Reading, see table) |
| `p-gap-measure` (c) | fm-return (a), step 1 | yes: `\mathcal R_a` a.c. off 0, finite signed landing measures `\mathcal D_{xa}` |
| `p-pointwise` | fm-return (a) | yes: plateau equals pointwise limit |
| `tn-endpoints` (a), (b) | fm-return (e), (f) | yes: the 17-row table (identical to the node's table of (f)), `0.002323478` at rate `J`, `0.515253234` at `0.1J` |
| `ft-enclosure` (a), `z-finite-time` (b) | fm-return (f) | yes: 14 rows and the 3 short-time rows plus `.999944565749` |
| `x-pl-ko` (f) | fm-kernel steps <1>2, <2>1 | yes: `\mathcal G^{-1}=p+\mathcal M_V(p+\kappa)`, `\mathcal T_{a_0}=\mathcal P a_0^2[a_0^2+(\mathrm{ad}H)^2]^{-1}\mathcal P`; it has `(2DJ)^2=64J^2` (weaker than the referee's `16J^2`: the node says so in its Reading) |
| `o-inverse` (a) | fm-kernel step <1>2 | yes: `\mathcal T_{a_0}\downarrow\Pi_V` strongly |

`fm-reflection` cites `fm-tree` **in the statement** (part (f): "`\nref{fm-tree}`-type charge; not proved here") and in the remark Scope;
REVIEW47 does not name `fm-tree` (line 49: "Repeated tree levels still need a separate pullback or transport estimate", and REPORT47 line
87: "Across further levels one must verify (2) again"), and no step of the proof uses it. The `\nref` inside the statement would
make it a dependency by rule 10 (the head did not list it, so the head and the `\nref`s disagreed). **Corrected** (C): both occurrences are now
`\texttt{fm-tree}` (comparison); the head `ft-positivity` stands. The comparisons `tn-cut`, `mm-spatial` (fm-tree), `ft-costs` (fm-reflection),
`tn-time`, `sp-gap`, `ft-positivity` (fm-positivity), `tn-time` (fm-ladder), `mm-register`, `mm-spectrum` (fm-kernel; checked that these two
are the NODEMAP rows of REVIEW46 statements 1 and 3), `fm-numerics` and REPORT38 (fm-open) are all `\texttt` in remarks. All dependencies have status
accepted or checked in `dag.md` (`a-slab` accepted, `ft-positivity` accepted, `p-gap-measure` accepted, `p-pointwise` accepted,
`tn-endpoints` checked, `ft-enclosure` checked, `z-finite-time` accepted, `x-pl-ko` accepted, `o-inverse` accepted). No `input` node
is involved.

*fm-numerics and `a-slab`.* In the transcription the Observable sentence read "(the Ward identity and `\nref{a-slab}` (a))" and the head
listed `a-slab`. The sources: REPORT47 line 241 ("by the Ward identity and REVIEW43 statement 2"), REVIEW47 line 146 ("The Ward formula
gives the integrand ..."); neither cites `a-slab` for the numerical node. `a-slab` appears in the sources only in REVIEW47 line 23 (the
clock conversion, used: `fm-tree`) and in the attribution paragraph (line 175: "Schur and Ward identities precede this report and agree
with `tn-cut`, `a-slab` (a), `q-abel` (a)": a comparison). The numerics node computes midpoint sums of the integrand; the clock
normalization identifies the observable with the Abel escape but no number depends on it. **Decision (C, corrected):** a comparison:
`\texttt{a-slab}` in the sentence, head `dictionary`, `dagrows/fm.md` `—`.

**(7) Notation against the dictionary.** The entry "Abel average of the escape at a clock rate" (`dictionary-body.tex` lines 140 to
148) writes `\lambda` for the rate and `b=\lambda/2` for the height and warns that `tn`, `sp`, `mm` write `\eta`. No `fm` node uses `\eta`
(grep). Each node says which it uses: `\units` of tree ("`b` is a resolvent height, `\lambda=2b`"), reflection, leaf, numerics, open (height `b`);
return, positivity, ladder (rate `\lambda`; the height `b=\lambda/2`); kernel (Laplace variable `p`, an inverse time). Mixed uses: none (`fm-tree` step 8
converts height to rate once, `b/\pi\int ... = 2b\int e^{-2bt}...`). Clashes with the reserved list found and treated:

| node | symbol | use | action |
|---|---|---|---|
| fm-ladder (b), step <1>3 to <1>4 | `\xi` (slack of the optimization; the referee's letter) | `\xi` is reserved | renamed `\varsigma` (rename table) |
| fm-kernel step <1>5 | `\tau` (`t=\tau/p`) | `\tau` is reserved | renamed `\mathsf u` |
| fm-reflection (g) and step <1>7; fm-positivity step <1>2 | `\Pi` (orthogonal projection) | `\Pi` is reserved | renamed `\mathcal Q` (same kind of object as the landing projection of (e)) |
| fm-reflection step <2>1 | `y=\|\mathcal R_bW_ia\|` and in (g) `y` a site: two meanings in one node | rule 1 of CLAUDE.md | norm renamed `\mathsf n` |
| fm-leaf (d) and proof step <1>5 | `t>=1`, `c=\sqrt t`: a dimensionless contour parameter; `t` is reserved (time) | the report's letter | declared in `\units` ("not a time") |
| fm-positivity statement | coefficients `c_d`, `d=22,...,30` (an even integer index; reserved `d=R+1=11`) | the report's letter | left (Unresolved 4); the Setting says `d=22,24,...,30` |
| fm-positivity | remainder `\mathsf R`, `\mathsf R_{\rm A}` (sans-serif; `R` reserved) | different letter | left |
| fm-ladder | `\kappa` in step <1>3 (`\kappa=(c-x)/(c+x)`; the reserved is `\kappa(\tau)`) | local | left |
| fm-ladder | `\mathfrak H_k` harmonic numbers, `T=2\pi k/\Omega` time, `V` total variation (reserved only `V_d`), `\sigma` | the units line said "`\sigma` in (a) and (b) is not used", but the report's closing example is the range `[1/T,\sigma]` (step <1>4, last sentence) | units sentence corrected to say so (C) |
| all | `F`, `P`, `Q`, `H`, `d`, `h`, `R`, `M`, `U`, `L` | renamed in the table of `rename/fm.md` (`\mathcal F`, `\iota`, `\Theta`, `\mathcal H`, `\mathsf d`, `\mathsf h`, `\mathcal R`, `\mathsf N`, `\mathsf U`, `\mathsf L`) | right; `M` keeps its meaning 1/sqrt(2 pi) in leaf and reflection |
| fm-tree | `w`, `e`, `r`, `a`, `C`, `z` | local | consistent within the node (`C` the coupling; `r` the recompression residual; not `r_\pm`) |

## Table of passages not in REPORT47 or REVIEW47 (and the Readings)

"Printed" = the conclusion of the passage is printed in the source at the place given; "routine" = the passage fills in the
derivation of a printed conclusion by elementary algebra or a standard inequality that I checked; "new" = new mathematics. No passage
is new mathematics. A Reading never strengthens the statement unless said.

| node, step | passage (summary) | conclusion printed at | class | Reading strengthens? |
|---|---|---|---|---|
| fm-tree, <1>1 | verification of `(I+gV)(I-g_VV)=I` from `g_V=g-gVg_V` | REPORT47 line 35, REVIEW47 line 19 | routine | |
| fm-tree, <1>2 | check of the difference formula `(I+gV)^{-1}[g(I+Vg')-(I+gV)g'](I+Vg')^{-1}` | REVIEW47 lines 20 to 22 | routine | |
| fm-tree, <1>4 | the four-term decomposition `[\int(f\circ F_V-p)d\mu]+...`, telescoping | formula (2): REPORT47 line 41, REVIEW47 line 25 (words only) | routine (the Reading (d) of the remark: the formalization of `e, e_i, r, a`) | no: the hypotheses (pullback on the product of the supports of the exact and numerical children, `r` against the numerical product) are the report's |
| fm-tree, <1>5 | "its coefficients sum to zero because the first coordinate is 1" | REVIEW47 line 27 ("zero sum in its constant coordinate") | printed | |
| fm-tree, <1>7 | the displayed arithmetic `\frac1b[b^{-2}+\frac{\|C\|^2}{b}\cdot\frac2b\cdot b^{-2}]`; `\Im(H_c-z-\Sigma)\preceq-b` | constant `b^{-3}+2\|C\|^2b^{-5}`: REPORT47 line 53, REVIEW47 line 32 | routine; recomputed | |
| fm-tree, <1>8 | conversion of `a-slab` (a) (`\sigma`-units) to the physical clock | REVIEW47 line 23 ("with physical normalization as in a-slab (a)") | routine; verified against `nodes/a-slab.tex` (3) | |
| fm-reflection, Setting (Reading) | port bookkeeping: internal ports on seam bonds, external on the other exposed bond endpoints, `\mathsf g`, `\mathsf h`, `\mathcal H_{\rm joined}` | REPORT47 lines 61, 67, 73, 85 | Reading | no |
| fm-reflection, <2>3 | the integrals behind the moment bounds (`|s-ib|>=b` on `|s|<=b`, mass `2b\varphi_*`) | REVIEW47 line 38 (bounds printed) | routine; recomputed | |
| fm-reflection, <2>3 of (d) | `(I-C)^{-1}=\frac12(I-T)^{-1}` and `\frac12\sum T^j=\frac12(I-T^k)(I-T)^{-1}` | REPORT47 line 83, REVIEW47 line 45 | routine | |
| fm-reflection, <1>6 | `D_p=136`, `d_a=33,85,288` for the quoted logarithms | REPORT47 line 297 prints only the logs | routine; recomputed (70.26, 125.38, 228.31) | |
| fm-reflection, <1>7 | explicit Duhamel formula; "the other half-planes are images"; derivative of `\|\mathcal Q\psi\|^2` is `2\Re\langle\cdot\rangle` | REVIEW47 lines 51 to 56 | routine | |
| fm-reflection, Reading (g) | "half-plane at distance `j` containing `y`"; the cited step of `ft-positivity` is for `\mathbb Z^2`, extension to an open induced patch is the referee's | REVIEW47 line 51 | Reading (sentence added by this audit) | no |
| fm-leaf, <1>2 | `\mathcal P=\mathsf D` gives mass one for `n=l+1`; product of fractions is `\mathcal P/\mathsf D` with `\deg\mathcal P<=2l-1` | REPORT47 line 105 ("mass one for `n=l+1`, products within multiplicities"), REVIEW47 line 62 | routine | |
| fm-leaf, <1>3 | `2(t^2/2)^k/k!<=2(t^2e/(2k))^k<=2^{1-k}` for `t<=\sqrt{k/e}`; sufficient `k` from two halves of `\epsilon` | REVIEW47 line 64 (the bound (1)) | routine; recomputed | |
| fm-leaf, <2>2 to <2>4 | `\|\rho(x-ic')\|=Me^{-x^2/2+c'^2/2}`, `c'<=3c/2`; edge norm `(2/c)e^{9t/8}`; alias factor `e^{-\pi t|j|}`; sum `4e^{9t/8}/[c(e^{\pi t}-1)]`; `2\lceil3t\rceil+1<=6\lceil t\rceil+1` | REPORT47 line 113, REVIEW47 line 70 | routine; recomputed | |
| fm-leaf, Reading (d) | the weights `\varpi_j=c^{-1}\rho(j/c-ic)` and the node set (the line `\Im v=-c`, spacing `1/c`, `|j|<=\lceil3t\rceil`) | REPORT47 line 113 ("At spacing `h_v=1/c` ... keep `|j|<=\lceil3t\rceil`"): the weights are not printed | Reading | no: it fixes the rule that the report's trapezoid sum denotes (weight = mesh times density, the only choice for which the printed trapezoid-error argument holds); the bound is the report's |
| fm-leaf, Setting | "(the constant `c_0` is integrated exactly by any probability rule)" | REVIEW47 line 60 ("with the constant integrated exactly") | gloss; true for probability rules; the complex contour weights do not integrate constants exactly, which the node does not claim | no |
| fm-return, <2>1 | completing the square `2\mathcal P-(s+x)\mathcal P^2=1/(s+x)-(s+x)(\mathcal P-1/(s+x))^2` | REPORT47 line 144, REVIEW47 line 77 | routine | |
| fm-return, <2>2 | the moments needed: `\mu_0..\mu_{2n-1}` (lower), `\mu_{1..2l}` (upper) | follows from `n=\lfloor(d_m+1)/2\rfloor, l=\lfloor d_m/2\rfloor` | routine; checked | |
| fm-return, <1>5 | masses `\sqrt m(2\pm2/\sqrt m)/4`; `\langle\Omega_o,\mathsf d_B\rangle=1` | REVIEW47 line 89 (masses) | routine | |
| fm-return, <1>6 | `\int w_\alpha(\mathsf p-1_{[0,a]})=\int(w_\alpha-w_\alpha(a))(\mathsf p-1_{[0,a]})+w_\alpha(a)(\int\mathsf p-a)`, sign of each part | REVIEW47 line 91 ("`\alpha a^{\alpha-1}\int(h-1_{[0,a]})<=0`") | routine; the node's rearrangement and the referee's are equivalent (checked) | |
| fm-return, (f) table | the 17 rows `s_i,\mathsf U_i`, `s_8=925817/200000` | the table of `tn-endpoints` (a); the referee's `clock_envelope.py` reads the same 14 + 3 rows | copied from a dependency; compared | |
| fm-return, Check | `(162121/10^6)^{10}<a^3` | REVIEW47 line 91 gives only the `0.162122` side; `independent_bounds.py` asserts both | checked | |
| fm-positivity, <1>1 | the pair representation of `1-P_{10}`; `K_{32}` | REPORT47 line 173, REVIEW47 line 105 | printed | |
| fm-positivity, <1>2 | `\psi(t)=\sum(-it)^pH^po/p!` and `i^{q-p}=(-1)^{n/2-p}`; four half-planes at distance 11, `n=22` gives only `p=11` and `c_{22}=4/(11!)^2` | REVIEW47 line 95 (weights, factor 4, `c_{22}`, `c_{24}/c_{22}`) | routine; `c_{22}` recomputed | |
| fm-positivity, <1>3 | expansions of `f` and `f_{\rm A}`, remainder `O(y^{16-11})` | REPORT47 line 173, REVIEW47 line 105 | printed | |
| fm-positivity, <1>4 | forward-difference identity `\sum(-1)^{i-k}\binom ik e^{-khx}=(e^{-hx}-1)^i`; expansion of `(x^2-\frac{19}{20}x+\frac6{29})^2` | REVIEW47 line 97 (the difference argument in words); the expansion not printed | routine; recomputed | |
| fm-ladder, <1>1 | `\Lambda_j(s_k)=\delta_{jk}`; `\|\mathsf B(s)\|=\prod\tanh(|\log(s/s_j)|/2)` | REVIEW47 lines 109 to 113 | printed / routine | |
| fm-ladder, <1>2 | harmonic-sum arithmetic: `2\cdot\frac1{2m}\cdot\frac m{d_*}\sum_{r=1}^{m-1}1/r`, ranges `|u-j|>=j-1` (`j>=2`), `>=|j|` (`j<=-1`) | REVIEW47 line 115 ("bound the two sides by a harmonic sum", result `H_{m-1}/d_*`) | routine; recomputed | |
| fm-ladder, <1>3 | `[y^n]\frac{1+y}{1+\kappa y}=(-\kappa)^{n-1}(1-\kappa)`, so `<=2`; `p_*` has norm `<=3V`, error `a_m=2V2^{-m}`; `|p-p_*|<=6V` | REVIEW47 line 121 (coefficient bounds printed) | routine; recomputed | |
| fm-ladder, <1>4 | `\|g\|<=2\cdot2(a_m+\delta)` in the interior case; the splitting `\epsilon/2+\frac3{16}\epsilon+\frac5{16}\epsilon` (and the case `32V<\epsilon`, `m=1`: `<\epsilon/3`) | REVIEW47 line 121 ("For `\delta<=\epsilon/8` and integer `m>=...`, the bound is at most `\epsilon`") | routine; recomputed in both cases | |
| fm-ladder, Reading (i), (ii) | (i) "target interval" `=[\lambda_{\min}^2,\lambda_{\max}^2]` in `s`; (ii) the count `3+\lceil m(2+2\log(\lambda_{\max}/\lambda_{\min}))\rceil` is the grid of spacing `1/m` over the `\log s`-range `2\log(\lambda_{\max}/\lambda_{\min})` plus one log unit each end | REPORT47 lines 191, 193 (the counts printed); REVIEW47 lines 119, 121 | Readings. (ii): I read the text of the Reading: it explains the printed count and is consistent with it (`m\cdot(2\log(\cdot)+2)` nodes plus the constant 3 for rounding and the two end nodes) | no. (i) is the only reading under which the printed count in (b), `2\log(\lambda_{\max}/\lambda_{\min})+2\log3`, is the log-length of the target interval extended by `\log3` each side |
| fm-ladder, <2>2 / <2>3 | "reflection interchanges", "common atom and autocorrelations cancel"; `\|\mathcal R_o\|` lower bound `(n-1)!` | REVIEW47 lines 125, 127 | printed | |
| fm-kernel, Setting (Reading) | `K_{\rm eff}` defined as "the kernel of the eliminated equation in the Gaussian dilation, whose transform is (1)"; sign `B_v'=-K_v*B_v` | REPORT47 line 221, REVIEW47 lines 156 | Reading (the report's "projection formula in the Gaussian dilation onto diagonal sites times their vacuum") | no: the statement uses only (1) and the bounds |
| fm-kernel, <1>1 | `\|Cd\|^2=2J^2\sum_{bonds}|d_x-d_y|^2<=4J^2\sum\deg\cdot|d_x|^2<=16J^2` | REVIEW47 line 156 | printed | |
| fm-kernel, <2>3 | `\|D-I\|<=` max row/col sum `<=2(4/45)^2` and `DD^T>=(1-\|D-I\|)^2` | REVIEW47 line 164 ("both absolute row and column sums ... at most `2(4/45)^2`", "Consequently `\Pi_v=DD^T>=[1-2(4/45)^2]^2I`") | routine (Schur test for the norm, smallest singular value) | |
| fm-kernel, <1>7 | `\|\tilde B\|<=e^{t\delta}`, then `\|\tilde B-\bar B\|<=e^{t\delta}-1` | REVIEW47 line 171 | routine | |
| fm-kernel, remark Reading | "`(2DJ)^2=64J^2` in the cited node, weaker than `16J^2`" | REVIEW47 line 158 vs `nodes/x-pl-ko.tex` (f) | checked: true | no |
| fm-numerics | Observable sentence (Ward identity) | REPORT47 line 241 | decision (6) | |
| fm-open, Readings (i)-(iii) | "the five devices" read as F1 to F5; the grouping of F1 to F5 under the nodes of the prefix in (a); the ellipsis in quotation 3 | REPORT47 lines 295 to 299, 303 to 305; NODEMAP row | Readings, stated as the transcriber's | no (open node, nothing is claimed) |
| fm-open (c), "(equivalently, deterministic sup bounds for `a` ... or a certified `r_{\rm transport}`)" | none: not in a source | REPORT47 line 303 ("For a certificate, replace held-out errors by deterministic sup bounds in (2)") | unsupported equivalence | **A**, corrected: replaced by the report's wording |

## Node by node

### fm-tree: corrected (A)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (g), formula for `\mathcal A_R` | REVIEW47 line 23: `(b/\pi)\int_{\mathbb R}\mathbb E\|1_{B_R^c}G(E+ib)o\|^2dE` | the disorder average was dropped; the quantity is a random variable as written, and step 8 compares it with an averaged right side | A | corrected: `\E` inserted and glossed |
| statement (a) to (f), steps 1 to 7 | REPORT47 lines 31 to 55; REVIEW47 lines 17 to 32, 191 | none (constants `(1+\|V\|/b)^2`, `(1+J/b)^2`, `r+2a+(1+a)\sum e_i`, Wasserstein charge, `(b^{-3}+2\|C\|^2b^{-5})`, at most `m` atoms, `n^2` candidates) | | none |
| head | REVIEW47 line 23, 191 | `a-slab` is a dependency: used in step 8 (the clock conversion), and REVIEW47 says "The conversion to the physical clock uses a-slab (a)" | | none |
| remark Scope | REVIEW47 lines 17, 32 | comparisons `tn-cut`, `mm-spatial` are `\texttt` | | none |
| review record | REVIEW47 lines 7, 15 to 32, 191 | quotations and line numbers right | | none |

### fm-reflection: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (f), last sentence | REPORT47 line 87, REVIEW47 line 49 ("Repeated tree levels still need a separate pullback or transport estimate") | `\nref{fm-tree}` inside the statement: a dependency not in the head, and the sources do not name `fm-tree` | C | corrected: `\texttt{fm-tree}` (a comparison); same in the remark Scope |
| proof step <2>1 | REPORT47 line 75 (`y=\|R_bW_ia\|`) | the letter `y` also names a site in (g) | C | corrected: `\mathsf n` (rename table) |
| (g), proof <1>7 | reserved `\Pi` | | C | corrected: `\mathcal Q` |
| remark Reading | REVIEW47 line 51 | the cited step of `ft-positivity` is for `\mathbb Z^2`, the patch case is the referee's | C | sentence added |
| statements (a) to (g) | REPORT47 lines 61 to 93, 296 to 297; REVIEW47 lines 36 to 56, 192 | none: loss identity, `D`, `q_0`, tail, moment constants, `q`, `1/\sqrt2+J/b`, `e_k`, `e_k(2/b+e_k)`, `bL_E/\pi`, counts `\binom{D_p+i-1}i\binom{D_p+j-1}j`, `\binom{2D_p+K}K`, `\binom{D_p+d_a}{d_a}^2`, `2\epsilon+\epsilon^2`, orders 65, 168, 575, logs 70.3, 125.4, 228.3 (recomputed), bound `2\sigma\min` | | none |
| review record | REVIEW47 lines 8, 34 to 56, 192 | right (the Gaps paragraph says the node cites ft-positivity as dependency and ft-costs as comparison: true) | | none |

### fm-leaf: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| `\units` | REPORT47 line 113 (`t>=1`) | `t` is reserved for time | C | corrected: "(d) `t>=1` a dimensionless contour parameter, not a time" |
| statements (a) to (d), steps 1 to 5 | REPORT47 lines 99 to 113; REVIEW47 lines 60 to 70, 193 | none; the repair of REVIEW47 item 3 is in (c) and (d) and the remark Repair | | none |
| review record | REVIEW47 lines 9, 58 to 70, 193 | right | | none |

### fm-return: corrected (B, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| statement (f), heading | REVIEW47 line 93 versus REPORT47 line 164 | the statement did not say that `0.142633454` is the referee's (only the remark Repair did) | B | corrected: heading of (f) says so; inputs are cited in (f) |
| remark Check | REVIEW47 line 91 and `independent_bounds.py` | `(162121/10^6)^{10}<a^3` called the transcriber's check; the referee's script asserts it | C | corrected |
| statements (a) to (f), steps 1 to 8; table (c) (24 pairs); table (f) (17 rows) | REPORT47 lines 117 to 164; REVIEW47 lines 75 to 93, 194 | none (all numbers compared, tokens) | | none |
| review record | REVIEW47 lines 10, 73 to 93, 194 | right; says what was and what was not recomputed independently | | none |

### fm-positivity: corrected (C; bears on the status)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head `\provenance` (checks) | REVIEW47 lines 95, 184; `escape30.py` | said "reproduced exactly by the referee's independent degree-30 program" | C | corrected: replay of the author's `escape30.py` (asserted equal to `taylor38.out`); the referee's own program checks `c_22`, `c_24/c_22` and computes the three numbers |
| proof step <1>2, last sentence | same | "reproduced ... by two independent programs" | C | corrected |
| remark Check | same | "per REVIEW47, by an independent replay" | C | corrected (what was and was not recomputed) |
| display tag (2) | | only one numbered display | C | `\tag{1}`; `rename/fm.md` line 84 |
| `\Pi` in step <1>2 | dictionary reserved | | C | `\mathcal Q` |
| statements, Setting (five rationals), (a) to (c), `K_{32}`, remainder | REVIEW47 lines 95 to 105, 195; `escape30.log` | none (digits compared with the log and with `independent_bounds.log`) | | none |
| review record | REVIEW47 lines 10, 95 to 105, 195 | right | | none |

### fm-ladder: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (b) and steps <1>3, <1>4: slack `\xi` | dictionary | reserved letter | C | `\varsigma` |
| `\units` | REPORT47 line 203 (`[1/T,\sigma]`) | said `\sigma` is not used | C | corrected |
| statements (a) to (d), steps 1 to 6; the paragraph "outside the Gaussian lattice model" | REPORT47 lines 179 to 211; REVIEW47 lines 109 to 127, 196 | none | | none |
| review record | REVIEW47 lines 11, 107 to 127, 196 | right | | none |

### fm-kernel: corrected (C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| proof step <1>5 | dictionary | `\tau` reserved | C | `\mathsf u` |
| statements (a) to (e), "Not proved"; steps 1 to 7; `c`, `p_*` | REPORT47 lines 217 to 223, 299; REVIEW47 lines 156 to 171, 197 | none | | none |
| review record | REVIEW47 lines 14, 154 to 171, 197 | right | | none |

### fm-numerics: corrected (B, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| head and Observable sentence | REPORT47 line 241 | `\nref{a-slab}` for a comparison | C | `\texttt{a-slab}`, head `dictionary`; `dagrows/fm.md` `—` |
| statement (ii) | REPORT47 line 10 | the report's headline roundings `0.0166 ...` absent | B | inserted |
| all tables, counts, budgets, SEs, ratios, floating-point checks | REPORT47 lines 227 to 259, 291, 295; REVIEW47 lines 138 to 152, 199 | none (see point 3) | | none |
| review record | REVIEW47 lines 12, 130 to 152, 199 | right (numbers, scripts; records the 2.85 / 2.842 difference) | | none |

### fm-open: corrected (A, C)

| location in node | source | what differed | severity | action |
|---|---|---|---|---|
| (c), "(equivalently, deterministic sup bounds ...)" | REPORT47 line 303 | an equivalence asserted that neither source states | A | replaced by the report's wording |
| (b), "dimension `10^{70}` to `10^{228}`" | REPORT47 line 297 (70.3, 125.4, 228.3) | loose rounding | C | "about `10^{70.3}` to `10^{228.3}`"; `dagrows/fm.md`; `reviews/fm-open.md` (Gaps) |
| (d) quotations, odds | REPORT47 lines 303 to 305 | none: verbatim, labelled the author's | | none |
| review record | REVIEW47 lines 152, 187, 192 | right | | none |

## Unresolved

1. **Status of `fm-positivity`** (see point 5): the five coefficients, apart from the closed forms of `c_22` and `c_24/c_22`, rest on the
   author's script replayed by the referee, not on an independently written program. Left to the owner; recommendation: keep
   `checked` with the corrected head, or lower to `accepted` if `checked` is read as requiring independent code for every constant.
2. **Status of `fm-return`**: the independent program covers the last row of the table (`d_m=14`), the 14 moments and the three clock
   bounds; the earlier rows and the polarized enclosures are replays of the author's scripts. Left; recommendation: keep `checked`
   (the three quoted intervals and `0.142633454` are the independently reproduced ones).
3. **`NODEMAP.md`** (not mine): row `fm-open` says "10^70 to 10^228" (recommend 10^70.3 to 10^228.3); row `fm-numerics` depends
   on nothing (no dependency column; `dag.md` regenerated from `dagrows`). The NODEMAP row of `fm-tree`, `fm-reflection`,
   `fm-leaf` lists the repairs correctly.
4. **Letters in the dictionary's reserved list used with another meaning, left**: `c_d` (index `d=22,...,30`) in `fm-positivity`;
   `\mathsf R` as remainder in `fm-positivity` (different type); `\kappa` (a number in [-1,1]) in `fm-ladder`; `T` in the horizon
   of `fm-kernel` (e) is a time, as reserved. The dictionary's "Known departures" list does not mention `fm`.
5. **REVIEW47's own slip**: line 150 prints `2.85e-14` where the referee's log has `2.842e-14`; both kept where printed (node and
   record say so).
6. **`fm-leaf` Reading (d)**: the weights `c^{-1}\rho(j/c-ic)` are not printed in either source; they are the only weights for which the
   printed trapezoid argument applies. Left as a Reading.
7. **`fm-reflection` (g)** cites `ft-positivity` (a), step <1>1, which is written for `\mathbb Z^2`; the extension to open induced
   patches is REVIEW47 line 51 (and `mm-reached` proves a similar statement for patches). Marked in the Reading remark; not changed.
8. The `numerics`/`open` statuses and the absence of a proof environment in `fm-numerics` and `fm-open` were checked. `tools/dag.py check`
   prints "f-target: open but has a proof environment", which is another prefix.

## Counts

Displays and constants compared: about 45 displays and formula blocks (tree 3 numbered plus 6 lettered formulas, reflection 4 plus
8, leaf 3, return 5 plus the table of 24 pairs and the table of 17 rows, positivity 2 plus 5 rationals plus 3 obstruction numbers, ladder 4,
kernel 1 plus 3, numerics 2 tables of 27 and 9 numbers plus 6 checks, open 3 quotations), 257 distinct numbers of three or more digits
in the node files (token script, both directions) and by eye every constant of the seven statements. Corrections by severity:
A 2 (`fm-tree` (g): missing expectation; `fm-open` (c): unsupported equivalence); B 3 (`fm-return` (f) scope sentence; `fm-numerics`
headline roundings; `rename/fm.md` additions counted as C); C 14 (`fm-reflection` 4: `\nref{fm-tree}` twice counted as one, `y`, `\Pi`,
Reading sentence; `fm-leaf` 1: units; `fm-return` 1: Check; `fm-positivity` 4: head, step <1>2, Check, tag (and `\Pi`);
`fm-ladder` 2: `\varsigma`, units; `fm-kernel` 1: `\mathsf u`; `fm-numerics` 1: `a-slab`; `fm-open` 1: dimensions; `dagrows/fm.md` 2
rows (`fm-numerics`, `fm-open`); `reviews/fm-open.md` 1; `rename/fm.md` 5 rows). After the corrections `nodes/test.sh fm` prints
COMPILED (43 pages), no overfull box wider than 5 pt, no missing character (the "1" under "undefined references" is the count of a
font-shape warning of the class file); `tools/dag.py assemble` and `check` pass (433 nodes, 0 errors).

## Owner's decisions (2026-12-05)

1. **fm-positivity, status.** `checked` stands. The definition asks that an identity or a constant of the node
   was reproduced by exact computation: the referee's own program computes the negative square and the two
   variances in exact fractions from the coefficients, and the coefficients c_22 to c_38 are those of
   `fc-taylor`, which REVIEW38 reproduced (all nine by replay, the first five by an independent program). The
   node and its review record now say that c_26, c_28, c_30 were replayed with the author's code in REVIEW47.
2. **fm-return, status.** `checked` stands (the last row of the table, the moments and the three clock bounds
   were recomputed by the referee's own program; the review record says which rows were replays).
3. **NODEMAP.** The row of fm-open now reads "about 10^70.3 to 10^228.3".
4. **REVIEW47's slip** (2.85e-14 against 2.842e-14) is recorded and changes nothing.
5. **Letters.** Not changed; the dictionary's "Known departures" now lists c_d, the remainder R and the local κ.
6. **fm-leaf Reading (d).** The weights are those of the trapezoid rule on the shifted line, which REPORT47
   §5 ⟨1⟩4 describes in words (spacing 1/c on the line lowered by ic, |j| ≤ ⌈3t⌉); the Reading remark says so
   and adds no hypothesis. It stays a marked reading.
7. **fm-reflection (g).** The extension to open induced patches is the referee's (REVIEW47 line 51); the
   Reading remark says so.

The audit's table of supplied passages has no entry of new mathematics. No supplemental referee pass is
commissioned for this prefix.
