# M08 — Time-local and memory-kernel master equations

## 1. Method in one paragraph

Project the realization-indexed density matrix onto its disorder mean. The exact Nakajima–Zwanzig (NZ) equation has a memory kernel and the exact time-convolutionless (TCL) equation has a time-local generator wherever the mean channel is invertible. I retained the terms of order $W^2$ in each equation and compared their all-order resummations to the bare second-order Dyson channel (PT2). Translation covariance on a square torus splits the density-matrix evolution into independent momentum-transfer blocks. A diagonal term and two rank-one corrections give a linear-cost action of the second-order memory kernel within each block. The lattice calculations use uniform disorder and initial state A. A two-site calculation tests the channels themselves and includes TCL4.

N. G. van Kampen, *A cumulant expansion for stochastic linear differential equations. I* (1974). [DOI](https://doi.org/10.1016/0031-8914(74)90121-9)

F. Shibata, Y. Takahashi and N. Hashitsume, *A generalized stochastic Liouville equation. Non-Markovian versus memoryless master equations* (1977). [Bibliographic record](https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=201002036480252117)

C. M. Kropf, C. Gneiting and A. Buchleitner, *Effective dynamics of disordered quantum systems* (2016). [Physical Review X](https://doi.org/10.1103/PhysRevX.6.031023)

C. Gneiting, *Disorder-dressed quantum evolution* (2020). [Physical Review B](https://doi.org/10.1103/PhysRevB.101.214203)

## 2. What is computed exactly and what is approximated

Write $A=-i[H_0,\cdot]$, $B=-i[V,\cdot]$, $\sigma^2=W^2/12$, $n_x=|x\rangle\langle x|$, and $B_I(t)=e^{-At}B e^{At}$. If $F=e^{-At}\mathcal E_t$ is the interaction-picture channel, its first correction is

$$
F_2(t)=\int_0^t dt_1\int_0^{t_1}dt_2\,\mathbb E[B_I(t_1)B_I(t_2)].
$$

All odd powers of $W$ vanish by disorder reflection symmetry. TCL2 follows from the second-order term of $\dot F F^{-1}$, which is $\dot F_2$. In the Schrödinger picture it gives

$$
\dot{\bar\rho}=A\bar\rho + K_2(t)\bar\rho,\qquad
K_2(t)X=-\sigma^2\int_0^t ds\,\sum_x[n_x,[e^{-iH_0s}n_xe^{iH_0s},X]].
$$

In projection notation $P X=\mathbb E X$, $Q=1-P$, and $PBP=0$. The exact NZ memory is $PB e^{Q(A+B)Q s}BP$ on the averaged subspace. The initial density matrix is realization-independent, so the $Q$-initial-data source vanishes. Replacing the intermediate evolution by $e^{As}$ gives

$$
\dot{\bar\rho}=A\bar\rho+\int_0^t ds\,D(s)\bar\rho(t-s),\qquad
D(s)X=\mathbb E[B e^{As}B]X=-\sigma^2\sum_x[n_x,e^{As}[n_x,X]] .
$$

Thus $K_2(t)=\int_0^t D(s)e^{-As}ds$. PT2 applies the NZ2 convolution to $e^{A(t-s)}\rho_0$ and yields $e^{At}(I+F_2)\rho_0$. All three give the same coefficient through $W^2$.

For side $L$ and $N=L^2$, let $f_q(k)=N\langle k+q|\rho|k\rangle$, $E_k=-2(\cos k_1+\cos k_2)$, $u_k(s)=e^{iE_ks}$, $v_k(s)=e^{-iE_{k+q}s}$. Denote a uniform momentum mean by angle brackets. The free block multiplies by $-i(E_{k+q}-E_k)$. Fourier transformation of the two commutators gives

$$
(D_q(s)f)(k)=\sigma^2\{u_k\langle v f\rangle+v_k\langle u f\rangle
-(u_k\langle v\rangle+v_k\langle u\rangle)f(k)\}.
$$

For example, the first gain term connects the output $k$ to $k'$ with phase $\exp[-is(E_{k'+q}-E_k)]$. The covariance of the two disorder Fourier coefficients contributes $\sigma^2/N$. For initial state A, $f_q(k,0)=1$. The inverse DFT of $\langle f_q(t)\rangle$ gives all site populations, and a box sum gives $P_{\rm esc}$. Square symmetries reduce the set of $q$ propagated. The group reduction and the rank decomposition are exact for the torus. The shared solver uses periodic boundaries, composite trapezoidal lag integration, integrating-factor Adams–Bashforth 2 in time, and binary64 arithmetic. Its free part uses exact propagator phases. The independent TCL2 solver uses the same torus, computes the lag integrals analytically, and evolves the resulting ODE with DOP853.

