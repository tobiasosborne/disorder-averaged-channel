# EXP3 · Schmidt spectra across lattice cuts at σ/J = 2.309

## Summary

1. **NUMERICS · Straight-cut spectrum.** At $\sigma/J=2.309$, $E=0$, $x=(1,0)$ and $W=41$, the sampled entropies at resolvent heights $\eta/J=1,0.3,0.1,0.03,0.01$ are $0.088,0.667,2.065,4.337,6.244$ bits on a product grid of 1,024 fields per half. The corresponding absolute $10^{-2}/10^{-3}$ ranks are $2/13,\ 38/422,\ 438/833,\ 716/941,\ 821/974$. With 2,048 fields per half, the $\eta/J=0.01$ entropy reaches $6.696$ bits and the relative $10^{-3}$ rank rises from 985 to 1,970. The anchored entropy is approximately flat in seam length once the patch is large enough at fixed width and sample count.
2. **NUMERICS · Exterior and locality.** At $W=41$ the routed $B_{10}^{c}$ state has sampled entropy $3.149$–$7.626$ bits and relative $10^{-3}$ ranks 511–512 on 256 fields per half. Resampling field rows beyond distance 16 along the cut gives 0.035% relative RMS loss for the nearest amplitude at $\eta/J=0.1$, compared to 19.2% for the exterior. At $\eta/J=0.01$ those losses rise to 5.1% and 53.5%. Corner and depth tests support saturation for the local probe. The exterior has much longer sensitivity along the seam.
3. **NUMERICS · Bond and time.** The exterior Schmidt ranks fit in the seam rank capacity of uniform $D=2$. A tagged surface-column MPS probe has injection-cut relative $10^{-3}$ ranks 36, 394, 504, 511 and 512 in descending height order. The latter values are near the finite-sample cap, and the full boundary transfer's $\chi$ is unresolved. At $W=41$ the nearest time-domain entropy rises from $3.505$ bits at $Jt=4$ to $6.087$ at $Jt=64$ on 128 fields per half.
4. **NUMERICS · Local bases.** On $B_8$, with relative $10^{-3}$ loss, the launch site at $Jt=64$ requires 20,778 fixed Hermite levels, 16,658 displaced levels, 624 in the best tested squeezed frame, 1,024 periodic sinc nodes and 120 empirical eigenmodes. At $E=0,\eta/J=0.01$ the analogous sampled counts are greater than 4,096 for either unsqueezed frame, 852 squeezed, 2,048 sinc and 39 empirical eigenmodes. The best local eigenbasis depends on the state, time, and site.
5. **NUMERICS · Abel proof of concept on $B_{12}$.** The deterministic product-dictionary seam contraction and independently sampled full diagonalization differ by at most $0.00112$ in escape probability for the five tested clock rates $\lambda/J=1,0.3,0.1,0.03,0.01$. The means round to the same two significant digits at $\lambda/J=0.1$. The relative discrepancy at the two broadest rates is about 6.3% and 5.0%. Same-dictionary diagonalization agrees with the energy-grid contractions at the two narrowest rates to $1.2\times 10^{-5}$.

The claims about spectra, numerical ranks, dimensions, and agreement below are **NUMERICS**, sampled or floating point. The algebraic identities have derivations below. A referee of a different model should check the Schur ordering, normalization, particle-register split, and site projection formulas. The finite-patch results supply evidence for choosing a contraction and leave the infinite-volume benchmark and a row-transfer MPS error bound open.

## Notation

The Hamiltonian, launch site $o=(0,0)$, exterior of $B_{10}$, and convention $G(z)=(H-z)^{-1}$ follow the dictionary. All calculations set $J=1$. Squares and rectangles have open edges and independent standard Gaussian site variables. At width $\eta>0$ the resolvent has $z=E+i\eta$.

| Local notation | Meaning |
| --- | --- |
| $\lambda$ | Rate in $A_{10}(\lambda)=\lambda\int_0^\infty e^{-\lambda t}P_{10}(t)\,dt$, as in BRIEF43's definition of the Abel average. The corresponding physical resolvent height is $\eta=\lambda/2$, consistent with [q-abel](../../nodes/q-abel.tex). |
| $W$ | Number of hopping links cut, equal to $2L+1$ for the straight seam of $B_L$. $L$ denotes the radius. |
| $n$ | Number of fields **per half** in a complete product grid. The $n^2$ entries share those fields. |
| $s_k,p_k$ | Schmidt singular values and probabilities $p_k=s_k^2/\sum_l s_l^2$. The entropy $S=-\sum_k p_k\log_2 p_k$ uses bits. |
| $r_\epsilon,r_\epsilon^{\rm rel}$ | Smallest ranks with $(\sum_{k>r}s_k^2)^{1/2}\le\epsilon$ and $\le\epsilon(\sum_k s_k^2)^{1/2}$, respectively. A scalar amplitude can have $r_\epsilon=0$ at the stated absolute tolerance. |
| $m$ | Number of independently sampled environments with one site removed in the site-basis study. |
| $d_{\rm site}$ | Number of retained local basis vectors, including the first oscillator level. The single-landing Hermite projection table uses polynomial degree. |

The motivating identity for the dilation is the common product-Gaussian field representation in [d-memory](../../nodes/d-memory.tex), part (a). The fixed-width strip transfer in [q-abel](../../nodes/q-abel.tex) acts on a boundary matrix and supplies a distinct target for a row-by-row approximation. Its leading eigenvector and the sampled resolvent amplitude are different objects. The benchmark enclosure at early times in [ft-enclosure](../../nodes/ft-enclosure.tex) and the threshold of [z-threshold](../../nodes/z-threshold.tex) describe the analytic gap motivating the tests.

## Derivations

**⟨1⟩1. Seam elimination.** Let $P_L,P_R$ map a full half-patch vector to its ordered crossing endpoints, one entry per crossing edge. An endpoint can repeat when two links at a corner meet. The hopping across the cut is $-J P_R^T P_L$ and its transpose. On each half use $g_L=P_L G_L P_L^T$, $g_R=P_R G_R P_R^T$, and set $b_L=P_L G_L e_o$. For the joined source solution $u=G e_o$, let $X=P_L u_L$. The right block equation gives $u_R=J G_R P_R^T X$. Inserting this into the left block equation gives $X=b_L+J^2g_Lg_R X$. Thus for a right landing $x$, with $a_R=P_R G_R e_x$,

