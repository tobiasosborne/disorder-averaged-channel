# M07_kinetic — linear Boltzmann transport for 2D Anderson escape

## 1. Method in one paragraph

A particle starts at the origin with momentum uniform on the Brillouin torus. It streams at the band group velocity until an exponential collision clock rings, then samples a fresh momentum from the same clean-energy shell. Averaging the resulting continuous-space random flights estimates the solution of the on-shell linear Boltzmann equation. The energy remains fixed along each path. I compare that solution with collisionless transport, the density-of-states mixture of energy-resolved heat kernels, and independent lattice Chebyshev averages for uniform on-site disorder.

- Herbert Spohn, *Derivation of the transport equation for electrons moving through random impurities* (1977), early weak-coupling transport result. [Journal record](https://portal.fis.tum.de/en/publications/derivation-of-the-transport-equation-for-electrons-moving-through/)
- László Erdős and Horng-Tzer Yau, *Linear Boltzmann equation as the weak coupling limit of a random Schrödinger equation* (2000), Gaussian continuum model in two and higher dimensions. [Paper](https://arxiv.org/abs/math-ph/9901020)
- Thomas Chen, *Localization Lengths and Boltzmann Limit for the Anderson Model at Small Disorders in Dimension 3* (2005), lattice kinetic limit. [Paper](https://arxiv.org/abs/math-ph/0305051)
- László Erdős, Manfred Salmhofer and Horng-Tzer Yau, *Quantum diffusion for the Anderson model in the scaling limit* (2007), lattice quantum diffusion in $d\ge3$. [Paper](https://link.springer.com/article/10.1007/s00023-006-0318-0)
- Dieter Vollhardt and Peter Wölfle, *Scaling Equations from a Self-Consistent Theory of Anderson Localization* (1982), interference corrections to transport and self-consistent localization theory. [Paper](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.48.699)

## 2. What is computed exactly and what is approximated

Write $\lambda=W/\sqrt{12}$, $d\mu(k)=d^2k/(2\pi)^2$ on $[-\pi,\pi)^2$, $e(k)=-2\cos k_x-2\cos k_y$, and $v(k)=2(\sin k_x,\sin k_y)$. The model in lattice space and time units is

~~~text
∂ₜ f(t,x,k) + v(k)·∇ₓ f(t,x,k)
  = 2πλ² ∫ δ(e(k′)−e(k)) [f(t,x,k′)−f(t,x,k)] dμ(k′)
f(0,x,k) = δ(x).
~~~

The Born collision operator uses the disorder variance, the bare band and an on-shell energy delta. Replacing static quantum dynamics with this Markov dynamics discards energy broadening, temporal memory and coherent returns. The total rate on energy $E$ is $\gamma(E)=2\pi\lambda^2\nu(E)$ with $\nu(E)=\int\delta(e(k)-E)d\mu(k)$. The normalized post-collision distribution has coarea weight $dS/[(2\pi)^2|\nabla e|\nu(E)]$. Initial state A gives a flat momentum distribution and energy density $\nu(E)$ across the entire band.

**Random flights.** Put $q=|E|/4$, $M=1+q$, $L=1-q$, and $m=(L/M)^2$. The velocity law is invariant under the momentum shift that reverses energy. On the negative shell, $\cos k_x=q+z$ and $\cos k_y=q-z$. The product arcsine law gives the conditional density proportional to $[(L^2-z^2)(M^2-z^2)]^{-1/2}$ on $[-L,L]$. Thus $\nu(E)=K(m)/(\pi^2M)$, with $K$ the complete elliptic integral using parameter $m$. The density in $u=|\operatorname{atanh}(z/L)|$ is proportional to $[1+(1-m)\sinh^2 u]^{-1/2}$. Rejection sampling uses envelope 1 on $[0,U]$ and $\exp(U-u)$ above $U=\log(2/\sqrt{1-m})$. The envelope follows from $1+(1-m)\sinh^2u\ge(1-m)e^{2u}/4$. The sign of $z$ and the two sine signs are fair independent draws. The exponential holding times and the shell draws give event-exact samples in ideal arithmetic, with no tracking time step, angular grid, or energy histogram. The band-centre singularity and endpoints are null sets under the initial shell law. The implementation floors $q$ at machine epsilon before floating-point evaluation.

**Position observable.** The primary continuum box has half-width $a=R+\tfrac12$, the union of unit cells centered at the included sites. The literal variant takes $a=R$ and therefore gives escape 1 for $R=0$ at every $t>0$. To compare at fixed $X=W^2R$, I also integrate a piecewise-constant interpolation of the quantum density over the literal box. Its site weights are 1 in the interior, $1/2$ on the outer rows and columns, and $1/4$ at corners. This boundary-weighted quantum observable is a diagnostic for comparing two descriptions at exactly the same $X$. The unweighted lattice observable and the half-cell model are evaluated in every matched cell as well.

**Diffusion and ballistic limits.** On each energy shell, $\langle v_x^2\rangle_E=4M[M\mathcal E(m)/K(m)-2q]$, where $\mathcal E$ is the complete elliptic integral of the second kind. Reflection gives zero mean and a diagonal covariance, and square symmetry makes the two diagonal elements equal. Since any collision resets velocity to the independent shell law, the conditional velocity autocovariance is $\langle v_x^2\rangle_E e^{-\gamma(E)t}$. Its time integral gives $D(E)=\langle v_x^2\rangle_E/\gamma(E)$, with one-coordinate diffusive variance $2D(E)t$. The flight central limit theorem at each regular energy follows from the regenerative independent velocity and waiting-time draws. Numerically integrating the heat kernel gives

$$
P_{\rm esc}^{\rm diff}(t)=\int_{-4}^{4}\nu(E)
   [1-\operatorname{erf}^2(a/\sqrt{4D(E)t})]\,dE.
$$

At fixed $R$ the effective flight and diffusion probabilities tend to 1 by the shell central limit theorem and bounded convergence. The collisionless result $1-[\frac2\pi\arcsin(\min(1,a/(2t)))]^2$ also tends to 1. It is the classical ballistic limit of the transport equation. The clean quantum walk at finite times has the Bessel probabilities in the specification.

## 3. Error control

- **Monte Carlo and quadrature.** For $N$ independent ideal flight draws, Hoeffding bounds the model mean error by $\sqrt{\log(2/\delta)/(2N)}$ with pointwise confidence $1-\delta$. At 99% this is $0.00450$ for the core and extended flights ($N=131072$) and $0.00159$ for the matched family ($N=1048576$). The same paths are reused across times and radii, and the matched disorder values share paths. The diffusion quadrature asks for absolute and relative tolerances $2\times10^{-10}$. Neither numerical error controls the approximation from the effective dynamics to the lattice observable.
- **Lattice reference.** Independently sample the uniform potential and propagate on a finite square by Chebyshev polynomials. From the Bessel generating function on the circle of radius $e^\alpha$, the norm error at $z=(4+W/2)t$ is bounded by $2e^{z\sinh\alpha-(K+1)\alpha}/(1-e^{-\alpha})$. Choose $\alpha=\operatorname{arcosh}((K+1)/z)$ and increase $K$ until the tail is below $10^{-12}$. For a domain of radius $L_d$, polynomial locality eliminates the boundary contribution if $K<2(L_d+1)-R$. For smaller domains, the weighted-propagator estimate below controls the boundary contribution. The ideal-arithmetic escape bias is below $4\times10^{-12}+4\times10^{-24}$. The comparison file gives standard errors and pointwise 99% empirical-Bernstein half-widths for ideal bounded quantum draws, with the analytic bias to be added when using those intervals. The recurrence and special functions use ordinary floating point.
- **Quantum model error.** The cited continuum kinetic result concerns $\lambda\to0$, fixed macroscopic time $T=\lambda^2t$, and weak testing of the rescaled Wigner distribution on length $\lambda^{-2}$. Chen proves this type of result on $\mathbb Z^3$ and handles the on-site random potential there. Quantum diffusion on $\mathbb Z^d$, $d\ge3$, concerns times of order $\lambda^{-2-\kappa}$ for small positive $\kappa$ and lengths of order $\lambda^{-2-\kappa/2}$. I did not verify a corresponding two-dimensional lattice theorem for this dispersion and all-energy initial state. Even a qualitative weak limit for this setting would give no computable fixed-$W$ error. A finite-$W$ result would require dimension-specific remainder estimates for non-ladder and repeated-site diagrams, control near the van Hove singularity and band edges, and quantitative approximation of the box indicator by smooth test functions with control of the boundary-strip mass. The results file leaves the finite-$W$ quantum error fields blank and uses bound type “none.”
- **Possible first corrections.** Finite-time Born kernels carry off-shell sinc factors, and self-energy and higher-cumulant terms can change the bare on-shell picture. Maximally crossed paths contribute coherent backscattering. Perturbative weak localization in two dimensions reduces the diffusion coefficient on regular shells in the weak-disorder diffusive regime, with a logarithmic dependence on the infrared scale from the two-dimensional return integral. The log grows with scale, and a single constant $O(\lambda^2)$ correction to the Markov collision operator would miss that dependence. Energy weighting, short-time memory, band-centre broadening and the square-box observable would still need to be accounted for. The diagrammatic correction is useful as a sign and onset heuristic when small, with no controlled residual for the present escape probability. [Vollhardt and Wölfle (1982)](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.48.699)

**Weighted boundary estimate.** Conjugating the lattice Hamiltonian with a weight $e^{\pm\mu x_i}$ changes the anti-self-adjoint part in one lattice direction only, so the conjugated propagator has norm at most $e^{2s\sinh\mu}$ at time $s$. This follows by the norm differential inequality on finite domains and taking increasing-domain limits. Compare the full and decoupled-domain propagators by Duhamel's formula. A path from the origin to an inner face costs $e^{-\mu L_d}$, and propagation from its outer face to the target box costs $e^{-\mu(L_d+1-R)}$. The crossing operator for each of the four faces has norm 1. Integrating over the crossing time gives the box amplitude bound $4t\exp[2t\sinh\mu-\mu(2L_d+1-R)]$. The code optimizes $\mu$ and chooses a radius making this bound at most $10^{-12}$, or uses polynomial locality if it gives a smaller radius.

## 4. Results

The model results cover all 135 core cells, both extended finite times, and the effective limits at infinity. M01 supplies the main quantum reference for all 135 core cells and the six extended $W=16$ cells. The longer-time M01 rows use stepped propagation and carry its a-posteriori numerical status. The comparison file gives model minus reference, the reference uncertainties, and the independent propagation checks. [M01 reference](../../reference/reference.csv) · [Comparison](comparison.csv)

| $W$ | $R$ | $t$ | M01 quantum | Boltzmann, half-cell | Diffusion, half-cell |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.25 | 0.22414 | 0 | 0.98299 |
| 1 | 3 | 2 | 0.34333 | 0.50090 | 0.91125 |
| 1 | 10 | 8 | 0.65837 | 0.67168 | 0.82250 |
| 1 | 10 | 16 | 0.87107 | 0.86361 | 0.90158 |
| 2 | 10 | 8 | 0.43499 | 0.41817 | 0.51186 |
| 4 | 10 | 8 | 0.10753 | 0.08186 | 0.11368 |
| 4 | 10 | 64 | 0.65166 | 0.69141 | 0.69463 |
| 8 | 3 | 64 | 0.59304 | 0.83879 | 0.83899 |
| 8 | 10 | 64 | 0.13776 | 0.29601 | 0.29727 |
| 16 | 3 | 64 | 0.10356 | 0.54506 | 0.54632 |
| 16 | 10 | 64 | 0.00104 | 0.02029 | 0.02064 |
| 16 | 3 | 128 | 0.14586 | 0.72245 | 0.72031 |
| 16 | 3 | 256 | 0.14989 | 0.84005 | 0.83899 |
| 16 | 10 | 256 | 0.00237 | 0.29615 | 0.29727 |

**Short time and the propagating front.** The continuum paths satisfy $|x_i|\le2t$ exactly. The lattice escape has leading Taylor term $4t^{2(R+1)}/[(R+1)!]^2$ for init A, from the four shortest paths into the exterior, with corrections of order $t^{2R+4}$. At $R=0$ the literal box already gives unit escape, and the half-cell box gives zero for $t\le0.25$. At $W=1,R=3,t=2$ the half-cell model overshoots by 0.158. The collisionless comparator can isolate a finite-lattice discrepancy even at $W=0$. At $(R,t)=(0,0.75),(3,4),(10,16)$ the ballistic probabilities are 0.95319, 0.91690 and 0.95470, while the exact Bessel values are 0.93137, 0.88803 and 0.95932. Collisionless Monte Carlo reproduced its own analytic formula within $1.5\times10^{-4}$ in those three checks.

**Strong disorder.** The discrepancies grow with time at $W=8,16$ while the diffusion approximation agrees closely with the flight probabilities. For example, at $W=16,R=3,t=64$ the reference standard error is 0.01174 in M01. Its 99.9% upper endpoint is 0.35812. Combining that endpoint with the ideal flight's pointwise 99% Hoeffding half-width gives a model overestimate of at least 0.182 with joint confidence at least 98.9% for this cell. The late $W=16$ estimates approach a plateau over the observed window while the transport model keeps spreading. The asymptotic incompatibility for a pure-point regime follows from the positive time-averaged return contribution $\sum_E |\langle\psi_E,\delta_0\rangle|^4$, which contributes inside every benchmark box. Large-disorder localization is established for sufficiently large disorder. The data here do not identify a sharp localization threshold or certify an infinite-volume late-time quantum value. [Aizenman and Molchanov (1993)](https://inspirehep.net/literature/35802)

**Matched scaling.** The following comparison uses $T=W^2 t/12\in\{1,1.5\}$ and $X=W^2 R\in\{16,32\}$.

| $W$ | $(T,X)=(1,16)$ | $(1,32)$ | $(1.5,16)$ | $(1.5,32)$ |
|---:|---:|---:|---:|---:|
| 4 | −0.00306 | −0.10627 | −0.04049 | −0.06267 |
| 2 | −0.03162 | −0.00644 | −0.01782 | +0.01654 |
| 1 | −0.01284 | −0.0000027 | −0.00717 | −0.01542 |
| 0.5 | −0.00306 | ≈0 | −0.00176 | −0.00592 |

These are literal Boltzmann minus boundary-weighted quantum estimates. The four Boltzmann probabilities are shared across $W$ and equal 0.60778, 0, 0.75827 and 0.25898, respectively. The zero column is outside the classical speed cap at $T=1$ because $X>24T$. The residual at $W=0.5$ in that column is at the floating-point floor. At the three boxes with nonzero Boltzmann escape, reducing $W$ from 1 to 0.5 reduces the absolute discrepancies by factors 2.6 to 4.2, corresponding to local log-ratio exponents of about 1.4 to 2.1. The $W=2$ and $W=4$ comparisons include a sign change and a nonmonotone sequence. Four disorder values do not establish an asymptotic power law. Typical sampling standard errors are small enough to resolve the pattern at $W\le1$, while the conservative empirical-Bernstein half-widths do not certify the observed rates. At $W=4,T=1,X=16$ the half-cell model gives zero and the official unweighted lattice escape is 0.194, illustrating how sensitive the coarse box is to the boundary convention. The largest of the four half-cell discrepancies against the unweighted lattice values is 0.0085 at $W=1$ and 0.0073 at $W=0.5$. The figure's matched error bars show one combined sampling standard error. [Benchmark figure](benchmark.png)

**Implementation checks.** The DOS and full-band mean of $v_x^2$ integrate to 1 and 2, respectively. The on-shell sampled second moments agreed with the elliptic-integral formulas within 0.003 across four tested shells, including $|E|/4=10^{-9}$. The accelerated lattice reference agreed with the shared Chebyshev propagation within $8.7\times10^{-15}$ on identical potentials at $W\in\{0,4,16\}$ and with the exact clean Bessel result within $2.7\times10^{-15}$. [Model validation](validation_models.txt) · [Quantum validation](validation_quantum.txt)

The independent Chebyshev averages overlap M01 on all 135 core cells. The largest absolute difference between the two sample means was 0.0286 at $W=16,R=3,t=64$, where the independent run gave $0.1321$ (standard error 0.0102) and M01 gave $0.1036$ (standard error 0.0117). Both sample means are far below the model's 0.5451.

## 5. Complexity

Given $n_t$ observation times and $n_R$ radii, event-driven flight cost is $O(N[1+n_t n_R+W^2t_{\max}])$ in expectation. The mean scaled-time rate is $2\pi\int \nu(E)^2\,dE$, finite despite the logarithmic van Hove singularity. About 0.904 collisions per path per unit $T$ were measured. With memory for starting momenta and precomputed rates, storage is $O(N+n_t n_R)$. Individual radii change only the comparisons with trajectory positions. To obtain an absolute sampling half-width $\epsilon$ with pointwise confidence $1-\delta$, Hoeffding requires $N\ge\log(2/\delta)/(2\epsilon^2)$. This scaling only applies to numerical sampling error. Diffusion requires one adaptive one-dimensional quadrature per cell, and the ballistic formula takes constant time.

| Flight batch | Paths | Collisions | Wall seconds |
|---|---:|---:|---:|
| $W=1$, through $t=256$ | 131,072 | 2,528,557 | 0.750 |
| $W=2$, through $t=256$ | 131,072 | 10,114,148 | 4.089 |
| $W=4$, through $t=256$ | 131,072 | 40,407,538 | 18.923 |
| $W=8$, through $t=256$ | 131,072 | 161,822,233 | 92.435 |
| $W=16$, through $t=256$ | 131,072 | 646,370,980 | 373.534 |
| Matched flight through $T=1.5$ | 1,048,576 | 1,422,208 | 3.573 |

The overall model command took 502.8 seconds wall, 285.7 CPU seconds and 309 MiB peak RSS, including compilation and all cell calculations. The row times in the model CSV amortize shared flight batches over their output probabilities. The measured $W=16$ batch extrapolates to about 25 minutes wall through $t=1024$ at the same sample count. A 99% model-only half-width of $10^{-3}$ across that $W=16,t\le256$ batch, pointwise rather than simultaneous, needs 2.65 million paths and would take roughly 2.1 hours wall at the measured throughput. Both exceed the per-run limit. [Flight timings](model_timings.csv)

Reference cost for fixed $n_t$ is $O(N_{\rm Q}K[L_d^2+n_t R_{\max}^2])$. At fixed $W$ and fixed reference tolerance, $K$ and $L_d$ each grow linearly in $t$, giving a cubic large-time cost. On the matched family, $t$ and $R$ both scale as $W^{-2}$, so independent reference wall cost grows approximately as $W^{-6}$ before changing the sample count. A fixed positive contour weight gives sufficient degree and boundary padding at most linear in $\log(1/\epsilon)$ for absolute deterministic bias $\epsilon$, with $N_{\rm Q}=O(\epsilon^{-2})$ sufficient for fixed-confidence sampling accuracy.

The matched $W=0.5$ run used 256 quantum samples up to $t=72$, $R=128$ and took 164.7 seconds after compilation. The remaining matched disorder values used 512 samples each, with measured batches taking 8.07, 0.83 and 0.11 seconds for $W=1,2,4$. The late $t=64$ check used 28.0 seconds at $W=1$ (128 samples), 35.8 seconds at $W=8$ and 27.6 seconds at $W=16$ (96 samples each). This reference work dominates the matched comparison cost at the smallest disorder. The first entry in the resource log is an interrupted pilot using polynomial locality alone. The weighted estimate reduced the final $t=64$ domain at $W=16$ from radius 434 to 96. [Quantum process resources](quantum_resources.txt)

## 6. Trustable regime

For the unweighted box, the half-cell flight was within 0.017 absolute of the M01 reference at every tested $W\in\{1,2\}$, $R\in\{3,10\}$ and $t\in\{8,16,32,64\}$. This is an empirical regime at these grid points. At $W=4$ on the same radii and times the largest discrepancy was 0.040. The earliest times and the ballistic front need separate validation, and agreement in absolute probability near 0 or 1 can hide large relative errors. For site return, quantitative early-time use fails. At strong disorder and late time the kinetic approximation fails for the quantum observable even when it is accurately approximated by the shell heat kernels. The effective model has controlled sampling error, with no fixed-$W$ quantum accuracy guarantee.

## 7. Strengths / weaknesses / failure modes

- **Strengths.** The flight is event-driven, conserves the clean energy exactly in the model, includes all initial energies, and gives many times and box sizes from the same trajectories. At fixed kinetic scales the flight cost stays essentially fixed as $W$ decreases. The heat kernel mixture is cheap to evaluate deep in the diffusive regime.
- **Weaknesses.** The Born Markov description omits coherent returns and spectral broadening. It assigns continuous positions to a lattice observable, and decisions about the box boundary can dominate the error on coarse matched boxes.
- **Failure modes.** The sharp speed cap misses nonzero lattice tails. A microscopic point box gives a degenerate return observable. At strong disorder the flight tends to complete escape even in the presence of a quantum plateau. Unweighted path sampling is also inefficient for resolving tiny escape probabilities in relative error.

## 8. Generalisation

The same flights can evaluate coarse position and momentum observables whose expectations are represented by weak Wigner testing. A broader initial state enters through its limiting phase-space distribution when that distribution is available and positive. Changes of lattice require changing the clean dispersion, velocity and shell density. Correlated on-site disorder would also weight the kernel by its momentum-transfer power spectrum. An interacting many-body extension would need a kinetic closure, new scattering channels and control of correlation build-up. Single-particle shells and their sampling error provide no such closure.

## 9. Open ideas

- **Speculation.** Compare the disorder response $\Delta P_{\rm Q}=P_{\rm Q}(W)-P_{\rm Q}(0)$ with $\Delta P_{\rm kin}=P_{\rm Boltz}(W)-P_{\rm ballistic}$. Removing the clean lattice discrepancy from each comparison may help locate where the error is driven by scattering and where it is driven by caustics or box geometry.
- **Speculation.** Repeat the matched experiment with clean-energy filtered initial packets, separating the van Hove and band-edge regions from regular shells. A time-dependent coherent-backscattering correction can then be checked against quantum data before attempting to average over the full band.

### Reproduce

From this method directory, run the commands below sequentially. Every Python process is limited to one thread, 2 GiB of virtual memory, and 590 seconds before the termination grace period. The comparison reads the shared M01 reference. All runs use fixed seeds.

~~~bash
./run.sh kinetic.py validate > validation_models.txt
./run.sh quantum.py validate > validation_quantum.txt
./run.sh kinetic.py
for W in 1 2 4 8 16; do ./run.sh quantum.py grid "$W"; done
for W in 0.5 1 2 4; do ./run.sh quantum.py matched "$W"; done
./run.sh compare.py --plot > comparison_summary.txt
~~~

