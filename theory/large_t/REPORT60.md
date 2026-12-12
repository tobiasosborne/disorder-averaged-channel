# Report 60. Bulk transport and the plateau in a magnetic field

Rung 4. Research draft for independent review by a different model. A label PROVED here refers to a proof in this report only. No status in the record changes.

## Summary

Write $u=Jt$, $L=JT$, $d=R+1$, $M=1/\sqrt{2\pi}$ and $W=M/\lambda$. The plateau escape $P_R(\infty)$ includes the continuous spectral mass. The working point is $(\alpha,\lambda)=(1/3,1/5)$.

1. **PROVED, bulk time bound (§§2–5).** For every flux and every $\lambda>0$, set $\xi=\min(1,\lambda^2/4096)/(128\cdot10^6)$, $\mathscr R=10^{100}(1+\lambda+\lambda^{-1})^{100}\exp[(8+65536/\lambda+\lambda)^2/\lambda^2]$. For $|u|>1$,
   \[
        m_2(t)\le u^2\min(4,10\mathscr R(\log|u|)^{-\xi}),\qquad
        P_R(t)\le m_2(t)/d^2 .
   \]
   This gives vanishing escape on a sublinear scale, with no spectral-type assumption. The saving is logarithmic, with $\xi=1/13107200000000$ at the working point.
2. **PROVED, lower side (§§8–10).** For $\alpha=\pm1/3$, $0<\lambda\le1/5$, $P_R(\infty)\ge10^{-7}/\max(R,10^6)^2$. For $L\ge L_0''10^{42}$, $L_0''=10^{28}(1+W)^2$, $\bar m_2(T)\ge(10^{-7}/14)\log(L/(L_0''10^{42}))$. This includes an independent proof of the band obstruction using integer quadrature.
3. **PROVED, finite criterion (§§6–7).** For $1/5\le\lambda\le32$ and any flux, a square of radius $n$ passes if $q=10^{12}n^3(\max_{\rm rim}\mathbb E|G_{oy}(E)|^{3/4})^{1/3}\le1/2$ at all real energies. Then $P_R(t),P_R(\infty)\le10^7(n+1)^2 2^{-d/(4(n+1))}$. It passes at $\lambda=32,n=4096$ analytically. At fixed parameters, failure to cover the line by any finite list implies $P_R(\infty)\ge(10^6d)^{-1600}/(20d^2)$ at every radius.
4. **PROVED, obstruction at the working point (§13E–F).** At one $|E_*|\le100$ the tests through radius $m$ miss an interval of radius $\lambda\sqrt{\log(m+1)}/(300m)$. On it a bulk resolvent column reaches the shell $m,m+1$ with norm at least $(10^6m)^{-64}$ and probability at least $(10^6m)^{-40}/2$ simultaneously for $0<\eta\le(10^6m)^{-120}$. A uniform fractional-moment estimate with an isolated critical set and polynomial prefactor as in (13.5) requires length exponent $\nu_1\ge1$.
5. **PROVED, joint limit (§10B and §13D).** At third flux and $R\ge10^{12}$ a finite rule selects rational $\widetilde\lambda_R\in[1/5,32]$ with $|(10^6d)^{1610}P_R(\infty;\widetilde\lambda_R)-1|\le2(10^6d)^{-50}$. Each fixed selection has exponential confinement. No fixed-parameter power law follows.
6. **PROVED implications, applications CONDITIONAL.** Missed spectral weight $\le C_1m^{-\beta}$ in 6C gives $P_R(\infty)\le(2\lceil64(2+\beta)\rceil)^\beta(C_1+10^7)d^{-\beta}$. The periodic hypothesis (13.1) gives (13.2). The density of states is unconditionally positive and Hölder by 12A. Sections 12B–D give separate positive-measure hypotheses for $d^{-1/\nu}$ and $L^{1-1/(2\nu)}$. Even without them a plateau upper power $a\in(0,2)$ implies a pointwise time upper power $2-a$ by (12.4).
7. **REFUTED.** The marker alone cannot beat two (§11, a Gaussian construction with the same clean projections and infinite mean square hopping range). Zero marker does not restore single-port monotonicity (§13B, increase $12/65$ for the angular test and $>10^{-6}$ for a Gaussian closure).
8. **OPEN.** Full plateau mass at the working point, any positive upper plateau exponent there, a lower exponent below two, and any positive power improvement on either side in time. Section 15 gives my odds. **Rerun** `bash theory/large_t/scratch60/run.sh` from the root with NumPy and SymPy. Section 14 gives the checks and saved output. No sampling was used.


## 1. Conventions and basic facts

| Dictionary item | Convention here |
|---|---|
| $H,A$ | Insert the Peierls phases. $K=H/J=-A_\phi+\lambda\operatorname{diag}v$, $\phi=2\pi\alpha$, $\lambda=\sigma/J=1/h>0$. |
| Time and energy | $u=Jt$, $L=JT$, $U(u)=e^{-iuK}$, $G(z)=(K-z)^{-1}$ and $\mathsf P_I=\mathbf1_I(K)$ in hopping units. |
| Marks | The measure $\omega_{xy}(I)=\mathsf P_I(x,y)$ may be complex. $\mu_x=\omega_{xx}$. |
| Norms | $m_2(t)=\sum_x \lvert x\rvert_2^2p_t(x)$, $p_t(x)=\mathbb E\lvert U(Jt)_{xo}\rvert^2$. The box $B_R$ uses sup distance and $d=R+1$. $\lVert\cdot\rVert$ denotes operator or vector norm. $\mathcal T(B)=\mathbb E B_{oo}$ on covariant operators and $\lVert B\rVert_2^2=\mathcal T(B^*B)$. |

In the Landau gauge the forward horizontal and vertical matrix entries of $A_\phi$ at $x$ are $1,e^{i\phi x_1}$, the reverse entries are their conjugates. The $v_x$ are independent standard real Gaussians with density $\rho(v)=M e^{-v^2/2}$, $M=(2\pi)^{-1/2}$. The channel is $\Phi_t(\varrho)=\mathbb E[U(Jt)\varrho U(Jt)^*]$. Bars denote ordinary averages from time zero. We use $\Im G=(G-G^*)/(2i)$ and inner products linear in the second argument. Radii are nonnegative integers unless otherwise specified.

**1A. PROVED.** For Borel $I$ define a positive escape measure by
\[
 D_R(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_R}\mathbb E\sum_{E\in I}|\omega_{xo}(\{E\})|^2 .
\]
Then $D_R(\mathbb R)=P_R(\infty)=\lim_{T\to\infty}\bar P_R(T)$, with $P_R(t)=1-\sum_{x\in B_R}p_t(x)$. The limiting mass as $R\to\infty$ is $\mathcal T(\mathsf P_{\rm c})$, where $\mathsf P_{\rm c}$ is the continuous spectral projection. Its vanishing is equivalent to pure point type almost surely. For any fixed Borel set, or one determined by the other potentials, conditional on those potentials,
\[
 \mathbb E_{v_x}\mu_x(I)\le W|I|,\qquad W=M/\lambda .
\]

⟨1⟩1. **Domains and limits.** The real diagonal is self-adjoint on its multiplication domain with the finite vectors as a core by truncation. The hopping is a bounded self-adjoint perturbation of norm at most four by row and column sums. Open restrictions extended by the exterior diagonal eventually agree on each core vector. Applying the resolvent identity on the dense image of that core under $K-z$ and using $\|G(z)\|\le1/|\Im z|$ proves strong resolvent convergence. The resolvent algebra approximates continuous functions vanishing at infinity. Scalar site measures therefore converge weakly since the total masses are fixed, including for any fixed finite vector. Polarisation gives convergence for the complex matrix measures. Spectral entries are measurable by continuous approximation and the monotone class theorem.

⟨1⟩2. **Plateau.** Cauchy–Schwarz on partitions gives $\|\omega_{xy}\|_{\rm TV}\le1$. In its product with the conjugate measure the ordinary time kernel converges boundedly to the indicator of equal energies. Fubini and dominated convergence give the atomic sum (over at most countably many nonzero terms) at each site. In particular $\Pi_{xo}=\lim_{T\to\infty}\bar p_T(x)=\mathbb E\sum_E|\omega_{xo}(\{E\})|^2$. The same proof works with inputs filtered by $\mathsf P_I$. Summing the atomic terms over all sites gives $\mathcal T(\mathsf P_I\mathsf P_{\rm pp})$ by the projection identity and Tonelli. Thus $D_R$ adds the continuous mass on $I$ to the exterior atomic sum. A zero mean continuous mass at the origin gives zero continuous projection on every site almost surely by positivity, translation and countability.

⟨1⟩3. **Averaging.** Schur elimination at $x$ gives $G_{xx}(z)=(\lambda v_x-\zeta)^{-1}$ where $\zeta$ is independent of $v_x$ and $\Im\zeta\ge\Im z>0$ by positivity of the imaginary part of the complementary resolvent. Integrating $\Im G_{xx}/\pi$ costs at most $W$ by the Poisson integral. Test against nonnegative continuous functions of compact support and let the height decrease to zero. The Poisson kernels are an approximate identity of mass one, so bounded convergence and regularity of measures give the Borel statement. This argument also applies on every finite restriction and deletes deterministic null sets from all site measures almost surely.

⟨1⟩4. **Covariance.** The shifts $|x\rangle\mapsto e^{i\phi a_1x_2}|x+a\rangle$ translate the disorder and preserve the hopping. For bounded covariant operators $B,C$, translating the intermediate site to zero in $\mathbb E\sum_x B_{ox}C_{xo}$ cancels the phases and proves cyclicity of $\mathcal T$. The sum is absolutely integrable by Cauchy–Schwarz. This gives both left and right multiplication bounds by the uniform operator norm in $\|\cdot\|_2$. For nonnegative covariant transports the mean sent from the origin equals the mean received by the same translation and Tonelli.

**1B. PROVED.** For $B>4$ one has $\mathbb E\mu_y(\{|E|>B\})\le2e^{-(B-4)^2/(2\lambda^2)}$. At real time $u$ the sum of absolute contributions from hopping paths of length at least $m$ to a column of $U(u)$ is at most $\sum_{j\ge m}(4|u|)^j/j!\le e^{4e|u|-m}$.

⟨1⟩1. Expand in the bounded hopping in the interaction picture with respect to the real diagonal. Between hops each step carries only diagonal phases of modulus one. Iteration of Duhamel gives the bound since there are at most $4^j$ paths, the ordered simplex has volume $|u|^j/j!$ and the remainder goes to zero by the same norm estimate. The last inequality follows by inserting $e^{j-m}$. This works on every open restriction and on the plane, with no bound on the Gaussian diagonal.