$$
G_{xo}=J a_R^T(1-J^2g_Lg_R)^{-1}b_L,\qquad
u_L=G_Le_o+J^2G_LP_L^Tg_R X.
$$

The transpose follows from complex symmetry. A homogeneous seam solution generates a vector in the null space of the full $H-z$, which is zero for $\eta>0$, and its left trace is the seam solution itself. Thus the seam matrix is invertible. In the chosen seams $P_L$ has distinct endpoints. For any nonzero $b$, $\operatorname{Im}\langle b,g_L b\rangle=\eta\|G_LP_L^T b\|^2>0$. The implementation solves $(g_L^{-1}-J^2g_R)X=g_L^{-1}b_L$, using one LU solve per field pair. All half-data are computed once per half-field and energy.

**⟨1⟩2. Product grids and the exterior.** The product measure of the two empirical measures has orthonormal point bases $\sqrt n\,\mathbf 1_i$ on each side. The coefficient matrix of a scalar kernel in those bases is exactly $M/n$. The sample eigenvalues stored are its squared singular values. For the exterior vector, place the particle register where the particle lands, with a vacuum label on the opposite side. The left-particle/right-vacuum block and the left-vacuum/right-particle block occupy disjoint row and column spaces. Their singular spectra concatenate. For the right-particle block one Gram matrix is $n^{-2}\sum_j F_jF_j^\ast$, where $F_j(i,x)=G_{xo}(v_L^i,v_R^j)$ over all right exterior $x$. For the left-particle block sum the corresponding Gram matrices over $i$ using right-field indices for the Gram rows and columns. This computes the spectrum of the whole exterior vector without assembling the full flattening. Attaching the entire particle register to a chosen side defines a different tensor bipartition. The same routed convention is used for the time exterior and for the tagged surface response along the seam.

**⟨1⟩3. Time propagation.** With $a=4J+\max_y|\sigma v_y|$, the sparse operator $K=H/a$ has norm at most one by the absolute row sum. Diagonalizing $K$ and using the Fourier coefficients of $e^{-iat\cos\theta}$ yields

$$
e^{-itH}e_o=J_0(at)e_o+2\sum_{k\ge1}(-i)^kJ_k(at)T_k(K)e_o .
$$

The code rounds $a$ up, uses the recurrence $T_{k+1}=2KT_k-T_{k-1}$, and goes to degree $\lceil b+60+16 b^{1/3}\rceil$, where $b$ is the largest $at$ in the batch. It zeroes Bessel coefficients below $10^{-18}$ in magnitude. The stated degree and cutoff are floating-point choices checked against direct diagonalization on the patches in § Checks. The time grids include $Jt=4,8,16,32,64$.

**⟨1⟩4. Along-seam diagnostics.** A paired resampling experiment keeps the field in $|y|\le b$, replaces all remaining rows by an independent Gaussian field, and recomputes the amplitudes. Conditional on the kept rows, $F,F'$ are independent with the same conditional mean. Expanding $\|F-F'\|^2/2$ and taking the conditional expectation gives $\mathbb E\|F-\mathbb E(F\mid |y|\le b)\|^2$. This estimates the error of projecting onto functions of the band. The geometric comparison uses a right partition $\{x\ge1,\ y\ge -b\}$ and holds the physical source and landing fixed. Finally, to probe a surface along the original seam, use the open half-rectangle $[-D,0]\times[-20,20]$ in physical coordinates, inject at $(0,0)$, keep the complete column of responses on the edge $x=0$, and split the Gaussian variables and routed response at $y=c$. This auxiliary state's ranks test the cost of one *tagged* surface column. The full boundary law propagates every input tag and has a different transfer.

**⟨1⟩5. One-site field state.** With $\psi(v,w)$ the full particle vector, $v$ the site of interest and $w$ the remaining fields, its one-site density kernel in $L^2(\mu)$ is

$$
 \rho_1(v,v')=\mathbb E_w\sum_x \psi_x(v,w)\overline{\psi_x(v',w)} .
$$

For time propagation its trace is one. For the resolvent slice it is $\mathbb E\|G(E+i\eta)e_o\|^2$. The local dimension for an orthonormal basis is the first $d_{\rm site}$ whose discarded trace is at most $10^{-6}$ of the total trace. For the empirical $\rho_1$ the minimum over subspaces of dimension $d_{\rm site}$ is obtained from its leading eigenvectors. Indeed the diagonal of any rank-$d$ projector in the eigenbasis has entries in $[0,1]$ that sum to $d$, so its retained trace is bounded by the $d$ largest eigenvalues. The numerical reduced state uses the complete particle vector, with no postselection on the exterior.

