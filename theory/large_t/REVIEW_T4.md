# Second supplemental referee report

I use the node notation and the dictionary's units. The verdicts concern the passages listed in the brief, including the uses of earlier results in those passages.

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| Q1 | `qa-vacuum` (b) | CORRECT | No |
| Q2 | `qa-rank-one` (c), receiver convention for (d) | CORRECT AFTER REPAIR | Yes, specify the support function and marginal for each receiver |
| Q3 | `qa-annulus`, `qa-core-tail` | CORRECT | No |
| Q4 | `qa-kernel`, `qa-vacuum` | CORRECT | No |
| Q5 | `qa-tests` | CORRECT | No |
| C1 | `cw-chart` | CORRECT AFTER REPAIR | No, define the pole and numerator in the proof |
| C2 | `cw-window` | CORRECT AFTER REPAIR | No, repair the axial plateau bookkeeping |
| F1 | `ft-certificate` (e), `ft-enclosure` | CORRECT | No, REVIEW30 has a denominator typo |
| F2 | `ft-costs` (e) | CORRECT | No |
| F3 | `ft-costs` (d) | CORRECT | No |
| T1 | `tp-criteria` (b) | CORRECT | Yes, the finite Abel implication can return to the statement |
| T2 | `tp-shear` (b) | CORRECT | No |
| T3 | `tp-current` (d) | CORRECT | No |
| T4 | `tp-abel`, `tp-bridge`, `tp-energy`, `tp-criteria` | CORRECT | No |

## Q1. The time flag of the ordinary window

REPORT29 §3 E.2 specifies the average over the actual time and the operator $P_{\le k}\otimes I$ on the time flag. REVIEW29 §4 and accepted statement 9 give the same estimate. `d-memory` (a) supplies the common Gaussian Hilbert space and fibrewise unitary group. Its formula applies at each chosen time. The ordinary-window dilation is obtained by taking the direct integral of those fixed-time isometries.

Explicitly let $\mathcal F_s=L^2([0,s],du/s)$ for $s=\sigma T>0$, and define $V_s\psi$ in $\ell^2(\mathbb Z^2)\otimes\mathcal E\otimes\mathcal F_s$ by
\[
 (V_s\psi)(u,v)=e^{-i(u/\sigma)H(v)}\psi .
\]
Strong measurability follows from the fixed-field group and the field dilation. Every fibre maps a unit input to a unit vector, so $V_s$ is an isometry. Pair its receiver marginal with a bounded receiver operator to see that this marginal is precisely the uniform ordinary average. Multiplication by $\mathbf1_A(u)$ in $\mathcal F_s$ is the classical flag observable for a measurable time set $A$. Its probability is $|A|/s$, and the conditional receiver marginal for such an event averages the fixed-time channels over $A$. This is the sense in which time is recorded as a classical flag in (b).

The mass in (b) is exactly
\[
 \frac1s\int_0^s\big\|(I\otimes\mathsf H_{\le k})\Psi_\psi(u)\big\|^2\,du .
\]
Use $1$ below $u_0=\max(1,16k)$ and $9e^{-u/6}$ at $u\ge u_0$, since $k\le\lfloor u/16\rfloor$. Integrating gives $\min(1,(u_0+54)/s)$. This proves (b) with the fixed-time estimate of (a). The full complementary operator on $\mathcal F_s$ need not be diagonal in time. A continuous classical flag is described by the commutative multiplication algebra, or equivalently by the instrument of conditioning on time sets. No continuous diagonal trace-class density is needed, in agreement with `d-memory` (a).

The source fixes the averaged mass and permits equivalent realisations from the same labelled family, including the time fraction $z=u/s$ on $[0,1]$ and the commutative time instrument just described. It does not choose a unique Stinespring representation. The reading supplies an explicit realisation for the reported mass and adds no bound. Nor does it assert that an arbitrary complementary channel, with no specified identification of the Hermite projection, obeys this formula. The window estimate makes no use of the instantaneous antidegrader constraint in `qc-vacuum` (d).

## Q2. The receiver of the exterior and core–row tests

REPORT29 §3 B.3–4 writes $\Lambda_m$ and leaves the placement of the exterior modes implicit. REVIEW29 §4 confirms the formula for the specified mode spaces. In `qc-reduction` (b), $\mathsf s_m$ takes a test on $\mathsf R\otimes\mathsf B_m$, where $\mathsf B_m$ has the retained physical sites and one added flag. In `qa-tests`, $\mathsf s_\infty$ takes a test on the plane. In either case the free-reference support function compresses the averaged two placements to the common bond kernel.

