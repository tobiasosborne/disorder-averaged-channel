# PHASE2 — Internal challenge to the fixed-energy transfer

Scope is [PHASE](../proofs/PHASE.md) and [LEAD](../proofs/LEAD.md) at `b4f3c4f`. All line numbers below refer to that revision. This is a working mathematical audit, unrefereed. It confers no status.

## Executive summary

* **Conditional.** My initial reading supports (14) with all three inputs of Theorem 12. In particular (12) alone already forces full mass. The topology of the convergence in (6) and the uniformity of (5) matter at several steps.
* **Derived here, unrefereed.** The following independent estimates and proof details specify how to read the implication and where the order of its limits is essential.
* **Open.** Full mass, the field-law inputs at putative critical energies and (12)–(13) at the benchmark cannot be inferred merely from site spectral averaging. Singularity of a measure on disorder fields must be tested at the prescribed energy.

The recorded inputs are **me-spectral**, [REVIEW58 §6 A1](../../REVIEW58.md), and **mt-channel**, ibid. A15, with the qualifications of [PENDING5](../../../../consolidation/audit/PENDING5.md). I rederive the needed strip estimate below since **mw-short**, ibid. A18, states a narrower version. I use hopping units, $W=(\sqrt{2\pi}\lambda)^{-1}$ and the sign convention $(\tau_x\theta)_y=\theta_{x+y}$. The root is $o$.

## 1. First check on the implication and the plateau

**Claim.** With (12), for every fixed $\rho>0$ there is $M_0=M_0(\rho)\ge1$ with
\[
 D_{\lfloor\rho R\rfloor}(\mathbb R)\le C_\rho\delta_R,\qquad
 C_\rho=2+2WpM_0
\]
eventually. At any fixed $R$, the full channel and filtered scalar expressions in PHASE lines 465–473 can then be averaged against the stated exteriors. No time uniformity in $R$ of a plateau limit is needed.

⟨1⟩1. By A1, $D_l$ is a positive Borel measure in energy, bounded above by the mean diagonal spectral measure $N$. Choose a fixed $M_0$ with limsup in (12) less than one. Eventually the complement costs at most $2\delta_R$ and the union of windows costs at most $2WpM_0\delta_R$. By orthogonality and Tonelli, $D_l(\mathbb R)\ge\mathbb E(1-P_{\rm pp})(o,o)$ for every $l$. Send $R\to\infty$ with this $M_0$. Positivity and stationarity kill every diagonal of $1-P_{\rm pp}$ on a single full probability set. The projection therefore vanishes.

⟨1⟩2. If $|w_x|\le1$, the series $C_w=\sum_x w_xB_x$ converges strongly along finite exhaustions, with norm and partial norms at most $m_B$. Each matrix unit gives a weighted partial permutation with unimodular phases on the nonzero bonds before weighting. Finite vectors stabilise and uniform boundedness gives the strong limit. For trace-class $T$, $\sum_x|\operatorname{Tr}(B_xT)|\le m_B\|T\|_1$ by choosing scalar phases on finite subsets. Trace duality and finite-rank approximation give $\operatorname{Tr}(C_wT)=\sum_xw_x\operatorname{Tr}(B_xT)$. The test need not be compact. Step 1 permits the **trace-norm** clause of A15 at fixed input $A$ and hence convergence against $C_w$ and convergence of its ordinary means. The compact-test clause alone would be insufficient.

⟨1⟩3. For $w_x=g(x/R)^2$ or a sharp exterior, $1-w$ has finite support at fixed $R$. Unitarity gives total filtered mass $N(I)$. For each of the finitely many interior terms, write $|(U_uP_I)(x,o)|^2$ as the gap Fourier integral of $\omega_{xo}|_I\otimes\bar\omega_{xo}|_I$. Each factor has variation at most one by spectral Cauchy–Schwarz on partitions. The $[0,L]$ average kernel has modulus at most one and tends pointwise to the indicator of equal energies. Bounded convergence for the product variation and then for disorder gives the atomic square sum, with no cross terms even for distinct arbitrarily close energies. By step 1 that sum over the full plane has expectation $N(I)$. Subtract the weighted finite interior. This proves the claimed masked atomic exterior and gives $D_{\lfloor rR\rfloor}(I)$ for the sharp cut. Take $L\to\infty$ **before** varying $R,M$. QED by steps 1–3.

## 2. Arbitrary boundary corrections and the limit at a prescribed energy

**Claim (replacement details for PHASE lines 149–190).** The bound (5) holds uniformly for each *fixed* Hermitian matrix supported on $\partial F_m\times\partial F_m$, including a matrix obtained from arbitrary exterior data in (4). It also holds for the stated tori. We need no bound on its norm and no domain for an infinite exterior inverse.

⟨1⟩1. Compare **finite** systems first. Use the plain diamond as reference and compare a corrected diamond, a larger plain diamond or the stated torus against it. Couple the variables in $F_m$. Set $h_\xi=\exp(i\sum_z\xi_z\theta_z)$, $\beta_j=b/(1+j)$ and $a=b/32$ with $b$ as in (5). For real fields the Poisson convolution is the expectation of the $(x,y)$ entry of
\[
 h_\xi\,\frac{(K-E-i\eta)^{-1}-(K-E+i\eta)^{-1}}{2\pi i}.
\]
It is important to form this difference **before** testing against the complex phase, or equivalently to keep the same phase on both resolvents. Taking the imaginary part of a tested entry would generally be false.

