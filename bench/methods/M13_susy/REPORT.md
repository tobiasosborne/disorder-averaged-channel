# M13_susy — supersymmetry and the 2D orthogonal sigma model

## 1. Method in one paragraph

A normalized supersymmetric integral represents the retarded–advanced Green-function product for the lattice Hamiltonian with uniform diagonal disorder. I integrated the disorder exactly in that representation and verified the resulting one-site integral. For the infinite lattice I kept the second disorder cumulant, computed the self-consistent Born approximation (SCBA) and its conserving ladder on the square-lattice dispersion, then evaluated the coarse-grained class-AI diffuson, its first weak-localization correction and a running diffusion coefficient. Each calculation integrates over the approximate local spectral measure of the initial site. The clock constructed from the running coupling includes a phenomenological stopping rule so its plateau tests that rule.

- K. B. Efetov, *Supersymmetry and theory of disordered metals* (1983) and *Supersymmetry in Disorder and Chaos* (1997). [Article](https://doi.org/10.1080/00018738300101531) · [Book chapter](https://www.cambridge.org/core/books/abs/supersymmetry-in-disorder-and-chaos/nonlinear-supermatrix-model/58F3E4635ACBAC65C41EB40CE59CA875)
- F. Wegner, *The mobility edge problem: Continuous symmetry and a conjecture* (1979). L. Schäfer and F. Wegner, *Disordered system with n orbitals per site: Lagrange formulation, hyperbolic symmetry, and Goldstone modes* (1980). [Bibliography](https://www.thphys.uni-heidelberg.de/~wegner/Lit.html)
- F. Wegner, *Four-loop-order β-function of nonlinear σ-models in symmetric spaces* (1989). F. Evers and A. D. Mirlin, *Anderson transitions* (2008). [Wegner](https://doi.org/10.1016/0550-3213(89)90063-1) · [Evers–Mirlin](https://doi.org/10.1103/RevModPhys.80.1355)
- A. D. Mirlin, *Statistics of energy levels and eigenfunctions in disordered systems* (2000). A. Kamenev and A. Levchenko, *Keldysh technique and non-linear σ-model: Basic principles and applications* (2009). [Mirlin](https://arxiv.org/abs/cond-mat/9907126) · [Kamenev–Levchenko](https://arxiv.org/abs/0901.3586)

## 2. What is computed exactly and what is approximated

### Exact finite-volume representation

Let $z_j=E+j\omega/2+ij\eta$ for $j=\pm1$ and $\eta>0$. Write $G_j=(z_j-H)^{-1}$. At each site in each sector use one complex boson $\phi_j$ and one Grassmann pair $(\bar\chi_j,\chi_j)$. Orient the Berezin measure so the boson Gaussian contributes $1/\det A$ and the fermion Gaussian contributes $\det A$. With $A=-ij(z_j-H)$, its Hermitian real part is $\eta I$, the total normalization is unity, and the bosonic covariance is $ijG_j$. The covariance factors $i$ and $-i$ cancel in the product. With $H_0$ the clean hopping and $J_y=\sum_j j(|\phi_{j,y}|^2+\bar\chi_{j,y}\chi_{j,y})$, the exact average is

$$
\begin{aligned}
C_\eta(x,E,\omega)&=\mathbb E[G_+(x,0)G_-(0,x)]\\
&=\int d[\phi,\chi]\ \phi_{+,x}\bar\phi_{+,0}\phi_{-,0}\bar\phi_{-,x}\\
&\quad\times\exp\!\left[i\sum_j j\big(\bar\phi_j(z_j-H_0)\phi_j+
\bar\chi_j(z_j-H_0)\chi_j\big)\right]\prod_y\widehat\mu(J_y),
\qquad \widehat\mu(J)=\mathbb E[e^{-ivJ}].
\end{aligned}
$$

The local signed bilinear $J_y$ is the trace with the retarded–advanced metric of the local supervector dyadic. For a law with a finite exponential moment near zero, extend its real characteristic function by the terminating Taylor expansion in the nilpotent part. The uniform factor is $\operatorname{sinc}(WJ/2)$ and the Gaussian factor is $e^{-\gamma J^2/2}$ with $\gamma=W^2/12$. Bernoulli gives $\cos(WJ/(2\sqrt3))$. The Cauchy law has $e^{-(W/2)|J|}$ on the real body and no finite variance. A distributional or regulated extension is required at the cusp, since one cannot interchange integration of higher moments with Berezin expansion there. The Lloyd single-resolvent shift $\Sigma_j=-ijW/2$ follows by analyticity for a same-sign resolvent. Mixed retarded–advanced poles prevent shifting both independently.

The two half-line Laplace representations and the $E$ integral set the two propagation times equal. For $t>0$,

$$
\mathbb E|U_{x0}(t)|^2=e^{2\eta t}\int_{\mathbb R^2}
\frac{dE\,d\omega}{(2\pi)^2}e^{-i\omega t}C_\eta(x,E,\omega).
$$

The Fourier identity can be read in the sense of distributions, or with a convergent Fourier regularization before removing it. Finite Dirichlet boxes tend to the infinite-lattice dynamics for fixed $t$ by polynomial locality. Translational invariance after disorder averaging makes the local spectral measure of $|0\rangle$ the DOS per site. The zero-momentum identity follows by summing $C_\eta$ over $x$ and using $G_+G_-=(G_--G_+)/(\omega+2i\eta)$. It fixes the small-frequency residue $2\pi\nu(E)$ in $C_\eta(q)=2\pi\nu(E)/(2\eta-i\omega+\cdots)$.

**One-site integral.** For $H=v$, write $r=|\phi_+|^2$, $b=|\phi_-|^2$. Angular integrations are normalized and the insertion is $rb$. Berezin integration gives $rb\,\partial_r\partial_b A(r,b)$ with $A=\exp(iz_+r-iz_-b)\operatorname{sinc}[W(r-b)/2]$. Integrating by parts transfers both derivatives to $rb$. The factors of $r,b$ and the regulator remove the boundary terms. Setting $u=r-b$ and integrating $m=\min(r,b)$ leaves

$$
C_\eta=\frac{2}{2\eta-i\omega}\int_0^\infty
e^{(-\eta+i\omega/2)u}\cos(Eu)\operatorname{sinc}(Wu/2)\,du .
$$

This is evaluated in `checks.py` and compared with direct uniform integration of $[(z_+-v)(z_--v)]^{-1}$.

### Saddle, ladder and gradient expansion

The expansion $\log\widehat\mu(J)=-W^2J^2/24-W^4J^4/2880+\cdots$ first drops higher local cumulants. Decoupling the quartic term in the retarded–advanced particle-hole and time-reversed channels introduces a local supermatrix. Stationarity of the auxiliary-field action against its one-body trace log sets the self-energy equal to $\gamma$ times the coincident propagator. The translation-invariant diagonal saddle is $\Sigma^R(E)=\gamma m(z)$ with $z=E-\Sigma^R=x+i\Gamma$ and $m(z)=\int\rho_0(e)/(z-e)\,de$. This is SCBA and leaves out crossed self-energy diagrams, massive saddle fluctuations and the true spectral tails. The saddle DOS is $\nu=\Gamma/(\pi\gamma)$ and the elastic time is $\tau=1/(2\Gamma)$.

For $\epsilon_k=-2(\cos k_1+\cos k_2)$ let $C_0(e)=\int_{\rm BZ}v_1(k)^2\delta(e-\epsilon_k)d^2k/(2\pi)^2$ with $v_1=2\sin k_1$. With $m_e=1-e^2/16$, the clean DOS is $K(m_e)/(2\pi^2)$ and $C_0(e)=4[\mathcal E(m_e)-(1-m_e)K(m_e)]/\pi^2$, where $K,\mathcal E$ are complete elliptic integrals. BZ integration by parts gives $C'_0(e)=-e\rho_0(e)/2$, and the integration constant follows from $C_0(4)=0$. The script solves $1=\gamma\int\rho_0(e)/[(x-e)^2+\Gamma^2]\,de$ then recovers $E=x+\gamma\operatorname{Re}m(x+i\Gamma)$. Differentiation gives $dE/dx=2\gamma(\Gamma^2B+A^2/B)$ with $d=(x-e)^2+\Gamma^2$, $B=\int\rho_0/d^2$, and $A=\int(x-e)\rho_0/d^2$.

The retarded–advanced bubble expands as $\Pi(q)=\Pi(0)-q^2\int_{\rm BZ}v_1^2|G^R|^4/2+O(q^4)$ after shifting momenta by $\pm q/2$ and integrating the derivatives by parts. The ladder Ward identity *within SCBA* gives $1-\gamma\Pi(q,s)=s/(2\Gamma)+\gamma q^2\int v_1^2|G^R|^4/2+\cdots$, where $s=2\eta-i\omega$ denotes Laplace frequency. Thus

$$
D_0=\gamma\Gamma\int_{-4}^4\frac{C_0(e)\,de}{[(x-e)^2+\Gamma^2]^2},
\qquad \ell=\sqrt{2D_0\tau},
\qquad g_0=\nu D_0 .
$$

For narrow broadening $D_0$ tends to the shell velocity component variance times $\tau$. The spinless conductance per square in units of $e^2/h$ is $2\pi g_0$. The slow rotations of the saddle have $Q^2=1$ and real spinless time reversal (class AI). With $\mathrm{Str}=\mathrm{Tr}_B-\mathrm{Tr}_F$ and the time-reversal doubled trace, the weight is $e^{-S}$ with $S=(\pi\nu/8)\int\mathrm{Str}[-D_0(\nabla Q)^2+2s\Lambda Q]\,d^2r$. Here $\Lambda$ grades the retarded and advanced sectors. Parametrizing $Q=\Lambda e^Y$ with $Y\Lambda=-\Lambda Y$ gives quadratic terms proportional to $\mathrm{Str}[D_0(\nabla Y)^2+sY^2]$ and the pole $(s+D_0q^2)^{-1}$. The Ward residue fixes the source normalization.

The saddle needs weak scattering with $k\ell\gg1$ on the relevant shell and slow variation across the disorder broadening. Near a parabolic edge $k\ell\simeq2\tau(4-|x|)$ must be large. At the van Hove energy the clean saddle has zero velocity and there is no single $k\ell$. SCBA retains broadening but omits potentially important lattice corrections there. The gradient expansion needs $|s|\tau\ll1$, $q\ell\ll1$, and spatial resolution compatible with the coarse-grained source and detector. The loop calculation needs large running $g$ and a small unresummed log correction. For $q\sim1/\sqrt{D_0t}$, $q\ell\sim\sqrt{2\tau/t}$. The diagnostics use $t\ge8\tau$ and $g(t)>1$ as permissive tests, and $R+1/2\ge2\ell$ as a separate conservative test for resolving the box boundary. Long-time global spreading can pass the momentum check even if the boundary test fails.

### Diffuson, one-loop memory and running coupling

For unit energy-resolved mass the diffuson gives $K_X(r)=e^{-|r|^2/(4X)}/(4\pi X)$, $X=D_0t$. Integrating over the square formed by the lattice cells gives $p_0(X)=1-\operatorname{erf}^2(a/(2\sqrt X))$ for escape with $a=R+1/2$. Integrating over the unit cell for $R=0$ misses lattice-scale source and detector structure, including the addition of the equal-endpoint Cooperon to the ladder that can double the local return at leading diffusive order. [Coherent backscattering in the lattice two-particle propagator, §3.2](https://www.fzu.cz/~kolorenc/phys_texts/disert.pdf#page=37)

In class AI, contraction of the quartic diffusive interaction with one time-reversed soft mode reduces the $q^2$ coefficient by the spinless Cooperon return integral $D_0/(\pi\nu)\int d^2Q/(2\pi)^2(s+D_0Q^2)^{-1}$. The Ward identity cancels the zero-transfer mass corrections. For a circular cutoff $q_c=\kappa/\ell$, radial integration gives

$$
\delta D(s)/D_0=-c\log(1+\Omega/s),\qquad c=\frac{1}{4\pi^2g_0},\qquad
\Omega=D_0q_c^2=\frac{\kappa^2}{2\tau}.
$$

Expanding the propagator once gives $cD_0q^2\log(1+\Omega/s)/(s+D_0q^2)^2$. The logarithm is the Laplace transform of $h(u)=(1-e^{-\Omega u})/u$ and the squared pole transforms to $(t-u)e^{-D_0q^2(t-u)}$ in the convolution. The position-space correction is $-c\int_0^t h(u)D_0(t-u)\partial_X K_X|_{X=D_0(t-u)}du$. Replacing $K_X$ by $p_0(X)$ gives the implemented one-loop escape. This preserves energy-resolved total mass. The calculation uses the hydrodynamic kernel at all external momenta and at short convolution times. Both extrapolate the gradient expansion.

Replacing the infrared end of the Cooperon integral by $1/L$ gives $g(L)=g_0-\log(L/\ell)/(2\pi^2)$ at $\kappa=1$. Thus $\beta=d\log g/d\log L=-1/(2\pi^2g)$. In the standard minimal-subtraction sigma-model expansion with $u=1/(4\pi^2g)$, $-du/d\log L=-2u^2-12\zeta(3)u^5+O(u^6)$ in $d=2$. The $u^3$ and $u^4$ terms vanish in this convention, so two-loop scaling supplies no extra bulk beta term. This cancellation leaves two-loop corrections to finite-distance observables and microscopic matching outside of the beta function. Extrapolating until $g$ is of order unity gives $\log(\xi/\ell)\sim2\pi^2g_0$ at large $g_0$, with an undetermined prefactor. A parabolic spinless band has $g_0=k\ell/(4\pi)$ and hence $\log(\xi/\ell)\sim\pi k\ell/2$. [Wegner](https://doi.org/10.1016/0550-3213(89)90063-1) · [Evers–Mirlin](https://doi.org/10.1103/RevModPhys.80.1355)

To obtain a time-dependent density I chose $z=\Omega t$, $F(z)=\int_0^z(1-e^{-v})dv/v=\gamma_{\rm E}+\log z+E_1(z)$, and $\log(Lq_c)=F(z)/2$. The running coefficient is $D_0[1-cF(\Omega t)]$. This gives the leading logarithm at long times and matches the first-order $q^2$ moment of the one-loop propagator. I used $X(t)=D_0\int_0^t[1-cF(\Omega u)]_+du$ in the Gaussian kernel. Matching the second moment leaves the full spatial shape and memory undetermined. The positive-part operation stops the width at $z_*$ where $F(z_*)=1/c$. Its model plateau is $X_\infty=D_0c(z_*-1+e^{-z_*})/\Omega$ and inherits the arbitrary cutoff and continuation to $g=0$. Its Gaussian profile is imposed by the closure.

Every variant integrates over the full SCBA support with normalized $\nu(E)dE$, including low-$g$ shells. Their weight is reported separately. Discarding and renormalizing them would change the initial spectral weight. The exact center-energy transform of the two-particle correlator can contain sign-changing off-diagonal terms, so interpreting the spectral weights as finite-time error bounds would need an extra argument.

### Nonperturbative tails and other formalisms

B. L. Altshuler, V. E. Kravtsov and I. V. Lerner, *Distribution of mesoscopic fluctuations and relaxation processes in disordered conductors* (1991), obtained broad relaxation-time distributions. B. A. Muzykantskii and D. E. Khmelnitskii, *Nearly localized states in weakly disordered conductors* (1995), used a noncompact saddle for open-sample relaxation. Mirlin (2000), §4.1.2, gives the open 2D disk survival/conductance result at fixed energy. For disk size $L$ with $\ell\ll L\ll\xi$, level spacing $\Delta\simeq(\nu\pi L^2)^{-1}$, $g_\square=2\pi\nu D$, and $\beta_{\rm D}=1$ for AI, the leading saddle gives $S_{\rm open}(t)\sim(t\Delta)^{-2\pi\beta_{\rm D}g_\square}$ for $1\ll t\Delta\ll(L/\ell)^2$. At $t\Delta\gg(L/\ell)^2$ it gives $\log S_{\rm open}(t)\sim-(\pi\beta_{\rm D}g_\square/4)\log^2(t/(g_\square\tau))/\log(L/\ell)$ to leading log accuracy, provided the short-scale saddle core stays much smaller than the disk and the metallic model applies. The open device first has a diffusion dwell-time exponential after $t_D\sim L^2/D$ when $t\Delta\ll1$. V. I. Fal’ko and K. B. Efetov, *Statistics of prelocalized states in disordered conductors* (1995), calculated large deviations of eigenfunction intensities. [Altshuler–Kravtsov–Lerner bibliography](https://ufn.ru/articles/2001/2/k/references.html) · [Muzykantskii–Khmelnitskii](https://doi.org/10.1103/PhysRevB.51.5480) · [Mirlin](https://arxiv.org/pdf/cond-mat/9907126) · [Fal’ko–Efetov](https://doi.org/10.1103/PhysRevB.52.17413)

Our observable counts re-entry and has no leads. Ordinary diffusion on the full plane gives $P_{\rm in}\sim a^2/(\pi Dt)$ at fixed energy without a dwell-time exponential. In the localized scenario the diagonal ensemble has positive in-box mass. Its time-averaged value follows from the equal-energy contribution, while the pointwise approach of the disorder average requires controlling the off-diagonal energy-gap measure. The open-disk exponents therefore supply no time window for a log-normal tail of this $P_{\rm esc}$, the return, or their difference from the diagonal-ensemble value. Integrating an open-sample tail over $\nu(E)dE$ would integrate a different observable, with different valid windows on different shells. Rare eigenfunctions can affect the diagonal and off-diagonal terms here, but those open and static calculations do not evaluate either term for this benchmark.

Zero-dimensional reduction describes a finite, ergodic sample beyond its Thouless time with a large separation from its level-spacing time. As a separate nonperturbative check I averaged the return in a $32\times32$ GOE toy. Conditional on the eigenvalues, Haar orthogonality gives $\mathbb E_O |U_{00}|^2=(K_N(t)+2N)/(N(N+2))$, since $\mathbb E O_{0j}^4=3/(N(N+2))$ and $\mathbb E O_{0j}^2O_{0k}^2=1/(N(N+2))$ for $j\ne k$. Here $K_N(t)=|\sum_j e^{-itE_j}|^2$. The exact zero-time return is 1 and the infinite-time return is $3/(N+2)$. The quasi-one-dimensional sigma model can also be solved by a transfer Hamiltonian, as in K. B. Efetov and A. I. Larkin, *Kinetics of a quantum particle in a long metallic wire* (1983). A finite strip eventually crosses over to a different geometry than the infinite plane. The $H^{2|2}$ hyperbolic sigma model admits a positive time-changed vertex-reinforced jump process representation for its correlations on general finite graphs, including 2D. That Markov representation describes correlations of a different model and its jump time has no identification with Anderson Schrödinger time. [Efetov–Larkin](https://jetp.ras.ru/cgi-bin/e/index/e/58/2/p444?a=list) · [C. Sabot and P. Tarrès, *Edge-reinforced random walk, vertex-reinforced jump process and the supersymmetric hyperbolic sigma model* (2015)](https://doi.org/10.4171/JEMS/559)

The replica route uses auxiliary copies to cancel determinant weights and takes a formal zero-replica continuation. It yields the same weak-coupling modes when the continuation and contour are chosen appropriately. For a closed time path with normalized $\rho_0$, $Z[v]=\operatorname{tr}(U_v\rho_0 U_v^\dagger)=1$ for each disorder realization, so one may average at equal forward/backward sources directly. Expand both branches in hopping paths with onsite evolution between jumps. If $L_+(y),L_-(y)$ are the two path occupation times, the paired path weight picks up exactly $\prod_y\widehat\mu(L_+(y)-L_-(y))$. The branch amplitudes carry $+i$ and $-i$ per hop for this hopping convention. This exact disorder influence functional retains memory through the total occupation times. A Keldysh sigma-model saddle and gradient expansion introduce separate approximations. [Kamenev–Levchenko](https://arxiv.org/abs/0901.3586)

## 3. Error control

- The finite-volume superintegral and Fourier reconstruction are identities. The one-site integration tests those identities numerically and supplies no accuracy claim for the infinite-lattice saddle.
- `results.csv` records the approximations with `bound_type=heuristic` and empty `lo,hi`. Quadrature convergence is conditional on the approximations. The UV cutoff spread from $\kappa\in\{1/2,1,2\}$ and differences between variants measure internal sensitivity. They can all be small while the lattice-dynamics error is large.
- A bound for the full sigma-model calculation would need a quantitative reduction from the exact uniform superintegral to its saddle manifold, control of the discarded massive modes and high gradients, a controlled loop remainder at the observation scale, and a bound on the contribution of the poorly modeled energies. None is supplied by the calculation. One direct route to a finite-time enclosure is to apply polynomial locality and bound the series tail, then integrate the finite polynomial against the exact onsite moments or use a sampling confidence bound. This loses the low-dimensional cost of the saddle calculation.
- M. Disertori, T. Spencer and M. R. Zirnbauer, *Quasi-Diffusion in a 3D Supersymmetric Hyperbolic Sigma Model* (2010), bound the model’s two-point correlations by diffusive estimates at low temperature. M. Disertori and T. Spencer, *Anderson localization for a supersymmetric sigma model* (2010), prove exponential decay at high temperature. T. Shcherbina, *Transfer matrix approach for the real symmetric 1D random band matrices* (2021), proves bulk characteristic-polynomial correlation asymptotics across bandwidth regimes. M. and T. Shcherbina study the one-dimensional transfer operator and spectral crossover. M. Disertori and M. Lager prove 2D random-band-matrix mean DOS regularity at large bandwidth. These theorems do not control the retarded–advanced density product in the uniform nearest-neighbour 2D Anderson model at the benchmark disorder strengths. [Disertori–Spencer–Zirnbauer](https://arxiv.org/abs/0901.1652) · [Disertori–Spencer](https://arxiv.org/abs/0910.3325) · [T. Shcherbina](https://arxiv.org/abs/2011.13457) · [M. and T. Shcherbina](https://arxiv.org/abs/1905.08252) · [Disertori–Lager](https://arxiv.org/abs/1606.09387)

## 4. Results

The one-site SUSY check covers five uniform laws and both real and complex Green-function products. Its largest discrepancy is $3.41\times10^{-13}$. The shared Chebyshev propagator at $W=0$ agrees with the exact lattice Bessel formula to $6.52\times10^{-13}$ over the three radii and $t=0.25,0.5,1,2,4$. For the GOE toy, 2,000 draws give return $0.08699$ at $t=128$ from the Haar formula and $0.08697$ from direct eigenvector averaging. The exact toy plateau is $3/34=0.0882353$. The $t=4$ return of $0.06593$ illustrates the finite-matrix dip before convergence toward the plateau. Files `susy_check.csv` and `goe_check.csv` contain the full checks.

The SCBA integral of $\nu(E)$ is within $6\times10^{-8}$ of 1 in the base run. The positive half-band energy ranges and probabilities for bare $g_0>1$ are approximate quadrature results. The ranges extend symmetrically to negative energy.

| $W$ | SCBA support edge $E_{\max}$ | Max $g_0$ | Positive $E$ with $g_0>1$ | DOS mass with $g_0>1$ | $\tau$ at effective $x=2$ | $\ell$ at $x=2$ |
|---:|---:|---:|:---|---:|---:|---:|
| 1 | 4.063 | 5.042 | $0\le E<3.763$ | 95.6% | 17.51 | 39.14 |
| 2 | 4.214 | 1.265 | $0.372<E<2.687$ | 60% | 4.41 | 9.87 |
| 4 | 4.705 | 0.324 | none | 0% | 1.14 | 2.57 |
| 8 | 6.186 | 0.094 | none | 0% | 0.33 | 0.79 |
| 16 | 10.092 | 0.0275 | none | 0% | 0.13 | 0.32 |

At $x=2$ the extrapolated $\log_{10}(\xi/\ell)$ is about 40.9 at $W=1$ and 10.3 at $W=2$. These are from the leading exponential only. A shorter localization scale for edge shells can coexist with a huge bulk scale. For $R=10$, the joint time and running-conductance cut $t\ge8\tau$ and $g(t)>1$ accepts about 7.5%, 53.8%, and 95.3% of the SCBA spectral mass at $W=1$, $t=64,128,256$. At $W=2$ it accepts 32.8% and 50.2% at $t=32,64$. Adding the conservative box-resolution test leaves zero mass for these settings, and partly reflects that a square of half-width 10.5 is smaller than the bulk mean free path. The diagnostics track the three tests independently enough to distinguish a global diffusion time from box-scale resolution.

Selected results are below. MC parentheses are one standard error of the sample mean. They are descriptive and have no joint coverage guarantee. The comparison uses the shared $N=200$ reference for $W=1,2,4$ through $t=64$ and my separate Chebyshev samples for the other rows. The shared intervals, which are wider than the standard errors, are recorded in the source CSV. My runs reuse the shared moment recurrence with a smaller Bessel-tail truncation order and take all three radii from each realization. Near-zero escape values obtained by subtracting from 1 can be dominated by floating-point cancellation. `comparison.csv` gives the whole comparison, and `diagnostics.csv` records cutoff sensitivity and the spectral weights.

| W | R | t | MC (SE) | Diffuson | One loop | RG clock |
|--:|--:|--:|--:|--:|--:|--:|
| 1 | 10 | 4 | 0.00274935 (1.5e-06) | 0.704792 | 0.704523 | 0.704648 |
| 1 | 10 | 16 | 0.870946 (0.00053) | 0.908261 | 0.907486 | 0.907962 |
| 1 | 10 | 64 | 0.968222 (0.00023) | 0.974885 | 0.973539 | 0.974344 |
| 1 | 10 | 128 | 0.984104 (0.00033) | 0.987169 | 0.98566 | 0.986471 |
| 2 | 10 | 16 | 0.682642 (0.0013) | 0.726226 | 0.715457 | 0.720197 |
| 2 | 10 | 32 | 0.817689 (0.00091) | 0.847318 | 0.83348 | 0.839954 |
| 2 | 10 | 64 | 0.896225 (0.00072) | 0.918584 | 0.90398 | 0.910249 |
| 4 | 10 | 8 | 0.108055 (0.0012) | 0.15875 | 0.132584 | 0.128853 |
| 4 | 10 | 16 | 0.300185 (0.002) | 0.381113 | 0.30946 | 0.316025 |
| 4 | 10 | 64 | 0.651631 (0.0022) | 0.774332 | 0.659836 | 0.676149 |
| 4 | 3 | 32 | 0.887566 (0.002) | 0.943253 | 0.896484 | 0.909436 |
| 4 | 0 | 64 | 0.9945 (0.00043) | 0.999397 | 0.99756 | 0.997657 |
| 8 | 10 | 16 | 0.0243087 (0.0019) | 0.0872179 | -0.0677798 | 1.39533e-05 |
| 8 | 10 | 32 | 0.0713035 (0.0051) | 0.281347 | -0.151145 | 1.39533e-05 |
| 16 | 10 | 32 | 0.00053951 (0.00013) | 0.0686426 | -0.694361 | 1.16138e-178 |
| 16 | 0 | 32 | 0.670055 (0.043) | 0.993096 | 0.818871 | 0.229085 |

At $W=1,R=10,t=4$ the estimates are around 0.705 and the reference is 0.00275. The leading exact short-time term is $4t^{2(R+1)}/[(R+1)!]^2$, from the four axis sites at the shortest hop distance outside the square. Higher terms start at order $t^{2(R+2)}$ since the Hamiltonian is real and the probability is even in time. A Gaussian tail with width proportional to $t$ has the wrong short-time form and overestimates spreading before the diffusive regime at this point. At $t=64$ and $R=10$, the one-loop absolute discrepancies at $W=1,2,4$ are about 0.0053, 0.0078 and 0.0082. One loop improves the agreement with the reference at these points. At $W=1,R=10,t=128$ the one-loop absolute discrepancy drops further to 0.00156 in the 12-sample check. The sensitivity to $\kappa$ at the three $t=64$ points is 0.0023, 0.0151 and 0.0835, so the improvement does not calibrate the approximation. In particular, $W=4$ has $g_0<1$ on every shell. At $R=0,W=4,t=64$, the in-box probabilities are about 0.00550 (reference), 0.000603 (bare) and 0.00244 (one loop). The small absolute escape discrepancies mask this large relative return error.

At $W=8,R=10,t=32$, bare diffusion overpredicts escape, one loop makes it negative and the clock arrests it too early. At $W=16,R=10,t=32$, the one-loop value is approximately $-0.694$ with all SCBA energy weight on negative contributions. Its negative sign is a direct diagnostic of the failure of first-order truncation. For $R=10$, the clock's model plateaus at $W=1,2,4,8,16$ are respectively $0.998919$, $0.990677$, $0.922527$, $1.40\times10^{-5}$ and $1.16\times10^{-178}$. These are extrapolations of the closure. For $W=8$ changing $\kappa$ moves the plateau by 0.0377 and the central finite-time plateau is already contradicted by the $t=32$ comparison. The one-loop correction and the RG closure are useful as failure diagnostics here.

## 5. Complexity

SCBA uses Gauss–Legendre quadrature on each clean half-band and each positive effective-energy interval. For $n_e$ clean nodes, $n_E$ disorder-broadened nodes and $n_b$ root iterations, the saddle cost is $O(n_E n_e n_b)$, apart from generating the fixed quadratures. Its main arrays take $O(n_e+n_E)$ memory. Bare escape and the RG clock cost $O(n_E)$ per $(R,t)$ after finding arrest times once per $W$. The one-loop correction costs $O(n_E n_u)$ time and memory per grid point using $n_u$ time-convolution nodes. There is no spatial mesh and no number of time steps proportional to $t$. Larger $t/\tau$ and a small $R$ can concentrate the integral near its endpoints. To resolve the short-time side of the response peak I integrate in $v^{1/2}$ with $v=1-u/t$. Small $W$ can require more clean-energy nodes to resolve the narrow Born width. At fixed quadrature orders changing $R$ or $t$ only changes the integrand.

The default run used $(n_e,n_E,n_u)=(2048,384,192)$ and took 11.1 s across all $W$ including diagnostics and three cutoff choices, with per-$W$ walls from 0.79 to 5.78 s. The doubled-resolution run took 122.4 s on the shared machine. These wall measurements include scheduler delays. Doubling all three quadrature orders changes any bare estimate by at most $3.05\times10^{-8}$ and any RG clock estimate by at most $6.42\times10^{-8}$. The largest one-loop change is $2.43\times10^{-4}$ at $(W,R,t)=(16,0,256)$ and the largest at $W\le4$ is $5.47\times10^{-6}$. Increasing quadrature orders only reduces numerical integration error within the models. There is no demonstrated scaling with target accuracy against the exact dynamics. At strong disorder and before the ballistic-to-diffusive crossover, additional nodes converge to inaccurate values.

The independent Chebyshev check at $W=1$, $N=48$, $t_{\max}=64$ took 55.8 CPU s and 96.5 wall s. $W=2$ took 69.0 CPU s and 134.2 wall s. At $t_{\max}=32$ with 24 samples, $W=8$ and $16$ took 19.3 and 48.6 CPU s and 43.6 and 95.5 wall s. The $W=1,t_{\max}=128$ run took 96.2 CPU s and 159.1 wall s for 12 samples. The Cauchy estimate follows by taking the positive Laurent coefficients of $\exp[(z/2)(r-1/r)]$ on $|r|>1$ and summing $2\exp[z(r-1/r)/2]r^{-K-1}/(1-r^{-1})$. At fixed $W$, order $K$ grows approximately linearly with $t_{\max}$ and the domain area grows as $K^2$, so the reference work scales roughly as $NK^3$. At $W=1$ the same 48 checks at $t_{\max}=256$ would cost roughly 45–60 CPU min. This estimate uses the measured $t=64$ work and either the ratio of approximate polynomial orders or pure cubic time scaling. A direct finite-box integration of the exact SUSY representation would visit a growing number of site variables and has no comparable fixed-size quadrature.

## 6. Trustable regime

The one-site representation is exact for every regulator $\eta>0$ and has a numerical validation. On the infinite lattice the natural asymptotic window is energy resolved, with weakly scattered shells, $\tau\ll t\ll t_\xi$, and length scales well above $\ell$ and below $\xi$. The delta source samples all shells. The numerical results support modest absolute accuracy for $R=10$ by the latest core point at $W=1,2$ and some agreement for $W=4$ after including the one-loop correction. $W=1$ remains substantially pre-diffusive through $t=64$ by the time criterion and $W=2$ is marginal in conductance. The measured discrepancies in §4 quantify the accuracy on sampled points. There is no certified tolerance or defensible extrapolation of that accuracy to a full time interval. The short-time wavefront, lattice-site return as a relative observable, $W\ge8$, and the infinite-time closure fall outside the trustable regime.

## 7. Strengths / weaknesses / failure modes

- The exact disorder average preserves retarded–advanced correlations and makes the Ward normalization explicit.
- The lattice saddle retains the energy dependence of transport, including the broadened van Hove region, and energy averaging costs only one quadrature.
- The time convolution directly shows the sign and size of the first localization correction. The ultraviolet cutoff scan reveals substantial sensitivity at $W=4$ and above.
- The long-wavelength approximation produces an instantaneous continuum tail where the lattice escape only starts at high order in time. Escape close to unity can mask a large relative error in the complementary return.
- The variance-only saddle has compact support and misses strong-scattering physics, short-distance source terms and Lifshitz tails.
- Perturbation theory loses positivity on much of the strong-disorder grid. The clock imposes positivity and saturation through a closure; its answer can be many orders of magnitude away from the finite-time reference.

## 8. Generalisation

The exact integral applies to other one-particle matrix elements and arbitrary static onsite laws with the corresponding local characteristic functions. Extended initial states and detector projectors amount to changing the source insertions. Changing the lattice requires a new BZ transport integral and possibly a diffusion tensor. Magnetic fields or spin–orbit coupling change the soft modes and the beta function. Smooth, energy-filtered observables place more spectral weight in the diffusive regime. The Gaussian-field determinant cancellation uses a one-body resolvent and does not directly reduce an interacting many-body problem. Closed-time-path normalization and the occupation-time disorder influence functional extend to interacting Hamiltonians with diagonal static disorder, although the subsequent slow-mode theory and computational cost change.

## 9. Open ideas

- A possible extension is to match a full lattice retarded–advanced ladder at finite momentum and frequency onto the low-momentum Cooperon correction, with the density sum rule imposed throughout. This could test whether the large $W=1$ short-time error is mainly the external propagator approximation.
- An energy-filtered initial packet around $E\simeq2$ at $W=1$ would give a cleaner test of the weak-localization slope if the detector length and time could also be increased. It would separate broad energy weights from transport inaccuracies.
- To study saturation one could compare the off-diagonal gap measure and the diagonal correlator of increasing finite boxes against the running-coupling scale. This is speculative and would require separate finite-size control.

Reproduce the model and checks from this directory. Keep the commands sequential on the shared workstation.

```sh
./run.sh checks
./run.sh compute
./run.sh compute --nodes 4096 --energy-nodes 768 --time-nodes 384 --suffix _refined
./run.sh reference --W 1 2 --samples 48 --max-time 64
./run.sh reference --W 8 16 --samples 24 --max-time 32
./run.sh reference --W 1 --samples 12 --max-time 128
./run.sh compare
```

The launcher sets one thread, niceness 19, a 2 GB virtual-memory cap and a per-run time limit below 10 min. `compare.py` uses the local checks together with the shared `reference_v0.csv` for $W=1,2,4$.