Let $\mathscr X$ be a two-dimensional exterior mode space **in the receiver being tested**. Both placements on $\mathscr X\otimes\mathscr X$ are unconstrained by the core antisymmetric projections. For a unit Schmidt vector $\mathsf z$, the overlap of their two isometries, in Schmidt coordinates, is $\operatorname{diag}(\lambda,1-\lambda)$. Thus the top eigenvalue of the sum is $1+\lambda$. On mixed $\mathscr X$ and exterior-to-$\mathscr X$ sectors only one summand acts, so its average has norm at most $1/2$. This gives $(1+\lambda)/2$ on the rectangle and on the plane. An exterior mode in the flag direction is also allowed for the abstract finite support-function computation, as the flag is orthogonal to the core. The formulas for observed four-point entries with physical modes use retained physical sites for the rectangle, or physical sites on the plane. An entry involving the finite receiver flag in general comes from the flag block of the compressed Choi state.

The core–row calculation works on $S\oplus\mathscr X$ with the common bond kernel, irrespective of how that subspace is embedded. The remaining receiver directions contribute at most $1/2$. The symmetric-sector block in the proof has diagonals $\mathsf G_{\mathrm c},\mathsf G_{\mathrm t}$ and off-diagonal $\mathsf a_{\mathrm c}\mathsf a_{\mathrm t}/4$. The antisymmetric block is dominated after changing the sign of one basis vector, since its diagonals are smaller and the off-diagonal has the same modulus. The top eigenvalue therefore has exactly the square-root expression in (2), and dominates $1/2$ because $\mathsf G_{\mathrm t}\ge1/2$. The same sector decomposition gives (3) on the matching receiver (with the stated unused-direction qualification). The symbolic B.3 check in `scratch29/check.py` reproduces both swap-sector blocks.

Part (c) already points to $\mathsf s_\infty$ for the exterior-only test when $\mathscr X$ lies outside the rectangle. Formula (2), however, is written with $\mathsf s_m$ on that same domain. This is undefined for general exterior plane modes. A reading using physical restriction to the rectangle would also be false. Take two exterior physical sites outside $\Lambda_m$ and use the Bell vector on them. Its plane support value is $3/4$, while restricting its projector to the retained-site subspace and extending by zero on the flag gives the zero observable with support value $0$. The receiver erasure map is a channel on states and does not identify a general plane observable with an observable on the rectangle.

**Replacement for the receiver convention in (c), (d), and their proof.**

> Choose one receiver for the test. For a rectangle test take $\mathsf B_m$, $\Gamma=\Gamma_{s,m}$ and $\mathsf s=\mathsf s_m$, and take the two-dimensional physical exterior mode space $\mathscr X\subset\ell^2(\Lambda_m)\ominus\ell^2(S)$. For a plane test take $\mathsf B$, $\Gamma=\Gamma_s$ and $\mathsf s=\mathsf s_\infty$, and take $\mathscr X\subset\ell^2(\mathbb Z^2)\ominus\ell^2(S)$. Use the common bond kernel for this receiver throughout. In (c) the exterior support function equals $\mathsf s(|\mathsf z\rangle\langle\mathsf z|)=(1+\lambda)/2$ and the left side of (2) is $\mathsf s(|\mathsf z\rangle\langle\mathsf z|)$. In (d) the left side of (3) is $\mathsf s(\mathsf O)$ and $g_{ij,kl}=\langle i,\phi_j|\Gamma|k,\phi_l\rangle$. Check for the unused direction in the chosen receiver. Use these same $\Gamma$, $\mathsf s$ and the corresponding common-kernel projection in the proof.

All numerical formulas in (2) and (3) survive. The replacement makes the receiver convention explicit also for the coherent and signed tests.

## Q3. The reflection and checkerboard transfer

`qc-conditioned` (a), proof steps 1.1.1–1.1.2, supplies both identities for the row and half-plane. REPORT29 B.6 and C.1 apply them to the launch core and to the annulus. REVIEW29 §4 B.6 and §5 C.1–2 use these same symmetries. The following is the transferred step.

Let $P$ be an orthogonal receiver projection commuting with reflection $R$ in $x_1=1/2$, and satisfying $Z\overline P Z=P$ for $Z_{xx}=(-1)^{x_1+x_2}$ and conjugation in the site basis. Let $M=P_S\mathbb E[U^*PU]P_S|_{\ell^2(S)}$, with the additional independent time average for an ordinary window. The product disorder law is invariant under relabelling by $R$, and $R$ exchanges the two launches, so $M_{00}=M_{11}$ and $M_{01}=M_{10}=\overline{M_{01}}$. Field sign reversal preserves the law and satisfies $H(-v)=-ZH(v)Z$. Since $H(v)$ is real, $U(-v)=Z\overline{U(v)}Z$. It follows that $M=Z|_S\overline M Z|_S$. The two diagonal signs of $Z|_S$ are opposite, so $M_{01}=-\overline{M_{01}}$. Consequently $M=(\operatorname{Tr}M/2)I$ for either time law.

For `qa-annulus` 1.1, the shell is a real site projection, as both rectangular layers are invariant under the launch reflection. Thus $M=p_L I$ with $p_L=\operatorname{Tr}M/2$. For `qa-core-tail` 1.2 take $P=P_S$. The reference partial trace of the normalised reference-first Choi block is $M^{\mathsf T}/2=z_{\mathrm c}I/2$. The choice of the tail subspace plays no role in this scalar core calculation.