⟨2⟩1. Shift coordinates of $F_m$ in the first term by $-i\beta_{|v|_1}$ and in the second by the opposite amount. At every intermediate point of the deformation the imaginary part of the denominator has the correct sign and modulus at least $\eta$ as a quadratic form. The inverse norm is at most $1/\eta$ and entries are holomorphic locally. Gaussian tails kill rectangular sides, one coordinate at a time, by this bound and the finite strip bound on $h_\xi$. For either term the absolute change in the Gaussian and test weights is bounded by
\[
 e^{b\|\xi\|_1}\exp\left[\frac{b^2}{2\lambda^2}
 (1+4\sum_{j=1}^m j/(j+1)^2)\right]
 \le 2e^{b\|\xi\|_1}(1+m)^{2b^2/\lambda^2}.
\]
Indeed $b/\lambda^2\le1/4096$, $b\le1$, and $j/(1+j)^2\le\log(1+1/j)$. No exterior site has moved.

⟨1⟩2. Write the shifted denominator as $H\mp iD$, with $H$ Hermitian and $D_v=\eta+\beta_{|v|_1}$ inside, $\eta$ outside. Then $D^{-1/2}HD^{-1/2}\mp i$ has inverse of norm at most one. Conjugate it by $f^{\pm1}$, $f_v=(1+\min(|v|_1,m))^a$, extended constantly outside. The correction commutes with $f$ since both its indices lie on the same level. On a varying edge of radii $j,j+1$ the normalised change has modulus at most
\[
 \frac{2a}{1+j}\frac{2+j}{b}\le\frac18,
\]
by $e^s-1\le 2s$ for $0\le s\le 1/32$. Four edges bound the row and column sums by $1/2$. Neumann expansion gives $\|D^{1/2} f^{\pm1}(H\mp iD)^{-1}f^{\mp1}D^{1/2}\|\le2$. Thus a row or column from $F_k$ restricted to $m/3\le |v|_1\le m$ has Euclidean norm at most
\[
 T=\frac{2\sqrt{(1+k)(1+m)}}b
 \left(\frac{3(1+k)}{1+m}\right)^a.
\]

⟨1⟩3. Let $J$ be the inclusion from the plain diamond times the radial cutoff of PHASE line 186. If $A_0,A_1$ are the reference and comparison shifted denominators, $A_1J-JA_0$ has norm at most $16/m$ by bond slope $4/m$, four bonds, and exact cancellation of all diagonal terms. Its two indices lie in the preceding annulus since $m\ge8$, and the boundary matrix times the cutoff vanishes. Use
\[
 J A_0^{-1}-A_1^{-1}J=A_1^{-1}(A_1J-JA_0)A_0^{-1}
\]
on $x,y\in F_k$. The absolute difference after averaging a single shifted resolvent is at most $(16/m)T^2$ times the factor from step 1. This is bounded by
\[
 432\, b^{-2}(1+k)^2 e^{b\|\xi\|_1}(1+m)^{-b/64}
\]
since $(1+m)/m\le9/8$, $[3(1+k)]^{b/16}\le3(1+k)$ and $b/16-2b^2/\lambda^2\ge b/64$. The two signs with coefficient $1/(2\pi)$ and two comparisons via the diamond fit inside $10^5$.

⟨1⟩4. In any one finite system the scalar Gaussian mean of all sites is independent of the deviations. Conditional on the deviations its integration translates every eigenvalue and multiplies the translated Gaussian density by a continuous unit phase. The sum of absolute projection entries is bounded by one by Cauchy–Schwarz. This gives a continuous bounded density by dominated convergence at fixed volume. Let $\eta\downarrow0$ there using the Poisson approximate identity, with the comparison uniform in $\eta,E$. Comparing all larger plain diamonds to the smaller makes the densities uniformly Cauchy. Against compactly supported continuous energy tests the limit equals the plane measure by A1 and bounded convergence. Thus it gives its continuous version, and the same comparison yields (5). This route avoids any contour deformation on the plane. On the plane the diagonal has domain $\{v:\theta v\in\ell^2\}$ and finite vectors are a core by truncation, unchanged by bounded hopping. All uses of A1 here are for real fields.

⟨1⟩5. For (4), freeze $-L^*G^{(F_m)}L$ at the prescribed $e$ throughout steps 1–4, including the auxiliary variation of $E$. Use only its finite matrix entries and evaluate the result at $E=e$. Conditional on interior nonroot diagonals the root Schur centre is $\zeta(z)=z+b_o^*(K^{(o)}-z)^{-1}b_o$ with $b_o=A_\phi(\cdot,o)$ off $o$ and this **frozen** correction included in the deletion. For $z=e+i\eta$, $\Im\zeta\ge\eta$ and the root Poisson kernel as a function of $v=\theta_o$ is
\[
 \frac1\pi\,\frac{\Im\zeta}{(v-\Re\zeta)^2+(\Im\zeta)^2}.
\]
Integrate against $\rho_\lambda(v)e^{i\xi_o v}$. The modulus is at most $W$, and the limit equals its test density at $\zeta(e)$ almost surely because the deleted determinant has full diagonal monomial. Bounded convergence identifies the unnormalised pinned integral with that continuous root density at $e$. This works even if the corrected graph has eigenvectors invisible to the root. The argument does not permit a correction chosen as a function of the random interior diagonals. QED by steps 1–5.
