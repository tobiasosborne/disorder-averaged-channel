# REVIEW59. Referee report on REPORT59, "Which way along the wall?"

| | |
|---|---|
| Report refereed | `theory/large_t/REPORT59.md` (1097 lines) with its programs in `theory/large_t/scratch59/` |
| Round | 1 of at most 2 |
| Author model | gpt-6.3-astra |
| Referee model | Claude Fable 5.2 |
| Scratch directory | `theory/large_t/review59_scratch/` (nothing else was written except this file and the uv cache `.uv-cache/` at the root, which the task prescribes; `scratch59/` was copied, and the copy is still identical to the original) |
| Date | 12 December 2026 |
| State of this file | AUDIT COMPLETE |

Notation is that of the report: $K=H/J=K_0+\lambda V$, $K_0=-A_\phi$, $\lambda=\sigma/J$, $u=Jt$, wall space $Y\ge0$,
$\gamma=-(1+\sqrt3)/2$, $I=(\gamma-\epsilon,\gamma+\epsilon)$, $M=1/\sqrt{2\pi}$. Step references such as 4A⟨1⟩3 are to the report.

## 1. Executive finding

1. **One statement of the report is false.** Summary item 5 and 2A⟨1⟩3 assert that inputs confined to one row
   (in particular the boundary row) give only field-even drift, and that field-odd displacement needs two rows.
   The pure state $(\delta_{(0,0)}+\delta_{(1,0)})/\sqrt2$ on the wall row at $\alpha=1/3$ has clean displacement
   $\sqrt3\,(u^3/6-7u^5/60+u^7/18-\dots)$, exactly reversed at $\alpha=-1/3$, and averaged displacement at least
   $.0237$ at $u=1/2$ for every $0\le\lambda\le1/5$. The report's own sign table (row $p=-$, $q=+$) contradicts the
   sentence. The correct single-row statement is written out and proved in §4, repair R1. Nothing else in the report
   uses the false sentence.
2. **Every other statement marked PROVED was checked step by step and no error was found.** This covers the chain
   3A → 3B → 4A, 4B → 5A → 6A, 6B → 7A, 7B (bulk pure point on $I$, wall purely absolutely continuous of
   multiplicity one, one-way crossing, zero ballistic speed), the packets of §8, the functional of §9, the benchmark
   theorem 10A, confinement 11A, the comparison 12A, small flux 13A, the channel limit 14A and the two conditional
   implications 7C and 15A. Sections 4 to 7 were read twice. All constants and thresholds quoted in §7 below were
   recomputed.
3. **One refutation needs an exact statement, which is supplied.** 9B refutes a proposal that the report states only
   loosely; R2 gives the theorem with its hypotheses. For 12A the order of limits and the modes of convergence are
   correct but are stated only inside the proof; R3 assembles the statement for the record and corrects nothing.
   Attributions to add are in §6. None of this changes a constant.
4. **The verifier reruns exactly.** `bash run.sh` in a copy of `scratch59` exits 0 in 53 s and its output is
   byte-identical to `scratch59/checks.txt`.
5. **Independent checks agree** (§5): an exact integer computation of 10A written from the definitions; an exact
   counterexample for item 1, with the exact comparison between the wall and the plane; 40-digit evaluation of the constants of 11A; floating-point probes of the scalar
   inequalities of 3A and 11A, of the sign of the edge velocity and of the Chern marker, and of the small-flux branch.
6. **Inputs.** The proofs use exactly three things from outside the report: node `z-walk`, inequality (1)
   (`checked`), in 11A; Pearson's theorem in the form of Simon's Theorem 13.4, in 6A and 7C; the Elgart–Graf–Schenker
   theorem (Theorem 1 with Remark 1(iii)), in 12A only. The published statements of the last two were read in the
   arXiv sources and agree with what the report uses, including the sign convention of the time limits and the
   numbering (1.1) to (1.15). No step uses the Becker–Yang preprint arXiv:2609.25000v1, REPORT57, REPORT58 or REPORT60.
7. **Limits of this audit.** (a) The integer certificates of 3A and 11A were audited by reading every line of the
   programs against the inequalities the text needs and by rerunning them; I did not write a second rigorous
   implementation of either. My own probes of those two inequalities are floating point: the largest coefficient
   found for (3.3) is 2.158 against the certified 2.49, and the smallest quotient loss/need found for (11.2) is
   1.000631 against the required 1. (b) The proofs of the two literature theorems were not rederived; they are
   inputs. (c) 14A is a general statement (every flux, every $\lambda>0$) with a proof of an unusual kind; I checked
   each of its five steps and found no gap, and I record in §3 exactly which points carry the weight.
8. **A second round is not needed.** The one false statement is replaced by a proved one (R1), and R2 to R5 are
   wording and attribution.

## 2. Verdict table

One row per item of the report's summary, split where parts differ.

| Item | Statement (where) | Verdict |
|---|---|---|
| — | Limiting and propagation rules (1A) | CORRECT |
| 1a | Fractional-moment bound (3.1) on $\overline I$ for the six rows of 3A, also conditional on $\lvert v_x\rvert<b'$ (3A) | CORRECT |
| 1b | Bulk pure point on $I$; eigenfunction correlator bound (3.6) (3B) | CORRECT |
| 1c | Corrected current $J_a(f)$ trace class, trace deterministic and equal to the clean one; $\operatorname{Tr}J_a(f)=\frac1{2\pi}\int f^2$; (4.6) (4A, 4B) | CORRECT |
| 1d | Wall spectrum on $I$ purely absolutely continuous; diagonal of the current positive of trace $f^2/2\pi$ (5A) | CORRECT |
| 1e | One-way propagation (6.1) and multiplicity exactly one (6A) | CORRECT (Pearson's theorem as input) |
| 1f | Passage of cuts $m$ with $m(u)\log(2+u)/u\to0$: time mean almost surely (6.10); channel, window and instantaneous (6.11), 7A | CORRECT |
| 1g | Zero ballistic velocity (7.2) on the conducting interval (7B) | CORRECT |
| 1h | Reversal of direction with the gap or the field | CORRECT |
| 2a | Direction criterion (8.3); 30-row packet $.998,.872,.616,.501$ (8B) | CORRECT |
| 2b | Two-row packet (8.5): liminf $\ge.528$ for $0<\lambda\le.03$; $d\ge.58u-37$ for $0\le u\le.3/\lambda$ (8D) | CORRECT |
| 2c | Clipped detector: $2p'-1$, $2(1-p')$; $.056$; $4\cdot10^{-7}$ (8E) | CORRECT |
| 3a | Every nonzero positive wall input loses plateau trace; (8.1), (8.2); measure inequality (8.4); $e^{-250}$, $e^{-720}$, $e^{-12000}$ (8A, 8C) | CORRECT |
| 3b | Instantaneous channel converges against compact tests to the averaged pinching on atoms, every flux and $\lambda>0$; trace-norm convergence exactly when no mass is lost (14A) | CORRECT |
| 3c | Positive defect precludes weak trace-class convergence (1A⟨1⟩2) | CORRECT |
| 4a | Functional of coherent blocks equal to $\pm1$, (9.1) to (9.4); error bound (9.5) (9A) | CORRECT |
| 4b | Equality with the bulk Chern marker and with $-2\pi$ times the EGS conductances, sign included (12A⟨1⟩1–2) | CORRECT (EGS as input) |
| 4c | Ordered time average (12.1): limits, shared-disorder formula, convergence of iterated means (12A⟨1⟩3–5) | CORRECT (statement for the record assembled in R3; no correction) |
| 5a | No site launch and no mixture of site launches drifts on the wall (2A⟨1⟩2) | CORRECT |
| 5b | "Inputs confined to the boundary row give only field-even drift"; "field-odd displacement requires distinct rows" (summary, 2A⟨1⟩3) | **FALSE** (counterexample; replaced by R1) |
| 5c | Symmetry rules, the sign table, the all-input zero test (2A⟨1⟩1, table of ⟨1⟩3, ⟨1⟩4) | CORRECT |
| 5d | Scalar temporal windows cannot select absolute sample energy; uncorrected finite-patch current vanishes (9B) | CORRECT AFTER REPAIR (exact statement, R2) |
| 5e | Benchmark theorem (10.1) on $53\times53$ and on the wall, odd under field reversal (10A) | CORRECT (reproduced independently in exact arithmetic) |
| 6a | Confinement and displacement below $10^{44}$ for $\lambda\ge11.249903$, every flux and geometry (11A) | CORRECT (uses `z-walk`) |
| 6b | Small flux: gap, edge branch, displacement between $.78$ and $3.22$ times $\sqrt\theta\,u$ (13A) | CORRECT |
| 7a | All-time inequality $10^{-6}u-10^3$ for a two-row packet at the benchmark; a benchmark majority | OPEN (as the report says) |
| 7b | Implication 7C: localized intervals exclude ballistic rates | CORRECT as an implication; the covering premise is unproved |
| 7c | Implication 15A from (15.1) | CORRECT as an implication; (15.1) is unproved |
| 8 | Reproduction with `run.sh` | CONFIRMED (byte-identical) |

## 3. Detailed audit

### §1 (1A)

⟨1⟩1 self-adjointness on the multiplication domain and strong resolvent convergence of open exhaustions: correct
(bounded perturbation of a real diagonal; core of finite vectors). ⟨1⟩2 window limits and the formula for
$\Phi_\infty$: correct; the diagonal mass of a product of two complex measures is the sum over common atoms.
⟨1⟩3 spectral averaging $\mathbb E_{v_y}\mu_y(B)\le M\lvert B\rvert/\lambda$ and spectrum equal to $\mathbb R$: correct
(residual $1/n+8/n$ checked). ⟨1⟩4 ${\cal R}_b(u)=\sum_{m\ge b}(4\lvert u\rvert)^m/m!\le e^{4e\lvert u\rvert-b}$: correct
(multiply the terms by $e^{m-b}$); $\lVert W\rVert\le2$; the displacement identity with clipping: correct.

### §2 (2A)

The three operator identities and the displacement rules are correct. With $D_\phi(u)=\mathbb E[U^*XU]-X$ they read
$SD_\phi(u)S=D_\phi(-u)$, $BD_\phi(u)B=-D_{-\phi}(u)$, $CD_\phi(u)C=D_{-\phi}(-u)$. The one constraint at fixed flux and
time is $d_\phi(u;\varrho)=-d_\phi(u;BS\bar\varrho SB)$, and the table follows from it: a component with signs
$(p,q,r)$ contributes only if $pqr=-1$, has time sign $p$ and field sign $-r$. All four rows are right.
⟨1⟩2 (site launches and their mixtures have zero drift on the half-plane) is correct. ⟨1⟩4 is correct: the majorant
$8\lvert u\rvert e^{8\lvert u\rvert+\lambda^2\lvert u\rvert^2}$ gives an entire function and the identity theorem
applies.

The last three sentences of ⟨1⟩3 are wrong where they say that real symmetric horizontal coherences in one row
cannot contribute and that field-odd displacement requires distinct rows. The reflection $B$ relates flux $\phi$ to
flux $-\phi$; it gives no constraint at fixed flux. In the table, a real coherence at odd separation in one row has
$p=-$, $q=+$ and is reflection-even after a horizontal translation, which is the third row: it contributes, and its
contribution is field-odd. See R1.

