# M14 strong-disorder expansion

## 1. Method in one paragraph

For a particle initially at the origin with independent uniform site disorder, the first calculation averages the resonant two-site problem over the detuning and multiplies by the four bonds incident to the origin. A rooted numerical linked-cluster expansion then adds all connected three- and four-site shapes for the return observable. For escape through a larger box, and to measure errors of the small-cluster expansion, a second calculation diagonalizes nested Dirichlet squares and averages coupled differences between adjacent radii. One eigensolve supplies every finite time and the dephased value. The coupling isolates the effect of adding a shell, which can be much smaller than the realization-to-realization variation of the escape probability.

- P. W. Anderson, *Absence of Diffusion in Certain Random Lattices* (1958), locator expansion. [Physical Review](https://doi.org/10.1103/PhysRev.109.1492)
- M. Rigol, T. Bryant and R. R. P. Singh, *Numerical Linked-Cluster Approach to Quantum Lattice Models* (2006). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.97.187202)
- B. Tang, E. Khatami and M. Rigol, *A Short Introduction to Numerical Linked-Cluster Expansions* (2013). [Computer Physics Communications](https://doi.org/10.1016/j.cpc.2012.10.008)
- B. Tang, D. Iyer and M. Rigol, *Thermodynamics of Two-Dimensional Spin Models with Bimodal Random-Bond Disorder* (2015), full averaging for the discrete distribution. [Physical Review B](https://doi.org/10.1103/PhysRevB.91.174413)
- M. D. Mulanix, D. Almada and E. Khatami, *Numerical Linked-Cluster Expansions for Disordered Lattice Models* (2019), discrete-mode approximations for continuous distributions. [Physical Review B](https://doi.org/10.1103/PhysRevB.99.205113)
- M. Aizenman and S. Molchanov, *Localization at Large Disorder and at Extreme Energies: An Elementary Derivation* (1993), fractional moments. [Communications in Mathematical Physics](https://doi.org/10.1007/BF02099760)
- A. Maurer and M. Pontil, *Empirical Bernstein Bounds and Sample Variance Penalization* (2009), sampling bounds. [Paper](https://arxiv.org/abs/0907.3740)

## 2. What is computed exactly and what is approximated

### Dimer and rooted clusters

For hopping amplitude 1, the one-bond transition probability is
`4 sin²(t√(Δ²+4)/2)/(Δ²+4)`. The detuning density is `(W−|Δ|)/W²` on `[−W,W]`. I used the exact density and one-dimensional quadrature for the four-bond sum `D_W(t)`. For the dimer dephased value the integral gives

```text
D_W(∞) = (8/W) atan(W/2) − (8/W²) log(1+W²/4)
       = 4π/W − [16+16 log(W/2)]/W² + O(W⁻⁴).
```

Extending the detuning integral in the leading term to infinity gives
`D_W(t) = (8π/W) ∫₀ᵗ J₀(2s) ds + O(log(W)/W²)`. The extended integral of `(1−cos(t√(Δ²+4)))/(Δ²+4)` over positive detunings has Laplace transform `π/(2s√(s²+4))`, yielding the integrated Bessel function. The leading expression overestimates the dimer by at most `[32+16 log(1+W²/4)]/W²` uniformly in time. This follows by bounding `1−cos(t√(Δ²+4))≤2` in the integrals for the omitted tail and the triangular-density correction. At fixed `W`, stationary phase at `Δ=0` yields

```text
D_W(t) − D_W(∞) = −(4√π/W) cos(2t+π/4)/√t + O_W(t⁻¹).
```

The phase is `2+Δ²/4+O(Δ⁴)` at the stationary endpoint, and the triangular density vanishes at the other endpoint. These are dimer asymptotics. On the full lattice the four bonds share a root potential, their amplitudes compete, and farther sites shift the resonant energies.

For the rooted expansion let `F(S)` be the finite induced-graph escape for `R=0`, with site set `S` containing the origin. A disconnected `S` gives the result on its origin component. The weight is
`w(C) = Σ_{0∈S⊆C} (−1)^{|C|−|S|} F(S)`. For each finite graph the sum of all rooted weights equals its observable. Disconnected weights vanish by cancellation. I enumerated all rooted embeddings in the square lattice, grouped root-preserving isomorphisms, and used the same continuous uniform potentials within each evaluation of `w(C)`. The three-site embeddings comprise 6 with the root at the centre and 12 with the root at an end. The next order has 76 embeddings, including the elementary plaquette. The two-site expectation uses the dimer integral, and the higher orders use IID Monte Carlo over the exact continuous disorder law. Truncation at four sites is an approximation to the infinite-lattice sum.

At fixed W, the exact short-time expansion for `R=0` is `4t²−(7+W²/18)t⁴+O(t⁶)`. After shifting the origin potential to zero, the second local moment is 4 and the fourth is `36+Σ_neighbor Δ²`, with 36 the number of four-hop closed walks. The dimer has the same leading term and disorder-dependent fourth-order term, with the lattice constant 7 replaced by `4/3`. Closed walks through the plaquette first enter at fourth order in time. For `R=3`, the four shortest axial paths give `4t⁸/(4!)²+O(t¹⁰)`.

### Nested Dirichlet squares and resonances outside the box

For radius `L` let `P_L(t)` denote the expectation on the square `Λ_L`. The finite-time calculation diagonalizes the sample Hamiltonian and sums the probability over sites with `|x|∞>R`. For `t=inf` it computes `Σ_α |U[0,α]|² Σ_{|x|∞>R} |U[x,α]|²`, the finite-volume Cesàro value for almost surely simple eigenvalues. The numerical estimator is the mean on `L=4` plus sampled adjacent differences from `L=5` to the final radius. The two radii in a difference share the same disorder on their intersection. Different stages use independent random streams. The sum targets the finite-square mean. The identification with the infinite-lattice dephased value requires control of the large-volume limit, and the existence of an ordinary ensemble long-time limit is separate from the Cesàro calculation.

Bare stationary perturbation theory averages a term proportional to `1/Δ²` at second order. The detuning density is positive at zero, so that coefficient diverges. At finite time bare hopping perturbation gives `4 sin²(Δt/2)/Δ²`, regular at `Δ=0` but growing as `t²` there. Degenerate two-site diagonalization replaces the denominator by `Δ²+4` and saturates the mixing. The average in the resonant window is of order `1/W`.

For `R=3`, an escaping endpoint needs at least four hops from the origin. A resonant nearest-neighbour pair on the boundary transfers weight that reaches its inner site. Virtual paths can also link the origin to a resonant site several hops away. A forward locator path of length `n` has an effective coupling of order `∏_{j=1}^{n−1}(v₀−vⱼ)⁻¹`, with an amplitude sum when several paths connect the sites. For a fixed small effective coupling `J`, detuning averaging of the dephased two-site law contributes order `|J|/W`. Integrating the magnitude of each intermediate denominator with a cutoff of order one gives a heuristic scale `W⁻ⁿ (log W)^{n−1}` per path, with coordination and path multiplicities. Small intermediate detunings, shared energies, and interference invalidate a factorized estimate of the coefficient. For `1/W≪t≪1/|J|`, the effective-pair contribution is of order `J²t/W`. The typical fourth-hop coupling is small enough that the finite-time signal and the diagonal ensemble can differ even when the spatial shell corrections are small. The ball calculation includes these virtual paths and resonances through its full finite Hamiltonian.

## 3. Error control

- **Finite-time volume error is bounded deterministically.** In the interaction picture with the on-site potential, the degree-`k` Dyson term is a sum over `k`-hop walks. Each walk has magnitude at most `|t|ᵏ/k!`. The infinite and square amplitudes restricted to `Λ_R` differ only by walks which leave `Λ_L` and return to `Λ_R`. For the origin initial state these have at least `m=2L+2−R` hops. If `c_k` is the number of such walks ending inside the observation box, then
  `|P_Z²(t)−P_L(t)| ≤ min(1, 2 Σ_{k≥m} c_k |t|ᵏ/k!)`,
  where `P_Z²(t)` denotes the infinite-lattice observable. The factor of 2 uses the norms of the inside projections, and the count sums their componentwise amplitude errors. Each hop changes the diagonal coordinates `x+y` and `x−y` independently by ±1, so a product of two binomial coefficients counts all infinite-lattice walks to an endpoint. Subtracting the finite-square walk count gives exactly the number of paths that cross the boundary. The code counts walks through degree 112 and bounds the rest using `c_k≤4ᵏ` and a factorial-series geometric bound. The bound is uniform in disorder strength and holds before averaging. A simple radius estimate uses `c_k≤4ᵏ` at all degrees.
- **Direct deterministic probability intervals.** At early times an independent Dyson bound applies to the full outside amplitude. For each outside site I sum the positive walk majorant through degree 32, take an upward-rounded Euclidean norm via integer square root, then add a factorial tail before squaring. A lower bound uses the four axial sites at distance `R+1`. Their single shortest path has real phase factor at least `1−(W t/2)²/2` after removing the free hopping phase. Subtracting the higher-hop amplitudes and summing the four nonnegative squared bounds gives the lower endpoint. Integer walk counts and rational arithmetic are used before outward rounding of the output. These are the `walk_probability_bound` rows, whose endpoints apply to the exact infinite-lattice mean.
- **Sampling uncertainty.** The reported standard errors are one sample standard deviation divided by the square root of the sample size, with independent stage variances added for multilevel estimates. They are numerical estimates. High confidence for the finite-volume mean in exact arithmetic would follow by applying a two-sided empirical Bernstein inequality per stage, at a union-bound allocation, to the base in `[0,1]` and shell increments in `[−1,1]` or a tighter deterministic range. With a rigorous enclosure of each numerical sample, one could add the finite-time volume error to get certified probabilistic endpoints. The LAPACK and quadrature calculations here use floating point, and the output leaves the corresponding endpoint cells empty.
- **Observed convergence.** For the latest three adjacent radii, form `u_L = mean(|P_L−P_{L−1}|) + 2 SE(|P_L−P_{L−1}|)` on paired samples. If the maximum of the two ratios is `q≤0.8`, report `u_L q/(1−q)` as a geometric tail indicator. This uses absolute sample changes to avoid letting signed cancellations suggest convergence. The factor of 2 is a noise margin. Unseen resonances and late nonmonotone terms can invalidate the indicator.
- **All times.** If `E|U(s)[y,0]|≤C exp(−μ|y|₁)` uniformly in `s`, a direct Duhamel comparison across the `4(2L+1)` cut bonds gives a probability bias bound of `8(2L+1) Ct exp(−μ(L+1))`. The time factor comes from integrating the boundary source. Control at arbitrarily late times or in the dephased ensemble needs quantitative stability of spectral correlations under boundary changes. The diagonal ensemble and the rooted series use empirical convergence checks at long times.

## 4. Results

The independent clean-lattice check against the Bessel solution through `t=2` had a maximum absolute difference of `9.44×10⁻¹⁶`. On 192 matched disorder realizations at the four widths, the largest difference between the `L=14` eigensolve and the shared Chebyshev propagator was `7.72×10⁻¹³` at the validation times (`t≤2` for `W=8,16`, `t≤1` for `W=32,64`). On three fixed two-site systems the diagonalization agreed with the two-level transition and dephased formulas within `7.49×10⁻¹⁶`. These checks use paired inputs. Below, the comparisons of disorder averages use independent samples.

Independent quadrature of the dephased pair integrand over the signed detuning density agreed with the closed form to `2.22×10⁻¹⁶`. At `t=64` the finite-time dimer minus its dephased value was `0.109321` at `W=8` and `0.0138202` at `W=64`. The leading stationary-phase term gives `0.110756` and `0.0138446`, respectively.

### Return escape at infinite time

The square and rooted-cluster estimates at `t=inf` use the finite-volume diagonal ensemble. The ± values give one Monte Carlo standard error.

| W | Leading 4π/W | Dimer | Through 3 sites | Through 4 sites | Nested squares |
|---:|---:|---:|---:|---:|---:|
| 8 | 1.57080 | 0.97167 | 1.26382 ± 0.00522 | 1.03869 ± 0.01324 | 0.93989 ± 0.00355 |
| 16 | 0.78540 | 0.59277 | 0.77473 ± 0.00392 | 0.73153 ± 0.00883 | 0.69464 ± 0.00406 |
| 32 | 0.39270 | 0.33374 | 0.41543 ± 0.00250 | 0.40486 ± 0.00518 | 0.39905 ± 0.00285 |
| 64 | 0.19635 | 0.17890 | 0.20909 ± 0.00143 | 0.20709 ± 0.00282 | 0.20519 ± 0.00218 |

At `W=64` the isolated-pair leading term is 9.8% above the exact dimer result. Its discrepancy against the largest-square benchmark is −4.3%, compared with −12.8% for the dimer formula and +0.93% for the four-site sum. The exact detuning average controls errors within the isolated pair. Multi-site resonances and further hopping account for the difference between that model and the lattice. At `W=32` the four-site discrepancy is 0.00581, down from 0.06531 for the dimer. At `W=8` the dimer gives 1.535 at `t=1`, and the four-site sum gives 3.673 at `t=4`. Its sampling SE of 0.046 is much smaller than the discrepancy from the nested-square mean of 0.884. At `W=8,t=0.25`, the four-site result is 0.212751 versus 0.213017 from nested squares and 0.231880 from the dimer.

### Reference comparisons at finite times

Each cell gives the nested-square mean and the shared M01 Chebyshev reference, respectively. Across the 36 comparisons at `W=8,16`, the maximum absolute difference in units of combined sampling SE was 1.99 (`W=16,R=0,t=4`). The late-time M01 means at `t=64` use 256 samples for `W=8` and 64 for `W=16`. These comparisons measure agreement at the reference's sampling precision. [Shared reference CSV](../../reference/reference.csv)

| W | t | R=0, square / reference | R=3, square / reference |
|---:|---:|---:|---:|
| 8 | 1 | 0.833356 / 0.832396 | 0.00252671 / 0.00252174 |
| 8 | 8 | 0.909000 / 0.906159 | 0.347799 / 0.345928 |
| 8 | 64 | 0.933103 / 0.943240 | 0.589281 / 0.593041 |
| 16 | 1 | 0.633219 / 0.636232 | 0.000674342 / 0.000678669 |
| 16 | 8 | 0.676858 / 0.680625 | 0.0625566 / 0.0641612 |
| 16 | 64 | 0.686351 / 0.652877 | 0.120322 / 0.103563 |

The independent 256-sample Chebyshev runs at larger disorder give the comparisons below. Across all their times through `t=4` for `W=32` and `t=2` for `W=64`, the largest absolute difference is 2.09 combined sampling SE. [W=32 reference](reference_32.csv), [W=64 reference](reference_64.csv)

| W | t | R=0, square / reference | R=3, square / reference |
|---:|---:|---:|---:|
| 32 | 4 | 0.381716 / 0.365140 | 0.00298906 / 0.00242037 |
| 64 | 2 | 0.201726 / 0.207231 | 0.0000637384 / 0.0000867896 |

### Escape through the larger box

| W | Final radius L | R=3 at t=64 | R=3 dephased | Last dephased mean absolute paired change |
|---:|---:|---:|---:|---:|
| 8 | 14 | 0.58928 ± 0.00991 | 0.61780 ± 0.00891 | 0.02813 |
| 16 | 12 | 0.12032 ± 0.00492 | 0.14404 ± 0.00634 | 0.01218 |
| 32 | 10 | 0.013218 ± 0.001037 | 0.016454 ± 0.001839 | 0.001334 |
| 64 | 10 | 0.0004518 ± 0.0001322 | 0.0010326 ± 0.0002874 | 0.000000171 |

At `W=8,R=3`, the dephased estimate grows from 0.23695 at `L=4` to 0.55175 at `L=9` and 0.61780 at `L=14`. The final signed increment is +0.00343 ± 0.00356, while the mean absolute paired change is 0.02813. Finite-size variation remains appreciable even when the last signed change is small. At `t=64`, the last absolute changes at `L=12,13,14` are 0.0309, 0.0207 and 0.0160, with geometric tail indicator 0.0652. The dephased sequence at these radii has absolute changes 0.0325, 0.0313 and 0.0281, which fail the geometric acceptance criterion. No final dephased row passed that criterion at any tested width.

At `W=64,R=3` the estimated dephased mean is 2.3 times its `t=64` value. The last shells are small on the sampled realizations, but the dephased sampling SE is 28% of the mean and the base sample has an effective contribution count of about 59 out of 8,192. The observed dephased escape decreases by factors of about 8.8 from `W=16` to 32 and 16 from `W=32` to 64. These two ratios are sensitive to volume and rare-event sampling and only describe this range.

The rigorous direct interval at `W=8,R=3,t=0.25` is `[1.897×10⁻⁸, 1.379×10⁻⁷]`. The nested-square mean is `9.913×10⁻⁸`. All 80 requested square estimates and the 16 nontrivial direct probability intervals are in the results. The 920 shell rows give the signed and absolute increments, sampling SE, geometric indicator and rigorous volume bound where applicable. [Results](results.csv), [shell diagnostics](shells.csv), [convergence figure](convergence.png)

## 5. Complexity

For `D=(2L+1)²` sites, a dense symmetric eigensolve costs `O(D³)=O(L⁶)` time and `O(D²)=O(L⁴)` working memory. With the eigenvectors in hand, each finite time costs `O(D²)`, and the dephased sum costs another `O(D²)`. This amortizes the most expensive step over the full time grid. R enters the masks and the walk-locality cutoff, while W changes the relevant radii and sample variances. For fixed L the eigensolve complexity is independent of W and t. The dimer has a constant-time dephased formula. The finite-time quadrature uses `O(1+Wt)` panels for fixed phase variation per panel. Rooted embeddings grow exponentially with order, and each weight may involve up to `2^(|C|−1)` induced subgraphs before cancellations.

In a multilevel run the statistical variance is `V₄/N₄ + Σ_{L>4} V_L/N_L`, with `V_L` the variance of a paired difference. For fixed radii and comparable variances, halving Monte Carlo standard error costs four times as many samples. For stage costs `C_L`, the ideal continuous allocation for a given variance is `N_L∝√(V_L/C_L)`. Rare escape through `R=3` can make relative precision worse at strong disorder, even as the absolute error decreases. The base effective count `(Σ pᵢ)²/Σ pᵢ²` in the shell file measures how concentrated the positive escape mass is. It is a concentration diagnostic for sample contributions.

The dense pilot at `W=8` measured CPU seconds per draw of 0.0040, 0.0141, 0.0491, 0.1346, 0.1609 and 0.6386 at `L=4,6,8,10,12,14`. The symmetric-band solver agreed within `10⁻¹²` on those paired pilot samples and was slower at `L=12,14`. I used the dense solver for production. The timings vary with system load. [Pilot log](pilot.log)

| W | Final radius L | Last paired draws | Last stage wall s | Last stage CPU s | Wall s for square and cluster stages |
|---:|---:|---:|---:|---:|---:|
| 8 | 14 | 112 | 76.40 | 74.09 | 643.0 |
| 16 | 12 | 160 | 21.87 | 21.82 | 375.4 |
| 32 | 10 | 192 | 7.03 | 7.02 | 263.8 |
| 64 | 10 | 192 | 7.37 | 7.35 | 285.6 |

The four widths used 1,166 CPU seconds in the square and cluster stages, plus validation, short reference runs and postprocessing. Each base used 8,192 samples. Rooted orders three and four used 65,536 samples per graph topology. The production command session ended after writing the `W=16,L=11` stage. I resumed the remaining stages with the same seeds and sample counts.

For `t=64`, the simple `c_k≤4ᵏ` factorial bound yields volume error below `10⁻⁶` at `L=353` for `R=0` and `L=354` for `R=3`. A single dense matrix at `L=354` needs about 2.0 TB. Scaling the radius-14 pilot by the cube of the site-count ratio gives roughly four CPU-years for one such dense diagonalization. This extrapolates the conservative locality certificate with this solver. Empirical localization allows much smaller radii at high W.

Reproduce the calculation from this directory.

```bash
./run.sh validate
./run.sh pilot
./produce.sh
./run.sh plot
```

`produce.sh` runs each stage in sequence and assembles the CSV files. Each Python invocation uses one BLAS thread, niceness 19, a 2 GB virtual-memory limit, and a 570-second wall-clock stop. The spectrum from each sample is shared across both observation radii and all finite times. The wall time on a result row includes the stages needed to reproduce that row.

## 6. Trustable regime

- **Rigorous spatial bias at finite time.** On the tested grid the final squares give a volume bias below `2.35×10⁻⁹` through `t=2` for both radii and all four widths. The cutoff extends through `t=4` at `W=8` for both radii and at `W=16,R=0` with volume bias below `6.9×10⁻⁸`. These are spatial errors. Floating-point and sampling errors have the separate status described above. For `t≥8` the final-space rigorous certificate is trivial on this grid.
- **Empirical finite-time accuracy.** The `W=8,16` estimates agree with the shared reference within two combined sampling SE from `t=0.25` through 64. At `R=0,W≥32` the last shell through `t=64` is far smaller than the sampling SE, which reaches about 0.0034. At `R=3`, inspect absolute as well as relative error. The `W=64,t=64` mean has about 29% sampling SE despite small measured shell effects.
- **Dephased and rooted approximations.** The `W=8,R=3` dephased estimate still changes materially with volume at these radii. The paired changes and sampling SE describe convergence empirically at all four widths. For `W≥32,R=0`, four rooted sites give dephased estimates within 0.006 of the final nested-square means in this experiment. At `W=8` the same order fails even the probability range. The isolated dimer has a controlled asymptotic expansion for its own mean and heuristic accuracy on the lattice.

## 7. Strengths / weaknesses / failure modes

- The isolated dimer can be averaged without Monte Carlo. The exact detuning law, the dephased formula and the oscillatory approach give checks on signs, factors and disorder scaling.
- Rooted cluster averaging retains resonant competition and interference on every included induced graph. The signed expansion can oscillate or give values outside the unit interval at low order.
- Paired radii estimate changes in the boundary response more efficiently than two unrelated volume runs when most realizations are localized.
- Finite-time walk locality controls the exact volume error independently of W. At sufficiently long times that certificate becomes trivial at practical radii.
- A long-time mean can be sensitive to uncommon resonances, especially for a box with a nonzero interior. Increasing the radius or the sample count alone addresses only one source of error.

## 8. Generalisation

The spectral solver and paired-volume estimator apply to other bounded site observables and other initial states on the square, with a locality criterion depending on the support of the initial state and both operator endpoints. The walk bound generalizes to other finite-degree lattices by replacing the walk counts and the degree bound. The isolated-pair sum for a regular lattice uses that lattice's coordination number. Off-diagonal observables can depend on complex amplitude correlations, so one must track both amplitudes in the probability-error argument. The rooted inclusion–exclusion formula can be applied to connected local many-body observables when disconnected components factor appropriately. The site-basis single-particle walk count is specific to the one-particle dynamics, and dense many-body diagonalization grows exponentially in cluster size. A many-body implementation would need a local-observable Lieb–Robinson bound and an efficient finite-cluster solver.

## 9. Open ideas

- **Speculation.** Sample rare large-volume corrections by changing the conditional law of detunings near the origin and outermost axial sites, then reweight exactly. Self-energy shifts of the resonance centre would matter for designing the proposal.
- **Speculation.** Average one terminal-site potential by adaptive one-dimensional quadrature conditioned on the rest of the cluster. Near narrow avoided crossings the diagonal ensemble may gain more from this approach than from uniform samples or a discretization of every site potential.