## Q4. One propagator column and the two-branch coefficient

`d-hopping` step 1.1 integrates the $n$ and $m$ ordered branch times over simplices of volume $1/(n!m!)$. In the one-branch interaction picture the hopping is $-J$ times a unitary conjugate of $A$, with $\|A\|\le4$. Bounded hopping suffices also when the diagonal operator is unbounded, as the diagonal group remains unitary. If $U^{(n)}(t;v)$ denotes the entire $n$-hop term, then for every deterministic field
\[
 \|U^{(n)}(t;v)\|\le (4J)^n\int_{0<t_1<\cdots<t_n<|t|}dt_1\cdots dt_n
      =\frac{(4a)^n}{n!}.
\]
Equivalently each of the $4^n$ oriented sequences is a translation with phases (a partial translation on a patch), of norm at most one before the simplex factor. It follows for a launch column or a unit vector, and also in the Gaussian $L^2$ norm. For total order $k$ in the two-branch channel the absolute bound sums over $n+m=k$, giving $(4a)^k\sum_{n+m=k}1/(n!m!)=(8a)^k/k!$. There is no factor two within a single column.

In REPORT29 F.1 and REVIEW29 §6 this estimate provides uniform summability for `qa-kernel` 1.1.2. In `qa-vacuum` REPORT29 E.1 and REVIEW29 §4 sum oriented sequences only after projection. For a fixed sequence even a bond superposition retains orthogonal terminal sites, so the projected bound for that sequence uses the same $4^n$ count. The cut expansion of `qa-kernel` 1.2 follows the same norm argument since the cut adjacency has maximum degree at most four. The $4a$ coefficient is valid in both uses.

## Q5. Bounded Hermitian tests on the plane

The class in `qa-tests` is exactly the class proved in REPORT29 G and REVIEW29 §3 G.1–5. REVIEW29 G.1 explicitly takes a bounded self-adjoint operator on the full reference–receiver space. If the compression to $\mathscr W$ is scalar, the common kernel forces both support-function marginals to give that scalar. The Choi state also gives it, since the finite-time transpose symmetry gives the antisymmetric bond null direction for both time laws, as used in `qc-reduction`. For a nonscalar contraction the faithful extension on $\mathscr H$ and the complex finite-site tensor tests give strict plateau slack. The interpolation step in `qa-rectangle` 1.4 is onto the allowed finite-site support. No finite-support assumption on the observable is used by this test, only that its finite-site matrix elements determine its form by density. The explicit estimate comes from the finite-site gap and the same comparison of the two laws in `qa-rectangle` (b), with the trace-duality bound for a contraction. For a bounded nonzero self-adjoint operator scale by its operator norm, apply (d), then restore the scale by positive homogeneity. The zero observable has equality. In (e) a contraction restriction is essential for weak-* compactness and is present in the statement.

The brief cites Reading (v) for the words “the report's test ranges over all Hermitian”. The current file's Reading (v) instead concerns the square of $f$ and its collar. The class issue is settled by (b), (d) and G.1 as above. The collar reading also agrees with the use of `qa-rectangle` 1.2.2–1.2.4: $\Lambda'$ is the finite grid square of $f$, and its collar is the set of sites outside it adjacent by one edge. Taking the smallest $m_f$ containing that union and then the $s$ threshold of (d) ensures the comparison square contains the entire set being conditioned on. No theorem edit is needed.

The quantitative margin in (d) has the same factors as REVIEW29 G.5. On the marked event the unnormalised restricted tensor has norm at least $w_0/2$ and its normalisation has distance at most $\zeta/w_0$ from the trial tensor $v$. The variation in the expectation of the contraction is bounded by $2\zeta/w_0\le\Delta_0/8$. Thus its support-function deficit is at least $\Delta_0/2$. Multiply this by the squared norm $w_0^2/4$, the Choi factor $1/2$ and the good-sea factor $1/2$ to obtain $\Delta_0w_0^2/32$ times the density costs of `qa-rectangle` step 1.2.4. The comparison error is at most $b_{\mathsf O}/2$ for the stated threshold, by `qa-rectangle` (b).

## C1. The deleted-root response and its pole

REPORT31 §5 step 2 writes $w'_i=c/(v_i-\zeta)$ without definitions. REVIEW31 §5.1 and REVIEW31b §4 use the conditional ratio furnished by `m-marks` (a), whose proof step 1 invokes Schur complementation. This is a fixed-energy calculation. `b-inputs` (b) uses the deleted-root response with forcing on root neighbours and the one-site root averaging. The argument for the scalar ratio in `m-marks` is independent of degree and the size of the patch. The node's literal numerator $h(\dots)$ is generally a function of $v_i$ through the neighbouring responses, and does not belong over $v_i-\zeta$.

**Replacement for the deleted-root part of the proof of step 2.**