For TCL4, $K_{4,I}=\dot F_4-\dot F_2 F_2$. Ordered four-point moments involve the three pairings with weight $\sigma^4$ and the all-equal-site contribution $\kappa_4=\mathbb E v_x^4-3\sigma^4=-W^4/120$. The dimer uses $H=-X+zZ$, where $z=(v_0-v_1)/2$ has $\mathbb E z^2=W^2/24$ and $\mathbb E z^4=W^4/240$. Evolving the coefficient hierarchy $G_m'=A G_m+B_1 G_{m-1}$ for the Bloch propagator, with $B_1$ the coefficient of $z$, provides $\dot F_2,F_2,\dot F_4$ with both moment contributions. The dimer NZ2 convolution has an exact auxiliary ODE.

## 3. Error control

**Disorder truncation theorem.** Use the completely bounded trace norm, that is, the trace-norm operator bound uniform over spectator ancillas. For any ordered product of $m\ge2$ interaction-picture factors,

$$
\left\|\mathbb E[B_I(t_1)\cdots B_I(t_m)]\right\|_\diamond\le W^m/3.
$$

Expand into $2^m$ left/right multiplication terms by $V_I(t_j)$. If all factors act on one side, bound the two outer factors by operator Cauchy–Schwarz against unit vectors and all intermediate factors by $\|V\|\le W/2$. If factors act on both sides, use the two adjacent to the input operator, factor the input by its singular values and bound the expected trace norm by Hilbert–Schmidt Cauchy–Schwarz. In both cases the two distinguished factors give $\sigma^2$, since $\mathbb E V_I(t)^2=\sigma^2 I$, and the rest give $(W/2)^{m-2}$. The argument is uniform in $L$ and works on the infinite lattice.

Let $z=Wt$, $u=z^2/6$ and $D(z)=(\cosh z-1-z^2/2)/3$. The omitted Dyson terms have norm at most $D(z)$. For TCL2 the time integral of the generator norm is at most $u$. Its iterated terms after $F_2$ have norm at most $e^u-1-u$. For NZ2 the interaction-picture Volterra operator has time kernel bounded by $W^2/3$, integrated twice. Its $j$-fold contribution is bounded by $(z/\sqrt3)^{2j}/(2j)!$. For an effect such as the escape projector, trace preservation and Hermiticity give a factor $1/2$ on the difference. Thus the absolute error of the **continuum time, infinite-lattice** predictions is bounded by

$$
\begin{array}{ll}
{\rm PT2} & D(z)/2,\\
{\rm TCL2} & [D(z)+e^u-1-u]/2,\\
{\rm NZ2} & [D(z)+\cosh(z/\sqrt3)-1-u]/2 .
\end{array}
$$

These bounds apply to every $R$ and every initial density operator. The numerical lattice results have empirical step, solver, and size comparisons. The interval columns for these floating-point rows are empty because their discretization and rounding errors have no certified enclosure.

