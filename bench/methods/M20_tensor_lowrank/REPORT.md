# M20 tensor low-rank compression

## 1. Method in one paragraph

I measure Schmidt spectra of the disorder-enlarged wavefunction across three spatially organized cuts. The main diagnostic uses crossed disorder draws, with an independent Legendre calculation for one cut. I then use block Schmidt factors to carry the coefficient state between Taylor steps on a reachable polynomial graph. Every step pays for the actual discarded state norm and the flux from the graph into the omitted space. The observable is the squared projection onto escaped particle sites, averaged over uniform static disorder. The purification and augmented-space formulations are due to Belén Paredes, Frank Verstraete and Juan Ignacio Cirac, *Exploiting Quantum Parallelism to Simulate Quantum Random Many-Body Systems* (2005), and Abhijit Mookerjee, *A New Formalism for the Study of Configuration Averaged Properties of Disordered Systems* (1973). Schmidt truncation of unfoldings is a building block of Ivan V. Oseledets, *Tensor-Train Decomposition* (2011). [Paredes et al.](https://doi.org/10.1103/PhysRevLett.95.140501) [Mookerjee bibliography](https://abhijitmookerjeesgroup.yolasite.com/publications.php) [Oseledets](https://doi.org/10.1137/090752286)

## 2. What is computed exactly and what is approximated

The enlarged Hamiltonian acts in each disorder fibre as the physical Hamiltonian. Its seed is the particle at the origin times the constant in every local uniform-disorder space. The Legendre coefficient joining degrees $j-1$ and $j$ on the particle site is $Wj/(2\sqrt{4j^2-1})$. Hopping changes the particle position and leaves all degrees fixed. Parseval identifies the squared norm in escaped particle sites with the benchmark probability. The sparse basis includes the states reachable within graph depth $d$ with total degree at most $p$. It uses the M09 normalized square-symmetry orbit sums and keeps the matrix for all outgoing edges. This basis truncates local degree, joint degree and spatial reachability together. Multiplying each basis state by $(-i)^{|x|_1+\sum_j n_j}$ reduces the time evolution of the real seed to real skew-symmetric propagation without changing probabilities.

For evolution I split off the origin ancilla. It is fixed under the lattice symmetry, so its degree is an independent row index in the orbit representation. A column encodes the particle and the other ancillas. For each such column the admissible origin degrees form an uninterrupted prefix starting at zero. A path to origin degree $j$ can reach degree $j-k$ by replacing every intermediate origin degree $n$ by $\max(0,n-k)$ and deleting the resulting self-steps. I group columns with the same prefix length, forming rectangular coefficient blocks. I evolve a step with a Taylor polynomial, obtain approximate leading singular subspaces of each block from its small left Gram matrix, and store the retained factors. Full blocks are stored directly when that requires fewer amplitudes. The rank reported is the sum of allocated ranks across blocks, with dense blocks counted at their maximal rank. The `tol` mode selects singular components at fixed per-step norm tolerance. The `hybrid` mode screens small columns before selecting singular components. The `rank2` mode caps each block at rank two. The full graph is needed during propagation. The stored factors are decoded at the start of the next step.

For diagnostics the origin and near cuts put the entire particle index with the disorder at the origin or in the Manhattan-radius-one diamond, respectively. The spatial cut places the particle occupation and the disorder at each site on its own side of the line $x_1=0$, with the line included on the left. The reduced density matrix is block diagonal in left particle number. Its spectrum combines the two sectors for a particle on the left or on the right. Two independent lists of $m$ draws for the disorder on either side give an empirical product measure. I propagate all $m^2$ crossed fibres by Chebyshev on a Dirichlet square. The amplitude unfolding has weights $1/m$ and uses the particle index on the appropriate side. The normalized squared singular values are the reported weights. The empirical near-cut rank is at most $m$ and the spatial rank is at most $2m$. I also estimate finite-box purity with a U-statistic that removes all repeated near or far draw indices from the four-fibre product in the squared Gram norm. This removes the finite-sample diagonal contribution in expectation. The empirical eigenvalues, entropy, rank, purity estimates and box-change comparisons are numerical diagnostics.

## 3. Error control

Let $P$ denote the retained graph, $A=PHP$, $B=(1-P)HP$, and $u$ the decoded step input. Infinite-volume Duhamel gives
$$
\|e^{-ihH}u-e^{-ihA}u\|\le \int_0^h \|B e^{-isA}u\|\,ds.
$$
This single flux includes all local ancilla levels outside the graph and all sites outside the graph. Every omitted orbit receives the sum of its incoming amplitudes. Cauchy–Schwarz bounds the integral by the square root of $h$ times the squared-flux integral. The latter uses a Gauss–Legendre panel. With $a=4+W/2$, the $2g$th derivative of the squared flux has absolute bound $a^2(2a)^{2g}\|u\|^2$ by repeated commutation with $A$. The quadrature remainder has magnitude at most this derivative bound times $h^{2g+1}(g!)^4/[(2g+1)((2g)!)^3]$. The Taylor remainder in evaluating the unitary at panel nodes or the endpoint is at most $(as)^{K+1}\|u\|/(K+1)!$ by the integral form of the remainder.

For numerical errors I use the individually checked Arb coefficient conversion from M09. The entrywise absolute matrices for $A/a$ and $B/a$ have operator norm at most one by compression of the absolute hopping and diagonal multiplication matrices. Each sparse row has at most six nonzero entries. Under standard binary64 round-to-nearest sparse and dense multiply/add arithmetic, the componentwise matvec perturbation is at most $64u_{64}$ times the absolute-matrix action on the absolute input, with an additive allowance for subnormals. The scaled Taylor recurrence therefore allows a norm perturbation of $128ku_{64}(ah)^k\|u\|/k!$ in term $k$. This covers the checked coefficient errors, sparse accumulation and scalar scaling by induction. The code only uses $ah\le3$ and $K\le32$. Arb encloses the quadrature nodes and weights, the Taylor coefficient conversions, the remainder formulas and the final endpoints. Dense reductions use $4nu_{64}$ for a reduction of length $n$, plus an additive subnormal allowance.

The computed difference between the step polynomial and the decoded compressed state bounds compression once subtraction, norm reduction and possible variation between decodings are enclosed. Each factor contraction uses the product of the Frobenius norms times the dot-product error factor of its inner dimension. The same residual check covers dropping columns, the SVD approximation and the hard cap. The certificate requires no accuracy guarantee from the eigensolver. Unitarity allows summing the flux, evaluation and compression errors in state norm. The probability interval intersects the projector triangle bounds for escape and its complement with the trace-distance bound for the normalized approximation. If $r$ is its norm before normalization and $e$ the state error, the trace-distance allowance is $e/\sqrt{r}$ from the overlap identity for the two states. CSV intervals are rounded outwards and clipped to the physical range. They are deterministic under the stated arithmetic model.

For the Legendre diagnostic the distance to the set of matrices of rank at most $r$ is the square root of discarded Schmidt weight before normalization. It is 1-Lipschitz in Hilbert norm. The reported graph state error therefore bounds the effect of graph and propagation error on this distance. Its computed eigenvalues are ordinary floating-point diagnostics. The crossed-sample eigenvalues and finite-volume comparisons have no continuum error certificate.

## 4. Results

The free infinite-lattice solution fell inside all 8 deterministic check intervals, with largest point error 4.36e-11. The free crossed diagnostic reproduces the one-weight near spectrum and the two-weight spatial spectrum (a particle falls on either side), with maximum eigenweight error 3.35e-08. Across 72 disordered fibre checks against the shared Chebyshev code, the maximum probability difference was 2.01e-07. See [validate_free.csv](validate_free.csv), [diagnostic_free.csv](diagnostic_free.csv), [validate_fibres.csv](validate_fibres.csv), and [anderson.py](../../common/anderson.py).

**Schmidt diagnostics.** Entries are entropy in nats / rank to discard at most 0.001 of the squared norm. The raw spectra and the ranks for 0.001 norm error (discarded weight 1e-06) are in the diagnostic CSVs. The baseline uses 80 draws per side. Spatial cuts are often less entangled than the cuts holding the entire particle register on one side.

| W | t | Origin + particle | Near + particle | Spatial |
| --- | --- | --- | --- | --- |
| 1 | 0.5 | 0.031 / 4 | 0.005 / 1 | 0.510 / 2 |
| 1 | 1 | 0.194 / 18 | 0.102 / 15 | 0.717 / 5 |
| 1 | 2 | 0.596 / 52 | 0.510 / 50 | 0.814 / 13 |
| 1 | 4 | 1.305 / 77 | 1.233 / 77 | 1.031 / 47 |
| 1 | 8 | 2.318 / 80 | 2.269 / 80 | 1.437 / 128 |
| 4 | 0.5 | 0.311 / 11 | 0.060 / 7 | 0.507 / 3 |
| 4 | 1 | 1.465 / 36 | 0.841 / 31 | 0.904 / 9 |
| 4 | 2 | 3.127 / 75 | 2.817 / 76 | 1.553 / 30 |
| 4 | 4 | 4.052 / 80 | 4.055 / 80 | 2.525 / 130 |
| 4 | 8 | 4.280 / 80 | 4.315 / 80 | 3.519 / 159 |
| 16 | 0.5 | 1.163 / 24 | 0.258 / 16 | 0.454 / 6 |
| 16 | 1 | 2.554 / 61 | 1.201 / 58 | 1.003 / 21 |
| 16 | 2 | 3.519 / 79 | 2.606 / 79 | 1.876 / 74 |
| 16 | 4 | 3.861 / 80 | 3.450 / 80 | 2.760 / 146 |
| 16 | 8 | 4.068 / 80 | 3.982 / 80 | 3.524 / 157 |

For the particle-plus-origin cut at $W=4$, the Legendre calculation resolves the distribution directly in polynomial coefficients. The gap to crossed sampling grows as the sample rank approaches its ceiling. Ranks are shown for the weight and norm tolerances, in that order. The graph-state allowance includes M09 propagation and boundary flux.

| t | Legendre entropy | Crossed entropy | Legendre ranks | Crossed ranks | Graph state error allowance |
| --- | --- | --- | --- | --- | --- |
| 0.25 | 0.037 | 0.037 | 5 / 19 | 4 / 17 | 4.05e-08 |
| 0.5 | 0.314 | 0.311 | 12 / 41 | 11 / 39 | 8.23e-08 |
| 1 | 1.526 | 1.465 | 42 / 128 | 36 / 77 | 1.22e-05 |

For $W=16$ the near-cut entropy at $t=32$ looks close to a plateau at 4.280 nats with 80 draws per side. The independent 128-draw run gives 4.753 nats. The larger run below nests 96 draws within 192. At $t=64$, rank 32 leaves 70.2% of the empirical near-cut weight at 192 draws per side. The fixed-rank tail and entropy both change substantially with sample count. Purity is the diagonal-corrected finite-box estimate. It is a different statistic from the entropy, and each value still has sampling and box error.

| Cut | t | Draws per side | Entropy | $r_{.001}$ | Weight beyond 32 | Purity estimate |
| --- | --- | --- | --- | --- | --- | --- |
| near1 | 16 | 96 | 4.396 | 96 | 0.453 | 0.003357 |
| near1 | 32 | 96 | 4.468 | 96 | 0.488 | 0.0004195 |
| near1 | 64 | 96 | 4.479 | 96 | 0.495 | 0.0001147 |
| near1 | 16 | 192 | 5.035 | 192 | 0.627 | 0.003617 |
| near1 | 32 | 192 | 5.145 | 192 | 0.682 | 0.0005457 |
| near1 | 64 | 192 | 5.171 | 192 | 0.702 | 8.757e-05 |
| spatial | 16 | 64 | 4.019 | 128 | 0.320 | 0.03566 |
| spatial | 32 | 64 | 4.347 | 128 | 0.388 | 0.01199 |
| spatial | 64 | 64 | 4.506 | 128 | 0.423 | 0.003237 |
| spatial | 16 | 128 | 4.500 | 254 | 0.416 | 0.0336 |
| spatial | 32 | 128 | 4.927 | 255 | 0.519 | 0.01145 |
| spatial | 64 | 128 | 5.159 | 255 | 0.589 | 0.003131 |

With the largest sampling budget the near-cut purity estimates at successive time doublings are 0.00362, 0.000546, and 8.76e-05. The corresponding plug-in Rényi-2 entropies are 5.62, 7.51, and 9.34 nats. They are consistent with continued, roughly logarithmic growth over these doublings. For exact purity $\operatorname{Tr}\rho^2$, Cauchy–Schwarz requires $r\ge(1-10^{-3})^2/\operatorname{Tr}\rho^2$ to keep all but 0.001 of the squared norm. Plugging in the latest numerical purity gives a rank scale of 11,397. Its reliability depends on the finite-box and sampling errors in the purity estimate. At $t=64$ the paired near-cut purity estimates are 8.19e-05 at $L=8$ and 8.25e-05 at $L=12$.

Paired strong-disorder runs changed the entropy by at most 0.000158 nats across the tested cuts and times when the box radius increased from 8 to 12. At weak and intermediate disorder, the late-time check increased the box radius from 28 to 36, at fixed draws, giving a maximum entropy change 0.00648 nats. The squared particle radius in the $W=1$ near-cut run was 731 at $t=16$, compared with 6.34 at $W=16,t=64$. Doubling time from $t=8$ to $t=16$ multiplies the squared radius by 3.39 at $W=1$ and 2.01 at $W=4$, closer to ballistic and diffusive growth, respectively, over that octave. The strong-disorder wavepacket remains much more concentrated on these tests, while the near-cut spectra remain broad. The sampled ranks reach their ceiling. Saturation of the continuum rank and entropy remains unresolved. The empirical weak-disorder growth is consistent with the increasing number of sites sampled by the moving particle. Strong-disorder amplitudes retain disorder-dependent phases and resonant contributions even when the particle density spreads slowly. These observations establish no asymptotic growth law. This is a wavefunction diagnostic distinct from M10's closed Sobol’ indices of the scalar escape integrand. [M10](../M10_uq_sampling/REPORT.md)

**Escape.** The results file contains 124 deterministic rows, including 46 primary grid cells. The table shows selected `tol` results and M01 reference means with one standard error. These are comparison values. The last column uses the deterministic state certificate. There are 0 disjoint enclosures between the `tol` results and the production reference's reported probabilistic intervals.

| W | R | t | M20 | Reference ± SE | M20 enclosure |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 0.99305385 | 0.99309638 ± 2.7e-05 | [0.993047, 0.99306] |
| 1 | 0 | 2 | 0.97429822 | 0.97426753 ± 2.6e-05 | [0.973874, 0.974719] |
| 1 | 3 | 2 | 0.34330557 | 0.34332904 ± 1.4e-05 | [0.341989, 0.344622] |
| 1 | 3 | 4 | 0.8597518 | 0.85982593 ± 8.2e-05 | [0.0219303, 1] |
| 2 | 3 | 2 | 0.30557157 | 0.30550434 ± 4.9e-05 | [0.299519, 0.311624] |
| 4 | 0 | 1 | 0.93789426 | 0.93745319 ± 0.00033 | [0.937877, 0.937912] |
| 4 | 3 | 2 | 0.20026577 | 0.20025745 ± 0.00012 | [0.180834, 0.220689] |
| 4 | 3 | 4 | 0.48161146 | 0.56250485 ± 0.00051 | [0, 1] |
| 8 | 0 | 1 | 0.83210705 | 0.83200439 ± 0.00073 | [0.830929, 0.833281] |
| 16 | 0 | 0.5 | 0.41234241 | 0.41296045 ± 0.00068 | [0.412247, 0.412438] |
| 16 | 0 | 1 | 0.63386491 | 0.63491316 ± 0.0013 | [0.577243, 0.690487] |
| 16 | 3 | 2 | 0.0022446588 | 0.0096470412 ± 5e-05 | [0, 1] |
| 16 | 3 | 4 | 0.001840006 | 0.033871609 ± 0.00034 | [0, 1] |

At $W=4,t=4$ the two cutoff choices both have vacuous enclosures. The primary graph gives $P_{\rm esc}=0.48161$ at $R=3$, and changing the cutoffs gives 0.56629. At $W=16$ the estimates for the larger box also deteriorate at late times, as the graph excludes configurations reached after repeated on-site phase evolution. For the hard cap at $W=4,t=1$, the cumulative compression allowance is 0.0544 and the $R=0$ estimate moves by 0.0013 relative to `tol`. The bound tracks the loss of the joint wavefunction, which can exceed the observable error. [results.csv](results.csv) [Production reference](../../reference/reference.csv) [M04](../M04_time_series/REPORT.md)

![Schmidt entropy, fixed-rank tails and state-error allowances](rank_scaling.png)

## 5. Complexity

For $N$ retained orbits and $M$ omitted neighbours, one step uses $O(KN+gKN+gM)$ work for $K$ Taylor powers and $g$ quadrature nodes, and carries $O(KN+gN+gM)$ working values. For a block of $n$ columns and $b$ admissible origin degrees, the Gram matrix and eigenvectors cost $O(b^2 n+b^3)$ and applying the selected subspace costs $O(rbn)$. Its stored payload is at most $bn$ or $r(b+n)$. The graph, layout and working arrays remain present even if payload shrinks. Switching the requested $R$ only changes the final probability mask. I use local step length $h=0.25$ and 10 quadrature nodes. With a fixed graph, costs grow linearly in the number of steps. For stronger $W$ the Taylor order and omitted-space amplitudes grow. To reduce a local tolerance, the discarded singular weight budget scales quadratically in that tolerance, with rank determined by the observed spectrum.

The `tol` rank and payload below use a per-step norm selection target 1e-05. Times are cumulative step and compression wall seconds, excluding graph and index construction and the extra coordinate-loss comparison. Hybrid payloads and their additional integer gather indices are counted separately. The last comparison column gives the number of largest-magnitude coordinates needed to stay within the hybrid step's measured state loss, on the same polynomial graph just before compression. That comparison is numerical. Sparse coordinates also require indices. Screening can reduce the block payload substantially. At $W=4,t=1$ the hybrid uses 149,524 amplitudes against 166,647 sparse coordinates at the same local loss. With binary64 amplitudes and 32-bit indices, their respective payloads are 2.12 MB and 2.00 MB. The extra cost of building the graph and expanding the Taylor powers remains even where the compressed payload is small.

| W | t | Rank | Block amplitudes / orbit count | Hybrid amplitudes | Hybrid indices | Coordinates at hybrid loss | Step s | Compression s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.25 | 6 | 9,179 / 350,714 | 225 | 415 | 132 | 0.176 | 0.005 |
| 1 | 0.5 | 8 | 64,735 / 350,714 | 1,166 | 1,978 | 790 | 0.323 | 0.009 |
| 1 | 1 | 11 | 294,436 / 350,714 | 17,145 | 21,903 | 11,665 | 0.662 | 0.020 |
| 1 | 2 | 14 | 350,704 / 350,714 | 269,533 | 269,533 | 261,943 | 1.363 | 0.043 |
| 1 | 4 | 15 | 350,714 / 350,714 | 347,867 | 347,867 | 347,505 | 2.749 | 0.088 |
| 4 | 0.25 | 9 | 2,833 / 331,037 | 571 | 1,948 | 446 | 0.264 | 0.009 |
| 4 | 0.5 | 13 | 8,778 / 331,037 | 3,941 | 15,523 | 3,825 | 0.525 | 0.018 |
| 4 | 1 | 28 | 249,216 / 331,037 | 149,524 | 230,849 | 166,647 | 1.069 | 0.040 |
| 4 | 2 | 43 | 330,989 / 331,037 | 330,437 | 330,437 | 330,159 | 2.146 | 0.076 |
| 4 | 4 | 45 | 331,037 / 331,037 | 330,894 | 330,894 | 330,780 | 4.110 | 0.148 |
| 16 | 0.25 | 16 | 8,435 / 332,391 | 2,045 | 9,306 | 2,510 | 0.541 | 0.012 |
| 16 | 0.5 | 28 | 249,860 / 332,391 | 81,085 | 135,911 | 89,863 | 1.126 | 0.033 |
| 16 | 1 | 57 | 332,391 / 332,391 | 328,118 | 328,118 | 328,010 | 2.331 | 0.065 |
| 16 | 2 | 57 | 332,391 / 332,391 | 330,822 | 330,822 | 330,392 | 4.648 | 0.128 |
| 16 | 4 | 57 | 332,391 / 332,391 | 330,514 | 330,514 | 330,104 | 9.284 | 0.261 |

At $W=4,t=1$ the same 331037-orbit graph took 20.020 s to construct with its block layout. M20 used 1.181 further seconds for the three outputs through that time. The M09 same-graph Chebyshev flux run used 0.621 further seconds. The $R=0$ interval widths were 3.44e-05 for M20 and 1.22e-05 for M09. Both meet the width threshold through that grid point, at comparable cost. The block truncation therefore did not extend the certified time window. M20's $W=4,t=4$ cumulative flux 2.12 exceeds its compression allowance 5.54e-05 by orders of magnitude. [M09 same-graph calculation](m09_same_graph.csv) [M09 report](../M09_augmented_pc/REPORT.md)

For extrapolation, fixed-graph timings reuse the measured per-step rates. Those runs would have lost their certificates. A sufficient a priori graph instead allocates 0.0001 state error each to total degree and reachability. Using the M09 degree-raising argument and Chebyshev locality, choose $p,d$ from $(Wt/(2\sqrt{3}))^{p+1}/(p+1)!$ and twice the Chebyshev factorial tail. A path of $d-p$ hops can distribute up to $p$ raises across its visited sites, giving at least $\lceil\binom{d+1}{p}/8\rceil$ orbits. This is a lower bound for those particular cutoffs. The moment allocation counts binary64 Taylor arrays only. The runtime projection extrapolates measured stepping cost per orbit and omits graph construction and compression. The per-step compression budget divides a fixed state allowance 0.00025 across all steps. A sharper flux-adaptive graph could require much less than this sufficient construction.

| W | t | Fixed graph step s | (p,d) for sufficient cutoffs | Orbit floor | Moment bytes floor | Projected step s | Compression / step |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 8 | 8.22 | (31,72) | 4.84e+19 | 7.35e+21 | 1.20e+15 | 7.8e-06 |
| 4 | 32 | 32.88 | (106,268) | 1.34e+76 | 2.04e+78 | 1.33e+72 | 2e-06 |
| 16 | 8 | 18.57 | (106,137) | 2.87e+30 | 5.73e+32 | 1.60e+26 | 7.8e-06 |
| 16 | 32 | 74.27 | (407,528) | 6.00e+121 | 1.20e+124 | 1.34e+118 | 2e-06 |

Diagnostics cost $m^2$ fibre solves and roughly $O(m^3 S)$ Gram work at $S$ spatial sites. The long-time strong-disorder diagnostics store the empirical fibre array and grow with both requested times and box area. The reported timings and bounds can be regenerated sequentially with `./run.sh`. [scaling.csv](scaling.csv) [Cost logs](cost_mid.csv)

## 6. Trustable regime

The table gives the last tested time with deterministic width at most 0.001 and the first tested time with a vacuous enclosure, for the primary `tol` grid. A dash marks the absence of a vacuous enclosure among the sampled times. At $W=1,R=3,t=2$ the estimate agrees well with the reference but its interval is too broad for the width target. For $R=3$ near the origin of time the certified error is absolute. Relative accuracy may be poor when the true escape probability is very small. The certified results concern finite-time dynamics. The Schmidt growth and spatial concentration at later times are empirical.

| W | Primary (p,d) | Last $R=0$ width ≤ 0.001 | First $R=0$ width = 1 | Last $R=3$ width ≤ 0.001 | First $R=3$ width = 1 |
| --- | --- | --- | --- | --- | --- |
| 1 | (4,13) | 2 | — | 1 | — |
| 2 | (6,12) | 1 | — | 1 | — |
| 4 | (8,12) | 1 | 4 | 1 | 4 |
| 8 | (8,12) | 0.5 | — | 1 | — |
| 16 | (10,12) | 0.5 | 2 | 0.5 | 2 |

## 7. Strengths / weaknesses / failure modes

- The projection-defect certificate treats graph and ancilla truncation together and includes the actual contraction error at every step. It controls escape for every spatial projector applied to the same state.
- The crossed spectra probe cuts that preserve geometry. The sample-rank ceiling can simulate late-time saturation, especially when a large part of the spectrum is near that ceiling.
- With strong disorder the particle occupies fewer sites in the measured window, but the joint wavefunction remains coupled to broad disorder sectors. The tests give no evidence of a small fixed bond dimension at the tested strong-disorder late times.
- At weak disorder, a broader particle wavefront visits more independent ancillas. At the requested accuracy even the one-ancilla cut consumes most of the attainable block payload by intermediate times.
- The graph working memory remains large. The experiment implements a single split and blockwise ranks. Its scaling does not establish a lower bound for a tree network or a different tensor-train order.
- At long times the degree and depth errors dominate the state-norm certificate. At a hard rank cap the accumulated discarded norm also becomes appreciable.

## 8. Generalisation

A state norm bound applies to any bounded physical observable for the same initial state. The graph cutoff and defect argument generalize to finite-degree lattices with bounded multiplication, with new sparsity and absolute-operator-norm constants. A different cut may require a rectangular completion or an explicit cost for masking the reconstruction. A bounded nonuniform marginal changes the Jacobi recurrence and may break the real gauge. Interacting many-body systems still admit a disorder purification, but both the particle-side Hilbert spaces and the number of distinct ancilla configurations grow substantially.

## 9. Open ideas

- A phase factor generated by the origin potential is a local unitary on an ancilla. Moving that phase out of the coefficient representation preserves the physical observable and the diagnostic Schmidt spectra, while it may make a polynomial degree cutoff cheaper near the origin. This has not been tested.
- A tree organized by spatial sectors could apply Hamiltonian terms while retaining the compressed state throughout a step. Certifying each algebraic compression and the outgoing ancilla flux would test whether it offers a computational advantage over the present sparse graph.
- A crossed-sample calculation with larger independent lists could resolve the low-weight tail. Removing repeated indices in higher spectral moments may help separate continuum decay from sampling saturation, subject to their own variance.