> On the root-deleted patch let $A'=\widetilde H^{(o)}-E$, and set $q_j=h\mathbf1_{j\sim o}$, so that $A'w'=q$. Fix a deterministic real $E$. In the decomposition into site $i$ and the other sites of the root-deleted patch, write
> \[
> A'=\begin{pmatrix}v_i-E&-r^t\\-r&B\end{pmatrix},\qquad
> q=\binom{q_i}{q_{-i}},\qquad r_j=h\mathbf1_{j\sim i}\quad(j\ne i,o).
> \]
> For almost every set of conditioned potentials, $B$ is invertible: its determinant as a polynomial of those potentials has leading product of the diagonal variables with coefficient one. Empty-block terms are zero. Put $\zeta=E+r^t B^{-1}r$ and $c=q_i+r^tB^{-1}q_{-i}$. Both are independent of $v_i$. The Schur complement gives $w'_i=c/(v_i-\zeta)$ away from the single pole. If $c=0$ the conditional inequality below is trivial. Otherwise apply the pole-uniform scalar ratio in `m-marks` (a) at $s=1-1/\ell$ and $|E|\ge H_0\ge100$ to get
> \[
> \mathbb E_i|w'_i|^s\le c_E\mathbb E_i|(v_i-E)w'_i|^s,
> \qquad c_E=(2/|E|)^s+40\ell e^{-E^2/8} .
> \]
> Now use the original row equation $(v_i-E)w'_i=q_i+\sum_{j\ne i,o}r_jw'_j$ on the right, subadditivity at $0<s<1$, and the expectation over the conditioned sites. This gives
> \[
> \mathbb E|w'_i|^s\le h^s c_E\bigl(\mathbf1_{i\sim o}+\sum_{j\sim i,\ j\ne o}\mathbb E|w'_j|^s\bigr).
> \]
> Iteration has vanishing remainder when $bh^s c_E<1$, with $b=2D$. The finitely many response moments are finite by depleted expansion and the one-site fractional-moment estimate.

The high-energy walk sum then has at most $b^m$ walks of length $m$ and begins at $m=d$. On $H_0\le |E|\le\ell^3$ its geometric ratio is at most $h\ell/4$ since $h^s=eh$ and $be c_E\le\ell/4$. Thus $M$ times its energy integral is at most $4M\Theta_d\ell^4\,4^{-d}$, as claimed. The exact Schur example in the scratch check detects the distinction between the constant numerator and the row-equation right-hand side.

## C2. The coefficient in the combined plateau and time error

REPORT31 §4 step 7 prints $5\ell^{-1/6}$ as part of the combined bound. REVIEW31 §4 step 7 and REVIEW31b §5 step 1 confirm that total. The node correctly charges the omitted rows separately through spectral Cauchy–Schwarz. The attribution of the static estimate to `cw-patch` (b) alone in the final sentence of step 2.2 is wrong: part (b) estimates the retained mass and the retained rows. The total static estimate also needs part (a). With $\epsilon=\ell^{-1/6}$, `cw-patch` (a),(b) give
\[
 (1-\epsilon/4)U_d\le\mu(\mathcal R)\le\Pi\le(1+2\ell^{-1/2})U_d,
 \qquad \mu(\mathcal R^{\rm c})\le (2\ell^{-1/2}+\epsilon/4)U_d\le\epsilon U_d .
\]
Both comparisons hold at the `cw-window` onset, with $2\ell^{-1/2}\le\epsilon/4$, since $\ell^{1/3}\ge8$. Thus the static error has coefficient at most $1/4$ and the retained-row error at most $1$. The proof already has enough room for both to be charged a coefficient of $1$ each.

In `g-marked` (a) the real part of the ordinary-time average of $F_{\mathcal R^{\rm c}}\overline{F_{\rm all}}$ is precisely the omitted row sum. The two Cauchy–Schwarz estimates of `w-window` step 1 give $N\sqrt{\mu(\mathcal R^{\rm c})\Pi}$ and work with the cube rank $N$. The geometries in `cu-far` agree with (a) of `cw-window`. For its path argument, the required inequality is $|x|_1\ge d+1$ for each nonaxial landing. In the half-space this holds either because $x_1>d$, or because $x_1=d$ and there is a nonzero transverse coordinate. For cube escape, equality $|x|_1=d$ at $|x|_\infty\ge d$ would force an axial site. These are the geometric conditions used by the path sum in `cu-far` (1).

**Replacement for the final estimate in step 2.2 and the assembly in 2.4.**

> The axial plateau has absolute error at most $\max(2\ell^{-1/2},\ell^{-1/6}/4)U_d\le\ell^{-1/6}U_d$ by `cw-patch` (a) and the lower retained-mass bound of (b). The retained rows differ from $U_dV_d(\tau)/V_d(\infty)$ by at most $\ell^{-1/6}U_d$ by (b), and the omitted ordinary rows cost at most $N\sqrt{\mu(\mathcal R^{\rm c})\Pi}\le2N\ell^{-1/12}U_d$. The early-time comparison extends to $JT\le1$ with comparison volume zero by the slow-side sinc bound of `cw-patch` step 1.12.3, where $q>\ell^{-1/4}$.
>
> Sum once per axial landing, with $a=1$ or $2D$. The disjoint site projections need no disjointness of disorder events. The static nonaxial total is at most $U_d\ell^{-2}$ by `cu-far` (1) at the small-window parameters, and the spectral amplitude estimate gives the dynamic total at most $NU_d\ell^{-2}$. The projection cut comparison in step 1.1 costs at most $h^{d+1}$ for each of the static and dynamic terms. Dividing by $aU_d$ bounds the combined error by
> \[
> 2\ell^{-1/6}+2N\ell^{-1/12}+(N+1)\ell^{-2}+2h^{d+1}/U_d,
> \]
> and therefore by the displayed bound with coefficient $5$ in step 1.2.