**Higher-order TCL.** Scale the disorder by a complex $\lambda$. The analytic Dyson series satisfies $\|F_\lambda-I\|_\diamond\le(\cosh(|\lambda|Wt)-1)/3$. Hence the inverse exists for $|\lambda| Wt<\operatorname{acosh}(4)\simeq2.06344$. This is sufficient for convergence of the Taylor series of $K_{\lambda,I}=\dot F_\lambda F_\lambda^{-1}$. If $1<r<\operatorname{acosh}(4)/(Wt)$, then on $|\lambda|=r$ a uniform bound on the generator through time $t$ is

$$
M_r=\frac{rW\sinh(rWt)}{4-\cosh(rWt)} .
$$

Cauchy estimates and evenness bound the tail after degree $2n$ at $\lambda=1$ by $M_r r^{-2n-2}/(1-r^{-2})$. The truncated generator norm is bounded by $M_r\sum_{j=1}^n r^{-2j}$. Duhamel with the exact channel contractive at real $\lambda=1$ bounds the channel error by the generator tail times $t\exp[t M_r\sum_{j=1}^n r^{-2j}]$. These sufficient, conservative bounds concern the analytic truncation. An enclosure for a numerical TCL2n output would also need spatial and time-discretization bounds and controlled rounding.

**Implemented infinite-lattice PT2 certificates.** Expand the free and order-$W^2$ contributions in powers of time through degree 28. The density diagonal is a sum over two walks meeting at the measurement site. Concatenating the walks into a closed walk shows that a degree-28 term can only touch sites of Manhattan distance at most 14, or at most 13 for terms with two potential insertions. The code computes $\sum_x |a_{1,x}|^2+2\operatorname{Re}(a_0^*\sum_x a_{2,x})$ by summing single-site first- and second-insertion amplitude coefficients. Walk counts and dot products use arbitrary-precision integers. Substitution and tail bounds use rational arithmetic.

For $T_n(x)=x^n/[n!(1-x/(n+1))]$, the geometric majorant for the scalar time tail is $[T_{30}(8t)+(Wt)^2T_{28}(8t)/6]/2$. Odd scalar coefficients vanish for real $H$ and the diagonal projectors. For the two-insertion bound in the time expansion, expand powers of the free commutator into left/right powers of $H_0$ and use the same two-factor covariance argument with $\|A\|_\diamond\le8$. The infinite-lattice disorder tail is bounded by $(Wt)^4/[144(1-(Wt)^2/30)]$ on the certified grid. Rational bounds are rounded outward and intersected with $[0,1]$.

## 4. Results

**Independent checks.** A direct real-space superoperator calculation on a $3\times3$ torus agreed with the rank-two block action to $1.56\times10^{-15}$. At $W=0$ the $L=25$ solve agreed with the infinite-lattice Bessel formula to $3.68\times10^{-7}$ through $t=4$, including the wraparound effect of the finite torus. On a $3\times3$ torus at $W=2$, the maximum population difference between the two independent TCL2 solvers dropped from $7.74\times10^{-6}$ to $1.96\times10^{-6}$ when the fixed time step was halved from $1/128$ to $1/256$.

**Lattice comparison.** The reference uses the shared Chebyshev routines with exact locality of the retained moments and an amplitude tail bounded by $10^{-10}$. I sampled 1,500 realizations per $W$ through $t=4$ and 1,000 per $W$ at $t=8$. Parentheses in the last column give one sampling standard error. Escape at $R=10$ through $t=1$ is at the subtraction floor in the floating-point calculations.

