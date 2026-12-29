# Plateau escape at every prescribed energy

29 December 2026. Working proof, unrefereed. This combines the free rows of [MASS §§1–2 and 7](../proofs/MASS.md) with the fixed-energy question in [CHANNEL §§2–3](../proofs/CHANNEL.md). We give a pointwise version, including at a possible transition, and a quantitative conclusion in shrinking bands. The contour estimate follows the idea in [Campaign 6 FINGERPRINTS §1](../../campaign6/synthesis/FINGERPRINTS.md). The proofs of the estimates used here are included.

## Setup and claims

Use the plane $K=K_0+q=-A_\phi+q$, $\phi=2\pi/3$, iid $q_x$ of density $p(t)=W\exp(-t^2/(2\lambda^2))$, $\lambda=1/5$, $W=1/(\sqrt{2\pi}\lambda)$. Take inner products linear on the right, $B_R=\{|x|_\infty\le R\}$, $G(z)=(K-z)^{-1}$. Superscripts $B_r$ and $(o)$ mean open compression and deletion of the origin respectively. Write $h=A_\phi(\cdot,o)$ on the deletion and put
$$
 D_e=K^{(o)}-e,\quad
 w_\eta=\delta_o+(D_e-i\eta)^{-1}h,\quad
 L_\eta=\|w_\eta\|^2,\quad
 \zeta_\eta=e+i\eta+h^*(D_e-i\eta)^{-1}h\quad(\eta>0).
$$
Deleted vectors are extended by zero at the root. A hat omits $q_o$. Use the maximal multiplication domain, with finitely supported core by truncation, since hopping has norm at most four. The measurable kernels, spectral measures, covariance, and site averaging are those of [REVIEW58 A1, me-spectral](../../REVIEW58.md) with the [pending audit](../../../../consolidation/audit/PENDING5.md). The same site bound on any deletion or open square follows by integration of the conditional diagonal resolvent $(q_x-\zeta)^{-1}$, $\Im\zeta\ge\eta$, with density bounded by $W$. Apply Poisson approximation on compact tests. In particular at a fixed real $e$ there is almost surely no eigenvalue there, by countability of the sites.

For each fixed $e$, $L_\eta$ increases to $L_0$ as $\eta\downarrow0$. At finite $L_0$ let $w_\infty=\delta_o+D_e^{-1}h$ with inverse on the range. Let $n(e)$ be the continuous mean site density constructed below. For integers $R\ge0$ define
$$
 \Gamma_R(e)=n(e)-
 \widehat{\mathbb E}\left[
 \mathbf1_{\{L_0<\infty\}}p(e+h^* D_e^{-1}h)
                  \frac{\|\chi_{B_R}w_\infty\|^2}{L_0}\right].
                                                                    \tag{1}
$$
Take the whole subtracted term to be zero on the infinite branch. All pointwise assertions below concern deterministic energies. Their exceptional sets of samples may depend on the energy.

* **Derived here.** $\Gamma_R$ is a lower semicontinuous density of the whole plateau measure $D_R$, including continuous mass. It is the limit of the exterior resolvent intensity at **every** $e$ and the supremum of explicit continuous finite-square lower bounds. Its decreasing limit in $R$ equals $n(e)$ or zero according as the deleted column diverges or stays finite.
* **Derived here.** At a positive imaginary branch point $e$, $\Gamma_R(E)/n(E)\to1$ whenever $E\to e$ and $R^2|E-e|\to0$. More precisely one gets an inverse-square floor on arbitrarily placed subbands of a sufficiently small interval of width proportional to $R^{-2}$ about $e$.
* **Open.** No branch is asserted to occur at a transition. Lower semicontinuity of the density alone does not give the needed upper exponent for $D(R)$.

## 1. Mean density and an explicit finite approximation

**Lemma 1.** Put $n_r(e)$ equal to the expected **origin** density for the open square $B_r$. For every real $e$,
$$
 0<\frac{1}{\sqrt{2\pi/50}}\exp[-25(e^2+8+1/50)]
 \le n(e)\le W,\qquad
 |n_r(e)-n(e)|\le 10^{10}r^{-1/1250}\quad(r\ge 4).                  \tag{2}