The quarter-target tests of REVIEW31 §4 step 7 and REVIEW31b §7 apply to the larger bound as printed. No coefficient in the theorem must change.

## F1. The current norm and the fourteen upper endpoints

The file `scratch30/gram.out` has the correct value. The denominator printed in REVIEW30 (c) is smaller by a factor $10^3$. To recompute it from the frozen witness, use the unnormalised products of monic probabilists' Hermites, with squared norm $\prod_y n_y!$ for the multidegree $(n_y)$. Write the current column coefficients of `current_witness.json` as integers divided by $10^{14}$. In $J$-units the application of $1000\mathcal L$ to one source-relative key $(x,\mathbf n)$ has the following contributions, each multiplied by that key's coefficient:

- At $x+a$ for each nearest-neighbour step $a$, put $-1000$ on $\mathbf n$ and $+1000$ on the multidegree with all sites translated by $a$. These are left and right hopping in the commutator on a covariant column.
- At $x$, multiply by $2309(v_x-v_o)$ in the Hermite basis. The rule at a site is $v_y H_{n_y}(v_y)=H_{n_y+1}(v_y)+n_yH_{n_y-1}(v_y)$, including only the raising term when $n_y=0$.

This is the commutator of REPORT30 §3.3 step 1 and REVIEW30 (c). The column has finite polynomial support, so both generator actions have finite norm on it, as used in `ft-certificate` (e). The overall phase convention for the current does not affect the norm. Summing the exact integer coefficients on each output key and then summing their squares weighted by $\prod_y n_y!$ gives
\[
 \begin{split}
 \|\mathcal L b_{\mathrm{cur}}\|^2
 &=\frac{12708378028933451739607764356846392}{10^{34}}\\
 &=\frac{1588547253616681467450970544605799}{125\cdot10^{31}}.
 \end{split}
\]
The calculation in `reviewT4_scratch/check_t4.py` uses the witness directly. Independently the archived referee's `independent_current.py` reproduces the Gram triple and all eighteen rounded affine budgets, and the staged author replay verifies `moment.py` against `gram.out` and `currentpoly.py` against `currentpoly.out`.

The continuation in `ft-certificate` (e) uses the minimum of the single-vector quadratic bound $2m-m^2 A_1^2/(mA_2+12A_3)$ and the eighteen affine bounds calculated from the Gram matrix. In the actual replay `barrier.py` calls `moment.gram()` and `currentpoly.forms()` on the frozen witness for this minimum, with $m$ the mean squared absolute time on the active interval or the terminal time squared. The printed denominator of REVIEW30 is not a calculation input. The scalar replay and the independent endpoint implementation reproduced all fourteen upper endpoints, and the script compared the replay values to the node at exact $10^{-9}$ resolution. Thus all fourteen endpoints use the correct Gram data. The lower functions in `ft-enclosure` (b) derive separately from `z-finite-time` (a) and do not involve $A_2$. The numerical value and the node's statements are correct, including the explanation of the discrepancy in the remark of `ft-enclosure`.

## F2. Units in the Taylor remainder

`p-moments` (a) gives the landing gap bound $\int |g|^k,d|\mathcal D_{xo}|(g)\le[2(4h+\sqrt{2k})]^k$ for every $h>0$ and every site, in $\sigma$-units. It is an infinite-lattice bound. Here the finite square $B_{10}$ indexes the sites subtracted from the total probability one. The argument does not truncate the Hamiltonian. For $k\ge2$ even, the Taylor polynomial of cosine through degree $k-1$ is its degree $k-2$ polynomial. Its real-axis Lagrange remainder is at most $|\sigma t g|^k/k!$. The atom at zero contributes no remainder. Using $\sigma|t|=wz$ and $wh=1$ gives
\[
 (\sigma |t|)^k[2(4h+\sqrt{2k})]^k=[2z(4+w\sqrt{2k})]^k .
\]
Summing $|B_{10}|=21^2=441$ identical bounds and using $z\le T$ proves (3). This verifies REPORT30 §3.4 step 5 and REVIEW30 (g). Exact rational bounds on $\sqrt{2k}$ give the last passing thousandths $199/1000$ at $k=32$ and $250/1000$ at $k=42$. The scratch test confirms passing using upper square-root bounds and failure at the next thousandth using lower bounds. Monotonicity in $T\ge0$ proves that these are the last passing thousandths of this majorant.