### §3 (3A, 3B)

3A⟨1⟩1: the fibre determinant gives $p(E)=E^3-6E$ and the bands $\lvert p\rvert\le4$; the factorization
$4-p(E)=(1+\sqrt3-E)\,((E-\gamma)^2-\Delta^2)$ was multiplied out
($(1+\sqrt3-E)(E+\sqrt3-1)(E+2)=4+6E-E^3$); (3.2) follows with $2+2\sqrt3<1/.182$. ⟨1⟩2 to ⟨1⟩6 were checked by hand:
the clipping inequality with its allowance bookkeeping, both cases of (3.3), the stochastic domination, the
Cauchy–Schwarz over the four three-step directions, the Combes–Thomas step with $2.733(e^k-1)$, the Hölder step with
$2s/(2-s)=1$, the absorption $S_n\le B_c+B_cb_*S_n$ with the a-priori finiteness at fixed height, and the case
$\lvert\eta\rvert\ge.04$. Rows 1, 5 and 6 of the table were recomputed by hand. The conditional version
($\lvert v_x\rvert<b'$ on a finite set) holds because every probabilistic step is a one-site estimate that survives
the conditioning with the stated constants.

Programs: `finer.py`, `branch.py`, `overflow.py`, `constants.py` use integers and `Fraction` only, round outward,
and test the inequalities of the text with the constants of the text (tail table (3.4), capped moment $\le3$,
branch factor $261367\cdot10^{-7}<.02614$, coefficients $2.4812, 2.3728, 2.2405<2.49$, contraction factors
$<.32,.35,.66,.88,.90,.96$). They import nothing from other directories. The section is self-contained; nothing is
taken from REPORT58.

3B: ⟨1⟩1 (boundary values of the column by the harmonic majorant of $\Re\sqrt{-i\zeta}$), ⟨1⟩2 (Simon–Wolff
dichotomy and spectral averaging), ⟨1⟩3 (simplicity of visible atoms through the cyclic subspace, which does not
depend on $v_y$) and ⟨1⟩4 (the anchor argument for (3.6), with $C_0=1+2M\lambda^{-1/3}\lvert I\rvert B_0/p'$) are
correct. $e^{-t^2/2}(1+t^2)^{s/2}\le1$ holds for $s\le1$.

### §4 (4A, 4B)

4A⟨1⟩1: $b_f$, $d_f$ and the splitting of the $Q$ row at distance $n/2$ are correct; $Qf(K)=0$ is used correctly.
⟨1⟩2: $\lVert L_\chi\delta_x\rVert\le2(\sum_{z:\chi(z)\ne\chi(x)}Z(z,x))^{1/2}$ was rederived (subtract $\chi(x)$,
use $\lvert P_{zx}\rvert^2\le Z(z,x)$ and orthogonality of the $P_E$); $[K,\mathfrak A(\chi)]=Q[K,\chi]Q$ and (4.3)
were rederived from $K_+j^*=j^*K+B'^*$; the terms $B'^*\chi j$ and $j^*\chi B'$ vanish because $\chi$ is diagonal.
The two trace-norm bounds are correct. ⟨1⟩3: correct; ergodicity under the horizontal magnetic shift makes the
trace constant. ⟨1⟩4: correct. The points that carry weight are (i) the uniformity of 3A, 3B under the conditioning
at fixed $b'$, and (ii) $\lambda b'<\Delta-\epsilon$ in every row, which I checked row by row (the smallest margin
is $.134$ against $.015$ in row 1). A constant trace is unchanged by conditioning on an event of positive
probability, which gives (4.1).

4B: the wall condition $(d_0-E)(d_1-E)=1$, the formulas for $b$, $c$, $a'$, and $v(E)=\sin\theta\,(1-3c/\sqrt{4-3c^2})\in(1,2]$
were recomputed; $\lVert h_E\rVert\le\sqrt2$, $\lVert h_E'\rVert\le35$ and $2\sqrt2\cdot35<100$ give (4.6). The
diagonal pairing equals one because the bond sum is the Hellmann–Feynman derivative. Floating-point confirmation:
the wall states in $(\gamma-.5,\gamma+.5)$ have $dE/dk'\in[1.187,1.659]$ at $\alpha=1/3$ and the opposite sign at
$\alpha=-1/3$ (`ref12_float.py`).

### §5 (5A)

⟨1⟩1: for bounded $A'$ on the energy space of $I$ with $J'=i[K_+,A']$ trace class, $\operatorname{Tr}\mathsf P_N(K_+)J'=0$
on Lebesgue null sets. The proof (cover by intervals of total length $<n^{-2}$, rank at most $n$ per interval,
subtract an endpoint, cost $2n\lVert A'\rVert$ times the length) is correct. With
$g(K_+)J_a(f)g(K_+)=J_a(gf)$ and (4.5) the measure $B\mapsto\operatorname{Tr}\mathsf P_BJ_a(f)$ is
$\frac1{2\pi}\int_Bf^2$, which forces an absolutely continuous fibre almost everywhere. ⟨1⟩2: the sign argument is
correct: the integrated negative trace of the diagonal is deterministic, is at most the conditional mean of
$\operatorname{Tr}(J_a(f))_-$ on every event of positive probability, and (4.1), (4.6) with Lebesgue differentiation
give $\mathcal J\ge0$. ⟨1⟩3: standard boundary-value facts, correctly stated. ⟨1⟩4: correct; the rank-one formula
(5.1) and the injectivity of $q\mapsto qG_{yx}/(1+qG_{yy})$ give nonzero symbols at every site. ⟨1⟩5: correct; on
the set where the exterior parameter $\zeta$ has a finite boundary value with positive imaginary part the site
resolvent is bounded for every value of $v_y$, and the complement is invisible by spectral averaging. This is the
mechanism of Jakšić and Last (§6).

### §6 (6A, 6B)

⟨1⟩1 and ⟨2⟩1, ⟨2⟩2: the transverse bounds (6.2) to (6.4) are correct (the three-term splitting with $h_r$; the
Duhamel formula for the $P$ component). ⟨1⟩2: (6.5) is Plancherel with a density cap; (6.6) follows. ⟨1⟩3:
Pearson's theorem is applied with $A=B=K_+$ (unbounded, self-adjoint), $J=f_+\mathfrak A_+(\chi_a)f_+$ bounded, and
$AJ-JB=-iJ_a(f)$ trace class by 4A; the form-domain condition holds because $J$ maps into the range of $f_+$. This
is within the hypotheses of the published statement, which I read (Theorem 13.4: $A,B$ self-adjoint, $J$ bounded,
$AJ-JB$ trace class in the form sense; then $\operatorname{s-lim}_{t\to\mp\infty}e^{itA}Je^{-itB}P_{ac}(B)$
exists). No completeness is imported. The limits are projections because
$\lVert N\psi\rVert^2=\langle\psi,N\psi\rangle$ passes from the physical cut through the time mean. ⟨1⟩4:
$N_+-N_-=2\pi\mathcal J$ by Plancherel on a singular value decomposition: correct. ⟨1⟩5: the phase
$(1+qG_{yy}(E-i0))/(1+qG_{yy}(E+i0))$ on $w_y$ and the identity on its complement were rederived from (6.8); it
differs from one because $\Im G_{yy}(E+i0)>0$. (6.9) follows. ⟨2⟩3 and ⟨1⟩6: correct; the zero–one law is applied
to the section at almost every energy of a set invariant under horizontal shifts, and reflection followed by
conjugation preserves the law, exchanges the time ends and exchanges right with left. Hence $N_+=1$, $N_-=0$ and
the fibre has dimension one. ⟨1⟩7: correct; the distance from a row $x$ with $x_1\le a$ to $\{X>a+\lvert Y\rvert\}$
is at least $a-x_1+\lvert x_2\rvert$, the product is Hilbert–Schmidt, and a compact operator vanishes on an
absolutely continuous wave.

6B: the box $0<X\le m(L)$, $Y<n_L$ has $o(L)$ sites exactly when $m(L)\log(2+L)/L\to0$; correct.

### §7 (7A, 7B, 7C)

7A: ⟨1⟩1 (the negative part of the time-smoothed current has vanishing mean trace; Hahn–Banach argument in
multiplicity one), ⟨1⟩2 (7.1), ⟨1⟩3 (two wrong-side Hilbert–Schmidt bounds), ⟨1⟩4 (order of limits $L$, then
$m_0$, then $b'$, then $D'$): correct. The statement is after disorder averaging and gives no rate.

7B: the Hilbert space of covariant kernels and the mean ergodic theorem in it are used correctly. The moment bounds
$q$, $q_1$, $q_2$ and (7.3) were rederived (for (7.3): the linear part costs $\lvert z-x\rvert Z(z,x)$, the two
quadratic parts $2\sum_y\lvert y-x\rvert Z(z,y)Z(y,x)$, and $Z\le1$ turns first moments into eighth and sixteenth
moments). The conclusion uses three facts: the limit of $f_+\,(U_+^*XU_+-X)\,f_+/u$ is covariant and commutes with
$K_+$; by multiplicity one it is a deterministic function of energy; such a function has finite parallel norm only
if it vanishes, because every site $(0,y)$ has mean spectral mass bounded below uniformly in $y$ on every set of
positive measure, by (8.4). Each is proved. The removal of the left filter is correct
($\lVert[X,f_+]\rVert\le2\int\lvert r\widehat f(r)\rvert dr$).

7C: correct as an implication. ⟨1⟩1 kills the limit on the singular part by 5A⟨1⟩1; ⟨1⟩2, ⟨1⟩3 make it scalar on
the absolutely continuous part by resampling, also at infinite multiplicity; the scalar vanishes by the same
parallel-norm argument; ⟨1⟩4 treats wall eigenvectors. The premise (exponentially localized bulk intervals covering
almost every energy) is not proved at any coupling below the threshold of 11A.

### §8 (8A to 8E)

8A: (8.1) and (8.2) recomputed; with $b_*'=64/\epsilon$ the star vector has residual $\epsilon/8+8/b_*'=\epsilon/4$,
so $\lVert(1-\mathsf P_I)\delta_y\rVert<1/3$. 8B: $\mathbb E\lVert(K_+-\gamma')\psi_0\rVert^2=(r')^2+\lambda^2$ and
Chebyshev in the spectral measure give (8.3); the 30-row packet has residual below $.00007$ and the four numbers
$1-((.00007)^2+\lambda^2)/\epsilon^2$ at $(\lambda,\epsilon)=(.0001,.28),(.100,.28),(.130,.21),(.137,.194)$ are
$.99999,\,.8724,\,.6167,\,.5013$, above the stated $.998,.872,.616,.501$. 8C: the density formula, the two Jensen
steps and (8.4) are correct; the exponents were recomputed: $m=4$: $50(3+1.37^2)+1.5+4=249.3<250$; $m=7$ and
$m=55$ likewise below $720$ and $12000$; the converse bound $.012$ per site is $M\lvert I\rvert/\lambda$ with
$\lvert I\rvert=.006$. 8D: $(r')^2\le.09/1.09+4(\pi/34)^2<.117$ and $1-(.117+.0009)/.25>.528$; overlap $>.85$;
excluded mass $<.026$; $(8/.11)\sqrt{p'(1-p')}<37$; $3.28p'-2>.70$; $(4/3)\lambda^2u^3\le.12u$ for $u\le.3/\lambda$.
8E: $2p'-1=.056$ at $p'=.528$; $2(1-p')<4\cdot10^{-7}$ at $\lambda\le.0001$. All correct.

### §9 (9A, 9B)

9A⟨1⟩1: the factorization of two distant columns with error $8{\cal R}_n(u)$, the real reference diagonal and the
extraction of the Taylor coefficients of $\mathbb EU_+$ are correct; $\mathbb E(K_+^2)_{oo}-3=\lambda^2$ on the wall
row. ⟨1⟩2: (9.3) inverts the Gaussian moments by induction on the positions of the diagonals; (9.5) is correct
(rows above the cutoff contribute at most $2b_g(n)$ each, by 4A⟨1⟩1 and the vanishing of the clean bulk $g(K_0)$).
⟨2⟩1: the finite-difference error is at most $k^{k+1}b''e^{8+\lambda^2}/k!$ by Stirling numbers of the second kind;
the stated bound is larger by $2^k$ and holds. The functional is what the report says it is: the clean hopping is
reconstructed from short-time coherent blocks with a counterterm that uses the Gaussian law, and the clean edge
current is then computed. It is a functional of the channel only together with the knowledge that the model is
this one. (9.2) is 7A with (9.1).

9B: both sentences are true and elementary. The statement needs exact hypotheses; see R2.

### §10 (10A)

⟨1⟩1: I rederived $\lvert\operatorname{Tr}O(\Phi^\lambda_t-\Phi^0_t)\varrho\rvert\le2\lambda^2u^2$ (heat equation in
the variance, two integrations by parts, the double commutator sum of induced trace norm at most four) and
$\lvert d^\lambda-d^0\rvert\le(4/3)\lambda^2u^3$. ⟨1⟩2: `packet.py` was read; the Bernstein test and the remainder are
correct. Independent exact computation (`ref10_exact.py`, written from the definitions, numbers $p+q\sqrt{-3}$ with
integer $p,q$): $c_2=10329/19972$, $c_3=1629\sqrt3/4993$, $d(u)/u^2\ge1/3$ on $[0,2]$ and $\ge1/25$ on $[0,16/5]$
for $0\le\lambda\le1/5$ on $[-26,26]\times[0,52]$ and on the half-plane (two different exact boxes), and
$d(2)\ge1.3527455>27/20$. The packet is reflection symmetric, so the displacement is exactly odd in the field.

### §11 (11A)

⟨1⟩1: the complex allocation $\lvert\mathcal N\rvert^s\le\sum\lvert Y_j\rvert^s\Omega(\mathcal N/Y_j)$ holds because
the real parts of $Y_j/\mathcal N$ add to one; $\Omega\le\min(1,\lvert z\rvert^s,(\Re z)_+^{s/2})$. The two-site
Schur identities $\zeta_x=a+h^2\lvert k\rvert^2/u'$ and $\mathcal N_x/Y_j=k+\varsigma u'$ were rederived with the
Peierls phases. ⟨1⟩2: correct. ⟨1⟩3: $\mathfrak d\le f\le1$; the bound $W'$ is the worst case of
$2-(1-g_1)\Omega_A-(1-g_2)\Omega_B$ under $\Omega_A+\Omega_B\le2-\Xi$ and is monotone in the three lower bounds; the
four multiplier bounds of ⟨2⟩1 hold for complex $k,\varsigma$ (they involve only $\lvert k\rvert$ and
$\lvert\varsigma\rvert u'$); the Jensen step needs mass at least $\mathcal L$ and first moment at most
$(1-\Lambda)\mathfrak D$, and the first moment is automatic on $(0,U)$; $\int_0^1w'\,dx\le e^{-s}$. ⟨1⟩4:
`exact.py` and `cert.py` were read line by line: enclosures of $\pi$, of rational powers, of $e^{-x}$, of
$\Gamma(1/26)$ (the degree-256 Taylor polynomial of $e^{-x}$ is an upper bound, so the upper end needs no
remainder), the series and the asymptotic bound for $\mathfrak d$, the grid for $g$ with running minima, the
requirement $\mathcal L$, the weights, the saturation at $10^{15}$ (which can only lower the certified loss), the
greedy submeasure with its first-moment budget, and the three-parameter cover in $(\lvert k\rvert,\lvert a\rvert,\lvert\varsigma\rvert)$,
which is complete including $\lvert k\rvert\ge1$, $a=\infty$ and $\varsigma\in\{0,\infty\}$. The program proves
(11.2) at $h=h_0$ with $L=\Lambda$. ⟨1⟩5: the scalings to $h\ne h_0$ are correct and $\nu$ is increasing in $h$.
⟨1⟩6: path counting by `z-walk` (1) needs only the ambient lattice; the Hölder step, the spectral averaging and the
Chernoff bound $2e^{-(K'-4h)^2/2}$ are correct; $K'\nu^{d/2}\le4h+1$ gives $U_*$. ⟨1⟩7: correct.

Constants (40 digits, `ref11_float.py`): $c_s=10.4313047\ldots$; $\mathfrak p=.41954\ldots$;
$\mathcal L=.666420629$, below the program's outward bounds $.666423495$ and $.666432782$;
$\nu=.999999945851548<.999999945852$ at $\lambda=11.249903$ (at $11.2499$ it exceeds one, so the threshold is
sharp for this method to the digits given); $S_*<4.2957\cdot10^{33}$; $U_*<2.785\cdot10^{34}<10^{35}$; the
displacement bound is $<1.08\cdot10^{42}<10^{44}$. In the second cover the certified loss equals the required loss
in billionths ($666423495$); this is sufficient because one is rounded down and the other up.

### §12 (12A)

⟨1⟩1: hypotheses of EGS as published. (1.1) with $\mu=w/2$: $4(e^{w/2}-1)$, the diagonal enters with factor zero,
so the unbounded potential is admitted (the paper's own example is the Harper operator in this gauge with an
unbounded potential). (1.6) for the Dirichlet restriction: $e^{w/2}$. (1.2): the bound
$\mathbb E\lvert P'(x,y)\rvert\le(B_0+4)e^{-w\lvert x-y\rvert_1}$ was rederived ($\frac1{2\pi}\cdot\frac2sB_0<B_0$ for
heights below one, $8e^{.1}/\pi<4$ above; $w\le.002<.1$ in every row); the Borel envelope is bounded by the two
projections and $Z$, with mean at most $(2B_0+9+C_0)e^{-w\lvert x-y\rvert_1}$, and the weighted sum with
$(1+\lvert x\rvert)^{-4}$ is almost surely finite with the supremum inside. (1.3) is 3B⟨1⟩3. (1.8) holds for
$\rho'=-f^2/\int f^2$ with $f\in C_c^\infty(I)$.

⟨1⟩2: the identity $P[[P,C],[P,D]]P=[PCP,PDP]-P[C,D]P$ gives invariance under shifts of a switch; the sum over
translates gives $(x_1-y_1)y_2$ minus the exchanged product; two decreasing switches give two minus signs. Hence
the displayed marker equals $-2\pi\sigma_B$ with $\sigma_B$ as in EGS (1.4). ⟨2⟩1: the conditioning argument is the
one of 4A⟨1⟩4 and is correct; in the clean gap $\sigma_E=-i\operatorname{tr}\rho'(H_a)[H_a,\Lambda_1]=-\operatorname{Tr}J^0_{-1}(f)/\int f^2=-1/2\pi$.
The sign was confirmed numerically: the marker at the centre of an open $49\times49$ patch is $+1.00000$ for the
lower gap at $\alpha=1/3$, $-1.00000$ at $\alpha=-1/3$ and $-1.00000$ for the upper gap (`ref12_float.py`).

⟨1⟩3: (12.1) is $-2\pi$ times the expression in EGS (1.15) with $\rho'=-g/\int g$, $\Lambda_1=1-\chi_{-1}$ and
$\Lambda_2$ restricted to the half-plane equal to $C_a$; the order is $a\to\infty$, then $L\to\infty$. ⟨1⟩4: the
correction factor $e^{-\lambda^2\lVert l+l'\rVert^2/2}-e^{-\lambda^2(\lVert l\rVert^2+\lVert l'\rVert^2)/2}$ and the three
truncation bounds were checked. ⟨1⟩5: uniform integrability in $a$ at fixed $L$ (a deterministic bound for the
dynamic part, an integrable majorant $\sum_n\lvert d_n\rvert$ for the wall–bulk difference, an $L^2$ bound for the
bulk segment) and an integrable majorant uniform in $L$ after $a\to\infty$: correct. The headline of 12A does not
state the limits; the statement assembled from these steps is R3.

### §13 (13A)

⟨1⟩1: all commutator identities were rederived ($[B_1,B_2]=i\theta C_2C_1+O(\theta^2/2)$,
$[L_1,B_2]=2i\theta C_2B_1+O(\theta^2)$, $[L_2,B_1]=-2i\theta C_1B_2+O(\theta^2)$); $\mathcal L\ge.999\theta$;
the exclusion of $[1.01\theta,2.95\theta]$ needs $.049\cdot.09\,\theta^{3/2}>14\theta^{7/4}$, true for
$\theta<9\cdot10^{-15}$. ⟨1⟩2: the half-line multiplier $3a+\kappa^2+(1-a^2)z^2-2\kappa z$, the moments and the
residual ($.004316<.067^2$) were recomputed. ⟨1⟩3: at most one eigenvalue in a gap after deleting a site; distance
$.47$; $.071/.47<.1511$; overlap distance $<.153$; $1.86-.153\cdot6.4=.8808>.8$; velocity norm $\le3.2\sqrt\theta$.
⟨1⟩4: $.283<.29$, $.32$; $(4/3)\lambda^2u^3\le\sqrt\theta u/75$ and $2\lambda^2u^2\le.02\sqrt\theta$ in the stated
range. Floating-point illustration at $\theta=10^{-3},\dots,10^{-6}$: wall level $2.484\,\theta$, velocity
$1.875\sqrt\theta$, plane levels $\theta,3\theta,5\theta$ (`ref13_float.py`).

### §14 (14A)

The proof shows that $\mathbb E(\mu_a\otimes\mu_b)$ is absolutely continuous off the diagonal $E=E'$ and then uses
Riemann–Lebesgue. The steps and what carries the weight:

- ⟨1⟩1: marked finite-volume laws are tight; in a limit the two arrays solve the infinite eigenvalue equations, the
  potential is still independent Gaussian, and the energy marginal is $\mathbb E(\mu_a\otimes\mu_b)$. Correct.
- ⟨1⟩2: no coordinate of a limiting array vanishes. Checked: the bound $32m^4h^2/b'$ (Boole's equality for a sum
  $\sum c_i/(e_i-E)$ with positive residues, at most $2m^2$ quadratic forms, total residue at most $4mh^2$); the
  domination of the marked law by $M\,dE$ times the outside law times the Gaussian product; the coefficient of
  modulus $h^{\lvert x-a\rvert_1}$ in Cramer's numerator (a shortest path is chordless and carries no self-energy).
- ⟨1⟩3: for algebraically independent potentials on an $82\times400$ rectangle, two formal solutions with
  $E\ne E'$ and no zero coordinate cannot have equal intensities. Checked: the coefficient of $v^2w'$ is
  $-2(E-E')\lvert r_{i,y}\rvert^2/h^4$; the count $n'+3202-4000<n'$; 240 rows survive.
- ⟨1⟩4: the Jacobian $m_j(a)m_l(b)\,\lvert\,\lvert r_x\rvert^2\lvert r_y'\rvert^2-\lvert r_y\rvert^2\lvert r_x'\rvert^2\rvert$;
  two bilinear equations have at most two isolated common zeros, which gives the constant $2M^2/c'$ uniformly in
  the volume; passage to the limit on open sets. Correct.
- ⟨1⟩5: cross measures are dominated by the four diagonal products; the diagonal mass is the pinching on atoms.
  The limit map is entanglement-breaking because visible atoms are simple (3B⟨1⟩3, valid at every energy and at a
  wall). Trace-norm convergence holds exactly when no mass is lost. Correct.

### §15 (15A)

The implication is correct. Recomputed: $48n\cdot16n^2\cdot3n^{-6}=2304n^{-3}$; $n^{-14}+240n^{-7}\le n^{-4}$ for
$n\ge8$; $2MK_n\le4n$; heat cost $2/n$ with $h=5$; $16n^{-6}/(1-2^{-6})<17n^{-6}$; the sum over dyadic scales. The
premise (15.1) is not proved and nothing in the report bears on it.

### §16

The reproduction paragraph is accurate. The odds are opinions and are not results.

## 4. Repairs, written out in full

### R1. The single-row rule (replaces the last three sentences of 2A⟨1⟩3 and the second sentence of summary item 5)

The sentences to delete are: "In a single row the real symmetric horizontal coherences cannot contribute and
imaginary coherences at even separation cannot contribute either, by adjunction and reflection. In particular the
field-odd displacement requires distinct rows in this gauge." and, in the summary, "Inputs confined to the boundary
row give only field-even drift." They are false at the wall. They are true in the plane, and the part about even
separation is true everywhere.

**Statement.** Take the plane or the half-plane $Y\ge0$, any flux $\phi$, any $\lambda\ge0$, and the horizontal gauge
of 2A⟨1⟩3 (forward horizontal phase $e^{-i\phi x_2}$, vertical phase one; on the wall row $y_0=0$ it coincides with
the original gauge). Write $T_1\delta_x=e^{-i\phi x_2}\delta_{x+e_1}$, $T_2\delta_x=\delta_{x+e_2}$, so that
$K_0=-(T_1+T_1^*+T_2+T_2^*)$. Fix a row $y_0$ and put

$$\mathfrak D_h(u)=\langle\delta_{(a,y_0)},\,D_\phi(u)\,\delta_{(a+h,y_0)}\rangle,\qquad h\in\mathbb Z .$$

Then:

- (o) $\mathfrak D_h(u)$ does not depend on $a$;
- (i) $\mathfrak D_{-h}=\overline{\mathfrak D_h}$;
- (ii) $\mathfrak D_h(-u)=(-1)^h\,\mathfrak D_h(u)$;
- (iii) $\mathfrak D^{-\phi}_h(u)=-\overline{\mathfrak D^{\phi}_h(u)}$;
- (iv) $\mathfrak D_h=0$ for every even $h$ (for $h=0$ this is the zero drift of site launches);
- (v) in the plane, on the row $y_0=0$, $\Re\,\mathfrak D_h=0$ for every $h$;
- (vi) on the wall row of the half-plane, $\Re\,\mathfrak D_1(u)=\dfrac{\sin\phi}{3}\,u^3+O(u^5)$ for every $\lambda\ge0$.

Consequently, for a density matrix $\varrho$ with finite support in the row and $c_h=\sum_a\varrho_{(a+h,y_0),(a,y_0)}$,

$$d_\phi(u;\varrho)=2\sum_{h>0,\ h\ \mathrm{odd}}\Big[\Re c_h\,\Re\,\mathfrak D_h(u)-\Im c_h\,\Im\,\mathfrak D_h(u)\Big].$$

Both groups are odd in time. With $\varrho$ held fixed, the first group is odd in the field and the second is even.
Coherences at even separation never contribute. On the wall row the real parts of the coherences at odd separation
give a field-odd drift that does not vanish identically when $\sin\phi\ne0$; in the plane they give none.

**Proof.**

⟨1⟩1 (o). The horizontal shift $\tau$ commutes with $T_1,T_2$ in this gauge, maps the potential to a potential of the
same law, and $\tau X\tau^*=X-1$. A constant drops out of $U^*XU-X$. Hence $\tau D_\phi(u)\tau^*=D_\phi(u)$.

⟨1⟩2 (i). $D_\phi(u)$ is self-adjoint.

⟨1⟩3 (ii). $SK_\phi(v)S=-K_\phi(-v)$, $SXS=X$, and the Gaussian law is even, so $SD_\phi(u)S=D_\phi(-u)$. The matrix
element between two sites of one row at separation $h$ acquires $(-1)^h$.

⟨1⟩4 (iii). In the horizontal gauge $BT_1^{\phi}B=(T_1^{-\phi})^*$ and $BT_2B=T_2$, so $BK_\phi(v)B=K_{-\phi}(Bv)$;
$BXB=-X$; the law is reflection invariant. Hence $BD_\phi(u)B=-D_{-\phi}(u)$, and
$\mathfrak D^\phi_h=-\mathfrak D^{-\phi}_{-h}=-\overline{\mathfrak D^{-\phi}_h}$ by (o) and (i).

⟨1⟩5 (iv). $CK_\phi C=K_{-\phi}$ gives $CD_\phi(u)C=D_{-\phi}(-u)$, that is
$\mathfrak D^{-\phi}_h(-u)=\overline{\mathfrak D^\phi_h(u)}$, and with (ii)
$\mathfrak D^{-\phi}_h(u)=(-1)^h\overline{\mathfrak D^\phi_h(u)}$. Comparing with (iii) gives
$\overline{\mathfrak D_h}=-\overline{\mathfrak D_h}$ for even $h$.

⟨1⟩6 (v). In the plane let $R\delta_x=\delta_{(1-x_1,-x_2)}$. Then $RT_1R=T_1^*$ (both send $\delta_x$ to
$e^{i\phi x_2}\delta_{x-e_1}$), $RT_2R=T_2^*$, $RXR=1-X$, and the law is invariant. Hence $RD_\phi(u)R=-D_\phi(u)$ and
$\mathfrak D_h=-\mathfrak D_{-h}=-\overline{\mathfrak D_h}$ on the row $y_0=0$. The wall breaks $R$.

⟨1⟩7 (the formula). $d_\phi(u;\varrho)=\operatorname{Tr}\varrho D_\phi(u)=\sum_h c_h\mathfrak D_h$, and
$c_{-h}=\overline{c_h}$, so the sum is $2\sum_{h>0}\Re(c_h\mathfrak D_h)$; even $h$ drop by (iv). The time and field
signs follow from (ii) and (iii).

⟨1⟩8 (vi). For a finite vector $\psi$ the function $u\mapsto\mathbb E\langle\psi,(U^*XU-X)\psi\rangle$ is entire
(2A⟨1⟩4), and its Taylor coefficient of degree $n\ge1$ at zero is $\frac1{n!}\mathbb E\langle\psi,(i\,\mathrm{ad}K)^{n-1}W\psi\rangle$,
where $(i\,\mathrm{ad}K)A=i[K,A]$ and $W=i[K,X]=i(T_1-T_1^*)$ (differentiate on the finite vector, which lies in the
domain of every power of $K$ with finite Gaussian moments). Take
$\psi=(\delta_{(0,0)}+\delta_{(1,0)})/\sqrt2$ on the wall row, for which $d_\phi(u;\varrho)=\Re\,\mathfrak D_1(u)$.

- $n=1$: $\langle\psi,W\psi\rangle=\frac i2(1-1)=0$.
- $n=2$: the term with $V$ has mean zero; $i[K_0,W]=[T_1+T_1^*+T_2+T_2^*,\,T_1-T_1^*]$, where
  $[T_1+T_1^*,T_1-T_1^*]=-2[T_1,T_1^*]=0$ because $T_1$ is unitary on the half-plane, and the other terms change the
  row. So the coefficient is zero.
- $n=3$: $\mathbb E(i\,\mathrm{ad}K)^2W=(i\,\mathrm{ad}K_0)^2W-2\lambda^2W$, because $-[V,[V,W]]$ has entries
  $-(v_a-v_b)^2W_{ab}$ with mean $-2W_{ab}$ and $W$ has no diagonal; the cross terms are linear in $V$. The second
  term pairs to zero by $n=1$. Write $T=-K_0$. From $T_1T_2=e^{-i\phi}T_2T_1$ and $T_1T_2^*=e^{i\phi}T_2^*T_1$,
  $[T,W]=i\{(1-e^{-i\phi})T_2T_1-(1-e^{i\phi})T_2T_1^*+(1-e^{i\phi})T_2^*T_1-(1-e^{-i\phi})T_2^*T_1^*\}$.
  On the wall row $T_2^*\delta_{(a,0)}=0$ and $T_2^*T_2=1$. The component of $[T,[T,W]]\psi$ in the wall row is
  therefore $2i\{(1-e^{-i\phi})T_1-(1-e^{i\phi})T_1^*\}\psi$, and with $\langle\psi,T_1\psi\rangle=\langle\psi,T_1^*\psi\rangle=\tfrac12$,
  $\langle\psi,[T,[T,W]]\psi\rangle=i(e^{i\phi}-e^{-i\phi})=-2\sin\phi$. Hence
  $\langle\psi,(i\,\mathrm{ad}K_0)^2W\psi\rangle=2\sin\phi$ and the coefficient of $u^3$ is $\sin\phi/3$.

  In the plane the row below contributes $+2\sin\phi$ to $\langle\psi,[T,[T,W]]\psi\rangle$ and the coefficient
  vanishes, in agreement with (v). ∎

**The counterexample, in numbers** (`ref2_row.py`, `ref2_counterexample.py`, `ref2_plane_exact.py`; exact rational
arithmetic in $\mathbb Q(\sqrt{-3})$). For $\psi=(\delta_{(0,0)}+\delta_{(1,0)})/\sqrt2$ on the wall row at
$\alpha=1/3$ the clean displacement is

$$d^0(u)=\sqrt3\Big(\frac{u^3}{6}-\frac{7u^5}{60}+\frac{u^7}{18}-\frac{97u^9}{5670}+\frac{1733u^{11}}{492800}-\dots\Big),$$

with every coefficient reversed at $\alpha=-1/3$ and every rational (field-even) coefficient equal to zero. In the
plane the same packet has all coefficients zero through the degree computed (9). $d^0(1/2)\ge.030466377$ (Taylor
remainder below $2.8\cdot10^{-12}$), and by the comparison of 10A⟨1⟩1,
$d^\lambda(1/2)\ge.030466-\tfrac43\cdot\tfrac1{25}\cdot\tfrac18>.0237$ for every $0\le\lambda\le1/5$ at $\alpha=1/3$, with
the opposite sign at $\alpha=-1/3$. The packet lies in one row, the wall row, and its drift is field-odd and not
zero. For comparison, $\psi=(\delta_{(0,0)}+i\sqrt3\,\delta_{(1,0)})/2$, whose coherence is imaginary, has
$d^0(u)=\sqrt3(u/2-u^3/4+\dots)$ at both signs of the flux (field-even), as the formula requires.

### R2. Exact statement of 9B

**Statement.** (a) Let $K$ be a self-adjoint matrix (one sample on a finite patch, any flux), $P_E$ its spectral
projections, $U(r)=e^{-irK}$, and $w$ a finite complex Borel measure on $\mathbb R$ with
$\widehat w(\xi)=\int e^{-ir\xi}\,dw(r)$. The windowed conjugation $\mathcal W_w(\varrho)=\int U(r)\varrho U(r)^*\,dw(r)$
satisfies

$$P_E\,\mathcal W_w(\varrho)\,P_{E'}=\widehat w(E-E')\,P_E\varrho P_{E'}\qquad\text{for all eigenvalues }E,E' .$$

In particular it multiplies every diagonal block by the same number $w(\mathbb R)$, and it is unchanged when $K$ is
replaced by $K+c$, $c\in\mathbb R$. Therefore, for a function $g$ on the spectrum of $K$:

- if $\lvert g(E_1)\rvert\ne\lvert g(E_2)\rvert$ at two eigenvalues (in particular if $g\ge0$ is a switch taking two
  different values there), no $w$ gives $\mathcal W_w(\varrho)=g(K)\varrho\,g(K)^*$ for all $\varrho$;
- if $g(E_1)\ne g(E_2)$ at two eigenvalues, no $w$ gives the one-sided filter $\mathcal W_w(\varrho)=g(K)\varrho$ for all
  $\varrho$, and no $w$ gives the pinching $\mathcal W_w(\varrho)=\sum_Eg(E)P_E\varrho P_E$ for all $\varrho$.

The hypothesis on the moduli in the first item cannot be dropped: $g(E)=e^{-irE}$ is realized by $w=\delta_r$.

(b) For every nonempty bounded open interval $I'$, every $\lambda>0$ and every patch with at least two sites, the
event that $K$ has an eigenvalue in $I'$ and an eigenvalue outside $\overline{I'}$ has positive probability.

(c) For every finite matrix $K$, every bounded Borel $g$ and every matrix $\chi$, $\operatorname{Tr}g(K)\,i[K,\chi]=0$.
On the half-plane $i[K_+,\chi_a]$ is not compact, hence not trace class: it maps the orthonormal family
$\delta_{(a,n)}$, $n\ge0$, to an orthogonal family of unit vectors.

**Scope.** (a) and (b) concern a prescription applied sample by sample with a window that does not depend on the
sample. Nothing is asserted about what can be recovered from the averaged channel by other means; 9A is such a
recovery and uses the centring of the Gaussian law.

**Proof.** (a) $U(r)=\sum_Ee^{-irE}P_E$; integrate. The multiplier on every diagonal block is $\widehat w(0)=w(\mathbb R)$.
The map $\varrho\mapsto g(K)\varrho g(K)^*$ multiplies the diagonal blocks at $E_1,E_2$ by $\lvert g(E_1)\rvert^2$ and
$\lvert g(E_2)\rvert^2$; the one-sided filter and the pinching multiply them by $g(E_1)$ and $g(E_2)$. Equality for
all $\varrho$ (test on $\varrho=P_{E_i}$) forces the two multipliers to coincide.
(b) Let $E_0$ be the midpoint of $I'$ and $2r$ its length. Put $\lambda v_x=E_0$ at one site $x$ and
$\lambda v_z=E_0+\Lambda'$ at all others, $\Lambda'>8$. Since $\lVert K_0\rVert\le4$, Weyl's inequality puts exactly one
eigenvalue $E$ in $[E_0-4,E_0+4]$ and all others in $[E_0+\Lambda'-4,E_0+\Lambda'+4]$. By the Schur formula
$E-E_0=-b_x^*(K^{(x)}-E)^{-1}b_x$ with $\lVert b_x\rVert\le2$ and $K^{(x)}-E\ge\Lambda'-8$, so
$\lvert E-E_0\rvert\le4/(\Lambda'-8)<r$ once $\Lambda'>8+4/r$, and the other eigenvalues exceed $E_0+r$ once
$\Lambda'>4+r$. The eigenvalues are continuous in the potential, so the event contains a nonempty open set of
potentials, which has positive Gaussian probability. (c) Cyclicity of the trace: $\operatorname{Tr}g(K)K\chi=\operatorname{Tr}Kg(K)\chi=\operatorname{Tr}g(K)\chi K$. For the
half-plane, $i[K_+,\chi_a]\delta_{(a,n)}$ is a unimodular multiple of $\delta_{(a+1,n)}$; a compact operator cannot
map an orthonormal sequence to vectors of norm one that are mutually orthogonal. ∎

### R3. Statement of 12A for the record (assembled from 12A⟨1⟩1–5; nothing is corrected)

**Hypotheses.** $\alpha=1/3$; $(\lambda_*,\epsilon,w,B_0)$ a row of 3A; $0<\lambda\le\lambda_*$; $E\in I$;
$P'=\mathsf P_{(-\infty,E)}(K)$ in the plane; $f\in C_c^\infty(I)$ real and not zero, $g=f^2$.

**Statement.**

(a) Almost surely $K$ satisfies the hypotheses (1.1), (1.2), (1.3) of Elgart–Graf–Schenker with $\Delta=I$, exponent
$\mu=w/2$ and weight $(1+\lvert x\rvert_1)^{-4}$; the Dirichlet restriction to a half-plane satisfies (1.6); a switch
with derivative $-g/\int g$ satisfies (1.8).

(b) The series $2\pi i\sum_{x,y}(x_1y_2-x_2y_1)\,\mathbb E[P'(o,x)P'(x,y)P'(y,o)]$ converges absolutely and equals
$-2\pi\sigma_B$, where $\sigma_B=-i\operatorname{tr}P'[[P',\Lambda_1],[P',\Lambda_2]]$, $\Lambda_i=\mathbf 1_{x_i<0}$, is the
bulk conductance (1.4) of EGS, almost surely constant. Its value is $+1=\frac{2\pi}{\int f^2}\operatorname{Tr}J_0(f)$.
Hence $\sigma_B=\sigma_E^{(1)}=\sigma_E^{(2)}=-1/(2\pi)$ almost surely (EGS Theorem 1).

(c) For the expression (12.1): with one plane sample and the wall at $x_2=-a$ (the coupling of EGS, translated so
that the wall is at height zero), $\lim_{L\to\infty}\lim_{a\to\infty}(12.1)=+1$ almost surely.

(d) With the wall fixed and the disorder sampled on the half-plane, write $\mathfrak X_{a,L}$ for (12.1). Then
$\lim_{L\to\infty}\lim_{a\to\infty}\mathbb E\,\varphi(\mathfrak X_{a,L})=\varphi(1)$ for every bounded continuous
$\varphi$, and $\lim_{L\to\infty}\lim_{a\to\infty}\mathbb E\,\mathfrak X_{a,L}=1$.

(e) At finite $a,L$ the mean of the unnormalized integrand of (12.1) equals the product term
$\operatorname{Tr}[(\mathbb E g(K_+))\{B^{H'},(\Phi^+_{u/J})^*(C_a)\}]$ plus the Gaussian correction of 12A⟨1⟩4, up to
errors at most $4\lVert g\rVert_\infty\sum_{n>H'}\min(1,e^{4eL-(n-a)_+})$ (truncation of the cut to heights $\le H'$),
$8(H'+1)\int_{\lvert r\rvert>b'}\lvert\widehat g(r)\rvert dr$ (Fourier time restricted to $[-b',b']$) and
$8(H'+1)\lVert\widehat g\rVert_1\,{\cal R}_{N+1}(b'+2L)$ (hopping degree at most $N$).

At $\alpha=-1/3$, or for the reflected interval $-I$, every value $+1$ becomes $-1$.

**What is not asserted.** No rate in (c) or (d); nothing about the limits in the other order or jointly; no almost
sure statement for the fixed wall as $a\to\infty$. The functional in (e) uses the Gaussian law and the hopping
recovered in 9A.

### R4. Summary item 5, corrected wording

"**REFUTED** (§§2, 9). No site launch and no mixture of site launches drifts on the wall. An input in a single row
drifts only through its coherences at odd horizontal separation; on the wall row their real parts give a field-odd
drift and their imaginary parts a field-even one, and in the plane only the latter is present. A scalar temporal
window applied to one sample cannot select absolute energy."

### R5. Attributions to add

See §6. They change no statement.

### Remarks that need no repair

- 9A⟨2⟩1: the forward-difference error is at most $k^{k+1}b''e^{8+\lambda^2}/k!$; the report's bound carries an
  extra factor $2^k$ and is valid.
- 11A, second cover: the certified loss and the required loss agree in billionths ($666423495$). The inequality is
  proved because the first is rounded down and the second up. The true requirement is $.666420629$, so the margin
  is about $2.9\cdot10^{-6}$ and the equality is an artefact of the outward bound on the requirement.
- The summary's phrase "almost surely" for the passage of fixed cuts refers to 6A; the growing cuts of 7A are in
  the mean, as 7A says.

## 5. Checks made by the referee, and how to rerun them

All files are in `theory/large_t/review59_scratch/`. Commands are run from that directory; `<root>` is the project
root. Everything ran niced on at most two cores.

    cd theory/large_t/review59_scratch
    PY="UV_CACHE_DIR=<root>/.uv-cache nice -n 10 uv run --quiet --with numpy --with scipy --with sympy --with mpmath python"
    (cd author_copy && nice -n 10 bash run.sh > ../rerun_checks.txt 2> ../rerun_stderr.txt; diff ../rerun_checks.txt ../../scratch59/checks.txt)
    $PY ref10_exact.py ; $PY ref2_row.py ; $PY ref2_counterexample.py ; $PY ref2_plane_exact.py
    $PY ref11_float.py ; $PY ref11_loss.py ; $PY ref3_float.py ; $PY ref10_float.py ; $PY ref12_float.py ; $PY ref13_float.py

| File | Kind | What it checks | Result |
|---|---|---|---|
| `author_copy/run.sh` (copy of `scratch59`) | exact integer, the author's | all certificates of 3A, 10A, 11A and the scalar audit | exit 0, 53 s, output byte-identical to `scratch59/checks.txt` |
| `ref10_exact.py` | exact, written independently | 10A: $c_2=10329/19972$, $c_3=1629\sqrt3/4993$; $d\ge u^2/3$ on $[0,2]$, $d\ge u^2/25$ on $[0,16/5]$ at $0\le\lambda\le1/5$, by Taylor shift and bisection (64 cells, smallest margins $.0048$ and $.0051$); patch $[-26,26]\times[0,52]$ and two half-plane boxes | holds; $d(2)\ge1.3527455>27/20$; patch and half-plane coefficients first differ at degree 40 |
| `ref2_row.py`, `ref2_row_exact.py`, `ref2_counterexample.py`, `ref2_plane_exact.py` | exact | the counterexample of R1 and items (v), (vi) | as in R1 |
| `ref11_float.py`, part A | 40-digit (mpmath) | constants of 11A: $c_s$, $\mathfrak p$, $\mathfrak D$, $\mathcal L$, $\nu$, $S_*$, $U_*$, the bound $10^{44}$ | all as stated; $\nu=.999999945851548$ at $\lambda=11.249903$ |
| `ref11_float.py` part B, `ref11_loss.py` | floating point, sampled (1500 starts and 17 local minimisations) | (11.2) with complex $k,\varsigma$: quotient of loss to need | smallest value found $1.000631$, at the real corner $k=1$, $\varsigma\to0$, $a=b=0$; never below one |
| `ref3_float.py` | floating point | scalar inequalities of 3A: column norm, inverse moment, torus norms, gap distance, coefficients of (3.3), tails (3.4), capped moment, clipping | all within the certified bounds (largest coefficient $2.158\le2.49$; capped moment $2.674\le3$) |
| `ref10_float.py` | floating point and sampled (200 samples) | 10A: clean $d(1),d(2),d(3.2)=.6858,1.7794,2.2118$, reversed at $\alpha=-1/3$; sampled $\lambda=.2$: $d(2)=1.729\pm.002$ | consistent with (10.1) |
| `ref12_float.py` | floating point | edge velocity in the fibre; Chern marker at the centre of an open $49\times49$ patch | $dE/dk'\in[1.187,1.659]$ at $\alpha=1/3$, reversed at $-1/3$; marker $+1.00000$, $-1.00000$ (field reversed), $-1.00000$ (upper gap) |
| `ref13_float.py` | floating point | 13A at $\theta=10^{-3},\dots,10^{-6}$: levels, branch energy and velocity, masses, trial residual | $E/\theta\approx2.484$, $v/\sqrt\theta\approx1.875$, residual$^2=.00431<.067^2$ |
| `dl_egs/`, `dl_simon/`, `dl_misc/` | sources fetched with a generic client | EGS (arXiv math-ph/0409017v3): assumptions (1.1)–(1.8), (1.12), (1.15), Theorem 1, Remark 1; Simon (arXiv 1711.00528), Theorem 13.4; existence and abstract of arXiv:2609.25000v1 | agree with the report's use |

Floating-point and sampled rows decide nothing; they are consistency checks. The exact rows are proofs of the
finite statements they name.

## 6. Novelty and attribution

The report makes no claim of novelty against the literature; "PROVED" means derived in the draft. Its three
citations are accurate: Simon's review, part 2 (Bull. Math. Sci. 2019, Theorem 13.4, Pearson's theorem); Elgart,
Graf and Schenker, Comm. Math. Phys. 259 (2005) 185–221; Becker and Yang, arXiv:2609.25000v1, cited as motivation
for the modified cut of §4 and not used. The following attributions should be added when the results are
transcribed. I give them from memory of the literature and did not fetch these papers; the transcriber should
confirm the bibliographic details.

1. 5A⟨1⟩4–5 (rank-one resampling propagates the absolutely continuous fibre to every site, and removes singular
   spectrum where the fibre is present) is the mechanism of Jakšić and Last, "Spectral structure of Anderson type
   Hamiltonians", Invent. Math. 141 (2000).
2. 3B⟨1⟩3 (simplicity of the point spectrum by cyclicity) is due to Simon, "Cyclic vectors in the Anderson model",
   Rev. Math. Phys. 6 (1994), and Jakšić and Last, Duke Math. J. 133 (2006).
3. 3B⟨1⟩2 is the Simon–Wolff criterion (Comm. Pure Appl. Math. 1986); the fractional-moment bound of 3A and the
   correlator bound (3.6) follow the method of Aizenman and Molchanov (1993) and Aizenman (1994).
4. 14A⟨1⟩2 uses Boole's equality.
5. The first sentence of 5A (absolutely continuous edge spectrum in a mobility gap, multiplicity at least the
   index) is of the kind announced in the abstract of Becker and Yang. The report's proof does not use that
   preprint. Pure absolute continuity, multiplicity exactly one, one-way propagation (6A) and zero ballistic
   velocity (7B) are not in that abstract; I did not read the preprint beyond its abstract and the construction of
   its §2.3, and make no statement about priority.
6. 12A is an application of EGS to this model; the identification of the sign and of the factor $-2\pi$ is the
   report's.

## 7. Statements that may enter the record as `accepted`

**Conventions for this list.** Gaussian disorder throughout. $K=K_0+\lambda V$, $u=Jt$, $\lambda=\sigma/J$,
$M=1/\sqrt{2\pi}$, and the gauge of §1 of the report. "Plane", "wall" (the half-plane $Y\ge0$ with bonds deleted,
operator $K_+$), "patch" (a finite induced subgraph). $\mathsf P_B(\cdot)$ is a spectral projection, $\mu_y$ the
spectral measure of $\delta_y$, $U_+(u)=e^{-iuK_+}$, $\Phi^+_t$ the averaged channel on the wall.

**"A row of 3A"** means: $\alpha=1/3$, $\gamma=-(1+\sqrt3)/2$, one row of

| $\lambda_*$ | $.030$ | $.100$ | $.130$ | $.137$ | $.201$ | $.206$ |
|---|---|---|---|---|---|---|
| $\epsilon$ | $.500$ | $.280$ | $.210$ | $.194$ | $.003$ | $.00005$ |
| $w$ | $.0005$ | $.0005$ | $.0005$ | $.0005$ | $.002$ | $.00005$ |
| $B_0$ | $10^5$ | $10^5$ | $10^5$ | $10^5$ | $10^5$ | $2.5\cdot10^5$ |

$0<\lambda\le\lambda_*$, and $I=(\gamma-\epsilon,\gamma+\epsilon)$.

**Mirror rule.** Each statement below made for $(\alpha,I)=(1/3,I)$ with motion to the right holds with motion to
the left for $(-1/3,I)$ and for $(1/3,-I)$, and with motion to the right for $(-1/3,-I)$ (2A: reflection $B$, and
the checkerboard $S$ with the evenness of the Gaussian law).

**Inputs from outside the report.** (Z) node `z-walk`, inequality (1) (`checked`). (P) Pearson's theorem as stated in
Simon's review, part 2, Theorem 13.4. (E) Elgart–Graf–Schenker, Theorem 1 with Remark 1(iii). (P) and (E) need rows
of status `input`. No other node of the record is used. Dependencies inside the list are given by label.

**A1 (1A). Limits and propagation.** For every flux and every $\lambda>0$, on the plane, the wall and patches:
(a) $K$ is essentially self-adjoint on finite vectors, and operators on open exhaustions converge to it in the
strong resolvent sense. (b) The Cesàro and the Abel windows of $\Phi_t$ converge against compact tests to
$\Phi_\infty(\varrho)=\mathbb E\sum_E\mathsf P_{\{E\}}\varrho\,\mathsf P_{\{E\}}$ (sum over eigenvalues, whole
eigenspaces), and $1-\sum_x\Pi_{xy}=\mathbb E\mu_y^{\rm cont}(\mathbb R)$; where this defect is positive neither the
windows nor $\Phi_t$ converge weakly in trace class at that launch. (c) $\mathbb E_{v_y}\mu_y(B)\le M\lvert B\rvert/\lambda$
for Borel $B$, also when $B$ depends on the other site energies; on the plane and the wall the spectrum is almost
surely $\mathbb R$. (d) With ${\cal R}_b(u)=\sum_{m\ge b}(4\lvert u\rvert)^m/m!\le e^{4e\lvert u\rvert-b}$: for a unit vector
$\psi$ supported in a set $S$, the part of $U(u)\psi$ at distance at least $b$ from $S$ has norm at most
${\cal R}_b(u)$, and two of the geometries that agree within distance $b$ of $S$ give evolutions of $\psi$ differing
in norm by at most $2{\cal R}_b(u)$. (e) $W=i[K,X]$ has norm at most 2, $U^*XU-X=\int_0^uU(r)^*WU(r)\,dr$ on the
domain of $X$, $D_\phi(u)=\mathbb E[U^*XU-X]$ is bounded by $2\lvert u\rvert$, and $d_\phi(u;\varrho)=\operatorname{Tr}\varrho D_\phi(u)$
is the mean displacement for every state with finite first absolute moment. *Uses:* nothing.

**A2 (2A with R1). Symmetries.** (a) For every flux, on the plane, the wall, and patches (a patch being carried to
its mirror image by $B$): $\Phi^\phi_{-t}=\mathcal A_S\Phi^\phi_t\mathcal A_S$,
$\Phi^{-\phi}_{-t}=\mathcal A_C\Phi^\phi_t\mathcal A_C$, $\Phi^{-\phi}_t=\mathcal A_B\Phi^\phi_t\mathcal A_B$,
$(\Phi^\phi_t)^*=\Phi^\phi_{-t}$; equivalently $SD_\phi(u)S=D_\phi(-u)$, $CD_\phi(u)C=D_{-\phi}(-u)$,
$BD_\phi(u)B=-D_{-\phi}(u)$, and $d_\phi(-u;\varrho)=d_\phi(u;S\varrho S)$,
$d_{-\phi}(u;\varrho)=d_\phi(u;S\bar\varrho S)=-d_\phi(u;B\varrho B)$. (b) On the plane and the wall every site launch,
and every mixture of site launches, has zero displacement at all times; site populations are even in the field,
and site-launch bond currents are even in the field and odd in time. (c) A Hermitian input component with
checkerboard sign $p$, reality sign $q$ and reflection sign $r$ (after identification under horizontal
translation, in the horizontal gauge) contributes to the displacement only if $pqr=-1$; its contribution has time
sign $p$ and field sign $-r$. (d) The single-row rule R1, items (o) to (vi) and the displayed formula. (e) The
displacement of a trace-class input vanishes for all times if and only if all the coefficients of 2A⟨1⟩4 vanish;
the coefficient series has the majorant $8\lvert u\rvert e^{8\lvert u\rvert+\lambda^2\lvert u\rvert^2}$. *Uses:* A1.
Part (d) was reproduced by exact computation.

**A3 (3A). Fractional moments in the gap.** For a row of 3A, in the plane, with $s=2/3$: for $\Re z\in\overline I$,
$\Im z\ne0$ and every site $y$, $\sum_xe^{w\lvert x-y\rvert_1}\,\mathbb E\lvert G_{xy}(z)\rvert^s\le B_0$. The same bound
holds for the expectation conditional on $\{\lvert v_x\rvert<b'\ \text{for }x\in F\}$, for every finite deterministic
$F$ and $0<b'\le1/2$. *Uses:* nothing; the integer programs `finer.py`, `branch.py`, `overflow.py`, `constants.py`
of `scratch59` are part of the proof.

**A4 (3B). Bulk localization on $I$.** For a row of 3A, in the plane: (a) the spectrum of $K$ in $I$ is almost
surely pure point; (b) with $Z(x,y)=\sum_{E\in I}\lvert\mathsf P_{\{E\}}(K)(x,y)\rvert$,
$\mathbb EZ(x,y)\le C_0e^{-w\lvert x-y\rvert_1}$, $C_0=1+2M\lambda^{-1/3}\lvert I\rvert B_0/p'$, where $p'=1$, or
$p'=\mathbb P(\lvert v\rvert<b')$ under the conditioning of A3. (c) For every flux and $\lambda>0$, on the plane and
on the wall, almost surely every eigenvalue is simple. *Uses:* A1, A3.

**A5 (4A). The corrected current.** For a row of 3A, $f\in C_c^\infty(I)$ real, $a\in\mathbb Z$, $\chi_a=\mathbf 1_{X>a}$,
$P=\mathsf P_I(K)$, $Q=1-P$, $\mathfrak A(\chi)=Q\chi Q+\sum_{E\in I}\mathsf P_{\{E\}}\chi\mathsf P_{\{E\}}$,
$\mathfrak A_+(\chi)=j^*\mathfrak A(\chi)j$, $f_+=f(K_+)$ and $J_a(f)=i[K_+,f_+\mathfrak A_+(\chi_a)f_+]$: almost surely
$J_a(f)$ is trace class; $\mathbb E\lVert J_a(f)\rVert_1<\infty$; $\operatorname{Tr}J_a(f)$ is almost surely equal to
one deterministic number, the same for every $a$ and for the cuts $\mathbf 1_{X>a\pm\lvert Y\rvert}$; it equals
$\operatorname{Tr}J^0_a(f)$ for the clean wall ($\lambda=0$, $P=0$); and
$\inf_{\cal B}\mathbb E(\lVert J_a(f)-J^0_a(f)\rVert_1\mid{\cal B})=0$ over events of positive probability,
simultaneously for finitely many $f$. *Uses:* A1, A3, A4.

**A6 (4B). Value of the current.** In the setting of A5: in the gap fibre the clean wall has one eigenvalue branch
over $I$, with $dE/dk'=v(E)\in(1,2]$; $\operatorname{Tr}J_a(f)=\frac1{2\pi}\int_If^2\,dE$; and if
$\operatorname{supp}f$ lies in an interval of length $l$ inside $I$, then
$\operatorname{Tr}(J^0_a(f))_-\le\frac{100\,l}{2\pi}\int f^2$. *Uses:* A5.

**A7 (5A). The wall is purely absolutely continuous on $I$.** For a row of 3A, almost surely: the spectrum of
$K_+$ in $I$ is purely absolutely continuous, with multiplicity at least one at almost every $E\in I$; for every
real $f\in C_c^\infty(I)$ and Borel $B\subset I$, $\operatorname{Tr}\mathsf P_B(K_+)J_a(f)=\frac1{2\pi}\int_Bf^2\,dE$,
and the fibre of $J_a(f)$ at almost every energy is positive semidefinite with trace $f(E)^2/2\pi$. Also, in
general (any flux, any $\lambda>0$, any bounded interval $I'$): if $A'$ is bounded,
$A'=\mathsf P_{I'}(K_+)A'\mathsf P_{I'}(K_+)$ and $i[K_+,A']$ is trace class, then
$\operatorname{Tr}\mathsf P_N(K_+)\,i[K_+,A']=0$ for every Lebesgue null Borel set $N$. *Uses:* A1, A5, A6.

**A8 (6A). One-way propagation.** For a row of 3A, almost surely, for every $\psi$ in the range of
$\mathsf P_I(K_+)$ and every $a\in\mathbb Z$: $\lVert\mathbf 1_{X\le a}U_+(u)\psi\rVert\to0$ as $u\to+\infty$ and
$\lVert\mathbf 1_{X>a}U_+(u)\psi\rVert\to0$ as $u\to-\infty$. The spectral multiplicity of $K_+$ is exactly one at
almost every $E\in I$. *Uses:* A1, A4, A5, A6, A7, (P).

**A9 (6B). Growing cuts in the time mean.** For a row of 3A and deterministic $m(L)\ge0$ with
$m(L)\log(2+L)/L\to0$: almost surely, for every $\psi$ in the range of $\mathsf P_I(K_+)$,
$\frac1L\int_0^L\lVert\mathbf 1_{X\le m(L)}U_+(u)\psi\rVert^2du\to0$. For a deterministic unit vector $\psi_0$,
$\liminf_{t\to\infty}\operatorname{Tr}\mathbf 1_{X>a}\Phi^+_t(\lvert\psi_0\rangle\langle\psi_0\rvert)\ge\mathbb E\lVert\mathsf P_I(K_+)\psi_0\rVert^2$
for every fixed $a$, and the same lower bound holds for the window $\frac1T\int_0^T\Phi^+_t\,dt$, $L=JT$, at the
cut $m(L)$. *Uses:* A1, A4, A5, A8.

**A10 (7A). Growing cuts at an instant, in the mean.** In the setting of A9,
$\mathbb E\lVert\mathbf 1_{X\le m(u)}U_+(u)\mathsf P_I(K_+)\psi_0\rVert^2\to0$ as $u\to+\infty$, hence
$\liminf_{t\to\infty}\operatorname{Tr}\mathbf 1_{X>m(Jt)}\Phi^+_t(\lvert\psi_0\rangle\langle\psi_0\rvert)\ge\mathbb E\lVert\mathsf P_I(K_+)\psi_0\rVert^2$.
No rate is asserted. *Uses:* A5 to A9.

**A11 (7B). Zero ballistic velocity on $I$.** For a row of 3A and every deterministic $\psi_0\in\ell^2$ of the wall,
$\mathbb E\lVert\mathbf 1_{\lvert X\rvert>\epsilon'\lvert u\rvert}U_+(u)\mathsf P_I(K_+)\psi_0\rVert^2\to0$ as
$\lvert u\rvert\to\infty$, for every $\epsilon'>0$. For $g\in C_c^\infty(I)$ and finitely supported $\psi_0$,
$u^{-2}\,\mathbb E\lVert XU_+(u)g(K_+)\psi_0\rVert^2\to0$. *Uses:* A4, A5, A7, A8, A15.

**A12 (7C). Localized bulk excludes ballistic motion (implication).** Let the flux and $\lambda>0$ be arbitrary and
let $I'$ be a bounded open interval on which the bulk spectrum is almost surely pure point with
$\mathbb E\sum_{E\in I'}\lvert\mathsf P_{\{E\}}(K)(x,y)\rvert\le C_0e^{-w\lvert x-y\rvert_1}$ for some $C_0,w>0$. Then the
conclusion of A11 holds with $I'$ in place of $I$, whatever the wall spectrum in $I'$. If such intervals cover
Lebesgue almost every energy, then $\mathbb E\lVert\mathbf 1_{\lvert X\rvert>\epsilon'\lvert u\rvert}U_+(u)\psi_0\rVert^2\to0$
for every deterministic $\psi_0$ and $\epsilon'>0$. The pure point part of the wall spectrum never contributes a
linear rate. The covering hypothesis is not proved at any coupling by this report; for $\lambda\ge11.249903$ the
displacement is bounded directly by A21. *Uses:* A1, A5, A7, A8,
A11, A15, (P).

**A13 (8A). Every wall input loses mass.** For a row of 3A, every wall site $y$ and Borel $B\subset I$ of positive
measure, $\mathbb E\mu_y(B)\ge\frac{M\lvert B\rvert}{2\lambda}\exp[-(32\sqrt2\pi/\lvert B\rvert)^4/(2\lambda^2)]$. With
$b_*'=64/\epsilon$ and $p_*=\frac{M\epsilon}{4\lambda}e^{-(2/\lambda)^2/2}\big(\frac M\lambda e^{-((b_*'+1)/\lambda)^2/2}\big)^4$:
$1-\sum_x\Pi_{xy}\ge p_*/2$ at every wall site; for $\psi_\pm=(\delta_o\pm\delta_{e_2})/\sqrt2$ the lower bounds of A9
and A10 are at least $p_*/9$ to the right and, with $-I$, at least $p_*/9$ to the left. Every nonzero positive
trace-class wall input $\varrho$ has $\operatorname{Tr}\Phi_\infty(\varrho)<\operatorname{Tr}\varrho$, and neither
$\Phi^+_t(\varrho)$ nor its windows converge weakly in trace class. *Uses:* A1, A7, A9, A10.

**A14 (8B). A direction criterion for the unfiltered channel.** For a row of 3A, a deterministic unit vector
$\psi_0$ of the wall with $r'=\lVert(K_{0,+}-\gamma)\psi_0\rVert$, and $m$ as in A9:
$\liminf_{t\to\infty}\operatorname{Tr}\mathbf 1_{X>m(Jt)}\Phi^+_t(\lvert\psi_0\rangle\langle\psi_0\rvert)\ge1-\dfrac{(r')^2+\lambda^2}{\epsilon^2}$,
also at fixed cuts and for the window. For the packet of 8B⟨1⟩2 (horizontal gauge, $k_0$ as in A16: $e^{ik_0x_1}$ times the first
Dirichlet sine on $\lvert x_1\rvert\le10^5$, times the wall eigenvector at $E=\gamma$ truncated to rows $0,\dots,29$
and normalized), $r'<.00007$ and the right side is at least $.998,\ .872,\ .616,\ .501$ for
$0<\lambda\le.0001,\ .100,\ .130,\ .137$. *Uses:* A6, A9, A10.

**A15 (8C). Lower bound for the mean spectral measure.** For every flux and $\lambda>0$, on the plane, the wall or
a patch, and every finitely supported unit vector $\psi_0$: with $m$ the number of sites in the support of $\psi_0$
together with their neighbours,
$\mathbb E\mu_{\psi_0}(dE)\ge\dfrac{\sqrt m\,M}{\lambda}\exp\!\Big[-\dfrac{m\lVert(K_0-E)\psi_0\rVert^2}{2\lambda^2}-\dfrac{m-1}2\Big]dE$.
At $(\alpha,\lambda)=(1/3,1/5)$ on the wall: the defect $1-\sum_x\Pi_{xy}$ of a boundary site exceeds $e^{-250}$; the
lower bound of A10 exceeds $e^{-250}$ for a boundary site, $e^{-720}$ for $\psi_\pm$ of A13 and $e^{-12000}$ for the
packet of A20, in each direction. *Uses:* A1, A7, A10.

**A16 (8D). The two-row packet.** Let $\alpha=1/3$, $b_0=(1+\sqrt3)/2$, $c_0=(b_0-\sqrt{16-3b_0^2})/4$,
$\theta_0=\arccos c_0$, $k_0=\theta_0-\pi/3$, $a_0'=\sqrt{4-3c_0^2}-\sqrt3\sin\theta_0$ (to four places, $k_0=1.0070$,
$a_0'=.2972$), and in the original gauge
$\psi_{\rm short}(x,y)=\cos(\pi x/34)\,e^{i(k_0+\phi y)x}(a_0')^y/\sqrt{17(1+(a_0')^2)}$ for $\lvert x\rvert\le16$,
$y\in\{0,1\}$, zero elsewhere. On the wall: (a) for $0<\lambda\le.03$ and $m$ as in A9,
$\liminf_{t\to\infty}\operatorname{Tr}\mathbf 1_{X>m(Jt)}\Phi^+_t(\varrho)\ge.528$; (b) for every $\lambda>0$,
$d_\phi(u;\varrho)\ge.58u-37$ for $0\le u\le.3/\lambda$, and for $\lambda=0$, $d_\phi(u;\varrho)\ge.70u-37$ for all
$u\ge0$; (c) on a patch containing the support, at distance $b$ from the removed wall sites, (b) holds with
$8u{\cal R}_b(u)$ subtracted. *Uses:* A1, A6, A10, A14, A20(a).

**A17 (8E). Clipped detector.** In the setting of A10, with $X_{[m]}=\max(-m,\min(m,X))$, a deterministic unit
launch with $\mathbb E\lVert\mathsf P_I(K_+)\psi_0\rVert^2\ge p'$ and $m=m(u)\to\infty$:
$\liminf_{t\to\infty}\frac1m\operatorname{Tr}X_{[m]}(\Phi^+_t(\varrho)-\varrho)\ge2p'-1$ and
$\limsup_{u\to\infty}\lvert d_\phi(u;\varrho)\rvert/u\le2(1-p')$. For $\psi_{\rm short}$ and $0<\lambda\le.03$ the first
bound is $.056$; for the packet of A14 and $0<\lambda\le.0001$ the second is below $4\cdot10^{-7}$.
*Uses:* A10, A11, A14, A16.

**A18 (9A). A signed integer from coherent blocks, using the Gaussian law.** For a row of 3A and nonzero real
$f\in C_c^\infty(I)$: (a) the mean propagator entries $\mathbb EU_+(u)_{yx}$, hence $\mathbb EK_+^n$, $\lambda^2=\mathbb E(K_+^2)_{oo}-3$
and the mean spectral mass $\nu_{\psi_0}(I)=\mathbb E\lVert\mathsf P_I(K_+)\psi_0\rVert^2$, are determined by the limits
$(\Phi^+_t(E_{xb}))_{yb}\to\mathbb EU_+(u)_{yx}\,\overline{\mathbb EU_+(u)_{oo}}$ as $b$ goes to horizontal infinity on
the wall row, with error at most $8{\cal R}_n(u)$ once $x$ and $b$ are more than $2n$ apart; (b) the recursion (9.3) returns $C_n'=K_{0,+}^n$;
(c) the expression (9.4) converges, as $N\to\infty$, then $L\to\infty$, then $h'\to\infty$, to
$\frac{2\pi}{\int f^2}\operatorname{Tr}J_0(f)=+1$, with error at most (9.5); (d)
$\liminf_{t\to\infty}\operatorname{Tr}\mathbf 1_{X>m(Jt)}\Phi^+_t(\varrho)\ge\nu_{\psi_0}(I)$. The functional of (b), (c)
depends on the model: it removes the disorder with the known Gaussian moments and evaluates the clean edge
current. The magnitude of the integer is one; nothing is asserted for larger values. *Uses:* A1, A2, A5, A6, A10.

**A19 (9B as R2). Obstruction: a temporal window cannot select absolute sample energy.** The statement R2 (a), (b),
(c) with its scope. *Uses:* nothing.

**A20 (10A). Benchmark theorem.** (a) *Gaussian comparison.* For every flux, on a patch or the wall, every state $\varrho$
and every $O$ with $\lVert O\rVert\le1$:
$\lvert\operatorname{Tr}O(\Phi^\lambda_t-\Phi^0_t)(\varrho)\rvert\le2\lambda^2u^2$, and
$\lvert d^\lambda_\phi(u;\varrho)-d^0_\phi(u;\varrho)\rvert\le\frac43\lambda^2u^3$. (b) Let $\alpha=1/3$, $0\le\lambda\le1/5$,
original gauge, on $[-26,26]\times[0,52]$ or on the wall, and let $\varrho$ be the pure state with the amplitudes of
the table of 10A (rows 0 and 1, $\lvert x_1\rvert\le8$, entries $(a+b\omega)/\sqrt{9986}$, reflected without
conjugation). Then $d_\phi(u;\varrho)\ge u^2/3$ for $0\le u\le2$, $d_\phi(u;\varrho)\ge u^2/25$ for $0\le u\le16/5$,
$d_\phi(2;\varrho)>27/20$, and $d_{-\phi}(u;\varrho)=-d_\phi(u;\varrho)$ for the same packet. The clean displacement
begins $(10329/19972)u^2+(1629\sqrt3/4993)u^3$. *Uses:* A1, A2. Part (b) was reproduced by an independent exact
computation; it may be recorded as `checked`.

**A21 (11A). Confinement at strong disorder.** For every flux, on the plane, the wall and every patch, let
$\lambda\ge11.249903$, $h=1/\lambda$, $s=12/13$, $c_s=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi$, $h_0=1/11.25$, $\Lambda=.333664$,
$L_h=1-(1-\Lambda)\min(1,(h/h_0)^{2(1-s)})$, $\nu=2.683139\,c_sh^sL_h$, $S_*=4\cdot3^{54}/(1-\nu)$,
$U_*=4MS_*(4h+1)/L_h+4$. Then $\nu<.999999945852$; for every launch site and every $R\ge0$,
$\sup_tP_R(t)\le U_*\nu^{(R+1)/2}$; for every deterministic state with finite first moment and all $t$,
$\lvert d_\phi(Jt;\varrho)\rvert\le8\sqrt{U_*}\,r(1+r)/(1-r)^3<10^{44}$, $r=\nu^{1/4}$; and the spectrum is almost surely
pure point. *Uses:* A1, (Z); the integer programs `exact.py`, `cert.py` of `scratch59` are part of the proof. The
node `h-criterion` is not used.

**A22 (12A as R3). Chern marker and the Elgart–Graf–Schenker conductances.** The statement R3 (a) to (e).
*Uses:* A3, A4, A5, A6, A18, (E).

**A23 (13A). Small flux.** Let $\theta=2\pi\alpha$, $0<\theta\le10^{-40}$. (a) $4+K_0\ge.999\,\theta$ in the plane; the
plane spectrum of $4+K_0$ has points within $10^{12}\theta^2$ of $\theta$ and of $3\theta$ and none in
$[1.01\theta,2.95\theta]$. (b) In the horizontal gauge, for $k'=\theta-\kappa\sqrt\theta$, $.249\le\kappa\le.251$, the
clean wall fibre has exactly one eigenvalue in that gap; it lies in $-4+[2.40,2.56]\,\theta$ and
$.8\sqrt\theta\le dE/dk'\le3.2\sqrt\theta$. (c) For the packet of 13A⟨1⟩4 (these eigenvectors, with positive overlap
with the trial $ze^{-.9z^2/2}$, integrated against the envelope proportional to $(1-((\kappa-.25)/.001)^2)_+$):
$.8\sqrt\theta\,u\le d^0_\phi(u)\le3.2\sqrt\theta\,u$ for all $u\ge0$; for $0<\lambda\le\theta^{5/4}/10$ and
$0\le u\le1/\theta$, $.78\sqrt\theta\,u\le d^\lambda_\phi(u)\le3.22\sqrt\theta\,u$, the mean probability of
$Y+1\le10/\sqrt\theta$ exceeds $.9$, and that of $Y+1\le.1/\sqrt\theta$ is below $.34$. *Uses:* A1, A20(a).

**A24 (14A). The instantaneous channel converges.** For every flux and every $\lambda>0$, on the wall and the
plane, $\Phi_t(\varrho)\to\Phi_\infty(\varrho)$ against compact tests as $\lvert t\rvert\to\infty$, for every
trace-class $\varrho$; $\Phi_\infty$ is trace non-increasing and entanglement-breaking; for a state $\varrho$ the
convergence holds in trace norm if and only if $\operatorname{Tr}\Phi_\infty(\varrho)=1$. Moreover, for sites $a,b$,
the measure $\mathbb E(\mu_a\otimes\mu_b)$ is absolutely continuous off the diagonal $E=E'$. *Uses:* A1, A4(c).

**A25 (15A). A periodic test implies a bulk tail bound (implication).** At $(\alpha,\lambda)=(1/3,1/5)$, in $\sigma$
units ($h=5$), with $w_n(E)$ and $K_n=20+\sqrt{2\log n}$ as in 15A: if for some $C,b>0$ and all dyadic $n\ge8$
$\int_{-K_n}^{K_n}\mathbb P\{\max_{\lvert x\rvert_\infty\ge n}\lvert w_n(E)_x\rvert>n^{-14}\}\,dE\le Cn^{-b}$, then the bulk
spectrum is almost surely pure point and, for $R\ge7$, $p=\min(1,b)$ and $n$ the largest dyadic number at most
$R+1$, $P_R(\infty)\le17n^{-6}+\dfrac{MC+10000}{1-2^{-p}}\,n^{-p}$. The hypothesis is not proved. *Uses:* A1.

**Obstruction node (rule 8).** The single-row rule A2(d), with its counterexample, should have its own row: it
replaces a statement of the report that would otherwise have been recorded as a refutation, and it was reproduced
exactly, so it may be `checked`. A19 and the zero-velocity theorem A11 are the report's other obstructions.

**On the status `checked`.** The referee reproduced by independent exact computation only A20(b) and A2(d). For A3
and A21 the author's exact programs were read and rerun; whether that meets the rule for `checked` is for the
owner. The constants of A21 were reproduced to 40 digits, not by an independent exact program.

## 8. Statements to be recorded as `open`, `conjecture` or not at all

| Statement | Status | The gap |
|---|---|---|
| For some unfiltered two-row packet at $(\alpha,\lambda)=(1/3,1/5)$ on the wall, $d_\phi(u)\ge10^{-6}u-10^3$ for all $u\ge0$ | `open` | No proof and no refutation. A10 and A11 show that the mass in $I\cup(-I)$ contributes no linear rate, so a proof would have to use energies outside both intervals; A12 shows that if the bulk is localized at almost every energy the statement is false for every launch. |
| A directed majority at the benchmark: a fixed finite launch with $\liminf_t\operatorname{Tr}\mathbf 1_{X>m}\Phi^+_t(\varrho)>1/2$ at $\lambda=1/5$ | `open` | A14 needs $(r')^2+\lambda^2<\epsilon^2/2$; at $\lambda=1/5$ the only row is $\epsilon=.003$. The proved lower bound at the benchmark is $e^{-12000}$ (A15). |
| Localized bulk intervals cover almost every energy at $(1/3,1/5)$ (premise of A12) | `open` | Not proved at any coupling by this report. For $\lambda\ge11.249903$ A21 bounds the displacement directly. |
| The estimate (15.1) (premise of A25) | `conjecture` | Nothing in the report bears on it; no finite computation was done. |
| $\alpha=1/3$, $.206<\lambda<11.249903$: is there a conducting interval, a single threshold, monotonicity | `open` | Neither A3 nor A21 applies. The report asserts nothing here. |
| Rates: an onset time for the liminf in A9, A10, A14, A16(a); a rate in the limits of A22(c), (d); a rate in A24 | `open` | The proofs use Pearson's theorem, the mean ergodic theorem, EGS and a compactness argument; none gives a rate. Only A18(c) has an explicit error bound, (9.5). |
| Edge integers of magnitude larger than one | not asserted | A18 is stated for magnitude one. |
| The odds of §16 | not recorded | Opinions of the author. |
| The sampled film at $\alpha=1/16$, $\lambda=.3$ | `numerics`, outside this report | The report says its estimates do not cover it; 13A is a joint limit $\theta\le10^{-40}$, $\lambda\le\theta^{5/4}/10$. |
| "Inputs confined to the boundary row give only field-even drift" | false | Counterexample in R1; replaced by A2(d). |

## 9. Second round

Not needed. The false sentence is replaced by a proved statement (R1); R2 and R3 are statements of results whose
proofs are already in the report; R4 and R5 are edits of wording and attribution that the transcriber can apply.

If the author revises the report anyway, three things would strengthen the record without changing a verdict:
an acknowledgement of R1 in §2 and in summary item 5; the attributions of §6; and a second, independently written
exact program for the two scalar certificates (3A and 11A), since at present each rests on one implementation,
read and rerun by the referee and probed only in floating point.