$$
The very small exponent is used only to make the lower approximation finite and explicit.

⟨1⟩1. On the finite open square integrate the root at fixed exterior. Outside a null set of deleted fields the Schur centre tends to $e+h^*(K^{B_r\setminus\{o\}}-e)^{-1}h$. The finite inverse exists almost surely for each fixed $e$ by site averaging. The Poisson convolution against $p$ is bounded by $W$ and converges to $p$ at this real argument. Thus $n_r$ is the expectation of that Gaussian value. It is continuous by dominated convergence at each $e$, since the inverse for almost every field there is continuous near that $e$. Testing on continuous compact functions and using Poisson approximation identifies the density.

⟨1⟩2. Write $a=1/250$, $\theta=1/1250$ and $l(x)=|x|_1$. For the two resolvents at $e+i\eta$ shift the field on $B_r$ by $-i a/(4+l(x))$. The absolute integral cost in the Gaussian densities is at most
$$
 \exp\!\left[\frac{a^2}{2\lambda^2}\left(\frac1{16}
        +\sum_{l=1}^{2r}\frac{4l}{(4+l)^2}\right)\right]
 \le 2 r^\theta.
$$
Indeed $\sum_{l=1}^{2r}(4+l)^{-1}\le\log((4+2r)/4)\le\log r$. The shifts are justified one variable at a time by rectangles. For all intermediate shifts the inverse norm is at most $1/\eta$ by the negative imaginary part and the reversed adjoint bound, and the vertical Gaussian sides vanish. Bounded perturbation inversion gives holomorphy on the interiors. We couple the two operators on the same field.

⟨2⟩1. For a shifted denominator write $D$ for the positive damping $\eta+a\mathbf1_{B_r}/(4+l)$ and $F=(4+\min(l,r))^\theta$. These multipliers and their inverses are bounded at fixed $r,\eta$. Conjugate the denominator or its adjoint by $F$ and multiply on both sides by $D^{-1/2}$. The unperturbed imaginary part is $\mp1$. The change due to hopping has norm at most $4\sqrt{5/4}\,\theta/a<.9$. In fact each active edge has both endpoints in $B_r$, with radial coordinates $l,l+1$ for $l<r$. Either ratio of weights differs from one by at most $\theta/(4+l)$ by concavity. Apply the damping factors and row and column sums. Hence, writing $G'$ for the shifted inverse or its adjoint, $\|D^{1/2}F G' F^{-1}D^{1/2}\|\le10$. The conjugations preserve the domain, and the inverse bound follows by the same norm and adjoint argument.

⟨2⟩2. Use the cutoff $\chi=\min(1,(2-2|x|_\infty/r)_+)$ from the smaller space to the plane. The difference of the two denominators intertwined by $\chi$ is just the hopping commutator of norm at most $8/r$, with both endpoints in $B_r$ at sup radii at least $r/2-1$. There each shifted inverse column from $o$, also for the adjoint, has restricted norm at most $100\sqrt r\, r^{-\theta}/a$. This follows from ⟨2⟩1 using $D(o)\ge a/4$, $4+2r\le3r$, $F(o)=4^\theta$ and $F(x)\ge(r/2)^\theta$. Sandwich the commutator by the two shifted resolvents at the origin. After the density cost, the difference of the expected entries is at most
$$
 2r^\theta (8/r)(100\sqrt r\,r^{-\theta}/a)^2=10^{10}r^{-\theta}.
$$
The bound holds at every height. Thus the continuous $n_r$ form a uniformly Cauchy sequence by comparing two sizes via the plane and sending $\eta\downarrow0$. Call the limit $n$. The same bounds show that the plane mean Poisson density tends to $n(e)$ at every $e$, by fixing $r$ first. Integrating on compact tests identifies the density, giving the upper estimates in (2).

