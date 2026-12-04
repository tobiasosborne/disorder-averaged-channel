# M01 reference Monte Carlo

## 1. Method in one paragraph

Draw independent uniform on-site potentials and propagate the centre delta state with a Chebyshev expansion of the static Hamiltonian. A Numba stencil updates the intersection of the paths that the origin can reach and the paths that can still contribute to the largest observation box. The three nested boxes share a propagation. At strong disorder, a second calculation marches on a compact Dirichlet square and bounds the exterior contribution from the time integral of the boundary flux. The sample average estimates the disorder average. The reported confidence intervals use range and variance bounds for bounded independent samples.

- H. Tal-Ezer and R. Kosloff (1984), *An accurate and efficient scheme for propagating the time dependent Schrödinger equation*. [DOI](https://doi.org/10.1063/1.448136)
- W. Hoeffding (1963), *Probability inequalities for sums of bounded random variables*. [DOI](https://doi.org/10.1080/01621459.1963.10500830)
- A. Maurer and M. Pontil (2009), *Empirical Bernstein Bounds and Sample Variance Penalization*, Theorem 4. [Paper](https://arxiv.org/abs/0907.3740)
- NIST DLMF, Bessel generating function (10.12.1) and Gaussian quadrature remainder (§3.5). [Bessel functions](https://dlmf.nist.gov/10.12), [Quadrature](https://dlmf.nist.gov/3.5)

## 2. What is computed exactly and what is approximated

With \(a=4+W/2\), \(z=at\) and \(c_k=(2-\delta_{k0})(-i)^kJ_k(z)\), the real-space recurrence computes \(T_k(H/a)\delta_0\) for \(0\le k\le K\). A path that leaves the Dirichlet square \(\Lambda_L\) and ends in \(\Lambda_R\) takes at least \(2(L+1)-R\) hops. We choose \(L\ge R_{\max}\) and \(2(L+1)-R_{\max}>K\). The tighter initial-state-A condition follows because the start is at the origin. At order \(k\) we update sites with \(\lvert x\rvert_1\le k\) and \(d_1(x,\Lambda_{R_{\max}})\le K-k\). Both domain restrictions preserve the exact box polynomial in exact arithmetic. The estimator is the clipped complement of the projected squared norm, averaged across draws.

The compact calculation evolves the finite-domain state in repeated steps of length \(h\) and bounds its boundary integral on each step. The approximation chain is restriction to a Dirichlet square, polynomial truncation per step, floating-point implementation and Monte Carlo integration. The compact-domain boundary error is assessed draw by draw.

## 3. Error control

- **Polynomial tail.** The generating function \(\exp(z(w-w^{-1})/2)=\sum_kJ_k(z)w^k\) on \(\lvert w\rvert=e^u\) gives \(\tau_K=2e^{z\sinh u-(K+1)u}/(1-e^{-u})\) as a uniform amplitude error bound for any \(u>0\). We choose \(u\) near \(\operatorname{acosh}((K+1)/z)\) and \(K\) with \(\tau_K\le10^{-13}\). The probability allowance is \(2\tau_K+\tau_K^2\). For \(m\) repeated steps, the analogous amplitude allowance is \((1+\tau_K)^m-1\le m\tau_K e^{m\tau_K}\).
- **Finite volume.** The locality calculation has zero domain error. For the compact square, write \(\Gamma\) for the hopping from interior boundary sites to the exterior. Each exterior site reached by a hop has one interior neighbour. Corners have two outgoing hops, so \(\|\Gamma\|^2=2\). Duhamel gives \(d(t)\le\int_0^t\|\Gamma\psi_L(s)\|\,ds\). The difference of any measurement probability between the normalized evolved states is at most \(\min(1,d(t))\) by the pure-state trace-distance bound.
- **Time integral.** On a slab of width \(h\), set \(f(s)=\|\Gamma\psi_L(s)\|^2\). Differentiating the Heisenberg evolution gives \(\|f^{(2q)}\|_\infty\le2(2a)^{2q}\) by the commutator norm bound. The \(q\)-point Gauss–Legendre remainder is bounded by \(2(2a)^{2q}h^{2q+1}(q!)^4/[(2q+1)((2q)!)^3]\). If \(Q\) is the numerical quadrature of the squared boundary norm and \(\eta\) bounds the state error at every node, positivity of the weights gives an exact-arithmetic upper bound \((\sqrt{Q}+\sqrt{2h}\,\eta)^2\) on the quadrature of the exact state. We add the remainder, multiply by \(h\), take a square root and sum slabs by Cauchy–Schwarz. This controls the integral between nodes.
- **Binary64.** The production calculation encloses the discrepancy of the actual SciPy coefficients from exact coefficients using an Arb DFT of \(\exp[-iz\cos(2\pi j/M)]\), with the same Bessel tail bounding aliasing above order \(M-K-1\). In the stencil, each local rounding error is dominated by the absolute stencil, whose operator norm is at most \(a\). For IEEE round-to-nearest with \(u=2^{-53}\), write \(\gamma_n=nu/(1-nu)\). Embedding the active cone in the full forced recurrence, each local error has norm at most \(6\gamma_8+2^{-900}\) while the two preceding states have norm at most 2. Since \(\|U_j(H/a)\|\le j+1\), the state error at order \(k\) is bounded by \((6\gamma_8+2^{-900})k(k+1)/2\). This bound closes the norm induction at the reported orders. The coefficient-weighted bound, standard binary64 dot-product and probability reduction bounds, and a \(tW2^{-49}\) allowance coupling the rounded 53-bit draws to continuous uniforms are included in each row. Scalar confidence calculations use exact integer reductions and Arb.
- **Compact arithmetic.** The step audit allows input state norms up to 2 and uses \(12\gamma_{16}+2^{-900}\) per recurrence update, with a larger complex dot-product allowance. Unitarity makes the endpoint error accumulate additively over steps, and the bound closes the induction for the initial-state norm. Arb encloses the exact Gaussian nodes and weights. The node-location allowance uses \(\|e^{-iH_Ls}-e^{-iH_Ls'}\|\le a|s-s'|\). Relative weight bounds and the nonnegative floating-point power sum give an upper enclosure on the numerical contribution to the boundary integral. Arb then evaluates the analytic remainder and the slab Duhamel bounds. Exploratory compact pilots used estimated floating-point allowances. [FLINT Gauss–Legendre documentation](https://flintlib.org/doc/algorithms/special-functions/legendre.html)
- **Statistics.** At each grid point the exact samples lie in \([0,U]\), with \(U=1\) unless a smaller interaction-picture hopping bound applies. That bound squares the norm tail \(\sum_{k\ge R+1}(4t)^k/k!\), evaluated using a geometric majorant. It also caps the reported interval. For either sampling inequality we use failure probability \(\delta/2\), where \(\delta=10^{-3}\) per number. Hoeffding contributes \(U\sqrt{\log(4/\delta)/(2n)}\). The two-sided empirical Bernstein contribution is \(\sqrt{2\log(8/\delta)/n}\,s+7U\log(8/\delta)/(3(n-1))\), with sample standard deviation \(s\). The sample mean can shift by the mean of the per-draw errors, and the sample standard deviation by their Euclidean norm divided by \(\sqrt{n-1}\). We use the smaller adjusted radius after allocating the failure probability. The certificates are pointwise under the standard independent-draw model and the stated floating-point model. The recorded \(\mathrm{stderr}=s/\sqrt n\) is the usual empirical standard error.


## 4. Results

The independent free-lattice Bessel product, the shared stencil implementation, a larger-volume check of the Duhamel allowance and a direct quadrature check are recorded in `validation.json`. The pointwise production outputs are in `results.csv`. The local `reference.csv` adds sample counts and standard errors and has the same contents as the published copy. Each recorded wall time covers a batch of nested radii and, when applicable, multiple times.

The largest free-lattice probability discrepancy was \(1.33\times10^{-15}\). The maximum difference from the shared code for the tested disordered inputs was \(4.44\times10^{-16}\). Sign reversal and pruning produced identical results in those checks. On a compact test instance the time-stepped and global finite-volume wavefunctions agreed to \(1.21\times10^{-14}\) in maximum amplitude difference. At \(t=16\) increasing its Dirichlet domain changed the probabilities by at most \(6.99\times10^{-6}\), with a certified volume allowance of \(0.0381\).

| \(W\) | \(t\) | \(N\) | \(P_{\rm esc}\), \(R=10\) | 99.9% interval, rounded outward | CLT standard error | Quick reference v0 |
|---:|---:|---:|---:|:---|---:|---:|
| 1 | 64 | 1,024 | 0.968598 | [0.94770, 0.98949] | 0.000093 | 0.968222 |
| 2 | 64 | 1,024 | 0.897129 | [0.87532, 0.91893] | 0.000307 | 0.896225 |
| 4 | 64 | 1,024 | 0.650740 | [0.62616, 0.67532] | 0.000962 | 0.651631 |
| 8 | 64 | 1,024 | 0.132493 | [0.10611, 0.15888] | 0.001388 | |
| 16 | 64 | 512 | 0.001450 | [0, 0.04332] | 0.000196 | |
| 4 | 128 | 512 | 0.759647 | [0.71286, 0.80643] | 0.001355 | |
| 16 | 128 | 256 | 0.001957 | [0, 0.08599] | 0.000420 | |
| 16 | 256 | 256 | 0.002550 | [0, 0.08661] | 0.000397 | |

The quick reference supplied 81 matching rows at \(W=1,2,4\). All published intervals overlapped on that sub-grid. At \(R=10,t=0.25\), cancellation makes relative or standard-error-based comparisons of the numerical sample means misleading. For example, at \(W=1\) the two means differed by \(6.0\times10^{-16}\). The deterministic support cap applies regardless of this sensitivity.

The largest time with a resolved change was \(t=128\) at \(W=4,R=10\). On paired draws the change from 64 to 128 was \(0.11101\), with pointwise 99.9% interval \([0.0253,0.1967]\). At \(W=16,R=10\) the paired change from 128 to 256 was \(0.000593\), with an interval spanning zero. These paired estimates are in `paired.csv`.

The \(W=16\) compact runs used \(L=40,h=4\). At \(t=256\) the mean allowed probability error from the boundary was \(5.94\times10^{-5}\) and the largest per-draw allowance was \(0.00399\). The probability allowances for polynomial truncation and arithmetic were \(9.8\times10^{-12}\) and \(1.4\times10^{-8}\), respectively. The Hoeffding and empirical Bernstein contributions for \(R=10\) were 0.1273 and 0.0840. Sampling therefore controls the width of the final interval. At \(L=32\) the exploratory mean boundary allowance at \(W=8,t=128\) was 0.886, compared with \(9.4\times10^{-4}\) at \(W=16,t=256\).

At \(W=16,t=64,R=10\), the median draw was \(3.33\times10^{-4}\) and the 99th percentile was 0.0172. The top decile contributed 68.8% of the sum of the 512 draws. The histogram shows a strongly right-skewed probability distribution. As a check on a resonance explanation, the mean \(R=0\) escape was 0.797 for the 195 draws with at least one centre-neighbour detuning below 1. It was 0.453 for the 59 draws with all four detunings at least 4. This nearest-neighbour statistic shows a much weaker association with \(R=10\) escape. The histograms and bin-level summaries are exploratory.

![Histograms of the per-draw escape probabilities](sampling_histograms.png)

Run `./produce.sh` to reproduce the production data. The optional argument `--publish` copies the augmented table to the shared reference path. Run `./run.sh analyze` to regenerate the histogram, cost forecasts and reference comparison from the saved draws.

## 5. Complexity

Writing \(z=at\), the Cauchy bound achieves a prescribed tail \(\tau\) with \(K=z+O(z^{1/3}\log^{2/3}(z/\tau))\) for large \(z\) and small relative excess degree. The forward and backward path conditions leave \(O(\min(k,K-k+2R_{\max})^2)\) sites at step \(k\). At fixed \(R_{\max}\), exact-locality stencil cost is \(O(K^3)\) per draw and the padded arrays take \(O((K+R_{\max})^2)\) memory. Projection and evaluation add \(O(K R_{\max}^2)\) moment storage and \(O(n_t K R_{\max}^2)\) work for \(n_t\) requested times. Compact propagation at fixed step \(h\) and half-width \(L\) uses \(O((t/h)(K_h L^2+qK_hL))\) work, including the boundary products. Maintaining a target compact-domain error may require increasing \(L\) with \(t\).

An absolute sampling half-width \(\epsilon\) needs \(\lceil U^2\log(4/\delta)/(2\epsilon^2)\rceil\) draws for the Hoeffding contribution. The empirical Bernstein prediction scales as \(O(s^2\log(1/\delta)/\epsilon^2+U\log(1/\delta)/\epsilon)\). For a relative target \(r\), use \(\epsilon=rP_{\rm esc}\). A plug-in estimate using the measured mean and variance describes anticipated cost. The data-dependent interval supplies the certificate for the actual run.

The single-thread exact-locality CPU seconds per draw include all three radii.

| \(W\) | \(t=16\) | \(t=32\) | \(t=64\) |
|---:|---:|---:|---:|
| 1 | 0.00481 | 0.0138 | 0.0908 |
| 2 | 0.00409 | 0.0236 | 0.109 |
| 4 | 0.00923 | 0.0341 | 0.173 |
| 8 | 0.00894 | 0.0533 | 0.391 |
| 16 | 0.0188 | 0.0945 | 0.687 |

At \(W=4,t=128\) this reached 0.927 seconds. Timings cover draws and propagation and exclude one-time setup. Recorded draw CPU time across the preview, production runs and pilots totalled 0.91 hours. The longest recorded draw batch took 186 seconds wall time.

At a target half-width of 0.01 and full range \([0,1]\), Hoeffding requires 41,471 draws. With the \(t=64,R=10\) measured variances, the plug-in Bernstein forecasts were approximately 2,160 at \(W=1\), 2,790 at \(W=4\), and 2,190 at \(W=16\). A 10% relative half-width for the small \(W=16,R=10,t=64\) escape probability forecasts 203,000 draws and 38.7 CPU-hours with exact locality, using the observed standard deviation.

The following exact-locality extrapolations scale measured \(t=64\) cost by the ratio of \(K^3\), keep the variance estimate fixed, and exclude interpreter overhead from the array memory estimates. The total cost column uses the plug-in Bernstein forecast for half-width 0.01 at \(R=10\).

| \(W\) | \(t\) | CPU seconds per draw | Array memory (GiB) | Total CPU hours |
|---:|---:|---:|---:|---:|
| 1 | 1,000 | 205 | 0.67 | 123 |
| 4 | 1,000 | 424 | 1.17 | 329 |
| 16 | 1,000 | 1,961 | 4.51 | 1,191 |
| 1 | 10,000 | \(1.88\times10^5\) | 61.6 | \(1.13\times10^5\) |
| 4 | 10,000 | \(3.94\times10^5\) | 109 | \(3.05\times10^5\) |
| 16 | 10,000 | \(1.87\times10^6\) | 433 | \(1.14\times10^6\) |

Extrapolating the fixed-step \(W=16,L=40\) runtime of 0.579 CPU seconds per draw at \(t=256\) gives 2.26 and 22.6 CPU seconds per draw at \(t=10^3\) and \(t=10^4\), respectively. These timings assume a fixed domain. The corresponding boundary error budgets would have to be established at those times.

## 6. Trustable regime

Production confidence intervals apply row by row to init A, with 99.9% confidence under the stated independent-draw and arithmetic model. The short-time deterministic cap can resolve tiny values in absolute units, while sample means from \(1-\|P_R\psi\|^2\) have limited relative meaning there. The significant late-time changes are statements about pairs of finite observation times.

Across all five disorders and three radii, the largest reported absolute deviation from the estimate to a confidence endpoint was at most 0.00657 through \(t=2\), 0.01067 through \(t=8\), and 0.08168 through \(t=64\). The large-(W) extension reaches \(t=256\) with a mean volume error below \(6\times10^{-5}\) at \(W=16\). The \(R=10\) interval there supports an absolute upper bound of 0.08661. Resolving relative changes of order 10% at this escape scale requires substantially more draws.

## 7. Strengths / weaknesses / failure modes

- The estimator targets the quenched average directly. Parameter changes require new draws and propagations, with all nested radii collected from the same recurrence.
- Exact locality eliminates finite-volume bias from the core grid. The compact-domain alternative yields a realization-wise boundary error with an explicit time integration guarantee.
- The \(1-\|P_R\psi\|^2\) evaluation loses relative digits for very small escape probabilities. The deterministic hopping bound then controls absolute error. Direct evaluation of the exterior probability would be the appropriate representation for relative accuracy there.
- A small empirical variance can give a small CLT standard error well before the fully controlled interval becomes narrow. The finite-sample Bernstein term continues to account for rare samples that a run could miss.
- At weaker disorder or longer times, the integral of the boundary norm can become large even when an observable shows little sensitivity to a particular boundary. A larger domain then increases both stencil and quadrature costs.
- The sublattice sign \(G_{xx}=(-1)^{x_1+x_2}\) gives \(GH(v)G=-H(-v)\). Reality of \(H\) gives equal probabilities for \(v\) and \(-v\). The two samples in a sign pair supply identical observables, so this is a code check. Rotations and reflections of the potential preserve the escape probability for the central site and square boxes.

## 8. Generalisation

The same sampling and polynomial tools give bounds for other bounded local observables of the channel. The initial support and observable support determine the causal region for each moment, and changes of lattice degree alter the norm bound and growth of the region. Sampling initial random signs can estimate init B traces, with the extra trace-sampling variance included in the independent-draw bound. Init C requires replacing the point source with an extended source. In an interacting many-body system, the configuration-space wavefunction grows exponentially with the number of sites. Spatial locality can still be useful for reduced or local observables, provided the chosen many-body representation supplies its own controlled approximation.

## 9. Open ideas

- **Speculation.** Direct exterior-amplitude propagation with a tail scaled to the hopping-induced support bound could recover relative accuracy at the first times.
- **Speculation.** An adaptive compact domain with time-local boundary bounds might trade domain size against the Monte Carlo interval. Bounds on individual draw errors would let one retain hard instances in the statistical analysis even if their domains are more expensive.
- **Speculation.** Importance sampling over near-resonant on-site configurations could improve small-escape relative error. A useful variant would need a quantitative likelihood-ratio tail bound for its weighted observable.
