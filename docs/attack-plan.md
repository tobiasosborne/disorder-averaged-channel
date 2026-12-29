# Restart plan for the magnetic conjectures

**29 December 2026 · Planning note based on `515c7c5`.** Read the [handoff](handoff.md) for what survived the interruption. The model is the infinite square lattice $K=-A_\phi+\lambda V$, flux $\phi=2\pi/3$, iid standard Gaussian sites, $\lambda=1/5$, time $u=Jt$. The plane limit comes first. This note and the [finite tests](finite-window-tests.md) are unrefereed. The [result graph](../dag.md) is unchanged.

**Since the restart.** All three reports and the synthesis are in [Campaign 7 results](../theory/large_t/campaign7/RETURNS.md). Start with the [local second-moment equivalence](../theory/large_t/campaign7/notes/second-moment.md), the [quadratic-window bound](../theory/large_t/campaign7/notes/quadratic-clock.md), the [ordinary Fermi second moment](../theory/large_t/campaign7/notes/nested-cut.md) and its [logarithmic growth at exceptions](../theory/large_t/campaign7/notes/fermi-growth.md), the [current and transport test](../theory/large_t/campaign7/notes/current-transport.md) and the [smaller windows and first passing size](../theory/large_t/campaign7/notes/windows.md). These are unrefereed drafts. The first two supply local lower bounds at each persistent failure. There is now a direct route to full pure point spectrum if the time average of the squared displacement is $o(T)$. A bound by $C T^{5/6}$ would give the requested $D(R)=O(R^{-1/10})$. These upper estimates remain open. The rest of this note records the starting point.

**First objective.** Prove that the plateau escape $D(R)=P_R(\infty)$ tends to zero, ideally with **any positive power**. In parallel test whether zero is a regular energy. Both questions admit concrete finite-square targets. The first would settle the spectral type and the second would separate the two proposed central transitions under the Hall argument. Neither requires guessing an exponent or locating the centres.

**If there is time for just two attempts**, start with the energy sets in 1A and the forced solution in 2A. They attack the same missing upper bound from opposite directions. Add 3A next for a distinct result on the number of transitions. The first decision after each attempt is whether anything actually shrinks with scale at the benchmark.

## What we have to explain

The [north star](../NORTH_STAR.md) asks for a plateau power law with certified bounds on its exponent. The [stronger bet](../theory/large_t/campaign6/PLAN.md) says there are precisely four exceptional energies $-e_2,-e_1,e_1,e_2$, exponential dynamical localisation locally elsewhere and four unit Hall jumps. It predicts, for every fixed pair of local Hermitian probes,
$$
 R^a K_{R,sR^2}(B,A)\longrightarrow
 \sum_{i=1}^4 w_i f_i(B) f_i(A)F(D_i s),\qquad a=1/\nu\in(0,2).
$$
Here $K_{R,u}$ is the far response summed over translated detectors outside the sup-norm square. Each $f_i$ is the ordinary mean local spectral functional at the corresponding centre, normalised on a site. The proposed weights and time constants are positive, the four functionals independent and the common profile has late limit one. Rank means the bilinear rank over local probes. Predictions also include $D(R)\sim A_*R^{-a}$ and the Euclidean moment laws. These are several claims with distinct ways to fail.

| Status | Strongest useful statement | What remains |
|---|---|---|
| Recorded, [REVIEW58 §6, A9–A10 and A17](../theory/large_t/REVIEW58.md) | Three separated energy windows have net changes $c,-2c,c$ with $\lvert c\rvert\ge1$. Outside them the tail is exponentially small. Globally $D(R)\ge 3/[35000\max(R,55000)^2]$. | Even a strictly positive limiting escape is consistent with this. |
| Recorded, [A12–A15](../theory/large_t/REVIEW58.md) | Fixed-radius limits exist at individual times, $m_2(t)\to\infty$ and all shifted windows of sufficient length proportional to $R^6$ have an inverse-square floor. Full mass is equivalent to almost sure pure point spectrum and trace-norm convergence of the channel on every fixed input. | No full mass, no uniform joint limit and no sharp time exponent yet. |
| Draft, [HALL §§1–7](../theory/large_t/campaign6/synthesis/HALL.md) | Proposed signed changes $+1,-2,+1$ and improved floor $2/[125\max(R,55000)^2]$. A neighbourhood of regularity at zero would force at least four distinct exceptions. | A middle change of $-2$ at zero survives the current bounds. Additional exceptional points and intervals also remain possible. |
| Draft, [K2 Theorems 8 and 11](../theory/large_t/campaign6/proofs/K2.md) | For $R\ge10^6$ and every shifted length $L\ge e^{12000}R^2$, Theorem 8 proposes a mean floor $10^{-26}/[R^2\lceil10^4+\log(2R)\rceil]$. | The improvement is the window length. This lower bound allows much faster motion and does not determine $z=2$. |
| Draft, [M1](../theory/large_t/campaign6/proofs/M1.md) and [FACTORISATION](../theory/large_t/campaign6/synthesis/FACTORISATION.md) | M1 proposes finite **complex** resolvent limits in probability at each deterministic energy. The sharp-radius transfer would reduce all coherent probes to scalar sector responses under two precise hypotheses. | Reality and divergence at the actual centres, concentration, sector limits, positive weights and separation of the four functionals are open. |