⟨1⟩3. Here is a direct lower bound retaining the second moment in the common Gaussian coordinate. Work first on $B_r$. On $S=B_1^{(1)}=\{x:l(x)\le1\}$ choose weights $d_o=1$ and $d_x=1/2$ at the four neighbours. Write $q|_S=td+q^\perp$ by orthogonal projection. The common coordinate $t$ is independent of the retained variables and has variance $\sigma^2=\lambda^2/\|d\|^2=1/50$. With $U=\operatorname{diag}d$, write the compression as $U^{-1/2}(tI-Z)^{-1}U^{-1/2}$ by Schur complementation. Here $\Im Z\ge\eta U^{-1}$, $Z$ is independent of $t$, and the exterior correction kills $\delta_o$ because all its neighbours lie in $S$. In particular
$$
 \mathbb E\|(-i\beta I-Z)\delta_o\|^2
      =(\beta+\eta)^2+e^2+8+1/50\qquad(\beta>0).
$$
Indeed the four neighbour coefficients have squared moduli two, and $q_o^\perp$ has variance $\lambda^2-\sigma^2=1/50$.

⟨2⟩1. For each fixed retained field the measure
$\pi^{-1}\Im\langle\delta_o,(tI-Z)^{-1}\delta_o\rangle\,dt$ has mass one. Its Poisson integral at $-i\beta$ equals the imaginary part there divided by $\pi$, by bounded harmonicity in the lower half-plane (apply the disk mean and bounded convergence). Multiplication by $\pi\beta$ and monotone convergence as $\beta\to\infty$ prove the mass claim by finite matrix inversion. Let $\nu_\eta$ be the expectation of these probability measures. For $C=-i\beta I-Z$, $\Im C^{-1}=C^{-1}(-\Im C)(C^{-1})^*$, with $-\Im C\ge\beta I$. Cauchy–Schwarz in this positive form and then Jensen give
$$
 \int\frac{\beta^2}{t^2+\beta^2}\,d\nu_\eta(t)
 \ge \frac{\beta^2}{(\beta+\eta)^2+e^2+8+1/50}.
$$
Subtract from one and multiply by $\beta^2$. Writing $M_e=e^2+8+1/50$ gives
$$
 \limsup_{\eta\downarrow0}\int \frac{\beta^2 t^2}{t^2+\beta^2}\,d\nu_\eta(t)\le M_e .
$$

⟨2⟩2. Along any sequence of heights decreasing to zero the measures are tight, since at $|t|\ge\beta$ the last integrand is at least $\beta^2/2$. Enlarge the compact set for any finitely many initial terms. On a weakly convergent subsequence the limit has second moment at most $M_e$ by bounded continuous testing and then $\beta\uparrow\infty$. Integrating the centred Gaussian density of variance $\sigma^2$ against that limit gives $n_r(e)$ by ⟨1⟩1. Jensen applied to the exponential of $-t^2/(2\sigma^2)$ gives the lower bound in (2) at every $r$. Pass to the plane.

⟨1⟩4. **QED** by ⟨1⟩1–3. The second-moment bound concerns the weak limit in the common potential coordinate. It is not assumed at a positive height.

## 2. A canonical density and its two limits

**Theorem 2.** For every integer $R\ge0$, real $e$ and Borel $I\subset\mathbb R$,
$$
 \begin{split}
 T_R(e,\eta)&=\frac{\eta}{\pi}\mathbb E
             \|\chi_{B_R^c}G(e+i\eta)\delta_o\|^2
                  \longrightarrow \Gamma_R(e),\\
 D_R(I)&=\mathbb E\mu_o(I)-\sum_{x\in B_R}\mathbb E\sum_{t\in I}
          |\mathsf P_{\{t\}}(x,o)|^2=\int_I \Gamma_R(e)\,de .
 \end{split}                                                       \tag{3}
$$
For $\mathcal C=\{e:\widehat{\Pr}(L_0=\infty)=1\}$, one has
$$
 0\le \Gamma_R(e)\le n(e),\qquad \Gamma_R(e)\downarrow n(e)\mathbf1_{\mathcal C}(e)
           \quad(R\to\infty),\qquad
 \Gamma_0(e)=n(e)\ \Longleftrightarrow\ e\in\mathcal C .             \tag{4}