| $W$ | $R$ | $t$ | TCL2 | NZ2 | PT2 | Chebyshev MC (SE) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.25 | 0.224135 | 0.224132 | 0.224132 | 0.224135 (0.000003) |
| 1 | 3 | 4 | 0.860184 | 0.859502 | 0.859026 | 0.859785 (0.000223) |
| 1 | 10 | 8 | 0.658838 | 0.656957 | 0.649371 | 0.658173 (0.000344) |
| 2 | 3 | 4 | 0.788141 | 0.779311 | 0.772021 | 0.783874 (0.000648) |
| 2 | 10 | 8 | 0.438204 | 0.421856 | 0.312085 | 0.433494 (0.000716) |
| 4 | 0 | 1 | 0.943741 | 0.927738 | 0.925598 | 0.938539 (0.001470) |
| 4 | 3 | 2 | 0.206848 | 0.186261 | 0.128402 | 0.200093 (0.000557) |
| 4 | 3 | 4 | 0.596241 | 0.525704 | 0.424002 | 0.561532 (0.001490) |
| 4 | 10 | 4 | 0.000761 | 0.000596 | −0.001787 | 0.000695 (0.000002) |
| 4 | 3 | 8 | 0.785044 | 0.724723 | 0.567588 | 0.723582 (0.001489) |
| 4 | 10 | 8 | 0.116874 | 0.084639 | −1.037061 | 0.107155 (0.000552) |
| 8 | 3 | 2 | 0.082101 | 0.028802 | −0.558104 | 0.063165 (0.000537) |
| 16 | 0 | 1 | 0.807662 | 0.314085 | −0.152738 | 0.622831 (0.006210) |
| 16 | 0 | 4 | −1152.025 | 0.598933 | 0.636451 | 0.636917 (0.005960) |

The moderate-disorder example at $W=4,R=3,t=4$ separates the resummations. TCL2 overshoots by $0.0347$, NZ2 undershoots by $0.0358$, and PT2 undershoots by $0.1375$. PT2 is numerically close at $W=16,R=0,t=4$ even though it gives $-6.5364$ at $R=3$ for the same state and dynamics. The smallest site population in that PT2 prediction is $-0.659$. At $W=8,t=2$ NZ2 has minimum site population $-2.90\times10^{-5}$ on the $h=1/64$ grid. TCL2 at $W=4,t=2$ has a minimum population of $-4.49\times10^{-9}$ with analytic lag integration. Trace errors for these examples are at binary64 roundoff. At $W=16,t=4$ the severe TCL2 excursion survives removal of the lag quadrature and tightening DOP853's tolerance from $10^{-8}$ to $10^{-10}$. The escape at $R=0$ changes by $1.29\times10^{-4}$ in that check, while the initial-state population sum remains one to $2.3\times10^{-12}$.

At $W=4,R=3,t=8$, NZ2 happens to be within one reference standard error. At the same $W,t$ it undershoots the $R=10$ escape by $0.0225$, versus a step-change of $3.71\times10^{-4}$. At $R=10$ and $h=1/16$, raising $L$ from 25 to 33 changes NZ2 by $0.00701$ and PT2 by $0.685$. At $h=1/8$, raising $L$ from 33 to 41 changes TCL2, NZ2 and PT2 by $7.88\times10^{-7}$, $1.53\times10^{-7}$ and $7.64\times10^{-6}$, respectively. These refinements resolve the sign failure of PT2 and the substantial NZ2 bias on the larger box.

For $W=16,R=0,t=1$, the two TCL2 torus sizes agree within $4.3\times10^{-12}$, and the overestimate relative to the reference mean is $0.185$. At $t=4$ the two tori both give severely unphysical values. Changing $L=25$ to $L=33$ changes the estimate from approximately $-1152$ to $-6399$. The magnitude of that excursion is spatially unresolved.

![Escape curves for W=4, R=3 and W=16, R=0](comparison.png)

The rigorous PT2 intervals include $[0.22410766265,0.22416202940]$ for $W=1,R=0,t=0.25$. The unclipped error radius is $2.72\times10^{-5}$ there and $4.38\times10^{-4}$ at $t=0.5$. At $W=1,R=0,t=1$ the certified interval is $[0.98580204742,1]$. The same global norm estimate yields a weak relative guarantee for escape from a large box.