Use the [pending transcription audit](../consolidation/audit/PENDING5.md) and A4's computer-assisted scope when importing old results. [REVIEW59](../theory/large_t/REVIEW59.md) contains the correction for coherent launches on a single wall row. Edge transport and [REPORT60](../theory/large_t/REPORT60.md) are useful context. They supply no missing bulk upper bound. All [Campaign 6](../theory/large_t/campaign6/) work remains draft, including the four partial internal reviews. The recovery saved unfinished text from 23 interrupted runs.

## Why start with an upper bound

For an energy set $I$, $D_R(I)$ counts the continuous spectral mass seen at the origin **plus** the atomic mass outside $B_R$. The annular difference $D_R(I)-D_{mR}(I)$ cancels the continuous part. This distinction prevents a topological obstruction from being mistaken for a cloud of distant eigenstates.

1. Showing $D(R)\to0$ already rules out a continuous component by A15. A rate $D(R)\le C R^{-\beta}$ with $\beta>0$ would put the lower and upper logarithmic decay exponents between $\beta$ and $2$ by A10.
2. Matching bounds $D(R)\asymp R^{-a}$ would identify the power. The stronger asymptotic $R^aD(R)\to A_*>0$ requires control of relative amplitudes across scales.
3. Full mass alone allows very slow decay. Four jumps alone say little about response rank. [A16](../theory/large_t/REVIEW58.md) and the auxiliary [rank examples](../theory/large_t/campaign6/proofs/G2.md) explain why. Their hopping differs from the benchmark.

## Proposed first round

Give each line two independent approaches. Return either a proof with constants and exact dependencies, a counterexample in the stated class, or the first inequality still missing and an explanation of what defeats it. Keep the two upper-bound approaches independent until their estimates are compared.

### 1. Shrink the set of suspect energies

Use [finite tests §§1–5](finite-window-tests.md). In a square of radius $4n$, $X_n(E)$ measures the largest core norm of a normalised solution homogeneous in the interior. Set $B=1024$, $p_n(E)=\Pr(X_n(E)>1/(Bn))$ and $H_n=\{E\in\mathcal J:p_n(E)\ge\tau\}$, with $\mathcal J$ the three windows and $\tau=10^{-7}$. The proposed estimate is
$$
 D_{4Bn+1}(I)\le W\left(\tau^{-2}\int_I p_n(E)^2\,dE+6(Bn)^{-3}|I|\right),\qquad I\subset\mathcal J .
$$
The integral is the expected overlap of two independent bad-energy sets. The proof cuts a least-norm solution across one of sixteen disjoint annuli, then controls every later enlargement. It still charges a continuous part in full.

* **Attempt A.** Along $n_j=4B^j$, put $V_j=|H_{n_j}|$. Prove $V_{j+k}\le(1-\delta)V_j$ for fixed $k,\delta>0$ eventually. Weaker success is removal of fractions with divergent sum. Start with the portion $\tau\le p_n\le2\tau$, which disappears at the next size by the proposed recursion. The end of §5 gives a sufficient estimate on the correlation of the event with the common Gaussian shift. Try to exploit the conditional law of the centred field. An absolute derivative bound of order $n$ gives only the compulsory width $c/n$.
* **Attempt B.** Work directly with two independent samples at common energy. Condition on their centred fields to obtain two independent random translations of their energy sets. Estimate overlaps by separating narrow resonances from persistent intervals. A bound on $\int_{\mathcal J} p_n^2$ along a sparse subsequence tending to zero already suffices. Identify a genuine mechanism controlling broad coincident intervals. Independence alone gives the formula for the integral.

**Decision.** If the transition layer is too thin, abandon that derivative estimate and compare several enlargements directly. The proposed method forces $V_j\gtrsim 1/n_j$ and can lose logarithms through its worst-case boundary threshold. This limits the method to upper exponents at most one.