$$
In particular the expected continuous part is exactly the measure $n(e)\mathbf1_{\mathcal C}(e)\,de$. For every fixed $e$ the deleted-column alternative is zero or one.

⟨1⟩1. For fixed $e$ the condition $L_0<\infty$ is equivalent almost surely to solvability of $D_e z=h$ in its domain, by spectral inversion and the absence of a kernel. The solution is unique then, and $w_\eta\to w_\infty$ in norm by the spectral theorem. In the zero-one argument one can use the existence of a solution itself, including on fields with a kernel. It is Borel by the free-row construction in Theorem 3 below, which requires no zero-one fact. Fix all deleted variables except $q_y$. The solutions of all rows except $y$ form an affine set independent of $q_y$ and the domain is unchanged. The pairs $(z_y,(D_ez)_y-q_y z_y-h_y)$ form either the empty set or a complex affine subset of $\mathbb C^2$. The remaining row asks that this subset meet the line $v=-q_y u$ in these coordinates. A singleton away from zero works for at most one value. A line missing zero works except possibly for its parallel direction. Any set containing zero always works. Thus each section is null or conull. Refreshing any finite list preserves the solvability indicator almost surely by Fubini, and the refreshed indicator is independent of the original list. Independence of all cylinders gives independence of itself. Measurability in $e$ follows from the monotone limit defining $L_0$.

⟨1⟩2. The Schur identity is
$$
 G(e+i\eta)\delta_o=w_\eta/(q_o-\zeta_\eta),\qquad
 \Im\zeta_\eta=\eta L_\eta .
$$
Writing $\mathcal P_y(t)=y/[\pi(t^2+y^2)]$, the inside contribution at $x$ is
$$
 A_x(e,\eta)=\frac{\eta}{\pi}\mathbb E|G(e+i\eta)_{xo}|^2
 =\widehat{\mathbb E}
       \frac{|w_\eta(x)|^2}{L_\eta}(p*\mathcal P_{\eta L_\eta})(\Re\zeta_\eta).
                                                                    \tag{5}
$$
The factor after the ratio is bounded by $W$. At finite $L_0$ it tends to $p(e+h^* D_e^{-1}h)$, since $\eta L_\eta\to0$ and the centre has a real limit. At infinite $L_0$ the vectors $w_\eta/\sqrt{L_\eta}$ converge weakly to zero. Indeed the root coordinate vanishes and the deleted spectral restriction to $|D_e|\ge a$ has norm at most $\|h\|/(a\sqrt{L_\eta})$ for each $a>0$. The part of any test vector in $|D_e|<a$ tends to zero as $a\downarrow0$ almost surely by the absence of a kernel. These limits also follow along arbitrary positive heights. Dominated convergence now computes every entry limit in (5). The sum over all sites at positive height equals $\mathbb E\Im G_{oo}/\pi$, tending to $n(e)$ by Lemma 1. Subtract the finitely many inside sites. This proves the pointwise limit.

⟨1⟩3. To identify the limiting entry as a density, let $\omega(dt)=\mathsf P_{dt}(x,o)$ for a fixed sample. It has variation at most one by spectral Cauchy–Schwarz on partitions. For a continuous compact test $\varphi$, integrate
$$
 \int_\mathbb R
 \frac{\eta\,\varphi(e)}{\pi(t-e-i\eta)(u-e+i\eta)}\,de
$$
against $\omega(dt)\overline{\omega(du)}$. The absolute integral is bounded by $\|\varphi\|_\infty$ for all $t,u$ by Cauchy–Schwarz on the two Poisson densities. At $t=u$ it tends to $\varphi(t)$. At distinct points split the line according to which point is nearer. On each part one of the Poisson densities is integrated away from its centre by at least $|t-u|/2$, so the limit is zero. Fubini and dominated convergence, including the field, give precisely the averaged sum of squared atom entries against $\varphi$. On the other hand $A_x\le W$ by (5), so its pointwise limit yields the same measure. This proves (3) on Borel sets.

