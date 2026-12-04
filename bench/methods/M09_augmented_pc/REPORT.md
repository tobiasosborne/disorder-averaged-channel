# M09 augmented space and polynomial chaos

## 1. Method in one paragraph

Represent the disorder by a constant ancilla state in the product `L²` space of the iid variables. In the Legendre basis, multiplication by the on-site potential raises or lowers the degree at the particle's position. A sparse graph stores the reachable joint states of the particle and the disorder polynomials. I compress this graph by square-lattice symmetries, apply Chebyshev propagation, and sum the squared amplitudes outside the box over every retained disorder configuration. I bound the error by integrating the norm of the Hamiltonian coupling from the retained state into the omitted space. For comparison I also compute an a priori bound based on degree crossings and polynomial locality.

- Abhijit Mookerjee, *A new formalism for the study of configuration averaged properties of disordered systems* (1973), J. Phys. C **6**, L205. [Author's publication list](https://abhijitmookerjeesgroup.yolasite.com/publications.php)
- Belén Paredes, Frank Verstraete, and Juan Ignacio Cirac, *Exploiting Quantum Parallelism to Simulate Quantum Random Many-Body Systems* (2005). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.95.140501)
- Roger G. Ghanem and Pol D. Spanos, *Stochastic Finite Elements: A Spectral Approach* (1991). [Springer](https://doi.org/10.1007/978-1-4612-3094-6)
- Dongbin Xiu and George Em Karniadakis, *The Wiener–Askey Polynomial Chaos for Stochastic Differential Equations* (2002). [SIAM Journal on Scientific Computing](https://doi.org/10.1137/S1064827501387826)

## 2. What is computed exactly and what is approximated

The exact initial vector in `ℓ²(ℤ²) ⊗ L²(μ^⊗ℤ²)` is `δ₀ ⊗ 1`. The joint Hamiltonian acts in each disorder fibre as the physical Hamiltonian with hopping −1. If its evolved vector has polynomial coefficients `ψ(x,n,t)`, Parseval gives the exact answer `P_esc = Σ_{|x|∞>R,n} |ψ(x,n,t)|²`. For the uniform distribution the edge between on-site degrees `n−1` and `n` has weight `α_n = W n / (2√(4n²−1))`. The Bernoulli calculation uses `±W/(2√3)` and the exact local basis `{1,sign(v)}`. Its single edge has weight `α₁` and it has the same variance as the uniform case.

The finite projection `P` retains states of total degree at most `p` within `d` graph steps of the initial state, where the graph already respects the degree cap. Both a hop and a polynomial multiplication edge cost one step. The observable and initial state are invariant under the eight symmetries of the square. For an orbit of size `s` I use the sum of its states divided by `√s`. If a representative of orbit `i` has `m` edges of weight `w` to orbit `j`, the reduced edge is `m w √(s_i/s_j)`. This compression is exact. I propagate with `PHP` using real Chebyshev moments and accumulate the real and imaginary parts separately. Graph depth, total degree, finite Chebyshev order, and numerical arithmetic are the approximations. The probability estimate is a direct sum over escaped states, which also gives an estimate when the escaped mass is too small to recover by subtracting the survival probability from one.

Non-intrusive polynomial chaos estimates the same coefficient vectors by projecting independently propagated disorder samples with quadrature weights. Here the coefficients solve one coupled Schrödinger equation over the retained space. A direct tensor quadrature grows exponentially in the number of active disorder sites.

## 3. Error control

**Degree and graph cutoffs.** Write `Q_j` for degree ≥ `j`. Only the raising block from degree `j−1` can feed `Q_j`. For fixed particle position a raise is an injective map of configurations with maximum coefficient `b = W/(2√3)`. The upper-degree component evolves unitarily within the tail and is forced by the preceding layer. Duhamel and induction give `||Q_j exp(−is H_{≤p})ψ₀|| ≤ (bs)^j/j!`. Applying Duhamel once more from `H_{≤p}` to the full `H` yields state error at most `(bt)^{p+1}/(p+1)!`. This holds for both distributions. Within the degree-capped operator, polynomial moments through degree `d` agree exactly before and after the graph-distance cutoff. If `τ_K(z)` bounds `2 Σ_{k>K}|J_k(z)|`, the second state error is at most `2 τ_d(at)` for `a = 4+W/2`. The code uses the factorial envelope `|J_k(z)| ≤ (z/2)^k/k!` and bounds the remaining sum geometrically. The same envelope at the propagation order `K` controls the Chebyshev approximation.

**Integrated flux.** Define `B = (1−P)HP` and `φ(s) = exp(−is PHP)ψ₀`. The full state differs from `φ(t)` by at most `F(t) = ∫₀ᵗ ||Bφ(s)|| ds`. Every omitted neighbour appears in the boundary matrix, including collisions of edges at the same target. To certify the integral, divide the interval into panels of length `h ≤ 2/a`. On each panel use Cauchy–Schwarz to bound the norm integral by `√(h ∫ ||Bφ(s)||² ds)`. Evaluate the squared flux with an eight-node Gauss–Legendre rule. For its remainder use `|f⁽¹⁶⁾| ≤ a²(2a)¹⁶`, from the commutator with `PHP` applied 16 times to `B†B`. The resulting upper remainder per panel is `h¹⁷ (8!)⁴ a² (2a)¹⁶ / (17 (16!)³)`. The code uses the smaller of the flux bound and the a priori degree-plus-depth bound wherever the latter is finite.

**Numerical enclosure.** The certificate uses Arb balls for the rounded edge coefficients, Bessel coefficients, Gauss nodes and weights, quadrature and interval endpoints. Sparse recurrence and dense dot products use binary64. In the normalized basis `|PHP/a|` in entrywise absolute value has spectral norm ≤1, as follows by orbit compression of the absolute hopping and multiplication operators. The corresponding norm for `|B|` is at most `a`. Each sparse row has at most six entries. With unit roundoff `u=2⁻⁵³`, the checked entry coefficient error is at most `2u` relative for nonzero edges. For recurrence vectors of norm ≤2, each update has local 2-norm residual at most `192u`, including multiplication, accumulation and subtraction. Propagating these residuals with `||U_j(PHP/a)||≤j+1` for Chebyshev polynomials of the second kind gives the error allowance `200u(k+1)²` for moment `k`. This also verifies the assumption that computed moment norms stay ≤2 for the implemented `K≤512`. The extra boundary matvec contributes at most `64ua` per moment. Pairwise products of computed boundary moments are enclosed using the binary64 dot-product error model with a conservative relative summation constant `4nu` and an absolute term for underflow. The dot-product enclosure uses the product of the two vector norms, so it remains valid for strongly cancelling dots. A separate state evaluation allowance includes the tail, coefficient conversion, moments and summation. The reported intervals use triangle inequalities on the square-root probabilities for both the escaped and enclosed regions, intersected with a pure-state trace-distance bound and `[0,1]`.

The resulting intervals are deterministic for the infinite lattice under standard binary64 round-to-nearest arithmetic and standard sparse and BLAS multiply/add operations. The comparisons with Monte Carlo, configuration entropies, and the Lanczos recursion experiment are numerical diagnostics.

## 4. Results

**Independent checks.** All twelve free-lattice values from the Bessel formula and all 24 two-site values were inside their intervals. On the two-site system the transfer probability at fixed difference `Δ=v₀−v₁` is `sin²(t√(1+Δ²/4))/(1+Δ²/4)`. I averaged this independently with ball quadrature against the triangular difference density for the uniform distribution and a three-point sum for Bernoulli disorder. At uniform `W=4,t=1`, degree 1 gives true error `1.01e-2` and certified error at most `0.531`. Degree 3 gives true error `3.72e-5` and certified error at most `0.0471`. The two Bernoulli ancillas give the full two-site average at degree 2, up to propagation and arithmetic error. An explicit unsymmetrized square-lattice basis at `W=4,p=3,d=8` also agrees with orbit compression to `8.9e-16` in the probability across the tested times and radii. See [validation.csv](validation.csv).

**Lattice results.** The reference column reports sample means and one standard error. I used 2,048 independent Chebyshev realizations per disorder strength through `t=2`, computed with the shared reference implementation. The `t=4` row uses the 200-realization shared quick reference. The deterministic intervals in the last column come from the augmented-space calculation. The results file contains 246 estimates across 69 distinct uniform-disorder and 24 distinct Bernoulli grid points. See [mc_check.csv](mc_check.csv), [the shared quick reference](../../reference/reference_v0.csv), and [results.csv](results.csv).

| Uniform W | R | t | (p,d) | M09 estimate | Monte Carlo mean ± SE | M09 interval |
|---:|---:|---:|:---:|---:|---:|:---|
| 1 | 3 | 2 | (4,13) | 0.34330557 | 0.34334710 ± 0.0000563 | [0.3419163, 0.3446949] |
| 2 | 0 | 1 | (4,13) | 0.98040899 | 0.97991391 ± 0.000423 | [0.9803225, 0.9804953] |
| 4 | 0 | 0.5 | (8,12) | 0.628048666 | 0.62867865 ± 0.000478 | [0.6280485833, 0.6280487483] |
| 4 | 0 | 1 | (8,12) | 0.937894245 | 0.93852635 ± 0.001303 | [0.93788814, 0.93790035] |
| 4 | 3 | 2 | (8,12) | 0.20026577 | 0.20021726 ± 0.000450 | [0.1800482, 0.2215588] |
| 4 | 10 | 2 | (8,12) | 5.07166e-10 | (3.74158 ± 0.00316)e-9 | [0, 0.000538806] |
| 4 | 3 | 4 | (4,13) | 0.56629294 | 0.56680455 ± 0.00405 | [0, 1] |
| 8 | 0 | 1 | (6,12) | 0.83211529 | 0.83195397 ± 0.002844 | [0.8136735, 0.8495962] |
| 16 | 0 | 0.5 | (10,12) | 0.412342363 | 0.41410901 ± 0.002736 | [0.41227462, 0.41241010] |
| 16 | 0 | 1 | (10,12) | 0.633864877 | 0.64124108 ± 0.005180 | [0.58194879, 0.68578096] |

At `W=4,R=0,t=0.5`, the degree-1 estimate is `0.62871107`. The `p=8,d=12` certificate in the table puts its true error between `6.623e-4` and `6.625e-4`, whereas its own bound allows `0.149`. At `W=4,R=10,t=2`, even the degree-8 estimate falls a factor of about seven below the Monte Carlo mean. The depth cutoff removes physical paths to that box and the interval gives poor relative accuracy. At `t=4` the `W=4,R=3` estimates for `(p,d)=(4,13)` and `(5,12)` are 0.5663 and 0.4899. Both deterministic intervals are `[0,1]`.

**Bernoulli variant.** At `p=3,d=14`, uniform and Bernoulli disorder use 238,877 and 191,442 orbits respectively. At `W=16,R=0,t=1`, the Bernoulli `p=8,d=12` result is `0.836236` in `[0.835585,0.836886]` using 92,379 orbits. The uniform result is `0.633865` in `[0.581948,0.685781]` using 332,391 orbits. The intervals are disjoint at equal disorder variance. The binary local representation removes all on-site degrees above one, while total-degree and reachability cutoffs still contribute error.

**Return amplitude versus return probability.** On the same projected `W=4,p=3,d=10` graph, 32 Lanczos steps reproduce the Chebyshev vacuum return amplitude at `t=1` to `9.6e-16`. Its squared magnitude is `0.0031753`, while the projected physical return probability is `0.0620466`. The latter sums over every return configuration, including excited ancillas. A scalar spectral measure for the vacuum seed determines the averaged amplitude. The probability requires projected vector overlaps or a corresponding two-copy calculation. See [recursion.csv](recursion.csv).

Reproduce the CSVs from this directory with these single-threaded commands. The optional scaling probe prints graph sizes and budget stops.

```bash
./run.sh validate
./run.sh benchmark
./run.sh refine
./run.sh reference
./run.sh recursion
./run.sh scale
./run.sh probe
```

## 5. Complexity

For fixed graph size `N`, each Hamiltonian multiplication costs `O(N)` in time and memory because neighbour count is bounded. Building the graph takes approximately linear work at fixed `p`, with extra sorting of tuples of length at most `p` during canonicalization. Let `M` be the number of omitted orbits adjacent to the retained graph. Flux moments cost `O(KM)` storage and `O(K² M)` dense Gram work. Gauss evaluation costs `O(8 K² ceil(at/2))` scalar work per requested time. The polynomial order `K` can be chosen `O(at + log(1/ε))`. The factorial degree bound gives the sufficient scaling `p = O(Wt + log(1/ε))`. The graph is shared by the three radii and by all times in a run. Extracting a box probability is linear in `N` on the shared graph.

With `S` spatial sites the complete total-degree basis for the uniform distribution has `S binom(S+p,p)` product states. The binary version has `S Σ_{k≤p} binom(S,k)`. The reachable graph is much smaller, but still grows rapidly. To get a lower bound on its size, consider a straight path of `d−p` hops and place up to `p` excitations on the `d−p+1` visited sites. Every such uniform configuration can occur at the far endpoint in at most `d` steps. Thus the symmetry-reduced graph has at least `ceil(binom(d+1,p)/8)` states if `d≥p`. This bound applies to a chosen pair of cutoffs, including the sufficient cutoffs from the a priori formula. The flux certificate can allow smaller cutoffs.

For `W=4` and target absolute state error `1e-3`, splitting the error budget between degree and depth gives sufficient `(p,d)=(10,22)` at `t=2`, `(17,38)` at `t=4`, and `(29,71)` at `t=8`. At `t=4` this construction alone forces at least `6.38e9` orbits. Three real binary64 recurrence vectors would occupy at least 153 GB. At an illustrative 70 microseconds per orbit, the basis build would take about five days if that measured rate persisted at the lower-bound size. At `t=8` the straight-path count already exceeds `1e19` orbits. These are costs for reaching the stated sufficient cutoffs. The flux certificate uses the computed evolution and can require a smaller graph. See [scaling_targets.csv](scaling_targets.csv).

At `d=12`, the uniform basis sizes for `p=1,2,3,4,5` are 1,627, 15,650, 65,471, 154,183, and 244,441. For `W=4,p=3,d=12`, the five-time run spent 7.25 s on the build, 1.87 s on propagation including boundary matvecs, and 0.41 s on the boundary Gram matrix. At `p=4,d=13`, these stages took 25.0 s, 2.58 s, and 0.40 s for 350,714 orbits. These wall times are from the shared workstation at niceness 19. The main 16-case sweep took 366.6 s wall and 168.6 s user CPU, with a recorded peak RSS of 508 MiB. The `p=4,d=14` probe hit the 450,000-orbit limit. The wrapper also enforced the address-space and per-run wall-time caps. See [diagnostics.csv](diagnostics.csv).

**Compression experiment.** I expanded the orbit amplitudes for `W=4,p=3,d=12` and formed the particle reduced density matrix across the particle–disorder split. I also computed the Shannon effective number `exp(−Σ_n q_n log q_n)` of disorder configurations, with `q_n=Σ_x |ψ(x,n)|²` normalized for this diagnostic. The basis has 49,368 distinct disorder configurations. The table shows the Schmidt rank needed to retain 99% of squared norm and the particle–disorder entropy in nats. These values describe the truncated state, especially at the last two times where the flux bound is too broad to validate them for the full state.

| t | Effective disorder configurations | Schmidt entropy | Schmidt rank for 99% | Population at degree 3 |
|---:|---:|---:|---:|---:|
| 0.25 | 1.36 | 0.061 | 1 | 0.0000094 |
| 0.5 | 2.41 | 0.450 | 5 | 0.000523 |
| 1 | 12.1 | 1.759 | 21 | 0.0195 |
| 2 | 279 | 3.503 | 76 | 0.247 |
| 4 | 3,028 | 4.603 | 181 | 0.562 |

## 6. Trustable regime

At the tested grid times, the uniform-disorder estimates have a deterministic absolute error of at most `1e-3` for all three radii through `t=1` at `W=1,2,4`, and through `t=0.5` at `W=8,16`. These limits refer to the computed points. The `W=4,t=1` refinement achieves `6.11e-6` or better across the three radii. Its state-error bound is `1.225e-5` from the flux, compared with `1.314e-3` from degree and depth alone. At `W=1,t=2`, the `R=0` error is at most `4.48e-4` but the `R=3` error bound rises to `1.39e-3`. A small absolute error for `R=10` can still allow orders of magnitude of relative uncertainty.

At `W=4,t=4`, every tested uniform cutoff gives `[0,1]` for all three radii. At `W=1,t=8`, the deeper low-degree run also gives `[0,1]`. The computed certificates cover finite times, with the tested cutoffs losing useful accuracy before the long-time regime.

## 7. Strengths / weaknesses / failure modes

- Deterministic errors for the averaged probability, with no sampling budget or finite-volume extrapolation. A propagation serves multiple spatial projectors and times.
- The iid static disorder is represented exactly before truncation, including its non-Gaussian moments. Bernoulli disorder has exact one-qubit local representation.
- State dimension and flux storage both grow rapidly. Raising the degree cutoff trades against the depth that fits in memory. Rare omitted configurations can dominate the certificate even when a scalar observable appears converged.
- A boundary norm discards phase cancellation. Near-zero escaped mass can have a small certified absolute error and a wide relative uncertainty.
- The method evolves a finite-time unitary with truncation controls that deteriorate with time. Finite graph recurrences give no infinite-time localization claim.

## 8. Generalisation

The state error bounds any bounded physical observable for the same initial state. Other pure initial states only change the seed and the applicable symmetry group. A mixed initial state can be decomposed or purified with an additional register. Other finite-degree lattices change the hopping norm and the graph enumeration. For bounded nonuniform marginals the argument can use their orthonormal-polynomial Jacobi coefficients, with diagonal terms included in the propagation. A Gaussian local multiplier is unbounded, so the global spectral norm and the stated degree-crossing bound would require replacements. In interacting disordered models the same multiplication representation works in each disorder fibre, but the physical dimension and the ancilla dimension can both grow exponentially.

## 9. Open ideas

- The flux can identify which outgoing configurations to add. Growing the projection along those directions could spend the same basis budget on entries that matter more than graph distance does. This requires redoing the certificate for the resulting projection.
- Particle–ancilla Schmidt decay suggests testing a low-rank factorization with separate spatial structure among the ancillas. The experiment measures one bipartition only. It gives no bound on a tensor-network bond dimension across spatial cuts.
- A model-specific certificate for the box probability could propagate a backward observable and retain some cancellation that is lost in the global state-norm bound.