### 2. Bypass the worst boundary condition

* **Attempt A.** Use the [MASS §1](../theory/large_t/campaign6/synthesis/MASS.md) minimum $N_n(E)$ with the origin removed, a free last layer and the hopping source from fixing the root amplitude at one. At dyadic $n$, attack $T_n=\int_{\mathcal J}\widehat{\mathbb E}(1-N_n/N_{2n})\,dE$. Aim for a strict contraction $T_{2^k n}\le(1-\delta)T_n+C n^{-\sigma}$ with explicit $k,\delta,\sigma>0$. Use orthogonal increments of the minima and the conditional Schur complement of the new rows. Control the overlap with the forced vector in place of the largest inverse norm. Even $\sum_j T_{2^j}<\infty$ would suffice for full mass.
* **Attempt B.** Pursue the capped transmission criterion of [MASS §§2–5](../theory/large_t/campaign6/synthesis/MASS.md). Average the cost of the energies still missed as the size grows. Use the actual magnetic scattering matrix with all required masks. A pass at some size for Lebesgue almost every energy would suffice. Requiring a pass at every energy conflicts with the Hall lower bound.

**Decision.** Compare results by the rate actually delivered for $D(R)$ and its energy restrictions. The draft converse in MASS Theorem 14 loses exponent. Preserve the order of limits in the alternative two-height criterion, since decay of adjacent differences alone need not control a tail.

### 3. Decide the central split and test the local response

* **Attempt A.** Attack $p_n(0)<\tau$ at just one size. The proposed implication in [§6](finite-window-tests.md) passes to HALL's stricter threshold at a larger size. The alternative in [HALL Proposition 6](../theory/large_t/campaign6/synthesis/HALL.md) is to violate a necessary central-band lower bound for an unsplit jump. Distinguish the conclusions about points from those about signed crossings. A cut index of zero, four disjoint escape sectors or a putative symmetry of the two outer bands cannot by themselves give the count.
* **Attempt B.** Attack the finite diagnostic in [§7](finite-window-tests.md) at the unknown surviving energies. Delete the origin, let $h$ be its adjacency column and minimise $1+\|v\|^2+m^2\|(K^{(o)}-e)v-h\|^2$ over vectors in the deleted $B_m$. Call the result $Z_m(e)$. For every integer $k\ge2$ seek probability above $1/10$ that $k<Z_m(e)<m/k$ at **some** $m>k^2$. The size can depend on the energy. Under M1 the test distinguishes divergence of the squared column with a real boundary value from either a finite column or positive limiting imaginary part. Formula (12) makes this a cover by finite tests without prejudging the set of centres. Independent fallback tests are [J1 Theorems 3 and 13](../theory/large_t/campaign6/proofs/J1.md), [J2 Theorem 2](../theory/large_t/campaign6/proofs/J2.md) and [FACTORISATION Theorem 14](../theory/large_t/campaign6/synthesis/FACTORISATION.md).

**Decision.** A pass at zero gives a lower count under the Hall draft. The threshold is $\tau=10^{-7}$, so direct sampling would be a poor way to seek a pass. Conversely, proving $0\in H_{n_j}$ for unbounded $j$ would contradict the proposed four nonzero centres under the same draft. Failure at a finite list of sizes is inconclusive. To exclude extra silent, compensating or extended exceptions, prove that all $H_{n_j}$ eventually fit in four intervals of arbitrarily small widths. With a central pass, a uniform four-interval cover of widths $O(n_j^{-a})$ would also give the upper power and energy tightness at exponent $a$. Merely bounding total length leaves the count open.

## What to do with a positive rate

**Match the spatial power.** For $I_R$ of width at most $H R^{-a}$ seek at least $d R^{-a}$ of the normalised finite solution's energy-integrated mass between $R$ and $mR$, as in [test (10)](finite-window-tests.md). Use a sufficiently large fixed box multiple set by the truncation error. An independent approach is the positive part of the finite entire filter in [SCALES Theorem 4](../theory/large_t/campaign6/synthesis/SCALES.md), which can furnish a lower bound before full mass. Start with one band. Repeat at each centre before claiming four positive weights. To move from comparable powers to a coefficient, seek a summable bound on successive differences of $R^aD(R)$ at dyadic sizes and prove that its oscillation within each dyadic interval tends to zero. A single ratio limit can leave slowly varying factors.