⟨1⟩4. At finite $L_0$ root averaging of the **total** positive-height column norm gives exactly the Gaussian convolution in (5) without the ratio. Taking the limit gives $n(e)=\widehat{\mathbb E}p(e+h^*D_e^{-1}h)$ in this case. Since $L_0=\|w_\infty\|^2$, monotone convergence proves the decreasing limit in (4). The subtracted term at $R=0$ is strictly positive in this case and vanishes on the infinite branch. Integrating the limit in (4) gives the expected continuous part by projection Parseval and (3). **QED** by ⟨1⟩1–4.

## 3. Continuous lower bounds at a point

At radius $r\ge1$ let $C_r$ be the deleted rows of $D_e$ on $B_r\setminus\{o\}$ with columns in $B_{r+1}\setminus\{o\}$. Write $z_r$ for the least-norm solution $C_r z=h$, $w_r=\delta_o+z_r$, $N_r=\|w_r\|^2$ and
$$
 b_{r,R}=\|\chi_{B_R}w_r\|^2/N_r,\qquad
 f_r=p(e+\Re h^*z_r),\qquad c_{r,R}(e)=\widehat{\mathbb E}f_r b_{r,R}.
$$
Use $f_\infty,b_{\infty,R}$ for the two factors in (1), with their product zero on the infinite branch. For $r\ge\max(4,2R)$ set
$$
 \begin{split}
 a_R&=(2R+1)^2-1,\\
 E_{r,R}&=\frac{16\pi W^2 a_R}r+
   \frac{4\sqrt W}{\lambda}
     \sqrt{\frac{16\pi W a_1}r}\sqrt W(2R+1),\\
 g_{r,R}(e)&=\left[n_r(e)-c_{r,R}(e)-E_{r,R}-10^{10}r^{-1/1250}\right]_+ .
 \end{split}
$$

**Theorem 3.** For every fixed integer $R\ge0$, the functions $g_{r,R}$ are continuous, depend only on finite Gaussian integrals and satisfy at every real $e$
$$
 0\le g_{r,R}(e)\le\Gamma_R(e),\qquad
 \lim_{r\to\infty} g_{r,R}(e)=\Gamma_R(e)
     =\sup_{r\in\mathcal R,\ r\ge\max(4,2R)}g_{r,R}(e)              \tag{6}
$$
for every unbounded set $\mathcal R$ of integers. In particular $\Gamma_R$ is lower semicontinuous. The error in $g$ is one-sided. There is no asserted convergence rate for (6).

⟨1⟩1. The free rows and their errors use the argument of MASS Theorem 2. A vector in the kernel of $C_r^*$, extended by zero, solves every homogeneous deleted equation by range one. At an occupied site of largest first coordinate if that coordinate is nonnegative, the row one step to its right has a single nonzero term. If all first coordinates are negative, take a leftmost site and step left. Both rows avoid the deletion, giving a contradiction since hopping has modulus one on bonds. Thus $z_r=C_r^*(C_r C_r^*)^{-1}h$ exists and varies continuously. By restriction and least-norm orthogonality,
$$
 \langle w_r,w_l\rangle=N_r,\qquad
 \|w_l-w_r\|^2=N_l-N_r\quad(l\ge r).
$$
A bounded sequence of minima therefore converges in norm to a solution of all rows. It belongs to the domain since the diagonal product is square summable by rearrangement and bounded hopping. Conversely any solution bounds the minima by restriction. This proves the measurability used in Theorem 2. At a fixed $e$, $N_r\uparrow L_0$ almost surely. When the limit is infinite, $w_r/\sqrt{N_r}$ tends weakly to zero by testing against each fixed $w_l$, then its closed linear span, which contains the full sequence. Thus $c_{r,R}\to\widehat{\mathbb E} f_\infty b_{\infty,R}$ pointwise by bounded convergence.

⟨1⟩2. Let $Z_{r,R}$ be the squared norm of restriction to $B_R$ on the deleted kernel $\ker C_r$. Then
$$
 \widehat{\mathbb E} Z_{r,R}\le16\pi W a_R/r.                       \tag{7}