## F3. The half-plane estimate in the one-site perturbation

`ft-positivity` step 1.1 is explicitly for each fixed field, each of the two axes and both signs. The half-plane compression is self-adjoint on its diagonal domain with bounded hopping. Its entrance block is the one-step partial shift from the boundary column of the preceding half-plane and has norm at most one in $J$-units. The initial condition outside distance $j\ge1$ vanishes. The Duhamel recursion used there is $n_j(u)\le\int_0^u n_{j-1}(v)\,dv$, with $n_0\le1$, and gives $n_j(u)\le u^j/j!$ independently of the field. The use of a proof step here is supported by that step with its full pointwise quantifier.

Choose a signed coordinate in which the site $y$ attains $r=|y|_\infty$. Its amplitude is bounded by the norm on that half-plane and by one. The case $r=0$ uses unitarity alone. For either real field in the one-site difference, the bounded perturbation in $J$-units is $w\Delta |y\rangle\langle y|$. The state Duhamel integrand therefore has norm at most $w|\Delta|\min(1,u^r/r!)$. Integration and the inequality $|\|P\psi\|^2-\|P\phi\|^2|\le2\|\psi-\phi\|$ for unit vectors and a projection prove
\[
 2w|\Delta|\min(z,z^{r+1}/(r+1)!).
\]
Real conjugation identifies the two signs of time for this site probability. The estimate is uniform over the intermediate fields in the finite telescoping sum. This is exactly REPORT30 §3.4 step 2.1 and REVIEW30 (g), with no averaging hypothesis needed for (d).

## T1. The finite Abel-excess criterion

REPORT33 §4 step 4 and §7 step 2 provide the frozen comparison and the exponential-time bound. REVIEW33 §(e), at the paragraph on the Abel criterion, confirms their use on the same interval and with the same cut. `tp-abel` (e) supplies the frozen upper bound at distances satisfying the finite tests of `tp-current` (c). The exact-base floor is `q-crossing` (a), which requires $d^2\ge n_{\mathrm{floor}}+1$ and $n_{\mathrm{floor}}-1\ge2k_s$. These are among the finite current tests. `q-confinement` (d), (5) applies at every fixed $W,h$ with the constants in (2) and the longitudinal box $[-d^2,d^2]\times[1,W]$. Its ordinary comparison costs $4hS\sqrt Ue^{-\beta d^2/2}$, so the node's factor $8$ is valid. Its plateau comparison costs $Ce^{-\beta d^2/8}$. The first crossing exists by `q-confinement` (e). In particular the finite criterion requires the finite tests for the frozen bound, as well as a positive denominator.

**Statement to insert in (b) after the finite cell test.**

> For the Abel alternative, let $d$ satisfy the finite tests of `tp-current` (c), let $0<f<1$, and use $S_*=e^{H_-}/h$ and the constants in (b). If $\mathsf f_2<1$ and
> \[
> \frac{e\bigl(e_d+2e^{-H_-}+\mathrm{Ex}_d\bigr)+\mathsf f_1(S_*)}{1-\mathsf f_2}<f,
> \]
> then $\sup_{0<S\le S_*} f_{W,d}(S/\sigma)<f$ and $T_f(d)>S_*/\sigma$. If (5) holds at fixed $W,h$, these conditions hold for every fixed $f\in(0,1)$ at all sufficiently large $d$.

**Replacement proof for step 1.2.4.** For $0<S\le S_*$ put $\eta=1/(2S)\ge (h/2)e^{-H_-}$. By positivity, $Q^{\mathrm A}_{\mathrm{box}}(1/(2S))=S^{-1}\int_0^\infty e^{-u/S}p_{\mathrm{box}}(u)\,du\ge e^{-1}\bar p_{\mathrm{box}}(S)$. The frozen value divided by $P_{\mathrm{box}}$ is at most $e_d+he^{-2H_-}/\eta\le e_d+2e^{-H_-}$ by `tp-abel` (e). Adding $\mathrm{Ex}_d$ bounds the true normalised Abel value. Thus $\bar p_{\mathrm{box}}(S)\le e(e_d+2e^{-H_-}+\mathrm{Ex}_d)P_{\mathrm{box}}$. The ordinary cut error is at most $\mathsf f_1(S_*)\mathsf F_{\mathrm{poly}}\le\mathsf f_1(S_*)P_{\mathrm{box}}$. The full plateau is at least $P_{\mathrm{box}}-\mathsf f_2\mathsf F_{\mathrm{poly}}\ge (1-\mathsf f_2)P_{\mathrm{box}}$. Divide to get the displayed bound uniformly through $S_*$. Strict inequality excludes a crossing throughout that interval, including at the endpoint. At fixed $W,h$, the finite tests hold eventually by `tp-current` (c), $H_-\to\infty$, and $e_d\to0$. The exact-base floor is exponential times a reciprocal polynomial, whereas the two box errors at $S_*$ are quadratic exponentials with at most an extra $O(\sqrt d)$ in their exponent. Hence $\mathsf f_1(S_*),\mathsf f_2\to0$. Hypothesis (5) now yields the asymptotic implication already recorded.

