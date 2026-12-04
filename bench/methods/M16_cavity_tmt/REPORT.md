# M16 — Functional cavity populations, square cactus, and typical medium

## 1. Method in one paragraph

I computed the $R=0$ escape probability for the degree-four Bethe lattice by propagating populations of entire energy-dependent cavity resolvents. Every root sample uses the same quenched potentials and branch choices at all energies. I Fourier transformed the broadened root spectral measure, squared the amplitude for each sample, and then averaged. I repeated the computation on a degree-four square cactus with two plaquettes per site to measure a local loop correction. I also solved the single-site typical-medium equations with the square-lattice dispersion and Fourier transformed its geometric-mean density of states to test two putative return proxies. All disordered runs use the uniform law and initial state A.

- R. Abou-Chacra, D. J. Thouless, and P. W. Anderson, *A selfconsistent theory of localization* (1973). [Journal DOI](https://doi.org/10.1088/0022-3719/6/10/009)
- G. Biroli, G. Semerjian, and M. Tarzia, *Anderson model on Bethe lattices: density of states, localization properties and isolated eigenvalue* (2010). [Paper](https://arxiv.org/abs/1005.0342)
- V. Dobrosavljević, A. A. Pastor, and B. K. Nikolić, *Typical medium theory of Anderson localization: A local order parameter approach to strong-disorder effects* (2003). [Paper](https://arxiv.org/abs/cond-mat/0106282)
- C. E. Ekuma, H. Terletska, K.-M. Tam, Z.-Y. Meng, J. Moreno, and M. Jarrell, *A Typical Medium Dynamical Cluster Approximation for the Study of Anderson Localization in Three Dimensions* (2014). Ekuma et al. also studied the cluster flow in one and two dimensions in *Effective cluster typical medium theory for the diagonal Anderson disorder model in one- and two-dimensions* (2014). [TMDCA paper](https://arxiv.org/abs/1402.4190) · [One- and two-dimensional study](https://pubmed.ncbi.nlm.nih.gov/24934293/)
- V. Dobrosavljević and G. Kotliar, *Mean Field Theory of the Mott-Anderson Transition* and *Dynamical mean-field studies of metal-insulator transitions* (1997 preprint, 1998 publication). [Mott–Anderson paper](https://doi.org/10.1103/PhysRevLett.78.3943) · [Statistical DMFT review](https://arxiv.org/abs/cond-mat/9706231)

## 2. What is computed exactly and what is approximated

With $z=E+i\eta$, the tree cavity message is $g=(z-v-g_1-g_2-g_3)^{-1}$, and the root has four children. For the cactus, removing the parent square leaves one child square. Eliminating the three vertices of a child square with dressed diagonal Green's functions $a,b,c$ in chain order gives the contribution $S=(a+c)/(1-b(a+c))$. Each cavity message uses one independent $S$ and each root uses two. Both equations are exact Schur complements for their graphs. Each synchronous sweep resamples entire rows from a finite pool and adds fresh onsite disorder. The clean boundary supplies the infinite clean hybridization behind the deepest disordered generation. Both the finite population and the finite sweep count approximate the infinite i.i.d. recursive law.

Writing $\mu_0$ for the root spectral measure, $\rho_\eta(E)=-\operatorname{Im}G_{00}(E+i\eta)/\pi$ is its convolution with the unit-mass Lorentzian of half-width $\eta$. With the $e^{-iEt}$ convention the Fourier integral is exactly $e^{-\eta |t|}A(t)$. The quadrature subtracts the Lorentzian of the atom at $v_0$, integrates the difference on a uniformly spaced grid with a raised-cosine outer taper, multiplies by $e^{\eta t}$, and adds $e^{-iv_0t}$. The atom matches the spectral mass and first moment and reduces the omitted tails. The estimate is $1-\operatorname{mean}(|A(t)|^2)$, recovering the same-disorder $\mu_0\otimes\mu_0$ needed for this observable. An energy-shuffling test preserves each energy marginal within root batches and destroys its cross-energy sample assignment.

For TMT I used $G_\square(z)=2K(16/z^2)/(\pi z)$, with $K$ parameterized by its argument $m$. The impurity bath $\Delta$ gives $G_v=(E+i\eta-v-\Delta)^{-1}$. I integrated $\log(-\operatorname{Im} G_v/\pi)$ analytically over the uniform potential, exponentiated it, and reconstructed $G_\mathrm{typ}$ by a padded Hilbert transform of the difference from the broadened clean density with its exact analytic transform restored. The bath iteration uses $z_*=\Delta+1/G_\mathrm{typ}$ and applies linear mixing to the update $z_*-1/G_\square(z_*)$. A floor $\operatorname{Im}z_*\ge\eta/100$ keeps the finite-grid iteration retarded, and its final activity is recorded. The raw proxy is $1-|\widehat\rho_\mathrm{typ}(t)|^2$. The normalized proxy divides the transformed density by its zero-time mass before squaring. TMT’s nonlinear geometric average generally loses unit spectral mass. The two proxies lack the arithmetic spectral covariance across energies. The finite $\eta$ is part of the approximate self-consistency problem, so I applied no Lorentzian deconvolution to the proxies.

On the square lattice, the exact diagonal cavity bath contains the full sum over $G^{(i)}_{jk}$ for the four neighbours $j,k$ of the deleted site. The off-diagonal terms and the joint disorder of the diagonal terms matter because the neighbours remain connected. The noninteracting stochastic bath on the tree is the exact Schur recursion with disconnected branches. A square-lattice statistical DMFT reduction to independent scalar messages would add an uncontrolled closure. Retaining full site-dependent one-body bath functions on the actual graph preserves the disorder at the level of the resolvent calculation.

## 3. Error control

**Short-time geometry theorem.** For any of these graphs let $C_4$ be the number of length-four closed hopping walks at the root. The common backtracks contribute $4^2+4(4-1)=28$. There are another four oriented plaquette loops on the cactus and eight on the square lattice, so $C_4=28,32,36$, respectively. Expanding the first four moments gives

$$
P_{\rm esc}(t)=4t^2-\left(4+C_4/12+W^2/18\right)t^4+O(t^6).
$$

In each realization the onsite term of the return's $t^4$ coefficient is $\sum_{j\sim0}(v_0-v_j)^2/12$. The leading tree and cactus escape biases relative to the square lattice are therefore $+2t^4/3$ and $+t^4/3$.

An absolute, disorder-uniform geometry bound follows by expanding the two return amplitudes in the interaction picture of the onsite term and grouping by total number of hops. Both surrogate graphs cover the square lattice locally. For the cactus this is seen by picking the checkerboard plaquettes of the square lattice and unfolding their corner-adjacency graph into a tree of squares. A rooted closed walk lifts uniquely when it closes in the cover, so the clean square lattice bounds the closed-walk counts on either graph. In the disorder average, contributions with at most four total hops match term by term except for the missing oriented cycles. The matching trajectories have the same equalities of visited sites within the two walks. The cycle integrals have modulus at most $t^4/4!$ each. From six total hops onward the sum of absolute contributions from either graph is bounded by the clean square closed-walk generating function with its first three even terms removed. Thus, for $c_G=2/3$ on the tree and $1/3$ on the cactus,

$$
|P_G(t)-P_\square(t)|\le c_G t^4 + 2\left[I_0(2|t|)^4-1-4t^2-7t^4\right].
$$

The bound compares exact graph means and is independent of $W$. Replacing the leading cycle integrands by one changes their averaged contribution by at most $c_G t^4 W^2t^2/12$. Indeed, after removing the root phase the variance of the cycle phase is at most $W^2t^2/6$ and $1-\cos x\le x^2/2$. This yields an explicit $O(t^6)$ remainder for the difference after subtracting $c_G t^4$.

**Numerical errors for the graph means.** For the exact spectral function there is no intrinsic finite-$\eta$ bias after the full deconvolution integral. In a discrete computation the correction amplifies tail and quadrature errors by $e^{\eta t}$. For energy mesh $h$ the infinite grid samples aliases at $t+2\pi k/h$, each with Lorentzian damping $e^{-\eta |t+2\pi k/h|}$. The full grid therefore has a rigorous alias bound obtainable by summing a geometric series and using $|A|\le1$, or $|A-A_{\rm atom}|\le2$ with the subtraction. Window error can be bounded independently using the compact support $[-4-W/2,4+W/2]$, the coinciding mass and first moment, and the bound on the second derivative of the Lorentzian outside this interval. Finite sweep, population, child collision, and shared ancestry errors in the graph law remain. I use paired grid and regulator scans, changes under independent larger pools and distinct child indices, halfway sweep differences, and conditional root standard errors as indicators. Root standard errors condition on the sampled pool and omit population bias and variance. The CSV fields for square-lattice bounds are empty. A complete certified interval could use independent finite trees at depths fixed by a deterministic locality and propagation tail bound, certified arithmetic, and a concentration bound across trees. The number of vertices grows exponentially with requested depth.

For example, writing $T_h=2\pi/h$, the infinite-grid alias bound with atom subtraction is $2e^{-\eta T_h}(1+e^{2\eta t})/(1-e^{-\eta T_h})$ for $0\le t\le T_h/2$. At $t=256$ this bound on amplitude error is $5.8\times10^{-3}$ for $h=1/128,\eta=0.02$ and $2.3\times10^{-6}$ for $h=1/256,\eta=0.0125$. The window and population errors lie outside this term.

**Infinite-time diagnostic.** With the exact graph law, $2\pi\eta\int\rho_\eta^2\,dE$ equals $2\eta\int_0^\infty e^{-2\eta t}|A(t)|^2dt$. Its spectral kernel is $4\eta^2/[(\lambda-\mu)^2+4\eta^2]$, so it decreases to the sum of squared atom masses as $\eta\downarrow0$. The reported integrals use finite grids and populations and estimate finite-regulator averages. The infinite-time atom weight stays unresolved. TMT supplies no quantified error for $P_{\rm esc}$.

## 4. Results

**Validation.** The same recursive kernel applied to randomized depth-four trees (161 sites) and three-generation square cacti (79 sites) agreed with direct diagonalization at $W=4,16$. Across six disorder samples per condition the maximum complex resolvent discrepancy was $2.3\times10^{-11}$. Fourier amplitudes over $t=0.25$ through 256 agreed within $1.2\times10^{-5}$ at $h=1/256,\eta=0.0125$. The clean infinite tree agreed with the transform of the degree-four Kesten–McKay density to $6.8\times10^{-5}$ in return probability on the benchmark times. The independent clean square calculation agreed with the exact Bessel formula to $1.6\times10^{-14}$. The observed clean tree-minus-square escape difference divided by $t^4$ was 0.66554 at $t=0.025$, approaching $2/3$.

For $W=4,t=1$ the same cavity population gave $P_{\rm esc}=0.92033$ before shuffling the sample assignment independently at each energy and a proxy of 0.96874 after shuffling. The artificially shuffled spectra even produced negative escape proxies under long-time deconvolution. At $W=1$ with 48 sweeps and the same random choices, the atomic and clean boundary variants agreed at $t=8$ to the reported precision. At $t=32$ the atomic boundary gave 0.99657 and the clean boundary gave 0.99999, consistent with a finite-depth reflection in the atomic initialization.

**Square reference.** I sampled the square lattice independently using a Chebyshev recurrence restricted to the causal diamond of walks that can return to the root by the final order. Its first sample at every disorder agreed with the shared Chebyshev moments to floating-point precision. Cauchy's bound on the Bessel generating function controls the amplitude tail below $10^{-11}$ with exact polynomial locality. The early reference has 1,536 samples per $W$. Sampling errors below are one standard error of the reference mean. The diagnostics also contain conservative pointwise empirical Bernstein half-widths with $\delta=0.01$, prior to roundoff. At $W=4,t=0.5$ the shared preliminary reference gave 0.63048 with SE 0.00145, consistent with the independent 0.62853 with SE 0.00056.

| $W$ | $t$ | Square reference ± SE | Bethe lattice | Square cactus |
|---:|---:|---:|---:|---:|
| 1 | 0.25 | 0.22413 ± 3.5e-6 | 0.22627 | 0.22516 |
| 1 | 0.5 | 0.65524 ± 0.00004 | 0.67526 | 0.66506 |
| 1 | 2 | 0.97420 ± 0.00012 | 0.99130 | 0.95704 |
| 2 | 0.25 | 0.22359 ± 0.00001 | 0.22571 | 0.22460 |
| 2 | 0.5 | 0.64970 ± 0.00015 | 0.66921 | 0.65914 |
| 2 | 2 | 0.97103 ± 0.00038 | 0.98351 | 0.95388 |
| 4 | 0.25 | 0.22140 ± 0.00005 | 0.22348 | 0.22237 |
| 4 | 0.5 | 0.62853 ± 0.00056 | 0.64620 | 0.63667 |
| 4 | 1 | 0.93919 ± 0.00150 | 0.92101 | 0.93555 |
| 4 | 2 | 0.95619 ± 0.00095 | 0.95664 | 0.94067 |
| 8 | 0.25 | 0.21291 ± 0.00021 | 0.21496 | 0.21382 |
| 8 | 0.5 | 0.55689 ± 0.00182 | 0.57054 | 0.56305 |
| 8 | 8 | 0.90901 ± 0.00234 | 0.94711 | 0.93411 |
| 16 | 0.25 | 0.18473 ± 0.00066 | 0.18678 | 0.18566 |
| 16 | 0.5 | 0.41111 ± 0.00325 | 0.41622 | 0.41385 |
| 16 | 8 | 0.67421 ± 0.00597 | 0.73414 | 0.70898 |
| 16 | 16 | 0.67840 ± 0.00603 | 0.76720 | 0.72576 |

The cactus roughly halves the error at $t=0.25$ and improves the $t=0.5$ point estimates across the grid. At $W=4,t=1$ it cuts the absolute discrepancy from 0.0182 to 0.0036. At $t=2$, the cactus lies farther from the reference than the tree at $W=4$. At $W=16,t=16$ the tree and cactus overestimate escape by 0.089 and 0.047. Missing larger loops and the different spectral and volume-growth properties of the graphs limit the plaquette correction. The reported estimates at very short times also include residual finite-pool fluctuations and window error.

**Typical medium.** The clean solver reproduced the broadened square spectral transform. The $W=4,8,16$ square-lattice bath equations at $\eta=0.01$ converged to maximum residual below $10^{-7}$, with no active half-plane projection in the final update. The weak-disorder iteration can be unstable near the band edge. At $W=1$ the direct iteration reached a residual of about 1.26 after 4,000 steps. Reconstructing the real part of the bath from its imaginary part and using smaller mixing stabilized the finite-grid iteration, with residuals $2.5\times10^{-6}$ and $8.2\times10^{-4}$ at $W=1,2$ and $\eta=0.03$. The half-plane projection remained active in 264 and 116 bins, respectively. Those rows are projected numerical diagnostics.

| $W$ | Typical DOS mass | Raw proxy at $t=0$ | Normalized proxy at $t=0.25$ | Square at $t=0.25$ | Normalized proxy at $t=8$ | Square at $t=8$ |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0.82751 | 0.31523 | 0.23316 | 0.22140 | 0.99996 | 0.98372 |
| 8 | 0.36115 | 0.86957 | 0.20044 | 0.21291 | 0.999998 | 0.90901 |
| 16 | 0.00748 | 0.99994 | 0.71775 | 0.18473 | 0.99999999 | 0.67421 |

The raw proxy fails the initial condition, and the normalized proxy mistakes Fourier decay of a single continuous density for the average of squared coherent amplitudes. At strong disorder the normalized proxy can be grossly wrong even at the first core time. Cluster TMT can improve the localization order parameter by retaining cluster correlations. Estimating the return would still require an arithmetic product of two spectral measures on the same disorder. [Cluster study](https://pubmed.ncbi.nlm.nih.gov/24934293/)

At $W=16$ reducing $\eta$ from 0.01 to 0.003 with a finer grid reduced the typical mass from 0.00748 to 0.00227. The normalized $t=0.25$ proxy moved from 0.71775 to 0.71476. The discrepancy persists after the scale of the typical DOS itself changes by more than a factor of three.

A separate weak-disorder check used a semicircular bare density with the same clean bandwidth and second moment, for which the single-site TMT bath closure is $\Delta=4G_{\rm typ}$. At $W=1,2$ it converged without an active projection. Its normalized $t=0.25$ proxies were 0.22881 and 0.22889, compared with square references 0.22413 and 0.22359. This tests solver behaviour under a smooth bare density and represents a further change of the underlying dispersion.

**Late time and localization.** Biroli, Semerjian, and Tarzia report a numerical band-centre threshold $W_c\simeq33.2$ for coordination four and the same uniform box law. The benchmark grid lies below that central threshold. The statement concerns the band centre. Localized spectral weight can coexist with extended central states, so a mixed spectrum can retain finite time-averaged return from its atoms. The graph dynamics therefore cannot be identified with the expected two-dimensional localization scenario. At $W=4,t=64$ the tree's return probability was $4.26\times10^{-4}$ versus $5.25\times10^{-3}$ in the square calculation. At $W=8,t=64$ the square escapes with probability 0.93678, compared with 0.99071 on the tree and 0.98673 on the cactus. [Bethe-lattice mobility calculation and threshold](https://arxiv.org/abs/1005.0342)

| $W$ | Square reference at $t=64$ ± SE | Bethe lattice | Square cactus |
|---:|---:|---:|---:|
| 1 | 0.999849 ± 0.000010 | 0.999998 | 0.999990 |
| 2 | 0.999343 ± 0.000051 | 0.999983 | 0.999962 |
| 4 | 0.994754 ± 0.000370 | 0.999574 | 0.999415 |
| 8 | 0.936776 ± 0.003886 | 0.990705 | 0.986725 |
| 16 | 0.686122 ± 0.012459 | 0.838089 | 0.779603 |

At $W=16$ the tree and cactus excess escape at $t=64$ is 0.152 and 0.093. The reference distribution contains 320 samples and the ideal-arithmetic 99% empirical Bernstein half-width is 0.087. The graph estimates at $t=256$ are 0.897 and 0.826. These are finite-time values. Late-time return is numerically more discriminating than escape alone at weak disorder because both escape probabilities round close to one.

A separate exact-diagonalization check at $W=16$ used 128 paired disorder samples in nested square domains of half-width 10 and 16. In the larger domain the escape at $t=256$ was $0.7043\pm0.0216$ (one SE) and the finite-domain diagonal ensemble gave $0.6751\pm0.0163$. Increasing the half-width shifted these estimates by $0.00168\pm0.00151$ and $0.00029\pm0.00107$, respectively, using paired SEs. The small shifts and the locality-controlled $t=64$ comparison support substantially greater late return in two dimensions. The diagonal-ensemble calculation is a finite-volume diagnostic without an infinite-volume error bound.

**Cavity numerical sensitivity.** With identical random choices at $W=4,16$, refining $h$ from $1/128$ to $1/256$ changed the tree estimates by at most $1.5\times10^{-5}$ over all reported times. At the finer grid, reducing $\eta$ from 0.02 to 0.0125 changed them by at most $1.7\times10^{-5}$, mostly at the added very short times where the taper changes the residual spectral weight. At $W=16,t=256$ the latter shift was $5.6\times10^{-9}$, compared with a conditional root SE of 0.00184 and a 48-versus-96 sweep difference of 0.00533. The finite-$\eta$ Abel return at $W=16$ decreased from 0.2516 to 0.2234 as the averaging timescale increased.

With a new seed, 2,048 tree rows, 128 sweeps, and distinct immediate children, the largest tree shifts across time were 0.00057 at $W=4$, 0.00149 at $W=8$, and 0.00594 at $W=16$. The corresponding $W=16$ shifts at $t=64$ and 256 were 0.00177 and 0.00346 in absolute value. A 1,280-row cactus with 112 sweeps, a new seed, and distinct immediate children moved by up to 0.00167 at $W=4$ and 0.00873 at $W=16$. These tests combine changes in pool size, repetition within a draw, seed, and iteration depth. They indicate the scale of graph-solver variability and give no confidence interval for the population bias.

A separate 32,768-row, two-seed regulator scan at $W=16$ found that the geometric root DOS at $E=0$ fell from $6.87\times10^{-3}$ to $2.98\times10^{-3}$ when $\eta$ fell from 0.02 to 0.0002. At $E\simeq9.74$ it fell from $1.35\times10^{-4}$ to $1.35\times10^{-6}$ over the same scan, approximately in proportion to $\eta$. At $W=38$, above the reported central threshold, the central typical DOS fell from $2.99\times10^{-4}$ to $3.92\times10^{-6}$. The second seed gave similar geometric values. These finite-regulator observations illustrate how the band centre at $W=16$ differs from a localized spectral shoulder and from the high-disorder band centre. They do not determine the mobility energy or its spectral weight.

The comparison figure shows return probability on a logarithmic scale with one-SE square reference bars. [Return comparison](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/bench/methods/M16_cavity_tmt/comparison.png)

## 5. Complexity

With $M$ energy nodes, $N$ cavity rows, $S$ sweeps, $N_r$ root draws, and $q$ requested times, the calculation costs $O(MSN + MN_rq)$ time. The two cavity buffers use $32MN$ bytes in complex128. Batched root transforms need $O(M(q+B))$ workspace for root batch size $B=64$. The energy span and thus $M$ at fixed mesh grow linearly in $W$ for this bounded disorder. Keeping $e^{\eta t_{\max}}$ bounded while suppressing aliases suggests $\eta=O(1/t_{\max})$ and $h=O(\eta/\log(1/\epsilon))$ up to constants from the error budget. The root standard error decreases as $N_r^{-1/2}$ conditional on the pool. There is no general $\epsilon$ scaling for the finite-pool bias or for the geometry error at moderate or late times. Near mobility edges the disorder and regulator can materially change the population and sweep requirements.

| Baseline calculation | Configuration | Measured single-thread wall time |
|---|---|---:|
| Bethe lattice | $N=1024, S=96, N_r=8192, h=1/128$ | 27–57 s per $W$ |
| Square cactus | Same, with plaquette Schur complement | 44–87 s per $W$ |
| Square TMT | $W=4,8,16$, 184–456 iterations, $\eta=0.01$ | 1.2–8.9 s per $W$ |
| Square reference $W=4$ | $t_{\max}=16$, 1,536 samples, order 138 | 11 s |
| Square reference $W=16$ | $t_{\max}=64$, 320 samples, order 854 | 351 s |

Baseline wall times include variable workstation contention at niceness 19. The base graph runs stayed around 0.3 GB resident memory in spot checks. For an extension from $t_{\max}=256$ to 1024 at fixed alias target, four times as many grid points take the two $N=1024$ buffers at $W=16$ from about 0.34 to 1.34 GB. At $N=2048$ the same buffers alone require 2.68 GB and exceed the worker limit. The measured $W=16$ fine-grid runs took 28–39 s. The sweep-dominated extrapolation is about 110–160 s at fixed $S$, or 440–620 s if the sweep depth also scales in proportion to time. These timing estimates assume comparable workstation load. Increasing the grid and sweep count cannot reduce square-lattice geometry error. TMT uses $O(M'\log M')$ per iteration on its padded FFT grid $M'$, plus $O(M)$ lattice Green's functions and analytic disorder averages.

## 6. Trustable regime

For exact $R=0$ graph means at $0\le t\le0.25$, the absolute geometry error is at most 0.00623 for the tree and 0.00493 for the cactus, uniformly in $W$. At $t\le0.2$ these bounds tighten to 0.00201 and 0.00147. This is a deterministic statement about the graph modification. The finite-population results require an additional numerical error estimate and carry no certified square-lattice interval.

At the first core time the largest observed discrepancies across the five disorder strengths were about 0.00214 for the tree and 0.00104 for the cactus, before reference sampling uncertainty. At $t=0.5$ they reached 0.020 and 0.010. At intermediate and late times the size and sign of the error depend on disorder and time. The method is a qualitative probe of finite-time graph dynamics, with weak reliability for square-lattice localization. TMT is a local spectral diagnostic and its time proxies have no established escape-accuracy regime.

## 7. Strengths / weaknesses / failure modes

- Functional cavity sampling retains the full same-disorder energy assignment required by the arithmetic return probability. One set of sampled resolvents supports many time points.
- The Schur recursions are exact on the surrogate graphs. Counting plaquette walks quantifies the first square-lattice geometry error and explains the small-time gain from the cactus.
- Finite pools can reuse branches and share ancestors. The resulting errors can remain visible after root sampling error and discretization shifts become small.
- Deconvolution amplifies quadrature and boundary artifacts at long times. Initializing with atomic leaf resolvents can generate reflections from the finite iteration depth.
- The tree and cactus share exponential volume growth and discard the square lattice's overlapping loops. The late-time comparison shows the resulting escape excess, especially at strong disorder.
- Geometric averaging suppresses rare spectral peaks and loses spectral mass. Renormalization imposes the initial condition while leaving the two-energy disorder correlation absent.

## 8. Generalisation

For a tree graph ball, a root-to-site resolvent is the root message times the product of path cavity messages and a factor $(-1)^d$ from the hopping, where $d$ is path length. One can Fourier transform all same-disorder path products and sum transition probabilities over the ball. A direct ball of radius $R$ has $O(3^R)$ sites. Its short-time escape coefficient is $4\cdot3^R/[(R+1)!]^2$ at order $t^{2(R+1)}$. The square $\ell_\infty$ box has coefficient $4/[(R+1)!]^2$ at the same order, because only four axial sites outside the box can be reached in $R+1$ hops. This illustrates the direct mismatch for $R>0$.

Articulation-based Schur complements extend to other trees and graphs of finite blocks. Spatial or coherent observables would require multiple resolvent entries evaluated in the same realization. Interacting statistical DMFT introduces site-dependent impurity problems and local self-energies. Computing a many-body disorder-averaged channel would additionally require appropriate multi-time correlations or vertex information.

## 9. Open ideas

- A short-time control variate could correct the deterministic $t^4$ geometry shift and use a finite exact moment calculation to estimate the residual. Its usefulness beyond the first core time remains an empirical question.
- A hierarchy of larger overlapping-cell or finite-block cavity calculations could track the time at which missing square-lattice loops dominate. Convergence in block size would need its own test.
- The finite-$\eta$ Abel diagnostic could target the squared atom masses more directly than fitting long-time Fourier traces. Rare spectral tails and the joint limits in population, sweep depth, grid spacing, and $\eta$ would still need control.

Reproduce the benchmark and comparison with `./reproduce.sh` from this method directory. The script runs each calculation through the niceness, memory and elapsed-time wrapper. The CSV records each parameter set and leaves the certified square-lattice interval fields empty.