$$
For a unit kernel vector $v$ multiply by $\chi=\min(1,(2-2|x|_\infty/r)_+)$ and use $\eta=8/r$. One has $\|(D_e-i\eta)\chi v\|^2=\|[D_e,\chi]v\|^2+\eta^2\|\chi v\|^2\le2\eta^2$ by self-adjointness and hopping row and column sums. Hence at $x\ne o$ in $B_R$, $|v(x)|^2\le2\eta\Im(D_e-i\eta)^{-1}_{xx}$ by applying the inverse row and spectral calculus. Sum before taking the supremum and integrate by site averaging. At finite $L_0$ the difference $w_\infty-w_r$ restricted to the finite columns belongs to the deleted kernel. Its norm on the whole plane is $\sqrt{L_0-N_r}$. By scalar Cauchy–Schwarz,
$$
 \sqrt{b_{\infty,R}}\le
 \sqrt{N_r/L_0}\sqrt{b_{r,R}}+
 \sqrt{1-N_r/L_0}\sqrt{Z_{r,R}},\qquad
 b_{\infty,R}\le b_{r,R}+ Z_{r,R}.
$$

⟨1⟩3. A pointwise version of MASS (24) is needed here. At every deterministic energy with finite branch, for each $x$,
$$
 \widehat{\mathbb E}f_\infty |w_\infty(x)|^2\le n(e)\le W.           \tag{8}
$$
To prove it set $Y=\Im G(e+i\eta)$ and use $Y_{xx}\ge Y_{oo}|Y_{xo}/Y_{oo}|^2$ by positivity. In the conditional integral over $q_o$ put $q_o=\Re\zeta_\eta+t\Im\zeta_\eta$. Then $Y_{oo}\,dq_o/\pi=dt/[\pi(1+t^2)]$ and, by the two Schur columns at opposite heights,
$$
 \frac{Y_{xo}}{Y_{oo}}=
 \frac{(t+i)w_\eta(x)-(t-i)w_{-\eta}(x)}{2i},
 \qquad w_{-\eta}=\delta_o+(D_e+i\eta)^{-1}h .
$$
Both columns tend to $w_\infty$ at finite $L_0$ by spectral inversion. Apply Fatou to the nonnegative conditional integral with the Gaussian density included, then use translation and Lemma 1 on the left. This proves (8) without upgrading an almost-everywhere bound by assumption.

⟨1⟩4. The derivative of $\sqrt p$ has magnitude at most $\sqrt W/\lambda$ by differentiation, and $|h^*(z_\infty-z_r)|\le2\sqrt{Z_{r,1}}\sqrt{L_0-N_r}$ since $h$ has norm two and is supported on $B_1$. Consequently
$$
 (f_\infty-f_r)_+ b_{\infty,R}
 \le(4\sqrt W/\lambda)\sqrt{f_\infty L_0 b_{\infty,R}}\sqrt{Z_{r,1}} .
$$
Here $z_\infty=w_\infty-\delta_o$ and $0\le b_{\infty,R}\le1$. Use Cauchy–Schwarz, (7) and the sum of (8) over $B_R$. The other term $f_r(b_{\infty,R}-b_{r,R})$ costs at most $W Z_{r,R}$. Thus $\widehat{\mathbb E}f_\infty b_{\infty,R}\le c_{r,R}+E_{r,R}$, trivially also on an infinite branch. This and (2) give the one-sided estimate. Continuity of $c_{r,R}$ follows by bounded convergence. Taking the limit by ⟨1⟩1 proves (6) and lower semicontinuity as a supremum of continuous functions. **QED** by ⟨1⟩1–4.

## 4. A whole band from a single column

**Theorem 4.** For every real $e$, $u>0$, $A\ge0$, $t>0$, integer $R\ge0$ and $|E-e|\le Au$,
$$
 0\le n(E)-\Gamma_R(E)
 \le W\widehat{\Pr}\{L_u(e)<t\}
           +\frac{W(2R+1)^2(1+A^2)}{t}.                            \tag{9}
$$
Here $L_u(e)$ is the deleted-column quantity at height $u$ at the **original** energy $e$.