## T2. Height caps in the real shear

REPORT33 §5, immediately after (5), and REVIEW33 §(c) give the range-to-block selection and the value of $B$. Fix $m\ge k_s\ge1$ and a minimizing index $l_*\in[0,m]$. The start $i=\min(l_*,m-k_s)$ yields a permitted block $[i,i+k_s]$ containing the minimizing index, also at the two ends of the path. Since each one-step quotient norm and its inverse are at most $V_\sharp$, each unit-vector log increment lies between $-\log V_\sharp$ and $\log V_\sharp$. When the norm bound is applied to the full column matrix, the quotient and inverse inherit it by minimum-norm representatives, as in the norm estimates of `q-rate`. Thus both endpoints of the selected block are at most $\min_l\Sigma_l+k_s\log V_\sharp\le\Sigma_\sharp-\mathcal H+k_s\log V_\sharp$. Also $\Sigma_m\ge-\Sigma_\sharp$, so
\[
 \Sigma_m-\Sigma_i-\Sigma_j\ge -\Sigma_\sharp-2(\Sigma_\sharp-\mathcal H+k_s\log V_\sharp)
 =2\mathcal H-(3\Sigma_\sharp+2k_s\log V_\sharp).
\]
The union is over $m-k_s+1\le m$ possible blocks. The inputs from `q-rate` (6),(7) of the real, band-restricted shear estimate (2) apply to each block with its starting flag and the common path law. The block selection and arithmetic are correct, with no change to the power of $V_\sharp$ or to the union cost.

## T3. Diagonal width schedule

REPORT33 §9 D and REVIEW33 §(f) both specify the largest passing width cap based on the finite tests and the combined static discard. For fixed $h>0$ and integer $j\ge2$, there are finitely many widths and launch rows through $j$. For any one of these, the floor tests of `q-crossing` (a) eventually hold since the required longitudinal size is $d+O_{w,h}(1)$. The remaining inequalities in `tp-current` (c) eventually hold by the scales inherited from `q-gap` (b) and `q-crossing` (c): $H_+=O(\sqrt{d\log(d+1)})$ grows faster than $\log d$, and $H_-$ has order $\sqrt{d/\log(d+1)}$, so it also dominates $\log d$. In particular the column cap is $O(d)$ at fixed $w,h$, and the upper-side test $\mathsf V_d^{\rm col}+he^{H_-/10}\le e^{2H_-/5}$ holds eventually. The other dimension conditions are fixed cutoffs or linear in $d$. For each of these finitely many row-width pairs also $e_d^++e_d^-\to0$ by (c). Take the maximum of their eventual onsets and $j$. For all larger $d$, the candidate $j$ in the definition passes, so $j(d)\ge j$. This proves $j(d)\to\infty$. At an actual width $2\le W(d)\le j(d)$ the tests in (c) are in the defining conjunction and the combined error is at most $1/j(d)$. The proof uses an eventual threshold for each fixed finite collection and supplies no quantitative lower growth bound in $d$ for the width cap. That is the sense of “no rate” in the statement, not an impossibility assertion about future rate estimates. The schedule concerns the boxed annealed static law and requires neither full-strip confinement nor time comparisons along varying widths.

## T4. The four readings in the strip nodes

**`tp-abel`.** The readings are the quantities computed in REPORT33 §4 steps 1–2 and identified in REVIEW33 §(b). Condition on the deleted matrix and its port couplings. For real off-pole $E$, average over the landing potential first. The rank-one energy derivative is $dE_j/dv_x=|u_j(x)|^2$ by `q-rate` (a) and the one-site Schur change of variables in its proof. The factor $|u_j(x)|^2$ in $b_j^2$ cancels this derivative, leaving the normalized root square. With landing coordinate one the unnormalised root coordinate is $g_E/(v_o-\mathfrak A_E)$. Using the squared norm from the real two-port Gram matrix gives the rational root square of step 1.2, whose flat integral is $\pi|g_E|/\sqrt{\det\mathcal N_E}=\pi c(E)$. The rest of the Cauchy expectation consists of the two Gaussian densities. Pole exceptions do not affect the density. A signed-mark measure would leave a different integrand after the landing Jacobian. At $z=E+i\eta$, Plancherel for the one-sided function $\mathbf1_{u\ge0}e^{-\eta u}\langle x|e^{-iu\widetilde H}|o\rangle$ gives the integrated kernel $(\eta/\pi)|G_{ox}(z)|^2$ at exponential time rate $2\eta$. This is precisely `q-abel`'s use of `a-slab` (a), and it holds conditionally before averaging the two ports. Thus both normalisations are correct.