**⟨1⟩6. Basis (a) and fixed number states.** In the interaction picture of the diagonal potential each hopping word contains diagonal phases between jumps. The resulting factor in $v$ is $e^{-i\sigma\tau v}$, with $\tau$ the sum of residence intervals at the site, in $[0,t]$. The time-ordered simplex has volume $t^k/k!$, and the sum of norms is bounded by $\sum_k(4Jt)^k/k!$. Thus it represents a superposition with frequency support in $[-\sigma t,0]$ before the known multiplication by $\sqrt{\rho_{\rm G}(v)}$ to pass from $L^2(\mu)$ to Lebesgue measure. For each phase, the Gaussian generating function gives $\mathbb E[\mathrm{He}_k(v)e^{-i\sigma\tau v}]/\sqrt{k!}=e^{-(\sigma\tau)^2/2}(-i\sigma\tau)^k/\sqrt{k!}$. The squared coefficients are Poisson weights. The corresponding overlap of two phases is $e^{-\sigma^2(\tau-\tau')^2/2}$. For the conserved-variable test the code samples $\sqrt{\rho_{\rm G}}\psi$ on the periodic interval $[-8,8)$, uses the actual cardinal Fourier interpolant from a nested power-of-two grid, and counts the first tested grid that reaches relative error $10^{-3}$. The error calculation includes aliasing in retained modes and omitted Fourier power in the reference. For time, the missing Gaussian tail of the whole vector on $|v|>8$ is exactly $\mathbb P(|v|>8)$ in squared norm. The powers of two give an upper endpoint for the dimension on this grid family.

**⟨1⟩7. Bases (b), (c), and resolvent test (d).** On the same grid the code computes the reduced-state spectrum and projects onto normalized oscillator functions. Let $p=-i\partial_v$ after multiplication by $\sqrt{\rho_{\rm G}}$. The displaced frame uses the phase $e^{i\langle p\rangle v}$. A squeezed frame changes the Gaussian width from 1 to $s$. The measured moments give $s_0=(\langle v^2\rangle/(4\,\operatorname{Var}p))^{1/4}$ before finite-grid clipping, from minimizing $s^2\operatorname{Var}p+\langle v^2\rangle/(4s^2)$. The run tests $0.7s_0,s_0,1.4s_0$ and keeps all three curves. These are state-dependent test frames. The optimal local basis is computed from $\rho_1$ itself.

For a fixed environment of the other sites, take a background value $v_*$, $G_*=G(v_*)$, and $g=(G_*)_{yy}$. Resolvent subtraction in the rank-one perturbation $\sigma(v-v_*)|y\rangle\langle y|$ gives

$$
  \psi(v)=A+B/(v-\zeta),\quad
  \zeta=v_*-1/(\sigma g),\quad
  A=G_*e_o-C,\quad B=C/(\sigma g),\quad
  C=G_*e_y\,(G_*)_{yo}/g .
$$

The resolvent norm identity gives $\operatorname{Im}g=\eta\|G_*e_y\|^2\ge\eta|g|^2$, hence $\operatorname{Im}\zeta=\operatorname{Im}(-1/g)/\sigma\ge\eta/\sigma$. The nonconstant scalar factor has the Laplace representation $i\int_0^\infty e^{i(\zeta-v)k}\,dk$, with exponentially suppressed high frequencies and inverse decay length at most $\sigma/\eta$ in frequency units. Cutting the unweighted Laplace integral at frequency $K$ costs at most $\|B\|e^{-K\operatorname{Im}\zeta}/\operatorname{Im}\zeta$ in Gaussian $L^2$, by the triangle inequality and the unit modulus of $e^{-ivk}$. At the smallest widths a $10^{-3}$ tolerance can require a multiple of the decay scale. At fixed energy the calculation builds the reduced state from two particle directions per sampled environment by QR, checks its numerical trace against $C_0=\mathbb E(v-\zeta)^{-1}=i\sqrt{\pi/2}\operatorname{wofz}(\zeta/\sqrt 2)$ and $\mathbb E|v-\zeta|^{-2}=\operatorname{Im} C_0/\operatorname{Im}\zeta$, and applies the same five families of projections. For a single landing the direct Gaussian-Hermite coefficient for degree $k$ is also computed by integrating $i(-i)^k k!^{-1/2}\int_0^\infty u^k e^{-u^2/2+i\zeta u}\,du$. That is a separate scalar check on $B_{20}$.

**⟨1⟩8. Abel contraction.** The Laplace transform $G(E+i\eta)=i\int_0^\infty e^{-\eta t+iEt}e^{-itH}dt$ and Parseval give $A_{10}(2\eta)=(\eta/\pi)\int_{\mathbb R}\mathbb E\|\mathbf1_{B_{10}^{c}}G(E+i\eta)e_o\|^2\,dE$. On $B_{12}$ the deterministic contraction uses the seam formula and the Gram block traces in step ⟨1⟩2. Gaussian quadrature dictionaries are fixed scrambled Sobol nodes transformed by the Gaussian inverse CDF and paired with their sign negatives. The two dictionaries are multiplied as a complete grid. For the nearest-neighbor bipartite graph, changing all potential signs takes $H$ to $-H$ up to conjugation by the sublattice sign, so squared resolvent amplitudes exchange $E$ with $-E$. The paired dictionaries have that symmetry exactly. Integrate over $0\le E\le15J$ and double, using a trapezoid step at most $1.5\eta$ in the base calculation. At each energy take either the full squared norm or the sum over the largest $r$ squared singular values of the routed exterior. On the fixed grid the difference after an orthogonal truncation is exactly the integrated discarded squared norm.

For an independent comparison use full diagonalization with 1,024 Gaussian fields on $B_{12}$. Write $b_k(x)=u_k(o)u_k(x)$. Integrating the signed products of eigenphases against the exponential clock gives the sample observable $\sum_{x\notin B_{10},k,l} b_k(x)b_l(x)/(1+[(E_k-E_l)/\lambda]^2)$, as in the dictionary's Abel window. This formula integrates time without an energy mesh.

## Sampled results

<!-- MEASURED_TABLES_BEGIN -->
### Straight seams and convergence with sample count

The sampled landing is $(1,0)$ and $E=0$. Each cell is entropy in bits followed by the two **absolute** ranks $r_{.01}/r_{.001}$. All entries use $n=512$ per half, using the first half-grid at $W=41$ so the width comparison uses matched disorder.

| $W$ | 1 | 0.3 | 0.1 | 0.03 | 0.01 |
| --- | --- | --- | --- | --- | --- |
| 9 | 0.089 · 2/13 | 0.672 · 37/263 | 2.207 · 261/435 | 4.822 · 389/482 | 6.570 · 436/495 |
| 13 | 0.089 · 2/13 | 0.660 · 33/255 | 2.025 · 244/429 | 4.268 · 374/476 | 6.118 · 426/492 |
| 17 | 0.089 · 2/13 | 0.660 · 33/252 | 1.998 · 239/426 | 4.102 · 367/475 | 5.911 · 419/491 |
| 21 | 0.089 · 2/13 | 0.660 · 33/252 | 1.995 · 237/425 | 4.055 · 364/473 | 5.785 · 415/488 |
| 25 | 0.089 · 2/13 | 0.660 · 33/252 | 1.995 · 237/425 | 4.044 · 363/473 | 5.729 · 413/488 |
| 33 | 0.089 · 2/13 | 0.660 · 33/252 | 1.995 · 237/425 | 4.030 · 362/473 | 5.669 · 411/487 |
| 41 | 0.089 · 2/13 | 0.660 · 33/252 | 1.995 · 237/425 | 4.029 · 362/472 | 5.648 · 411/487 |

The sampled least-squares slopes in bits per site are -9.46e-07, -0.000232, -0.0042, -0.0178, -0.0243 in descending width order, and 1.41e-10, 7.35e-07, 2.4e-06, -0.00127, -0.0067 over $W=21$–41. The slight decrease at small width begins on the smallest patches. The data support saturation of the anchored scalar entropy at these sizes and give no evidence for a positive extensive coefficient.

The largest square with $n=1{,}024$ has the following sampled entropy, leading spectral weight and ranks. The split range uses two independent $n=512$ half-grids.

| $\eta/J$ | $S$ | Split range of $S$ | $p_1$ | Absolute ranks | Relative ranks | $S$ at $(11,0)$ | Absolute ranks at $(11,0)$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0.088 | 0.088–0.089 | 0.991 | 2/13 | 10/57 | 0.717 | 0/0 |
| 0.3 | 0.667 | 0.660–0.666 | 0.916 | 38/422 | 224/706 | 1.812 | 0/2 |
| 0.1 | 2.065 | 1.995–2.021 | 0.734 | 438/833 | 656/921 | 3.452 | 2/290 |
| 0.03 | 4.337 | 4.029–4.094 | 0.479 | 716/941 | 811/971 | 5.225 | 224/711 |
| 0.01 | 6.244 | 5.648–5.709 | 0.282 | 821/974 | 859/985 | 6.328 | 480/845 |

At fixed $\eta$ the sampled entropy and strict numerical rank can behave quite differently when the sample grid doubles. Values below are $S$ and the relative $10^{-3}$ rank. The rise of the inferred rank with $n$ gives an empirical resolution limit for the Schmidt tail.

| $\eta/J$ | 9 · 512 | 9 · 2,048 | 41 · 512 | 41 · 1,024 | 41 · 2,048 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.089 · 55 | 0.086 · 60 | 0.089 · 53 | 0.088 · 57 | — |
| 0.3 | 0.672 · 389 | 0.674 · 1270 | 0.660 · 382 | 0.667 · 706 | — |
| 0.1 | 2.207 · 472 | 2.295 · 1840 | 1.995 · 467 | 2.065 · 921 | 2.077 · 1818 |
| 0.03 | 4.822 · 492 | 5.451 · 1957 | 4.029 · 487 | 4.337 · 971 | — |
| 0.01 | 6.570 · 496 | 7.971 · 1982 | 5.648 · 493 | 6.244 · 985 | 6.696 · 1970 |

![Sampled entropy by seam length, sample-size sensitivity of the rank, and entropy in time.](exp3/spectra.png)

### Exterior, energy, and time

The sampled exterior on $W=41$ uses $n=256$ per half and includes 1,240 particle landing sites. At relative tolerances both sectors can reach the empirical maximum of $2n=512$. A tiny exterior norm can make an absolute tolerance permissive. $S$ in the split column is from two $n=128$ half-grids.

| $\eta/J$ | $\lVert G_{\mathrm{ext}}\rVert_2$ | $S$ | Split $S$ | Absolute ranks | Relative ranks |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.0002467 | 3.149 | 3.037–3.133 | 0/0 | 468/511 |
| 0.3 | 0.01915 | 4.335 | 3.946–4.290 | 9/425 | 504/512 |
| 0.1 | 0.176 | 5.647 | 5.082–5.394 | 462/510 | 508/512 |
| 0.03 | 0.8539 | 6.924 | 6.208–6.364 | 509/512 | 509/512 |
| 0.01 | 2.433 | 7.626 | 6.794–6.861 | 512/512 | 510/512 |

Sampled contrast at $E=0$, $\eta/J=0.1$, $n=256$, nearest landing. Each cell gives $S$ and absolute ranks.

| $\sigma/J$ | $W=9$ | $W=25$ | $W=41$ |
| --- | --- | --- | --- |
| 2.309 | 2.131 · 142/223 | 1.937 · 133/219 | 1.936 · 132/219 |
| 6 | 2.585 · 59/126 | 2.586 · 59/125 | 2.586 · 59/125 |
| 12 | 2.553 · 23/53 | 2.553 · 23/53 | 2.553 · 23/53 |

On these normalized slices the contrast disorders have larger entropy than the benchmark at height 0.1, despite substantially smaller absolute ranks.

Additional landing-position sensitivity on the same $W=41$, $n=1{,}024$ product grid. Cells give $S$ and absolute ranks.

| $\eta/J$ | $(1,4)$ | $(4,0)$ | $(11,5)$ | $(11,10)$ |
| --- | --- | --- | --- | --- |
| 1 | 1.229 · 0/6 | 0.696 · 0/3 | 0.658 · 0/0 | 0.661 · 0/0 |
| 0.3 | 2.831 · 18/366 | 1.720 · 7/207 | 1.862 · 0/1 | 2.145 · 0/0 |
| 0.1 | 4.697 · 349/800 | 3.260 · 227/722 | 3.400 · 1/254 | 3.966 · 0/146 |
| 0.03 | 6.546 · 656/926 | 5.182 · 578/892 | 5.149 · 201/687 | 5.688 · 122/613 |
| 0.01 | 7.591 · 779/964 | 6.552 · 725/944 | 6.319 · 464/832 | 6.589 · 391/792 |

Sampled energy scan on $W=25$ at $\eta/J=0.1$ with $n=256$, again showing $S$ and absolute ranks. The opposite energy signs are a sampling check since the ensemble is symmetric under global potential sign and the sublattice gauge. Files record further landing positions and exterior cuts at columns 5 and 10.

| $E/J$ | $x=(1,0)$ | $x=(11,0)$ |
| --- | --- | --- |
| -2 | 1.876 · 114/206 | 2.770 · 1/79 |
| 0 | 1.937 · 133/219 | 3.221 · 3/102 |
| 2 | 1.897 · 118/209 | 2.324 · 2/76 |
| 4 | 1.678 · 68/150 | 1.753 · 0/16 |
| 6 | 1.646 · 20/46 | 0.445 · 0/0 |
| 8 | 0.165 · 1/3 | 0.094 · 0/0 |

Sampled time spectra give $S$ and two absolute ranks, with the independent half-grid entropy range in brackets. The time grid is smaller than the resolvent grid. Late-time relative ranks reach the grid ceiling in many cells. The full query table includes $x=(11,0)$, off-axis landings, two exterior volumes, and the contrast disorders at $W=25$.

| $Jt$ | $W=9, n=128$ | $W=25, n=128$ | $W=41, n=128$ | Exterior $W=41, n=48$ |
| --- | --- | --- | --- | --- |
| 4 | 3.498 · 50/100 [3.25–3.37] | 3.505 · 49/100 [3.25–3.38] | 3.505 · 49/100 [3.25–3.38] | 2.828 · 0/28 [2.64–2.75] |
| 8 | 4.860 · 93/120 [4.29–4.43] | 4.877 · 91/120 [4.30–4.45] | 4.877 · 91/120 [4.30–4.45] | 4.118 · 77/96 [3.68–3.72] |
| 16 | 5.754 · 104/123 [4.93–4.95] | 5.685 · 101/123 [4.86–4.92] | 5.685 · 101/123 [4.86–4.92] | 5.219 · 94/96 [4.54–4.61] |
| 32 | 6.116 · 106/123 [5.17–5.19] | 5.984 · 102/123 [5.05–5.09] | 5.984 · 102/123 [5.05–5.09] | 5.878 · 96/96 [5.03–5.10] |
| 64 | 6.206 · 108/124 [5.21–5.25] | 6.095 · 103/123 [5.12–5.12] | 6.087 · 103/123 [5.12–5.12] | 6.220 · 96/96 [5.30–5.34] |

### Along the seam and beyond a fixed seam

The sampled conditional-projection error is relative RMS. Each row shows the orthogonal projection onto fields in the stated horizontal band, estimated by 512 independently paired backgrounds. Parentheses give one linearized SE in the same units. The exterior ratio includes the sensitivity of the entire landing register, including landings well outside the retained band.

| $\eta/J$ | Band half-width | Nearest | $(11,0)$ | Exterior |
| --- | --- | --- | --- | --- |
| 1 | 4 | 0.000658 (2.2e-05) | 0.159 (0.011) | 0.813 (0.0077) |
| 1 | 8 | 1.81e-06 (1.3e-07) | 0.00142 (0.0001) | 0.652 (0.0083) |
| 1 | 12 | 3.6e-09 (2e-10) | 4.98e-06 (4e-07) | 0.123 (0.0018) |
| 1 | 16 | 1.08e-11 (7.9e-13) | 1.45e-08 (1.1e-09) | 0.00618 (0.00012) |
| 0.3 | 4 | 0.0231 (0.0014) | 0.331 (0.028) | 0.881 (0.013) |
| 0.3 | 8 | 0.00108 (0.00014) | 0.0246 (0.0021) | 0.708 (0.012) |
| 0.3 | 12 | 3.18e-05 (1.9e-06) | 0.00129 (0.00016) | 0.313 (0.006) |
| 0.3 | 16 | 1.46e-06 (1.3e-07) | 5.74e-05 (6.6e-06) | 0.0627 (0.0018) |
| 0.1 | 4 | 0.126 (0.0098) | 0.592 (0.046) | 0.931 (0.015) |
| 0.1 | 8 | 0.018 (0.0015) | 0.119 (0.011) | 0.762 (0.013) |
| 0.1 | 12 | 0.00244 (0.0002) | 0.0203 (0.0021) | 0.49 (0.0093) |
| 0.1 | 16 | 0.000352 (5.2e-05) | 0.00336 (0.00034) | 0.192 (0.005) |
| 0.03 | 4 | 0.361 (0.031) | 0.884 (0.058) | 0.979 (0.017) |
| 0.03 | 8 | 0.12 (0.014) | 0.314 (0.025) | 0.83 (0.018) |
| 0.03 | 12 | 0.0405 (0.0092) | 0.111 (0.0078) | 0.643 (0.014) |
| 0.03 | 16 | 0.00979 (0.0015) | 0.038 (0.004) | 0.383 (0.0099) |
| 0.01 | 4 | 0.641 (0.061) | 0.998 (0.072) | 1.01 (0.028) |
| 0.01 | 8 | 0.334 (0.028) | 0.616 (0.078) | 0.891 (0.027) |
| 0.01 | 12 | 0.155 (0.026) | 0.29 (0.023) | 0.75 (0.017) |
| 0.01 | 16 | 0.051 (0.005) | 0.142 (0.017) | 0.535 (0.015) |

At height $0.1$ the nearest amplitude is localized on the scale of these bands, while the exterior still has a sampled relative RMS loss of 19% upon resampling beyond 16 rows. At height $0.01$ the losses are about 5% and 54% respectively at the same band width. This tests locality of the target function along the seam. The distant exterior tags themselves can carry a dependence on distant rows.

Sampled geometry controls at $n=256$, $E=0$, for the nearest landing. The rectangle has fixed $W=41$ with equal nominal left and right depths apart from the launch column. The L-shaped cut is on $B_{16}$ with the same physical pair $(0,0),(1,0)$, and the corner moves away from that pair. Each cell gives $S$ and absolute ranks.

| Geometry | $\eta/J=0.1$ | $\eta/J=0.01$ |
| --- | --- | --- |
| Depth 5 | 1.974 · 133/219 | 5.337 · 213/247 |
| Depth 9 | 1.934 · 133/219 | 5.148 · 210/245 |
| Depth 13 | 1.936 · 132/219 | 5.110 · 208/245 |
| Depth 17 | 1.936 · 132/219 | 5.083 · 208/245 |
| Depth 20 | 1.936 · 132/219 | 5.085 · 208/245 |
| Depth 28 | 1.936 · 132/219 | 5.085 · 208/245 |
| Depth 40 | 1.936 · 132/219 | 5.085 · 208/245 |
| Corner at 0 | 1.924 · 130/219 | 5.023 · 208/245 |
| Corner at -2 | 2.002 · 137/222 | 5.176 · 210/245 |
| Corner at -4 | 1.943 · 135/221 | 5.139 · 209/245 |
| Corner at -8 | 1.936 · 133/219 | 5.114 · 209/245 |
| Corner at -16 | 1.936 · 132/219 | 5.100 · 208/245 |

### Bond dimensions from the measured cuts

A PEPS with equal dimension $D$ on $W$ crossed links has cut rank at most $D^W$, since fixing all crossed indices separates both halves. The table gives the real capacity root and its integer ceiling from the sampled exterior relative $10^{-3}$ rank. The ceiling is a seam rank capacity estimate and imposes no bound on resources inside the halves. For an MPS of the *tagged* surface response, a cut crosses only one virtual bond, so the measured relative ranks are local estimates of the necessary $\chi$ at that cut. Entries give $S$ and relative ranks. The sample cap is 512 at $c=0$ and 256 elsewhere.

| $\eta/J$ | Exterior rank root → $D$ | $\chi$, $c=0$ | $\chi$, $c=4$ | $\chi$, $c=8$ | $\chi$, $c=12$ |
| --- | --- | --- | --- | --- | --- |
| 1 | 1.164 → 2 | 0.653 · 9/36 | 0.004 · 2/9 | 0.000 · 1/1 | 0.000 · 1/1 |
| 0.3 | 1.164 → 2 | 1.328 · 119/394 | 0.093 · 28/156 | 0.003 · 2/52 | 0.000 · 1/5 |
| 0.1 | 1.164 → 2 | 2.546 · 380/504 | 0.451 · 143/242 | 0.045 · 57/208 | 0.006 · 7/129 |
| 0.03 | 1.164 → 2 | 4.367 · 474/511 | 1.294 · 212/251 | 0.298 · 162/240 | 0.068 · 89/222 |
| 0.01 | 1.164 → 2 | 5.783 · 492/512 | 2.510 · 229/254 | 0.920 · 202/248 | 0.267 · 156/237 |

The tagged proxy resolves small dimensions at broad height near its injection and much larger dimensions at small height. At the injection cut the relative $10^{-3}$ ranks on the independent 128-field half-grids are 34/34, 219/219, 253/254, 256/256 and 256/256 in descending height order. Together with the measured exterior ranks, this leaves the required bond dimension of the full row-transfer MPS undetermined. In particular, the coarse value $D=2$ only supplies sufficient capacity for the observed rank if arbitrary Schmidt indices can be packed across the seam. The empirical rank being near 512 gives no finite-data upper estimate for the true relative $10^{-3}$ rank.

### One-site basis dimensions

Sampled relative error $10^{-3}$ on $B_8$. Fixed and displaced refer to the number basis and its phase shift. Squeeze is the smallest dimension among the three tested width choices. The optimal column gives the empirical spectral rank, with the two independent half-environment ranks in brackets. The normalized largest eigenweight $p_1$ and entropy summarize the local spectrum. All eigenweights and projection curves are archived, and the CSV also lists absolute-error dimensions. A $>$ entry indicates a basis-order or resolution cap. The oscillator dimensions are empirical crossings of the discarded trace at the fitted or fixed basis. The oscillator rank sensitivity is measured on the selected nested ensemble repeats. the independent split ranges quantify variation for the optimal and sinc dimensions, and the oscillator curves expose proximity to the cutoff.

**Time.** The complete five-point grids are in the CSV.

| Axis distance | $Jt$ or $\eta/J$ | Sinc nodes | Fixed | Displaced | Squeeze | Optimal [split] | $S$ | $p_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 4 | 64 | 128 | 82 | 37 | 14 [14, 14] | 1.977 | 0.572 |
| 0 | 16 | 256 | 1391 | 1035 | 150 | 43 [40, 38] | 2.942 | 0.432 |
| 0 | 64 | 1024 | 20778 | 16658 | 624 | 120 [113, 104] | 4.127 | 0.282 |
| 1 | 4 | 64 | 114 | 105 | 33 | 13 [13, 12] | 1.036 | 0.790 |
| 1 | 16 | 256 | 1292 | 1213 | 147 | 38 [36, 34] | 1.615 | 0.670 |
| 1 | 64 | 1024 | 19768 | 18862 | 666 | 117 [100, 98] | 2.470 | 0.485 |
| 3 | 4 | 64 | 77 | 76 | 30 | 9 [9, 9] | 0.243 | 0.968 |
| 3 | 16 | 256 | 1015 | 998 | 200 | 26 [24, 25] | 0.641 | 0.902 |
| 3 | 64 | 1024 | 15093 | 14884 | 1096 | 79 [67, 69] | 1.237 | 0.784 |
| 6 | 4 | 32 | 33 | 33 | 16 | 5 [5, 5] | 0.011 | 0.999 |
| 6 | 16 | 256 | 636 | 634 | 242 | 19 [16, 18] | 0.133 | 0.985 |
| 6 | 64 | 1024 | 8833 | 8783 | 1219 | 60 [46, 58] | 0.519 | 0.929 |
| 8 | 4 | 32 | 14 | 14 | 11 | 3 [3, 3] | 0.001 | 1.000 |
| 8 | 16 | 128 | 574 | 573 | 233 | 16 [15, 15] | 0.082 | 0.992 |
| 8 | 64 | 1024 | 13044 | 12994 | 1823 | 56 [45, 54] | 0.398 | 0.951 |

**Fixed energy $E=0$.** The complete five-point grids are in the CSV.

| Axis distance | $Jt$ or $\eta/J$ | Sinc nodes | Fixed | Displaced | Squeeze | Optimal [split] | $S$ | $p_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 64 | 87 | 72 | 23 | 4 [4, 4] | 0.066 | 0.992 |
| 0 | 0.1 | 256 | 1568 | 1423 | 97 | 12 [12, 11] | 0.774 | 0.849 |
| 0 | 0.01 | 2048 | >4096 | >4096 | 852 | 39 [31, 30] | 2.319 | 0.517 |
| 1 | 1 | 64 | 55 | 54 | 23 | 4 [4, 4] | 0.279 | 0.953 |
| 1 | 0.1 | 256 | 1077 | 1056 | 238 | 13 [11, 12] | 0.859 | 0.810 |
| 1 | 0.01 | 2048 | >4096 | >4096 | 2444 | 36 [30, 26] | 1.717 | 0.608 |
| 3 | 1 | 32 | 26 | 26 | 13 | 3 [3, 3] | 0.011 | 0.999 |
| 3 | 0.1 | 256 | 598 | 594 | 206 | 10 [9, 9] | 0.255 | 0.963 |
| 3 | 0.01 | 1024 | >4096 | >4096 | 2185 | 33 [24, 28] | 1.001 | 0.819 |
| 6 | 1 | 16 | 5 | 5 | 5 | 2 [2, 2] | 0.000 | 1.000 |
| 6 | 0.1 | 128 | 365 | 365 | 167 | 9 [8, 8] | 0.053 | 0.995 |
| 6 | 0.01 | 1024 | >4096 | >4096 | 2559 | 35 [26, 28] | 0.650 | 0.893 |
| 8 | 1 | 16 | 1 | 1 | 1 | 1 [1, 1] | 0.000 | 1.000 |
| 8 | 0.1 | 256 | 668 | 667 | 300 | 9 [9, 7] | 0.034 | 0.997 |
| 8 | 0.01 | 2048 | >4096 | >4096 | 3561 | 35 [29, 25] | 0.496 | 0.932 |

The time-basis test covers $Jt=4,8,16,32,64$. The resonant fixed-energy tests use $\eta/J=1,0.3,0.1,0.03,0.01$ and do not involve an energy average. The narrow-width optimal ranks rise on doubling the background sample from each half to the full group. A single-site reduced state may have a leading weight above 0.99 and still need many modes to resolve a tail of $10^{-6}$ mass.

Nested oscillator and grid sensitivity checks. Arrows go from 8 to 16 backgrounds in time and from 64 to 128 backgrounds at fixed energy, with the frames refitted at each sample size. These differences probe basis-fitting and sampling variability together.

| Variable | Axis distance | Value | Sinc | Fixed | Displaced | Squeeze | Optimal |
| --- | --- | --- | --- | --- | --- | --- | --- |
| t | 0 | 4 | 64→64 | 128→128 | 80→82 | 35→37 | 14→14 |
| t | 0 | 16 | 256→256 | 1394→1391 | 1026→1035 | 149→150 | 40→43 |
| t | 0 | 64 | 1024→1024 | 20779→20778 | 16525→16658 | 622→624 | 113→120 |
| t | 6 | 4 | 32→32 | 32→33 | 32→33 | 16→16 | 5→5 |
| t | 6 | 16 | 128→256 | 497→636 | 495→634 | 194→242 | 16→19 |
| t | 6 | 64 | 1024→1024 | 8449→8833 | 8404→8783 | 1326→1219 | 46→60 |
| eta | 0 | 1 | 64→64 | 87→87 | 72→72 | 22→23 | 4→4 |
| eta | 0 | 0.1 | 256→256 | 1668→1568 | 1511→1423 | 97→97 | 12→12 |
| eta | 0 | 0.01 | 2048→2048 | >4096→>4096 | >4096→>4096 | 849→852 | 31→39 |
| eta | 6 | 1 | 16→16 | 5→5 | 5→5 | 5→5 | 2→2 |
| eta | 6 | 0.1 | 128→128 | 405→365 | 405→365 | 188→167 | 8→9 |
| eta | 6 | 0.01 | 1024→1024 | >4096→>4096 | >4096→>4096 | 3223→2559 | 26→35 |

Larger-patch sampled scalar check, with 384 environments on $B_{20}$ and landing $(1,0)$. Each cell is the relative $10^{-3}$ Gaussian-Hermite degree and the relative RMS still omitted at degree 1,024. The CSV includes split ranks, positions along the seam and the distant landing $(11,0)$.

| $\eta/J$ | Site 0 | Site 1 | Site 4 | Site 8 | Site 16 |
| --- | --- | --- | --- | --- | --- |
| 1 | 84 / 0 | 80 / 0 | 4 / 0 | 0 / 0 | 0 / 0 |
| 0.3 | 510 / 0.00014 | 428 / 9.9e-05 | 54 / 2.3e-07 | 0 / 1.1e-08 | 0 / 1.5e-11 |
| 0.1 | >1024 / 0.008 | >1024 / 0.006 | 269 / 7.9e-05 | 65 / 1.4e-05 | 0 / 1.7e-07 |
| 0.03 | >1024 / 0.056 | >1024 / 0.055 | >1024 / 0.0022 | 619 / 0.00052 | 10 / 3e-05 |
| 0.01 | >1024 / 0.18 | >1024 / 0.18 | >1024 / 0.021 | >1024 / 0.0044 | 551 / 0.00064 |

### Deterministic two-half contraction versus sampled Abel average

These are open-square $B_{12}$ values. ED entries show mean and one SE. The two diagonal dictionary halves give a sensitivity check on the fixed cubature. The finer rules at rates 1 and 0.3 increase the half-dictionary size and halve the energy step together, so their differences probe both approximations. The last column is the smallest tested routed rank giving at least 99% of the full finite-dictionary contraction.

| $\lambda/J$ | Sampled ED ± SE | Nodes/half | Contraction | Half rules | Difference | ED SE units | Rank for 99% |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1.63011e-05 ± 2.8e-07 | 128 | 1.52741e-05 | 1.5068e-05–1.5523e-05 | -1.03e-06 | -3.7 | 128 |
| 0.3 | 0.00193372 ± 3.1e-05 | 128 | 0.00183753 | 0.0018147–0.0018631 | -9.62e-05 | -3.1 | 256 |
| 0.1 | 0.0162205 ± 0.00022 | 64 | 0.0156575 | 0.015645–0.015739 | -0.000563 | -2.5 | 128 |
| 0.03 | 0.0522856 ± 0.00066 | 32 | 0.0513773 | 0.046342–0.056439 | -0.000908 | -1.4 | 64 |
| 0.01 | 0.0864635 ± 0.001 | 32 | 0.0853505 | 0.07844–0.091938 | -0.00111 | -1.1 | 64 |

The largest available absolute discrepancy is 0.00111. The displayed estimates round to the same two significant digits at $\lambda/J=0.1$. Agreement to $0.01$ in probability is a weaker test. The sharp truncation condition here is relative to the finite dictionary, and the direct ED error bars quantify only the independent sampling.

A same-dictionary diagonalization control isolates energy quadrature and the finite energy cutoff from the choice of disorder nodes. Global sign symmetry allows 512 full diagonalizations to check all 1,024 pairs of the $n=32$ dictionaries.

| $\lambda/J$ | Same-dictionary ED | Contraction | Energy-grid and cutoff difference |
| --- | --- | --- | --- |
| 0.03 | 0.051366057 | 0.05137726 | +1.12e-05 |
| 0.01 | 0.08535997 | 0.08535054 | -9.43e-06 |
<!-- MEASURED_TABLES_END -->

## Checks and reproducibility

All runs use open patches, Gaussian disorder and the saved seeds. The table files are [schmidt.csv](exp3/schmidt.csv), [locality.csv](exp3/locality.csv), [site.csv](exp3/site.csv), [ancilla.csv](exp3/ancilla.csv), and [abel.csv](exp3/abel.csv). The raw files in [exp3/raw](exp3/raw) preserve every sampled squared singular spectrum, the site basis weights and traces, the resampling replicates, the contracted energy grids with the Gaussian dictionaries, and the 1,024 samplewise direct Abel vectors. Names and JSON metadata give geometry, energy, widths, sample size and seed. Reported splitting spreads use the two independent diagonal half-grids or two independent half-environment ensembles. The split spread reflects sampling variability at the smaller sample size. Comparisons including the full grid test sample-size bias. A first-order SE for the scalar squared norm uses the variance of the row and column means divided by $n$ and added. It accounts for shared fields at first order. For paired resampling, the table uses the sample variance of the linearized paired ratio. For the Abel ED curve use the per-field standard error. Deterministic rule differences are reported separately from ED sampling SE.

The fixed-field numerical checks in [raw/check.txt](exp3/raw/check.txt) include 48 Schur comparisons across straight and corner configurations and $\eta=1,0.1,0.01$. The largest norm discrepancy of the cut reconstructions against direct sparse inverse columns was $2.47\times10^{-14}$. Full time vectors on three patches agreed with direct ED to $1.70\times10^{-13}$ in $2$-norm across the five times. The independent single-site pole reconstruction error was $8.10\times10^{-16}$, and the coherent-state projection reproduced the Poisson weights to $1.67\times10^{-16}$. These are floating-point code checks.

Run from the root with the following commands. The wrapper uses the existing numerical environment from EXP2, accepts an override via `EXP3_PYTHON`, sets BLAS to one thread and runs at niceness 10. Run commands with no more than four cores for this experiment. Seed constants are in the named drivers and also recorded with raw outputs. No pre-existing project output is used as data.

```bash
cd theory/large_t/exp3
./run.sh build
./run.sh check.py
./run.sh measure.py width exterior
./run.sh measure.py large
./run.sh measure.py geometry
./run.sh measure.py energy contrast --n 256
./run.sh measure.py geometry --n 256 --part 2/5
./run.sh measure.py geometry --n 256 --part 4/5
./run.sh time_measure.py
./run.sh time_measure.py --vector
./run.sh boundary.py
./run.sh local.py locality
./run.sh local.py site
./run.sh ancilla.py energy
./run.sh ancilla.py time
./run.sh ancilla.py energy --points 0 6 --backgrounds 64
./run.sh ancilla.py time --points 0 6 --backgrounds 8
EXP3_THREADS=1 ./run.sh abel.py direct
EXP3_THREADS=1 ./run.sh abel.py control --workers 2
EXP3_THREADS=1 ./run.sh abel.py contract --workers 2
EXP3_THREADS=1 ./run.sh abel.py contract --rates 1 .3 --n 128 --grid .75 --workers 2
./run.sh summarize.py
./run.sh report_tables.py
```

## What failed and what is there instead

The hoped-for compression has two separate obstructions in these data. First, the nearest-amplitude entropy can be almost insensitive to $W$ while its high-accuracy rank keeps increasing with the number of fields. Entropy weights the main spectral mass and gives weak information about the $10^{-6}$ mass in the discarded tail. Second, even a rapidly decaying nearest response can coexist with a broad dependence of the complete exterior on the seam. A single tagged surface column is compressible away from its injection at broad width, while the spectral resolution needed near the injection rises sharply as $\eta$ decreases. The contraction provides a direct measurable error of truncation on each finite cubature, and the site-basis experiments expose an independent source of cost.

The empirical seam rank is always finite, even if the corresponding Gaussian kernel has infinite rank. The late-time and narrow-width exterior rank limits are controlled by the empirical grid. Fixed-energy oscillator cutoffs are also material at small height. The relevant numerical tests for a production contraction are held-out discarded mass at several dictionary sizes and trace errors after actual row transfers.

## What to do next

I assign 70% subjective odds that a location-adapted surface representation at $\eta/J\ge0.3$ will retain the tagged response with a modest $\chi$ on a larger patch. The measurable next step is to split the physical landing register into edge segments, propagate several injection tags together and use common held-out fields to estimate accumulated residuals with increasing $\chi$. This directly tests whether the local tagged structure survives in the full boundary transfer.

I assign 30% subjective odds that one row-transfer representation will reach two significant digits for $A_{10}(\lambda)$ at $\lambda/J=0.01$ without a separate resonance treatment, given the broad sampled exterior dependence and the product-grid rank caps. Analytically integrating a launch potential with the rank-one formula, using independent quadrature scrambles at fixed energy mesh, and only then refining the mesh would expose which error controls the current finite-patch comparison.