1. If $e\in\mathcal C$, $u\downarrow0$, and $R=R(u)$ satisfies $(2R+1)^2/L_u(e)\to0$ in probability, then $\Gamma_R(E)\to n(e)$ uniformly for $|E-e|\le Au$ at each fixed $A$. This includes every fixed $R$. At such $e$ one has $\Gamma_R(e)=n(e)$ exactly.
2. If $uL_u(e)=\Im\zeta_u(e)$ tends in probability to a strictly positive variable, the same conclusion holds whenever $(2R+1)^2u\to0$. For any $0<\xi<1$ there is $c>0$ such that at all sufficiently large $R$, **every** Borel $I\subset[e-c/(2R+1)^2,e+c/(2R+1)^2]$ satisfies
$$
             D_R(I)\ge (1-\xi)n(e)|I|.                             \tag{10}
$$
3. If $s\mapsto e_s$ is any approaching sequence $e_s\to e$ in the finite branch and $e\in\mathcal C$, then $L_0(e_s)\to\infty$ in probability. In the case of part 2 with $e_s\ne e$, the variables $|e_s-e|L_0(e_s)$ are bounded away from zero in probability, meaning the upper limiting probability below $t$ tends to zero as $t\downarrow0$.

⟨1⟩1. On the common deleted field, $|x-E|^2\le(1+A^2)((x-e)^2+u^2)$ for real spectral parameter $x$. Spectral integration gives $L_0(E)\ge L_u(e)/(1+A^2)$. At finite $L_0(E)$ split the subtracted term in (1) according to $L_u(e)<t$. On this event the cost is at most $W$ per sample, and elsewhere use the comparison and sum (8) at $E$. The infinite branch costs zero in (1). This proves (9). The argument holds separately for each $E$ and the final bound is uniform.

⟨1⟩2. In part 1 take $t=B'(2R+1)^2$ in (9), send $u$ to zero and then $B'$ to infinity. Use continuity of $n$ and positivity in (2). The hypotheses in part 2 imply the convergence in part 1 by convergence in probability to a positive variable and deterministic $(2R+1)^2 u\to0$. For the explicit band choose $d>0$ such that eventually $\widehat{\Pr}(u L_u(e)<d)\le\xi n(e)/(4W)$, possible by the positive limit. Take
$$
 c=\frac{d\,\xi n(e)}{8W},\qquad u=c/(2R+1)^2,\quad A=1,\quad t=d/u .
$$
Then the second term of (9) is $\xi n(e)/4$. Eventually $n(E)\ge (1-\xi/2)n(e)$ on that entire interval. Integrate (9) using (3). This proves (10).

⟨1⟩3. For part 3 use $u=|e_s-e|$, $A=1$ in ⟨1⟩1. The monotone limit at $e$ gives divergence, and comparison with $uL_u(e)/2$ gives the last assertion. **QED** by ⟨1⟩1–3.

**Finite version.** With $Z_m(e)$ the penalised minimum in [CHANNEL Theorem 7](../proofs/CHANNEL.md#2-boundary-values-both-zero-one-tests-and-local-fingerprints), the probability in (9) at $u=1/m$ can be bounded above by $\widehat{\Pr}\{Z_m(e)<25t\}$. Indeed the unrestricted minimum equals $L_{1/m}$ by spectral calculus, with minimiser $D_e(D_e^2+m^{-2})^{-1}h$. Multiplying by $(1-(|x|_\infty-1)/m)_+$ preserves $h$, keeps support in $B_m$ and costs at most $4/m$ in commutator norm. If $a$ is the original vector norm and $b$ the original residual norm times $m$, the new objective is at most $1+a^2+(b+4a)^2\le25(1+a^2+b^2)$. Thus $L_{1/m}\le Z_m\le25 L_{1/m}$. To lower-bound $n(E)$ uniformly or by finite data one can use (2).

**Limit of the result.** At a real divergent branch $uL_u(e)\to0$ in probability. Equation (9) alone does not force any prescribed polynomial relation between the energy width and the escaping radius there. A band of height comparable to its width in (10) can consist in part or entirely of continuous spectral mass. Subtracting a second radius requires another estimate.