**Test the clock in both directions.** Annular mass at the predicted energy width would give lower bounds in every sufficiently long shifted quadratic window by SCALES Corollary 3. For the upper side attack the [adviser's static integral](../theory/large_t/campaign6/ADVISER.md)
$$
 I_{r,0}=\int_{\mathbb R}\sum_{x\notin B_r}
       \mathbb E|\mathbf1_{(-\infty,E]}(K)_{xo}|^2\,dE=O(r^{-a-2}).
$$
The proposed inequality $P_{3r}(u/J)\le16\pi u I_{r,0}$ would suppress an early signal on the $R^2$ scale. Combined with the all-time bound in [MOMENTS Theorem 1](../theory/large_t/campaign6/synthesis/MOMENTS.md) it would control fast tails for the second moment if $a>0$. For a leading Euclidean coefficient one still needs angular information or a radial limit in the Euclidean norm. For all high moments one needs stronger leakage control. The [H1](../theory/large_t/campaign6/proofs/H1.md) resampling discrepancy (29) is a fallback for any power improvement over ballistic growth. A time average cannot establish an instantaneous scaling function.

**Test the rank prediction.** At each actual centre require a real diagonal resolvent limit in probability and divergent inverse-square spectral integral with positive probability, the local test (L). The second input (T) is concentration of the **entire** $D_R$ within $L R^{-a}$ of the centres with outside cost $o_L(1)R^{-a}$ in the iterated limit of [test (8)](finite-window-tests.md). It already implies full mass. If both pass, [FACTORISATION Theorems 9 and 12](../theory/large_t/campaign6/synthesis/FACTORISATION.md) would reduce the problem to scalar sector profiles for every fixed pair of local probes, even at sharp radii. Then require all three checks.

1. Prove sector limits and positivity separately at the plateau and at each desired positive scaled time. Equal exponents alone do not ensure equal profiles up to dilation. Compare reflected pairs first, then compare inner and outer sectors.
2. Exhibit four probes whose matrix of [spectral functionals](../theory/large_t/campaign6/synthesis/FINGERPRINTS.md) is invertible at those energies. Try two even and two odd probes under sublattice parity. Separation on positive-measure subsets need not reach any prescribed transition.
3. Look for an antisymmetric leading mixed site/coherence response at a fixed positive time ratio, which would falsify the proposed symmetric bilinear form. If (L) fails, restrict attention to the escaping part. Test the one-leg marginals and the centred two-leg residual in [RANK (26)](../theory/large_t/campaign6/synthesis/RANK.md) for the plateau. Failure of a sufficient local condition alone leaves the far-response question open.

## Evidence and review priorities

* **What the physics suggests.** [Wan and Bhatt](https://arxiv.org/pdf/cond-mat/0104281) study flux $1/3$ after projecting to the clean middle subband. Their finite-size data support splitting at finite disorder and exhibit a tuned coincident transition. This motivates the zero test. Projecting before adding disorder removes interband mixing from the problem.
* **What the literature supplies.** [Becker and Han, Theorem 2](https://arxiv.org/pdf/2004.06189#page=3) give a discrete dynamical delocalisation result in a small-field regime with compactly supported disorder. This narrows the broad negative opening of [LIT6](../theory/large_t/LIT6_magnetic.md). It does not cover this fixed flux and Gaussian law. [Aizenman et al.](https://arxiv.org/abs/math-ph/9910022) and [Aizenman–Warzel](https://arxiv.org/abs/1412.3681) supply useful precedents for finite-volume criteria and spectral zero-one arguments respectively.
* **Where a shortcut breaks.** The [December Gaussian-smoothed preprint](https://hexagonmath.org/2612.00422v1) concerns zero field. Its [passive exterior on p. 4](https://hexagonmath.org/pdf/2612.00422v1#page=4) is complex symmetric. At this flux the port argument needs a new inequality, as [REVIEW56b](../theory/large_t/REVIEW56b.md) and [REPORT60 §13B](../theory/large_t/REPORT60.md) illustrate. Treat the preprint as a source of techniques only.

**Order of checks before relying on drafts.** First challenge the one-size estimate, the passage from exterior averages to spectral marks, and the M1 order of limits (height to zero at fixed scaled box size, then scaled size to infinity). In parallel verify K2 Theorem 8's simultaneous localiser sweep, determinant estimates and path counting. Its stronger quantile statement can wait. Then check HALL §§1–7, the moving-boundary argument in FACTORISATION and the filtered-to-unfiltered step in SCALES. One failed implication should leave the independent attempts usable.

Use the [project rules](../CLAUDE.md) and [proof contract](../theory/large_t/campaign6/briefs/COMMON.md). Require numbered proofs with constants, scope and limit orders. Keep exact small checks separate from inference. The owner selects a different model for formal refereeing. None of the restart readings or calculations confer acceptance.