**Complete positivity and divisibility.** The exact average is a mixture of unitary channels, so it is unital, trace-preserving and completely positive. Its initial derivative is $A$. A semigroup with that generator would be the free channel at every time. The nonzero second disorder derivative rules this out for $W>0$. For the hopping dimer at $W=4$, averaging the exact Bloch rotations over the triangular distribution of $z$ gives a smallest singular value $0.379064$ for the map at $t=1$. The unique intermediate map from $1$ to $1.5$ has minimum normalized Choi eigenvalue $-0.331466$. The trace distance between the two site-localized initial states rises from $0.403054$ at $1.58$ to $0.408374$ at $1.59$. Changing from 80 to 160 Gauss–Legendre nodes changes any exact Bloch entry by at most $9.74\times10^{-15}$ on $0\le t\le4$.

| Dimer approximation, $W=4$ | First sampled Choi eigenvalue below $-10^{-9}$ | First sampled escape outside $[0,1]$ by more than $10^{-9}$ | Signed escape error at $t=0.5$ |
|---|---:|---:|---:|
| PT2 | 0.06 | 1.84 | $-6.76\times10^{-4}$ |
| TCL2 | 2.29 | none through 4 | $+3.76\times10^{-4}$ |
| TCL4 | 1.50 | none through 4 | $+1.42\times10^{-5}$ |
| NZ2 | none through 4 | none through 4 | $-3.87\times10^{-4}$ |

The Choi scan uses spacing $0.01$. In this dimer the NZ2 channel is CPTP for all times. If $\mathcal M$ and $\mathcal Y$ are the NZ2 propagator and its auxiliary variable, $\mathcal M\pm\sqrt{\mathbb E z^2}\mathcal Y$ evolve as two unitary channels for disorder $z=\pm\sqrt{\mathbb E z^2}$. NZ2 exactly averages them. This identity uses the single effective random variable of the dimer. With hopping set to zero, the exact uniform dimer coherence factor is $\operatorname{sinc}^2(Wt/2)$, with $\operatorname{sinc} x=\sin(x)/x$. It vanishes at $2\pi/W$ and revives to $4/(9\pi^2)=0.0450316$ at $3\pi/W$. Divisibility is impossible across this zero, since two inputs mapped to the same output there become distinct later. The exact generator on the coherence sector is the logarithmic derivative and has a pole at the zero.

**Long times in the lattice equation.** On a finite torus an off-diagonal entry of the TCL2 generator in the $q=0$ block is $2\sigma^2\sin[(E_k-E_{k'})t]/[N(E_k-E_{k'})]$, including the linear limit for exactly degenerate energies. On the infinite lattice $\langle u\rangle=\langle v\rangle=J_0(2s)^2$ in this block. The NZ2 memory contains a sum of two positive rank-one operators given by the unit vectors $u,\bar u$. Its norm is at least $\sigma^2(1-2J_0(2s)^2)$, since the remaining multiplication term has norm at most $2\sigma^2 J_0(2s)^2$. Thus the memory stays nonzero in operator norm. The multiplication part of $K_2$ at $E_k=0$ is $-2\sigma^2\int_0^t J_0(2s)^2\,ds=-(\sigma^2/\pi)\log t+O(\sigma^2)$. In units of $-\sigma^2$ this diagonal coefficient grows from 1.527 at $t=4$ to 2.831 at $t=256$. The gain part is compact on the momentum $L^2$ space at every finite $t$, and the multiplication coefficient is continuous in $k$. The essential norm of this block therefore grows at least logarithmically, ruling out convergence to a bounded constant in that norm. The $q=0$ initial vector is constant and stationary, so this norm growth alone does not determine the escape curve.

## 5. Complexity

Let $N=L^2$, $Q_L\sim N/8$ be the number of momentum-transfer representatives, and $M=T/h$. The shared fixed-step solve costs $O(Q_L N M^2)=O(L^4 M^2)$, with $O(NM+Q_LN)$ peak storage in this implementation. It holds a history for one $q$ at a time, and computes all three radii with the same propagations. Increasing $R$ requires $L>2R$ as well as a margin against periodic images. A free-wave estimate suggests $L-R\gtrsim 2T$ plus an accuracy-dependent margin, since the free axial group velocity is at most 2. That estimate guides grid selection. The size comparisons measure its adequacy for these approximations.

