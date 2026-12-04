# M27 — Time-direction compression of the static-disorder influence functional

## 1. Method in one paragraph

I represent each site's static influence factor as a time matrix product operator (MPO), first in a local-time counter basis and then as a Gauss–Legendre sum of frequencies. I measure the optimal single-cut ranks of the sinc kernel and the temporal entanglement of the influence tensor. On the infinite square lattice I contract the compressed MPO on each connected set of sites that the two histories can visit, using inclusion–exclusion to sum influences with bounded support. Finite-cluster contraction is a deterministic quadrature over static frequency assignments. The continuum variant substitutes an enclosed propagator for the limit of the Trotter product. A second variant uses the finite Strang product explicitly. All reported intervals include the omitted path weight, quadrature and arithmetic. The Strang intervals also include splitting error.

- A. Strathearn, P. Kirton, D. Kilda, J. Keeling and B. W. Lovett, *Efficient non-Markovian quantum dynamics using time-evolving matrix product operators* (2018). [Nature Communications](https://doi.org/10.1038/s41467-018-05617-3)
- F. A. Pollock, C. Rodríguez-Rosario, T. Frauenheim, M. Paternostro and K. Modi, *Non-Markovian quantum processes: Complete framework and efficient characterization* (2018). [Physical Review A](https://doi.org/10.1103/PhysRevA.97.012127)
- M. R. Jørgensen and F. A. Pollock, *Exploiting the Causal Tensor Network Structure of Quantum Processes to Efficiently Simulate Non-Markovian Path Integrals* (2019). [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.123.240602)
- M. Cygorek and coauthors, *Simulation of open quantum systems by automated compression of arbitrary environments* (2022). [Nature Physics](https://doi.org/10.1038/s41567-022-01544-9)
- A. Lerose, M. Sonner and D. A. Abanin, *Influence Matrix Approach to Many-Body Floquet Dynamics* (2021). [Physical Review X](https://doi.org/10.1103/PhysRevX.11.021040)
- M. Sonner, A. Lerose and D. A. Abanin, *Influence functional of many-body systems: Temporal entanglement and matrix-product state representation* (2021). [Annals of Physics](https://doi.org/10.1016/j.aop.2021.168552)
- D. Slepian, *Prolate Spheroidal Wave Functions, Fourier Analysis, and Uncertainty — V: The Discrete Case* (1978). [Bell System Technical Journal](https://doi.org/10.1002/j.1538-7305.1978.tb02104.x)
- T. Jahnke and C. Lubich, *Error bounds for exponential operator splittings* (2000). [BIT Numerical Mathematics](https://doi.org/10.1023/A:1022396519654)

## 2. What is computed exactly and what is approximated

**One-site time tensor.** Write $H=V-A$ with $A$ the nearest-neighbour adjacency. On both time branches insert positions around each $e^{-ih V}$ in $(e^{ihA/2}e^{-ihV}e^{ihA/2})^N$, where $Nh=t$. At a site $y$ the local letter is $d_j=\mathbf{1}_{x_j^+=y}-\mathbf{1}_{x_j^-=y}$, with allowed values $-1,0,1$. Use an integer counter $c$ initially zero, transfer matrix $(T_d)_{c',c}=\mathbf{1}_{c'=c+d}$ and right contraction $\phi(hc)=\operatorname{sinc}(Whc/2)$. After $j$ potential gates, there are $2j+1$ reachable values. Pairing an arbitrary left word with an arbitrary right word gives $\phi(h(c_L+c_R))$. Reflection of the right index converts the balanced cut to the Toeplitz Gram matrix $G_{ab}=\phi(h(a-b))$. It is positive definite for $W>0$ because the finitely many distinct functions $e^{-ihav}$ are linearly independent on the support of $v$. Thus the exact minimal central bond is $2\lfloor N/2\rfloor+1$. The unfinished counter implementation can store as many as $2N+1$ values.

With uniform weight on each counter, the minimal rank for relative operator error $\epsilon$ is the number of $\lambda_j(G)>\epsilon\lambda_{\max}(G)$, by the optimality of the singular-value truncation. For absolute entrywise tolerance $\epsilon$ and a cut matrix of side $d$, the counts above $d\epsilon$ and above $\epsilon$ are respective lower and upper bounds on the minimal rank. They follow from $\|E\|_{\max}\le\|E\|_2\le d\|E\|_{\max}$. For the actual tensor with equally weighted forward/backward occupation words, the two distinct zero letters contribute multiplicity. The nonzero Schmidt values are the singular values of $DGD$, with $D_{aa}$ the square root of the counter probability from a trinomial walk with step weights $(1/4,1/2,1/4)$. Overall scalar normalisations cancel in the diagnostics. Entropy is $-\sum_j p_j\log p_j$ with $p_j=\lambda_j^2/\sum_i\lambda_i^2$ for the respective matrix. This word weighting emphasizes typical counters. The unweighted counter matrix retains worst-case local times across the full window. For $0<Wh<2\pi$, $WhG/(2\pi)$ on a balanced cut is the discrete time–band-limiting matrix. Its resolved frequency count at fixed threshold in the large-window regime is governed by $(2\lfloor N/2\rfloor+1)Wh/(2\pi)\simeq Wt/(2\pi)$, with the transition count depending on the tolerance. The code measures both rank and entropy across the grid.

**Frequency representation.** Replacing $\phi(s)$ with the positive $q$-node uniform Gauss rule gives transfer entries $\delta_{\ell\ell'}e^{-ihd v_\ell}$ and boundary weights $w_\ell$. The frequency index is constant through the entire time network, including gaps between returns to a site. Summing those indices after contracting the system network gives exactly a tensor-product Gauss collocation of the quenched propagators, with one frequency per site and the same value on both branches. A rank-$q$ quadrature defines one compatible bond representation at every cut. A best truncated SVD defines the minimal dimension for its chosen cut norm and can have a smaller rank than a uniform entrywise-accurate rule. The Gauss bound in §3 yields sufficient $q=O(Wt+\log(1/\epsilon))$ for uniform single-site kernel accuracy $\epsilon$. For bounded $Wt$ the factorial dependence gives a sharper small-$\epsilon$ estimate. M09's one-site multiplication operator in the Legendre basis is a Jacobi matrix whose leading $q$-by-$q$ block has exactly these Gauss nodes as eigenvalues and the weights as squared vacuum overlaps. An independent degree-$q-1$ cap at each site in augmented space is therefore unitarily equivalent to the tensor-product Gauss rule. M09 truncates a global polynomial degree and a reachability graph. M10's deterministic sparse grid also replaces the static integral by collocation, and its stochastic variants sample the joint frequency labels. [M09 report](../M09_augmented_pc/REPORT.md), [M10 report](../M10_uq_sampling/REPORT.md)

**Active supports.** Both kinetic factors in the split step admit a hopping series. In the continuum the same series is ordered in the interaction picture of $V$. The union $C$ of sites visited by the branches is a finite connected set containing the origin. Propagating on an induced cluster $S$ sums exactly the path pairs with $C\subseteq S$. The finite support sum through $|C|\le K$ can be computed without enumerating time words. For a rooted cluster $S$ with $b(S)$ exterior neighbours, its multiplier in the restricted-propagator sum is $\sum_{r=0}^{K-|S|}(-1)^r\binom{b(S)}{r}$. To see this, fix a pair with visited set $C$ and expand over all auxiliary root-connected sets containing $C$. Its coefficient on a given connected superset is the alternating sum over the subsets of neighbours of $C$ that it contains. The sum vanishes if this superset strictly contains $C$, since connectedness gives at least one such neighbour. The coefficient on $C$ itself is one. Equivalently, the connected-set Möbius function for $S\subseteq C$ is $(-1)^{|C\setminus S|}$ when every site in $C\setminus S$ touches $S$, and zero otherwise. The implementation uses the closed binomial sum above, dihedral lattice symmetries and identical rooted graphs with the same measurement marks. All sites out to any retained support are allowed. The cardinality bound implies a maximum Manhattan distance $K-1$.

The contraction for fixed frequencies evolves a single amplitude on the cluster and forms endpoint probabilities. I evaluate both $R=0$ and $R=3$ with that amplitude. I sum the included paths of $F-\beta$ where $F=\prod_y\phi(\tau_y^+-\tau_y^-)$, and add $\beta$ times the exact infinite-lattice clean probability. The control coefficient $\beta$ is fixed analytically. The continuum variant uses a scaled polynomial exponential action for each assignment. The finite-step variant uses enclosed kinetic matrices and diagonal phases. For a variable-rank contraction, let $K_0=0$ and sum successive differences of the size-$K_i$ and size-$K_{i-1}$ approximations, using the same rank $q_i$ on both terms of each difference. This applies a common Gauss rule to every path pair in that shell. It allows a lower rank at larger supports with little unsigned weight.

## 3. Error control

**Support truncation.** Define $B$ as the total unsigned weight of matching endpoint paths in the measured region and $B_K$ as the part supported on at most $K$ sites. Since the absolute ordered weights are generated by $e^{tA}$ separately on each branch, the total matched mass is $I_0(4t)^2$ and the box mass is $\big[\sum_{j=-R}^{R}I_j(2t)^2\big]^2$. The support-restricted values replace the unitary cluster evolution with $e^{t A_S}$ in the same integer-weighted graph sum. The absolute sums converge since all pairs have total unrestricted mass $e^{8t}$. The split product gives the same positive mass by composition of its kinetic factors. Every sinc is in $[-1/3,1]$ and $1-\operatorname{sinc}(z)\le z^2/6$. The signed local-time differences have positive part summing to at most $t$, and likewise for the negative part. Product telescoping gives $F\in[1-b,1]$ for $b=\min(4/3,W^2t^2/12)$. With $\beta=1-b/2$, the omitted centered contribution is at most $(b/2)(B-B_K)$. For any positive-rank quadrature, the cluster evolution is unitary for each sample. Consequently the complement estimate from inside and direct escape from outside agree in exact arithmetic, including after applying the support sum and clean control. I choose the region giving the smaller combined support and Gauss bound.

**Frequency truncation.** Gauss–Legendre Hermite interpolation for $\cos(Wsu/2)$ on $[-1,1]$ gives
$$
|\phi(s)-\phi_q(s)|\le g_q(s)
=\frac{(W|s|/2)^{2q}}{(2q)!(2q+1)\ell_q^2},\qquad \ell_q=2^{-q}{2q\choose q}.
$$
The squared integral norm of the monic node polynomial is $[(2q+1)\ell_q^2]^{-1}$ for the uniform probability measure. Symmetry gives zero sine error. Since both characteristic functions have modulus at most one, telescoping costs at most $2g_q(t)$ per pair, using $\sum_y |s_y|^{2q}\le 2t^{2q}$. The bound for a shell multiplies this factor by $B_{K_i}-B_{K_{i-1}}$. The zero-hop pair has zero quadrature error and is removed from the inside mass in the first shell.

**Numerical enclosure.** The continuum evaluates the real-spectrum Taylor action over dyadic substeps with $x=h(4+W/2)\le4$. The scalar integral remainder, hence the substep vector error per unit input norm, is at most $x^{m+1}/(m+1)!$. Gauss nodes and weights, kinetic and clean exponentials used for bounds, Bessel values and interval calculations are enclosed with Arb. Node and weight conversions satisfy relative error at most $2u$, where $u=2^{-53}$. With binary64 round-to-nearest and $\gamma_p=pu/(1-pu)$, expansion of the sparse Taylor recurrence has at most $16(m+1)$ relative factors per operation path. This includes the coefficient conversions, complex phase permutation, the at most four neighbour additions per row, scalar division and multiplication, and accumulation across degrees. The componentwise majorant is the polynomial in the entrywise absolute sparse operator, whose norm is at most $4+W/2$. This gives a substep vector roundoff bound $\gamma_{16(m+1)}e^x+2^{-950}$. The additive allowance dominates possible absolute underflow terms after amplification by the same polynomial. If a single-step error is $\eta$, the error over $L$ steps is at most $(1+\eta)^L-1$ by comparison to a unitary. Converting a final norm error $e$ to a probability adds at most $2e+e^2$. Products of weights and population sums use nonnegative block accumulation with the full depth allowance in the code. Bipartite symmetry gives equality of the probabilities at assignments $v$ and $-v$. Opposite quadrature points can share one evaluation with the correct pair weight. The final integer-weighted sum uses Arb, and multiplies numerical errors by the absolute graph coefficients. Portable centers also include the midpoint and decimal conversion allowance for reuse in the shell differences. All reported endpoints are rounded outwards and intersected with $[0,1]$.

**Trotter error.** The continuum rows have no time-splitting term. For the split rows, the skew-adjoint generators $X=iA$ and $Y=-iV$ give the global operator error
$$
t h^2\left(\|[X,[X,Y]]\|/24+\|[Y,[X,Y]]\|/12\right)
\le t h^2(4W+W^2)/3.
$$
The defect of the Strang step, multiplied by its inverse on the right, is the difference of two conjugation integrals of $[X,Y]$. Subtract their common endpoint value times $h/2$. Unitarity gives defect norm at most $h^2(\|[X,[X,Y]]\|/8+\|[Y,[X,Y]]\|/4)$. Integration and then telescoping give the stated bound. For the lattice $\|[A,V]\|\le4W$, $\|[A,[A,V]]\|\le32W$ and $\|[V,[A,V]]\|\le4W^2$, by row and column sums and $\|A\|\le4$. The expectation of a projection changes by at most the vector error for unit pure states. For the numerical splitting calculation, each kinetic or diagonal matrix component is converted with checked absolute error at most $2u$. The real embedding of a complex matrix with entries bounded by one has absolute row and column sums at most twice its dimension. The dense multiply and the conversion are covered by $2n\gamma_{16(n+1)}+2^{-950}$ for dimension $n$, with $n=1$ for each diagonal phase. I compound these errors against the exact unitary factors and use the same summation budget as in the continuum. Step refinement below is an independent convergence diagnostic.

## 4. Results

**Validation.** A literal dimer counter contraction and the split frequency contraction differ by 1.44e-15. The continuum dimer contraction differs by 1.94e-16 from integrating its analytic detuning formula with an independent Gauss rule. The *uncentered* clean-lattice support sum at the largest validation cutoff differs from the free Bessel result by 8.54e-07 at $R=0$ and 1.37e-07 at $R=3$. The omitted unsigned masses bound these discrepancies. [Validation data](validation.json)

**Single-site temporal rank.** The cutoff time step is $1/32$. Ranks in the table are relative operator-norm ranks. The full data also give relative Frobenius ranks at $10^{-3}$. Word entropies grow more slowly than the unweighted ones. At large $Wt$ the uniform-counter spectrum retains roughly the time–bandwidth count even though the word multiplicities emphasize a much narrower window. [Single-site data](spectrum.csv)

![Single-site temporal rank and entropy across disorder strengths](spectrum.png)

| W | t | Exact cut rank | Wt/(2π) | Counter rank 10⁻³ | Counter rank 10⁻⁶ | Counter entropy (nats) | Word rank 10⁻³ | Word entropy (nats) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.5 | 17 | 0.0846 | 2 | 2 | 5.14e-05 | 1 | 1.81e-06 |
| 1 | 2 | 65 | 0.323 | 2 | 3 | 0.00662 | 2 | 2.42e-05 |
| 1 | 8 | 257 | 1.28 | 4 | 5 | 0.419 | 2 | 0.00031 |
| 1 | 32 | 1025 | 5.1 | 8 | 10 | 1.67 | 2 | 0.00368 |
| 1 | 64 | 2049 | 10.2 | 14 | 16 | 2.34 | 2 | 0.012 |
| 4 | 0.5 | 17 | 0.338 | 2 | 3 | 0.0077 | 2 | 0.00031 |
| 4 | 2 | 65 | 1.29 | 4 | 5 | 0.428 | 2 | 0.00369 |
| 4 | 8 | 257 | 5.11 | 8 | 10 | 1.67 | 3 | 0.037 |
| 4 | 32 | 1025 | 20.4 | 24 | 28 | 3.03 | 4 | 0.241 |
| 4 | 64 | 2049 | 40.8 | 45 | 49 | 3.71 | 5 | 0.463 |
| 16 | 0.5 | 17 | 1.35 | 4 | 5 | 0.465 | 3 | 0.0373 |
| 16 | 2 | 65 | 5.17 | 8 | 11 | 1.68 | 4 | 0.242 |
| 16 | 8 | 257 | 20.5 | 24 | 28 | 3.03 | 6 | 0.74 |
| 16 | 32 | 1025 | 81.6 | 87 | 91 | 4.4 | 11 | 1.37 |
| 16 | 64 | 2049 | 163 | 169 | 173 | 5.1 | 15 | 1.7 |

**Escape and error budgets.** The table selects the continuum variant with the smallest uncapped error radius for each shown cell. Support and Gauss columns give separate analytic allowances. The wall time charges the whole evaluated batch of graphs and assignments. A shell schedule is listed as successive upper cutoffs and ranks. The production Chebyshev reference was used only for comparison. Its Monte Carlo standard errors are descriptive. [Reference results](../../reference/reference.csv), [Benchmark-format results](results.csv)

| W | R | t | K/q | M27 | Reference mean | Ref. SE | Support | Gauss | Error radius | Wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0.25 | 6/3 | 0.2241350047 | 0.2241363723 | 7.48e-07 | 5.24e-09 | 6.76e-11 | 6.72e-09 | 5.76 |
| 1 | 3 | 0.25 | 5/3 | 1.035339399e-07 | 1.035331252e-07 | 1.15e-13 | 7.85e-11 | 2.61e-17 | 3.38e-10 | 5.76 |
| 1 | 0 | 0.5 | 8/3 | 0.65524382 | 0.6552583528 | 8.24e-06 | 2.08e-07 | 2.43e-08 | 3.75e-07 | 3.74 |
| 1 | 3 | 0.5 | 7/3 | 2.471144029e-05 | 2.471774167e-05 | 1.01e-10 | 2.21e-07 | 7.41e-13 | 2.48e-07 | 3.74 |
| 1 | 0 | 1 | 8/3 + 10/2 | 0.9930431238 | 0.9930963847 | 2.72e-05 | 0.000295 | 6.56e-05 | 0.000369 | 55.6 |
| 1 | 3 | 1 | 8/3 + 10/2 | 0.004769361697 | 0.004768718448 | 6.47e-08 | 0.00104 | 1.76e-05 | 0.00107 | 55.6 |
| 2 | 0 | 1 | 9/3 | 0.9804569901 | 0.9802813828 | 0.000104 | 0.00446 | 0.00165 | 0.00611 | 152 |
| 2 | 3 | 1 | 9/3 | 0.004610563961 | 0.004614557376 | 2.52e-07 | 0.00706 | 4.98e-06 | 0.00706 | 152 |
| 4 | 0 | 0.5 | 8/4 | 0.6280485561 | 0.6278961328 | 0.000122 | 3.32e-06 | 4.52e-07 | 4.11e-06 | 92.1 |
| 4 | 3 | 0.5 | 8/4 | 2.36692949e-05 | 2.371529436e-05 | 1.56e-09 | 2.11e-06 | 1.62e-11 | 2.44e-06 | 92.1 |
| 4 | 0 | 1 | 9/3 | 0.9381088172 | 0.937453193 | 0.000328 | 0.0178 | 0.106 | 0.123 | 186 |
| 4 | 3 | 1 | 9/3 | 0.004039274484 | 0.004057893959 | 8.79e-07 | 0.0282 | 0.000319 | 0.0286 | 186 |
| 8 | 0 | 0.5 | 7/5 | 0.5572669398 | 0.5575063947 | 0.000379 | 9.13e-05 | 1.3e-06 | 9.28e-05 | 17.8 |
| 8 | 3 | 0.5 | 7/5 | 2.041449872e-05 | 2.082289438e-05 | 5.4e-09 | 1.41e-05 | 3.95e-11 | 1.43e-05 | 17.8 |
| 16 | 0 | 0.25 | 7/5 | 0.1851785506 | 0.1853091588 | 0.000136 | 1.14e-07 | 2.31e-07 | 4.09e-07 | 13.1 |
| 16 | 3 | 0.25 | 5/5 | 8.731346085e-08 | 8.700563579e-08 | 2.45e-11 | 2.01e-08 | 8.91e-14 | 2.25e-08 | 13.1 |
| 16 | 0 | 0.5 | 6/6 + 8/3 | 0.4123416059 | 0.4129604517 | 0.000684 | 1.33e-05 | 0.000259 | 0.000273 | 40.3 |
| 16 | 3 | 0.5 | 6/6 + 8/3 | 1.28701585e-05 | 1.287180453e-05 | 1.3e-08 | 8.44e-06 | 4.78e-06 | 1.39e-05 | 40.3 |
| 16 | 0 | 1 | 3/5 | 1.013078178 | 0.6349131553 | 0.00129 | 8.57 | 11.4 | 20 | 0.124 |
| 16 | 3 | 1 | 3/5 | 0.001607048086 | 0.0006745735316 | 1.82e-06 | 0.0805 | 9.88e-324 | 0.0805 | 0.124 |

**Loss of accuracy.** The following rows take the largest tested support and then the highest rank for that support, with smaller supports shown where they illustrate refinement. The support drift compares with the preceding cutoff using the same rank. Where available, the frequency drift compares the next lower rank at the same cutoff. The reference discrepancies include Monte Carlo uncertainty. A small frequency drift can coexist with a much larger reference discrepancy. High $W$ sometimes reduces the observed support sensitivity and also makes a frequency cap more expensive.

| W | R | t | K/q | M27 | Abs. ref. gap | Support drift | Rank drift | Error radius |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 2 | 8/3 | 0.86318874 | 0.111 | 0.0603 | 0.000512 | 613 |
| 1 | 0 | 2 | 9/2 | 0.96732204 | 0.00695 | 0.104 | — | 448 |
| 1 | 3 | 2 | 9/2 | 0.35277415 | 0.00945 | 0.0164 | — | 547 |
| 4 | 0 | 2 | 8/3 | 1.1593665 | 0.204 | 0.329 | — | 5.74e+03 |
| 4 | 3 | 2 | 8/3 | 0.21393695 | 0.0137 | 0.0335 | — | 2.47e+03 |
| 16 | 0 | 1 | 8/4 | 0.63293552 | 0.00198 | 0.00345 | 0.0489 | 125 |
| 16 | 3 | 1 | 8/4 | 0.00075165481 | 7.71e-05 | 5.9e-05 | 1.05e-05 | 0.321 |
| 16 | 0 | 2 | 8/3 | 1.2416862 | 0.594 | 0.0296 | — | 1.35e+07 |
| 16 | 3 | 2 | 7/4 | -0.061892051 | 0.0715 | 0.233 | 0.00563 | 1.38e+05 |
| 16 | 3 | 2 | 8/3 | 0.045060461 | 0.0354 | 0.101 | — | 3.2e+05 |
| 1 | 0 | 4 | 8/2 | 177.70995 | 177 | 247 | — | 2.12e+10 |
| 16 | 0 | 4 | 6/5 | -48.678974 | 49.3 | 87.4 | — | 1.98e+14 |

**Explicit time steps.** The two right columns give deterministic allowances against the continuum lattice quantity. The observed difference is against the same finite-shell, finite-rank contraction in continuum time. The global splitting estimate is deliberately uniform in the disorder samples, and the total interval can already be limited by discarded support or quadrature.

| W | t | Strang steps | Observed step error | Bound on splitting | Total error radius |
| --- | --- | --- | --- | --- | --- |
| 4 | 0.5 | 16 | 0.000169 | 0.00521 | 0.00545 |
| 4 | 0.5 | 4 | 0.00272 | 0.0833 | 0.0836 |
| 4 | 0.5 | 64 | 1.05e-05 | 0.000326 | 0.000568 |
| 16 | 0.5 | 16 | 0.000636 | 0.0521 | 0.0569 |
| 16 | 0.5 | 4 | 0.0102 | 0.833 | 0.838 |
| 16 | 0.5 | 64 | 3.97e-05 | 0.00326 | 0.00805 |
| 16 | 1 | 16 | 0.00165 | 0.417 | 22.4 |
| 16 | 1 | 4 | 0.024 | 6.67 | 28.7 |
| 16 | 1 | 64 | 0.000103 | 0.026 | 22.1 |

**Equal wall budget.** At 60 recorded single-thread seconds per configuration, the table gives the largest *core-grid* time with absolute radius at most $10^{-3}$. Costs include the M27 catalogue and the M09 build where matched diagnostics are available. They exclude one-time imports and JIT compilation. The previous workers used the same workstation under a different shared load. M15's recorded intervals are pointwise probabilistic under its sampling assumptions and use its stated numerical guard. The M15 projection charges the measured pilot run, extrapolates the draws affordable at its throughput, and inserts its measured variance and envelope into the reported empirical Bernstein formula. This projection has no new confidence guarantee. M15 averages exactly on each sampled history, while M27 sums paths on each support and bounds the rest by unsigned mass. [M09 benchmark results](../M09_augmented_pc/results.csv), [M15 benchmark results](../M15_path_mc/results.csv), [M15 pilot data](../M15_path_mc/pilot.csv)

| W | R | M27 deterministic | M09 deterministic | M15 pointwise | M15 projected |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0.5 | 2 | 0.5 | 1 |
| 1 | 3 | 0.5 | 1 | 1 | 1 |
| 2 | 0 | 0.5 | 1 | 0.5 | 0.5 |
| 2 | 3 | 0.5 | 1 | 1 | 1 |
| 4 | 0 | 0.5 | 1 | 0.5 | 0.5 |
| 4 | 3 | 0.5 | 1 | 1 | 1 |
| 8 | 0 | 0.5 | 0.5 | 0.25 | 0.5 |
| 8 | 3 | 0.5 | 0.5 | 1 | 1 |
| 16 | 0 | 0.5 | 0.5 | 0.25 | 0.5 |
| 16 | 3 | 0.5 | 0.5 | 1 | 1 |

## 5. Complexity

Let $G_k$ be the number of distinct rooted and measurement-marked graphs of size $k$, and let $q$ be the frequency rank. The continuum action costs $O(\sum_{k\le K}G_k q^k\,k\,Lm)$ using $L$ substeps and polynomial degree $m$. The dense kinetic split has $O(\sum_{k\le K}G_k q^k k^2 N)$ contraction work. Reflection of every frequency halves the assignment count up to the central configuration. The code streams assignments and stores the graph catalogue, one small work vector per branch, and scalar accumulators. The independent single-site full diagonalization has cubic time and quadratic memory in the uncompressed counter dimension. Increasing $R$ only changes the measurement marks and which unsigned mass is used, although preserving more geometric marks may reduce graph equivalence. With dynamic support growth, $K$ is selected by the actual omitted mass. A sufficient bound from combined hop count is $B-B_K\le\sum_{\ell\ge K}(8t)^\ell/\ell!$, since a union with more than $K$ sites requires at least $K$ hops. This gives a sufficient linear-in-$t$ cutoff at fixed accuracy. In the frequency direction, the factorial Gauss estimate sets the $Wt$ and tolerance dependence. Reducing the inner rank using the low weight of large supports changes the prefactor and the base of the largest exponential.

| K | Rooted supports of size K | Lattice symmetry classes of size K | Distinct marked graphs for cutoff K |
| --- | --- | --- | --- |
| 5 | 315 | 46 | 22 |
| 6 | 1296 | 172 | 63 |
| 7 | 5320 | 689 | 196 |
| 8 | 21800 | 2763 | 640 |
| 9 | 89190 | 11241 | 2154 |
| 10 | 364460 | 45706 | 7358 |

The catalogue build took 34.1 s. For the uniform-rank pilot at $W=16,t=2,K=8,q=3$, the largest size layer took 58.9 s and the batch used 1622458 reflected assignments. A sufficient rank from the full inside unsigned mass for a Gauss radius of $5\times10^{-4}$ is 18. Extrapolating the measured largest-layer time by the assignment ratio at that rank gives 3.1 wall-years at the same cutoff, before improving the support error. This extrapolates only the cost of the sufficient uniform-rank design. Adaptive shell ranks and improved error estimates could reduce it. At $W=16,t=0.5,R=0$, moving from the single-rank radius 0.000613 to the shell schedule radius 0.000273 took 40.3 s for the shell configuration. The shell run used 2.64e+06 reflected assignments. Keeping rank six through its largest support would require 3.93e+08.

## 6. Trustable regime

Deterministic endpoints below use the intersection with the physical probability range. The error criterion measures the maximum distance from the reported estimate to either endpoint. The width criterion follows the wave comparison convention. Values are the last computed core time meeting each criterion, with no interpolation in time. Later estimates can agree with the reference at finer accuracy than the analytical allowance, which does not establish a longer certified window.

| W | R | Last t with error ≤ 10⁻³ | Last t with width ≤ 10⁻³ |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 1 | 3 | 0.5 | 0.5 |
| 2 | 0 | 0.5 | 0.5 |
| 2 | 3 | 0.5 | 0.5 |
| 4 | 0 | 0.5 | 0.5 |
| 4 | 3 | 0.5 | 0.5 |
| 8 | 0 | 0.5 | 0.5 |
| 8 | 3 | 0.5 | 0.5 |
| 16 | 0 | 0.5 | 0.5 |
| 16 | 3 | 0.5 | 0.5 |

The verified single-site rank is small enough to compress the counter, especially at weak $W$. Its growth with $Wt$ and the product of active-site ranks dominate the contraction cost. The lattice certificate also loses the phase cancellations in the omitted supports. The measured rank and support drifts at intermediate times diagnose these two problems separately. At larger times the estimates can leave the physical probability interval. The experiments give no controlled plateau estimate.

## 7. Strengths / weaknesses / failure modes

- The local MPO preserves infinite memory through a persistent counter or frequency index. Both bases keep exact dependence on the total local time before frequency truncation.
- The support sum and the clean Bessel control work directly on the infinite lattice. The deterministic bound charges discarded histories and all numerical stages.
- Temporal compression makes a single retained site inexpensive in favourable $Wt$ regimes. Contracting many independent sites multiplies those ranks, as it does in deterministic collocation.
- Strong disorder damps many histories and can improve observed cutoffs for the support of the wave function. The worst-case support certificate only uses a uniform bound on the phase factors. The detuning band is wider, so the frequency factor gets harder at fixed $t$. The tested shell scheme gives a short-time gain within this method and no extension beyond the peer deterministic frontier.
- Uniform-counter and word-weighted spectral error do not propagate to an observable bound without controlling the contraction with the other site tensors. The lattice bound uses uniform characteristic-function error instead.
- M08 shows an independent failure mode for time-local or finite-order memory equations in the same model. Here memory is retained and the practical restrictions come from the number of supported sites and frequency assignments. [M08 report](../M08_tcl_master/REPORT.md)

## 8. Generalisation

A diagonal final observable can be placed at the common endpoint, with its weight included in the positive-mass calculation. Coherences allow different endpoints and require the analogous two-endpoint unsigned bound. Multitime interventions alter the kinetic and measurement contractions but retain the same static label across the intervention. Other graphs with bounded degree admit the same rooted-support construction and an unsigned hopping semigroup, though the square-lattice Bessel formula must be replaced. Other bounded marginals admit their own positive quadrature. A many-body disordered Hamiltonian still accumulates signed local occupation times, but many sites are occupied simultaneously and the system itself has a larger configuration dimension. Both changes make the product contraction grow faster.

## 9. Open ideas

- **Speculation.** Integrate occupation-time powers in the unsigned hopping series to replace the worst-case $2t^{2q}$ quadrature factor by support-dependent dwell moments. This would test whether actual short site visits can offset the single-site bandwidth at strong disorder.
- **Speculation.** Use resonant-cluster reorganisations to bound the omitted-support amplitude after cancellations. A valid certificate would need probability-weighted resonance control, since a small typical localisation volume does not itself bound the absolute path tail.
- **Speculation.** Study weighted temporal cuts induced by the kinetic trajectories and compare them to the unweighted and word-multiplicity cuts. A useful observable certificate would also need a norm bound on the environment of each truncated bond.

The benchmark CSV contains 294 intervals. The wrapper reproduces the measurements, plot and tables with each stage on one thread under the requested niceness, address-space and time limits. [run.sh](run.sh), [results.csv](results.csv)
