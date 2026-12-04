# M10 — Sampling and quadrature for 2D Anderson escape

## 1. Method in one paragraph

For uniform site disorder and the centre-site initial state, I sample a distance-ordered vector of potentials on a Dirichlet square and propagate by a Chebyshev recurrence. A disorder-independent boundary estimate and a Bessel tail bound control the error of the finest discretisation. I compare independent Monte Carlo (MC), randomized Sobol’ and rank-1 lattice rules, coupled multilevel Monte Carlo (MLMC), an analytically centred dimer control variate, resonance stratification, and an anisotropic Smolyak quadrature. I estimate closed Sobol’ indices for nested inner groups to measure how much of the integrand variance local disorder explains.

- Wassily Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables* (1963). [Paper](https://www.tandfonline.com/doi/abs/10.1080/01621459.1963.10500830)
- Andreas Maurer and Massimiliano Pontil, *Empirical Bernstein Bounds and Sample Variance Penalization* (2009). [Paper](https://arxiv.org/abs/0907.3740)
- Art B. Owen, *Scrambled Net Variance for Integrals of Smooth Functions* (1997). [Paper](https://doi.org/10.1214/aos/1031594731)
- R. Cranley and T. N. L. Patterson, *Randomization of Number Theoretic Methods for Multiple Integration* (1976). [Paper](https://doi.org/10.1137/0713071)
- Michael B. Giles, *Multilevel Monte Carlo Path Simulation* (2008). [Paper](https://doi.org/10.1287/opre.1070.0496)
- Frances Y. Kuo, Christoph Schwab, and Ian H. Sloan, *Quasi-Monte Carlo Finite Element Methods for Elliptic PDEs with Random Coefficients* (2012). [Paper](https://doi.org/10.1137/110845537)
- Hans-Joachim Bungartz and Michael Griebel, *Sparse Grids* (2004). [Paper](https://users.cms.caltech.edu/~hou/papers/Sparse_grids_survey.pdf)

## 2. What is computed exactly and what is approximated

Let $f(v)=1-\|P_R e^{-itH(v)}\delta_0\|^2$. The computed $f_L$ replaces $H$ by its Dirichlet restriction to $\Lambda_L$, replaces the propagator by a degree-$K$ Chebyshev series, rounds in binary64, and clips the result to $[0,1]$. The scale is $a=4+W/2$, the absolute tail target is $10^{-11}$ on the state, and $L$ is the smallest radius meeting the spatial probability tolerance $10^{-8}$ under the bound in §3. Every method except Smolyak samples or telescopes the same finest $f_L$. Before rounding and clipping the escape integrand is a polynomial of total degree at most $2K$.

- **Randomized QMC.** Order coordinates by Manhattan distance, with lexicographic ties. Each experiment has 16 independently randomized replicates. Sobol’ uses SciPy's 52-bit linear matrix scramble plus digital shift on the first $\min(d,8192)$ coordinates and independent uniform draws on the remaining coordinates per point. Lattice uses an independent uniform shift of a rank-1 rule across all $d$ coordinates. Its generating vector has an odd component in each dimension and is constructed component by component for the first 32 dimensions using a product Bernoulli kernel with weights $(1+|x|_1)^{-2}$. The remaining components are fixed random odd integers. Bit reversal of the point index gives nested dyadic prefixes. [SciPy Sobol’ documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.qmc.Sobol.html)
- **Pick-freeze.** For independent $A,B$, replace the first $g$ coordinates of $B$ by those of $A$. The closed index for that inner group is $1-E[(f(A)-f(A_{1:g},B_{g+1:d}))^2]/(2\operatorname{Var}f)$. Its complement is the total index for all outer coordinates together. I estimate these indices with 192 pairs and a delete-one-block jackknife over 12 blocks.
- **MLMC.** Independently sample $f_{L_0}$ and each $f_{L_j}-f_{L_{j-1}}$, using common potentials on shared sites within a pair. The expectations telescope exactly for the computed finest observable. Sample counts use a separate pilot of 32 evaluations per level and allocation proportional to $\sqrt{V_j/C_j}$. I run two allocations, matching the MC budget in lattice-site updates and in Hamiltonian applications respectively. Production counts are between 32 and 25,000 per level. All levels use the same $K$.
- **Dimer control.** Average $4/(4+(v_j-v_0)^2)$ over the four neighbours to form $g$, a measure of mixing motivated by the two-site Hamiltonian. Since each gap has a triangular density, $E g=4\arctan(W/2)/W-4\log(1+W^2/4)/W^2$. The production variable is $f_L-\beta(g-Eg)$, with $\beta$ fit on a separate pilot. Both pilot and production are charged to the work.
- **Stratification.** Split on whether at least one of the four gaps has magnitude at most 1. Draw equal numbers in the two strata, rejecting only the five local coordinates before drawing the rest. The probability of no resonance for $W\ge2$ is $(1-2/W)^5+\tfrac25[(1-1/W)^5-(1-2/W)^5]$, by conditioning on $v_0$ and integrating the probability that all four neighbours lie outside its resonance window.
- **Smolyak.** Freeze all but the first 5, 13, or 25 coordinates at their mean, giving complete Manhattan shells. Use differences of nested Clenshaw–Curtis rules for the uniform measure. The centre and first shell have index weight 1, the second weight 2, and the third weight 3. A budget $q$ retains multi-indices with weighted sum at most $q$, with the one-point midpoint rule at index zero.

## 3. Error control

**Finite spatial restriction.** Conjugating by $e^{sX}$, with $X$ a coordinate operator or its negative, changes only the two hops along that coordinate. The imaginary part of the conjugated Hamiltonian has norm at most $2\sinh s$. Propagation across a separation $d$ along one coordinate, between arbitrary transverse projections, therefore has norm at most $\exp(2t\sinh s-sd)$. One can prove this in arbitrary finite boxes and pass to the strong limit. Apply Duhamel to the full and decoupled dynamics. For each of the four faces, propagation from 0 to the external face contributes separation $L+1$, a unit-norm hopping block enters the internal face, and propagation from that face to the measurement box contributes $L-R$. Integrated over the crossing time, the amplitude error is at most $4t\exp(2t\sinh s-s(2L+1-R))$. Since both projected exact states have norm at most 1, the probability error is bounded by

$$
 b_R(L)=\min\{1,\,8t\exp(2t\sinh s-s(2L+1-R))\}.
$$

The implementation chooses $s\simeq\operatorname{arcosh}((2L+1-R)/(2t))$ when the ratio exceeds 1. Any positive $s$ gives a valid bound. This uses the hopping and the measurement box and holds for each real potential, including at the coarse levels.

**Chebyshev tail and numerical evaluation.** Cauchy's bound on the Bessel generating function on $|w|=e^s$ gives $|J_k(z)|\le e^{z\sinh s-ks}$. Summing the tail at $z=at$ bounds the state error by $2\exp(z\sinh s-(K+1)s)/(1-e^{-s})$. Arb rounds the analytic bounds outward and encloses each Bessel coefficient before conversion to binary64. For the recurrence, let $u=2^{-53}$. With input-vector norms at most 2, the absolute hopping stencil and potential have norm bounded by $a$, so the local update residual is bounded by $2^{-46}$ in 2-norm. In particular, expanding products and sums with at most eight relative rounding factors gives $\gamma_8(2\|w\|+\|w_{\rm older}\|)<54u$, with $\gamma_m=mu/(1-mu)$. Absolute subnormal errors are below the slack in $2^{-46}$ even at the largest working dimension. For the initial multiplication the bound holds with only the first vector. The polynomials of the second kind satisfy $\|U_j(H/a)\|\le j+1$, so the recurrence error at index $k$ is at most $2^{-46}k(k+1)/2$. This is below 1 for $K\le2000$ and closes the norm induction.

The coefficient $\ell_1$ norm is at most $\sqrt{2(K+1)}$ by Parseval. The implementation uses it to sum the state-error bound, adds the enclosed coefficient conversion errors and a conservative dot-product rounding bound, and then converts amplitude error $\eta$ to probability error $(2+\eta)\eta$ plus the final square-and-sum rounding budget. Clipping is nonexpansive against the true probability. The resulting total deterministic allowances on the five main cells range from $7.9\times10^{-9}$ to $4.4\times10^{-7}$. The leading part at the largest $K$ is the recurrence roundoff bound. The close observed agreement in §4 is empirical.

**Probability statements.** The CSV intervals with confidence parameter $\delta=0.05$ are marginal under the usual independent ideal random-bit model for sampling and shifts. The implementation uses seeded pseudorandom generators. For plain MC and the held-out control values, take the minimum of Hoeffding and the two-sided Maurer–Pontil empirical Bernstein half-width with a split confidence budget. Conditional on the pilot, the control variable has range length at most $1+|\beta|$, with an allowance for evaluating and centring the proxy. At the two shortest $R=0$ times, the bound $p_{\rm esc}\le\sin^2(2t)$ follows from the norm-2 coupling block across the origin and the differential inequality for $\arcsin\sqrt{p_{\rm esc}}$. This reduces the MC range there.

For MLMC and stratification, the weighted Hoeffding bound uses the sum of squared per-sample range lengths. The competing empirical Bernstein bound uses a union bound over levels or strata, with half the confidence budget for each candidate construction. An MLMC correction lies in $[-b,b]$ for $b=\min(1,\operatorname{bias}(L_j)+\operatorname{bias}(L_{j-1}))$, since the comparison can be made against the same infinite-volume disorder. Only the finest bias is added to the interval on the telescoping mean. The stratum weights come from the analytic probabilities. For randomized QMC, the 16 independent replicate means themselves are bounded observations, so Hoeffding applies regardless of within-replicate dependence. The uninflated half-width is 0.3395. Student-$t$ half-widths from the same replicate means are approximate diagnostics. The empirical rates and gain factors have sampling uncertainty.

The CSV expands all certified intervals by $10^{-11}$ for grid and endpoint rounding. Each randomized point has a uniform marginal on its discrete grid before floating addition in the lattice rule. Coupling it to continuous uniforms changes site potentials by at most $W2^{-51}$ in supremum norm, including addition roundoff for the shifted lattice. Duhamel for a diagonal perturbation gives at most $2tW2^{-51}$ probability error. In the stratified estimator one can first couple all draws before conditioning. The stratum indicator can change only in four narrow gap strips, whose total probability is bounded by $16\cdot2^{-51}$ since each gap density in unit-cube coordinates is bounded by 1. The weighted conditioned expectations differ by at most four times the mismatch probability plus the propagation Lipschitz bound. These errors are well inside the endpoint allowance.

**Smolyak.** Budget and active-radius differences are deterministic error indicators. The remaining anchoring bias and quadrature remainder are unbounded by this experiment. Rigorous deterministic quadrature would require bounding both, for example by site-dependent mixed derivatives with controlled quadrature remainders or an exact integration of all contributing polynomial orders with certified arithmetic.

**Applicability of QMC theory.** Dimension-uniform weighted-space bounds require a mixed-derivative norm and a discretisation error constant that stay bounded as dimension grows. For a shifted rule in a weighted Sobolev space, the derivative norm has terms weighted by inverse subset weights. The rule construction also requires a convergent weighted sum over subsets. In affine random PDEs one route to compatible product-and-order-dependent weights is to bound mixed derivative growth using a summable sequence of coefficient sensitivities. The onsite terms here each have the same operator norm $W$ in unit-cube coordinates, so the direct affine-operator summability test fails. The lattice's design weights behave as $r^{-2}$ with $O(r)$ sites per Manhattan shell and are also nonsummable in the infinite-lattice limit. For this local observable, single-site derivatives at fixed $t$ decay summably with distance by insertion of the site projector in a Duhamel integral and the exponential propagation estimate. That estimate controls one derivative at a time. At fixed finite $K$ polynomial locality and the degree cutoff permit summable weights by assigning decaying positive weights and using the finite active support. The constants may grow rapidly with $K$. A useful bound uniform as $t$ grows remains open here. [Kuo–Schwab–Sloan](https://doi.org/10.1137/110845537)

## 4. Results

The four $W=0$ checks against the Bessel formula agree to $1.73\times10^{-12}$ or better. Four fixed-disorder cross-checks against the shared polynomial-local Chebyshev implementation agree to $1.06\times10^{-13}$ or better. The latter include $W=16,R=3,t=64$, with discrepancy $1.56\times10^{-14}$. See [validation.json](validation.json) for each check.

### Main cells and independent reference

The first table gives the estimates for matching initial states and disorder distributions. Each plain MC mean is within 1.6 combined estimated standard errors of the M01 mean in the reference snapshot used here. The M01 column gives standard errors and sample counts. The CSV gives the intervals from this method's own error analysis. [M01 reference snapshot source](../../reference/reference.csv)

| $(W,R,t)$ | M01 mean ± SE ($N$) | MC | Sobol’ | Lattice | MLMC, site budget | MLMC, H budget | Dimer control | Stratified |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| (2, 3, 8) | 0.90240 ± 0.00015 (12,288) | 0.90268 | 0.90280 | 0.90217 | 0.90221 | 0.90133 | 0.90301 | — |
| (4, 3, 16) | 0.82504 ± 0.00055 (4,096) | 0.82475 | 0.82414 | 0.82417 | 0.82452 | 0.83256 | 0.82505 | — |
| (8, 0, 32) | 0.93045 ± 0.00166 (2,048) | 0.92795 | 0.92883 | 0.92823 | 0.92751 | 0.93651 | 0.92799 | 0.93083 |
| (16, 0, 64) | 0.69695 ± 0.01166 (341) | 0.69084 | 0.68731 | 0.68735 | 0.68694 | 0.69291 | 0.68554 | 0.69047 |
| (16, 3, 64) | 0.13368 ± 0.00588 (341) | 0.12405 | 0.12099 | 0.12326 | 0.12501 | 0.11154 | 0.12382 | 0.12702 |

### Convergence and variance efficiency

For each QMC comparison, the number of Hamiltonian applications is identical to MC. The first three columns fit replicate standard deviation proportional to $n^{-\alpha}$ over dyadic prefixes from 8 through 256 draws in the two weak-disorder cells and through 128 in the others. They describe the measured range. The QMC variance factors use the pooled MC variance divided by $n$ and the measured variance of the $n$-point replicate means. For the other methods, the factor is the estimated variance times work for MC divided by the estimated variance times work for the method. Values above 1 favour the method. Both MLMC factors include their pilots and use the work unit shown.

| $(W,R,t)$ | MC $\alpha$ | Sobol’ $\alpha$ | Lattice $\alpha$ | Sobol’ factor | Lattice factor | Dimer factor | Strat. factor | MLMC H factor | MLMC site factor |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| (2, 3, 8) | 0.54 | 0.43 | 0.50 | 0.47 | 1.63 | 0.92 | — | 0.011 | 0.11 |
| (4, 3, 16) | 0.31 | 0.60 | 0.48 | 1.70 | 1.20 | 1.00 | — | 0.027 | 0.52 |
| (8, 0, 32) | 0.51 | 0.45 | 0.45 | 0.75 | 1.75 | 0.97 | 1.25 | 0.035 | 2.67 |
| (16, 0, 64) | 0.49 | 0.52 | 0.63 | 1.16 | 1.36 | 1.15 | 1.00 | 0.161 | 18.10 |
| (16, 3, 64) | 0.47 | 0.58 | 0.68 | 1.41 | 1.99 | 0.87 | 0.89 | 0.115 | 16.22 |

The lattice rule gives the largest QMC gain, about 2-fold in variance at $(16,3,64)$. Its fitted exponent there is 0.68. Sobol’ gains vary from a loss to a 1.7-fold reduction in variance. With 16 replicate means and only a few dyadic prefixes, these slopes and gains do not establish asymptotic rates. The control gains at most 1.15-fold including the pilot, at $(16,0,64)$. At $(16,3,64)$ its fitted coefficient is 0.00155, consistent with little predictive power from the central dimer average.

The resonance-event probabilities are 0.652 at $W=8$ and 0.403 at $W=16$. At $(16,0,64)$ the stratum means are 0.627 and 0.784, yet equal allocation gives almost the same variance as MC. At $(16,3,64)$ the means are 0.119 and 0.139, and the estimated relative standard error increases. The local resonance indicator is too coarse to isolate a large source of variance for the larger measurement box. The two QMC half-widths here are the approximate Student-$t$ diagnostics for the mean of replicates. The relative SEs use the MC mean as a common denominator.

| $(W,R,t)$ | Sobol’ diagnostic half-width | Lattice diagnostic half-width | MC relative SE | Stratified relative SE |
|---|---:|---:|---:|---:|
| (2, 3, 8) | 0.00077 | 0.00041 | 0.03% | — |
| (4, 3, 16) | 0.00093 | 0.00111 | 0.07% | — |
| (8, 0, 32) | 0.00427 | 0.00281 | 0.19% | 0.17% |
| (16, 0, 64) | 0.00979 | 0.00905 | 0.72% | 0.72% |
| (16, 3, 64) | 0.00411 | 0.00346 | 1.84% | 1.95% |

### Effective dimension and symmetries

The entries are estimated closed Sobol’ indices and jackknife SEs for the innermost sites, including the origin. Group sizes 5, 25, 113 and 313 correspond to Manhattan radii 1, 3, 7 and 12. The true closed indices are nonnegative and monotone. Finite-sample noise gives negative values and reversals in the smallest groups. At $(16,0,64)$ the 113-site group accounts for about 90% of variance, while at $(16,3,64)$ it accounts for about 65%. Thus even at strong disorder, the centre and its nearest neighbours alone explain little about escape from the larger box.

| $(W,R,t)$ | 1 site | 5 sites | 25 sites | 113 sites | 313 sites |
|---|---:|---:|---:|---:|---:|
| (2, 3, 8) | -0.002 ± 0.086 | 0.133 ± 0.062 | 0.026 ± 0.083 | 0.536 ± 0.061 | 0.914 ± 0.012 |
| (4, 3, 16) | 0.105 ± 0.056 | 0.288 ± 0.071 | 0.159 ± 0.121 | 0.443 ± 0.085 | 0.855 ± 0.020 |
| (8, 0, 32) | 0.272 ± 0.144 | 0.325 ± 0.126 | 0.312 ± 0.143 | 0.694 ± 0.060 | 0.962 ± 0.014 |
| (16, 0, 64) | 0.132 ± 0.078 | 0.315 ± 0.054 | 0.544 ± 0.055 | 0.905 ± 0.018 | 0.998 ± 0.001 |
| (16, 3, 64) | -0.019 ± 0.141 | 0.008 ± 0.137 | 0.176 ± 0.127 | 0.647 ± 0.042 | 0.984 ± 0.007 |

For the sign flip let $D|x\rangle=(-1)^{x_1+x_2}|x\rangle$. Then $DH(v)D=-H(-v)$ and the two propagated states differ by componentwise conjugation and site phases. Escape is invariant, so pairing $v$ and $-v$ duplicates the observation. Square rotations and reflections preserve the initial state, box, and hopping. Across four fixed draws per cell, the largest measured discrepancies were zero for sign flips, $4.0\times10^{-15}$ for quarter-turns, and $5.8\times10^{-15}$ for reflections.

The site-budget MLMC estimate at $(16,0,64)$ has standard error 0.00170 from independent level sample variances, versus 0.00495 for plain MC. It used 47% of the MC site work after the sample cap, giving an 18.1-fold gain in variance times work. The equal-H allocation had estimated variance about 6.2 times that of MC. At this cell the correction variances were $1.76\times10^{-2}$ for radius $4\to8$, $4.74\times10^{-4}$ for $8\to16$, and $1.72\times10^{-10}$ for $16\to32$. Corrections beyond that had estimated variances below $1.3\times10^{-27}$. The deterministic ranges are still width 2 for every difference at this time, so the resulting 95% MLMC interval is $[0,1]$. At $(16,3,64)$ the site-budget gain is 16.2-fold and the interval is again $[0,1]$.

The tested weak-disorder hierarchies pay for large, noisy early corrections. At $(2,3,8)$, the first two corrections have variance $2.84\times10^{-3}$ and $2.37\times10^{-4}$. The final correction drops to $1.74\times10^{-9}$, but this drop comes too late to make the tested hierarchy efficient. The empirical cost comparison depends on the chosen radii and on whether the stencil size enters the work unit.

### Short-time Smolyak

The 25-variable grids use 77, 441, 2,169, 9,545 and 38,617 nodes for budgets 2 through 6. The budget-5 rules with 5 and 13 active coordinates use 2,433 and 7,697 nodes. Each node uses the same $K$ Hamiltonian applications as one MC draw in its cell.

| $(W,R,t)$ | 25 variables, $q=3$ | $q=5$ | $q=6$ | Independent MC mean ± SE, $N=4096$ | M01 mean ± SE |
|---|---:|---:|---:|---:|---:|
| (4, 0, 0.25) | 0.22136061 | 0.22136064 | 0.22136064 | 0.221367 ± 0.000033 | 0.221359 ± 0.000034 |
| (4, 0, 0.5) | 0.62804349 | 0.62804864 | 0.62804857 | 0.627799 ± 0.000343 | 0.627967 ± 0.000349 |
| (4, 0, 1) | 0.93807952 | 0.93795120 | 0.93789299 | 0.937761 ± 0.000935 | 0.937097 ± 0.000949 |
| (16, 0, 0.25) | 0.18513907 | 0.18517868 | 0.18517854 | 0.185705 ± 0.000376 | 0.185401 ± 0.000534 |
| (16, 0, 0.5) | 0.39938240 | 0.41248099 | 0.41229173 | 0.411550 ± 0.001944 | 0.414144 ± 0.002661 |
| (16, 0, 1) | 0.53571412 | 0.57050341 | 0.61303881 | 0.634329 ± 0.003696 | 0.636232 ± 0.005121 |
| (4, 3, 2) | 0.25198343 | 0.25757718 | 0.25525283 | 0.200303 ± 0.000330 | 0.199839 ± 0.000328 |

At $W=4,R=0,t=0.25$, the 441-node estimate is within $3\times10^{-8}$ of the 38,617-node estimate. The equal-work MC standard error estimated from the MC sample variance is about $1.0\times10^{-4}$. At $t=0.5$ and the same $W,R$, the drift between those rules is $5.1\times10^{-6}$ versus an equal-work MC standard error near $1.0\times10^{-3}$. These grid differences measure internal agreement. The comparison with MC has limited resolution from the sampling error.

At $W=16,R=0,t=1$, the largest rule is outside the 95% MC interval $[0.62089,0.64777]$. At $W=4,R=3,t=2$, the last quadrature increment is only 0.00232 while the gap to MC is 0.05495 and the 95% MC interval is $[0.19683,0.20378]$. This is a case where moderate quadrature drift fails to account for the overall error. Adding variables from 5 to 13 at budget 5 still moves the estimate by 0.0267 for this cell.

## 5. Complexity

For large $at$ the Bessel tail choice gives $K=at+O((at)^{1/3}\log^{2/3}(at/\epsilon))$ at small amplitude tolerance $\epsilon$. The spatial bound similarly gives $L=t+R/2+O(t^{1/3}\log^{2/3}(t/\epsilon))$ while the chosen radius exceeds $R$. For one sample the stencil costs $K(2L+1)^2$ lattice-site updates and uses $O((2L+1)^2)$ working memory. Batching or holding QMC points can cost an additional $O(nd)$ memory. At large $t$ and fixed $R$, finest-volume work per sample grows approximately as $(4+W/2)t^3$. Counts of Hamiltonian applications alone omit the squared side length. All timing measurements use one thread under the prescribed priority. Setup, cache loading, scramble generation, and workstation contention matter for the fastest cells.

| $(W,R,t)$ | Order $K$ | Radius $L$ | Dimension | Site updates per solve | Total draws per MC or RQMC rule | Seconds, MC / Sobol’ / shifted lattice |
|---|---:|---:|---:|---:|---:|---:|
| (2, 3, 8) | 72 | 20 | 1,681 | 121,032 | 4,096 | 4.52 / 23.03 / 0.88 |
| (4, 3, 16) | 138 | 31 | 3,969 | 547,722 | 4,096 | 17.50 / 77.69 / 17.46 |
| (8, 0, 32) | 315 | 50 | 10,201 | 3,213,315 | 2,048 | 41.86 / 206.76 / 14.52 |
| (16, 0, 64) | 854 | 86 | 29,929 | 25,559,366 | 2,048 | 185.11 / 281.56 / 93.72 |
| (16, 3, 64) | 854 | 88 | 31,329 | 26,754,966 | 2,048 | 109.79 / 134.24 / 48.47 |

These are elapsed measurements under shared load. Lattice setup before point evaluation and common solver construction are excluded from the per-method times. Sobol’ includes each scramble. MC may incur initial JIT loading. The timing differences between methods with identical stencil work are sensitive to these effects, so the primary efficiency comparisons use measured counts. The longest timed run took 566 seconds, peak resident memory was about 0.73 GB, and the computation plus validation used about 28 CPU minutes. The budget-6 sparse solves took 3.6 to 11.4 seconds each. At $d=441$, an unweighted budget-6 Smolyak rule would have at least $2^6\binom{441}{6}$ nodes from activating six distinct endpoint coordinates, before considering higher one-dimensional levels.

For $(W,R)=(16,3)$, applying the order and radius selection rules at $t=128$ gives $(K,L)=(1644,158)$ and at $t=256$ gives $(3209,294)$. The stencil works are 6.17 and 41.6 times the $t=64$ work. Using the measured $t=64$ plain MC CPU time, 2,048 draws extrapolate to about 11 and 74 CPU minutes respectively. These are cost projections. At $t=256$ the projected order also exceeds the implementation's tested roundoff envelope.

For MC the RMS error scales as $\sqrt{V/N}$. Stratification and the held-out control change $V$ and MLMC uses the sum of level variances divided by level counts. At $(16,3,64)$, a 1% relative half-width is about 0.00124. With the measured MC variance and a normal approximation it would take roughly 27,000 draws and 23 CPU minutes at that cell. A 95% Hoeffding certificate for that half-width would take about 1.2 million draws and 17 CPU hours at the measured rate. The cost of the same accuracy at longer times also inherits the steep per-solve scaling above.

Reproduce the results in this directory with the following commands. Each numeric run sets the thread limits and priority, caps virtual memory below 2 GB, and times out before 10 minutes. The two longest cells split the randomized samplers and subsequent comparisons into sequential runs.

```bash
./run.sh validate.py
./run.sh sparse.py
for i in 0 1 2 3 4; do
    ./run.sh benchmark.py "$i" || exit
done
./run.sh benchmark.py combine
```

[results.csv](results.csv) contains the estimates and intervals. The per-cell JSON files include all prefix deviations, error diagnostics, timings, pilot and production variances, and sample counts.

## 6. Trustable regime

For the five main cells through $t=64$, the worst propagation allowance is $4.4\times10^{-7}$ and the plain MC marginal 95% half-width is at most 0.022. The two weak-disorder cells have half-width at most 0.0048. At $(16,3,64)$, the 95% interval $[0.11098,0.13713]$ corresponds to about 11% relative half-width. A 1% relative claim needs substantially more work or sharper concentration. The short $(4,0,0.25)$ MC cell has a marginal 95% half-width below $6.8\times10^{-4}$.

Randomized QMC and radius MLMC have useful empirical accuracy diagnostics. Their available rigorous intervals are much wider, especially when finest levels get only a few dozen draws. The sparse grid was empirically stable at $R=0,t\le0.5$ for the tested disorders, with weaker drift at $W=4$. Its indicators cannot certify even percent-scale accuracy at the failing $R=3,t=2$ cell. The benchmark reaches individual finite times and supplies no infinite-time estimate.

## 7. Strengths / weaknesses / failure modes

- A common propagation error budget holds for every disorder realisation, including a resonance.
- Independent randomizations, level couplings, control training, and stratification retain bounded-sample concentration when used as above.
- Strong localization can make far-boundary corrections tiny in variance. The uniform-in-disorder boundary bound only shrinks beyond the hopping cone, so the rigorous confidence intervals can be much wider than the variance estimates.
- A small MLMC pilot may miss rare, large level corrections. The range-based certification accounts for them, and the reported variance gain remains a sample estimate.
- QMC estimates from small replicate counts can fluctuate. In the hybrid Sobol’ runs, independent outer coordinates contribute an additional MC variance term $E[\operatorname{Var}(f\mid u_{1:8192})]/n$ to each replicate mean.
- A centre-neighbour resonance is a limited proxy for escape from a larger observation box. Conditioning on it can inflate variance if allocation is imbalanced relative to the stratum probabilities and variances.
- Smolyak can be sensitive to signed-weight cancellation, and a small change at one level can conceal error from higher interactions or frozen sites.

## 8. Generalisation

Bounded local observables on other finite-degree lattices can use the same sampling constructions. Spatial certification needs a propagation estimate adapted to the lattice, the state and the support of the measurement. Other disorder distributions require a suitable truncation or probabilistic spectral bound, and resonance weights change with the disorder law. In an interacting many-body system, bounded-observable concentration and coupling by disorder still apply. The cost of the quantum solve and the effective disorder dimension can grow rapidly with volume. Locality may help for short times even when simulation of a full global state is impractical.

## 9. Open ideas

- **Speculation.** Combine randomized QMC with coupled MLMC levels. Inner groups of variables may capture more of the variance of a localized coarse solve than of the finest escape integrand.
- **Speculation.** Use a pilot to skip noisy coarse levels at weak disorder. The telescope can begin at a radius that already captures most of the ballistic spread.
- **Speculation.** A sample-wise certification from the boundary wavefunction could exploit observed localization while keeping a theorem-backed bias allowance.
- **Speculation.** Conditioning on several resonant bonds that reach the observation-box boundary may help relative accuracy for strong-disorder escape at $R>0$. The conditioning probabilities and production variance would have to be checked.