The fixed-step discretization has order two at fixed spatial grid and finite time. In the refinement regime $h$ scales as $\epsilon_{\rm num}^{1/2}$ for a target numerical error, with constants dependent on $W,T,L$ and the variant. Strong-disorder TCL2 can be stiff because the generator scales like $W^2$. For the analytic-lag TCL2 solver, group momenta by their free energies, with $G$ groups. Each adaptive ODE right-hand side costs $O(Q_L(N+G^2))$. It uses the elementary integral $t e^{i\Delta E t/2}\operatorname{sinc}(\Delta E t/2)$ for each pair of energies. The ODE stores $O(Q_L N+G^2)$ entries per stage and no time history. The grouped solver removes the lag quadrature error from TCL2. Its adaptive tolerance estimates only the integration error.

| Single-thread wall time | $W$ | Side $L$ | Stop time | Resolution or ODE tolerance | Time |
|---|---:|---:|---:|---|---:|
| Shared fixed-step TCL2, NZ2, PT2 | 4 | 25 | 4 | $h=1/16$ | 7.93 s |
| Shared fixed-step TCL2, NZ2, PT2 | 4 | 25 | 4 | $h=1/32$ | 44.0 s |
| Shared fixed-step TCL2, NZ2, PT2 | 1 | 33 | 8 | $h=1/16$ | 70.3 s |
| Analytic-lag TCL2 | 1 | 25 | 4 | relative tolerance $10^{-8}$ | 4.45 s |
| Analytic-lag TCL2 | 1 | 33 | 8 | relative tolerance $10^{-8}$ | 52.5 s |
| Analytic-lag TCL2 | 16 | 25 | 4 | relative tolerance $10^{-10}$ | 34.5 s |

The wall times include contention on the shared machine and exclude JIT warmup. At fixed $h=1/16$, raising $T$ to 16 and $L$ to 49 multiplies the $L=33,T=8$ work estimate by 19.4, giving roughly 23 minutes for one shared solve. For the grouped TCL2 solver, extrapolating its dense matrix products from $L=33,T=8$ and doubling its RHS count gives roughly 17 minutes at $L=49,T=16$. These are machine-specific extrapolations. The strongest-disorder values already fail the accuracy and positivity checks at shorter times. The exact-integer PT2 calculation has roughly $O(m^6)$ integer operations and $O(m^3)$ integer storage at degree $m$. The time-tail formula gives the degree dependence on $t$ and target tolerance.

Run [run.sh](run.sh) in this directory to reproduce the measurements. The wrapper enforces one thread, nice level 19, a per-process 2 GiB virtual-memory limit, and a 590-second timeout. Each CSV wall time is the shared solve time indicated in its notes.

A direct lattice TCL4 implementation faces three ordered lag integrations per evaluation of $\dot F_4$. Momentum conservation leaves two independent transfers for each pairing and three for the fourth cumulant. Before any further factorization, a direct fourth-cumulant action costs $O(Q_L N^4)$ per lag triple. At $L=25$, this is $1.39\times10^{13}$ transfer combinations per triple, even before accounting for the left/right commutator branches. An optimistic rate of $10^8$ combinations per second would give 38.6 hours for one triple. The reducible product $\dot F_2 F_2$ additionally needs to cancel part of the full moment. The implemented dimer hierarchy avoids this direct summation because it has only one effective disorder variable.

The model error has a separate scale. The analytic small-$z$ error bounds are $O((Wt)^4)$, so a fixed certified truncation tolerance $\epsilon$ shrinks the guaranteed time as $\epsilon^{1/4}/W$. Time refinement at fixed order cannot reduce the model-error bound.

## 6. Trustable regime

