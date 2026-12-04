# M05_disorder_pt · Bare real-time disorder perturbation theory

## 1. Method in one paragraph

Expand the forward and conjugate amplitudes in the static on-site potential, propagate exactly under the clean hopping Hamiltonian between insertions, and average the product using the independent-site cumulants. The clean kernel factors into two one-dimensional Bessel kernels, so each space sum for a fixed choice of times and diagram factors as the square of a one-dimensional contraction. I implemented the full quadratic and quartic escape coefficients for uniform disorder, with deterministic error bounds at short times, and a faster quadratic calculation for the rest of the finite-time grid. The observable and all three radii share the same coefficients across disorder strengths.

### Canonical references

- Freeman J. Dyson, *The Radiation Theories of Tomonaga, Schwinger, and Feynman* (1949), for the time-ordered expansion. [Physical Review](https://doi.org/10.1103/PhysRev.75.486)
- László Erdős and Horng-Tzer Yau, *Linear Boltzmann Equation as the Weak Coupling Limit of a Random Schrödinger Equation* (2000). [Communications on Pure and Applied Mathematics](https://doi.org/10.1002/%28SICI%291097-0312%28200006%2953%3A6%3C667%3A%3AAID-CPA1%3E3.0.CO%3B2-4)
- Thomas Chen, *Localization Lengths and Boltzmann Limit for the Anderson Model at Small Disorders in Dimension 3* (2005). [Preprint](https://arxiv.org/abs/math-ph/0305051)
- László Erdős, Manfred Salmhofer, and Horng-Tzer Yau, *Quantum Diffusion for the Anderson Model in the Scaling Limit* (2007). [Annales Henri Poincaré](https://doi.org/10.1007/s00023-006-0318-0)

## 2. What is computed exactly and what is approximated

Put `v_x=W ξ_x` with `ξ_x∼U[-1/2,1/2]`. Write `B_d(s)=J_d(2s)` for the one-dimensional kernel with its phase factored out. The conjugate branch cancels the phase `i^(x₁+x₂)` on the forward path. The remaining Dyson phase for `a+b=n` vertices is `(-1)^(b+n/2)` for the even orders. Branch interchange supplies multiplicity two if `a≠b`. Independence equates the vertex sites within each cumulant block. At fourth order this gives three pairings, including the pairing that crosses in the contour order, and one all-equal-site block. The weights are `(W²/12)²` per pairing and `−W⁴/120` for the four-vertex cumulant. Separate pairing blocks can land on the same site, giving the correct single-site fourth moment when combined with the cumulant.

The quadratic survival coefficient is `(W²/12)(V_R−S_R)`. Define

```text
p0 = [sum_x B_x(t)^2]^2
S_R = 2 ∫₀ᵗ du (t−u) B_0(u)^2 [sum_x B_x(t) B_x(t−u)]^2
V_R = ∫₀ᵗ da ∫₀ᵗ db [sum_x sum_z B_{x−z}(t−a) B_z(a)
                                       B_{x−z}(t−b) B_z(b)]^2
```

Here `x=-R,…,R` in each one-dimensional sum and `z∈Z`. In `S_R` the two times on each branch reduce to their gap after convolution over the common equal site. The faster calculation uses this collapsed self-energy integral and forms the vertex as a Gram matrix over the two quadrature node indices. The short-time graph calculation independently uses both uncollapsed self insertions and the vertex. It evaluates every fourth-order split `(4,0),(3,1),(2,2),(1,3),(0,4)` via the branch symmetry. It integrates over the ordered simplices, truncates only the internal disorder-site sums, and evaluates the Bessel functions in binary64 with error bounds. The observable is `1−P_in`. The real-time polynomial stops at total order two or four.

The resummations in the CSV are uncontrolled. The self-energy exponential replaces the clean amplitude at lattice momentum `k` by `exp(−iε_k t−σ²F_k(t))`, where `σ²=W²/12`, `ε_k=−2(cos k₁+cos k₂)` and `F_k(t)=∫₀ᵗ(t−u)J₀(2u)² exp(iε_k u)du`. A Fourier transform gives the new box survival, to which the bare vertex `σ² V_R` is added. Its leading attenuation approaches the Fermi golden rule rate for energies with a finite regular density of states. The discrete momentum implementation checks that its linearization reproduces the collapsed self-energy term. The log-survival variants use `p0 exp(c₂/p0)` and `p0 exp(c₂/p0+c₄/p0−(c₂/p0)²/2)`, where `c₂,c₄` already include the powers of `W`. They reproduce the indicated orders wherever `p0>0`. The resummations can yield negative escape, and the log-survival variants become singular near zeros of `p0`. Output is left empty if the exponential would overflow.

## 3. Error control

For any real `w`, the `k`-th Taylor coefficient of the state at `w` has norm at most `(t/2)^k/k!`, by the ordered Duhamel expansion around `T+wξ` and unitarity. Express the probability as a constant 1/2 plus the expectation of `P_out−I/2`, whose norm is 1/2. The Leibniz rule on the two branches bounds the `k`-th derivative of the averaged probability divided by `k!` by `t^k/(2k!)`. The disorder law is symmetric, so the coefficient at degree `n+1` vanishes for even `n`. Taylor's theorem on the real segment from 0 to `W` gives the deterministic remainder

```text
|P_esc − P_esc^(n)| ≤ (Wt)^(n+2) / [2 (n+2)!],  n=2,4.
```

The centered observable and unitary expansion at real disorder strengths give this factorial bound uniformly in the box radius.

For `t≤2`, the numerical certificate starts from a unitary representation of the site equality. Use independent site phases on the unit circle, with power 1 at each vertex except the last and power minus the number of earlier vertices there. Take conjugates on the bra to supply those powers in the product. Averaging the phases enforces that all vertices of the block coincide. Before time prefactors, each graph is an average of scalar products of two chains of unitaries, the box projector, and any site-cutoff projectors.

1. For a graph with `n` vertices, insert projections onto `[-L,L]^2` at those vertices. Conjugation of the free propagator by the exponential weight `exp(θ x_j)` bounds its growth by `exp(2s sinh θ)` for each Cartesian direction. The phase gates commute with these weights. Combining the four directional tails and telescoping the inserted projections bounds each full graph error by `2n exp(2t sinh θ−θ(L+1))`. The code uses `θ=acosh((L+1)/(2t))` when positive.
2. On each branch use the variables `t_j=t∏_{k=j}^a u_k`, each with the normalized measure `k u_k^(k−1) du_k`. The simplex factor is `t^a/a!`. Holding the other variables fixed, the total absolute slope of all segment lengths in one variable `s=2u−1` is at most `t`. The free operator has norm 4, so the `m`-th derivative of the scalar product is bounded by `(4t)^m`. The implementation checks centered moments of the actual binary64 Gauss–Jacobi nodes and positive weights up to degree `2q−1` using exact rational arithmetic. It bounds the one-variable Taylor remainder by `(4t)^(2q)/(2q)!` and telescopes across variables, allowing for the quadrature mass in each remaining dimension.
3. The Bessel series uses 32 terms. The absolute omitted tail for each entry is bounded by `exp(s)(s^32/32!)²/[1−(s/33)²]` with `s` an upper bound on the segment length. A separate binary64 error accounts for rounded segment lengths via `|d J_d(2s)/ds|≤2` and the series recurrence via the standard `γ_k=ku/(1−ku)` model with `u=2^−53`. Multiplying the entry error by the coordinate-axis side bounds the error of the restricted one-dimensional matrix. Tensoring and telescoping give the graph's kernel error. Contraction and quadrature rounding use a second `γ_k` bound with the absolute graph sum majorized by the product of `exp(s A_1D)` kernels, where `A_1D` is the clean one-dimensional adjacency. A binary tree sums the quadrature entries. Additive pads absorb underflow on the supported grid. This arithmetic argument assumes ordinary IEEE-754 binary64 with the compiled contractions run without fast-math. Error assembly, rational scale factors, and outward endpoints use Arb and `nextafter`.

The certified interval adds these numerical bounds to the disorder Taylor remainder and intersects with `[0,1]`. For `t>2`, increasing the lattice cutoff and quadrature order measures numerical sensitivity. The CSV leaves the interval fields empty at those times. The reference discrepancies show that disorder truncation can dominate even when numerical refinement agrees.

**Kinetic scaling.** The exact quadratic self-energy kernel is bounded by `2D(t)`, with `D(t)=∫₀ᵗ(t−u)J₀(2u)² du`, by Cauchy–Schwarz on the truncated clean overlap. The Bessel asymptotic gives `D(t)=t log(t)/(2π)+O(t)`. For the center start, the unprojected vertex has the exact identity `E||ψ₁||²=2σ² G(t)` with `G(t)=∫₀ᵗ(t−u)J₀(2u)^4 du`. To see this, average the two on-site insertions, giving the diagonal return kernel `J₀(2u)^2`, then use the clean overlap of the two states, which supplies the same return kernel. Thus `G(t)=O(t)` and `G(t)/t` approaches a finite positive constant. Site-local propagation and energy averaging matter even within the same order. The exact zero correction to total probability comes from cancellation between both branches.

Kinetic-limit proofs use high-order, disorder-averaged estimates of oscillatory diagrams and unitarity to control partially expanded terms. The Erdős–Yau continuum Gaussian theorem and Chen's three-dimensional lattice theorem establish weak convergence of scaled Wigner observables at kinetic time `t∼W⁻²`, after summing the leading ladder terms. Erdős–Salmhofer–Yau control a longer diffusive scaling on lattices in dimensions at least three. In these proofs a Duhamel cutoff, time subdivision, or stopping at certain recollisions limits the diagram count while unitarity reduces a full remainder to suitable products of truncated amplitudes. The stated results provide asymptotic control under their hypotheses. I found no explicit finite-grid constants from these theorems for the uniform square lattice, a site delta at all band energies, and the sharp, fixed box used here. Two-dimensional tight-binding has the band-center Van Hove singularity, and the required crossing estimates and observable limits would need to be established for this setting. The linear-in-time vertex identity alone supplies no bound on all higher-order bare terms. [Erdős–Yau](https://arxiv.org/abs/math-ph/9901020), [Chen](https://arxiv.org/abs/math-ph/0305051), [Erdős–Salmhofer–Yau](https://arxiv.org/abs/math-ph/0502025), [Lukkarinen on lattice crossing estimates](https://arxiv.org/abs/math-ph/0604049)

## 4. Results

Details in [results.csv](results.csv), with the coefficients and separate crossing and fourth-cumulant contributions in [coefficients.csv](coefficients.csv). [comparison.csv](comparison.csv) records the source, sample count, and standard error of each matched Chebyshev Monte Carlo point. Reference standard errors are sampling diagnostics, and the reported deterministic intervals in the method CSV are independent of Monte Carlo.

### Independent checks

- The free escape curve agrees with the shared Chebyshev implementation within `1.33×10⁻¹⁵` over five times and three radii.
- For `R=0`, the leading `W²t⁴` and `W⁴t⁶` terms come from the four one-hop amplitudes. Expanding `t² sinc²((v_x−v_0)t/2)` gives escape coefficients −1/18 and 1/1350, respectively. The calculated scaled coefficients converge from (-0.05505490049, 0.0007343969844) at `t=1/16` to (-0.05542999946, 0.0007391501979) at `t=1/32`.
- At `t=0.25,R=10` the box captures essentially the whole norm. The quadratic self and vertex cancel to `1.39×10⁻¹⁷` and the separate quartic Gaussian pairing and fourth-cumulant groups cancel to `1.16×10⁻¹⁸` or better.
- The independent, collapsed `W²` calculation was checked against the uncollapsed graph evaluation at every certified time and radius, within the reported numerical enclosures.
- An independent local Chebyshev Monte Carlo run used 768 samples at each disorder strength. At the 76 matched points with reference escape above `10⁻⁸`, its difference from M01 was at most 2.26 combined standard errors, with a median of 0.81.

### Escape probabilities

The matched points use the M01 reference. The reference column shows its central estimate and one sampling standard error. The W4 numerical coefficients include the crossing diagrams and the uniform fourth cumulant. At `t=2, R=0`, the contributions to the survival coefficient multiplying `W⁴` are `+5.440×10⁻⁵` from crossings, `−4.411×10⁻⁵` from the other pairings, and `+1.293×10⁻⁵` from the fourth cumulant. Their sum is `+2.322×10⁻⁵`.

| W | R | t | Quadratic | Quartic | Reference ± SE |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.25 | 0.22413485 | 0.22413500 | 0.22413637 ± 0.00000075 |
| 1 | 0 | 1 | 0.9929964 | 0.9930546 | 0.9930964 ± 0.0000272 |
| 4 | 0 | 0.5 | 0.6264332 | 0.6281147 | 0.6279666 ± 0.0003490 |
| 4 | 0 | 1 | 0.9256334 | 0.9405278 | 0.9370972 ± 0.0009489 |
| 8 | 0 | 0.5 | 0.5342600 | 0.5611643 | 0.5578955 ± 0.0010558 |
| 8 | 0 | 1 | 0.7100716 | 0.9483823 | 0.8323956 ± 0.0020365 |
| 16 | 0 | 1 | −0.1521754 | 3.6607964 | 0.6362322 ± 0.0051207 |
| 4 | 3 | 4 | 0.4240554 | — | 0.5625931 ± 0.0012704 |
| 2 | 10 | 16 | 0.5505112 | — | 0.6823097 ± 0.0005723 |
| 16 | 10 | 64 | −10.1988843 | — | 0.0010353 ± 0.0002278 |

At `W=1, R=0, t=0.25`, the quartic enclosure is `[0.224134833836, 0.224135173122]` rounded here for display. Comparing the quadratic center to the entire quartic enclosure proves its error is below `3.28×10⁻⁷`, at least 248 times smaller than its standalone `8.14×10⁻⁵` bound. The Monte Carlo center is about 1.6 standard errors above the quartic interval, so it cannot resolve the error at the scale of that enclosure. At `W=4, R=0, t=0.5` the quadratic discrepancy is `1.53×10⁻³`, about 4.4 sampling standard errors. Its Taylor bound is 0.333, over 200 times the observed discrepancy. The quartic discrepancy at that point is within one sampling standard error, and its Taylor bound is 0.0444.

### First sampled quadratic failures

The first three columns use the core time grid and a relative error above 10% of the reference mean, with a reference escape floor of `10⁻⁸` to avoid dividing by a very small probability. Each crossing in these columns exceeds the threshold by more than 14 reference standard errors. The last three columns flag estimates outside the physical range by more than `10⁻⁹` on the core and extended finite-time grids. A dash means no crossing on the respective grid.

| W | >10% at R=0 | >10% at R=3 | >10% at R=10 | Outside [0,1] at R=0 | Outside [0,1] at R=3 | Outside [0,1] at R=10 |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | — | — | — | — | — | — |
| 2 | — | — | 4 | — | — | — |
| 4 | — | 2 | 4 | — | — | 4 |
| 8 | 1 | 1 | 4 | — | 2 | 2 |
| 16 | 0.5 | 0.5 | 4 | 1 | 1 | 2 |

The early negative values for `R=10, W=8,16, t=2` are small (about `−3.2×10⁻⁹` and `−2.9×10⁻⁸`). The fast quadrature refinement resolves the estimates, while the certified numerical radii are too wide to fix those signs. For an absolute discrepancy threshold of 0.1, the earliest failures on any radius are `t=8,4,1,0.5` for `W=2,4,8,16`, respectively. All core points at `W=1` stay within 0.1.

### Secular growth and resummation

The measured `D(t)/t` grows from 0.595 at `t=4` to 1.257 at `t=256`, whereas `G(t)/t` goes from 0.403 to 0.450. The exact quadratic norm on the full lattice exhibits kinetic (W²t) scaling. For the box observable, equal `W²t=16` gives quadratic discrepancies at `R=0` of about `5.0×10⁻⁵`, `3.1×10⁻⁴`, `1.15×10⁻²` and `7.1×10⁻⁴` for `(W,t)=(1,16),(2,4),(4,1),(8,0.25)`. The fixed box and oscillating clean survival supply additional scales. The time grid spans very different scattering and escape regimes even at fixed (W²t). [kinetic.csv](kinetic.csv)

At `W=8, R=0, t=0.5`, all three resummation variants increase the error relative to bare quartic. The reference is 0.55790. The momentum self-energy exponential plus bare vertex gives 0.26112, and the quadratic and quartic log-survival resummations give 0.50935 and 0.57461. The bare quartic result is 0.56116. At `W=16, R=0, t=0.5`, the self-energy exponential plus bare vertex is −1.70653 because the vertex remains additive and grows with `W²`. Near a free-survival zero the logarithmic resummation can be even less stable. At `W=4, R=0, t=1`, it gives `−6.6×10⁹` at order two and 1 to displayed precision at order four, compared with the reference 0.93710.

## 5. Complexity

For `q` quadrature nodes and `2L+1` retained sites along one axis, the main cost for the fast quadratic method is `O((R+1)q²L)` for Gram products and `O(q²+q(L+R))` memory. The spatial truncation tracks the ballistic region and the time rule resolves Bessel oscillations. At fixed radius the large-time estimate is `O(t³)` FLOP, plus Bessel evaluation.

The generic contraction costs `O((R+1)q^n L^b)` per graph of order `n` with `b` independent site blocks. Fourth-order pairings have `b=2` and the single-site cumulant has `b=1`. The binary reduction holds `O(q^n)` node values for the fixed set of radii. The cache for distinct Bessel segments is at most `O(q^n(L+R))`. The quadrature degree grows with time and with tighter tolerances through the factorial Taylor tail. The spatial cutoff depends on the exponential tail. The disorder strength reweights the coefficients and changes the work only through the numerical tolerance or required expansion order.

The quadratic column below is the fast calculation. The quartic column includes preparation and all graphs used in the certified calculation. Each row serves all three radii and all disorder strengths. These are elapsed times on the shared, niced workstation.

| Time | Fast quadratic (s) | Certified quartic (s) | Quartic rule `q, L` |
|---:|---:|---:|:---:|
| 0.25 | 0.0043 | 0.63 | 6, 8 |
| 0.5 | 0.0097 | 7.16 | 9, 9 |
| 1 | 0.0042 | 20.23 | 12, 12 |
| 2 | 0.0106 | 92.25 | 18, 17 |
| 64 | 13.13 | — | — |
| 128 | 14.13 | — | — |
| 256 | 76.04 | — | — |

The shared process also paid about 26 s for first-time Numba compilation. Peak resident memory observed during the run was about 382 MiB. The fast-path sensitivity under larger quadrature and lattice cutoffs stayed below `6.3×10⁻¹²` in the free, self-energy and vertex coefficients across the entire grid. This is a refinement measurement.

Scaling the quartic contraction from `t=2` to `t=4` with about 30 nodes and a cutoff of about 26 gives roughly 30 minutes per batch by the measured `q⁴(2L+1)²` cost. This is an extrapolation for the present quadrature and contraction, beyond the ten-minute run limit. Sixth order would introduce 15 complete pairings per time split and a third independent site index. Already at `t=1`, using the same node count and spatial cutoff would add a factor of order `q²(2L+1)≈3600` to the dominant full-pairing contractions before accounting for the additional diagrams.

## 6. Trustable regime

With exact coefficients, an absolute tolerance `ε` follows if `Wt≤[2(n+2)!ε]^(1/(n+2))`. The table reserves a margin for the numerical coefficient errors and applies to all three radii and all benchmark disorder strengths. The conditions specify a sufficient continuous time window. The CSV gives the individual bounds at the sampled times.

| Target absolute error | Certified quadratic window | Certified quartic window |
|---:|---:|---:|
| 10⁻⁶ | `Wt ≤ 0.083` | `Wt ≤ 0.335` |
| 10⁻² | `Wt ≤ 0.83` | `Wt ≤ 1.55` |

The `windows` command evaluates the numerical bound uniformly over each window. It uses the largest possible standard quadrature size and cutoff at the window endpoint for `W≥1`, and weights the individual graph defects by the sum of the unsigned Dyson prefactors at the maximum `Wt`. The exact-coefficient factors at tolerance 10⁻⁶ are about 0.0832 and 0.3360. Agreement outside these windows can be much better than the worst-case certificate and depends on the observable.

## 7. Strengths / weaknesses / failure modes

- Exact clean propagators and exact uniform-disorder cumulants preserve the infinite-lattice model and the interference diagrams.
- Deterministic error bounds are independent of disorder sampling and use common coefficients over the full disorder grid.
- The probability expansion relies on strong cancellations, especially for large boxes at short times. Tiny escape probabilities in the CSV may be unresolved with binary64 coefficients even while the absolute enclosure remains valid.
- Bare terms can exceed the physical range or miss the reference where the Taylor interval becomes wide. The uncontrolled resummations retain singular dependence on very small free survival probabilities.
- The time quadrature and partition count grow quickly with order. Neither a fixed-order expansion nor the two resummations resolve the infinite-time eigenfunction correlator.

## 8. Generalisation

A different bounded observable can be placed between the same two branches, with the probability remainder proof using the centered observable's operator norm. A bounded symmetric disorder law with independent sites changes the cumulant weights and the maximum site strength in the norm theorem. Other Bravais lattices can use their exact free kernel or certified approximations. The low-cost one-dimensional contraction relies on separable hopping and a square box. For interacting many-body systems the local state-space size and the norm of the total random potential both grow with volume. Locality and connected diagram estimates would be needed to obtain a useful thermodynamic-limit bound on local observables.

## 9. Open ideas

- Try a certified hopping-path expansion for the **escape** tails of large boxes. Paths must contain at least (R+1) hops before they contribute, which could give sharper relative accuracy when `1−P_in` nearly cancels.
- Try applying the phase-gate representation with the exact quadratic, disorder-averaged amplitude norm to a Duhamel stopping rule. The global norm eliminates one growing return-kernel factor at order two. It remains to determine whether any such cancellations control the remainder for this box observable.
- Explore shorter simplex quadrature or recurrence-based diagram integration with the existing numeric checks. Fourth order is the first point at which the improvement has a measurable chance of affecting the compute limit.

## Reproduction

Run these commands from this method directory, sequentially. `run.sh` sets the four thread limits, runs at nice 19, caps address space at 2 GB, and stops the compute process after 590 seconds.

```bash
./run.sh check
./run.sh pt
./run.sh fgr
./run.sh kinetic
./run.sh windows
./run.sh mc --w 1 --n 768 --t-max 16
./run.sh mc --w 2 --n 768 --t-max 16
./run.sh mc --w 4 --n 768 --t-max 8
./run.sh mc --w 8 --n 768 --t-max 8
./run.sh mc --w 16 --n 768 --t-max 8
./run.sh compare
```

The comparison command chooses the largest available sample count per point from the local Monte Carlo files and the shared references. The `pt` command writes the method data and coefficient diagnostics. The `fgr` command appends the momentum-resummed estimates.