⟨1⟩2. For real $a'>0$ the expected diagonal of $e^{\pm a'K}$ in an open finite square is bounded by $\exp(4a'+\lambda^2(a')^2/2)$. Expand in hopping between diagonal exponentials. At each path, Gaussian integration of the residence times costs $\exp(\lambda^2\sum l_x^2/2)\le\exp(\lambda^2(a')^2/2)$ by independence and $\sum l_x=a'$, and absolute hopping sums cost $\sum(4a')^j/j!$. Thus all interchanges are absolutely bounded. Truncate the exponential test and use weak convergence, then monotone convergence, to obtain the same bound in the plane. Taking $a'=(B-4)/\lambda^2$ and both signs gives the stated cost.

## 2. A bulk velocity estimate at selected scales

The next four sections concern the *whole bulk spectrum*. We use a positive spectral measure of the current to find a scale with little change of velocity. The incoming and outgoing resolvents then give almost the same current form. A one-site change forces this form to be nearly scalar on a resolvent column. Two position tests will keep that scalar from depending strongly on a finite region of the field. The last step uses two-dimensional Gaussian averaging to control the remaining conditional mean.

Fix one coordinate $X$, put $C=i[K,X]$, and for $s>0$ define
\[
 V_s=\int_{\mathbb R} U(r)^* C U(r)\frac{e^{-|r|/s}}{2s}\,dr,\qquad
 q_s=\mathcal T(CV_s).
\]
Here $\|C\|\le2$, $\|C\|_2^2=2$, and the strong integral defines a self-adjoint operator of norm at most two. For $z=E+i\eta$, $0<\eta\le1$, put
\[
 G_+=G(z),\quad G_-=G_+^*,\quad R_\pm^{\,g}=\sqrt\eta\,G_\pm,\quad
 A'=\Im G_+=(R_\pm^{\,g})^* R_\pm^{\,g},\quad
 B^\pm=(R_\pm^{\,g})^* C R_\pm^{\,g},\quad D_x=A'_{xx},\quad
 b_x=B^+_{xx}/D_x .
\]
The superscript $g$ distinguishes the two scaled resolvents from spatial radii. All $D_x>0$, $|b_x|\le2$. Fix $B\ge1$. Write $\int_B$ for expectation and integration over $[-B,B]$ with $dE/\pi$, and $\int_{\rm all}$ for the whole line in this convention. Thus $\int_B 1\le B$ and $\int_{\rm all}D_x=1$, the latter even before expectation. For random vectors write $\|w\|_{[B]}=(\int_B\|w\|^2)^{1/2}$ and use $[{\rm all}]$ for the full energy line. All estimates below are uniform in the flux.

**2A. PROVED.** $q_s$ is nonnegative, nonincreasing and at most two. At $u=Jt\ne0$ the coordinate second moment divided by $u^2$ is at most $5q_{|u|}$. For $t'=1/\eta\ge2s$ and either sign, put
\[
 e_s=32\sqrt{s\eta}+2\sqrt{q_s-q_{t'}} .
\]
Then
\[
 \begin{split}
 \|[V_s,R_\pm^{\,g}]\delta_x\|_{[{\rm all}]}&\le2\sqrt{q_s-q_{t'}},\\
 \int_{\rm all} |(B^\pm-A' V_s)_{yx}|&\le e_s,\qquad
 \sqrt\eta\,\|(B^\pm-A' V_s)\delta_x\|_{[{\rm all}]}\le e_s .       \tag{2.1}
 \end{split}
\]

⟨1⟩1. **Spectral actions.** Complete the bounded covariant kernels in the trace Hilbert norm of §1. Left and right spectral multiplications by $K$ give commuting projection measures. On bounded kernels countable additivity follows from column convergence on the left by dominated convergence and by adjunction on the right, and extends by density. Take their joint measure on $C$, of mass two, and write $\omega$ for the left energy minus the right one. The multiplier of $V_s$ on $C$ is $a_s(\omega)=1/(1+s^2\omega^2)$ by the exponential integral. This gives the claims about $q_s$ since $q_s$ integrates $a_s$. Conjugating $K$ by $e^{i\theta X}$ changes only its bounded hopping, differentiably in norm. Duhamel differentiation gives $U(u)^*[X,U(u)]=\int_0^u U(r)^* C U(r)\,dr$ as a bounded extension, with equality of site entries. Its squared trace norm of order two after dividing by $u$ is the coordinate moment divided by $u^2$. The spectral integrand is $\operatorname{sinc}^2(u\omega/2)\le\min(1,4/(u\omega)^2)\le5a_{|u|}$. In particular the elementary bound without the multiplier comparison is $2u^2$ per coordinate. We use $\operatorname{sinc}(x)=\sin(x)/x$ with value one at zero throughout.

⟨1⟩2. **Commutation cost.** The energy integral of the squared difference of the two scalar scaled resolvents at spectral values separated by $\omega$ is $2\omega^2/(4\eta^2+\omega^2)$. Indeed each squared norm integrates to one, and integrating the cross term by closing the contour in the upper half-plane gives real part $4\eta^2/(4\eta^2+\omega^2)$ for either sign. Multiply by $a_s^2$. The result is at most $4(a_s-a_{t'})$, using $1-s^2\eta^2\ge3/4$ in
\[
 a_s-a_{t'}=(1-s^2\eta^2)a_s\,\omega^2/(\eta^2+\omega^2).
\]
Tonelli and covariance give the first line of (2.1).

⟨1⟩3. **A bounded primitive.** In forms on the multiplication domain, $C-V_s=i[K,Y_s]$ with
\[
 Y_s=-\int_{\mathbb R}\int_0^r U(l)^* C U(l)\,dl\,\frac{e^{-|r|/s}}{2s}dr,\qquad
 \|Y_s\|\le2s .
\]
Differentiate between domain vectors, integrate in $l$, then use the integrable bound proportional to $|r|$ for the forms. In particular with $R'=R_\pm^{\,g}$,
\[
           \sqrt\eta\,\|(R')^*(C-V_s)R'\delta_x\|_{[{\rm all}]}\le4s\eta .
                                                                    \tag{2.2}
\]
Indeed $\|(K-E)R'\|\le\sqrt\eta$ and $\int_{\mathbb R}\|R'\|_2^2dE/\pi=1$. In the two terms of the form move $K-E$ respectively to the left and right resolvent. Use the operator norm bound on the differentiated resolvent and the trace Hilbert norm on the other one, with 1A for multiplication on either side. The products here are covariant at fixed energy, so the trace Hilbert norm equals the root mean square on any fixed column. This proves (2.2) without a factor depending on the energy integration length.

⟨1⟩4. **Entry bound, also with a slow phase.** For $w_x=R'\delta_x$ and $L_k=e^{ik\eta X}$, $k=0,1,2$,
\[
 \int_{\rm all}|\langle w_y,L_k(C-V_s)w_x\rangle|\le32\sqrt{s\eta}.   \tag{2.3}
\]
Split both vectors with $\mathbf1_{\{|K-E|\le1/s\}}$. The outside norm in $[{\rm all}]$ is at most $\sqrt{s\eta}$ by the integral of the Cauchy tail, and the inside norm after $K-E$ is at most $\sqrt{\eta/s}$ by integrating $\eta t^2/(\pi(t^2+\eta^2))$ for $|t|\le1/s$ in the scalar spectral measure. Dropping both outsides costs at most $8\sqrt{s\eta}$ by Cauchy–Schwarz and $\|C-V_s\|\le4$. On the inside use step 3's primitive, moving $K-E$ to the two vectors. Passing $L_k$ costs a commutator of norm at most $2k\eta$ since only two bonds change. The total additional cost is at most $4s\sqrt{\eta/s}+4ks\eta$. The diagonal phases preserve the domain. This proves (2.3). With $k=0$, commute $V_s$ past the right scaled resolvent using step 2. In the entry estimate use Cauchy–Schwarz and $\|w_y\|_{[{\rm all}]}=1$, in the column estimate use (2.2) and $\sqrt\eta\|(R')^*\|\le1$. This gives the second line of (2.1).

**2B. PROVED.** Fix $0<\mu\le1$ and define
\[
 d_0=\frac{\mu^2}{10^5 B},\quad L_0=\frac{10^3(1+\lambda)}{\mu},\quad
 H_0=\frac{10^5(1+BW)}{\mu^2},\quad q_0=\lambda^2/(L_0+\lambda),\quad
 T_0'=1+H_0^2+1/(q_0d_0),\quad
 e_0(\mu)=\left(\frac{\mu}{400T_0'}\right)^2 .
\]
Dependence on $B,\lambda$ is understood. Write $\Delta=B^+-B^-$. Suppose for every $x,y$ that $\int_B|\Delta_{xy}|\le e_0(\mu)$ and $\sqrt\eta\|\Delta\delta_x\|_{[B]}\le e_0(\mu)$. Then
\[
 \int_B |B^+_{yx}-b_x A'_{yx}|\le\mu,\qquad
 \sqrt\eta\,\|(B^+-b_x A')\delta_x\|_{[B]}\le\mu .                   \tag{2.4}
\]
Both bounds are independent of the height in their constants.

⟨1⟩1. **Keep the resonances.** Condition on the other potentials at fixed $E$. Write $g=(G_+)_{xx}=(\theta-a-i\beta)^{-1}$, $\theta=\lambda v_x$, $\beta\ge\eta$, $a,\beta$ independent of $\theta$. Retain
\[
 |\theta|\le L_0,\qquad D_x\ge d_0,\qquad |(\theta-a)/\beta|\le H_0 .
\]
The discarded $\int_B D_x$ is bounded by
$\lambda^2/L_0^2+B d_0+2BW/H_0<\mu^2/10^4$. For the first term use the full energy integral before Chebyshev, for the last integrate the Poisson tail with the density bound. Since $|B^\pm_{xy}|\le2\sqrt{D_xD_y}$, $|A'_{xy}|\le\sqrt{D_xD_y}$, discarding costs at most $4\mu/100$ in the entry bound. The same cost holds in the scaled column norm by $\sqrt\eta\,\|(B^+-b_x A')\delta_x\|\le4\sqrt{D_x}$.

⟨1⟩2. **An adapted change at one site.** On the retained set change $\theta$ to $\theta+q$ with $q=\min(\beta,q_0)$, writing primes for the changed matrices. This translation at fixed energy and exterior has Jacobian one. Integrals of nonnegative primed functions restricted to the retained set are at most five times the unrestricted original integrals by the Gaussian density ratio, since $(2L_0 q+q^2)/(2\lambda^2)\le3/2$. Also $|1+qg|\le2$, $1/(qD_x)\le T_0'$ by considering the two choices of $q$. The inverse update gives
\[
 R_+^{g\,\prime}\delta_y=R_+^{\,g}\delta_y-
   \frac{q(G_+)_{xy}}{1+qg} R_+^{\,g}\delta_x
\]
and the minus formula uses $G_-,\bar g$. In particular $q|(G_-)_{xy}|\sqrt{D_x}\le2(\sqrt{D_y'}+\sqrt{D_y})$. Subtracting the two updated forms at entry $xy$ gives the identity
\[
 2iq(D_x B^+_{xy}-A'_{xy} B^+_{xx})=
 |1+qg|^2\Delta'_{xy}-(1+q\bar g)\Delta_{xy}+q(G_-)_{xy}\Delta_{xx}.
                                                                    \tag{2.5}
\]
Here $A'$ denotes the original imaginary part. Multiplying the updated plus form by $|1+qg|^2$ gives $(1+qg)B^+_{xy}-q(G_+)_{xy}B^+_{xx}$. For the minus form one gets $(1+q\bar g)B^-_{xy}-q(G_-)_{xy}B^-_{xx}$. Substitute $B^-=B^+-\Delta$ before subtracting.

⟨1⟩3. Divide by $2qD_x$. In integrated absolute value the last term costs at most $2T_0'(1+\sqrt5)\sqrt{e_0(\mu)}$ by the entry estimate of step 2 and $|\Delta_{xx}|^2/D_x\le4|\Delta_{xx}|$. The first two together cost at most $11T_0'e_0(\mu)$. For the full row in scaled integrated square norm the first two cost at most $(2\sqrt5+1)T_0'e_0(\mu)$ by the same change of measure. The last row has scaled norm pointwise $|\Delta_{xx}|/(2\sqrt{D_x})$, since the row of $\sqrt\eta G_-$ has norm $\sqrt{D_x}$. Thus its integrated square norm after taking the root is at most $\sqrt{e_0(\mu)}$. Both totals including discards are below $\mu$. Taking adjoints proves (2.4).


**2C. PROVED.** For $0<\delta\le1$ let
\[
 H_1'=10^6/\delta^2,\quad \mu=\delta/(10^4 H_1'),\quad
 e_*=e_0(\mu),\quad F'=10^6/e_*^2,\quad
 J'=\lceil 10^4/e_*^2\rceil,\quad T_*(B,\lambda,\delta)=(F')^{J'} .
\]
There are $1\le s<t'=1/\eta\le T_*$ with $s\eta=1/F'$, $2e_s\le e_*$, for which (2.4) holds and, putting
$w=R_+^{\,g}\delta_o$, $D=D_o$, $b=b_o$, $r_k=\langle w,L_k w\rangle/D$,
\[
                 \int_B D\,|(2-ikb)r_k-2|\le\delta,\qquad k=1,2.   \tag{2.6}
\]

⟨1⟩1. **Select the scale.** Take $s=(F')^j,t'=F's$ for $0\le j<J'$. The sum of the drops $q_s-q_{t'}$ is at most two, so some drop is at most $e_*^2/2500$. Then $e_s\le(32/1000+2/50)e_*$. Subtract the two estimates through the same $A'V_s$ in (2.1) to obtain the hypotheses of 2B.

⟨1⟩2. **Remove the left resolvent.** For $v=(V_s-b)w$, equations (2.2) and (2.4) give
$\sqrt\eta\,\|(R_+^{\,g})^*v\|_{[B]}\le\mu+4s\eta$.
On $|K-E|\le H_1'\eta$ the multiplier of $\sqrt\eta(R_+^{\,g})^*$ has modulus at least $1/\sqrt{1+(H_1')^2}$. The inside part of $v$ thus has norm in $[B]$ at most $2H_1'(\mu+4s\eta)$. For the outside use
\[
 v=R_+^{\,g}V_s\delta_o-b R_+^{\,g}\delta_o+[V_s,R_+^{\,g}]\delta_o .
\]
The two input vectors $V_s\delta_o,\delta_o$ are independent of the integration energy. The squared Cauchy-resolvent norm beyond $H_1'\eta$ integrates to at most $1/H_1'$ times the squared input norm by the spectral theorem. Using $|b|\le2$, (2.1) and step 1 gives
\[
 \|v\|_{[B]}\le2H_1'(\mu+4/F')+4/\sqrt{H_1'}+2e_*/50\le\delta/100 .
\]

⟨1⟩3. **Two position tests.** Since $(K-E)w=\sqrt\eta\,\delta_o+i\eta w$ and $L_k\delta_o=\delta_o$,
\[
 \langle w,i[K,L_k]w\rangle=2\eta D(r_k-1).
\]
Here the root terms give $-2\eta D$ because $\Im w_o=\sqrt\eta D$. The two affected bonds and $|e^{it}-1-it|\le t^2/2$ give
$\|i[K,L_k]-ik\eta L_k C\|\le k^2\eta^2$.
Divide the identity by $\eta$, replace $C$ by $V_s$ by (2.3), then $V_s w$ by $bw$ by step 2. Cauchy–Schwarz and $\|w\|_{[B]}\le1$ bound the left side in (2.6) by
$k^2\eta+k(32\sqrt{s\eta}+\delta/100)\le\delta$.

## 3. Dependence on a finite set of potentials

The outgoing column ratios are independent of the root potential. Integrating out this potential gives a bounded density, which could be very small depending on the exterior. Averaging the four neighbours gives a uniform lower bound on the probability of a useful density. This allows interpolation in at most five variables no matter how large a square is to be removed.

**3A. PROVED.** Let $N\ge2$ be an integer, $n=(2N+1)^2-1$, $0<\gamma\le1$. With $B,W$ as above set
\[
 \begin{split}
 K_1&=\max(1,\pi W),\quad L_1=100(1+\lambda)(n+1) B K_1/\gamma,\\
 p_0&=\gamma/(100(n+1) B K_1),\qquad \theta_0=\gamma/(10n B K_1),\\
 \mathcal L_j(p)&=(j+1)\left(8(j+1)(1+L_1 W)/p\right)^j,\qquad
 \mathcal H_j(p)=\mathcal L_j(p/32)^5,\\
 l_0&=1/(2\mathcal H_2(p_0)),\quad
 l_1=l_0(\theta_0/32)^2,\quad h_1=l_1^2\theta_0^6/(10^{10}\mathcal H_4(p_0)),\\
 w_*&=W\min(1,\lambda/(1+2^{16}/\lambda))
                \exp[-(B+2^{16}/\lambda+\lambda)^2/(2\lambda^2)],\\
 \delta_*&=p_0 h_1\min(1,w_*)/100 .
 \end{split}                                                       \tag{3.1}
\]
If (2.6) holds with $\delta=\delta_*$, there is a real measurable $b_{\rm out}$, $|b_{\rm out}|\le2$, depending only on $E$ and the potentials outside $B_N$, such that
\[
                           \int_B D\,|b-b_{\rm out}|\le\gamma .       \tag{3.2}
\]

⟨1⟩1. **The four neighbours.** By root Schur elimination, $w$ is a scalar times the column with coordinate one at $o$ and the root-deleted resolvent applied to the hopping source on the other sites. Thus $b,r_1,r_2$ are independent of $\lambda v_o$. Let $w_0=\mathbb E_{v_o}D$. We have $0<w_0\le\pi W\le K_1$ by the Poisson formula. At each fixed $E\in[-B,B]$ and all fixed potentials beyond the root and its four neighbours, we claim that $w_0\ge w_*$ with probability at least $1/2$ over these neighbours.

⟨2⟩1. Condition also on the four centred differences of their site energies $\lambda v_x$ from their common arithmetic mean $t$. By orthogonality for independent equal-variance Gaussians, $t$ is still centred Gaussian of variance $\lambda^2/4$. Schur elimination of the rest of the root-deleted lattice gives on these four sites a resolvent $(tI-Z)^{-1}$ with $\Im Z\ge\eta I$ independent of $t$. For the hopping source $c$ of squared norm four the root denominator is $\lambda v_o-(E+i\eta+f(t))$ with $f(t)=c^*(tI-Z)^{-1}c$.

⟨2⟩2. In the lower half-plane $f$ has positive imaginary part. The positive harmonic function $\Re\sqrt{-if}$ (principal square root) is at least $\sqrt{|f|}/\sqrt2$ and has value at most $2/\sqrt\lambda$ at $-i\lambda$ by the inverse norm bound. Its boundary integral against $\lambda/(\pi(t^2+\lambda^2))$ is at most that value. Indeed map the disk to the lower half-plane by $-i\lambda(1+z)/(1-z)$, apply the circle mean identity, then Fatou's lemma as the radius increases to one. The boundary change of variables gives that density, and the real line values are continuous at fixed height. Thus $\int_{-\lambda}^{\lambda}\sqrt{|f(t)|}\,dt\le4\sqrt2\pi\sqrt\lambda$. Chebyshev gives $\Pr(|t|>\lambda)\le1/4$. Since the density of $t$ is at most $1/\lambda$, the probability that $|t|\le\lambda$ and $|f|>2^{16}/\lambda$ is at most $4\sqrt2\pi/256<1/4$.

⟨2⟩3. On the remaining set write $a+i\beta=E+i\eta+f$. Then $|a|\le B+2^{16}/\lambda$, $0<\beta\le1+2^{16}/\lambda$. In the root integral of $\beta/((\lambda v_o-a)^2+\beta^2)$ restrict to $|\lambda v_o-a|\le\min(\lambda,\beta)$. The integrand is at least $1/(2\beta)$ and the Gaussian density of the site energy is at least $W\exp[-(B+2^{16}/\lambda+\lambda)^2/(2\lambda^2)]$ there. This proves the claim.

⟨1⟩2. **One block.** For each nonroot site $j$ in $B_N$ take the block formed by $j$ and the four neighbours of $o$, of size $m=4$ or $5$. Fix $E$ and all other variables except the root. In these $m$ variables the column of step 1 with coordinate one at the root, times a nonvanishing complex scalar, is a vector $f_1$ polynomial of degree at most one in *each* variable. Indeed eliminate the complement in the root-deleted lattice first. The finite Schur matrix on the block has strictly negative imaginary part, and each variable occurs only on its diagonal. Multiply by its determinant, use cofactors for the interior solution and a fixed bounded linear extension for the complement, since the source is supported in the block. The root entry of $f_1$ is this nonzero determinant. Consequently
\[
 Q=\|f_1\|^2,\quad P=\langle f_1,Cf_1\rangle,\quad P_k=\langle f_1,L_k f_1\rangle
\]
are polynomials of degree at most two in each real variable, $b=P/Q,\ r_k=P_k/Q$. Normalise all three types of polynomials by the same positive constant so that $\max_{[-L_1,L_1]^m}Q=1$ (rescale $f_1$ as well). These operations are measurable by continuity and a countable dense set.

⟨1⟩3. **Polynomial estimate on the cube.** If a polynomial of separate degree $\le j'$, $j'=2,4$, has modulus $\le h_0$ on a subset of the cube of Gaussian product probability at least $p>0$, then its cube supremum is at most $\mathcal H_{j'}(p)h_0$. In one variable choose $j'+1$ points of the subset separated by at least $p/(4(j'+1)W)$, possible because each deletion removes mass at most $p/(2(j'+1))$. Lagrange interpolation has coefficient sum at most $\mathcal L_{j'}(p)$ there, using distances at most $2L_1$ in the numerators. In more variables the set of base points with fibre probability $\ge p/2$ has probability at least $p/2$ by Fubini. Extend along those fibres and repeat in the remaining variables for each fixed last coordinate. Since $m\le5$ this gives the displayed larger bound. In particular $Q<l_0$ has probability at most $p_0$ within the cube.

⟨1⟩4. **Extend the two identities.** Call the cube points satisfying $|(2-ikb)r_k-2|\le h_1$ for both $k$ good. If their block probability is below $p_0$, the block mean of $w_0\sum_{k=1,2}|(2-ikb)r_k-2|$ is at least $w_* h_1/4$. Indeed step 1 also holds when we integrate an extra independent variable $j$, the cube complement costs at most $5\lambda^2/L_1^2$, and $1/2-5\lambda^2/L_1^2-p_0\ge1/4$. By (2.6) the measure of such exceptional choices of energy and the other potentials under $dE/\pi$ and their *unweighted* product law is therefore at most $8\delta_*/(w_* h_1)\le p_0$. Elsewhere step 3 applied to $(2Q-ikP)P_k-2Q^2$ bounds each modulus throughout the cube by $l_1^2\theta_0^6/10^{10}$. Hence wherever $Q\ge l_1$ in that cube,
\[
              |r_k-(1-ikb/2)^{-1}|\le\theta_0^6/10^{10}.             \tag{3.3}
\]


⟨1⟩5. **One-coordinate oscillation.** On any coordinate segment with both endpoint $Q$'s at least $l_0$, the endpoint values of $b$ differ by at most $\theta_0$. Suppose otherwise. The endpoint vectors $f_0,f_1$ of the polynomial column have norms at least $\sqrt{l_0}$. Their unit normalisations $u_0,u_1$ satisfy $\|u_0+u_1\|>\theta_0/4$ since the $C$ expectations differ by more than $\theta_0$ and $\|C\|\le2$. At fraction $v$ along the segment the vector is $c_1u_0+c_2u_1$ with $c_1=(1-v)\|f_0\|$, $c_2=v\|f_1\|$. Its squared norm is
$(c_1-c_2)^2+c_1 c_2\|u_0+u_1\|^2\ge(c_1+c_2)^2\|u_0+u_1\|^2/4\ge l_1$.
Choose four points there with successive $b$ values separated by at least $\theta_0/3$ by continuity. The evaluation matrix of $1,b,r_1,r_2$ has determinant zero since after multiplication by the row denominators the four columns are evaluations of quadratics. Replacing the last two columns by the functions in (3.3) changes the determinant by at most $96\theta_0^6/10^{10}$ by the permutation expansion and the bounds $1,2,1,1$. Yet the resulting determinant has modulus at least
\[
                     \frac{(\theta_0/3)^6}{8\cdot 4^4}.
\]
Indeed multiply each row by $(1-ib/2)(1-ib)$ of modulus at most $\sqrt{10}<4$. The new columns have polynomial degrees $2,3,1,1$, with the two leading high coefficients both $-1/2$ and the two linear polynomials $1-ib,1-ib/2$ of coefficient determinant $i/2$ in the basis $1,b$. Thus the coefficient determinant has modulus $1/8$.

The other factor is the Vandermonde determinant. Since $96/10^{10}<1/(8\cdot4^4\cdot3^6)$, this is a contradiction.

⟨1⟩6. **Replace all variables.** Take $b_{\rm out}$ to be the unweighted Gaussian mean of $b$ over the $n$ nonroot variables. Compare the original field with an independent copy on these sites, replacing one variable at a time. Apply steps 2–5 to the block for the variable being changed. Both endpoint fields at each stage have the original product law, though the two endpoints share all the other variables. The exceptional set of step 4, failure of either endpoint to be in its cube and either small $Q$ event inside a cube together cost at most $p_0+10 B\lambda^2/L_1^2+2Bp_0$ in unweighted integrated measure per change. On success the change is at most $\theta_0$, and elsewhere at most four. The original root weight may depend on all these variables. Integrate the root first, bound its resulting weight by $K_1$ throughout, and apply Jensen's inequality for the copy. Thus
\[
 \int_B D\,|b-b_{\rm out}|
 \le n K_1\left[B\theta_0+4\big(p_0+10 B\lambda^2/L_1^2+2Bp_0\big)\right]\le\gamma .
\]
This choice of the function has no dependence on the original variables in the box.

## 4. Averaging a resolvent over a square, uniformly down to height zero

**4A. PROVED.** Put
\[
 a=\min(1,\lambda^2/2^{12}),\qquad \kappa=a/64,\qquad
 C_{\rm ext}=10^6/a^2 .
\]
For $N\ge8$, $|x|_\infty,|y|_\infty\le1$, any real $E$, any $\eta>0$ and almost every fixed exterior, the conditional Gaussian average over $B_N$ satisfies
\[
 \left|\mathbb E_{B_N}\big[G_+(x,y)-G_+^{B_N}(x,y)\big]\right|
                  \le C_{\rm ext} (N+1)^{-\kappa}.                 \tag{4.1}
\]
The superscript $B_N$ means open restriction. The bound also holds for $G_-$ and for $A'$. In particular
\[
 \left|\mathbb E_{B_N}(C A')_{oo}\right|\le 2 C_{\rm ext}(N+1)^{-\kappa}.
                                                                    \tag{4.2}
\]
This is an estimate on a conditional first moment of a complex entry. It does not bound the first moment of its modulus.

⟨1⟩1. **Gaussian contour change.** At radius $r=|x|_\infty\le N$ move the integration variable $\lambda v_x$ down by $i a/(1+r)$, leaving the exterior unchanged. The two inverses exist on all intermediate contours and are bounded by $1/\eta$ since the negative imaginary part of the denominator is at least $\eta$ and the same lower norm bound holds for the adjoint. Analyticity follows by the bounded inverse update. Integrate one coordinate at a time around rectangles, with the vertical sides vanishing by Gaussian decay at fixed $\eta$. Fubini applies since there are finitely many shifts. Taking absolute values of the new densities costs
\[
 \exp\left(\frac{a^2}{2\lambda^2}
       \bigg[1+\sum_{r=1}^N\frac{8r}{(1+r)^2}\bigg]\right)
 \le 2(N+1)^{4a^2/\lambda^2}.
\]
Here $r/(1+r)^2\le\log(1+1/r)$ and $a/\lambda^2\le2^{-12}$.

⟨1⟩2. **Weighted inverse.** Write $D'$ for the positive diagonal with entries $\eta+a/(1+r)$ inside the square and $\eta$ elsewhere, and $\mathcal G$ for either shifted inverse. The inverse denominator normalised on both sides by $(D')^{-1/2}$ has imaginary part $-1$ and inverse norm at most one by the same domain argument (its diagonal is real up to $-i$ and the rescaled hopping is bounded at fixed height). Let $f(x)=(1+\min(r,N))^{a/32}$. Conjugate the denominator by $f$ or $f^{-1}$ before this normalisation. On an edge between radii $r,r+1$ with $r<N$, each link changes in modulus of the difference by at most $2(a/32)/(1+r)$ by the exponential bound. The normalised change is at most $4/32$ since both absorbing weights are at least $a/(2+r)$. Elsewhere it vanishes. The row and column sums are at most $1/2$, so inversion by geometric series gives
\[
          \|(D')^{1/2} f^{\pm1}\mathcal G f^{\mp1}(D')^{1/2}\|\le2 .
\]
In particular a column from a site of radius at most one, restricted to radii $\ge N/3$ inside the square, has norm at most
$2\sqrt{2(N+1)}\,a^{-1}(6/(N+1))^{a/32}$. For a row use the opposite conjugation. No condition on the exterior diagonal beyond self-adjointness is needed.

⟨1⟩3. **Boundary comparison.** Let $\chi$ be one through radius $N/2$, zero from $3N/4$ on, linear between, and view it as a map from the square to the plane. Subtract the products of the two denominators with $\chi$ between them in the two possible orders. The resulting difference of hopping terms has norm at most $16/N$ by row and column sums and is supported at both ends within the square at radii $\ge N/3$. Indeed a nonzero edge has smaller radius $>N/2-1\ge N/3$. Multiplying by the two shifted resolvents gives the desired entry difference up to sign. Thus before the density cost its modulus is at most
\[
       \frac{128(N+1)}{N a^2}\left(\frac6{N+1}\right)^{a/16}.
\]
With step 1 this is bounded by the right side of (4.1), since $a/16-4a^2/\lambda^2\ge a/64$. Adjoint and linear combination give the other estimates. Inversion $x\mapsto-x$ preserves the centred square and the displayed gauge, reverses $C$ and preserves the disorder law. The mean open-square entry $(C A'^{B_N})_{oo}$ is therefore zero. There are two terms of modulus-one coefficient in its row, giving (4.2).

## 5. Effective absence of ballistic bulk transport

**5A. PROVED.** At *every* flux and every positive Gaussian coupling on the plane, set
\[
 \mathscr R=10^{100}(1+\lambda+\lambda^{-1})^{100}
      \exp[(8+2^{16}/\lambda+\lambda)^2/\lambda^2],\qquad
 \xi=\kappa/(2\cdot10^6),\qquad
 \epsilon_u=\mathscr R\,(\log |u|)^{-\xi}\quad (|u|>1).
\]
Here $\kappa=\min(1,\lambda^2/2^{12})/64$. Then for $|u|=|Jt|>1$
\[
 m_2(t)\le u^2\min(4,10\epsilon_u),\qquad
 P_R(t)\le\min(1,10\epsilon_u u^2/d^2),\qquad d=R+1.                \tag{5.1}
\]
In particular a box with $d=\lceil \epsilon_u^{1/4}|u|\rceil$ is sublinear with escape at most $10\sqrt{\epsilon_u}$. At $\lambda=1/5$ one has $\xi=1/13107200000000$. The time scale at which this improves the elementary bound is enormous.

A sharper onset for any chosen $0<\epsilon\le1$ is
\[
 \begin{split}
 B&=8+2\lambda\sqrt{2\log(10^8/\epsilon^2)},\quad
 N=\left\lceil(100 B C_{\rm ext}/\epsilon)^{1/\kappa}\right\rceil,\quad
 \gamma=(\epsilon/100)^2,\\
 T_{\rm v}(\lambda,\epsilon)&=T_*(B,\lambda,\delta_*),
 \end{split}                                                       \tag{5.2}
\]
using (3.1) with these $B,N,\gamma$ and 2C. For $|u|\ge T_{\rm v}$ one may use $\epsilon$ in place of $\epsilon_u$ in (5.1). For $L=JT\ge T_{\rm v}/\epsilon$, $\bar m_2(T)\le5\epsilon L^2$ and $\bar P_R(T)\le5\epsilon L^2/d^2$.

⟨1⟩1. **Evaluate the averaged current.** Use 2C and 3A for the indicated precision, for either coordinate separately. At the selected $s,\eta$ we have
\[
 q_s=\int_{\rm all} (C A' V_s)_{oo}.
\]
Indeed $\int_{\mathbb R} A'\,dE/\pi=1$ weakly at fixed height. Integrability follows by factoring through the two scaled resolvents and Cauchy–Schwarz. Off $[-B,B]$ the integrated $D_y$ at any fixed $y$ is bounded by
\[
             2e^{-(B/2-4)^2/(2\lambda^2)}+4\eta/(\pi B)\le3\cdot10^{-8}\epsilon^2 .
\]
Use 1B for spectral values of modulus $>B/2$, and the Cauchy kernel tail beyond $B/2$ for the rest. Here $\eta\le e_*^2/10^6$ and $e_*\le\delta_*\le\gamma$. The two neighbours of $o$ and $\|V_s\delta_o\|\le2$ therefore give an error at most $4\sqrt{3\cdot10^{-8}}\epsilon\le\epsilon/100$.

⟨1⟩2. **Factor the local velocity.** Inside the energy range replace $A' V_s$ in its column at $o$ by $B^+$ at cost at most $2e_s\le e_*$ by (2.1), then by $b A'$ at cost at most $2\mu$ by (2.4). Replacing $b$ by $b_{\rm out}$ costs at most $4\sqrt{\gamma}$ since
\[
 \int_B |b-b_{\rm out}|\,|A'_{yo}|
 \le \left(\int_B |b-b_{\rm out}| D_o\right)^{1/2}
      \left(\int_B |b-b_{\rm out}| D_y\right)^{1/2}\le2\sqrt{\gamma}.
\]
The remaining integral has modulus at most $4B C_{\rm ext}(N+1)^{-\kappa}$ by conditioning inside the square and applying (4.2). In total $q_s\le\epsilon$ since $e_*,\mu\le\gamma$. In particular $q_{|u|}\le\epsilon$ past the given deterministic time, even though the successful scale was not identified.

⟨1⟩3. **Observables.** Add the two coordinate bounds of 2A and use $|x|_2\ge d$ outside the square. For the ordinary mean integrate the elementary $4u^2$ up to $T_{\rm v}$ and the new estimate thereafter, giving at most $(4\epsilon^3+10\epsilon)L^2/3$. No exchange of a zero-height limit with a volume limit or with the disorder integral enters this proof.

⟨1⟩4. **Simplify the rate.** Write $Z'=\mathscr R/\epsilon$. The following loose majorants detail the cost of each step. The first line holds directly using $\log y\le y$ for $y\ge1$. For the second use
\[
 \frac{(B+2^{16}/\lambda+\lambda)^2}{2\lambda^2}
 \le \frac{(8+2^{16}/\lambda+\lambda)^2}{\lambda^2}
           +8\log(10^8/\epsilon^2).
\]
\[
 \begin{split}
 B,K_1,W,\gamma^{-1},C_{\rm ext},a^{-1},\lambda,\lambda^{-1}&\le (Z')^5,\\
 w_*^{-1}&\le (Z')^{40},\quad
 N\le (Z')^{20/\kappa},\quad n\le (Z')^{42/\kappa}.
 \end{split}
\]
For clarity, the following are upper exponents in base $(Z')^{1/\kappa}$, obtained in order by multiplying the powers in (3.1), 2C and 2B. Factors up to $10^{12}$ and rounding to an integer above one each cost at most one extra exponent.
\[
 \begin{array}{c|r}
 L_1,\theta_0^{-1},p_0^{-1}&50\\
 \mathcal H_2(p_0),\mathcal H_4(p_0)&3000\\
 l_0^{-1},\ l_1^{-1},\ h_1^{-1}\ \text{respectively}&3001,\ 3200,\ 10000\\
 \delta_*^{-1},\ \mu^{-1}\ \text{respectively}&11000,\ 34000\\
 d_0^{-1},H_0 &71000\\
 L_0,q_0^{-1}&36000\\
 T_0',\ e_*^{-1}\ \text{respectively}&150000,\ 400000\\
 F',J'&900000
 \end{array}
\]
For example $L_1$ costs at most $42+4\cdot5\kappa+3$ in this base, $\mathcal H_4$ costs at most $5[1+4(50+5\kappa+50+3)]$, and $h_1^{-1}$ costs at most $2\cdot3200+6\cdot50+3000+1$. Thus $\log T_{\rm v}=J'\log F'\le(Z')^{2\cdot10^6/\kappa}$. Taking $\epsilon=\epsilon_u$ when it is at most one proves (5.1). Otherwise the elementary bound suffices.

## 6. A one-square criterion and a changing energy cover

**6A. PROVED.** In §§6–7 restrict $1/5\le\lambda\le32$ to simplify constants. Work at any flux. In the open square $B_n$, $n\ge1$, or with opposite sides joined by unit-modulus bonds, form the finite, real-energy test
\[
 F_n(E)=\max_{|y|_\infty=n}\mathbb E |G^{B_n}_{oy}(E)|^{3/4},
 \qquad q(n,E)=10^{12} n^3 F_n(E)^{1/3}.
\]
The superscript here specifies the chosen boundary rule. For joined sides use the same local gauge at each new centre, with any fixed choice of wrap phases. No relation between phases at different centres is needed. A genuine magnetic torus can be used when the period fits. Let $I$ be a Borel set on which for each energy there is at least one passing test $q(n,E)\le1/2$ with $1\le n\le n_0$. Then for $l=n_0+1$,
\[
 \begin{split}
 \mathbb E|\omega_{yo}|(I)&\le 2000\,2^{-\lfloor |y|_\infty/l\rfloor/2},\\
 \mathsf P_I&=\mathsf P_I\mathsf P_{\rm pp}\quad\text{a.s.},\\
 P_R(\infty)&\le\mathcal T(\mathsf P_{I^c})+
                  10^7 l^2\,2^{-d/(4l)} .                         \tag{6.1}
 \end{split}
\]
In fact (6.1) holds even with the relaxed test $q(n,E)\le4(n+1)^{1/4}$, and for $d\ge2l$ its last exponential term can be multiplied by $l^{-d/(32l)}$. If $I=\mathbb R$ the same upper bound holds at every time, and in particular $P_R(\infty)\le 10^8 l^3/d$ from $d=1$. Thus a single patch suffices, using even just $n=n_0$ and the supremum over $E$. The alternative with all subsquares and both boundary rules is still a finite test.

⟨1⟩1. **Real-energy conditioning.** At fixed $E$ all inverses on deterministic finite graphs below exist almost surely by the leading product monomial in the determinant and absolute continuity. For every entry $g$ of such an inverse, $\Pr\{|g|>v\}\le\min(1,16/v)$ for $v>0$. At one site condition on the exterior. At two sites use their independent Gaussian mean and difference, conditioning also on the exterior. The two-site Schur complement is Hermitian plus the common shift of density at most $\sqrt2 W\le3$, giving at most two intervals of length $2/v$. Set $p_1=3/10$. In particular $\mathbb E|g|^{3/4}\le32$ and $\mathbb E|g|^{p_1}\le 4$ by layer integration.

We use the loose decoupling
\[
 \mathbb E|\lambda v_j|^{p_1}|g|^{p_1}
              \le 10^5\mathbb E|g|^{p_1}.                          \tag{6.2}
\]
Condition on all variables except $v_j=v$. By the one-row update the entry, up to scale, is $(a v+b')/(v-c)$ with $\max(|a|,|b'|)=1$, or vanishes. On $[-1,1]$ there is length at least one where $|a v+b'|\ge1/5$ (if $|a|<1/2$ the whole interval works). Thus its $p_1$ moment is at least $(1+|c|)^{-p_1}/10$. For the other direction use $(1+|c|)/|v-c|\le1+(1+|v|)/|v-c|$ and $|av+b'|\le1+|v|$. After scaling by $(1+|c|)^{p_1}$ the left side costs at most $3\mathbb E[(1+|v|)(1+|v-c|^{-p_1})]\le30$ by Cauchy–Schwarz, $\mathbb E(1+|v|)^2\le4$ and $\mathbb E|v-c|^{-2p_1}\le1+5M$. This also treats a constant ratio.

⟨1⟩2. **Remove dependence on the inner box.** In a much larger finite open square let $x$ be at least $n+2$ from the exterior and $|x-y|_\infty>n$. Let $G$ denote its real resolvent. Centre the test square $S$ at $x$. Restrict the equation of the column at $y$ to $S$ and invert with the test boundary rule. The resulting entry $G_{xy}$ is a sum of at most $8(2n+1)$ terms of modulus $|G^S_{xa}G_{vy}|$, $a$ on the inner boundary, $|v-x|_\infty\le n+1$. The terms are the outward links and, if used, the removed wrap links. Magnetic translation removes the shift of the gauge. For each term independently in the estimate, let $\widehat G$ be the full inverse after replacing the variables on $S^+=x+B_{n+1}$ by fresh, independent Gaussian copies. The exact identity is
\[
 G_{vy}=\widehat G_{vy}+\sum_{j\in S^+}G_{vj}(\lambda\widehat v_j-\lambda v_j)\widehat G_{jy}.
\]
Take powers $p_1$ and use subadditivity. The first term contributes at most $F_n(E)^{2/5}\mathbb E|G_{vy}|^{p_1}$ by independence. For a summand condition first on the original exterior and the new variables. Hölder with exponents $5/2,5/2,5$ on the old variables in $S^+$ costs at most
\[
 F_n(E)^{2/5}32^{2/5}\big(3+|\lambda\widehat v_j|^{p_1}\big)
                                |\widehat G_{jy}|^{p_1}.
\]
Here $\||\lambda v_j|^{p_1}\|_{L^5}\le32^{p_1}<3$ by the second moment. The extra layer in $S^+$ keeps both $v,j$ free in step 1, including for outward links. The exterior Schur complements needed here exist almost surely for fixed energy by the same polynomial argument.

Average the remaining variables by (6.2) for the fresh field. Since $8(2n+1)[1+(2n+3)^2\,32^{2/5}(3+10^5)]\le10^{12}n^3$, we get
\[
 \mathbb E|G_{xy}|^{p_1}\le q_1(n,E)\max_{v\in S^+}\mathbb E|G_{vy}|^{p_1}.
\]
Here $q_1(n,E)=10^{12}n^3 F_n(E)^{2/5}=10^{-12/5} n^{-3/5} q(n,E)^{6/5}$. Under even the relaxed test this is at most $\tfrac12(n+1)^{-1/4}$ by $n+1\le2n$.

For a launch at zero and $r=|y|_\infty$ in the large centred square one may iterate $\lfloor r/(n+1)\rfloor$ times with the same passing test at that energy. Indeed before the last step the distance to $y$ is at least $n+1$ and every collar used fits inside the square, since after $j$ steps the centre has moved at most $j(n+1)$. Thus the $p_1$ moment is at most $4/T_r$ on $I$, where
\[
 T_r=2^{\lfloor r/l\rfloor}\times
 \begin{cases}l^{r/(16l)},&r\ge2l,\\1,&r<2l.\end{cases}
\]
For the extra factor use $\lfloor r/(n+1)\rfloor\ge r/(2(n+1))$ in this range and $\log(n+1)/(n+1)\ge(\log l)/(2l)$, since $\log x/x$ decreases for $x\ge3$ and $\log 2/2>1/(2e)$.

⟨1⟩3. **From the real inverse to a spectral measure.** The finite graph has simple spectrum almost surely by the discriminant polynomial, nonzero at widely separated diagonal values. Fix a site $x$. Its visible eigenvalues avoid the spectrum of the deletion almost surely by conditional averaging. At such an eigenvalue $E$ the eigenvector ratio at $y$ to $x$ is $r_y(E)=G_{yx}(E)/G_{xx}(E)$ interpreted by Schur cancellation, independent of $v_x$. Indeed it is the component of the deleted inverse times the hopping source. The conditional mean site density equals $\rho(\zeta(E)/\lambda)/\lambda$ almost everywhere, where $\zeta$ is the Schur centre from 1A, real off the deletion spectrum. Integrate the conditional Poisson kernel against the Gaussian and take heights to zero against compactly supported tests by its uniform bound. At real centres use $\mathbb E |v-z|^{-p_1}\ge (1+z^2)^{-p_1/2}$ by Jensen for real $z$. This gives
\[
 \rho(\zeta/\lambda)/\lambda\le M\lambda^{p_1-1}
                     \mathbb E_{v_x}|\lambda v_x-\zeta|^{-p_1}
\]
by $(1+z^2)^{p_1/2}e^{-z^2/2}\le1$ for real $z$. In the absolute spectral sum, contributions where $|r_y|\le1$ are bounded by the site measure at $x$ times $|r_y|^{p_1}$. For the others interchange $x,y$. The real-energy inverse is Hermitian, so on any Borel $I'$ this yields
\[
            \mathbb E|\omega_{yo}|(I')\le
               2M\lambda^{p_1-1}\int_{I'}\mathbb E|G_{yo}(E)|^{p_1}\,dE .
                                                                    \tag{6.3}
\]
The right side may be infinite. All uses here are on bounded sets.

⟨1⟩4. **Pass to the plane.** Use (6.3) on $I\cap[-T_r^{1/4},T_r^{1/4}]$ and bound the outside by $(4+\lambda^2)T_r^{-1/2}$ by the mean second spectral moments and Cauchy–Schwarz on the two endpoint measures. This gives the bound $2000T_r^{-1/2}$ in every larger centred open box. To transfer an arbitrary Borel restriction, test finite measures first against $g\mathbf1_I$ for continuous $|g|\le1$ of compact support. Approximate the indicator on its support in Lebesgue $L^1$ by continuous functions. The mean error is at most $W$ times the $L^1$ error by 1A and the domination $|\omega_{yo}|\le(\mu_y+\mu_o)/2$ on all sets. Thus these integrals converge in mean absolute difference under the same infinite field. The variation is the increasing limit of maxima of their moduli over finite initial lists of a countable dense family of such tests, by regularity on the line. This proves the claimed bound by monotone convergence. Summing from radius $d$ outwards costs at most
\[
 16000\sqrt2\, 2^{-d/(4l)}\sum_{j\ge1} j\,2^{-j/(4l)}
              \le 10^7 l^2\,2^{-d/(4l)}
\]
by $1-2^{-1/(4l)}\ge1/(10l)$. When $d\ge2l$ keep the additional common factor $l^{-d/(32l)}$ throughout the sum. Each squared propagated filtered entry is bounded by the variation. Average in time on the finite inside and use 1A, then exhaust in radius. This proves pure point type on $I$ by vanishing continuous mass, and (6.1) by additivity. For full coverage use the same sum directly for all times and $e^{-x}\le1/x$ for the power version.

**6B. PROVED, finite verification.** The test passes analytically at $\lambda=32$ and every flux with $n=4096$, including the open boundary. For computable parameters any *strict* pass can in principle be certified by deterministic Gaussian integration.

⟨1⟩1. **A passing square.** For $p=3/4$, one-site conditioning bounds the conditional diagonal $p$ moment by $c=4(2M/\lambda)^p$ using the interval probability $\min(1,2W r)$ at radius $r$ and layer integration. At 32, $3c<9/10$ by raising to the fourth power, using $2M<4/5$. Expand the resolvent successively at the current end, deleting that site and using subadditivity of the $p$-power. Its conditional cost is at most $c$ per diagonal including the last, since the deleted inverse is independent of the current Gaussian. Until reaching the target this visits no site twice, hence there are at most $4\cdot3^{j-1}$ paths of length $j\ge1$. The torus distance to its rim is still at least $n$. Thus $F_n(E)\le(4c/3)(3c)^n/(1-3c)\le 5(9/10)^n$ at all energies. This passes at 4096 by $(9/10)^{10}<1/2$. This lattice calculation needs no quadrature or path enumeration.

⟨1⟩2. **Cost of direct enclosure.** Here are concrete cutoffs for additive error $0<z_1<1$ in each $p$ moment. For a graph of $m_1=(2n+1)^2$ sites, cap the entry modulus at $L_2=(10^4/z_1)^4$. Step 1 of 6A bounds the discarded moment by $64 L_2^{-1/4}$, by integrating the tail including its endpoint mass. Omit configurations with any $|v_x|>L_3=\sqrt{100m_1 L_2^p/z_1}$, costing at most $z_1/100$ for the capped function by Chebyshev. On the cube $|E|>4+\lambda L_3+(100/z_1)^{1/p}$ costs at most another $z_1/100$ by the norm bound. On the remaining energy interval use a grid in energy and in each *site energy* of mesh at most
\[
       r_0^2(z_1/100)^{1/p}/100,\qquad
       r_0=z_1/(10^5 m_1(1+W)L_2^p).
\]
Ignore cells whose representative spectrum is within $2r_0$ of the representative energy, allowing enclosure slack $r_0/2$ in deciding this test. For each fixed energy in a grid cell all ignored configurations then have actual spectral distance at most $4r_0$ by the operator norm bound on the perturbation, and probability at most $8m_1 W r_0$ by summing 1A. On retained cells the inverse identity bounds the change of entry by twice the mesh divided by $r_0^2$ since both distances exceed $r_0$. Taking the $p$ power costs at most that change to power $p$. One can decide with slack by enclosing the least singular value of the finite Hermitian matrix, for instance by a rational unit-vector net of Euclidean mesh $r_0/(10(1+4+\lambda L_3+|E|))$ with directed rounding. Integrate the product masses by Gaussian Taylor integration on compact intervals (bound the positive exponential series tail by twice the next term when the next ratio is $\le1/2$, and invert on subintervals). Refinement or directed arithmetic to combined rounding error $z_1/10$ suffices. For example, with mesh $h_1$ as displayed and $E_1=4+\lambda L_3+(100/z_1)^{1/p}$ the number of grid representatives is bounded by
\[
 (\lceil2E_1/h_1\rceil+2)(\lceil2\lambda L_3/h_1\rceil+2)^{m_1}.
\]
The gap to practicability is already severe at $n=1$, where a sufficient numerical threshold for the moment is $1/(8\cdot10^{36})$. At the benchmark §10 below rules out *any* passing uniform test, regardless of computation.

**6C. PROVED implication, CONDITIONAL application.** Put $I_m=\{E:\min_{n\le m}q(n,E)\le1/2\}$, allowing any finite selection of boundary rules. If $\mathcal T(\mathsf P_{I_m^c})\le C_1 m^{-\beta}$ for $m\ge m_0$, $\beta>0$, then with $k_0=\lceil 64(2+\beta)\rceil$ and $d\ge k_0\max(2,m_0)$,
\[
 P_R(\infty)\le (2k_0)^\beta(C_1+10^7)d^{-\beta}.                  \tag{6.4}
\]
One may replace the missing mass bound by the Lebesgue length of the missed energies times $W$ on $[-m^{\beta/2},m^{\beta/2}]$ plus $1028 m^{-\beta}$. There is no requirement that the energies missed at different individual radii coincide.

⟨1⟩1. Apply the improved last bound of 6A at $m=\lfloor d/k_0\rfloor$, $l=m+1\le 2d/k_0$. Then $l^{-d/(32l)}\le l^{-(2+\beta)}$ and $m\ge d/(2k_0)$. The length alternative is 1A and the site second moment. Each test is continuous in the real energy by almost sure continuity of each entry at a fixed energy and uniform integrability of its $3/4$ power by 6A step 1. Thus the sets used are Borel. No upper bound of the hypothesised kind on the missed mass is proved at weak coupling. Section 13E gives a lower bound on it.


## 7. A finite observation that forces confinement

**7A. PROVED.** For any flux and disorder, with $m_R=|B_R|$,
\[
                 \sup_t P_R(t)\le4(m_R+1)P_R(\infty).               \tag{7.1}
\]
For $1/5\le\lambda\le32$ define the integer $Z=10^6d$, the horizon $L_*=Z^{4000}$, the finite radius $M_*=Z^{4100}$, and the number
\[
        \mathcal M_R=\max_{0\le u\le L_*}
                      \mathbb E\|\mathbf1_{B_R^c}U^{B_{M_*}}(u)\delta_o\|^2 .
\]
This square is open. If $\mathcal M_R\le 2Z^{-1600}$, then the open test in 6A passes at $n=2d$ on the whole line, and
\[
 \frac{\mathcal M_R-Z^{-1800}}{4(m_R+1)}
             \le P_R(\infty)\le\mathcal M_R+Z^{-1700}.               \tag{7.2}
\]
The lower comparison does not require the test. The exponents in this construction are deliberately loose.

⟨1⟩1. **Counting significant atoms.** In each field use the orthonormal family of normalised nonzero projections of $\delta_o$ onto individual energies. At most $2m_R$ such vectors have squared norm in the box at least $1/2$, by Bessel. Their combined evolved exterior norm squared is at most $2m_R$ times the sum of their individual exterior squared norms weighted by launch intensity, by Cauchy–Schwarz. The entire remaining input has norm squared at most twice the sample plateau loss by orthogonality, counting continuous mass. Use the squared triangle inequality and average. This proves (7.1) without simplicity. For $0\le u\le L_*$ replacing the plane by $B_{M_*}$ costs at most $4\exp(4e L_*-M_*)\le Z^{-1800}$ in probability. Indeed the paths that differ have length at least $M_*$, and multiplying the absolute series by $e^{j-M_*}$ at length $j$ gives the bound on either amplitude vector in $\ell^1$, followed by the norm-one probability comparison. This proves the lower half of (7.2).

⟨1⟩2. **From the observation to a real-energy test.** On passage, throughout the window the plane has $P_R(u/J)\le3Z^{-1600}$. Take $\eta=Z^{-300}$. By the Laplace representation $G_+=i\int_0^\infty e^{iu(E+i\eta)}U(u)\,du$ and Cauchy–Schwarz in disorder,
\[
      \mathbb E\|\mathbf1_{B_R^c}G_+\delta_o\|
             \le \eta^{-1}(\sqrt3 Z^{-800}+e^{-\eta L_*})\le 2Z^{-500}.
\]
Restrict the column equation to $B_n$ with $n=2d$. The difference inside from its open inverse column costs at most $4/\eta$ times this bound by the crossing norm. Thus every rim entry of the open column has mean modulus at most $10Z^{-200}$. At real energy discard the event of open spectral distance $<Z^{-100}$, of probability at most $2W(2n+1)^2 Z^{-100}\le Z^{-97}$. Its contribution to the real $3/4$ moment is at most $64(Z^{-97})^{1/4}$, by integrating $\min(Z^{-97},16/v)$ as in 6A. Off it the entry changes by at most $\eta Z^{200}=Z^{-100}$ on going to the real line. Jensen and subadditivity now give
\[
 F_n(E)\le(10Z^{-200})^{3/4}+Z^{-75}+64 Z^{-97/4}< Z^{-20}.
\]
Here the column and row have the same modulus on the real axis. This proves $q(n,E)\le1/2$ uniformly, since $10^{12}n^3\le Z^3$. No assertion about a small denominator on the discarded event was used.

⟨1⟩3. **A finite time error after passage.** For $j\ge0$ put $Z_j=2^j Z$, $L_j=Z_j^{4000}$, $m=Z_j^3$. Through $L_{j+1}=2^{4000}L_j$ comparison with the open square $B_m$ costs at most
\[
       8L_{j+1} \sqrt{8(m+1)\cdot2000}\,2^{-\lfloor (m+1)/(2d+1)\rfloor/4}
                       \le Z_j^{-1900}                             \tag{7.3}
\]
in mean probability.

Indeed restrict the evolving plane wave to the open square, apply Duhamel to its forcing on the exterior layer and use the variation bound of 6A at each of those sites, followed by Cauchy–Schwarz. Compare inside probabilities by twice the wave error. For the last numerical inequality, $\lfloor(m+1)/(2d+1)\rfloor\ge Z_j^2$, $L_{j+1}\le Z_j^{4300}$, and $Z_j^2/4>7000\log_2 Z_j$ for $Z_j\ge10^6$.

⟨2⟩1. **Spacing in the auxiliary square.** Its dimension $m'=(2m+1)^2\le Z_j^7$. With probability at least $1-2m'e^{-Z_j^2/(2\cdot32^2)}$ every diagonal is bounded in modulus by $Z_j$ by the Gaussian exponential moment. Then every eigenvalue has modulus at most $2Z_j$. For an interval of length $v$, if $N_v$ counts eigenvalues, then
$\mathbb E N_v(N_v-1)\le m'(m'-1)W^2v^2$. Indeed expand $N_v$ in site weights. The count minus one is bounded by the count on deleting the chosen site by interlacing (the variational principle on the codimension-one subspace bounds successive ordered eigenvalues between those of the original). The deleted count is independent of that site. Average the site weight and then the deleted count by 1A. Cover $[-2Z_j,2Z_j]$ by intervals of length $2g_0$ starting at multiples of $g_0=Z_j^{-2000}$, including one extra at each end. Any two levels within $g_0$ occur together in one. By the count bound the failure probability for a spacing of at least $g_0$ is bounded by
\[
  2m'e^{-Z_j^2/2048}+(4Z_j/g_0+4)\,(m')^2 W^2 (2g_0)^2
                  \le Z_j^{-1900}.
\]
On failure charge one. Off failure at either $L_j$ or $L_{j+1}$ the finite ordinary mean differs from its own plateau by at most $2m_R/(L_j g_0)$, since each landing measure has variation at most one and every off-diagonal time kernel has this gap bound divided by $m_R$.

⟨2⟩2. By (7.3) and the two finite mean comparisons the plane averages at consecutive $L_j$ differ by at most $6Z_j^{-1900}$. These bounds sum to at most $12Z^{-1900}$. Their limit is the plane plateau by 1A. The first average is bounded by $\mathcal M_R+Z^{-1800}$ by step 1. This proves (7.2).

**7B. PROVED consequences.** At any fixed parameter in this rectangle where the tests of 6A fail to cover the line at every finite maximum size, we have
\[
                     P_R(\infty)\ge Z^{-1600}/(20d^2)
                        \quad\text{at every }R.                     \tag{7.4}
\]
Conversely, passage of a uniform test implies exponential confinement by 6A. Thus a superpolynomially small subsequence of plateau tails already forces exponential confinement. A finite-time measurement can certify this implication in the small-tail direction.

⟨1⟩1. If no uniform test passes then $\mathcal M_R>2Z^{-1600}$ by 7A, and $4(m_R+1)\le20d^2$. Conversely an exponential bound in (6.1) is smaller than the right side of (7.4) for all sufficiently large $d$. This argument does not bound the onset of a conjectural superpolynomial subsequence.

⟨1⟩2. **Computing $\mathcal M_R$.** It is a continuous function of $\lambda$ and of the flux at fixed radius. At fixed field this follows by Duhamel and compactness of the time interval, then by bounded convergence, uniformly in time. For an explicit enclosure to accuracy $z_2\in(0,1)$ let $m'=(2M_*+1)^2$, discard $\max |v_x|>L'=\sqrt{100m'/z_2}$ with cost $z_2/100$. Use a mesh in each $v_x$ of $z_2/(10^4 L_*)$ and in time of $z_2/[100(4+32L')]$. Replacing potentials and times by endpoints costs at most $2(32z_2/10^4+z_2/100)$ by Duhamel. Thus use at most
\[
     (2+\lceil 2\cdot10^4 L'L_*/z_2\rceil)^{m'}
                 (2+\lceil100(4+32L')L_*/z_2\rceil)
\]
representatives. Take product masses as in 6B, matrix exponentials by the power series with remainder at most twice the first omitted absolute norm term once the next ratio is $\le1/2$, and directed rounding with combined error below $z_2/4$. The maximum is taken *after* forming each mean. This gives a finite algorithm with no sampling, of prohibitive size.


## 8. A nontrivial bulk projection at the working point

For self-containment I give the gap and index arguments used below. They develop the clipping and band ideas of the earlier magnetic drafts. The proof uses the simpler deterministic column norm, with a narrower disorder range than the strongest row proposed in the earlier work. All numerical inequalities for the Gaussian tilt are re-enclosed in the present scratch directory.

**8A. PROVED with integer arithmetic.** At $\alpha=\pm1/3$, $0\le\lambda\le.2$, put
\[
 \gamma_0=-(1+\sqrt3)/2,\quad \Delta_0=(3-\sqrt3)/2,\quad
 w_0=1/2500,\quad s'=2/3,\quad P=\mathbf1_{(-\infty,\gamma_0)}(K).
\]
For $|\Re z-\gamma_0|\le.0005$, $\Im z\ne0$,
\[
  \sum_x e^{w_0|x-y|_1}\mathbb E|G_{xy}(z)|^{s'}\le112000,\qquad
  \mathbb E|P(x,y)|\le 120000 e^{-w_0|x-y|_1}.                     \tag{8.1}
\]
The case $\lambda=0$ only provides the starting projection of the homotopy.

⟨1⟩1. **Clean comparison.** Set $K_0=-A_\phi$. Write $x_1=3m+r$ with $r=0,1,2$ and transform with phases $e^{-i(k_1m+k_2x_2)}$. The fibre is $-S-S^*-\operatorname{diag}_r(2\cos(k_2-\phi r))$ where $S$ shifts forward with wrap $e^{-ik_1}$. Its characteristic polynomial is $p(E)+s_0$ with $p(E)=E^3-6E$, $s_0=2\cos k_1+2\cos(3k_2)$, from the diagonal product $E^3-3E+2\cos(3k_2)$, transpositions $-3E$ and cycles $2\cos k_1$. Thus the bands are $[-1-\sqrt3,-2]$, $[1-\sqrt3,\sqrt3-1]$, $[2,1+\sqrt3]$ by solving $|p|\le4$. The norm is below $2.733$ and the cut distance is $\Delta_0$. With $b_0=-\gamma_0$, $L_0'=6b_0-b_0^3>5.647$, the clean inverse column has norm at most $.76$. In fact by covariance its square is the normalised trace of the inverse square, hence
\[
 \frac13\int\left(\frac{6b_0}{L_0'+s_0}
       +\frac{(3b_0^2-6)^2}{(L_0'+s_0)^2}\right)d{\rm Haar}<.76^2
\]
by twice differentiating the logarithm of the determinant with a minus sign. Odd moments vanish and moment $2j$ of $s_0$ is $\binom{2j}{j}^2$ by the constant term of the four-step polynomial (choose the two equal opposing counts and sum by the binomial identity). Use terms through $j=20$ and bound subsequent moments by $4^{2j}$ in the geometric series and its derivative, as in the checks of §14.

The fibre identity gives $p(K_0)$ equal to minus the sum of the four translations by three axial steps. Since
$4-p(E)=(1+\sqrt3-E)((E-\gamma_0)^2-\Delta_0^2)$
and $2+2\sqrt3<1/.182$, spectral calculus gives
\[
 \|(K_0-\gamma_0)f\|^2
 \ge\Delta_0^2\|f\|^2+.182\sum_{\{x,y\}}|f_x+f_y|^2 .               \tag{8.2}
\]
Here and in the clipping construction only, adjacent sites are at separation three in an axial direction. Each bond occurs once.

⟨1⟩2. **A bounded comparison potential.** Write $b_1=.575$, $A_0=23/8$, $a_1=.149$. A site is high if $|v_x|> A_0$ and low otherwise. Let $u_x=(b_1^2-.04v_x^2)_+$, $m_x$ the number of high neighbours, $L_m(u)=a_1u/(m a_1+u)$ for $m\ge1$. At low $x$ with $m_x\ge1$ put
\[
 U_x'=u_x+\sum_{y\sim x:\ y\ {\rm low},\ m_y=0}L_4(u_y).
\]
For any site $j$, treating it as high when computing this prescription at its neighbours, put
$R_j'=\sum_{x\sim j:\ x\ {\rm low}}L_{m_x}(U_x')$.
Clip the diagonal $\lambda v_j$ in absolute value at $\sqrt{b_1^2+R_j'}$ without changing its sign. Denote the result by $V_c$ and the residual by $D^{\rm res}$. This threshold is independent of $v_j$ and leaves all low sites intact. Then
\[
          \|V_c f\|\le(b_1/\Delta_0)\|(K_0-\gamma_0)f\|.
\]
To see this multiply (8.2) by $(b_1/\Delta_0)^2$, so the bond coefficient exceeds $a_1$. The unused diagonal at each low site $y$ is at least $u_y|f_y|^2$. If $m_y=0$, split it in fourths for low neighbours $x$ with $m_x\ge1$. Completing the square gives $a_1|f_y+f_x|^2+(u_y/4)|f_y|^2\ge L_4(u_y)|f_x|^2$. This supplies $U_x'|f_x|^2$ for the next step. Divide it among the $m_x$ high neighbours using the same inequality with divisor $m_x$. Each site budget and each used bond are charged at most once. This pays for all $R_j'$ at high sites.

⟨1⟩3. **Column of the comparison inverse.** Let $G_c=(K_0+V_c-z)^{-1}$ and $k=.014$. Conjugate by $e^{k r(x)}$ where $r$ is Manhattan distance from the column site folded into a bounded triangular wave, agreeing up to a large integer radius and then reflecting with slopes $\pm1$. The hopping change costs at most $2.733(e^k-1)$. The even part is $(\cosh k-1)K_0$, and the odd part is $\sinh k$ times the matrix with entries $(r(x)-r(y))K_0(x,y)$, a unitary conjugate of $K_0$ times $1/i$ by $i^{r(x)}$. The same bound holds for the opposite conjugation. With
$g_0=\Delta_0-b_1-.0005-2.733(e^k-1)>0$,
the conjugated perturbation times the clean inverse at $\gamma_0+i\Im z$ has norm at most $1-g_0/\Delta_0$ by step 2. Factor the inverse with this clean inverse on the left. Its row norms are at most $.76\Delta_0/g_0$, using the clean inverse square bound, which only improves at nonzero height. Apply this to the adjoint with inverse weight to bound the weighted column and remove the fold by Fatou. Hölder gives
\[
 \sum_x e^{w_0|x-y|_1}|G_c(x,y)|^{s'}\le
 (.76\Delta_0/g_0)^{s'}(1+2/(k-w_0/s'))^{2-s'}<6700 .             \tag{8.3}
\]
Here $2s'/(2-s')=1$ and the one-dimensional exponential sum is bounded by one plus twice the corresponding integral.

⟨1⟩4. **Cost of an overflow at one site.** For $s'=2/3$, $A'\ge A_0$ and any $\zeta\in\mathbb C$,
\[
 \frac{\mathbb E(|v|-A')_+^{s'}|v-\zeta|^{-s'}}
      {\mathbb E|v-\zeta|^{-s'}}
 \le M e^{-(A')^2/2}
 \left[(A')^{s'-1}
 \left(2.56+\frac{s'(3.32+1.28)}{(A')^2}\right)+2(A')^{-1-s'}\right].
                                                                    \tag{8.4}
\]
Indeed Jensen bounds the denominator below by $(1+|\zeta|^2)^{-s'/2}$. Reflect to $\Re\zeta\ge0$. On $v\le-A'$ the ratio $\sqrt{1+|\zeta|^2}/|v-\zeta|$ is at most one. On $v\ge A'$ use the numerator bound $|v-\zeta|+\sqrt{1+v^2}$. Substitute $|v|=A'+x/A'$ on the two tails, dropping $e^{-x^2/(2(A')^2)}$. The two nonsingular terms use $\int_0^\infty x^{s'}e^{-x}dx\le1$ by concavity. For the other use $\sqrt{1+v^2}\le A'+(x+1/2)/A'$ and $(1+b)^{s'}\le1+s'b$ for $b\ge0$. The integral of $|x-a'|^{-s'}$ against $x^j e^{-x}\,dx$ on $x\ge0$ is bounded by $(2(j/e)^j)^{s'}\Gamma(1+j)^{1-s'}/(1-s')$ by integrating $s'r^{-1-s'}\min(\Gamma(1+j),2r(j/e)^j)$. For $j=s',1+s'$ the bounds are $2.56,3.32$, using $\Gamma(2+s')=(1+s')\Gamma(1+s')$. This proves (8.4).

At site $j$, $G_{jy}$ has an affine pole denominator in $v_j$ and numerator independent of it. Apply (8.4) with $A'=\sqrt{b_1^2+R_j'}/\lambda$ when $\lambda>0$. The bracket decreases, $(A')^2/2\ge A_0^2/2+R_j'/.08$, and the full coefficient at $A_0$ times $.2^{s'}$ is below $.00531$. Hence
\[
 \mathbb E|D^{\rm res}_jG_{jy}|^{s'}
       \le .00531\,\mathbb E[e^{-R_j'/.08}|G_{jy}|^{s'}].
                                                                    \tag{8.5}
\]
At $\lambda=0$ the residual vanishes.

⟨1⟩5. **Tilt and local integration.** Tilt the law by $|G_{jy}|^{s'}$ normalised by its expectation, a zero expectation needing no estimate. The one-variable conditional densities away from $j$ are proportional to
\[
                   e^{-v^2/2}|c_1v+c_2|^{s'} |v-z'|^{-s'}             \tag{8.6}
\]
with complex parameters by the rank-one inverse formula. The numerator is not identically zero outside a set of tilted mass zero. For these densities the following table bounds the tail of $|v|$ at cut $i/8$, $i=4,\ldots,23$, in percent.
\[
          93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8.
                                                                    \tag{8.7}
\]
The finite arithmetic proof is in 8B. The function $e^{-R_j'/.08}$ is increasing in every other modulus. Each increase decreases a budget, increases a high count or removes a contribution. Thus round each modulus up to the next listed cut and the last class to high, using independent probabilities from the differences of (8.7) including endpoints 100 and 0. This bounds the tilted expectation from above since the conditional tails also hold conditioning on fewer sites by averaging. Integrate one coordinate at a time in this finite increasing function, each time using the independent dominating distribution. There is no independence assumption on the tilted field.

⟨2⟩1. **Evaluating the finite bound.** Work in units of three lattice spacings. Fix the high flags of the four neighbours of $j$, in cyclic order. Each high costs $.08$ and contributes factor one. For each low neighbour integrate its value with the *unconditional* low masses to form a function of the next two shells. For the east neighbour the three next sites are $(2,0),(1,1),(1,-1)$. Their high flags give $m_x=1+$ their sum. For the additional tests $m_y=0$ use the five flags at $(3,0),(2,1),(2,-1),(1,2),(1,-2)$, denoted $z_1,\ldots,z_5$. The sums to test against zero are
$z_1+z_2+z_3,\ z_2+z_4+l,\ z_3+z_5+r$
where $l,r$ are the north and south flags. High sites have zero budget regardless of this test. Rotate for other directions. Opposite directions use disjoint variables after fixing the four flags. Apply Cauchy–Schwarz to the product of the horizontal pair and the vertical pair. The resulting square-root second moments of the low functions are at most $.3147407,.3323444,.3323444,.3541186$ in order $00,01,10,11$. The explicit sum over the sixteen flag choices is below $.02614$ by 8B. The coefficient from (8.5) is thus at most $.00531\cdot.02614$.

⟨1⟩6. **Absorb and integrate.** Use $G=G_c-G_c D^{\rm res} G$ on a column, valid since $G$ maps into the multiplication domain. Sum powers $s'$ with the weight $e^{w_0\min(|x-y|_1,m)}$. The truncated distance obeys the triangle inequality. Bound the inner comparison column by (8.3) *before* expectation, using subadditivity. The full column has finite unweighted sum of $s'$ powers at any fixed height, since the folded argument directly on $K$ with $4(e^{k'}-1)\le|\Im z|/2$ bounds the weighted norm by $2/|\Im z|$ (take $k'=\log(1+|\Im z|/8)$). Hence the coefficient $6700\cdot.00531\cdot.02614<.94$ can be absorbed at every truncation. Monotone convergence proves (8.1)'s first assertion.

For the projection integrate the resolvent symmetrically in height along the cut. The scalar integral from $-L'$ to $L'$ in the principal-value sense tends boundedly to $\pi$ times the spectral sign, by the arctangent formula. There is no atom at the cut by 1A or the clean gap. At $0<|\eta|\le1$ use $|G_{xy}|\le|\eta|^{s'-1}|G_{xy}|^{s'}$. At $|\eta|\ge1$ subtract the diagonal inverse off the diagonal, and apply the folded weight with exponent $.1$ to the resolvent identity. The weighted norm of the difference is at most $8e^{.1}/|\eta|^2$ since $4(e^{.1}-1)<1/2$. Integrate in absolute mean for off-diagonal entries and use one on the diagonal. This yields the second bound of (8.1). No random spectral gap was assumed.


**8B. Integer proof of the two finite estimates in 8A.**

⟨1⟩1. **Real reduction.** The proposed tail inequalities are linear in unnormalised densities. The angular average of the $s'$ power of the absolute real projection of a complex scalar is a positive constant times its modulus to that power. Apply this to the numerator. For $z'=a'+i b'$ average $|(v-a')\cos\theta-b'\sin\theta|^{-s'}$ on the circle. This is a finite constant times $|v-z'|^{-s'}$ off its pole, since $s'<1$. For almost every angle the integrand is a multiple of an inverse power with real pole. Tonelli applied to numerator and denominator separately reduces to the real parameters. Reflect the pole to $a'\ge0$. Use $|v-b'|^{s'}$ with $|b'|\le8$ or $|1-cv|^{s'}$ with $|c|\le1/8$ (including constants).

⟨1⟩2. **Cutoff and mesh in finer.py.** For $a'\ge16$ multiply the density by $(a')^{s'}$. On $|v|\ge8$ the affine numerator before its power is bounded by $2|v|$. For the far pole, either $|v-a'|\ge a'/2$ or $a'\le2|v|$. Thus both pole cases are bounded there by
$4v^2e^{-v^2/2}(1+\mathbf1_{|v-a'|\le1}|v-a'|^{-s'})$.
Its integral is below $10^{-6}$ by $2(8+1/8)e^{-32}$ for the two Gaussian tails by integration by parts and $6\cdot64 e^{-32}$ for the singular part before multiplication by four.

Use $N'=128$, $V'=8N'$. For $a'\in[i/N',(i+1)/N']$, $0\le i<16N'$, integrate in $w=v-a'$ on cells $[(j-i)/N',(j-i+1)/N']$ with $-V'-1\le j<V'$. These cover the cutoff interval and give $v\in[j/N',(j+2)/N']$. The singular integral uses the primitive $3\sqrt[3]{w}$ with signed cube-root rounding at scale $10^5$, allowing two units for the difference. For $a'\ge16$ take ordinary cells from $j/N'$ with $j\ge-V'$ and zero first padding. Bound the scaled inverse between $(16N'/(16N'+|j|+1))^{s'}$ and $(16N'/(16N'-|j|-1))^{s'}$. The Gaussian uses the positive exponential Taylor sum through term 160 and remainder bounded by twice term 161 at arguments at most 33. Bound numerator moduli by endpoint extrema including zero when in range, for root mesh $1/64$ or slope mesh $1/256$ with four corners of the bilinear expression. Gaussian and numerator scales are $10^6,10^4$. All fractional powers use integer cube roots of squared rationals with the stated scale.

For cut $m'/N'$ use $-m'\le j<m'-1$ in the inside lower sum, entirely inside. Give the other cells and the tail allowance to the outside upper sum. Check $(100-p)O_+\le p I_-$ for every pair of parameter cells with these sums. The maximum-entry times maximum-row-sum bounds in the program check signed 64-bit capacity for the nonnegative products before using them, and a separate bound checks $100(O_++I_-)$. The first twenty printed bounds give (8.7). The three extra cuts up to $13/4$ are unused.

⟨1⟩3. **Branch quadrature in branch.py.** The integer scale is $10^7$. Budgets and each $L_m$ are rounded down, the last transfer down to a multiple of 100 units. For such an argument divided by $.08$, $x=i/8000$, upper-bound $e^{-x}$ by $(1+x/2^{20})^{-2^{20}}$, rounding the reciprocal and each squaring up at $10^{15}$. Enumerate the three next sites with their independent masses, sum over the first low site before squaring, and then sum over the five flags. Square roots are rounded up. The full sum is bounded by $261367/10^7$. These tests concern low-dimensional integrals with all parameter values enclosed, with no sampled estimates.

## 9. Index and a quantitative obstruction to a local basis

**9A. PROVED.** For $P$ of 8A, defining $\partial_j B=[X_j,B]$,
\[
      \mathfrak c(P)=2\pi i\,\mathcal T(P[\partial_1P,\partial_2P]),
                \qquad |\mathfrak c(P)|\ge1 .                       \tag{9.1}
\]
The following proof of integer stability is included because a clean gap alone would not justify (9.1).

⟨1⟩1. **The integer.** For any covariant projection with the bound in (8.1), expansion gives $2\pi i$ times the sum over $x,y$ of
$(x_1y_2-x_2y_1)\mathbb E[P(o,x)P(x,y)P(y,o)]$.
Hölder and the entry bound one bound the expected absolute loop by $120000$ times the exponential of $-w_0/3$ times total Manhattan length. This proves absolute convergence and continuity under entrywise convergence in probability with that envelope.

Identify the plane with $\mathbb C$ and let $U_a(x)=(x-a)/|x-a|_2$ off lattice points $a$. The self-adjoint difference $D_a=P-U_aPU_a^*$ is almost surely Schatten-3 and continuous there in the parameter $a$ on the punctured plane. Indeed for $|a|_2\le b$, $b\ge1$, the phase difference from $x$ to $x+z$ is at most $16(1+b)(1+|z|_1)/(1+|x|_1)$ by the bound two and the bound $2|z|_2/|x-a|_2$. A displacement diagonal has Schatten-3 norm cubed equal to the sum of its entry cubes. The expected sum of the suprema of its norms over displacements is bounded by
\[
 16(1+b)(10\cdot120000)^{1/3}\sum_z(1+|z|_1)e^{-w_0|z|_1/3},
\]
using $\sum_x(1+|x|_1)^{-3}<10$. This gives continuous dependence by dominated convergence on each diagonal and uniform summability, exhausting in $b$. The operator $P+U_aPU_a^*-1$ anticommutes with $D_a$ and squares to $1-D_a^2$, pairing nonzero eigenvalues strictly between $-1,1$ with their negatives. Thus $\operatorname{Tr}D_a^3$ is the integer difference of endpoint multiplicities. It is continuous by the Schatten product inequality and hence constant on the connected punctured plane. Translations conjugate the phases away and translate $a$, so it is deterministic by ergodicity. Indeed a shift-invariant event is approximable in probability by cylinder events independent of their sufficiently far translates, forcing its probability to equal its square.

⟨1⟩2. **Identify the trace.** Average this cubic trace over $a$ in the unit square and over disorder. Translate the first vertex of each loop to zero, tiling the plane of $a$. Absolute interchange follows from step 1's loop bound and Hölder on the three translates of $(1+|x|_1)^{-1}$ in $\ell^3$ in the phase bound. For vertices $z_0=0,z_1=x,z_2=y$, write $r_j=|a-z_j|_2$, $u_j=U_a(z_j)$ and cycle indices modulo three. Expansion gives
\[
 \prod_{j=0}^2(1-u_j\bar u_{j+1})\,da_1\,da_2
              =2i\sum_{j=0}^2 dr_j\wedge dr_{j+1}
\]
since $\nabla r_j=-u_j$. Integrate the primitive $2i\sum r_j\,dr_{j+1}$ on the boundary of a disk with small holes about the vertices. The hole integrals vanish as their radii shrink by the bounded gradients. On the outer circle $a=L'n(\theta)$ subtract $L'$ in each primitive. Rationalising the difference shows $r_j-L'$ and its angular derivative converge uniformly to $-n\cdot z_j$ and its derivative. The limiting integral is $2\pi i(x_1y_2-x_2y_1)$. This identifies the integer with (9.1). As $\lambda$ varies from zero to $.2$ the entries of the cut projection are continuous in probability by the core argument of 1A (convergence on the core suffices) and absence of an atom at the limiting cut. The uniform loop bound gives a constant integer along this interval.

⟨1⟩3. **Clean value modulo three.** Take $\alpha=1/3$. Complex conjugation reverses the marker at $-1/3$. In the fibres of 8A the trace per site is the Haar-integrated matrix trace divided by three. The two coordinate operators are $3i\partial_{k_1}+\operatorname{diag}(r)$ and $i\partial_{k_2}$. The diagonal term drops out by the projection block identity $\operatorname{tr}P[[D,P],\partial_{k_2}P]=-\partial_{k_2}\operatorname{tr}(DP)$ for fixed $D$. Thus the marker is $(2\pi i)^{-1}\int\operatorname{tr}P[\partial_{k_1}P,\partial_{k_2}P]\,dk_1dk_2$. The clean projection has rank one and is smooth by a contour in the gap. It satisfies $P(k_1,k_2+2\pi/3)=S P(k_1,k_2)S^*$ by the explicit shift.

Take a smooth unit vector in the range, periodic in $k_1$, on the first strip of height $2\pi/3$. Construct it on the lower edge by $f'=[P',P]f$ (which preserves norm and range by direct differentiation), cancel its endpoint phase by a linear phase and transport vertically by the same equation. On the top edge it equals $S f_{\rm bottom}\,u(k_1)$ for a smooth periodic scalar phase $u$. Extend strip by strip by multiplying by $S$ and $u$. Values and tangential derivatives match on seams. The final top mismatch is $e^{-ik_1}u^3$. Differentiating $P=ff^*$ gives $\operatorname{tr}P[\partial_{k_1}P,\partial_{k_2}P]=\partial_{k_1}(f^*\partial_{k_2}f)-\partial_{k_2}(f^*\partial_{k_1}f)$. Boundary integration cancels vertical sides and internal seams and gives minus the winding of the mismatch, $1-3\,{\rm wind}(u)$. The winding is integral by lifting the phase on an interval and comparing endpoints. This proves (9.1).


**9B. PROVED.** Extend the physical space by finitely many labels per site, with $P$ zero on labels. Allow an independent uniformly shifted periodic tiling and the ordinary internal trace in $\mathcal T$. Let $Q$ be a diagonal label projection, $W'=P W' Q$ a covariant contraction, and $m\ge R_0=10^6$ an integer. Define
\[
 L'=\mathcal T(Q-(W')^*W'),\qquad
 E'=\mathbb E\sum_{\beta\text{ at }o}\sum_{|x|_\infty>m}|W'(x,\beta)|^2 .
\]
Then
\[
             (100m)^{-2}\le\mathcal T(P)-\mathcal T(Q)+4L'+2\pi^2 E'.
                                                                    \tag{9.2}
\]
Only the exponential envelope and the absolute marker lower bound are used. The trace argument of 1A works with the sum over internal indices and with any random phases attached to labels, as phases cancel in a closed product.

⟨1⟩1. **Truncation.** Use the product of multipliers $2(1-|j|/(2m))_+-(1-|j|/m)_+$ in the two coordinate displacements and denote the map by $S_m$. The one-dimensional trapezoid is the cross-correlation of two centred interval indicators on the integer lattice of lengths $3m,m$, normalised by $m$ (use the same half shift for both centres if needed). The Fourier kernel has normalised $L^1$ norm at most $\sqrt3$ by Parseval and Cauchy–Schwarz. Averaging diagonal phase conjugations therefore gives $\|S_m\|\le3$ as an operator map. For $A''=S_m W'$ we have $\|W'-A''\|_2^2\le E'$ since the multiplier equals one up to $m$ and lies in $[0,1]$.

A coordinate range $n>0$ costs at most $n$ times the operator norm in a coordinate commutator. Indeed substitute displacement divided by $n$ into
\[
 x=\frac8{\pi^2}\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}
                         \sin((2j+1)\pi x/2),\qquad |x|\le1.
\]
Integrating the odd period-four triangular wave, reflected at one, on its two linear pieces gives these absolutely summable coefficients, whose absolute sum is one by evaluation at one. A sine multiplier costs at most one by the difference of two phase conjugations. This bounds $\|\partial_j A''\|,\|\partial_j S_m P\|\le6m$. Moreover
\[
 \|\partial_j(P-S_mP)\|_2
 \le (4\cdot120000\sum_{n>m}n^3e^{-w_0 n})^{1/2}
 \le\frac{\sqrt{24\cdot120000}}{(1-e^{-w_0/2})^2}e^{-w_0m/4}<.01
\]
by Manhattan shell counts and $n^3\le6\binom{n+2}3$, using $w_0m/4\ge100$.

⟨1⟩2. **Rotate the labels.** Write $U'(B)=\exp((\pi/2)(B-B^*))$ on the direct sum, $Q'=U'(A'')Q U'(A'')^*$. Then $\|\partial_j Q'\|\le3\pi m$. In fact differentiate the phase action with generator $i\partial_j$ by Duhamel. The skew off-diagonal generator derivative costs $(\pi/2)\|\partial_j A''\|$, and its integrated logarithmic derivative enters by commutation with a projection, which takes only the off-diagonal blocks. The marker of $Q'$ vanishes. To verify this, write $Z'=U'(A'')Q$, so $(Z')^*Z'=Q$. With $\nabla_j=i\partial_j$, differentiating $Q'Z'=Z'$ expresses the curvature up to sign as the trace of
$(\nabla_1 Z')^*(1-Q')\nabla_2 Z'$ minus the term with directions exchanged. The identity part vanishes by integration by parts since the derivations commute and their traces vanish. The $Q'$ part is a trace of a commutator by $(\nabla_j Z')^*Z'=-(Z')^*\nabla_j Z'$. These bounded derivatives through order two exist by the exponential series.

The site part of $U'(W')Q$ lies in $P$ and its label part is $\cos((\pi/2)\sqrt{(W')^*W'})Q$. Thus $\|(1-P)U'(W')Q\|_2^2\le L'$ since $\sin(\pi x/2)\ge x$ on $[0,1]$. Duhamel bounds the squared trace norm of order two of the difference of the two rotations by $(\pi^2/2)E'$ from the two blocks. Hence
\[
 \|P-Q'\|_2^2=\mathcal T(P)-\mathcal T(Q)+2\|(1-P)U'(A'')Q\|_2^2
              \le \mathcal T(P)-\mathcal T(Q)+4L'+2\pi^2 E'.
\]

⟨1⟩3. **Quadratic cancellation.** Write $D=P-Q'$, $h'=3\pi m\|D\|_2+.01$. The alternating trace
$\Omega(B_0,B_1,B_2)=\mathcal T(B_0(\partial_1 B_1\,\partial_2 B_2-\partial_2 B_1\,\partial_1 B_2))$
is cyclic by integration by parts. With factors involving $P$ this follows by replacing $P$ by $S_jP$ and passing to the limit. Derivatives converge in the trace Hilbert norm by the exponential estimate. The undifferentiated factors are uniformly bounded and converge in that norm too. For a difference against two order-two derivatives, approximate each derivative in order two by a bounded operator first, controlling the errors by Cauchy–Schwarz. The product rule for $P^2$ follows by differentiating the phase action in order two, using the entrywise difference bound by displacement and the same bounded approximation.

For a derivative $A_1$ of $P$ or $Q'$ we have $\|DA_1\|_2,\|A_1D\|_2\le h'$ by step 1 and $\|D\|\le1$. For $G'=2P-1$, $\{G',D\}=2D^2$, $G'D=-D(2Q'-1)$, and $G'$ anticommutes with derivatives of $P$. For two such derivatives insert $(G')^2=1$ cyclically in $\mathcal T(D A_1 A_2)$ and anticommute. This leaves $\mathcal T(D^2 A_1 A_2 G')$, of modulus at most $(h')^2$ by pairing $DA_1$ with $A_2G'D$. Interchanging projections and changing $D$ to $-D$ gives the same bound for two derivatives of $Q'$. For $A_1$ of $P$ and $A_2$ of $Q'$, use $\{G',A_2\}=2\{D,A_2\}$ instead. The extra trace is $\mathcal T(D A_1\{D,A_2\}G')$ of modulus at most $2(h')^2$ by the two product bounds. Telescope the three slots of $\Omega$ and cycle each difference into the first. The mixed term has the indicated order, or the reverse by adjunction. Thus
\[
  1\le|\mathfrak c(P)-\mathfrak c(Q')|\le20\pi(h')^2 .
\]
At $\|D\|_2\le1/(100m)$ the right side is below one. This proves (9.2).


## 10. Lower bounds in the plane and a two-sided regime

**10A. PROVED.** For $\alpha=\pm1/3$, $0<\lambda\le1/5$, set
\[
 c_0=10^{-7},\quad R_0=10^6,\quad
 A_0'=10^{10}(1+W)^2,\quad L_0''=10^{18}A_0' .
\]
Then for all $R\ge0$, and for $R\ge R_0$ in the second assertion,
\[
 \begin{split}
 P_R(\infty)&\ge D_R((-\infty,\gamma_0))\ge c_0/\max(R,R_0)^2,\\
 \frac1L\int_{u_0}^{u_0+L}P_R(u/J)\,du &\ge\frac{c_0}{4R^2}
                   \quad(L\ge L_0'' R^7,\ u_0\in\mathbb R).        \tag{10.1}
 \end{split}
\]
In particular
\[
 \bar m_2(T)\ge \frac{c_0}{14}\log\frac{JT}{L_0'' R_0^7}
                           \qquad(JT\ge L_0'' R_0^7).               \tag{10.2}
\]
Together with 5A this gives an unbounded mean with an effective subballistic ceiling. The lower bound is logarithmic. The gap proof in §8 is the sole computer-assisted ingredient.

⟨1⟩1. **Narrow intervals have little local rank two.** For any interval $I$ of length $v>0$ and distinct sites $x,y$,
\[
     \mathbb E\det(\mathsf P_I|_{\{x,y\}})\le\pi^2 W^2 v^2 .          \tag{10.3}
\]
At its midpoint plus $iv/2$, $\mathsf P_I\le v\Im G$ by scalar comparison. Compress and compare both eigenvalues. The compressed inverse is $(\operatorname{diag}(u,w)-Z')^{-1}$, with site energies $u,w$ independent of $Z'$ and $Y'=\Im Z'\ge(v/2)1$. The determinant of its imaginary part is $\det Y'/|\det(\operatorname{diag}(u,w)-Z')|^2$. The second Schur pole $z_{\rm eff}=Z'_{22}+Z'_{21}(u-Z'_{11})^{-1}Z'_{12}$ has imaginary part the $Y'$ form on $((u-Z'_{11})^{-1}Z'_{12},1)$ by multiplication, hence at least $\det Y'/Y'_{11}$ by completing the square. Flat integration in $w$ costs at most $\pi Y'_{11}/\det Y'$ for the corresponding inverse square and the remaining inverse square costs $\pi/Y'_{11}$ in $u$. This proves (10.3) with the two density bounds, including an infinite exterior and complex hopping.

⟨1⟩2. **Local representatives.** Partition $I=[-B',\gamma_0)$, $B'>2$, into finitely many intervals $I_j$ of mesh $\eta$, and write $P_j=\mathsf P_{I_j}$. Define
\[
        \mathcal L_R=\mathbb E\sum_j\sum_{x\notin B_R}|P_j(x,o)|^2 .
\]
Tile by squares of side $R$, with lower left anchors and a uniformly random grid offset modulo $5R$ in each direction, including the colouring of tile indices modulo five. For one tile $C'$ call the unions within sup index distances $1,2,4$ respectively $N',M',H'$. For a fixed $j$ write
\[
 a(S)=\operatorname{Tr}\chi_S P_j\chi_S,\qquad
 l(S)=\sum_{x\in S}\sum_{|y-x|_\infty>R}|P_j(y,x)|^2 .
\]
A tile is eligible if $a(N')\ge1/2$. Process the 25 colours in a fixed order selecting eligible tiles with no previous selection within index distance four. The $M'$ of the selected tiles are disjoint at this $j$ and their $H'$ cover the eligible tiles. For an ineligible tile, $a(C')\le2l(C')$ by splitting the columns at $N'$ and bounding the inside squared norm by $a(N')a(C')$ by positivity. For a selected tile let $f$ be a top unit eigenvector of $\chi_{M'}P_j\chi_{M'}$ supported there, with eigenvalue $\beta$. Then
\[
 a(N')-l(N')\le\|\chi_{M'}P_j\chi_{N'}\|_{\rm HS}^2\le\beta a(N')
\]
by factoring $P_j^2$, hence $1-\beta\le2l(N')$.

⟨2⟩1. Put a label of colour channel $j$ at each selected anchor and use $P_j f$ as column of $W'$, with the projection onto these labels as $Q$. Use the first nonzero projected site column in the top eigenspace in lexicographic order, normalised and multiplied by the hopping phase along a fixed horizontal-then-vertical path from the anchor to this pivot. This is measurable and covariant since the path acquires the pivot phase divided by the anchor phase, cancelling the inverse pivot phase of the column. Disjoint supports at fixed $j$ and orthogonal ranges across $j$ give a contraction. The column has squared norm $\beta$, squared distance from $f$ equal to $1-\beta$, and $f$ lies within $3R$ of its label. Thus $E'\le L'\le2\mathcal L_R$ in (9.2) with $m=3R$, by sending covered $l$ terms to the corresponding anchors, using disjoint $N'$ at fixed $j$.

⟨2⟩2. To count the labels, for any finite $S$,
\[
        a(S)\le1+\sum_{x\ne y\in S}\det(P_j|_{\{x,y\}}).
\]
The ordered sum is $a(S)^2-\operatorname{Tr}((\chi_S P_j\chi_S)^2)\ge a(S)(a(S)-1)$, sufficient above one, and nonnegative otherwise. Count the eligible tiles by selected $H'$, use this inequality there, and drop the selection indicator in the error. There are $R^{-2}$ candidate anchors per site and $81R^2$ sites in each $H'$. Applying (10.3), the ineligible estimate and mass transport gives
\[
 \mathcal T(P)-\mathcal T(Q)\le \frac{4+\lambda^2}{(B')^2}
       +2\mathcal L_R+6561\pi^2 W^2 R^2\sum_j |I_j|^2 .
\]
The first term includes the omitted part of the unbounded energy interval by the spectral second moment. By (9.2) we conclude
\[
      (300R)^{-2}\le\frac{4+\lambda^2}{(B')^2}
                    +50\mathcal L_R+6561\pi^2 W^2 R^2 B'\eta .       \tag{10.4}
\]

⟨1⟩3. **Plateau and time.** Use $B'=10^6 R$. For mesh tending to zero at fixed $R$, $\mathcal L_R\to D_R(I)$ by subtracting the finite inside sum from $\mathcal T(\mathsf P_I)$. In each inside product of spectral measures the same-cell kernel tends boundedly to the indicator of equal energies in $I$. Equation (10.4) gives even $2c_0/R^2$ for this truncated contribution. Use monotonicity below $R_0$.

For arbitrary phase $e^{-iu_0 K}$ on each cell,
$|(U(u_0)P_j)_{xo}|^2\le P_j(x,x)P_j(o,o)=|P_j(x,o)|^2+\det(P_j|_{\{x,o\}})$
by Cauchy–Schwarz, setting the last term to zero at $o$. As the total norm is unchanged, replacing cell columns costs at most $9R^2\pi^2 W^2 B'\eta$ in the lower bound. Now use a grid of width $\eta$ on the whole line, first splitting at the two endpoints of $I$. For the unsplit grid discard the lower contribution of the split cells at a cost at most $2W\eta$ by 1A. Other contributions outside $I$ are nonnegative. From (10.4) the sum of mean squared escaped norms on the full grid is therefore at least
\[
                       2c_0/R^2-A_0'R^3\eta .
\]
Average the grid offset uniformly over a period. The same-cell probability is $(1-|E-E'|/\eta)_+$, the Fourier transform of $k_\eta(v)=\eta\operatorname{sinc}^2(\eta v/2)/(2\pi)$ by convolution of interval indicators. At each landing the product measures have variation at most one, so integrate there first and sum by Tonelli. Taking $\eta=c_0/(2A_0'R^5)$ gives a lower bound $3c_0/(2R^2)$ on the convolution of $P_R$ in hopping time with $k_\eta$, at every centre. Average the centre over the middle half of the proposed interval. Outside the interval the kernel contributes at most $16/(\pi\eta L)$ since $k_\eta(v)\le2/(\pi\eta v^2)$. Inside its density is at most $2/L$. This proves (10.1). Finally sum with weights $2R+1$ from $R_0$ through $\lfloor(L/L_0'')^{1/7}\rfloor$, using $\sum_{R=a}^b1/R\ge\log((b+1)/a)$ and the tail expansion of the second sup-distance moment. This proves (10.2).

**10B. PROVED, a varying-disorder regime for the actual plateau.** At fixed $\alpha=1/3$ or $-1/3$, for each integer $R\ge10^{12}$ there is a *computably selectable rational* $\lambda_R\in[1/5,32]$ such that
\[
         \frac{(10^6)^{-1600}}{40}\,d^{-1602}
             \le P_R(\infty;\lambda_R)\le 2(10^6)^{-1600} d^{-1600}.  \tag{10.5}
\]
Every such selection made by the rule below has full mass and exponential confinement at each fixed chosen parameter. This is a joint limit with disorder chosen by a finite observation, so it gives no fixed-disorder power law and no evidence for the values 1600 or 1602 as critical exponents.

⟨1⟩1. At $\lambda=1/5$ the full-line criterion 6A at any finite list of sizes would contradict (10.1), so $\mathcal M_R>2Z^{-1600}$ by 7A. At $\lambda=32$ the bound of 6B and the first comparison of 7A give
$\mathcal M_R\le10^7(4097)^2 2^{-d/(4\cdot4097)}+Z^{-1800}<Z^{-1600}/2$.
For the last inequality at $d=10^{12}$ use $\log_2(10)<4$ and $10^{12}/(4\cdot4097)>6\cdot10^7$. The exponent difference increases thereafter since $1/(4\cdot4097)>1600/(d\log 2)$.

⟨1⟩2. **Finite selection.** Use the first rational grid point in increasing order for which an approximation of $\mathcal M_R$ to error $Z^{-1600}/32$ lies in $[7/8,9/8] Z^{-1600}$. Take a uniform rational subdivision of $[1/5,32]$ with mesh at most $Z^{-1600}/(100 L_*(2M_*+1))$. Duhamel gives Lipschitz constant $2L_*(2M_*+1)$ since $\mathbb E\max_{B_{M_*}}|v_x|\le2M_*+1$ by the sum of squares. A point with exact value $Z^{-1600}$ exists by continuity, so a nearby grid point passes regardless of rounding. Use 7B with a deterministic rational rounding rule. This uses only finite data and does not ask for a chosen plateau value. Substitution of the resulting range $[27/32,37/32] Z^{-1600}$ in (7.2) proves (10.5). The procedure is far beyond the campaign budget. I did not compute a numerical value of $\lambda_R$.

⟨1⟩3. **Fixed-parameter obstruction.** In $[1/5,32]$ the set of parameters with an all-energy test $q(n,E)\le1/2$ at some finite list of radii is relatively open. In fact (6.1) then gives exponentially small $P_R(\infty)$, hence $\mathcal M_R<Z^{-1600}$ for some sufficiently large $R$ by (7.1) and finite propagation. This strict inequality persists in a neighbourhood by continuity and implies another uniform pass by 7A. Consequently every cluster point of the selected $\lambda_R$ fails all such finite lists. Otherwise one observation would give a fixed decay rate on a neighbourhood, contradicting (10.5) on the subsequence. This puts a boundary of the certified exponential regime in $[1/5,32)$, and (7.4) holds there. It does not show decay to zero there. At a fixed parameter the two proved regimes of this report either preclude every lower power by exponential decay or lack a positive upper exponent. Letting the flux tend to zero in the strong regime cannot repair this since 6B is uniform in flux.


## 11. Why two survives the marker argument and which structure is missing

**11A. REFUTED.** The clean band projections at $1/3$, all their spatial estimates and indices, orthonormality and even the clean density of states cannot by themselves force a lower exponent strictly below two, or decide full mass. The auxiliary construction below uses Gaussian randomness and has
\[
             \frac{1}{4\pi^2(300R)^2}\le P_R(\infty)
                          \le 10^{21}/R^2 \qquad(R\ge10^{12}).
\]
Its generator has *infinite* mean squared position commutator on a site when summed over coordinates. This gives a quantitative exclusion from the actual Hamiltonian, which has value four. In particular the independent assignments with the variance floor in step 4 are incompatible with finite mean square hopping range.

⟨1⟩1. **A basis on the plane.** For the infinite clean plane of 8A take the three fibre projections $P_j(k)$ and the unit sections $f_j=P_j e_0/\|P_j e_0\|$ with $e_0$ the first cell vector. The determinant of the columns $e_0,K_0(k)e_0,K_0(k)^2e_0$ has modulus $|2i\sin k_1+(K_0(k))_{22}-(K_0(k))_{11}|=2\sqrt{\sin^2 k_1+3\sin^2 k_2}$ by the wrap matrix in 8A. In an eigenbasis this is the Vandermonde of the three levels times the product of the three component moduli, at most $6^3$ times any one modulus. Thus $\|P_j e_0\|\ge r/200$ for torus distance $r$ from $\{0,\pi\}^2$, by $|\sin k|\ge2\operatorname{dist}(k,\pi\mathbb Z)/\pi$. Take arbitrary unit sections at the finite exceptional points. This fibre calculation concerns all lattice scales.

⟨1⟩2. **Fourier tail.** A fixed circle of radius $1/2$ about the chosen level works locally at each base point by the band separations. Resolvent differentiation at that point bounds first and pure second coordinate derivatives of $P_j$ by $4,36$ since the fibre derivatives cost at most two and the resolvent at most two. Differentiating $q/\|q\|$ twice for $q=P_j e_0$ costs at most $72/\|q\|+96/\|q\|^2$ by the norm derivative and its second derivative. Hence $|\partial_i^2 f_j|\le5\cdot10^6/r^2$ using $r\le\pi/\sqrt2$. For the centred second difference of step $v\in(0,1]$ in either coordinate the squared Haar norm is at most $10^{15}v^2$. Indeed use norm four within the four disks of radius $2v$, elsewhere $2\cdot10^7 v^2/r^2$ by integrating that derivative. Bound the outside integral by four copies of $2\pi\int_{2v}^\infty r^{-3}dr$ times the squared numerator divided by $4\pi^2$. Averaging over $0\le v\le2/N$ for $N\ge2$ gives multiplier of squared norm at least one for Fourier index $|m|\ge N$, by Jensen applied to $|e^{imv}-1|^2$ of mean $2-2\operatorname{sinc}(2m/N)\ge1$. Parseval and the union of the two coordinates give squared Fourier tail at most $8\cdot10^{15}/N^2$.

Let $w_j$ be the inverse Fourier vector. Multiplication by $f_j$ maps scalar $L^2$ unitarily onto the band, so the translates of $w_j$ by $(3l_1,l_2)$ form an orthonormal basis. Physical sup distance is at most three times the cell index norm plus two. Thus for $R\ge24$ its mass outside radius $R/2$ is at most $8\cdot10^{15}(12/R)^2$.

⟨1⟩3. **Levels and plateau.** Give each basis vector an independent standard Gaussian variable, mapped by the Gaussian distribution function and then the quantile of the normalised clean density of states of its band. This law is absolutely continuous since off $\sin k_1=0$ the implicit derivative of the level in $k_1$ is nonzero by the cubic, and change of variables on the monotone pieces and Fubini apply also to any clean vector spectral measure. Thus the new bounded generator has simple pure point type. Randomise the cell origin by three magnetic translates using the thirds of an extra Gaussian's distribution function. This gives stationarity in law, since magnetic translations by cell periods are ordinary shifts. The projections are unchanged, and averaging at the three residues gives the same density of states as the clean operator. The latter has purely absolutely continuous type by the same change of variables.

The new plateau tail is exactly the average over the bands of the probabilities that two independent draws from $|w_j|^2$ have sup separation larger than $R$. Sum the products of squared components over all anchors and average over the three launch residues. The first draw then ranges over every site exactly once per band with weight $1/3$. Step 2 and a union bound give the upper estimate. For the lower, apply (9.2) with $m=3R$ to the isometry of labels at the translated anchors of the first band onto the translated vectors. Its range is the clean lower projection. The phases may be chosen by fixing one nonzero prototype component and transporting the phase from the anchor as in 10A. The trace difference and $L'$ vanish and $E'$ is a third of the single-vector tail at $3R$. That tail is therefore at least $3/[2\pi^2(300R)^2]$. An independent draw is inside radius $2R$ with probability at least $1/2$ by step 2 for the radii stated. This proves the claimed lower bound.

⟨1⟩4. **Exclusion by the local generator.** The conditional variance of every assigned energy is at least $1/2000$. In the clean fibre the regions where both cosines in $s_0$ are at least $1/2$ or both at most $-1/2$ each have probability $1/9$. The corresponding energies in each band differ by at least $4/18$, since $|p'|\le18$ there. Use half the mean squared difference of independent copies. Conditional on the basis, independence therefore gives
\[
      \mathbb E|K^{\rm aux}_{xo}|^2\ \ge\ (1/2000)\Pi^{\rm aux}_{xo}
\]
after averaging the translated basis. This follows by adding the variances of the individual marked terms, convergent even absolutely before averaging by Cauchy–Schwarz and bounded energies. The second moment of the right side diverges by the lower tail just proved. In contrast $\sum_x |x|_2^2|K_{xo}|^2=4$ identically for the nearest-neighbour generator. The obstruction applies to band geometry alone. It leaves open sharper use of the local equation and of the correlations between the energy and the spreading eigenstate.

**11B. PROVED implication, CONDITIONAL application.** Here is one explicit extra input sufficient to beat two, involving a finite-size energy transition. Write $D_R(dE)=g_R(E)\,dE$, $0\le g_R\le W$ by 1A. Suppose for each $R\ge R_1\ge1$ a square of side $l_R\le L_1 R^{1+\delta_1}$, $0\le\delta_1<1$, carries a measurable statistic $0\le F_R'\le1$ of its *shifted* potentials $(\lambda v_x-E)$, with
\[
 f_R'(E)=\mathbb E F_R'((\lambda v_x-E)_x),\quad
 \sup_E f_R'(E)\ge p>0,\qquad
 g_R(E)\ge c_1 f_R'(E)-e_R(E),\quad
 \int |e_R|\le c_1 p^2\lambda/(8l_R)
\]
for a constant $c_1>0$. Then $P_R(\infty)\ge c_1p^2\lambda/(8L_1 R^{1+\delta_1})$. A bounded, locally detectable peak with a one-sided comparison of *escape density* suffices. A peak in a boundary Green function alone does not provide that comparison.

⟨1⟩1. Differentiating the shifted Gaussian product density in $E$ costs at most $l_R/\lambda$ in $L^1$, since its score is the sum of the standard Gaussians divided by $\lambda$ up to sign, of that root mean square. Differentiation is justified locally by Gaussian decay with a linear factor. At a point with value $>3p/4$ use the interval of radius $p\lambda/(4l_R)$ to obtain integral at least $p^2\lambda/(4l_R)$. Integrate the assumed comparison. This uses the width of a finite-size peak, with a precise missing lower input about its height and its contribution to the infinite-volume observable.


## 12. Which hypotheses yield the two predicted powers?

**12A. PROVED. Density of states.** For every flux and every $\lambda>0$ the site-averaged spectral measure $N(dE)=\mathcal T(\mathsf P_{dE})$ has a continuous density $n(E)$ satisfying
\[
 \frac M{2\lambda}\exp\left[-\frac{(|E|+128/\lambda)^2}{2\lambda^2}\right]
      \le n(E)\le W .
\]
With $C_{\rm ext},\kappa$ from 4A and $0<h'\le1$ it obeys
\[
 |n(E+h')-n(E)|\le
       (2C_{\rm ext}+100 W/\lambda)(h')^{\kappa/(1+\kappa)} .        \tag{12.1}
\]
In particular a smooth Taylor expansion of the density is unnecessary for power bounds. Only positive upper and lower bounds on compact energy intervals are needed here.

⟨1⟩1. **Finite square and a common shift.** For the open square $B_N$ of $m=(2N+1)^2$ sites, write its Gaussian site energies as the sum of an independent common shift of variance $\lambda^2/(2m)$ and a residual Gaussian with covariance $\lambda^2(1-\mathbf1\mathbf1^*/(2m))$, where $\mathbf1$ is the all-ones vector. Its inverse covariance is $\lambda^{-2}(1+\mathbf1\mathbf1^*/m)$ by multiplication. Thus conditional on the other residual sites, the root variance is at least $\lambda^2/2$ by completing the square. By 1A applied conditionally (its proof uses only the density bound), the residual mean site measure has density bounded by $\sqrt2 W$. Convolution in the independent shift gives a smooth density $n_N$, Lipschitz constant at most $2\sqrt m W/\lambda$ by the Gaussian derivative $L^1$ norm. Its upper bound $W$ follows from the original variables.

⟨1⟩2. **Positive lower bound.** At fixed real $E$ in that finite square, condition on all nonroot sites except the common mean of the four neighbours, fixing their centred differences. This independent mean has density bounded by $2M/\lambda$. The root-deleted inverse on these four sites is a fixed Hermitian matrix shifted by the mean before inversion. By a union over four intervals of radius $\lambda/32$ its norm is at most $32/\lambda$ with probability at least $1-4(2M/\lambda)(2\lambda/32)\ge1/2$. All required deletions are invertible almost surely by the finite polynomial argument. The real Schur centre at the root then has modulus at most $|E|+4\cdot32/\lambda$. The conditional Gaussian formula of 6A step 3 gives the lower bound for almost every $E$ after averaging. Finite continuity makes it pointwise.

⟨1⟩3. **Infinite volume.** Divide the diagonal version of (4.1) for the imaginary part by $\pi$ and average. Against continuous compactly supported tests the Poisson integrals tend to the respective measures, so $|n-n_N|\le C_{\rm ext}(N+1)^{-\kappa}$ almost everywhere by 1A. In particular the $n_N$ are uniformly Cauchy, since for two continuous functions the essential supremum of their difference is its supremum. Take the continuous limit. Choose $N=\lceil 8(h')^{-1/(1+\kappa)}\rceil$ and use the two approximation errors and the finite Lipschitz bound. This proves (12.1). The argument does not assert absolute continuity for the spectral measures of individual samples.

**12B. PROVED equivalences and sufficient conditions for the plateau.** Let $\mathcal C$ be a nonempty finite set of proposed critical energies and $r(E)=\min(1,\operatorname{dist}(E,\mathcal C))$. Put $\beta=1/\nu>0$ and $0\le e_d(E)=dD_{d-1}/dN\le1$. This conditional escape includes the continuous defect. No eigenfunction at a specified real energy is presumed.

⟨1⟩1. **Minimal integrated form.** For $s=d^{-\beta}$ let $A_0(s)=\{r\le s\}$, $A_j(s)=\{2^{j-1}s<r\le2^js\}$ for $j\ge1$. Write $a_j(s)=N(A_j(s))^{-1}\int_{A_j(s)} e_d\,dN$ with zero value for a null set. The exact necessary and sufficient upper condition is
\[
              \sum_{j\ge0}\frac{N(A_j(s))}{s}\,a_j(s)\le C_2
\]
for the corresponding $d$. The exact lower condition reverses this with $c_2>0$. This is an identity by partition, with no regularity or one-parameter scaling hypothesis. It explains which weighted average must be bounded if the following more informative local conditions are weakened.

⟨1⟩2. **Separate local inputs.** Set $H_1=\max(1,2W|\mathcal C|)$, $n_*$ the lower bound of 12A at $|E|=1+\max_{c\in\mathcal C}|c|$. Then $2n_*s\le N(r\le s)\le H_1s$ for $0<s\le1$. For the lower bound it suffices that $a_0(s)\ge c_3>0$. This gives $P_{d-1}(\infty)\ge2n_*c_3 d^{-\beta}$. More generally a lower bound for the average over $r\le L_2s$ works with factor $L_2$ whenever $L_2s\le1$. For the upper bound it suffices that $a_j(s)\le b_j$ with $\sum_{j\ge1}2^j b_j<\infty$, giving $C_2=H_1(1+\sum_{j\ge1}2^jb_j)$. For instance an upper bound $e_d(E)\le C_3(1+d r^\nu)^{-p}$ with $p\nu>1$ gives $C_2=H_1(1+2C_3/(1-2^{1-p\nu}))$. This needs only annular averages. A typical decay length without any bound on the distribution of leaked mass does not give these estimates. The upper conclusion forces full mass by 1A.

⟨1⟩3. **A controlled deterioration alternative.** If off $r<s'$ the integrated variation obeys
$\mathbb E|\omega_{xo}|(\{r\ge s'\})\le C_4(s')^{-p'}e^{-c_4(s')^{\nu'} |x|_1}$
for every $0<s'\le1$, $c_4,\nu'>0$, $p'\ge0$, then
\[
 P_{d-1}(\infty)\le H_1s'+
 C_4(s')^{-p'}(1+4/(c_4(s')^{\nu'}))^2e^{-c_4(s')^{\nu'}d/2}.
\]
Indeed use 1A on the missed set and the summability argument of 6A step 4 on the rest, reserving half the exponent to sum the two geometric series. Taking $s'=d^{-1/(2\nu')}$ gives exponent $1/(2\nu')$ with constant
$H_1+C_4(1+4/c_4)^2 k!(2/c_4)^k$,
$k=\lceil2+(p'+1)/\nu'\rceil$, using $e^{-x}\le k!x^{-k}$. This route permits decay rates deteriorating with energy, including the summation prefactor. No such input is established on the interiors of the benchmark bands.

**12C. PROVED equivalences for time.** Use the sum $\mathcal J$ of the two positive joint spectral measures of 2A on their respective currents, mass four. Write $H_2(s)=\mathcal J\{|E-E'|\le s\}$. With the convention at the diagonal given by continuity, define
\[
   I_L=\int \min(L^2,|E-E'|^{-2})\,d\mathcal J
                 =\int_{1/L}^\infty 2H_2(s)s^{-3}ds.
\]
Then
\[
      I_L/10\le\bar m_2(L/J)\le4 I_L,\qquad
      m_2(L/J)\le4 I_L,\qquad m_2(L/J)\ge (L^2/2)H_2(1/L).         \tag{12.2}
\]
Hence a one-sided bound on $I_L$ is necessary and sufficient up to these constants for the corresponding bound in ordinary mean.

⟨1⟩1. Integrate the exact instantaneous multiplier of 2A. The ordinary kernel is $2(1-\operatorname{sinc}(L\omega))/\omega^2$. For $|L\omega|\le2$, $\operatorname{sinc}(x)\le1-x^2/6+x^4/120$ by the alternating series, giving at least $L^2/10$. For $|L\omega|\ge2$ the kernel is at least $|\omega|^{-2}$. The upper estimates follow from $2(1-\cos x)\le\min(x^2,4)$. The last lower estimate uses $2(1-\cos x)\ge x^2/2$ through $|x|\le1$. The integral identity is Tonelli applied to the inverse square. In particular a bound $H_2(s)\le D_1 s^\theta$ for $s\le1$, $0<\theta<2$, gives $I_L\le (4+2D_1/(2-\theta))L^{2-\theta}$ for $L\ge1$. Conversely an upper estimate $C L^{2-\theta}$ in the mean for $L\ge1$ forces $H_2(s)\le10C s^\theta$ on this range. A lower cumulative bound $D_2s^\theta$ gives a pointwise lower bound $(D_2/2)L^{2-\theta}$.

⟨1⟩2. **Passing from two-sided mean to individual times.** If $c_5 L^b\le I_L\le C_5 L^b$ for $L\ge L_1$, $0<b<2$, let $k=(2C_5/c_5)^{1/b}$. The two minima defining $I_{kL},I_L$ agree outside $|\omega|\le1/L$. Hence $(kL)^2 H_2(1/L)\ge I_{kL}-I_L\ge C_5 L^b$. The instantaneous bounds are therefore $(C_5/(2k^2)) L^b$ and $4 C_5 L^b$ on this range. A lower bound in the mean by itself gives no such step in this argument.

**12D. PROVED scaling implications, CONDITIONAL application.** Suppose $\nu>1/2$. The prediction $b=1-1/(2\nu)$ follows in mean from the corresponding one-sided *averaged*, energy-resolved hypotheses below. These are imposed on a positive joint measure, avoiding any assumption of independent phases in the dynamics.

⟨1⟩1. Define $M_L(E)$ as the Radon–Nikodym derivative with respect to $N$ of the first marginal of $\min(L^2,|E-E'|^{-2})d\mathcal J$. It exists since the first marginal of $\mathcal J$ is at most $8N$ by cyclicity and the two current norm bounds. Its integral is $I_L$. Use $s=L^{-1/(2\nu)}$, $L\ge1$. If
\[
     \int_{r\le s} M_L\,dN\ \ge\ c_6 L\,N(r\le s),
\]
then $\bar m_2(L/J)\ge (n_*c_6/5)L^{1-1/(2\nu)}$ by (12.2). For an upper bound assume the corresponding inner average at most $C_6 L$ and the averages on $A_j(s)$ at most $C_6 L\, b_j'$ with $\sum_{j\ge1}2^j b_j'<\infty$. Then both ordinary and instantaneous upper bounds hold with coefficient $4H_1 C_6(1+\sum_{j\ge1}2^j b_j')$. In particular the diffusive saturation assumption $M_L(E)\le C_6\min(L,r^{-2\nu})$ gives the sum $2/(1-2^{1-2\nu})$. The proof simply sums positive contributions using 12B step 2. Two-sided control also gives instantaneous lower growth by 12C step 2. The exact minimal separate mean assumptions use the weighted sum of these annular averages as in 12B step 1 with $M_L/L$ in place of $e_d$.

⟨1⟩2. **Multifractal profiles.** If a conditional normalised spatial profile has cumulative mass in a ball of radius $r'$ bounded above by $C_7(r'/l)^{D_2'}$ for $1\le r'\le l$, $0<D_2'\le2$, then at $r'=\chi l$, $\chi=\min(1/2,(2C_7)^{-1/D_2'})$, at least half the mass remains outside for $\chi l\ge1$. Its second moment is at least $\chi^2 l^2/2$. With an upper second moment $C_8 l^2$ the dependence on $D_2'$ changes these constants and can change the return probability without changing the order of the second moment. With $l=r(E)^{-\nu}$ this gives a plateau lower bound on $r(E)\le(\chi/d)^{1/\nu}$, and the moment upper bound gives the plateau upper profile $\min(1,C_8/(d^2 r^{2\nu}))$ by Markov. With $l=\min(\sqrt L,r^{-\nu})$ this argument for time requires a link of the energy-resolved moment to $M_L$ or another positive decomposition with the same integrated bounds. A calculation for a single critical eigenfunction does not establish that link.

If instead the effective length grows as $L^{1/z}$ up to $r^{-\nu}$, replace $L$ in the moment hypotheses by $L^{2/z}$ and $s$ by $L^{-1/(z\nu)}$. The identical sum gives exponent $(2-1/\nu)/z$. If a critical contribution is suppressed by $r^\chi$ in the energy integral, $\chi\ge0$, the weight of $r\le s$ is between $2n_*s^{1+\chi}/(1+\chi)$ and $H_1s^{1+\chi}$ by integration about one critical energy using a nearest-point interval (for the lower bound take the two exterior half-intervals at the extreme points of $\mathcal C$). Use weights $2^{(1+\chi)j}$ instead of $2^j$ in the upper sums. Provided the other contributions meet the resulting upper bounds, the corresponding spatial and time powers are $(1+\chi)/\nu$ and $(2-(1+\chi)/\nu)/z$ when $2\nu>1+\chi$. These are implications of changed weights, with no assertion that multifractality causes such a suppression.


### 12E. A direct bridge between distance and time

**PROVED.** There is also a connection that requires no list of critical energies. Suppose at some fixed flux and $\lambda>0$ the plateau has full mass. Then at every integer $d,r\ge1$, $B\ge5$, $L\ge1$,
\[
 \bar m_2(L/J)\ \ge\ \frac{d^2}{4}\left[
 \frac14 P_{d-1}(\infty)-6P_{r-1}(\infty)
       -2e^{-(B-4)^2/(2\lambda^2)}-
          \frac{10^7(1+W^2)r^2 B}{L}\right].                      \tag{12.3}
\]
If $P_{d-1}(\infty)\le C d^{-a}$ for all $d\ge1$, $0<a<2$, $C\ge1$, then at every individual time
\[
 P_{d-1}(t)\le\frac{100 C}{2-a}d^{-a},\qquad
 m_2(t)\le\frac{10^6 C}{(2-a)^2}(1+|Jt|)^{2-a}.                     \tag{12.4}
\]
In particular a genuine two-sided plateau power strictly below two implies a positive lower power in the mean with no diffusion hypothesis.

⟨1⟩1. **A positive gap measure.** The point spectrum is simple almost surely. Indeed for any two sites partition a bounded interval into cells of mesh $s$. The sum of the expected two-site determinants is at most $\pi^2 W^2 s$ times the interval length by (10.3). A single atomic compression is below its containing cell in matrix order. Thus the supremum of its determinant over the interval vanishes almost surely by letting $s$ decrease, and intersecting over integer intervals and pairs proves the rank assertion. Measurably list the atoms by the quantiles of a fixed strictly positive convex combination of all site measures at rational probabilities inside jumps, testing the jumps by shrinking intervals and removing repetitions. Normalised nonzero columns give eigenvectors $f$, whose arbitrary phases do not affect any sum below.

Let $D_k=e^{ik X}$ in either coordinate. Write $\varphi(k,u)=\sum_x e^{ik x_j}p_{u/J}(x)$ for that coordinate. The operator $Y=U(u)^*D_k U(u)D_k^*$ is covariant. By mass transport,
\[
 \varphi(k,u)=\mathcal T(Y)=
 \mathbb E\sum_f |f(o)|^2
      \sum_g e^{iu(E_f-E_g)}|\langle f,D_k g\rangle|^2 .
                                                                    \tag{12.5}
\]
In fact send $\overline{f(x)}(Yf)(x)|f(y)|^2$ from $x$ to $y$ summed over $f$. Incoming absolute sums are bounded by one by Cauchy–Schwarz on the column product for each $f$, and outgoing sums give $Y_{xx}$ by Parseval. The site phases of $D_k$ under translation cancel in $Y$. This proves (12.5) and defines a positive probability $\nu_k$ on the differences. Its zero atom equals $\sum_x e^{ikx_j}\Pi_{xo}$ by ordinary averaging, since full mass allows the finite-site limit followed by truncation (the limiting inside masses exhaust one).

⟨1⟩2. **Off-diagonal gap control from the plateau.** For $s>0$,
\[
 \nu_k(0<|\omega|\le s)\le
   6P_{r-1}(\infty)+2e^{-(B-4)^2/(2\lambda^2)}
                  +10^5(1+W^2)r^2 B s .                            \tag{12.6}
\]
First discard $|E_f|>B$, at the stated cost by 1B.

⟨2⟩1. Average the launch $x$ over a square of side $r$ using covariance. Let $S$ be its union with the eight adjoining tiles. For an eigenvector $f$ put $m_f=\|\chi_S f\|^2$. The loss $1-m_f$, summed with launch weights and averaged, is at most $P_{r-1}(\infty)$ by geometry and 1A. At each $f$ consider the set of $g\ne f$ in the indicated gap range. Their sum of squared overlaps with $D_k^* f$ is at most $2(1-m_f)$ when $m_f<1/2$ by Bessel. Otherwise split at $S$ to bound it by
$2(1-m_f)+2\sum_g m_g$.
Writing $a_{fg}=m_f m_g-|\langle\chi_S f,\chi_S g\rangle|^2\ge0$, orthogonality and Bessel on the *outside* give $\sum_g|\langle\chi_S f,\chi_S g\rangle|^2\le1-m_f$. Thus the bound in both cases is at most $6(1-m_f)+4\sum_g a_{fg}$.

⟨2⟩2. For $s\le B$ cover $[-B,B]$ by at most $2B/s+1$ successive cells of length $s$ and enlarge each by $s$ on both sides. Each pair under consideration occurs in at least one such enlarged interval. Summing $a_{fg}$ over all ordered eigenvectors of an interval $I$ gives exactly the ordered sum of its two-site minors on $S$, by expanding $(\operatorname{Tr}\chi_S\mathsf P_I\chi_S)^2-\operatorname{Tr}((\chi_S\mathsf P_I\chi_S)^2)$ in both bases. The series converge by positivity and finite trace. After summing launch weights over the initial tile at most one remains per $f$, and the normalisation is $1/r^2$. By (10.3) the cost is at most
$4r^{-2}(3B/s)(9r^2)^2\pi^2W^2(3s)^2\le10^5 W^2 r^2 B s$.
For $s>B$ use the trivial bound one. This proves (12.6).

⟨1⟩3. **Window and spatial tests.** With time density $2(1-u/L)_+/L$ on $u\ge0$ the cosine transform is $\operatorname{sinc}^2(L\omega/2)$. The off-diagonal integral is bounded by the first two terms of (12.6) plus $4\cdot10^5(1+W^2)r^2 B/L$ by inserting (12.6) in the layer integral for $\min(1,4/(L^2\omega^2))$ (radii $2/(L\sqrt v)$ for $0<v<1$). Average the two directions equally and $k$ uniformly over $[0,2/d]$. The resulting spatial loss
\[
           h_d(x)=\tfrac12\sum_{j=1}^2(1-\operatorname{sinc}(2x_j/d))
\]
is at least $1/4$ outside $B_{d-1}$, and at most $\min(2,|x|_2^2/d^2)$ by integrating $1-\cos y\le y^2/2$. Apply this to $1-\Re\varphi$. The triangle density is at most twice the ordinary density. This proves (12.3) with slack.

⟨1⟩4. **Upper transfer.** At every time $1-\Re\varphi(k,u)\le2(1-\nu_k(\{0\}))$ by positivity. Averaging the spatial tests therefore bounds $P_{d-1}(t)$ by
$16\sum_x\min(1,|x|_\infty^2/d^2)\Pi_{xo}$.
The latter sum without 16 is $d^{-2}\sum_{l=1}^d(2l-1)P_{l-1}(\infty)$. Use $\sum_{l=1}^d l^{1-a}\le(1+1/(2-a))d^{2-a}$ by integral comparison to obtain the first bound of (12.4). Sum that bound with weights $2(2l-1)$ through $l=\lceil 8e(1+|u|)\rceil$ for the Euclidean moment. Beyond it the path estimate of 7A gives $P_{l-1}(t)\le e^{2(4e|u|-l)}\le e^{-l}$ by the absolute amplitude sum. The remaining sum is at most $4e/(e-1)^2<4$. Using $\lceil8e(1+|u|)\rceil\le23(1+|u|)$ gives (12.4).

**12F. PROVED implication.** If $c d^{-b'}\le P_{d-1}(\infty)\le C d^{-a}$ for $d\ge1$, $0<a\le b'<2$, $0<c\le1\le C$, put
\[
 \begin{split}
 K_1'&=(192 C/c)^{1/a},\qquad
 B_d'=5+\lambda\sqrt{2\log(64d^{b'}/c)},\\
 L_d'&=10^{10}(1+W^2)(K_1')^2 B_d' d^{2b'/a+b'}/c .
 \end{split}
\]
Then $\bar m_2(L/J)\ge(c/32)d^{2-b'}$ for all $L\ge L_d'$. In particular set $B_*'=5+\lambda\sqrt{2\log(64/c)}+2\lambda$ and $L_*'=10^{10}(1+W^2)(K_1')^2B_*'/c$. For $L\ge L_*'$ the lower bound is
\[
        \frac c{128}(L/L_*')^{(2-b')/(2b'/a+b'+1)}.               \tag{12.7}
\]

⟨1⟩1. In (12.3) take $r=\lceil K_1'd^{b'/a}\rceil$, $B=B_d'$. The first two errors cost at most $(c/32)d^{-b'}$ each. The last costs at most $(4c/1000)d^{-b'}$ using $r\le2K_1'd^{b'/a}$. The first assertion follows. For (12.7) use $B_d'\le B_*'d$ and take $d$ to be the floor of $(L/L_*')^{1/(2b'/a+b'+1)}$, at least half the unrounded value. These implications are much weaker than critical diffusion, but require only the spatial statement.


## 13. Where the upper-bound routes stop

### 13A. PROVED periodic implication with a direct norm limit

At the benchmark let $S_n=[-3n,3n-1]^2$ with periodic wrap, $n\ge8$ dyadic. The gauge fits since three divides $6n$. Delete $o$ and solve
\[
  w_n(E)=(K^{(o)}_{S_n}-E)^{-1}b_o,\qquad
  b_o=(A_\phi)_{\cdot o}\text{ off }o,\qquad E_n=4+\lambda\sqrt{2\log n}.
\]
Suppose the following estimate holds for some $C_9,b_9>0$.
\[
  \int_{-E_n}^{E_n}
     \Pr\{\max_{x\in S_n,\ |x|_\infty\ge n}|w_n(E)_x|>n^{-14}\}\,dE
              \le C_9 n^{-b_9}.                                    \tag{13.1}
\]
This is the periodic-response question of rung 3, with energy integral in hopping units (multiply its proposed constant in disorder units by $\lambda$). Then the plane has full mass and
\[
 P_{n-1}(\infty)\le
   2500 n^{-16}+\frac2n+
   \frac{W C_9 n^{-b_9}}{1-2^{-b_9}}+768 W^2 n^{-2} .                \tag{13.2}
\]
This proof compares successive periodic solutions directly. The rate in (13.1) is **open**.

⟨1⟩1. **Summable residuals.** Use the same nonroot variables in all squares. At fixed real energy there are almost surely no poles. When the $n$ test succeeds, embed the solution by zero in $S_{2n}$. Its residual for the equation there is a sum of at most $48n$ site terms of modulus at most $n^{-14}$ (remove the $24n$ directed wrap bonds and add outward bonds). By 1A applied on the larger deletion, the probability of inverse norm $>n^5$ is at most $288W n^{-3}$, by summing the interval counts over fewer than $144n^2$ sites. No independence between this event and the response is used. On joint success $\|w_{2n}-w_n\|\le48 n^{-8}$.

⟨1⟩2. **Actual root spectral measure.** Start within $[-E_n,E_n]$. On success at all dyadic scales from $n$ the solutions, extended by zero to the plane, converge in norm to a vector $w$ with exterior norm at radii $\ge n$ bounded by $6n^{-13}+48 n^{-8}/(1-2^{-8})\le50 n^{-8}$. For each fixed row pass to its eventual local equation to obtain $(K^{(o)}-E)w=b_o$. This places $w$ in the multiplication domain because the hopping is bounded. The vector $(1,w)$ therefore solves
$(K-E)(1,w)=(\lambda v_o-E-b_o^*w)\delta_o$.
If the coefficient is nonzero then $\int |a-E|^{-2}\,d\mu_o(a)<\infty$ by the spectral theorem. For any finite measure the set where this holds has measure zero. Indeed, in a bounded interval where the integral is at most $m$, each subinterval of length $s$ meeting the set has mass at most $ms^2$. Cover by consecutive such intervals and send $s$ to zero, then exhaust in the bound and the energy interval. Thus for $\mu_o$-almost every successful energy the coefficient is zero.

⟨1⟩3. All test failures depend only on $E$ and the nonroot variables. Conditional spectral averaging, $2E_n\le2n$, and the heat estimate of 1B give expected $\mu_o$-mass of failure or exterior energies at most
\[
 2/n+W\sum_{j\ge0}\left(C_9(2^jn)^{-b_9}+576 W(2^jn)^{-2}\right).
\]
Spectral poles on the countable set of finite deletions have zero marked mass by the same averaging. The successful energies carry eigenvectors by step 2. Simplicity follows from (10.3) as in 12E, without full mass, and their normalisation divisor is at least one. Charge $2500n^{-16}$ for their exterior mass and one on failure. This gives (13.2) and full mass by 1A. To use it at $R\ge7$ take the largest dyadic $n\le d$.

⟨1⟩4. **What a scale induction would have to prove.** A changing cover at scale $n$ of length at most $C_{10}n^{-b_{10}}$ together with a bound $C_{11}n^{-b_{11}}$ on the failure probability outside it gives (13.1), for example with $b_9=\min(b_{10},b_{11}/2)$ and $C_9=C_{10}+C_{11}(8+2\lambda\sqrt{2/b_{11}})$ by $\log n\le n^{b_{11}}/b_{11}$. The simultaneous-success argument above supplies the norm limit once this is known. The estimate on the residual uses good data at the smaller scale. It gives an error $48 n^{-8}$, already much larger than $(2n)^{-14}$, and supplies no independent new good data. Using a deletion norm bounded by a growing power cannot iterate that estimate to prove (13.1).

### 13B. An obstruction at marker zero

**REFUTED.** A vanishing bulk marker at the energy in question does not restore even the sign of the single-port quadratic energy change used for reciprocal hopping. The following is an exact open two-dimensional patch calculation. The Haar average is an auxiliary algebraic test. The disorder in the lattice problem remains Gaussian.

⟨1⟩1. **A zero-marker energy in the same model.** At $\alpha=1/3$, $0\le\lambda\le1/5$, take $E=100$. The cut has marker zero. For completeness, clip at 20 in absolute site energy. With the folded conjugation $k=.014$ the inverse norm is bounded by $1/(100-4-20-4(e^k-1))<1/75$ for all heights by the perturbation series. Hölder as in 8A gives column cost at most $6700$. The overflow uses (8.4) at $20/\lambda\ge100$, so the cost per residual is at most $.00531 e^{-(100^2-(23/8)^2)/2}$ and is absorbed. The same projection and integer-continuity proofs apply, and at zero coupling the projection is the identity.

⟨1⟩2. **Single-port algebra.** On an open square write $D=\operatorname{diag}(\lambda v_x-E)-A_\phi$ and $S=1+2iY^*(D-iYY^*)^{-1}Y$ with port columns in $Y$. This is unitary whenever defined, by the imaginary-part inverse identity $\Im G=G^*YY^*G$. Write it in blocks $\begin{pmatrix}D'&p\\q^*&b'\end{pmatrix}$ with the last port to close. Adding a real multiple $u'$ of that port's outer product to $D$ while removing its absorption gives $S'=D'+z(1-b'z)^{-1}p q^*$ with $z=(u'+i)/(u'-i)$ by the one-column inverse update. For a real function $f$ on ports shifted to vanish at the closing port, set $D_f=\operatorname{diag}f$ on those remaining. The energy $\frac12\sum_{a,j}|S_{ja}|^2(f_j-f_a)^2$ is $\operatorname{tr}(D_f^2-D_f D'D_f(D')^*)$ by unitarity. After closure use the same expression with $S'$ in place of $D'$. The mixed term averages to zero for uniform $z$ on the circle by the geometric series for $|b'|<1$. The averaged change is exactly
\[
                     -\frac{(p^*D_f p)(q^*D_f q)}{1-|b'|^2}.
\]
Symmetry of $S$ would make the numerator a square before the minus sign. Evenness in field only swaps the two factors.

⟨1⟩3. **Exact sign reversal.** Use the four vertices of the unit plaquette in order $(0,0),(1,0),(1,1),(0,1)$, $Y=1$, every real diagonal equal to one, and close the origin port. Write $z'=1-i$. The determinant of $z'-A_\phi$ is $(z')^4-4(z')^2+2-2\cos\phi=-1+8i$ by expanding along the cycle. The diagonal cofactor is $(z')^3-2z'=-4$. The forward and backward adjacent inverse numerators have moduli $|(z')^2-1+e^{\mp i\phi}|$ by the direct and three-step paths. Hence the scattering column squared moduli in cyclic order are
\[
          (1,\ 28+8\sqrt3,\ 8,\ 28-8\sqrt3)/65
\]
and the row swaps the adjacent entries. For the affine scalar $f(x)=x_1-x_2$ the two drift factors are opposite, of magnitude $16\sqrt3/65$. The averaged increase is $12/65$. The sign persists in an open neighbourhood by continuity, of positive probability for the independent Gaussians at any chosen $E$, including 100. This refutes the proposed pointwise sign substitute. It does not refute an estimate on a particular average over large resonant cells.

⟨1⟩4. **Actual Gaussian closure.** The sign obstruction also holds for a new independent Gaussian site energy, with no angular averaging. Take $E=-100$, $\lambda=1/5$. Step 1 applies with $|E|$ and the zero-coupling projection is now zero. Consider three remaining real diagonal entries equal to one. At the origin port use the deterministic diagonal $-E=100$ before adding its independent disorder, and keep absorption one at all four sites initially. Close the origin port and give that site its true diagonal $100+\lambda v_o$. Then the conditional mean energy **increases by more than $10^{-6}$**. The increase persists for an open set of the other three diagonals, of positive Gaussian probability.

⟨2⟩1. Use the all-ones diagonal configuration of step 3 as the reference for computing energy differences. Write $u'$ for the increment of the origin diagonal from one. With $f(x)=x_1-x_2$ as before, the difference from the reference after closure, and the difference with the port still absorbing, respectively equal
\[
 h_{\rm cl}(u')=\frac{8(-28(u')^2+51u'+84)}{65(16(u')^2+8u'+17)},
 \qquad h_{\rm op}(u')=\frac{-8u'(28u'-51)}{65(16(u')^2+8u'+65)}.
\]
To reproduce the calculation, the reference has $b'=(1+8i)/65$ and
$\operatorname{tr}(D_f p q^*D_f (D')^*)=(896+408i)/4225=:c'$ by the four-by-four inverse in step 3. For the remaining block $D'+r p q^*$ the difference is
$-2\Re(rc')+(768/4225)|r|^2$ by step 2 and the opposite drift factors. Use
$r=(u'+i)/(u'-i-b'(u'+i))$ when closed, and $r=u'/(u'-2i-b'u')$ when still open, by changing the increment to $u'-i$ in the closed denominator to retain absorption. Expansion gives the stated functions. The energy comparison uses the full unitary at either stage, with the test function zero at the origin whenever its port is present.

⟨2⟩2. The difference at the bare site is
\[
 h_{\rm cl}(99)-h_{\rm op}(99)
   =\frac{2976}{1911785125}>\frac{15}{10^7}.
\]
On $u'\ge90$ the second derivative of $h_{\rm cl}$ is
$64(64(u')^3+336(u')^2-36u'-125)/(16(u')^2+8u'+17)^3>0$.
Pair opposite values of the centred Gaussian increment on $|\lambda v_o|\le9$ and apply convexity. Elsewhere charge four for a decrease, since all port energies here lie in $[0,4]$ by the trace formula and Cauchy–Schwarz. Thus the loss relative to $h_{\rm cl}(99)$ is at most $8e^{-9^2/(2\lambda^2)}<10^{-8}$. All matrices with the stated ports open are invertible for real diagonals, since a kernel vector must vanish on the absorbing sites and the remaining single site is coupled to them. For explicit neighbourhoods change each of the other three diagonals by at most $10^{-8}$. At either stage the restricted inverse between these sites has norm at most one by $S=1+2iY^*G Y$ and unitarity, as does each factor from the sites to all open ports or conversely. The inverse identity then changes $S$ by at most $2\cdot10^{-8}$ in norm. The trace formula changes the energy at either stage by at most $8\cdot10^{-8}$, by two applications of the Hilbert–Schmidt inequality with $\|D_f\|_{\rm HS}^2=2$. Thus the gain remains above $10^{-6}$ on a set of probability at least $(2\cdot10^{-8} W e^{-100^2/(2\lambda^2)})^3$ by independence. This example concerns a conditional inequality. It does not fix the sign after averaging the other three sites or in a large system.


### 13C. Route inventory

1. **Periodic response.** Section 13A needs a small energy integral at *each* scale and permits moving bad sets. A fixed torus at one good energy does not provide it. Section 6 handles simultaneous contraction on covered energies, and (6.4) isolates the unproved deterioration of coverage.
2. **Multiscale analysis.** The Wegner input on a patch of $m$ sites is $\Pr\{\operatorname{dist}(E,\operatorname{spec})\le v\}\le2Wmv$ by 1A. It controls poles and does not make typical centre-to-boundary entries small. Section 10 rules out any uniform initial estimate sufficient for full exponential decay at the benchmark. One would need an estimate with exceptions of quantitatively decreasing *total weight*. No such initial estimate and continuation of its energy coverage were found.
3. **Fractional moments.** Section 8 does handle a strip around one cut. Section 12B step 3 gives the precise implication of controlled deterioration. There is no list of critical energies with that estimate here. The absolute path proof in 6B at $\lambda=.2$ has $3c>1$ and cannot be summed. The failure of the uniform criterion at this point is independent of quadrature accuracy.
4. **Closing resonant cells.** The indefinite term and the direct conditional Gaussian increase in 13B prevent a pointwise extension of the zero-field energy argument. Reciprocal transmission could be replaced by a bound on the weighted *negative part of the product* of the two drift factors, summed over successive closures with summable relative error. A zero value of the index supplies no pointwise such bound. Neither a summed compensation nor a decrease through all noncritical bands is shown here.
5. **What the earlier rungs supply.** The band obstruction, high-disorder criterion, energy averaging and absence of an atom at fixed energy that matter here were proved afresh. The earlier bulk draft suggests a wider certified strip and a larger numerical constant in the $R^{-2}$ floor. The earlier wall draft treats directed motion and slowing on wall intervals. Neither proposal contains a proof of the bulk critical cover, of the weights in 12B or 12D, or of any positive upper exponent at the working point. There is no inference of bulk velocity from a wall velocity. The proof in §§2–5 instead uses the square in the full plane.

### 13D. Refinements of the regime statement

**PROVED.** The parameters in (10.5) can be selected to approach one fixed boundary from the exponentially confined side. A different, fixed-parameter, power bound holds for a specified *time-weighted* channel, distinct from the plateau.

⟨1⟩1. Let $\lambda_c$ be the largest point in $[1/5,32]$ failing every uniform test of 6A at the fixed third flux. It exists by 10B and relative openness. Choose the **last** passing grid point for the finite observation in 10B step 2 instead of the first. The same continuity argument applied between $\lambda_c$ and 32 gives a passing point strictly above $\lambda_c$. The value at $\lambda_c$ exceeds $2Z^{-1600}$, so the grid-neighbour error cannot cross back through it. The largest such grid choice tends to $\lambda_c$ since every cluster point fails the uniform criteria. This is a fixed accumulation point with a computable sequence approaching it. There is no computable rate of approach asserted.

⟨1⟩2. At the benchmark consider the ordinary convex integral $\int_0^\infty \Phi_{u/J}(1+u)^{-2}du$ with total weight one. Its population tail $\mathcal B_R$ satisfies for $R\ge R_0$
\[
       \frac{c_0}{36L_0'' R^9}\le\mathcal B_R\le \frac5d .
\]
For the lower bound integrate over $[L,2L]$ with $L=L_0''R^7$, using (10.1) and the minimum density $(1+2L)^{-2}\ge1/(9L^2)$. Above, integrate $\min(1,4u^2/d^2)$ from 2A against the given density, splitting at $d$. This example has fixed parameters but changes the time weighting. Neither it nor the varying-parameter theorem resolves the prescribed fixed-parameter plateau.


⟨1⟩3. **Matching powers in the joint limit.** In fact a second rule, still using only one finite square and its time evolution, gives a rational $\widetilde\lambda_R>\lambda_c$ for $R\ge10^{12}$ with
\[
  \left| Z^{1610} P_R(\infty;\widetilde\lambda_R)-1\right|
                     \le 2Z^{-50},\qquad Z=10^6d.                  \tag{13.2a}
\]
Here is the extra comparison that removes the two powers lost in (7.1). Let $\mathcal A_R'$ be the ordinary *mean* of the finite escape through $L_*$ in 7A. Whenever $\mathcal M_R\le2Z^{-1600}$ its proof gives $|P_R(\infty)-\mathcal A_R'|\le Z^{-1700}$ by the same telescoping with the absolute initial mean error.

⟨2⟩1. At $\lambda_c$ we have $\mathcal M_R>2Z^{-1600}$. At 32 we have $\mathcal M_R<Z^{-1610}/2$ by the estimate of 10B step 1 with $1610$ in the exponent, since $1610\log_2(10^{18})+60<6\cdot10^7$ and the derivative comparison still holds. Take the last point between them at which $\mathcal M_R=Z^{-1600}$. At that point (7.2) and the mean comparison give
\[
 \mathcal A_R'\ge Z^{-1600}/(40d^2)-Z^{-1700}>2Z^{-1610}.
\]
Between that point and 32 the maximum is at most $Z^{-1600}$ by continuity. The mean is continuous, so it equals $Z^{-1610}$ somewhere in this interval.

⟨2⟩2. Take a rational subdivision as in 10B step 2 with $Z^{-1660}$ in place of $Z^{-1600}$ in the mesh. Enclose both finite statistics to absolute error $Z^{-1660}/10$ by 7B, using the same representative values and time cells, weighted by their lengths for the mean. Take the last grid point whose approximations satisfy
\[
     \widehat{\mathcal M}_R\le (3/2)Z^{-1600},
       \qquad |\widehat{\mathcal A}_R'-Z^{-1610}|\le Z^{-1660}.
\]
At the first grid point to the right of the exact crossing, allowing equality, both conditions hold by the same Lipschitz bound as in 10B. Thus the selection is above $\lambda_c$ and the unrounded maximum guarantees passage in 7A. The sum of the selection tolerance, rounding and mean comparison errors gives (13.2a). As in 10B step 3 a fixed passing neighbourhood cannot contain a subsequence, so $\widetilde\lambda_R\to\lambda_c$. The matching exponent was imposed on a finite observation, at varying parameters. Equation (13.2a) does not identify a power of the plateau at $\lambda_c$.


### 13E. How much energy must the finite tests miss?

**PROVED.** At the benchmark, also at negative third flux with $\lambda=1/5$, there is one $E_*\in[-100,100]$ such that at **every** $m\ge1$,
\[
 \left[E_*-\tau_m,E_*+\tau_m\right]\ \subseteq\ I_m^c,\qquad
 \tau_m=\frac{\lambda\sqrt{\log(m+1)}}{300m}.
                                                                    \tag{13.3}
\]
This holds simultaneously for the test $q\le1/2$ of 6C with any choice of wrap phases and open boundaries. Consequently the missing mass is at least
\[
  \frac{M}{300}\exp[-(101+128/\lambda)^2/(2\lambda^2)]
                           \frac{\sqrt{\log(m+1)}}{m}.
\]
Thus (6.4) can only apply with $\beta<1$ there. This is a lower bound on the weight **uncertified by the test**. There is no lower comparison of the actual escape with that weight in the proof.

⟨1⟩1. **One energy at all radii.** For $|E|\ge100$ the clipping argument of 13B step 1 works in any open square, with $100$ replaced by $|E|$ in the denominator. The folded weight, column and overflow estimates require no lower bound on the degree. Hence on the rim $\mathbb E|G^{B_n}_{oy}(E)|^{2/3}\le112000e^{-n/2500}$ by Fatou as the height vanishes, using almost sure invertibility. From 6A step 1 the $7/8$ moment is at most $8\cdot16^{7/8}<128$. Interpolate by Hölder to bound $F_n(E)$ by $(112000e^{-n/2500})^{3/5}128^{2/5}$. This gives $q<1/2$ for $n=10^7$ since the exponential in $q$ is then $e^{-800}$.

For each fixed size and boundary rule the set of energies where $q<4(n+1)^{1/4}$ is open by the continuity in 6C. If those sets covered $[-100,100]$, a finite subcover and the preceding exterior test would give exponential confinement by the relaxed form of 6A. This contradicts 10A. Thus some $E_*$ fails every strict relaxed test. The compactness argument allows even the union over all fixed wrap phases.

⟨1⟩2. **Spread the failure by a Gaussian shift.** For a fixed $n$ and boundary rule choose $y$ attaining the maximum at $E_*$. Write $X'=|G^{B_n}_{oy}(E_*)|^{3/4}$, $Z''=\sum_{B_n}v_x/(2n+1)$, a standard Gaussian in the second definition. By step 1 and the weak tail bound in 6A,
\[
 \mathbb E X'\ge 64\cdot10^{-36}(n+1)^{3/4}n^{-9},\qquad
 \mathbb E[X'\mathbf1_A]\le64\,\Pr(A)^{1/4}.
\]
The second inequality follows by integrating the smaller of $\Pr(A)$ and $16/v$ in the layer formula at entry modulus $v$. Discard $|Z''|>48\sqrt{\log(n+1)}$. This costs at most $64\cdot2^{1/4}(n+1)^{-288}$ by the Gaussian exponential moment, below half the first lower bound since $(n+1)^{279}\ge2^{279}>10^{80}$.

For $|\tau|\le\tau_m$ and $n\le m$ put $t''=(2n+1)\tau/\lambda$, of modulus at most $\sqrt{\log(n+1)}/100$ since $\sqrt{\log(x+1)}/x$ is decreasing for $x\ge1$ by differentiation. Translate all the Gaussians to evaluate the expectation for the same entry at $E_*+\tau$. It equals
$\mathbb E X'\exp(-t''Z''-(t'')^2/2)$.
On the retained set the density factor is at least $(n+1)^{-1/2}$. Consequently $q(n,E_*+\tau)\ge 4\cdot2^{-1/3}(n+1)^{1/4-1/6}>1/2$. This proves (13.3). Integrate the positive bound in 12A over the interval to get the mass assertion.

⟨1⟩3. **What this identifies.** A critical energy candidate can thus be selected without a prior list. Even a polynomially small response there suffices for (13.3), which is why this argument cannot supply the constant-height escape peak of 11B. In particular failure events in (13.1), which involve a different response with the root deleted, have not been compared from below with the whole missed interval.


### 13F. A bulk constraint on the localisation length

**PROVED.** For $E_*,\tau_n$ of 13E let $Z_n'=10^6 n$ and $\mathcal A_n=\{x:n\le|x|_\infty\le n+1\}$. For every $|E-E_*|\le\tau_n$,
\[
 \Pr\!\left\{\inf_{0<\eta\le(Z_n')^{-120}}
       \|\chi_{\mathcal A_n}G(E+i\eta)\delta_o\|\ge(Z_n')^{-64}\right\}
                         \ge\tfrac12 (Z_n')^{-40}.                  \tag{13.4}
\]
The event is measurable by continuity at positive height. In particular any uniform fractional-moment estimate on $[-101,101]$ of the form
\[
 \mathbb E |G_{xo}(E+i\eta)|^p
        \le A\,r(E)^{-s_1}\exp[-a_2 r(E)^{\nu_1}|x|_\infty],
 \quad 0<\eta\le1,\quad r(E)>0,                                    \tag{13.5}
\]
with $r$ from 12B for a finite set $\mathcal C$, $0<p\le2$, $A,a_2>0$, $s_1,\nu_1\ge0$, must have $E_*\in\mathcal C$ and $\nu_1\ge1$. The same conclusion holds if (13.5) holds for almost every energy. This constrains a decay length defined by the uniform upper estimate. It does not identify a plateau exponent with $1/\nu_1$.

⟨1⟩1. **Open square event.** Write $Z=Z_n'$ within this proof. Choose the rim site maximising the open $F_n(E)$. By (13.3) this moment exceeds $10^{-37} n^{-9}$. The event that the real inverse entry has modulus above $Z^{-13}$ has probability at least $Z^{-40}$, since otherwise the moment would be at most $Z^{-39/4}+64Z^{-10}$ by the layer bound in 13E. Exclude open spectral distance below $Z^{-50}$, with probability at most $2W(2n+1)^2 Z^{-50}\le Z^{-40}/2$ by 1A. On the remaining event, simultaneously through height $Z^{-120}$, the open inverse has norm at most $Z^{50}$ and the rim entry changes by at most $Z^{-20}$ by the inverse identity. This uses the finite real Hermitian symmetry to work with the column at $o$.

⟨1⟩2. **Compare with the plane.** Restrict its column equation to the open square and invert. The open rim entry in modulus is at most $(1+4Z^{50})\|\chi_{\mathcal A_n}G(E+i\eta)\delta_o\|$ since all crossing bonds start in that annulus and their matrix norm is at most four. The lower bound $Z^{-13}-Z^{-20}$ proves (13.4). The event used depends only on the square, with no restriction on the exterior.

⟨1⟩3. **Length consequence.** At any of the stated heights the sum over the annulus of mean $p$ powers is at least $\tfrac12 Z^{-40-64p}$ by (13.4) and $p\le2$. Thus wherever (13.5) applies in that interval,
\[
 a_2 n r(E)^{\nu_1}\le
      (40+64p)\log Z +\log(48n A)+s_1\log(1/r(E))
\]
using $|\mathcal A_n|\le24n$. For each $n$ choose such an energy in $[E_*+\tau_n/2,E_*+\tau_n]$. If $E_*$ were outside the finite set then $r$ would be bounded below there eventually and the inequality would fail. Once $E_*$ belongs to the set, for all sufficiently large $n$ the distance lies between $\tau_n/2$ and $\tau_n$ by isolation. For $\nu_1<1$ the left side then dominates every constant times $\log Z$ while the right side is bounded by the displayed expression with $r=\tau_n/2$ in its logarithm, a contradiction. This makes precise an obstruction to fast energy coverage. The polynomial probability and size in (13.4) fall well short of a typical, normalised escape estimate.


## 14. Checks, reproducibility and reading record

**14A. Exact computation.** Run from the repository root with Python 3, NumPy and SymPy installed, with assertions enabled.

~~~sh
bash theory/large_t/scratch60/run.sh
~~~

The saved output is in theory/large_t/scratch60/checks.txt. The shell script runs the four files below in order, at nice level 10, with numerical libraries limited to a single thread and virtual memory capped at 4,500,000 KiB per process. No sample estimates, floating point bounds, fitted exponents or numerical size extrapolations enter this report.

1. **finer.py** proves (8.7) as detailed in 8B. It uses 1,088 numerator cells, 2,049 pole classes, 2,049 integration cells including padding and 23 cuts. The first 20 upper percentages end in $17,14,11,8$. The extra three are unused. The dense products are nonnegative signed-64-bit integer products with checked capacity.
2. **branch.py** computes the branch second moments and four-neighbour sum in 8A step 5. There are $21^3$ outer triples for each pattern of three active sites, 20 possible first low values, 32 flag configurations at the next shell and 16 final choices of the four high flags. The upward ceiling of the last sum is $261367/10^7$. **constants.py** verifies the clean inverse and perturbation estimates and the one-site overflow majorant with rational arithmetic. The first row gives $K<6700$, contraction $<47/50$, resulting sum $\le111667$ before rounding up in (8.1). The extra row for scale $201/200$ is unused. These three programs adapt the earlier clipping calculations. All estimates needed to interpret their inputs and outputs are in §8.
3. **audit.py** checks the complex update (2.5) at all nine entries of one row on an open $3$ by $3$ square at flux $\pi/2$ and the centred diagonal phase identity of 2C, using rational real and imaginary parts. It checks the coefficient determinant of 3A, several scalar constant inequalities, and the exact plaquette algebra of 13B for both angular averaging and Gaussian closure over $\mathbb Q(i,\sqrt3)$. These finite calculations test identities and bounds. Only the plaquette sign itself is asserted for that finite configuration. The plane proofs do not extrapolate it.
4. The $8193$ by $8193$ open square at $\lambda=32$ in 6B passes by a deterministic sum over all lengths. The rational check uses $12^4/40^3<(9/10)^4$ and $5(2\cdot10^{12}4096^3)^3(9/10)^{4096}<1$. There is no need to store this square. The integration prescriptions in 6B, 7B and 10B are finite algorithms only. The latter two have not been run on the large prescribed sizes.

**14B. Sources and level of reading.**

- I used the model, conventions, goals and project rules in CLAUDE.md, NORTH_STAR.md, the dictionary and the common and individual briefs. I consulted the record and open-problem list for scope. There is no reliance on a zero-field node, a new referee decision, or an unpublished mathematical input. The spectral theorem, the calculus of Hilbert-space projections and basic integration and complex analysis are used in their usual forms.
- I read selected arguments and statements in the local large-time reports and reviews. In 56 and its two reviews I used the discussion of the single-port sign. In 57 and its review I used the distinction between an averaged population and a transfer based on a further hypothesis. In 58 I used the clipping, index, lower-tail, basis and conditional localisation arguments, and in 59 the resolvent and periodic-test arguments and the list of obstructions. I consulted the available follow-up review material as leads. These readings were at section level, without auditing entire reports or relying on their correctness. The estimates, reductions and examples used here have their own proofs. In particular 2A–5A address the whole plane without a wall, and 13A passes from real periodic solutions to the plane by a direct norm comparison.
- I consulted the magnetic literature notes LIT6 as a guide. For the energy integration heuristic I read the relevant full-text portion of [Nandkishore and Potter, *Marginal Anderson localization and many-body delocalization*, §II, equations (2)–(3)](https://arxiv.org/pdf/1406.0847). It treats the crossover between diffusion and saturation of the second moment. Section 12D states an integrated hypothesis for the actual channel and does not infer a site plateau from a proposed fraction of extended states.
- For the critical profile I read the abstract, opening formulae and relevant discussion in [Huckestein and Klesse, *Wave-packet dynamics at the mobility edge in two- and three-dimensional systems*](https://arxiv.org/pdf/cond-mat/9805038), full-text excerpts. The reported network calculations are sampled numerical evidence for critical packet profiles. The cumulative bound in 12D is a separate hypothesis about a normalised profile, with an explicit range and a needed second-moment upper bound. Neither physics reference is a proof input.

## 15. What I would try next

**One target.** At $(1/3,1/5)$ prove that for some explicit $A_{12}<\infty$ and $b_{12}>0$, for all $0<s\le1$,
\[
   \mathcal J\{|E-E'|\le s\}\le A_{12}s^{b_{12}} .                  \tag{15.1}
\]
Here $\mathcal J$ is the sum of the two current measures in 12C. I would accept any $0<b_{12}<1$. This would give a pointwise upper bound $4(4+2A_{12}/(2-b_{12}))(JT)^{2-b_{12}}$ for $JT\ge1$. It still makes sense if a continuous component survives. It is the first power improvement over 5A and avoids assuming critical energies or exponential localisation.

**Why this step.** The proof of 5A pays for a tiny absolute drop of the current in one of many consecutive scale intervals. That gives a logarithm. A sufficient strengthening is a relative drop at a fixed ratio, for example $q_{2s}\le(1-\delta_{12})q_s$ for both coordinates for $s\ge s_0\ge1$ with $0<\delta_{12}<1$. Indeed the multiplier at $1/r$ is at least $1/2$ on the gap interval of radius $r$, and $q_{s_0}\le2$. Iterating to the largest $2^js_0\le1/r$ gives (15.1) with $b_{12}=\min(1/2,-\log_2(1-\delta_{12}))$ and $A_{12}=8(2s_0)^{b_{12}}$, using total mass four for larger $r$. The vulnerable point is the loss in converting a small commutator to a scalar statement. In (2.5) the diagonal error divided by $\sqrt{D_x}$ loses a square root after averaging. The next comparison would have to keep the current weights through that resampling and the elimination of the interior in 3A. Replacing the scale selection by a fixed ratio in the present inequalities does not give a contraction.

**One exact calculation I would do first.** Test whether the square-root loss is necessary in the *integrated one-variable* part of the update. At a fixed energy and exterior each incoming or outgoing diagonal current at the changed site is a fixed real number times $D_x(\theta)=\beta/((\theta-a)^2+\beta^2)$, because the column direction is independent of $\theta$. Thus its squared error divided by $D_x$ is a fixed multiple of this same Poisson weight. The remaining entry dependence after clearing denominators is affine in the changed real variable, as is visible from (2.5). For a real Gaussian site energy, compute the smallest eigenvalue of the two-by-two moment matrix of $1,(\theta-a)/\beta$ with weight $D_x$ normalised to mass one, before and after restricting to $|\theta-a|\le2\beta$. I would enclose the ratio of the two smallest eigenvalues on $|a|\le2\lambda$, $2^{-12}\le\beta/\lambda\le1$. Use $256$ equal intervals in $a/\lambda$ and $64$ intervals in each of 12 dyadic ranges of $\beta/\lambda$, giving $196608$ parameter cells. With $4096$ integration cells per range of the variable after $t=\arctan((\theta-a)/\beta)$ this is $805306368$ cell evaluations per matrix, using interval enclosures and the quadratic formula. One can equivalently integrate in $\theta/\lambda$ between $-12$ and $12$ splitting at the poles' real centres and the two restriction endpoints. Outside this interval the unnormalised integrals in units $\lambda=1$ are at most $2^{12}\cdot 2e^{-72}$ entrywise since $|z|/(1+z^2)$ and $z^2/(1+z^2)$ are at most one. Compute the normalisation separately. An analytic estimate as $\beta$ decreases and a charge for the complementary $a$ range would still be needed. This calculation tests a local inequality used in a potential proof. It cannot certify (15.1) by itself.

**Odds, subjective and independent of the certificates.** My probabilities at the benchmark are 85% for (15.1) with some power, 8% for proving it in the next campaign, 75% for full mass, 60% for some positive upper plateau exponent, 70% for a lower exponent strictly below two, 45% for matching upper and lower powers without logarithmic corrections, and 35% for a single $\nu$ giving both exact orders of 12B and 12D. I put 35% on (13.1) with some positive exponent and 20% on the missed-mass hypothesis of 6C. No implication between those two hypotheses is assumed. These are judgements about the infinite system. None of the finite checks measures those probabilities.