The sufficient **truncation-only** windows below apply to the infinite-lattice continuum-time methods for all $R$. Each tabulated value is a conservative cutoff for $Wt$.

| Target absolute error | TCL2 | NZ2 | PT2 |
|---:|---:|---:|---:|
| $10^{-4}$ | 0.291 | 0.322 | 0.346 |
| $10^{-3}$ | 0.516 | 0.571 | 0.614 |
| $10^{-2}$ | 0.912 | 1.012 | 1.084 |

The implemented certificates include the PT2 time tail and rounding, so their grid-specific radii can exceed these truncation-only bounds. Those intervals apply to the exact infinite-lattice escape. The lattice TCL2 and NZ2 numbers have empirical convergence checks and an analytic truncation theorem.

The empirical criterion in this table is agreement within $0.01$ of the local Chebyshev Monte Carlo mean at every measured radius and every core time up to the stated endpoint. The table uses an absolute error, and entries near its cutoff depend on the sampling uncertainty.

| $W$ | TCL2 endpoint | NZ2 endpoint | PT2 endpoint |
|---:|---:|---:|---:|
| 1 | 8 (last tested) | 8 (last tested) | 8 (last tested) |
| 2 | 8 (last tested) | 4 | 2 |
| 4 | 1 | 0.5 | 0.5 |
| 8 | 0.25 | 0.25 | 0.25 |
| 16 | 0.25 | 0.25 | 0.25 |

At $W=1$ the maximum TCL2 deviation from the sampled means through $t=8$ is about $9.1\times10^{-4}$. At $W=2,t=8$, TCL2 misses the $R=3$ reference by $0.0092$ with sampling SE $0.00051$, so the numerical value is close to the chosen cutoff. These observations give a usable short-time regime and an empirical weak-disorder extension. The measured secular generator growth and loss of positivity preclude a controlled long-time escape plateau from these approximations.

## 7. Strengths / weaknesses / failure modes

- The projection preserves trace, Hermiticity and the identity at every included order. Translation covariance eliminates coupling between momentum-transfer blocks. Second order depends on the disorder variance alone.
- TCL2 uses the current density matrix. NZ2 retains the full state history. Their resummations can differ greatly even when their first disorder-dependent coefficient is identical.
- The approximate maps can lose complete positivity and can produce negative site populations. PT2 can also yield large excursions of the escape probability. A probability close to one can conceal poor relative accuracy in the small remaining population.
- The global norm estimates drop kinetic cancellations and are pessimistic for observables that require many hops, especially early escape from a large box.
- Exact time-local evolution presupposes channel invertibility. Static disorder produces channel revivals and can produce singularities. The finite-order generator has its own secular behavior, and the calculations give no controlled localized plateau.

## 8. Generalisation

The derivation works for any bounded deterministic hopping operator and centered bounded diagonal disorder. Translation- and rotation-covariant observables can exploit whichever symmetries their initial state and lattice have. A translation-invariant disorder covariance other than a delta preserves the $q$ block but generally changes its rank structure. Other observables can be evaluated from the block density matrices before taking the momentum mean. In many-body systems the projection and symmetry still apply. The dimensions of the blocks increase sharply, and the sample-wise disorder operator norm can grow with the number of particles. A volume-uniform dynamical estimate would need more local control than the global bound used here.

## 9. Open ideas

- **Speculation.** Expand the exact dispersion phases in separable temporal basis functions and compress the NZ memory while retaining the equal-energy contribution. Then test the compressed memory against the full-history solve at fixed $W$.
- **Speculation.** A short-time estimate tailored to the escape projector could exploit the minimum number of hops before a disorder insertion contributes to its error. The computed integer coefficients provide a way to test this idea.
- **Speculation.** Use a CPTP parametrization of the averaged maps constrained by the first nonzero disorder coefficients and test it on the dimer and lattice. Channel positivity would then be built in, but accurate effects from interference and localization would still require independent checks.