**`tp-bridge`.** If $\mathcal V_{E,\vartheta}$ is `q-rate`'s column operator with weight $\|\mathsf T^{[\mathsf F]}e\|^{-1+\vartheta}$, its normalized tilted column is
\[
 C_{E,\vartheta}f=\frac{\mathcal V_{E,\vartheta}(e_Ef)}{\lambda(E)e_E}.
\]
The Markov law of `tp-shear` telescopes the terminal-to-initial eigenfunction ratios and the log stretches add. Therefore $\mathcal W_\vartheta=C_{E,\vartheta}^k$ exactly. The simple leading grouped eigenvalue near tilt zero has a positive eigenfunction for real tilt by the projector estimate in `tp-bridge` step 1.2. The column commutes with the grouped projection and acts by the positive $k$-th root on its range, so the grouped log curvature is $k$ times the column log curvature. Equivalently, writing the positive leading unnormalized column eigenvalue as $\lambda_{\vartheta}(E)$, the column eigenvalue used here is $\lambda_{\vartheta}(E)/\lambda(E)$. The constant division makes the eigenvalue at zero one and leaves its log curvature unchanged. This is the normalization explicitly described by REPORT33 §6 step 2 and REVIEW33 §(d), with `q-rate` (3), (7) and the real transform of `tp-shear` as inputs.

**`tp-energy`.** `q-rate` (b) states $\lambda(E)\ge1/D_E$ at every real $E$, with $D_E=4+(|E|+W)/h$. The original band constant is $D_{\mathrm c}=4+(K_0+W)/h$ in (7) and bounds the inverse eigenvalue there. Outside the band the pointwise lower bound is $1/D_E$, or one can use the weaker common lower bound $1/[4+(K'+W)/h]$ on the enlarged compact band $K'=\max(K_0,|E|+1)$. The smoothing and minorisation estimates (5)–(7) retain the same control certificate with the Gaussian density majorants and lower bounds taken over the enlarged band. They give a finite $R_s$ and a positive splitting constant $\delta$ there. The bound (2) of `tp-energy` is valid using that enlarged $D_{\mathrm c}$, and the pointwise $D_E$ would suffice for the unshifted $\lambda(E)^{-k}$ in that expression. The analytic estimate uses the unshifted ground state and centred controls, with Gaussian density factor $e^{-w\sum v_i-kWw^2/2}$. Its derivative on $|w|\le1$ is bounded by $(|\sum v_i|+kW)e^{|\sum v_i|+kW/2}$, so the stated Gaussian integral is finite and bounds the change. The contour estimate uses the enlarged constants. REPORT33 §6 step 7 and REVIEW33 §(d) call for precisely this local enlargement. The reading gives the justified lower bound outside the original band and leaves the analyticity statement intact. The proof of the strict bound at $K_0+2$ uses the common-shift comparison in `q-rate` steps 1.9–1.10 and the high-energy upper estimate in its step 1.11, with the displayed $q_0$ of `q-crossing` (8).

**`tp-criteria`.** In REPORT33 §7 steps 1–3 and REVIEW33 §(e), $p_{\mathrm{box}}(u)$ is the expectation of the sum of landing populations of the open-box propagator, over $x\in\mathcal B_d$ with $x_1\ge d$. The same boxed annealed squared-mark plateau normalizes the cell statistic, the actual Abel probability and the landing-summed frozen density. For each gap $\Delta$ in the real finite-box expansion the multiplier of $\mathcal Y_d(\mathsf w)$ is
\[
 \mathsf w\int_0^\infty e^{-\mathsf w u}\cos(\Delta u)\,du
 =\frac{1}{1+(\Delta/\mathsf w)^2} .
\]
In particular $\mathcal Y_d(\mathsf w)=Q^{\mathrm A}_{\mathrm{box}}(\mathsf w/2)/P_{\mathrm{box}}$, which checks the conversion between a time rate and a resolvent width. Substituting $\mathsf z=e^{-u/S}$ in the moment identity gives $\mathcal Y_d((j+1)/S)/(j+1)$, as printed. The statement defines $\mathrm{Ex}_d$ correctly: subtract the normalized frozen integral of `tp-abel` (e) from the normalized actual Abel integral at the same width, take the positive part, then take the supremum for $\eta\ge(h/2)e^{-H_-}$. This is the positive part of an *integrated difference*. Its placement agrees with both sources and is what the proof in T1 uses. The shorthand “difference” in the node's Reading remark refers to the quantity inside the positive part, with the supremum specified in (5). These definitions add no hypothesis or assertion about the decay of the three errors.

## Deterministic checks and disposition

The full author replay, staged in the scratch directory, rebuilt the 60-cell forward/backward residual file byte for byte and reproduced `final.cert` byte for byte. The scalar replay and independent endpoint calculation also matched the fourteen tabulated upper endpoints. The replay used three OpenMP workers and ran at nice level 10. The independent exact calculation and the replays of the original finite-identity scripts are documented in [scratch checks](reviewT4_scratch/README.md).

The statement edits are Q2, which makes the receiver convention explicit in `qa-rank-one` (c) and (d), and T1, which admits the finite Abel-excess implication in `tp-criteria` (b) at distances satisfying the finite tests. The chart and error assembly in C1 and C2 need proof edits. The `ft` node data already use the correct denominator from `gram.out`.
