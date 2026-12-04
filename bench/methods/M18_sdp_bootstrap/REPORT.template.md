# M18_sdp_bootstrap

## 1. Method in one paragraph

We bound escape for the central initial state and iid uniform disorder by relaxing dynamics in the augmented one-particle Hilbert space. The relaxation tracks a small set of Krylov coordinates and uses positive Gram matrices to couple those coordinates to the unknown inside and outside probabilities. One scheme integrates the equations of motion against Bernstein polynomials on time panels. The other constrains the states at successive time points using two-endpoint Padé identities. A degree-capped occupation variant keeps the forcing from omitted configurations as conic variables and bounds their joint norm. Both endpoint optimizations are SOCPs, a special case of semidefinite programming. We repair and verify the rounded solver duals to get deterministic infinite-volume bounds.

- Scott Lawrence, Brian McPeak and Duff Neill, *Bootstrapping time-evolution in quantum mechanics* (2024). [arXiv:2412.08721](https://arxiv.org/abs/2412.08721)
- Mateus Araújo, Andrew J. P. Garner and Miguel Navascués, *Non-commutative optimization problems with differential constraints* (2024 preprint, 2026 journal publication). [arXiv:2408.02572](https://arxiv.org/abs/2408.02572)

## 2. What is computed exactly and what is approximated

**Augmented state.** In $\mathcal K=L^2(\Omega,\mathbb P)\otimes\ell^2(\mathbb Z^2)$ put $\Psi(s)(v,x)=\psi_x(s;v)$ and let $\mathcal H$ act as $H(v)$ in each fiber. Then $\Psi(s)=e^{-is\mathcal H}e_0$ with $e_0=1\otimes\delta_0$, $\|\Psi(s)\|=1$, and $P_{\rm esc}=\|Q_R\Psi(s)\|^2$ for the spatial outside projector $Q_R$ tensored with identity. Partial trace over disorder gives the disorder-averaged density. In normalized Legendre products, a basis vector is $(x,\alpha)$ with chaos degree $|\alpha|$. Hopping preserves $\alpha$. Multiplication by $v_x$ connects $\alpha$ to $\alpha\pm e_x$, with edge coefficient $Wk/(2\sqrt{4k^2-1})$ between single-site degrees $k-1$ and $k$. Equivalently, the usual $C_\alpha(x,y)$ obey $i\dot C_\alpha=-\sum_{z\sim x}C_\alpha(z,y)+\sum_{z\sim y}C_\alpha(x,z)+\mathbb E[(v_x-v_y)p_\alpha\psi_x\bar\psi_y]$, where the final terms use the same Legendre recurrence. Our lift works with $\Psi$ directly. Its dimension is reduced by the cyclic initial state and by simultaneous square symmetries of particle positions and disorder configurations.

**Trial coordinates and positivity.** Let $q_i$ be the stored real Lanczos vectors, interpreted exactly as dyadic vectors in the normalized orbit basis. Index them from $0$ to $n-1$. They have alternating parity under $(-1)^{x_1+x_2+|\alpha|}$ because $\mathcal H$ flips that parity. Consequently $y_i(s)=\langle(-i)^i q_i,\Psi(s)\rangle$ is real, and $y(0)=(1,0,\ldots)$. Write $U$ for the map giving $y$ on the real space after the parity-dependent phase change. A checked bound $\|U\|\le b_0$ gives $\|y(s)\|\le b_0$. With $P=Q_R$ or $P=I-Q_R$, we construct a factor $F_P$ with $F_PF_P^{\mathsf T}\succeq UPU^{\mathsf T}$. Thus $y(T)=F_{Q_R}c_{\rm out}+F_{I-Q_R}c_{\rm in}$ with $\|c_{\rm out}\|^2\le p$, $\|c_{\rm in}\|^2\le1-p$, and $0\le p\le1$ for the true $p=P_{\rm esc}$. This follows by taking $c_P=F_P^{-1}UP\Psi(T)$, since $F_P^{-1}UP$ is a contraction. The latter inequalities are arrow-matrix PSD constraints, implemented using second-order cones. Endpoint variables can represent any $p$ consistent with these projection inequalities.

**Occupation model.** Write $K_{i,i-1}=\beta_i$ and $K_{i,i+1}=-\beta_{i+1}$ for the nominal skew tridiagonal matrix, with $\beta_0=0$ at the lower end. For $i<n-1$ there is an exact identity $\dot y_i=(Ky)_i+e_i$ with $|e_i|\le\epsilon_i$ from a checked recurrence residual. On a panel $[s_0,s_0+h]$ take $m_j=(d+1)\int_0^1B_{j,d}(u)y(s_0+hu)\,du$, where $B_{j,d}$ is the Bernstein basis. Each $\|m_j\|\le b_0$ by convexity. For each interior coordinate $i$ and each $j$, the left side of the panel equation is

$$
 (d+1)[\delta_{jd}y_i(s_0+h)-\delta_{j0}y_i(s_0)]
 +(d-j+1)m_{j-1,i}+(2j-d)m_{j,i}-(j+1)m_{j+1,i},
$$

with terms outside the index range absent. Integration by parts gives $h(Km_j)_i$ up to $h\epsilon_i$. Endpoint values are shared by adjacent panels. The last coordinate's equation is omitted. Positivity is imposed on the individual normalized Bernstein averages. Joint realizability as moments of a single normalized trajectory is relaxed.

**Degree-capped occupation model.** Construct $q_i$ using $P_G\mathcal H P_G$, where $G$ is the reachable graph with degree cap $p$ and depth $D$. Compute the boundary vectors $(1-P_G)\mathcal H q_i$, treating their floating matvec values as dyadic vectors and adding their rounding error to $\epsilon_i$. Their overlaps, in the phase of $y_{i+1}$, enter $\dot y_i=(Ky)_i-(F_\partial w)_i+e_i$. Here $F_\partial$ dominates the boundary Gram matrix just as at the spatial measurement. The disjoint core and boundary supports imply $\|(m_j/b_0,w_j)\|\le1$ for the panel averages, where $w_j$ is the averaged contraction of the actual boundary state. For $D=n-1$ every boundary vector used by a retained derivative has degree $p+1$. The Legendre raising norm is at most $b=W/(2\sqrt3)$. For the exact state the norm of the degree-$\ge m$ component is at most $(bs)^m/m!$. Indeed, variation of constants on that component integrates the force from degree $m-1$, giving the bound by induction. The model additionally caps $\|w_j\|$ by the normalized Bernstein average of this bound with $m=p+1$. For $D<n-1$, the boundary may also contain graph-depth leakage. We use the sum of the same degree bound and a Chebyshev tail at the panel's far endpoint, with a cap at unity. To justify this sum, compare full propagation to propagation with only the degree cutoff by Duhamel, then use exact polynomial locality up to order $D$ for the latter. No boundary forcing is set to zero in this variant.

**Time-stepping model.** For a step of length $h$, let $P_m(z)=\sum_{k=0}^m\frac{(2m-k)!m!}{(2m)!(m-k)!k!}z^k$. For scalar $z$, repeated integration by parts of $\int_0^1 e^{uz}u^m(1-u)^m\,du$ gives

$$
 P_m(-z)e^z-P_m(z)=\frac{(-1)^m z^{2m+1}}{(2m)!}\int_0^1 e^{uz}u^m(1-u)^m\, du.
$$

Apply functional calculus at $z=-ih\mathcal H$ and use unitarity. With $a=4+W/2$, the operator defect is bounded by $(ha)^{2m+1}(m!)^2/[(2m)!(2m+1)!]$. Row $i$ uses $m\le n-1-i$ so its $K^k$ stencils only require retained equations. If $A=\max(a,2\max\beta_i)$ and $\epsilon=\max_i\epsilon_i$, each projected $k$th derivative differs from the corresponding $K^ky$ by at most $k A^{k-1}\sqrt n\,\epsilon$. This follows by expanding the recurrence and using $\|\mathcal H\|\le a$ on derivatives of the residual overlaps. The model imposes the resulting two-endpoint inequalities, with coefficient enclosures, plus $\|y(s+h)-y(s)\|\le h b_0\|\mathcal H e_0\|$ from unitarity and the initial second spectral moment. The last row has no Padé constraint. This model uses a bounded step defect and no occupation variables.

## 3. Error control

**Exact relaxation.** The actual infinite-volume trajectory supplies a feasible assignment to every constraint, including all endpoint norms, normalization and initial conditions. Optimizing $p$ in both directions therefore gives a two-sided bound. There is no finite-volume correction to the reported intervals. When a graph cutoff is used, it restricts only the test vectors and is accounted for in their recurrence. The degree-tail prior and Padé defect are deterministic inequalities. At any finite level the cones may contain other assignments, which is why the width can grow to the full probability range.

**Input enclosures.** The graph construction and orbit-normalized matrix entries reuse M09. The nonzero weights are rounded from Arb with relative error at most $2u$, with $u=2^{-53}$, plus the library's absolute allowance. The entrywise absolute sparse matrices have norm at most $a$, by compression and the parity/degree gauges of the hopping and potential. A checked row length of at most 12 and a checked bound $\|q_i\|\le2$ give at most $60ua$ of local matvec error plus an underflow allowance. The subtraction and division in the Lanczos recurrence contribute less than $40ua$ given $0<\beta_i<2a$. The extra boundary matvec in the degree-capped case has the same $60ua$ allowance. The code allocates $256ua$ or $512ua$ plus an absolute underflow allowance. This certifies the local equation for the stored vectors and avoids a Lanczos forward-error estimate. Chunked dot products and pairwise summation enclose their Gram matrices. For blocks of length at most 512, with $L$ levels allowed for the reduction, the dot-product error is bounded by $4(512+L)u\|q_i\|\|q_j\|$ plus the absolute allowance. The actual code uses the corresponding norm bound for the boundary vectors. It checks Gram norm bounds and factor domination by interval Gershgorin tests. Time coefficient and right-hand-side errors are enclosed with Arb. The certificate assumes standard binary64 round-to-nearest sparse and BLAS multiply/add operations, including the usual absolute underflow bound.

**Verified duals.** The solver proposes a dual vector for each optimization in the convention $Ax+s=b$, $s\in\mathcal C$. We round it to dyadics, repair nonnegative and second-order cone membership and check membership with Arb. No stationarity equality is assumed. For a dual vector $z\in\mathcal C^*$, set $r=c+A^\mathsf Tz$. When $|x_i|\le B_i$, every feasible $x$ has

$$c^\mathsf T x\ge -b^\mathsf T z-\sum_i B_i|r_i|.$$

We evaluate that bound with Arb and round the CSV endpoints outwards. In particular, solver flags and primal objective values are diagnostics only. @@DUALS@@

## 4. Results

@@VALIDATION@@

The table shows the narrowest single tested certificate for each displayed cell. Endpoints here are shortened for display. See `results.csv` for outward-rounded endpoints and `diagnostics.csv` for the individual floating objectives, solver flags, timings and reference intervals.

@@HEADLINE@@

The successive levels below show widths for $R=0$ / $R=3$. The spatial Krylov, degree-capped and time levels change across rows, so the complete family need not be nested.

@@LEVELS@@

@@DRIVERS@@

The next comparison uses the best published deterministic widths of each benchmark worker at the same grid cells. A dash means that worker had no published rigorous result at that cell. @@M17@@

@@EXTERNAL@@

For a direct control, we ran the M09 propagation and the smaller of its available integrated-flux and degree-plus-depth state bounds on the **same degree/depth graph** used by the conic run. The conic solver uses a low-dimensional prefix of trial vectors from that graph. M09 propagates on the full retained graph. Both rely on the graph and use analytical information about omitted mass.

@@COMPARATOR@@

@@VERDICT@@

## 5. Complexity

The exact graph construction visits each reachable orbit and enumerates its edges. For $G$ retained graph states, the basis stage takes $O(nG)$ sparse recurrence work and $O(n^2G)$ for the projected Gram matrices. It stores $O(nG)$ doubles plus the graph and, for forced occupation, the boundary vectors. At fixed cap $p$, positions, active sites and multi-indices are drawn from a depth-dependent spatial domain, so the state count has a polynomial upper bound in depth for fixed $p$. The uncapped graph grows far faster in the measured range. Increasing $W$ increases the spectral scale $a$ and the omitted-chaos bound, while the graph itself is shared across positive $W$. Increasing $R$ only changes the terminal projector and which Krylov coordinates probe the escape region. A new measurement needs its own pair of solves.

Without boundary sources, occupation has $O(Pdn)$ variables and cone rows for $P$ panels and Bernstein degree $d$. The forced occupation model adds variables of the same order and dense boundary-coefficient blocks. Stepping uses $O(Pn)$ variables and rows and Padé row bandwidth $O(m)$, where $m$ is the maximum Padé degree. Observed timings include assembly, both solves and dual checks in the last column. Sparse factorization and numerical conditioning determine the actual solve time.

@@TIMING@@

@@GRAPHCAP@@

The table tests absolute width $10^{-3}$ at weak disorder. @@EXTRAP_T2@@ At later times the widths are too close to saturation for a fit. The scenario there holds the ratio of uncapped Krylov level to time fixed at the first tested stepping level that reaches the target for both radii at $t=1$. Each projection uses the last measured graph-size ratio and constant construction time per state. Use the trial sizes only to estimate costs of those scenarios.

@@PLANNING@@

## 6. Trustable regime

All reported intervals are deterministic for the listed uniform-disorder cells. The table gives the tested times at which the narrowest single result has absolute interval width at most $10^{-3}$. Tiny escape probabilities in the larger box can have much larger relative error. Times outside the listed points and $t=\infty$ have no inferred width guarantee.

@@TRUST@@

@@LATE@@

## 7. Strengths / weaknesses / failure modes

- Exact infinite-volume constraints and a checked two-sided numerical certificate. The output includes intervals when the numerical optimizer stops early, with any dual stationarity defect paid for explicitly.
- Static disorder and its Legendre recurrence enter exactly. Time and spatial measurements share the graph and basis at fixed disorder.
- The complete augmented graph grows rapidly. In the capped model, the size advantage trades against the uncertain forcing by omitted configurations. Higher disorder enlarges that uncertainty and the Padé defect. A finer time discretization can reduce temporal relaxation error at fixed basis size but leaves the missing boundary dynamics unconstrained.
- Norm positivity and retained equations provide no useful late-time localization ceiling in the strong-disorder cells. A wide interval with finite primal objectives near the range endpoints reflects lack of constraints on the dynamics. It cannot be used to estimate a long-time escape probability.

## 8. Generalisation

The projection argument extends to positive effects $0\le Q\le I$ by factoring $Q^{1/2}$ and $(I-Q)^{1/2}$. Other localized initial states change the reachable seed and may remove orbit symmetries. Bounded disorder laws with a known polynomial recurrence and other bounded-degree lattices can use the same construction. For interacting systems an analogous augmented evolution exists in finite volume, but the cyclic support and graph grow rapidly and the generator norm is typically extensive. An infinite-volume many-body implementation would need a local-observable hierarchy and locality bounds tailored to that generator.

## 9. Open ideas

- Speculation. Add PSD constraints coupling several Bernstein moments with matrix polynomial weights. That could distinguish time-resolution loss from missing-coordinate loss at the same graph size.
- Speculation. Separate omitted degrees and outer graph layers into independent contraction variables. Their distinct norm envelopes and spatial support could sharpen the conic objective for boxes whose boundary is close to the front.
- Speculation. Spectral projector or resolvent constraints with exact static disorder averaging could carry localization information that the present finite-time norm constraints lose.
