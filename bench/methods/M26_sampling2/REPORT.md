# M26_sampling2 — Certified sampling of Anderson escape

## 1. Method in one paragraph

For the lattice and centre-site state in the benchmark, I combine single-draw Chebyshev propagation with bounded-mean confidence procedures. On stored M01 draws I compare a fixed mixture of one-sided betting martingales with range, variance, binomial-tail and order-statistic intervals. I then compute the exterior probability directly and test two corridor importance mixtures, multicanonical Markov chains and fixed-level splitting. A Gauss rule integrates one site conditional on the rest. Held-out tests compare landscape proxies and cheap coarse Dirichlet dynamics. For the strongest disorder I propagate a compact square in time slabs, integrating a certified bound on the boundary flux separately for every realization.

- H. Tal-Ezer and R. Kosloff (1984), *An accurate and efficient scheme for propagating the time dependent Schrödinger equation*. [DOI](https://doi.org/10.1063/1.448136)
- I. Waudby-Smith and A. Ramdas (2024), *Estimating means of bounded random variables by betting*. [JRSS B](https://academic.oup.com/jrsssb/article/86/1/1/7043257)
- S. R. Howard, A. Ramdas, J. McAuliffe and J. Sekhon (2021), *Time-uniform, nonparametric, nonasymptotic confidence sequences*. [DOI](https://doi.org/10.1214/20-AOS1991)
- V. Bentkus (2004), *On Hoeffding’s inequalities*. [DOI](https://doi.org/10.1214/009117904000000360)
- T. W. Anderson (1969), *Confidence Limits for the Expected Value of an Arbitrary Bounded Random Variable with a Continuous Distribution Function*. [Stanford](https://statistics.stanford.edu/technical-reports/confidence-limits-expected-value-arbitrary-bounded-random-variable-continuous)
- N. Smirnov (1948), *Table for Estimating the Goodness of Fit of Empirical Distributions*. [DOI](https://doi.org/10.1214/aoms/1177730256)
- A. Maurer and M. Pontil (2009), *Empirical Bernstein Bounds and Sample Variance Penalization*. [Paper](https://arxiv.org/abs/0907.3740)
- A. K. Hartmann (2024 preprint), *Numerical Aspects of Large Deviations*. [Paper](https://arxiv.org/abs/2412.04338)
- F. Cérou and A. Guyader (2007), *Adaptive Multilevel Splitting for Rare Event Analysis*. [DOI](https://doi.org/10.1080/07362990601139628)
- M. Filoche and S. Mayboroda (2012), *Universal mechanism for Anderson and weak localization*. [DOI](https://doi.org/10.1073/pnas.1120432109)

## 2. What is computed exactly and what is approximated

The archived calculations use the stored M01 production samples, counted once and ordered by filename and original draw order. I carry their truncation and arithmetic allowances forward, and use their per-draw domain errors where applicable. These comparisons reuse their disorder and their estimates.

Fresh short and intermediate runs use the Chebyshev expansion of the static Dirichlet Hamiltonian with spectral scaling (a=4+W/2), sum the squared real and imaginary amplitudes outside the observation box, and couple rounded uniform draws to the continuous law. The local computation enforces the Manhattan forward cone of the polynomial. Its domain radius is chosen by a deterministic error test. The long-time computation uses a smaller, fixed square and advances the full compact state in slabs of width (8). The quadrature integrates squared boundary amplitudes, followed by Cauchy–Schwarz on each slab. I split the real and imaginary recurrences and rotate the boundary columns by exact sign changes and component swaps so the Gauss evaluation uses one real matrix product.

The importance proposal is half uniform. Its other half chooses one of four axial paths, then on each edge draws the child from the whole distribution with probability (3/4) and from the parent’s quartile with probability (1/4). The path lengths are 4 and 11. Under the uniform law the density ratio of a path alternative is the product of (7/4) at matched quartiles and (3/4) on the other edges. The mixture ratio includes all paths. Each probability is multiplied by the reciprocal of that ratio. The same dyadic bins are used in continuous and discrete space.

For multicanonical sampling, the inverse of smoothed pilot bin counts defines a fixed tilt over the computed escape. Refreshing independently chosen sites has a symmetric transition relative to the product disorder law. Metropolis acceptance using the tilt makes the biased law invariant. Unbiasing uses the reciprocal tilt and a ratio of sums. Splitting uses pilot-selected fixed thresholds. At each level I record the contribution from particles below the next threshold, multiply retained mass by the surviving fraction, resample survivors uniformly with replacement, and mutate them by the same uniform-reversible kernel restricted to the threshold. The fixed-level particle estimator targets the sum of those disjoint contributions and the final remainder.

For conditional averaging I integrate the centre or the site three hops along an axis, holding the rest fixed. The same stencil is evaluated independently at each Gauss node. For the landscape proxies I solve the shifted positive Dirichlet equation by Jacobi iterations on the cropped field, for both signs of the potential. The reported features are a sign-even centre value, nearest-neighbour mean, and inner-square mean. The coarse physics proxy uses the same finite time and a smaller Dirichlet domain. Its coefficient is trained on the first quarter of the paired draws and evaluated on the remainder, with an independent sample to estimate the proxy mean.

## 3. Error control

**Deterministic propagation.** For any \(u>0\), the Bessel generating function on the circle of radius \(e^u\) bounds the Chebyshev amplitude tail by \(2\exp(at\sinh u-(K+1)u)/(1-e^{-u})\). Arb encloses the discrepancy of the actual coefficients using the audited M01 DFT and alias bound. At each step the absolute stencil has operator norm at most \(a\). The inhomogeneous recurrence propagates the local rounding residual with \(\|U_j(H/a)\|\le j+1\), where \(U_j\) is the Chebyshev polynomial of the second kind. The endpoint and Gauss reductions use nonnegative square sums and outward floating-point allowances. I bound the exterior norm before squaring it. The shorter direct solves use M10’s two-leg weighted-propagation bound \(8t\exp(2t\sinh u-(2L+1-R)u)\) for the domain bias of the exact probability. The continuous-law coupling uses the diagonal-perturbation Duhamel estimate and a dyadic grid. These enclosures use the binary64 arithmetic model of the M01 audit.

The uniform support cap also uses a one-coordinate argument. Let \(q_j(t)\) be the norm on the half-plane \(x_1\ge j\). The coupling across the adjacent slices has norm one. Duhamel with the restricted unitary gives \(q_j(t)\le\int_0^t q_{j-1}(s)\,ds\) from a centre-site start. Since \(q_0\le1\), summing the probabilities in the four outer half-planes gives \(P_{\rm esc}\le 4[t^{R+1}/(R+1)!]^2\) realization by realization. I intersect it with the unit interval and the M01 hopping-series cap.

The half-plane cap has the correct leading coefficient as \(t\to0\). There is one shortest hopping path to each of the four nearest exterior sites. Diagonal disorder does not enter those amplitudes at leading order. Thus an extremely small absolute escape can still have a favorable support-to-mean ratio.

The early-time stress test sharpens the arithmetic audit for the exterior. Computed and exact Chebyshev states of degree \(k\le R\) both vanish there, so they contribute no recurrence, coefficient or dot-product roundoff to that projection. The Bessel tail still contributes. In the hopping Dyson expansion with diagonal evolution between hops, terms below \(R+1\) hops vanish in either disorder grid. For the other terms the diagonal-phase products differ by at most \(t\|\Delta V\|\) times their hopping norm bound, by telescoping over the time gaps. Thus the grid coupling on the exterior amplitude gets an additional factor at most \(\min(1,\sum_{k\ge R+1}(4t)^k/k!)\).

**Compact domain.** For the boundary hopping block \(\Gamma\), the state error is bounded by the time integral of \(\|\Gamma\psi_L(s)\|\). Since \(\|\Gamma\|^2=2\), the \(2q\)-th time derivative of its squared norm is bounded by \(2(2a)^{2q}\). I apply the M01 Arb Gauss–Legendre remainder, its exact node and weight audit, and the repeated-slab drift allowance. The integral bounds the probability error by trace distance. Bounding the projected escape norm before squaring tightens this further, with an additional continuous-grid allowance when taking that intersection. Every draw contributes an enclosure, including draws whose volume bound is large.

**Finite-sample inference.** With normalized lower and upper observations, the two tests operate on the lower values and the complements of the upper values. Outward quantization makes each a lower observation for its respective target. Each reported test receives total failure probability (0.001), divided equally between the two directions. For Hoeffding and the Maurer–Pontil empirical Bernstein test I use the sample mean and sample variance of those endpoint data. The KL test uses convex domination of the exponential moment by the Bernoulli exponential moment. Bentkus inverts (e) times the log-linearly interpolated binomial survival function. Anderson integrates one-sided empirical-CDF bands, using the exact uniform Smirnov survival sum verified by Arb and a DKW fallback. The uniform Kolmogorov radius covers discrete inputs by the quantile coupling. Arb verifies a rejecting endpoint before a root is reported. The CLT widths are diagnostics calculated from the nominal observations.

For a proposed mean \(m>0\) and any preset fraction \(c\in[0,1]\), the product of \(1-c+c\,Y_i/m\) is a nonnegative test supermartingale if the true mean of the lower observations is at most \(m\). A convex mixture over the preset fractions remains valid. It decreases with \(m\), so a rejection gives a lower endpoint. Applying the same argument to the complementary upper observations gives the upper endpoint. Ville’s inequality gives simultaneous coverage across draw prefixes within each cell, including the displayed running intersections. All CSV cells are pointwise across physical parameters. Each interval method uses its own confidence budget, so a post-hoc minimum across methods would require a multiple-testing adjustment.

The betting comparison also works pathwise. Substituting certified lower observations gives at most the wealth evaluated on the latent exact independent draws. The same holds for the complements of upper observations. This justifies improving selected numerical enclosures after inspection, even if the resulting endpoints depend on data from other draws.

The long-time primary interval uses a second betting design with a constant slope estimated from the independently seeded compact pilot and clipped at \(1/m\). The factor \(1+\min(\lambda,1/m)(Y_i-m)\) is nonnegative and decreases with \(m\). I use \(\lambda=\sqrt{2\log(2/\delta)/N_{\rm plan}}/s_{\rm pilot}\) with a small floor on the pilot standard deviation. This test remains valid over prefixes, conditional on the pilot. At the final time the fitted slope was 0.6433.

**Other estimators.** The corridor law has \(p/q\le2\) by construction, and its density ratio is enclosed on the same quartile coupling. Thus the betting and empirical Bernstein certificates apply with twice the support cap. A squeeze-only proposal could leave some disorder with zero proposal density. The chain and splitting comparisons use independent replicate spreads as exploratory diagnostics. Finite-chain mixing is unchecked, and the variance estimates for splits can be sensitive to shared ancestry. The Gauss probability remainder uses \(|\partial_v^m P_{\rm esc}|\le(2t)^m\), obtained from time-ordered rank-one insertions and the product rule. Arb encloses the node and weight errors and the direct solver encloses each node’s probability. The control residual and its calibration each receive half the failure budget, for a joint 99.9% pointwise control interval. The proxy computation defines a bounded function of the random grid, so centering that same function suffices. The analysis assumes independent ideal random bits and uses seeded pseudorandom draws in the implementation.

## 4. Results

**Independent validation.** The Bessel outside probability uses a positive one-dimensional tail sum and \(P_{\rm esc}=s(2-s)\). The cancellation at these times comes from rounding the inside mass near one. The largest observed change from expanding the disordered Dirichlet square in the validation set was 1.39e-17. The rotated real compact integrator and the original complex integrator agreed within 0 in escape on the paired validation field.

| t | Direct exterior | Subtraction | Bessel value | Direct relative error |
|---|---|---|---|---|
| 0.25 | 1.412839e-28 | -1.110223e-15 | 1.412839e-28 | 5.91e-12 |
| 0.5 | 5.750894e-22 | 8.881784e-16 | 5.750894e-22 | 8.02e-12 |
| 1 | 2.138922e-15 | 3.108624e-15 | 2.138922e-15 | 2.08e-13 |
| 2 | 5.519453e-09 | 5.519452e-09 | 5.519453e-09 | 4.5e-12 |
| 4 | 0.003036343 | 0.003036343 | 0.003036343 | 1.89e-15 |

**Certificate comparison on identical M01 draws.** The intervals are nominally (99.9%) pointwise, while betting also covers prefixes of the given cell. The CLT column gives full diagnostic width. The ratios use actual clipped full widths. Anderson and KL adapt to proximity to the support edges. Betting also exploits the concentration of the draw distribution inside that support.

| (W,R,t) | Draws | Mean | Betting CS | Published M01 | CLT full width |
|---|---|---|---|---|---|
| (16, 10, 256) | 256 | 0.00254997 | [0.00140727, 0.0380689] | [0, 0.0866072] | 0.00261 |
| (16, 10, 64) | 512 | 0.00144955 | [0.000878390, 0.0193854] | [0, 0.0433167] | 0.00129 |
| (4, 10, 64) | 1024 | 0.65074 | [0.644143, 0.655160] | [0.626163, 0.675316] | 0.00633 |
| (1, 10, 64) | 1024 | 0.968598 | [0.959859, 0.969010] | [0.947706, 0.989490] | 0.00061 |
| (16, 3, 256) | 256 | 0.126615 | [0.0983445, 0.165151] | [0.0150980, 0.238132] | 0.0452 |

| (W,R,t) | Hoeffding | Empirical Bernstein | KL | Bentkus | Anderson | Betting | CLT | Betting/Hoeffding | Betting/Bernstein |
|---|---|---|---|---|---|---|---|---|---|
| (16, 10, 256) | 47.6 | 30.7 | 14.8 | 14.9 | 47 | 14 | 1 | 0.295 | 0.458 |
| (16, 10, 64) | 68 | 31.2 | 15.5 | 15.6 | 67.3 | 14.4 | 1 | 0.211 | 0.461 |
| (4, 10, 64) | 19.3 | 7.22 | 18.3 | 16.9 | 10.8 | 1.74 | 1 | 0.0904 | 0.241 |
| (1, 10, 64) | 151 | 63.2 | 70.2 | 65.7 | 101 | 15 | 1 | 0.0991 | 0.237 |
| (16, 3, 256) | 5.39 | 4.6 | 3.56 | 3.34 | 3.58 | 1.48 | 1 | 0.274 | 0.321 |

For the archived small-escape cell at (t=256) the betting width is (45.8%) of equal-confidence empirical Bernstein width and (14) times the CLT width. At (W=1,t=64,R=10), those ratios are (23.7%) and (15). The stored reference interval remains a comparison on the same realizations. It allocates failure probability across two inequalities, while each method in the ratios receives the full marginal budget.

| (W,R,t) | Prefix | Betting interval | Running intersection |
|---|---|---|---|
| (16, 10, 256) | 32 | [0.00087093, 0.25319] | [0.00087093, 0.25319] |
| (16, 10, 256) | 64 | [0.0010208, 0.13728] | [0.0010208, 0.13728] |
| (16, 10, 256) | 128 | [0.0013234, 0.072698] | [0.0013234, 0.072698] |
| (16, 10, 256) | 256 | [0.0014072, 0.038069] | [0.0014072, 0.038069] |
| (16, 3, 1024) | 64 | [0.082649, 0.26091] | [0.082649, 0.26091] |
| (16, 3, 1024) | 128 | [0.10427, 0.21861] | [0.10427, 0.21861] |
| (16, 3, 1024) | 256 | [0.11055, 0.18388] | [0.11055, 0.18388] |
| (16, 3, 1024) | 512 | [0.11858, 0.16696] | [0.11858, 0.16696] |
| (16, 3, 1024) | 1024 | [0.12767, 0.16449] | [0.12767, 0.16449] |
| (16, 3, 1024) | 1536 | [0.13213, 0.16222] | [0.13213, 0.16222] |
| (16, 3, 1024) | 3072 | [0.13143, 0.15253] | [0.13213, 0.15253] |

**Rare direct and tilted runs.** These independently seeded results use (R=10) throughout. The variance gains compare per-draw estimator variances at equal stencil counts. The CPU gains also charge the mixture-generation overhead and reflect timing variation on the shared machine. The iid and weighted betting intervals target the same mean. At (W=16,t=16) the largest iid realization had escape (0.0155), and the top decile contributed (66.0%) of the sample sum. At (t=2) the deterministic support cap is small enough to certify relative accuracy for one of the tested disorders, even though its mean is below the means at later times.

<function rare_table at 0x70e4bd9dcca0>

| W | t | Length | Weighted estimate ± SE | Weight ESS/N | Betting CS |
|---|---|---|---|---|---|
| 8 | 2 | 4 | 1.2664e-09 ± 5.2e-12 | 0.953 | [1.24311e-9, 1.31395e-9] |
| 8 | 2 | 11 | 1.2646e-09 ± 8.1e-12 | 0.869 | [1.22685e-9, 1.31609e-9] |
| 8 | 4 | 4 | 3.1776e-05 ± 2.4e-07 | 0.952 | [0.0000307111, 0.000231516] |
| 8 | 4 | 11 | 3.1525e-05 ± 2.8e-07 | 0.866 | [0.0000302881, 0.000231267] |
| 8 | 8 | 4 | 0.0037569 ± 3.8e-05 | 0.951 | [0.00359467, 0.00827419] |
| 8 | 8 | 11 | 0.0037294 ± 4.2e-05 | 0.866 | [0.00354577, 0.00824710] |
| 16 | 2 | 4 | 5.237e-11 ± 5.5e-13 | 0.953 | [5.00019e-11, 9.99187e-11] |
| 16 | 2 | 11 | 5.2251e-11 ± 5.9e-13 | 0.87 | [4.96382e-11, 9.98061e-11] |
| 16 | 4 | 4 | 1.7484e-07 ± 8.8e-09 | 0.952 | [1.47575e-7, 0.000199986] |
| 16 | 4 | 11 | 1.9003e-07 ± 9.9e-09 | 0.866 | [1.59065e-7, 0.000200001] |
| 16 | 8 | 4 | 1.7617e-05 ± 1.2e-06 | 0.952 | [0.0000137071, 0.00454187] |
| 16 | 8 | 11 | 1.8165e-05 ± 1.7e-06 | 0.872 | [0.0000137046, 0.00454242] |
| 16 | 16 | 4 | 0.00016519 ± 1.6e-05 | 0.954 | [0.000121422, 0.00468936] |
| 16 | 16 | 11 | 0.00018867 ± 1.6e-05 | 0.868 | [0.000141091, 0.00471280] |

The largest measured equal-solve gain is the short corridor at \(W=16,t=8\), at 6.32-fold. The largest iid observation was 0.0116. As a sensitivity diagnostic, removing each law’s own maximum changes the variance ratio to 1.21-fold. The certified intervals use all observations.

The separate early-time stress test uses \(W=16,R=10\) and the exterior-only arithmetic audit. Its reported scale can be compared with the M01 subtraction mean near the binary64 precision limit. The mean deterministic enclosure width includes the grid, polynomial and domain allowances, while the betting interval also accounts for sampling.

| t | Draws | Direct mean | Betting CS | Relative radius | Mean deterministic width | M01 subtraction mean |
|---|---|---|---|---|---|---|
| 0.25 | 32768 | 1.28638e-28 | [1.28549e-28, 1.28725e-28] | 0.07% | 7.76e-32 | 6.085e-16 |
| 0.5 | 32768 | 3.96184e-22 | [3.95559e-22, 3.96809e-22] | 0.16% | 1.93e-25 | 4.8847e-16 |
| 1.0 | 32768 | 5.06736e-16 | [5.04315e-16, 5.09158e-16] | 0.48% | 6.55e-20 | 1.6531e-15 |
| 2.0 | 32768 | 5.26027e-11 | [5.17331e-11, 5.56255e-11] | 5.75% | 8.92e-16 | 5.2449e-11 |

**Tail exploration.** The following values and nominal equal-evaluation gains are estimates from independent chains or independent splitting runs. They include production burn-in and splitting mutation evaluations, and charge each method its own pilot. Observing a large escape in the biased chain establishes that the threshold is attainable. Probabilities near unvisited tail bins are unresolved. The reweighted and unweighted survivals illustrate how strongly the tilt changes the sampled distribution.

| t | Mean across chains ± replicate SE | MC / tilted maximum | Accepted | Chain variance–work gain | Splitting mean ± replicate SE | Splitting variance–work gain | Final-level extinction |
|---|---|---|---|---|---|---|---|
| 4 | 1.66e-07 ± 6.4e-09 | 7.87e-06 / 1.59e-05 | 86% | 0.193 | 1.64e-07 ± 5.8e-09 | 0.183 | 0/32 |
| 16 | 0.0001853 ± 3.5e-05 | 0.00909 / 0.0539 | 82% | 0.027 | 0.0001671 ± 2.7e-05 | 0.0453 | 3/16 |

- At \(t=4\), 8 chains retained 2,048 states each after 384 burn-in iterations. The ratio-estimator batch ESS per chain was 30.4–149. The fixed splitting levels were 1.39e-07, 5.04e-07, 1.24e-06. Mean work was 800 evaluations per replicate, accepted mutation fraction was 76%, and estimated final-level probability was 0.015.
- At \(t=16\), 6 chains retained 1,024 states each after 256 burn-in iterations. The ratio-estimator batch ESS per chain was 15.3–62.3. The fixed splitting levels were 8.45e-05, 0.000428, 0.00229. Mean work was 453 evaluations per replicate, accepted mutation fraction was 73%, and estimated final-level probability was 0.00894.

| t | Escape threshold | IID pilot survival | Reweighted survival | Unweighted biased-chain survival |
|---|---|---|---|---|
| 4 | 9.47e-07 | 0.0202 | 0.0255 | 0.262 |
| 4 | 5.17e-06 | 0.0013 | 0.000556 | 0.0463 |
| 4 | 7.76e-06 | 0.000651 | 0.000169 | 0.0146 |
| 4 | 1.29e-05 | 0 | 8.94e-06 | 0.00146 |
| 4 | 2.07e-05 | 0 | 0 | 0 |
| 4 | 3.62e-05 | 0 | 0 | 0 |
| 16 | 0.0014 | 0.0202 | 0.0214 | 0.351 |
| 16 | 0.00708 | 0.0013 | 0.00215 | 0.182 |
| 16 | 0.0106 | 0 | 0.000801 | 0.117 |
| 16 | 0.0177 | 0 | 0.000256 | 0.0373 |
| 16 | 0.0283 | 0 | 0.000106 | 0.0155 |
| 16 | 0.0496 | 0 | 3.47e-05 | 0.00505 |

![Interval width ratios and estimated rare-escape survival curves](diagnostics.png)

**Conditional and control calculations.** The gain per solve compares variance times the number of stencil solves. Exact conditional expectation reduces population variance. A measured ratio of variances can fall below one because both estimates use finite samples. The cheap Gauss diagnostic uses a three-point rule. Its paired difference from the audited quadrature measures the error on the sampled fields. The largest analytic quadrature remainder among the conditional cells was 4.77e-15.

| W | t | Integrated site | Draws | Gauss nodes | Variance gain | Gain per solve | Timed gain | Cheap-rule drift ± paired SE | Gauss betting CS |
|---|---|---|---|---|---|---|---|---|---|
| 16 | 4 | center | 384 | 57 | 1.7 | 0.0298 | 0.0311 | -4.16e-09 ± 1.7e-09 | [1.21027e-7, 0.00105405] |
| 16 | 4 | corridor | 384 | 57 | 0.995 | 0.0174 | 0.0192 | -3.3e-10 ± 7e-10 | [1.29364e-7, 0.00105412] |
| 8 | 4 | center | 384 | 34 | 1.37 | 0.0402 | 0.0404 | -1.18e-07 ± 7.8e-09 | [0.0000296863, 0.00108524] |
| 8 | 4 | corridor | 384 | 34 | 1.08 | 0.0318 | 0.0365 | -1.5e-08 ± 3.2e-09 | [0.0000281108, 0.00108413] |

The landscape correlations are measured on held-out draws. The last columns use the coarse dynamics as a control with a separately estimated mean. Projected gain uses the optimal relative allocation at the measured cost and variance. Realized gain also charges coefficient training and the actual finite calibration budget. The width ratio compares the control interval with a plain betting interval on the same held-out observations at the same confidence.

| W | t | Holdout draws | Landscape correlations | Coarse L=10 correlation | Projected gain | Realized gain incl. calibration and training | Control interval | Width / plain held-out width |
|---|---|---|---|---|---|---|---|---|
| 16 | 1024 | 1536 | -0.237, -0.013, -0.00329 | 0.897 | 2.83 | 0.761 | [0.123988, 0.166302] | 1.43 |
| 16 | 64 | 384 | -0.264, -0.088, 0.054 | 0.99 | 27 | 6.24 | [0.0931615, 0.160072] | 1.36 |
| 4 | 64 | 768 | -0.589, -0.405, -0.179 | 0.57 | 1.34 | 1.01 | [0.908077, 0.928801] | 1.36 |
| 8 | 64 | 768 | -0.493, -0.147, -0.0621 | 0.912 | 4.63 | 2.42 | [0.571069, 0.612325] | 1.13 |

**Compact runs at \(W=16,R=3\).** The production cube has half-width \(40\) and slab polynomial degree \(143\). Every row reuses the same trajectories within a domain size. The first run reaches \(t=1024\) with 3,072 draws and 0.411 draw CPU-hours. The paired change from \(t=512\) to \(t=1024\) is -1.694e-05, with a 99.9% pointwise interval [-0.00803339, 0.00767607] from a separate betting test of the paired difference.

The second half of the compact production batches averaged 0.24 CPU-seconds per draw with the fused stencil. The actual elapsed totals include initial batches timed before that optimization. The \(t=10^3\) compact projection uses the more recent measured rate.

The original main block had 2,048 draws. I added a fixed block of 1,024 draws after checking its confidence-sequence width at \(t=1024\). The slope for the primary test stays at its original independently piloted value. The separate pooled comparison uses the original main block.

The independently seeded extension used half-width 50 as suggested by the pilot radius projection. It reached t=10,000 with 256 draws in 0.303 CPU-hours and a 99.9% mixture-betting interval [0.0978021, 0.187257]. It repeats t=1,024 at the larger radius for an independent comparison. The paired change from t=4,096 to t=10,000 was -0.003476 with interval [-0.0623754, 0.0555157]. At the final time, 2 realizations had a boundary allowance above 0.02. The largest allowance contributed 42.1% of their total over all draws. Pooling the independent draws at their common time t=1,024 gives 2,304 samples and a pilot-betting interval [0.134774, 0.155955]. The test uses each draw’s own enclosure, with the same slope chosen from the independent pilot.

| L | t | Draws | Mean | Mixture betting CS | Pilot betting CS | Pilot CS max deviation | Mean / max boundary allowance | Numerical allowance |
|---|---|---|---|---|---|---|---|---|
| 40 | 256 | 3072 | 0.13944 | [0.129910, 0.149716] | [0.131069, 0.149162] | 0.00972 | 4.44e-05 / 0.0103 | 3.58e-08 |
| 40 | 512 | 3072 | 0.141579 | [0.132105, 0.151715] | [0.133239, 0.151017] | 0.00944 | 0.000239 / 0.0377 | 7.15e-08 |
| 40 | 1024 | 3072 | 0.141562 | [0.131430, 0.152528] | [0.132789, 0.151246] | 0.00968 | 0.000993 / 0.288 | 1.43e-07 |
| 50 | 1024 | 256 | 0.139053 | [0.107838, 0.180419] | [0.111075, 0.175338] | 0.0363 | 0.000159 / 0.0248 | 1.43e-07 |
| 50 | 4096 | 256 | 0.133651 | [0.103642, 0.187487] | [0.106318, 0.450369] | 0.317 | 0.00459 / 0.935 | 5.72e-07 |
| 50 | 10000 | 256 | 0.130175 | [0.0978021, 0.187257] | [0.100067, 0.450369] | 0.32 | 0.00927 / 1 | 1.4e-06 |

The capped pilot bet lost upper-end power when an upper sample enclosure reached one. The mixture kept positive wealth on gentler bets. I replayed the 2 fields whose final boundary allowance was above 0.02, enlarging the half-width to 60 while retaining the original disorder on the overlap. Independent rim potentials extend the same coupled infinite-field draw. Intersecting both valid enclosures is allowed under this selection rule. The mean smaller boundary allowance at the final time is 0.00531. The mixture interval is [0.0984204, 0.173824] and the pilot-betting interval is [0.100678, 0.168666]. The replays took 7.7 additional CPU-seconds.

## 5. Complexity

With (K) of order (at) at late times and a causal radius proportional to (t), a direct single-time sample costs (O(KL^2)=O(at^3)) at fixed observation radius and tolerance, and uses (O(L^2)) storage. Increasing (R) extends the distance that must be resolved and increases the projection cost. Compact propagation with fixed slab width (h) and degree (K_h) costs (O((t/h)(K_h L^2+qK_h L))), where (q) is the Gauss order. This is linear in (t) for a fixed sufficiently large domain. Larger degrees, spatial radii, and boundary accuracy targets enter through the specified tail bounds. The measured CPU seconds per draw for direct propagation at (R=3) include disorder generation. They are for this implementation and workspace load.

The corridor adds work proportional to its length to each direct solve. Each Markov proposal, accepted or rejected, costs one solve, and each splitting level charges every mutation of each retained particle. The one-site Gauss rule multiplies the number of solves by its order, which grows with \(Wt\) under the derivative bound. A landscape iteration costs \(O(L_c^2)\) on its crop, and a coarse propagation costs \(O(atL_c^2)\) at fixed coarse half-width \(L_c\). The calibration budget matters whenever the proxy mean is estimated.

| W | t=16 | t=32 | t=64 | t=128 |
|---|---|---|---|---|
| 1 | 0.00769 | 0.0331 | 0.173 | 0.984 |
| 2 | 0.00683 | 0.0285 | 0.202 | 1.06 |
| 4 | 0.0104 | 0.0435 | 0.264 | 1.16 |
| 8 | 0.00966 | 0.0444 | 0.257 | 1.58 |
| 16 | 0.0177 | 0.0711 | 0.43 | 1.97 |

Paired compact pilots share the same cropped draws across (L) at each disorder. The domain estimates already include the integration bound. The radii used for the weak-disorder pilots can yield virtually identical observed local escape before the rigorous Duhamel bound is small.

| W | L | Times | Mean Duhamel allowances | Largest paired drift vs outer box at last t | CPU seconds/draw at last t |
|---|---|---|---|---|---|
| 4 | 40 | 32, 64, 128 | 0.0311, 1, 1 | 0.00207 | 0.0192 |
| 4 | 64 | 32, 64, 128 | 1.05e-07, 0.0574, 1 | 4.37e-05 | 0.0406 |
| 4 | 88 | 32, 64, 128 | 1.22e-08, 0.000644, 0.155 | 0 | 0.0792 |
| 8 | 24 | 32, 64, 128 | 0.0397, 0.654, 1 | 0.00265 | 0.0177 |
| 8 | 40 | 32, 64, 128 | 3.1e-05, 0.0101, 0.254 | 2.39e-05 | 0.024 |
| 8 | 56 | 32, 64, 128 | 2.54e-08, 7.3e-05, 0.0117 | 0 | 0.0395 |
| 16 | 28 | 256, 512, 1024 | 0.00633, 0.0312, 0.139 | 1.09e-06 | 0.18 |
| 16 | 34 | 256, 512, 1024 | 0.000268, 0.00124, 0.00536 | 1.05e-08 | 0.161 |
| 16 | 40 | 256, 512, 1024 | 1.7e-05, 9.49e-05, 0.000425 | 0 | 0.208 |

For the sample-budget projections below, both endpoints must stay within the target distance of the estimate. Hoeffding costs \(O(U^2\log(1/\delta)/\epsilon^2)\) draws at support cap \(U\). Empirical Bernstein has a variance term of order \(s^2\log(1/\delta)/\epsilon^2\) and a range term of order \(U\log(1/\delta)/\epsilon\). Betting can reduce the latter constant, with the largest benefit in distributions concentrated far from the upper support edge. The projections plug in the empirical distribution at \((4,10,64)\), or rescale the archived \((16,10,256)\) draws to mean \(0.003\). They omit numerical and volume bias and use the explicit DKW radius for the forecast Anderson intervals. At the observed M01 CPU rate, the rare-cell betting forecast for 10% relative error is 5.47 CPU-hours. Mixing a fraction \(0.0003/(1-0.003)\) of unit escape draws into a distribution of mean \(0.003\) shifts that mean by the target half-width. It takes roughly 25,257 draws to push the probability of missing those draws below the one-sided failure budget. This illustrates the sample scale needed to rule out rare large escapes without stronger distributional assumptions.

| Interval | Mid-P, absolute 0.01 | P≈0.003, absolute 0.01 | P≈0.003, relative 10% |
|---|---|---|---|
| Hoeffding | 38,005 | 38,005 | 42,227,236 |
| Empirical Bernstein | 2,572 | 2,075 | 95,934 |
| KL | 34,848 | 1,345 | 538,514 |
| Bentkus | 29,197 | 1,277 | 453,965 |
| Anderson (DKW radius) | 19,422 | 38,004 | 42,226,805 |
| Betting | 647 | 923 | 34,031 |
| CLT | 103 | 7 | 6,719 |

For the longer-time cost comparison I project \(R=3\) and half-width \(0.01\). The spatially bounded stencil uses the audited radius rule and the measured \(K L^2\) rate at the largest direct timing. The exact-locality column scales the archived M01 stencil cost by \(K^3\) and uses its larger polynomial-local radius, which makes the spatial truncation error zero. The compact column reserves \(0.001\) for finite-volume error and projects the sampled \(L\)-decay of boundary flux. At \(W=16\) it extrapolates the inferred radius logarithmically in time and uses the extension’s scale measurements when available. At \(W=4,8\) it uses diffusion-inspired square-root growth from the latest usable pilot. These are cost scenarios. New samples at those radii would still need to pass the realization-wise volume audit. The projected memory covers the principal stencil arrays. The statistical forecasts use measured long-time sample profiles at \(W=16\) and the \(t=64\) profiles at the other disorders.

| W | t | Draws local / compact | Spatially bounded L / GiB | CPU h spatial bound | Exact-locality GiB / CPU h | Compact L (fit) | Compact s/draw | Compact CPU h (scenario) |
|---|---|---|---|---|---|---|---|---|
| 4 | 1,000 | 884 / 987 | 1,083 / 0.21 | 83.7 | 1.15 / 104 | 339 | 9.11 | 2.5 |
| 4 | 10,000 | 884 / 987 | 10,182 / 18.5 | 7.22e+04 | 109 / 9.69e+04 | 1071 | 907 | 249 |
| 8 | 1,000 | 2,741 / 3,474 | 1,083 / 0.21 | 357 | 2.02 / 783 | 193 | 3.62 | 3.49 |
| 8 | 10,000 | 2,741 / 3,474 | 10,182 / 18.5 | 3.09e+05 | 193 / 7.37e+05 | 609 | 359 | 347 |
| 16 | 1,000 | 3,178 / 3,896 | 1,083 / 0.21 | 525 | 4.47 / 1.73e+03 | 40 | 0.234 | 0.253 |
| 16 | 10,000 | 3,016 / 3,668 | 10,182 / 18.5 | 4.33e+05 | 433 / 1.57e+06 | 56 | 5.34 | 5.44 |

The spatially bounded and exact-locality costs omit extra precision charges. Combining the largest-order recurrence envelope with the coefficient \(\ell_1\) bound gives binary64 probability roundoff scales of 0.00677, 0.0139, 0.0384 at \(t=10^4\), ordered by increasing disorder. A sharper arithmetic analysis, more precision, or a method with lower polynomial degree per step would be needed where that envelope uses the accuracy budget.

The rows below use the observed \(t=64\) distributions of all radii. I use the measured \(R=3\) per-draw costs as approximate work for the local stencil at each radius. The \(t=128\) column assumes that the draw distributions stay similar. The costs are projections for the stated absolute accuracy at 99.9% confidence.

| W | R | Draws for 0.01 | CPU h at t=64 | CPU h at t=128 | Draws for 0.001 | 0.001 CPU h at t=64 |
|---|---|---|---|---|---|---|
| 1 | 0 | 923 | 0.0443 | 0.252 | 9,271 | 0.445 |
| 1 | 3 | 919 | 0.0441 | 0.251 | 9,241 | 0.444 |
| 1 | 10 | 895 | 0.043 | 0.245 | 9,021 | 0.433 |
| 2 | 0 | 923 | 0.0518 | 0.272 | 9,268 | 0.52 |
| 2 | 3 | 910 | 0.0511 | 0.268 | 9,302 | 0.522 |
| 2 | 10 | 832 | 0.0467 | 0.245 | 8,785 | 0.493 |
| 4 | 0 | 920 | 0.0676 | 0.297 | 9,395 | 0.69 |
| 4 | 3 | 884 | 0.0649 | 0.286 | 13,556 | 0.996 |
| 4 | 10 | 647 | 0.0475 | 0.209 | 19,886 | 1.46 |
| 8 | 0 | 1,388 | 0.099 | 0.609 | 127,511 | 9.09 |
| 8 | 3 | 2,741 | 0.195 | 1.2 | 272,674 | 19.4 |
| 8 | 10 | 902 | 0.0643 | 0.396 | 40,624 | 2.9 |
| 16 | 0 | 9,932 | 1.19 | 5.43 | 993,258 | 119 |
| 16 | 3 | 2,499 | 0.298 | 1.37 | 245,208 | 29.3 |
| 16 | 10 | 923 | 0.11 | 0.505 | 9,351 | 1.12 |

The main recorded simulations account for (0.92) CPU-hours in total, before additional small validation, pilot, proxy and analysis costs. A full rerun uses the archived inputs and reference already present in the benchmark. Run `./run.sh` here to reproduce the measurements, CSV, report and plot. The main compact run uses 48 sequential processes of 64 draws. The extension uses 8 processes of 32 draws. Sampling seeds are fixed. Timings reflect the machine’s load.

## 6. Trustable regime

- **Short rare events.** With the actual draws, the plain direct betting interval meets 10% relative accuracy at W=8, t=2. The smallest realized radius-to-mean ratio among the tested rare estimators is (1.8%) at ((W,t)=(8,2)) with corridor length (0). The direct estimates at (t=2) are (1.262e-09) for (W=8) and (5.242e-11) for (W=16). Later rare cells remain sampling limited even where the exterior probability is numerically resolved.
- **Workstation.** One CPU-hour is enough for a projected \(0.01\) half-width through much of the core grid. The table gives cell-specific costs. The strong-disorder endpoint at \(t=1024\) has a certified radius of 0.00968 with pilot betting at 99.9% confidence after 0.411 draw CPU-hours. For small probabilities at late times, relative accuracy requires more samples than an absolute half-width of \(0.01\).
- **Cluster.** At (10^5) CPU-hours, local-stencil sampling around (t=10^3) is within the projected cost for the tested disorders at (R=3). Around (t=10^4), the local fallback approaches or exceeds that budget and the per-draw memory is greater than the benchmark limit. The strong-disorder compact route is much cheaper if the observed decay in boundary flux persists. The weaker-disorder compact forecasts depend sensitively on unverified radius growth.
- **Infinite time.** These are finite-time confidence procedures. Finite-volume diagonal-ensemble or time-averaged estimates require separate control of the infinite-volume and long-time limits. Increasing the number of samples at a finite physical time cannot certify that extrapolation.

## 7. Strengths / weaknesses / failure modes

- The betting sequence is valid across sample prefixes with a single per-cell failure budget. A small fixed collection of bets still pays a mixture penalty, and the upper tail remains range-limited when very few large observations are possible.
- Direct exterior evaluation preserves relative digits at probabilities below the precision of the inside-minus-one representation. The deterministic one-coordinate support bound can be much more consequential than changing the sampling inequality at those times.
- The corridor mixture is fully supported, easy to audit, and easy to sample. A large value of the unweighted tilted observable need not yield small variance after likelihood-ratio weighting. The tested gains are pilot-dependent and should be read alongside the weight and tail diagnostics.
- The multicanonical map visits much further into the tail than the iid pilot, with a noisy density reconstruction when samples are strongly correlated. Short splitting mutations reproduce many descendants of the same surviving disorder field.
- Single-site conditional integration gives limited variance reduction per stencil solve. The landscape proxies are sensitive to a restricted part of the spectrum, whereas the delta initial condition samples all energies. A coarse dynamical control can be more predictive, but an independent estimate of its mean still carries a sampling cost.
- The compact certificate pays for accumulated boundary norm, including rare realizations and possible late-time resonances. Weak disorder and an insufficient radius can make a finite-domain prediction look stable while its bound is large.

## 8. Generalisation

Bounded-mean betting and likelihood-ratio certification apply to other bounded channel observables. The deterministic phase-space box or probability support should be rederived for each initial state and lattice. The one-coordinate argument extends when adjacent layers couple by a bounded operator. Compact Duhamel bounds require a compressed representation of the boundary source. For interacting many-body systems, sampling arguments remain valid if each trajectory produces an enclosure, but the size of the local state and the propagation cost can grow exponentially.

## 9. Open ideas

- **Speculation.** An importance proposal trained on a broad coarse dynamical observable might cover more useful resonant paths than axial quartile matches. A fixed defensive uniform component would preserve bounded weights after training.
- **Speculation.** A compact radius chosen separately for every draw could reduce work by exploiting the distribution of boundary error. Recording an enclosure on every draw would retain coverage when some radii fail the target.
- **Speculation.** Evaluating the one-site conditional integral by reusing Hamiltonian moments under a rank-one update could remove most repeated stencil work. This would matter only where the held-out variance reduction is substantial.
