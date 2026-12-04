# M29 · Stochastic integral for disorder-averaged escape

## 1. Method in one paragraph

Kurečić and Osborne represent quenched Gaussian evolution as an average over independent, pinned Brownian paths. Applying their formula to the ket and bra together gives an explicitly completely positive, trace-preserving leading channel. Here its dephasing grows quadratically with the target time. Averaging the bridge insertions produces a series around that channel. I implemented its first two nonzero corrections, checked higher orders by two other calculations, and derived an interpolation whose endpoint gives access to uniform disorder. The low-order series badly underestimates long-time escape from extended boxes. Direct evaluation of its endpoint recovers much of the missing probability at the cost of disorder integration. Equation numbers below refer to the full 2018 arXiv version, including its supplement. The publisher identifies the 2023 journal article; its full text required access. Ivana Kurečić and Tobias J. Osborne, *Stochastic Integral Representation for the Dynamics of Disordered Systems*, Phys. Rev. A **107**, 042213 (2023). [Paper and supplement](https://arxiv.org/abs/1809.04341) · [Journal record](https://doi.org/10.1103/PhysRevA.107.042213).

## 2. What is computed exactly and what is approximated

**Gaussian identity.** Write $C_j X=[|j\rangle\langle j|,X]$, $P X=\mathrm{diag}(X)$, $Q=1-P$, $A=-it[H_0,\cdot]$, $\sigma^2=W^2/12$, and $b=\sigma^2t^2$. Then $\sum_j C_j^2=2Q$. Equations (4), (19)–(26) and the doubled generator in (39) give a time-ordered exponential over $0\le s\le1$ with drift $K=A-bQ$ and real insertions $\sqrt b\,C_j\,dz_j$. Here $z_j(0)=z_j(1)=0$, with increment covariance $(\delta(s-u)-1)\,ds\,du$. The drift shown is for the exponential slices (18), equivalently Stratonovich ordering. In the Itô equation (23) the quadratic variation cancels the $-bQ$ drift. The overall sign of the real bridge field can be reversed by symmetry. Keeping **the same disorder on both legs** is essential. The observable is the sum of the resulting diagonal outside the square, with initial density $|0\rangle\langle0|$.

**Leading term.** Equations (30), (31), (39) give $e^{A-bQ}$. At fixed target time its generator in $s$ is Lindblad, with site jumps $\sqrt b\,|j\rangle\langle j|$. Equivalently there are Poisson position measurements of rate $b$ during a unit interval of clean evolution. The family in physical $t$ has no constant scattering rate. After Fourier transforming the lattice diagonal, a clean flight of fractional duration $s$ has characteristic function $J_0(as)J_0(cs)$ with $(a,c)=4t(\sin(q_x/2),\sin(q_y/2))$. Renewal at the first measurement gives the Laplace transform $g/(1-bg)$, where $g=(2/\pi)R_F(0,(z+b)^2+(a-c)^2,(z+b)^2+(a+c)^2)$ and $R_F$ is Carlson's symmetric elliptic integral. Invert on a vertical line with Euler-averaged Fourier sums and integrate external momentum against the two box Dirichlet kernels. The zero mode conserves mass. Very small numerical values can have either sign.

**Bridge orders and uniform extension.** Multiply the bridge field by $\lambda$, holding $K$ fixed. For hopping paths in the doubled lattice let $m_j=\int_0^1(1_{x(s)=j}-1_{y(s)=j})ds$ and $f=\int_0^1 1_{x(s)\ne y(s)}ds$. The Gaussian influence along this pair is
$$
e^{-bf}\exp\{\lambda^2 b(f-\tfrac12\sum_j m_j^2)\}.
$$
This follows by integrating the real bridge against the deterministic occupation difference of that path. The exponential hopping series is absolutely summable for finite $t$. Alternatively the **same** influence is obtained by drawing a static $V$ and exponentiating $A-(1-\lambda^2)bQ-i\lambda t[V,\cdot]$, then averaging. This interpolation and the evaluations below are this worker's extensions. For uniform $V$, its path influence is $e^{-(1-\lambda^2)bf}\prod_j\mathrm{sinc}(\lambda Wt m_j/2)$, with $\mathrm{sinc}(x)=\sin(x)/x$. This agrees at leading and first-pair order and gives the exact uniform channel at $\lambda=1$. The fourth cumulant first contributes $-b^2\sum_j m_j^4/20$ inside the order-$\lambda^4$ coefficient after factoring $e^{-bf}$. Footnote [24] of the preprint mentions divisible laws. The uniform characteristic function has real zeros, which preclude infinite divisibility and the corresponding Lévy-process construction. No uniform Brownian-bridge identity is assumed.

**Numerical insertions.** With $G=(z-K)^{-1}$ the coefficient at $\lambda^2$ is
$$G\,bQ\,G-b\sum_jG C_jG C_jG.$$
The positive contact and the negative nonlocal term are both required by Eq. (29), as illustrated by Eq. (118). For each external momentum $q$, let $d_p=[z+b+it(E_p-E_{p-q})]^{-1}$, $E_p=-2(\cos p_x+\cos p_y)$. The resolvent on an input $h(p)$ is $d_p[h(p)+b\langle dh\rangle/(1-b\langle d\rangle)]$. Fourier site insertions send $q$ to $q+k$ and replace $h(p)$ by $h(p-k)-h(p)$. Applying these operations computes the contact, all three placements of a contact among a pair of insertions, and all three Wick pairings of four insertions. The all-equal-site fourth cumulant for uniform disorder adds an integral over three independent momenta. Paired and fourth-order quadratures have explicit mesh checks. These are numerical indicators. The leading term reproduces the full channel through $t^2$, and the disorder expansion through $W^1$ (the linear term vanishes). The first correction restores the full $W^2$ coefficient at arbitrary fixed $t$, and also the vanishing cubic coefficient. For a diagonal initial site and box radius $R$, escape needs at least $2(R+1)$ total hops. The leading term consequently agrees through $t^{2(R+1)+1}$, and the first-pair result through $t^{2(R+1)+3}$. At $R=0$ the two-hop $\sigma^2t^4$ coefficient is $-4/3$ at leading order and $-2/3$ for the exact channel.

**Independent evaluations.** One million conditioned relative-coordinate walks per short time integrate ordered dwell times on the unit simplex. Given $h$ even, two independent balanced sign sequences generate a square-lattice bridge in rotated coordinates. Assign each step equiprobably to ket or bra, and retain the sign $(-1)^{h/2+n_{\rm bra}}$. The length law is proportional to $(2t)^h h!/[(h/2)!]^4$ through $h=80$. The omitted absolute mass is bounded by $\sum_{h>80}(8t)^h/h!$. Each sample evaluates successive Gaussian insertion coefficients, the uniform fourth correction, and the exact residual on the same pair of paths. A two-site Bloch calculation independently propagates the coefficient hierarchy through twenty powers of $\lambda$ and compares it to a direct continuous Gaussian integral. Direct Gaussian bridge simulations use Eq. (19) to pin discrete increments, two half kinetic steps around the diagonal slice, and nested time meshes. The small square stores the full doubled state. On the larger square an independent Gaussian phase field integrates $e^{-bQ\,ds}$ in expectation, allowing a pair of wavefunctions to replace the full density. Each trajectory uses the same phase field on both legs and opposite real bridge factors.

**Static endpoint.** At $\lambda=1$ the residual white dephasing vanishes. We integrate the exact static channel using three nested Dirichlet half-widths $16,32,86$, estimating the small-volume mean and the two coupled corrections. For iid sampling the batches for different levels are independent. Uniform counts are $4096,512,128$, Gaussian counts $512,96,32$. A separate fixed cubature uses a digitally shifted Sobol rule on the nearest 1024 coordinates and a shifted rank-one lattice on the others, with half-size and full-size estimates. Fixed shifts, sizes and seeds preceded the comparison. The earlier reference approximations were already quoted in the task. This endpoint recovers ordinary quenched propagation; counting it as a new low-order localization theory would misattribute its accuracy. Gaussian controls also use the shared library's potential sampler, initial state, Chebyshev moment and reconstruction routines directly. Sample-specific finite-volume spectral radii, or checked bounds on them, avoid assuming globally bounded Gaussian potentials.

## 3. Error control

**Bridge remainder, derived here.** By Cauchy–Schwarz, $0\le D=b(f-\sum_j m_j^2/2)\le bf\le b$. On each Gaussian path pair the exact remainder after $n$ pairs is $e^{-bf+D}\Pr\{\mathrm{Poisson}(D)>n\}$, bounded by $\Pr\{\mathrm{Poisson}(b)>n\}$. This proves absolute convergence for this observable on the infinite lattice. The sum of absolute kinetic weights terminating in the box is
$$S_{\rm in}=\Big[\sum_{|k|\le R} I_k(2t)^2\Big]^2,\qquad S_{\rm out}=I_0(4t)^2-S_{\rm in}.$$
Every coefficient after the leading one has zero trace, so the exact scalar truncation error is at most $\min(S_{\rm in},S_{\rm out})\Pr\{\mathrm{Poisson}(b)>n\}$. The termwise absolute sum loses kinetic sign cancellation. The preprint discusses convergence after Eq. (31); it supplies no usable numerical tail for this observable. For uniform disorder the interpolated characteristic function is entire in $u=\lambda^2$ by symmetry. On $|u|=r>1$ it is bounded by $\exp[b(r-1)+Wt\sqrt r]$ using $\sum|m_j|\le2$. Cauchy's inequality gives a uniform remainder majorant after $u^n$ of this bound times $r^{-n}/(r-1)$ and the same absolute walk mass. The tabulated Poisson orders are Gaussian only.

Sufficient numbers of **pairs**, obtained with the scalar Poisson Chernoff inequality. They are conservative upper estimates of the work needed for the analytic truncation, before numerical integration.

| W | R | t | Error ≤ 0.01 | Error ≤ 0.001 |
|---|---|---|---|---|
| 1 | 0 | 0.25 | 0 | 1 |
| 4 | 0 | 1 | 8 | 9 |
| 4 | 3 | 4 | 66 | 68 |
| 8 | 3 | 64 | 26718 | 26729 |
| 8 | 10 | 64 | 26723 | 26735 |
| 16 | 3 | 64 | 96962 | 96984 |
| 16 | 0 | 64 | 96925 | 96947 |
| 4 | 10 | 64 | 7981 | 7987 |

**Enclosed short-time calculation.** At $R=0$ retain every free hopping path and replace the disorder weight of just the two-hop escape paths by its $n$-pair polynomial. Their correction to the free escape is $8t^2\int_0^1(1-d)[e^{-bd}\sum_{j=0}^n(bd(1-d))^j/j!-1]\,dd$. The omitted two-hop correction is at most $4t^2\Pr\{\mathrm{Poisson}(b/4)>n\}$. All remaining outside paths have absolute mass $S_{\rm out}-4t^2$ and their Gaussian influence lies in $[e^{-b},1]$. These bounds cover both the omitted fluctuations and the extra hopping approximation. Evaluate the polynomial integrals by factorials, enclose the 48th-degree exponential expansion by its Taylor remainder, and evaluate the clean Bessels and endpoints using Arb balls. At $R>0$ the corresponding free-center bound is $S_{\rm out}(1-e^{-b})$. Only the resulting end-to-end enclosures carry a deterministic label. Fourier or Monte Carlo centers with no rounding enclosure keep empty interval fields.

Examples for Gaussian escape from the origin at $t=0.25$ with two pairs included on two-hop paths.

| W | estimate | lower | upper |
|---|---|---|---|
| 1 | 0.22411 | 0.22372245212071 | 0.22448888033845 |
| 2 | 0.22346 | 0.22193704063778 | 0.22497895851279 |
| 4 | 0.22091 | 0.21500848190536 | 0.22680568925088 |
| 8 | 0.21130 | 0.19036359514486 | 0.23223123128943 |
| 16 | 0.18024 | 0.12471417869076 | 0.23577019680023 |
**Direct enclosure of the leading and first-pair centers.** A second calculation contracts the exact site covariance on small Dirichlet squares using the orthogonal columns of a Hadamard matrix. For each sign field with commutator $C$, propagate the three Taylor blocks with diagonal $K$, immediate sources $C X_0$ and $-b C X_1$, and contact $bQ X_0$ in the last block. Averaging the last block gives Eq. (29) exactly on this square because the only required field moment is the covariance. A lattice phase change makes all blocks real. Scaling by the common denominator of $t,b$ gives integer matrix-vector Taylor coefficients. A scalar exponential tail with generator infinity norm at most $8t+b+\max(2,3b)$ encloses time truncation. For site return, the omitted absolute pair weight is the infinite positive-hopping return mass $I_0(2t)^4$ minus its Dirichlet-square counterpart, computed with the 1D path eigenvectors. Each truncated Gaussian influence has magnitude at most one. For the uniform law, add the Gaussian-to-uniform difference per pair bounded by $\min(2,b^2/4,b^2/10+b^3/24)$. This follows by telescoping the characteristic functions over sites, bounding the even cosine Taylor remainders with their alternating integral inequalities, and using $\sum_j |m_j|^k\le2$ for $k\ge2$. The standardized fourth moments are $9/5$ and $3$, and the sixth moments are $27/7$ and $15$. Sum the law discrepancy with the smaller inside/outside absolute path mass. The full enclosure includes boundary, time truncation, remaining bridge orders, decimal output and, where needed, disorder law change.

| W | t | Gaussian first-pair interval | Uniform first-pair interval |
|---|---|---|---|
| 1 | 0.25 | [0.22412507457525, 0.22414041100555] | [0.22412419439001, 0.22414129119079] |
| 2 | 0.25 | [0.22349905745787, 0.22364422964466] | [0.22348488300656, 0.22365840409597] |
| 4 | 0.25 | [0.22028069626093, 0.22241458260494] | [0.22004804984492, 0.22264722902095] |
| 1 | 0.5 | [0.65425458295964, 0.65608456805405] | [0.65414209749914, 0.65619705351455] |
| 4 | 1 | [0.00000000000000, 1.00000000000000] | [0.00000000000000, 1.00000000000000] |


**Uniform hard-cell witness from the static endpoint, derived here.** Condition on every potential except $v_0=v$. For any site $x$ put $F_x(v)=e^{itv}\langle x|U_v(t)|0\rangle$. This is bounded analytic on the upper half-plane: at $v=i\gamma$ the complement of the origin evolves with absorption $-\gamma Q_0$ where $Q_0=1-|0\rangle\langle0|$. Real-axis amplitudes have modulus at most one. The Poisson majorant for the subharmonic $\log|F_x|$ gives
$$
\mathbb E_{v\sim U}|F_x(v)|^2\ \ge\ |F_x(i\gamma)|^{2\pi(\gamma^2+W^2/4)/(W\gamma)}.
$$
Indeed, the Poisson kernel is at least $\gamma/[\pi(\gamma^2+W^2/4)]$ on the uniform interval, the log is nonpositive on the rest of the line, and Jensen converts the log mean into an arithmetic mean. One can regularize the log at zeros. Write $a(t)=F_0(i\gamma)$ and $h=Q_0H|0\rangle$, $\|h\|=2$. Duhamel gives $\|Q_0\psi(t)\|\le2/\gamma$, $|a(t)-1|\le4t/\gamma$. Taking $\gamma\to\infty$ in the preceding inequality proves $1-P_{\rm esc}\ge\exp(-8\pi t/W)$ for every box, independently of the background.

For the other endpoint choose $x=(d,0)$, $d=R+1$. The exterior component is $-i\int_0^t e^{-(\gamma+iH_Q)s}h\,a(t-s)\,ds$. In the exponential series for $H_Q$ the first surviving power is $d-1$, with one straight path of modulus one. For power $d-1+\ell$ all absolute weights are bounded by $\binom{d+\ell}{d}B^\ell$, $B=4+W/2$: mark $d$ positive-horizontal hops and sum the unmarked steps using the absolute column sum. Bounding the leading-term error by $4t/\gamma$, the truncated gamma-law tail by $e^{-\gamma t}\sum_{j<d}(\gamma t)^j/j!$, and all longer paths by a geometric generating function gives
$$
 |F_x(i\gamma)|\ge\gamma^{-d}\left[2-4t/\gamma-e^{-\gamma t}\sum_{j<d}(\gamma t)^j/j!-(1-B/\gamma)^{-d-1}\right],\qquad\gamma>B.
$$
Use positive brackets only. Arb and conservative power-of-ten rounding enclose both real endpoints; very small decimals can disappear in binary64 CSV readers. An independent weighted-coordinate bound is $P_{\rm esc}\le4\exp(4t\sinh\mu-2\mu d)$: conjugate the Hamiltonian by an exponential weight along each coordinate, bound the anti-Hermitian part by $2\sinh\mu$, and sum four tails. A second witness conditions all sites in a finite square to have $|v_j|\le\epsilon$. For $a=\min(\sqrt{P_{\rm free}},\sqrt{1-P_{\rm free}})$ choose $\epsilon=a/(4t)$ and $L$ with $8t e^{2t\sinh(1)-L}\le a/4$. Comparing both clean and disordered Dirichlet dynamics to their infinite counterparts by the weighted-strip Duhamel bound gives a full state error at most $a/2$ on the event. Both probabilities are then at least $(a/2)^2\min(1,2\epsilon/W)^{(2L+1)^2}$. These are static-Hamiltonian bounds; neither uses an ordering of successive bridge approximations.

**Endpoint confidence.** The 128 largest-volume iid uniform samples themselves give pointwise 99% intervals. The code reevaluates exactly those seeds and combines two valid inequalities with a union bound, using half the failure budget for Hoeffding and half for two-sided empirical Bernstein. The finite-square probability bias is at most $8t e^{2t\sinh\mu-(2L+1-R)\mu}$ by Duhamel across the four edges, with distance $L+1$ to the outgoing strip and $L-R$ back to the observed square. For numerical errors, Arb encloses the scalar Bessel coefficients actually used and a contour bound on their tail. In the binary64 four-neighbor recurrence each residual has norm below $10^{-13}$ provided the two input norms are at most two: the absolute stencil has operator norm at most two after scaling, and each local product/sum contributes at most the standard $\gamma_8=8u/(1-8u)$ factor, $u=2^{-53}$. This budget also covers coefficient formation and the first half-step. Chebyshev propagation of residuals costs at most $(K+1)(K+2)/2$ by $\|U_j(H/a)\|\le j+1$, verifying the assumed norms by induction. Multiply this amplitude allowance by the coefficient one-norm, include its accumulation error, and bound the box squaring/sums, continuous-to-53-bit uniform coupling and variance perturbation separately. This statement assumes ordinary IEEE arithmetic and the usual iid random-bit sampling model. The more precise multilevel standard errors and all fixed-cubature differences are indicators only. A Gaussian draw's finite square is bounded almost surely; the boundary estimate is potential independent, but no normal generator rounding certificate was used. [Empirical Bernstein inequality, Maurer and Pontil (2009)](https://arxiv.org/abs/0907.3740).

## 4. Results

The largest clean-lattice error against the Bessel solution in the independent check was 2.8e-10. On a common Gaussian realization the largest discrepancy between the C recurrence and the shared Chebyshev library was 2e-15. The smallest Choi eigenvalue across the four-site tests was 5.43e-09, and the largest trace-preservation residual was 9.21e-13. A separate four-site torus computes derivatives of the static interpolant with a block exponential and tensor-product quadrature exact through the fourth moment. Its differences from the momentum resolvents were at most 3.7e-12 for one pair and 5.3e-10 for two. These checks test the contractions and their signs independently of the square-lattice reference. The largest first-correction change on the last refinement was 0.0163 at W=1, R=10, t=64. Among the five hard cells the largest changes were 9.6e-13 for the first correction and 4.2e-06 for the second. Small reported values near the numerical floor do not resolve a relative tail.

Maximum absolute deviations across radii and strengths in each group, shown as leading / first-corrected. Short covers $t=0.25,0.5,1$. Middle covers $2,4,8,16$ for leading and $2,4$ for corrected. Long covers $32,64$ for leading and $64$ for corrected. Uniform comparison uses production means; Gaussian comparison uses our independent multilevel means. These are point-estimate comparisons.

| Law | W group | Short | Middle | Long |
|---|---|---|---|---|
| uniform | weak | 0.0089 / 0.0009 | 0.6773 / 0.0535 | 0.8915 / 0.8661 |
| uniform | mid | 0.0429 / 0.0077 | 0.7393 / 0.3441 | 0.8363 / 0.6554 |
| uniform | strong | 0.3459 / 0.1455 | 0.4577 / 0.2090 | 0.5896 / 0.5838 |
| gaussian | weak | 0.0106 / 0.0009 | 0.6778 / 0.0535 | 0.8920 / 0.8667 |
| gaussian | mid | 0.0451 / 0.0056 | 0.7328 / 0.3466 | 0.8267 / 0.6533 |
| gaussian | strong | 0.3513 / 0.1510 | 0.4728 / 0.2322 | 0.6000 / 0.5942 |

Measured Gaussian orders at $R=0$. A cell gives the first pair count whose sampled **remaining tail** satisfies $|\hat e|+2\hat{\mathrm{SE}}<0.01$ / $0.001$ among the tested orders. The test is a resolution diagnostic, not a confidence guarantee. Near-zero exterior hopping samples at large radii are better assessed with the analytic mass bound.

| W | t=0.25 | t=0.5 | t=1 | t=2 |
|---|---|---|---|---|
| 1 | 0 / 0 | 0 / 1 | 1 / 1 | 4 / 5 |
| 2 | 0 / 0 | 0 / 1 | 1 / 2 | 7 / 8 |
| 4 | 0 / 1 | 1 / 1 | 2 / 4 | >10 / >10 |
| 8 | 1 / 1 | 1 / 2 | 5 / 8 | >10 / >10 |
| 16 | 1 / 2 | 2 / 5 | >10 / >10 | >10 / >10 |

On the two-site system, exact Gaussian integration resolves high-order behavior without the walk-estimator noise. Entries after the exact column are signed errors.

| W | t | Exact | 0 pairs | 1 pair | 2 pairs | 5 pairs | 10 pairs |
|---|---|---|---|---|---|---|---|
| 1.0 | 1.0 | 0.69770 | -0.00739 | -2.8e-05 | +3.01e-07 | +7.94e-13 | -1.11e-16 |
| 4.0 | 1.0 | 0.57709 | -0.0839 | -0.00522 | +0.000563 | +6.15e-06 | +8.08e-11 |
| 4.0 | 2.0 | 0.42407 | +0.105 | +0.203 | +0.157 | +0.0227 | +0.000189 |
| 8.0 | 1.0 | 0.40031 | -0.153 | -0.0362 | +0.00153 | +0.00264 | +2.02e-05 |
| 8.0 | 2.0 | 0.26608 | -0.00468 | +0.159 | +0.245 | +0.248 | +0.1 |
| 8.0 | 4.0 | 0.32918 | -0.0659 | +0.108 | +0.212 | +0.27 | +0.107 |
| 16.0 | 2.0 | 0.15828 | -0.0735 | +0.00122 | +0.0654 | +0.195 | +0.249 |

Literal Gaussian bridge sampling. Values after ± are standard errors of the mean. Static and direct small-square columns are for identical three-by-three boundaries. The large square uses the extra white phase unraveling and is compared to the infinite-lattice Gaussian reference. Single-trajectory bridge outputs can be signed and unbounded. Very noisy sample variances can themselves be gross underestimates.

| W | t | Small static | Small bridge (64 slices) | Variance ratio | 25×25 bridge, R=0 | Gaussian reference |
|---|---|---|---|---|---|---|
| 2 | 0.5 | 0.65809 ± 0.00017 | 0.6583 ± 7.3e-05 | 0.18 | 0.64954 ± 0.00044 | 0.65020 |
| 2 | 2 | 0.35378 ± 0.0029 | 0.35589 ± 0.0041 | 2.1 | 0.9703 ± 0.0029 | 0.97127 |
| 4 | 1 | 0.94058 ± 0.0015 | 0.93847 ± 0.00054 | 0.13 | 0.94367 ± 0.0045 | 0.93965 |
| 4 | 2 | 0.62627 ± 0.0048 | 0.63629 ± 0.012 | 6.1 | 1.368 ± 0.36 | 0.95496 |
| 8 | 2 | 0.72725 ± 0.0048 | 0.78244 ± 0.027 | 31 | 2.5544e+05 ± 2.3e+05 | 0.85796 |
| 4 | 4 | 0.6967 ± 0.0048 | -1.1555 ± 1.1 | 5.3e+04 | 5.177e+06 ± 3.2e+07 | 0.97324 |

At $W=4,t=2$ the paired 64-minus-32-slice shift on the small square is -0.00087946 ± 0.0016. The three nested bridge meshes together took 44.9 times the static diagonalization time. Stochastic time-step error and trajectory variance both enter; the latter grows rapidly even on the tiny graph.

## 5. Complexity

Measured single-thread seconds, including the reported meshes at each order. Endpoint costs produce all radii at once.

| W | R | t | Leading | 1 pair | 2 pairs | MLMC | Fixed cubature |
|---|---|---|---|---|---|---|---|
| 4 | 3 | 4 | 0.33 | 20.92 | 25.22 | — | — |
| 8 | 3 | 64 | 0.13 | 9.81 | 12.33 | 24.39 | 12.31 |
| 8 | 10 | 64 | 0.13 | 9.81 | 12.33 | 24.39 | 12.31 |
| 16 | 3 | 64 | 0.11 | 5.16 | 8.22 | 16.73 | 17.78 |
| 16 | 0 | 64 | 0.11 | 5.16 | 8.22 | 16.73 | 17.78 |
| 4 | 10 | 64 | 0.16 | 4.81 | 12.28 | 13.23 | 12.45 |

The absolute walk mass rises from 128 at $t=1$ to 1.83e+05 at $t=2$ and 1.42e+219 at $t=64$. Generic signed-walk means require order mass squared divided by squared target error in the absence of further variance reduction. Analytic evaluation of the disorder influence alone cannot remove that cancellation.

The leading calculation costs $O(N_q^2 N_z)$ complex elliptic evaluations, independent of the number of grid radii apart from the final projection. One covariance pair costs $O(N_q^2 N_z N_p^2 N_k^2)$ scalar operations with $O(N_p^2)$ working storage per block. The Gaussian fourth order has two independent paired momenta and the uniform cumulant has three, giving factors $N_k^4$ and $N_k^6$. These sizes denote points per direction. External spatial resolution must cover the measured box and the spreading distribution. At fixed disorder the leading kernel eventually stops widening. This numerical advantage comes with a loss of physical accuracy. Direct paths require time refinement and variance-dependent sample counts proportional to variance divided by squared target error. The endpoint stencil uses $O(L^2)$ state and $O((4+\max|v|)t L^2)$ work per sample at fixed tail tolerance, plus box reconstruction. With $L=O(t+R)$ this recovers cubic growth in time for bounded disorder. The multilevel reduction depends on the measured variance of paired spatial differences.

## 6. Trustable regime

Last contiguous tested time through $t=4$ on which **all three radii** agree with the corresponding point means to 0.01. The results are empirical and include uncertainty in the reference.

| W | Uniform leading | Uniform 1 pair | Gaussian leading | Gaussian 1 pair |
|---|---|---|---|---|
| 1 | 1 | 4 | 1 | 4 |
| 2 | 1 | 1 | 0.5 | 1 |
| 4 | 0.25 | 1 | 0.25 | 1 |
| 8 | none | 1 | none | 0.5 |
| 16 | none | 0.25 | none | 0.25 |

Across the 90 matched uniform first-pair cells, 26 have point error above 0.01; in 7 of these the last increment is below 0.01. A last term alone cannot certify convergence. At site return the latest tested uniform first-pair certificate of total width ≤0.001, in ascending disorder order, was 0.25, 0.25, none, none, none. The earlier hopping and augmented-space certificates reach later short-time cells. The present bridge remainder adds no late-time width-0.001 certificate.

The width criterion for a deterministic enclosure is distinct from agreement between two means. At long times the uniform analytic intervals are formally two-sided but too broad to locate any of the five hard means to even one decimal place. The microscopic direct bridge estimator develops heavy tails. The static endpoint is the reliable numerical route in those cells, with the type of sampling or quadrature uncertainty stated per row.

## 7. Strengths / weaknesses / failure modes

- The leading channel is trace preserving and completely positive for every target time, with a cheap translation-invariant evaluation. Both disorder laws share its first variance correction. Higher corrections conserve trace but can yield negative or greater-than-one probabilities.
- M06's CPA plus ladder retains an energy-dependent effective medium and a two-particle vertex. M07 propagates particles on energy shells with a kinetic scattering law. Here point measurements reset position and the effective physical scattering rate is $\sigma^2t$. M08's interaction-picture TCL2 and NZ2 are correct through the second disorder order, which the leading bridge alone misses. Their resummations differ from each other and from the bridge correction.
- The absolute-value majorant discards path cancellation just as in M15. A small last term at a remote box can reflect a nearly empty approximate tail, while the actual escape is substantial. The deterministic one-site certificate and the sampling certificate answer different accuracy questions.
- The full endpoint admits inexpensive positive sampling. Its success reflects preserved static disorder and interference on each realization. The stalled spread of the leading term has a calculable dephasing origin and is a poor proxy for localization length.

## 8. Generalisation

Equations (24)–(26) allow several independent Gaussian couplings and noncommuting deterministic hopping. Tensor copies give other channel observables, spectral correlations and higher moments, with the corresponding signed sum of couplings on the copies. The proof using occupation differences applies directly to commuting diagonal disorder. On a many-body occupation lattice the same counters count occupation differences and the constants in the absolute hopping sum change. For a tensor implementation, vectorize the density as a matrix product operator, Trotter the clean nearest-neighbor bonds and apply the on-site commuting real bridge gates and dephasing gates. Track the cost of bond truncation along each bridge, whose gates can amplify earlier errors. M20 compresses an enlarged state across *spatial/disorder* cuts. Integrating out the bridge analytically leaves the local-time counters of M27 along *time* cuts. The variance and bond dimension are distinct costs. No tensor calculation or certified many-body scaling is claimed.

## 9. Open ideas

The one-site analytic continuation uses only a single exit amplitude. Optimizing a projected vector-valued analytic function or a group of conditioned sites could improve the very small deterministic deficits. A useful numerical experiment would integrate long coherent returns inside a small neighborhood before growing the bridge order; finite clusters would then need independently controlled boundary errors. Both are proposals.

## 10. Hard regime

**(a) Accuracy at finite time.** Each entry is uniform disorder, state A, $t=64$. The first two corrections below are the finite-time resolvent calculations, including the uniform fourth cumulant. The last two columns integrate the exact static endpoint with the preselected rules. Reference values are the production point estimates.

| W | R | Reference | Leading | 1 pair | 2 pairs | MLMC | Fixed cubature |
|---|---|---|---|---|---|---|---|
| 8 | 3 | 0.59137 | 0.00173 | 0.00757 | 0.01988 | 0.59209 | 0.59090 |
| 8 | 10 | 0.13249 | 1.03e-12 | 1.19e-11 | 7.96e-11 | 0.13171 | 0.13221 |
| 16 | 3 | 0.13339 | 1.09e-05 | 5.27e-05 | 0.00015 | 0.12487 | 0.12651 |
| 16 | 0 | 0.69981 | 0.30055 | 0.53835 | 0.72358 | 0.68498 | 0.68693 |
| 4 | 10 | 0.65074 | 5.88e-07 | 5.58e-06 | 2.86e-05 | 0.65119 | 0.64996 |

| W | R | Reference SE | MLMC abs. error | Cubature abs. error | Half cubature | 2-pair heat limit |
|---|---|---|---|---|---|---|
| 8 | 3 | 0.00351 | 0.00072 | 0.00047 | 0.59085 | 0.01989 |
| 8 | 10 | 0.00139 | 0.00079 | 0.00028 | 0.13141 | 7.06e-11 |
| 16 | 3 | 0.00475 | 0.00852 | 0.00688 | 0.12596 | 0.00015 |
| 16 | 0 | 0.00959 | 0.01483 | 0.01288 | 0.68522 | 0.72361 |
| 4 | 10 | 0.00096 | 0.00045 | 0.00078 | 0.64990 | 2.89e-05 |

![Bridge truncations and endpoint integration at t=64](hard-cells.png)

The leading, first and second finite-time truncations met the 0.01 point target in 0, 0 and 0 of five cells. The multilevel iid and fixed cubature endpoints met it in 4 and 4. The latter is deterministic point integration over disorder realizations, without a discrepancy bound; its result does not establish a comparable analytic closure. The production reference has only 512 draws for the strong-disorder site return. A difference of order 0.01 is comparable to its sampling resolution. No settings or subsets were selected for agreement. At W=4, R=3, t=4 the sequence is 0.07448, 0.21839, 0.37879, against the production mean 0.56250.

**(b) Certification.** Complete positivity ensures positivity of the leading output, with no variational upper or lower relation to the quenched channel. Itô isometry applies to the Wiener martingale part, while the return-to-zero bridge drift and contractions across unequal times remain. The explicit path bound proves convergence for Gaussian disorder but becomes impractical at intermediate and long times. A separate single-site argument at the uniform static endpoint does provide strictly two-sided deterministic intervals, including at the requested $W=4,R=3,t=4$ and beyond. The distinction between formal non-vacuity and predictive width matters here.

| W | R | t | Deterministic lower | Deterministic upper | 99% sampled interval |
|---|---|---|---|---|---|
| 4 | 3 | 4 | 1e-803 | 0.99999999999 | — |
| 4 | 10 | 4 | 1e-4651 | 0.13393431017248 | — |
| 16 | 0 | 8 | 1e-80 | 0.999999 | — |
| 8 | 3 | 64 | 1e-2783 | 1 − 1e-88 | [0.42088482864383, 0.72685653164762] |
| 8 | 10 | 64 | 1e-8807 | 1 − 1e-88 | [0.00000000000000, 0.26462822764461] |
| 16 | 3 | 64 | 1e-1520 | 1 − 1e-44 | [0.00000000000000, 0.28980633854080] |
| 16 | 0 | 64 | 1e-430 | 1 − 1e-44 | [0.55241272414688, 0.85838885978807] |
| 4 | 10 | 64 | 1e-15956 | 1 − 1e-175 | [0.51681557499376, 0.78342818965659] |

At the requested intermediate cell the independent rare-clean event only proves a common endpoint deficit 1e-2428. The single-site result is stronger. In the 128-sample uniform confidence runs the largest numerical probability allowance was 3.9e-06 and the largest boundary allowance was 2.1e-05.

**(c) Infinite time.** At fixed $u=\lambda^2<1$ the $b(1-u)$ damping of off-diagonals grows as $t^2$, while hopping and the static Hamiltonian in the exponent grow only as $t$. Eliminating the fast off-diagonal sector at fixed volume leaves nearest-neighbor rates $2/[\sigma^2(1-u)]$. For the leading solution the same limit follows directly by expanding the flight resolvent. Its infinite-lattice Fourier kernel is $\exp[-v(q)/(1-u)]$, with $v=4(2-\cos q_x-\cos q_y)/\sigma^2$. The first fixed-order limiting Fourier coefficients are $e^{-v}$, $-ve^{-v}$, and $(v^2/2-v)e^{-v}$. At each fixed derivative order one may expand the large-$b$ resolvent first, involving just finitely many disorder moments. These finite-order limits describe the approximants. Continuing this heat kernel to $u\uparrow1$ on the infinite lattice predicts complete escape. Taking $u=1$ before the large-time limit instead gives the full quenched spectral problem. Finite-volume Cesàro averaging recovers the M02 eigenfunction correlator and still needs an infinite-volume limit. No controlled stationary equation for the physical plateau at intermediate disorder follows.

Reproduce with `bash run.sh`. Inputs under `paper/` are read-only source material. `results.csv` contains the benchmark rows, `data/` retains paired samples, refinement diagnostics, independent checks and per-order remainder measurements. Times in a row include shared work for the corresponding batch, so they should not be summed over radii.
