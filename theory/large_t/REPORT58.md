# Report 58. A lower bound on escape in a magnetic field

**Rung 2 · 12 December 2026 · Research draft for a referee of the other model**

## Summary

PROVED means there is a proof in this draft, subject to that review. No status in the record changes. The model is the square lattice with uniform flux and independent standard Gaussian site variables. I use $u=Jt$ for time in hopping units.

1. **PROVED, computer-assisted.** On the infinite plane at $\alpha=\pm1/3$, for **every** $0<\lambda=\sigma/J\le .206$, integer $R\ge0$ and $N\ge R_*$,
   \[
   P_R(\infty)\ge\frac{3}{35000\max(R,R_*)^2},\qquad
   \sum_{R=0}^N(2R+1)P_R(\infty)\ge
     \frac{3+6\log((N+1)/R_*)}{35000}.
   \]
   Take $R_*=55000$ through $.201$, and $3000000$ above it. Hence a power upper bound requires $a\le2$. Each of three disjoint energy windows contributes. Escape includes any missing atomic mass. At $1\le R\le1/(375\lambda)$ there is also a $10^{-4}$ floor. Sections 2–4 and 10 give the gap, the correlator outside the windows and strict escape ceilings. At the lower cut $-(1+\sqrt3)/2$ the certified strip half-width and spatial exponent are $.003,.002$ through $.201$ and $.00005,.00005$ through $.206$. Rerun all proof arithmetic from the root with `bash theory/large_t/scratch58/run.sh` (Python 3 and NumPy, integer and rational operations, saved output `scratch58/checks.txt`).
2. **PROVED.** In this model a bounded spectral interval with exponentially decaying mean projection and nonzero Chern marker gives $1/(35000R^2)$ at each radius above the explicit onset in §5. A finite energy partition gives (6.1) with $c_0=1/3125000$. At one third the ordinary time mean of $m_2$ is at least $(3c_0/12)\log(JT/(L_{\rm w}R_*^6))$ for $JT\ge L_{\rm w}R_*^6$, with $L_{\rm w}$ in §7 and a factor $1/(e-1)$ for Abel. Instantaneously $m_2(t)\to\infty$. Section 8 gives an evaluable lower bound at every time and logarithmic growth outside sets with explicit measure bounds. A uniform logarithmic rate for all large times is **open**.
3. **PROVED.** At every flux and every positive disorder the instantaneous channel converges against compact tests on trace-class inputs to atomic pinching averaged over disorder. Trace-norm convergence on every input is equivalent to full mass. In the defect case weak trace-class convergence already fails at the launch. Section 9 proves why the band and marker data alone cannot decide the alternative or improve two. For this Hamiltonian full mass and any positive lower bound on the decay exponent remain **open**.
4. **PROVED.** Every reduced rational with denominator at least three has an internal clean gap. Every internal gap has nonzero marker, including at irrational flux (existence there uses the published Ten Martini theorem). For half-width $\delta$ capped at two take $\lambda\le .9\delta/\sqrt{2\log(10000/\delta^{4/3})}$, with factor two in place of three in the escape bound. Section 4C gives a small-field gap explicitly. The argument does not apply at zero or half flux. I recommend $(1/3,.2)$ for the next benchmark.
5. **REFUTED.** For a wall site launch, signed mean drift vanishes by symmetry. Section 12 gives a coherent-input conjecture and a separate **conditional** implication from a recent edge-spectrum preprint.

## 1. Notation and elementary spectral facts

| Dictionary | Use here |
|---|---|
| $H,A,\widetilde H$ | insert the Peierls phases of the brief. $K=H/J=K_0+\lambda V$, $K_0=-A_\phi$, $V=\operatorname{diag}(v)$, $\phi=2\pi\alpha$. |
| energy, resolvent and time | $J$ units, $G=(K-z)^{-1}$, $u=Jt$, $L=JT$. In §8 only, the gap argument is given in $\sigma$ units with $s_t=\sigma t$, $h=1/\lambda$. |
| $\mathsf P_I$, marks | spectral projection in the indicated units. $b_j=u_j(x)\overline{u_j(o)}$, ratios complex. $P$ without a subscript is a projection. $P_R$ is always escape, $d=R+1$. |
| $\mathcal T$, coordinates | $\mathcal T(B)=\mathbb E B_{oo}$ with ordinary internal trace when there are fibres. $X,Y$ are multiplication by the two coordinates. $\partial_j B=[X_j,B]$. $m_2$ uses Euclidean distance. The lower bounds also hold with sup distance. |

On $\ell^2(\mathbb Z^2)$ put $A_\phi(x+e_1,x)=1$, $A_\phi(x+e_2,x)=e^{i\phi x_1}$, with adjoints on reverse edges and zero otherwise. Take $J,\sigma>0$ (allow $\sigma=0$ for clean comparisons), $\lambda=\sigma/J$, $v_x$ independent standard real Gaussian with density $\rho(v)=M e^{-v^2/2}$, $M=(2\pi)^{-1/2}$. The evolution $U=e^{-iuK}$ gives $\Phi_t(\varrho)=\mathbb E U\varrho U^*$, $p_t(x)=\mathbb E|U_{xo}|^2$, $B_R=\{|x|_\infty\le R\}$, $P_R(t)=1-\sum_{B_R}p_t(x)$, $m_2(t)=\sum_x |x|_2^2p_t(x)$. The ordinary and Abel windows have measures $\mathbf1_{[0,T]}dt/T$ and $\mathbf1_{[0,\infty)}e^{-t/T}dt/T$ respectively. All constants are rounded outwards. The bulk arguments use no unrefereed mathematical assertion. The separate edge implication in 12B is conditional. In particular we give new proofs of the magnetic convergence and of the obstruction. Report 57 suggested the choice of invariant and using two propagation steps in place of real signs.

**1A. PROVED.** The atomic definition, spectral averaging, translations and limits used below hold also in the presence of the field.

⟨1⟩1. Real multiplication by the field of site energies is self-adjoint on its multiplication domain. The hopping has norm at most four by row and column sums. Finitely supported vectors form a core by truncation. Open restrictions extended by the exterior diagonal agree eventually on each core vector. Applying the resolvents to the dense image of that core under $K-z$, and using $1/|\Im z|$, proves strong resolvent convergence. Continuous compactly supported spectral tests converge by the resolvent algebra. Site spectral measures then converge weakly since their masses are fixed. The same applies to matrix elements by polarisation with $1,i$ and to products by tightness and approximation by finite sums of tensor products on compact rectangles. The spectral kernels are measurable, first for continuous tests and then by the monotone class argument for Borel sets. The same core argument works for varying coupling or flux tending to a limit. For a fixed spectral cut without an atom, approximate its indicator in the scalar spectral measures from above and below, with the tails controlled by tightness. This proves convergence of projection entries there.

⟨1⟩2. Write $\omega_{xy}(I)=(\mathsf P_I)_{xy}$ and $\mu_y=\omega_{yy}$. Orthogonality gives $\|\omega_{xy}\|_{\rm TV}\le1$ by Cauchy–Schwarz on partitions. In a product of two such measures the ordinary or Abel time kernel tends boundedly to the indicator of equal energies. Fubini gives exactly the sum of products of atomic matrix elements, including when there are degeneracies. In particular
\[
 \Pi_{xo}=\mathbb E\sum_E|\mathsf P_{\{E\}}(x,o)|^2,\quad
 P_R(\infty)=1-\sum_{B_R}\Pi_{xo},\quad
 \sum_x\Pi_{xo}=\mathcal T(\mathsf P_{\rm pp}).
\]
For a bounded interval $I$ define
\[
 D_R(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_R}\Pi_I(x,o).
\]
Here $\Pi_I$ restricts the atomic sum to $E\in I$. Thus $D_R$ is nonnegative, counts continuous mass in $I$, and is additive on disjoint pieces. These equalities concern the lattice itself.

⟨1⟩3. With all variables except $v_y$ fixed, Schur elimination gives $G_{yy}=1/(\lambda v_y-\zeta)$ with $\Im\zeta\ge\Im z>0$, from the positive imaginary part of the complementary resolvent. Off-diagonal entries in its row and column have the same denominator with numerator independent of $v_y$. Integrating $\Im G_{yy}/\pi$ against the site density costs at most $M/\lambda$ by the Poisson integral. Taking heights to zero against continuous tests gives $\mathbb E_{v_y}\mu_y(I)\le M|I|/\lambda$ for Borel sets. This also covers a Borel null set depending only on the other potentials. A fixed energy carries no spectral projection almost surely by countability of the sites.

⟨1⟩4. The shifts $|x\rangle\mapsto e^{i\phi a_1x_2}|x+a\rangle$ preserve the clean hopping and translate the potential. Hence covariant matrix products have a trace per site. For finite products of bounded operators group them first in two factors. Absolute summability of the entrywise trace pairing follows by Cauchy–Schwarz in the row and column and expectation. Translate each summand to move the intermediate site to zero, cancelling the phases. This proves cyclicity, also for rectangular operators between covariant fibres of finite expected dimension per site. More generally the equality of expected mass sent from zero with expected mass received at zero follows for every nonnegative invariant transport by summing $\mathbb E m(0,x)=\mathbb E m(-x,0)$. Signed transports below have an absolute bound first. Write $\|B\|_2^2=\mathcal T(B^*B)$ for this trace norm of order two, distinct from operator norm $\|B\|$. In particular $\|AB\|_2\le\|A\|\|B\|_2$ and $\|BA\|_2\le\|A\|\|B\|_2$ by positivity and cyclicity, using uniform operator bounds.

## 2. A gap estimate for any flux, and the conversion to spectral bounds

**2A. PROVED.** If $\operatorname{dist}(E,\operatorname{spec}K_0)\ge\delta$, $0<\delta\le2$, put
\[
 \lambda_g(\delta)=\frac{.9\delta}{\sqrt{2\log(10000/\delta^{4/3})}}.
\]
For $0<\lambda\le\lambda_g(\delta)$, $s=2/3$, $w=\delta/1000$, and either sign of nonzero height,
\[
 \sum_x e^{w|x-y|_1}\mathbb E|G_{xy}(E+i\eta)|^s\le B,\qquad B=16000/\delta^2 . \tag{2.1}
\]
The following proof includes the estimates used with a different clipping in §3.

⟨1⟩1. **Gaussian overflow.** For $A_0\ge23/8$, $z'\in\mathbb C$, set $f(v)=|v-z'|^{-s}$ and $A'\ge A_0$. Then
\[
 \frac{\mathbb E (|v|-A')_+^s f(v)}{\mathbb E f(v)}
 \le M e^{-(A')^2/2}\left[(A')^{s-1}
 \left(2.56+\frac{s(3.32+1.28)}{(A')^2}\right)+2(A')^{-1-s}\right]. \tag{2.2}
\]
In fact $\mathbb E f\ge(1+|z'|^2)^{-s/2}$ by Jensen. Reflect so $\Re z'\ge0$. On $v\le-A'$ the normalising ratio $\sqrt{1+|z'|^2}/|v-z'|\le1$. On $v\ge A'$ use
$\sqrt{1+|z'|^2}\le |v-z'|+\sqrt{1+v^2}$. Put $|v|=A'+x/A'$, $x\ge0$. The density times the Jacobian is at most $M e^{-(A')^2/2-x}/A'$. The two terms without a denominator use $\int x^s e^{-x}dx\le1$ on this half-line by concavity. The remaining term uses $\sqrt{1+v^2}\le A'+(x+1/2)/A'$ and $(1+b)^s\le1+sb$. Its singularity is $|x-A'(z'-A')|^{-s}$. For $j=s,1+s$ the supremum of its integral against $x^j e^{-x}dx$ is at most
\[
 (2(j/e)^j)^s\Gamma(1+j)^{1-s}/(1-s)\le 2.56,\ 3.32
\]
respectively. Indeed a density bounded by $D$ of mass $m$ has mass within radius $r$ at most $\min(m,2Dr)$, which integrated against $sr^{-1-s}dr$ gives the bound. Here $\Gamma(1+s)\le1$, $\Gamma(2+s)\le1+s$ by integration by parts. This proves (2.2). All powers multiplying the exponential in (2.2) decrease.

⟨1⟩2. **Clipped column.** Let $V_c$ already include the coupling, be real bounded diagonal and obey
$\|V_c f\|\le q_0\|(K_0-\gamma)f\|$ with $q_0<1$, clean gap distance at least $\delta$ at $\gamma$. Let $N_0\ge\|(K_0-\gamma)^{-1}\delta_y\|$ uniformly, and $D_0\ge\|K_0\|$. For $|\Re z-\gamma|\le\epsilon$ put
\[
 g=\delta(1-q_0)-\epsilon-D_0(e^k-1)>0,\qquad k>w/s .
\]
Then $G_c=(K_0+V_c-z)^{-1}$ has
\[
 \sum_x e^{w|x-y|_1}|G_c(x,y)|^s\le
 K_c=(\delta N_0/g)^s\left(1+2/(k-w/s)\right)^{2-s}. \tag{2.3}
\]
To see this use the weight $e^{k r(x)}$ with $r=|x-y|_1$ folded back at a large height into a nonnegative triangular wave of integer slope $\pm1$, identity up to that height. Every bond has increment $\pm1$. The conjugation changes hopping by $(\cosh k-1)K_0+\sinh k\,B_r$ where $B_r(x,x')=(r(x)-r(x'))K_0(x,x')$. The latter matrix is a unitary conjugate of $K_0$ times $1/i$, using $i^{r(x)}$. Thus the change costs at most $D_0(e^k-1)$, also for the inverse weight. Factor the conjugated resolvent with $(K_0-\gamma-i\Im z)^{-1}$ on the left. The perturbation times this clean inverse has norm at most $1-g/\delta$, by the relative bound and spectral calculus. The **row** norm at $y$ is at most $\delta N_0/g$, since the clean row norm decreases with height. Use the adjoint with inverse weight to bound the weighted column and remove the fold by Fatou. Hölder with exponents $2/s$ and $2/(2-s)$ now sums the other weight, since $2s/(2-s)=1$ and $\sum_{n\in\mathbb Z} e^{-a|n|}\le1+2/a$.

⟨1⟩3. **One column, with no independence assumed for the clipped resolvent.** Set $D_x=\lambda v_x-V_c(x)$. Suppose for each $x,y$
\[
 \mathbb E |D_xG_{xy}|^s\le b_*\,\mathbb E|G_{xy}|^s . \tag{2.4}
\]
On a column the resolvent identity $G=G_c-G_c D G$ is valid since $G$ maps into the multiplication domain. Sum the $s$-power using subadditivity with the bounded weight $e^{w\min(|x-y|_1,n)}$. The random inner column sum for $G_c$ costs at most the deterministic $K_c$ by the triangle inequality for the truncated distance. For fixed height the full column has finite unweighted $s$ sum by the folded argument with the full operator as reference and $4(e^k-1)<|\eta|/2$. Consequently absorption and monotone convergence give (2.1) with $B=K_c/(1-b_*K_c)$ whenever $b_*K_c<1$.

⟨1⟩4. For (2.1) take $\gamma=E$, $\epsilon=0$, clip at $.9\delta$, $q_0=.9$, $N_0=1/\delta$, $D_0=4$, $k=\delta/70$. Then $g>.04\delta$, $K_c<8000\delta^{-2}$ by (2.3), since $e^k\le 1+k/(1-k)$ and $25^2(2+2/(1/70-.0015))^4<8000^3$. Use §1A step 3 and (2.2) at $A'=.9\delta/\lambda\ge23/8$. The bracket there is at most $4(A')^{s-1}$, since $2.56+s(3.32+1.28)/(23/8)^2+2/(23/8)^{2s}<4$. Multiplying by $\lambda^s$ gives $b_*\le .53\,\delta^{2/3}e^{-(A')^2/2}$ and $K_cb_*<1/2$. At $\lambda=0$ the clean bound follows directly. This proves 2A.

**2B. PROVED.** Use a bound of the form (2.1), with $0<w\le .1$ and $B\ge1$. At a single cut $\gamma$ with no fixed atom this gives
\[
  \mathbb E|\mathsf P_\gamma(x,y)|\le (B+4)e^{-w|x-y|_1}.              \tag{2.5}
\]
On a Borel set $I$ of energies where (2.1) holds, $\lambda>0$, there is almost surely only pure point spectrum in the sense $\mathsf P_I=\mathsf P_I\mathsf P_{\rm pp}$. For finite length,
\[
 \mathbb E|\omega_{xy}|(I)\le
 2M\lambda^{-1/3}\,|I| B e^{-w|x-y|_1}.                              \tag{2.6}
\]
This variation controls any bounded spectral test of supremum norm one supported there. In particular it controls the atomic population there. The bounds apply on the plane itself.

⟨1⟩1. By scalar spectral calculus the symmetric integral of $G(\gamma+i\eta)$ in $\eta$ from $-L'$ to $L'$ tends strongly to $\pi(1-2\mathsf P_\gamma)$, the scalar integrals being bounded by $\pi$. At $0<|\eta|\le1$ use $|\eta|^{s-1}\mathbb E|G_{xy}|^s$. At $|\eta|\ge1$ use the folded conjugation at exponent $.1$ with $4(e^{.1}-1)<1/2$, and subtract the diagonal resolvent of $\lambda V$. The conjugated difference has norm at most $8e^{.1}/|\eta|^2$ by the resolvent identity. This proves (2.5) off the diagonal by integration, since $1/(\pi s)<1$ and $8e^{.1}/\pi<4$. On the diagonal use one.

⟨1⟩2. **Point spectrum is a conclusion.** Remove site $y$ and write $K$ in blocks with lower left column $-b_y$, complementary operator $K^{(y)}$. Then
\[
 w_y(z)=(K^{(y)}-z)^{-1}b_y,\quad
 \zeta(z)=z+b_y^*w_y(z),\qquad G_{\cdot y}(z)=(1,w_y(z))/(\lambda v_y-\zeta(z)).
\]
For almost every $E\in I$ and almost every exterior, $w_y(E+i\eta)$ has a strong limit as $\eta\downarrow0$ and $\zeta(E)$ is real. Here is a justification avoiding any interchange of real-energy and box limits.

⟨2⟩1. In a bounded energy interval $[-b,b]$ the integrals of $|\zeta(E+i\eta)|^{1/2}$ are uniformly bounded for $0<\eta<1$. Indeed $f(z)=\Re\sqrt{-i\zeta(z)}$ is positive harmonic, at least $|\zeta|^{1/2}/\sqrt2$. At $2i$ it dominates the Poisson integral of its values on the line of height $\eta$. For this inequality map that half-plane to the disk centred at the image of $2i$, use the mean on circles tending to the boundary and Fatou, with boundary density $(2-\eta)/[\pi(E^2+(2-\eta)^2)]$. Since $\|b_y\|\le2$, $f(2i)\le2$. Thus the integral is at most $2\sqrt2\pi(b^2+4)$.

⟨2⟩2. Apply Fatou to $|\zeta|^{1/2}+\|G_{\cdot y}\|^s$ along $\eta=1/n$, integrating in energy in $I\cap[-b,b]$ and in the field. Step 1 of this subargument and (2.1) give almost everywhere a subsequence on which both terms are bounded. Hence $\|w_y\|$ is bounded along it. Its square is the integral of $((a-E)^2+\eta^2)^{-1}$ in the complementary spectral measure of $b_y$. Monotone convergence and then dominated convergence give the asserted strong limit for all $\eta\downarrow0$, with real scalar pairing. The conclusion depends only on the exterior. Exhaust in $b$.

⟨2⟩3. Conditional spectral averaging from §1A excludes this exceptional null set from $\mu_y$ almost surely. Where the limit exists, if $\lambda v_y\ne\zeta(E)$ then $\int |a-E|^{-2}d\mu_y(a)<\infty$ by the same norm argument. For any finite measure the set where this integral is finite has measure zero. Indeed on a bounded region where the integral is at most $n$, cover by intervals of length $r$, each that meets the set having measure at most $nr^2$, and send $r$ to zero. At equality the limiting vector $(1,w_y(E))$ solves the eigenvalue equation, by closedness. Thus the measure is carried by eigenvalues. Take the intersection over sites.

⟨1⟩3. **Simplicity and measurability.** At any coupling $\lambda>0$, for fixed exterior the cyclic subspace of $\delta_y$ is independent of $v_y$, since the nonreal resolvent columns are scalar multiples as the diagonal varies. Their closed span is the cyclic space by spectral calculus, or by uniqueness of the Poisson transforms of the cross measures. Its orthogonal complement reduces every one of these operators, with fixed restriction there. The countable set of eigenvalues of that restriction has zero $\mu_y$ mass almost surely by conditional averaging. Each eigenvalue visible at $y$ is simple in the cyclic subspace by cyclicity. Intersecting over the countable set of sites proves simplicity everywhere in the point spectrum. For measurability take a fixed mixture of site measures with strictly positive summable weights of sum one. Every jump occurs at some quantile with rational probability strictly inside the jump. Enumerate these quantiles, testing the jumps by limits of interval masses and omitting repetitions. This lists all atoms measurably. This construction applies also to the fixed restrictions by projecting the countable site family off the cyclic space (Gram–Schmidt on a countable dense list of resolvent columns). Matrix elements of singleton projections follow by shrinking intervals. Normalised nonzero columns therefore give measurable vectors if required.

⟨1⟩4. **Variation.** Conditional averaging gives the more precise density $\rho(\zeta(E)/\lambda)/\lambda$ on the regular part of $I$ in step 2. Indeed the conditional Poisson densities are convolutions with the density of $\lambda v_y$, evaluated at $\Re\zeta$ with width $\Im\zeta$, bounded by $M/\lambda$. They converge to that value at regular energies. To identify the limit even on a Borel subset, the averaged measure already has bounded density by §1A, so its Poisson densities converge locally in $L^1$ (approximate by continuous compactly supported functions and bound the tails), hence along a subsequence almost everywhere. At visible atoms $u_E(x)/u_E(y)$ is the $x$ component $b_x(E)$ of $(1,w_y(E))$ by simplicity. On the part where this ratio has modulus at most one, bound $|u_E(x)u_E(y)|$ by $|u_E(y)|^2|b_x(E)|^s$. For the reverse inequality of moduli interchange $x,y$. The first bound costs at most
\[
 \int_I M\lambda^{s-1}\mathbb E\left[|b_x(E)|^s
          \mathbb E_{v_y}|\lambda v_y-\zeta(E)|^{-s}\right]dE .
\]
Indeed Jensen gives the required lower bound on the inner average by $(\lambda^2+\zeta(E)^2)^{-s/2}$ and $e^{-a^2/2}(1+a^2)^{s/2}\le1$. Fatou in the full disorder and energy variables bounds the integral after its prefactor by $|I|B e^{-w|x-y|_1}$ using the Schur formula at positive height. Atoms invisible at either endpoint contribute zero. This proves (2.6).

## 3. The lower cut at one third of a flux quantum

**3A. PROVED, with exact finite arithmetic in 3B and the checks below.** At $\alpha=\pm1/3$, take
\[
 \gamma=-(1+\sqrt3)/2,\qquad \Delta=(3-\sqrt3)/2 .
\]
The following rows give (2.1) throughout $|\Re z-\gamma|\le\epsilon$ for $0\le\lambda\le\lambda_*$, $s=2/3$. They apply also at $-\gamma$, since changing $v$ to $-v$ and conjugating by $(-1)^{x_1+x_2}$ gives the negative Hamiltonian.

| $\lambda_*$ | $\epsilon$ | $w$ | $B$ | $k$ | $K_c$ upper |
|---|---|---|---|---|---|
| $.200$ | $.0005$ | $.0004$ | $112000$ | $.014$ | $6700$ |
| $.201$ | $.00005$ | $.00005$ | $240000$ | $.0135$ | $6920$ |

⟨1⟩1. **Two uses of the same polynomial.** Write $x_1=3m+r$ with $r=0,1,2$ and Fourier phases $e^{-i(k_1m+k_2x_2)}$. The fibre is $-S-S^*-\operatorname{diag}_r(2\cos(k_2-\phi r))$, $S$ the forward cyclic shift with $e^{-ik_1}$ on wrap. In $\det(E-K_0)$ the diagonal product is $E^3-3E+2\cos(3k_2)$, the three transpositions give $-3E$, and the two cycles $2\cos k_1$. Thus for $p(E)=E^3-6E$ the spectrum is $|p(E)|\le4$. The three bands are
\[
 [-1-\sqrt3,-2],\quad [1-\sqrt3,\sqrt3-1],\quad [2,1+\sqrt3].
\]
The distance at $\gamma$ is $\Delta$, and $D_0=2.733$ suffices. For $b_0=-\gamma$, $L_0=6b_0-b_0^3>5.647$, $S_0=2\cos k_1+2\cos(3k_2)$, the square of the clean inverse column norm at the cut is
\[
 \frac13\int\left(\frac{6b_0}{L_0+S_0}
       +\frac{(3b_0^2-6)^2}{(L_0+S_0)^2}\right)d{\rm Haar}<.76^2 .
\]
Indeed magnetic translations give the same diagonal everywhere, so use a third of the matrix trace and differentiate the logarithm of the determinant twice with a minus sign. In powers of $S_0/L_0$ odd moments vanish and moment $2n$ is $\binom{2n}{n}^2$ by taking the constant term (sum over the horizontal step count and apply the binomial identity). The checks use terms through $n=20$ and bound subsequent moments by $4^{2n}$. Thus $N_0=.76$.

For a separate clean Fermi projection bound, enclose the lower band by the rectangle with vertical sides $-4,\gamma$ and heights $\pm1$. Its distance to the spectrum is at least $\Delta$. The folded weight of 2A with $k=.1$ changes the hopping by at most $2.733(e^{.1}-1)<.29$, so the weighted resolvent norm on the contour is below three. The contour length is below ten. Integrating gives $|\mathsf P_\gamma(K_0)(x,y)|\le5e^{-.1|x-y|_1}$. For the comparison along the full random coupling path we use (2.5) with the uniform row of 3C.

By the fibre identity $p(K_0)=-\sum_{j=1}^2(T_{3e_j}+T_{-3e_j})$ for ordinary translations. Further,
\[
 4-p(E)=(1+\sqrt3-E)((E-\gamma)^2-\Delta^2).
\]
Since $1+\sqrt3-E\le2+2\sqrt3<1/.182$ on the spectrum,
\[
 \|(K_0-\gamma)f\|^2
 \ge \Delta^2\|f\|^2+.182\sum_{\{x,y\}} |f_x+f_y|^2,                \tag{3.1}
\]
where from now through 3A the bonds are steps $\pm3e_j$, counted once. This extra positive form is important at the quoted disorder.

⟨1⟩2. **Choice of the bounded diagonal.** Write $r_*=\lambda_*/.2$, $b=.575$, $a=.149$, $A_0=23/8=b/.2$. Call a site high if $|v_x|> A_0$ and low otherwise. At each low site put $u_x=b^2-(.2v_x)^2$, at high sites put $u_x=0$. Let $m_x$ count the high neighbours of $x$. Define
\[
 L_m(u)=\frac{au}{ma+u},\quad
 U_x=u_x+\sum_{y\sim x:\ y\ {\rm low},\,m_y=0} L_4(u_y)
 \quad(x\ {\rm low},\ m_x\ge1).
\]
At a high site $z_0$ put
\[
 R_{z_0}'=\sum_{x\sim z_0:\ x\ {\rm low}}L_{m_x}(U_x).
\]
Set $V_c=\lambda v$ at low sites. At high sites clip it with the original sign at $r_*\sqrt{b^2+R_{z_0}'}$. For the threshold at $z_0$ decide all counts **as if that site were high**, independently of $v_{z_0}$. It follows that
$|D_{z_0}|=(\lambda|v_{z_0}|-r_*\sqrt{b^2+R_{z_0}'})_+$ everywhere, including at a low site.

⟨2⟩1. This diagonal satisfies (2.3)'s hypothesis with $q_0=r_*b/\Delta$. Indeed $.182(b/\Delta)^2>a$. Divide the squared inequality by $r_*^2$. There is at least $u_y|f_y|^2$ unused at a low site out of $b^2|f_y|^2$. For sites with $m_y=0$ distribute it in fourths to adjacent low sites $x$ with $m_x\ge1$ using
\[
 a|f_y+f_x|^2+(u_y/4)|f_y|^2\ge L_4(u_y)|f_x|^2
\]
by completing a square. Thus those sites $x$ have at least $U_x|f_x|^2$ available. Distribute this in $m_x$ equal parts to the high neighbours by the same square completion. No site term or bond has been used twice. This gives exactly the excess allowed at high sites in (3.1). All thresholds are bounded since $L_m\le a$. The checks with $g=\Delta-r_* b-\epsilon-2.733(e^k-1)$ give the two displayed $K_c$ bounds.

⟨1⟩3. **Reduction to a local expectation.** At fixed $z$ with nonzero imaginary part and fixed row $z_0$ and column $y$, apply (2.2) first at $z_0$ using §1A. At $\lambda>0$ the argument $A'=r_*\sqrt{b^2+R_{z_0}'}/\lambda$ is at least $A_0$ and $(A')^2/2\ge A_0^2/2+R_{z_0}'/.08$. The decreasing bracket in (2.2), multiplied by $.2^s M e^{-A_0^2/2}$ at $A_0$, is less than $.00531$ by the checks. The cost in (2.4) is therefore at most
\[
 .00531 r_* \,\frac{\mathbb E[e^{-R_{z_0}'/.08}|G_{z_0 y}|^s]}
                        {\mathbb E|G_{z_0 y}|^s},                       \tag{3.2}
\]
since $r_*^s\le r_*$. A zero denominator needs no estimate. Under this probability tilt the one-site conditional densities away from $z_0$ are proportional to
\[
 e^{-v^2/2}\frac{|c_1v+c_2|^s}{|v-z'|^s},\qquad c_1,c_2,z'\in\mathbb C, \tag{3.3}
\]
by solving the single-site block inverse, including for entries away from the varying row and column. The numerator is not identically zero outside a set of tilted measure zero.

⟨2⟩1. The factor $e^{-R_{z_0}'/.08}$ is increasing in the absolute values of all other site variables. As a modulus increases the site budget decreases, becoming zero at a high site, the counts can only increase, and any newly high site can only remove terms from the two sums. By 3B replace the absolute values by **independent upper discretisations**, with cut points $j/8$, $4\le j\le23$, and survival probabilities given there. Values between cuts are rounded up and the last class counts as high. Indeed condition on all the other variables under the tilted law. Every conditional tail is bounded by the same numbers, also when conditioning on fewer variables by taking expectations. Integrate an increasing function against the upper distribution at the first site, then against the marginal law at the remaining sites, and iterate. No independence of the original tilted law is required.

⟨1⟩4. **Four directions.** Here are the details of the finite sum in the check. Measure positions from $z_0$ in units of three lattice spacings. Fix the four high indicators of its neighbours in cyclic order. Each high one has probability $.08$ and contributes factor one. For each low one integrate its value with the original **unconditional** low masses, so the low probability is included. This produces a function $f_j$ of second and third shell variables for direction $j$. For the east direction the three outer neighbours are $(2,0),(1,1),(1,-1)$. Their high indicators give $m_x=1+$ their sum. To decide which contribute to $U_x$, the additional high indicators are those of
\[
 (3,0),(2,1),(2,-1),(1,2),(1,-2)
\]
in that order, denoted $z_1,\ldots,z_5$. The three tests are that respectively
$z_1+z_2+z_3,\ z_2+z_4+l,\ z_3+z_5+r$
vanish, with $l,r$ the adjacent north and south flags. A high outer neighbour has zero budget anyway. Rotate this description for the other directions. The variables for opposite directions are disjoint after fixing the four first flags. Cauchy–Schwarz between the horizontal and vertical pairs therefore costs the product of $(\mathbb E f_j^2)^{1/2}$ over low directions. The check gives upper bounds $.3147407,.3323444,.3323444,.3541186$ in flag order $00,01,10,11$. Summing over the sixteen first flag choices with the high factors gives $<.02614$. Thus $K_c b_*<.94,.97$, respectively, by (3.2). Absorption as in §2 proves 3A. At zero disorder omit the perturbation.

**3B. PROVED by integer enclosure.** The probabilities of exceeding $j/8$, $j=4,\dots,23$, for $|v|$ under any law (3.3) are bounded in percent in increasing cut order by
\[
 93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8.
\]

⟨1⟩1. A tail inequality is linear in the unnormalised density. Average real projections of the complex affine numerator over the angle. Their absolute $s$-powers average to a positive constant times its modulus to power $s$, by rotation. The inverse denominator is also a positive mixture of real ones. For $z'=a'+i b'$, $b'\ne0$, average
$|(v-a')\cos\theta-b'\sin\theta|^{-s}$ over the circle. The finite constant is the average of $|\cos\theta|^{-s}$. Each integrand for almost every angle is a scalar times a real inverse power. Tonelli and the real bounds suffice. Reflect to put the real pole $a'\ge0$. Use either $|v-b_{\rm num}|^s$ for a real root $b_{\rm num}$ in $[-8,8]$ or $|1-cv|^s$ with $|c|\le1/8$, which includes constants.

⟨1⟩2. **Tail allowance.** For $a'\ge16$ include a factor $(a')^s$ throughout. On $|v|\ge8$ the numerator is at most $2|v|$. In the far-pole case either $|v-a'|\ge a'/2$ or $a'\le2|v|$. Consequently in both cases the whole integrand is at most
\[
 4v^2 e^{-v^2/2}\left(1+\mathbf1_{|v-a'|\le1}|v-a'|^{-s}\right).
\]
Its integral there is less than $10^{-6}$ by $8+1/8$ times $e^{-32}$ for the one-sided Gaussian second-moment tail (integrate by parts), and $6\cdot64 e^{-32}$ for the singular integral before the factor four. This is in unnormalised units.

⟨1⟩3. **Enclosure in** `finer.py`. Put $N=128$, $V'=8N$. For $a'\in[i/N,(i+1)/N]$, $0\le i<16N$, integrate in $w'=v-a'$ over cells $[(j-i)/N,(j-i+1)/N]$ with $-V'-1\le j<V'$. These cover $[-8,8]$ in $v$, and $j/N\le v\le(j+2)/N$. Integrate the singular factor exactly up to signed cube-root rounding, using the primitive $3\sqrt[3]{w'}$ and an allowance of two last units per difference at scale $10^5$. For $a'\ge16$ use ordinary $v$ cells starting at $j/N$ with $j\ge-V'$ (first padded weight zero). The scaled inverse is between $(16N/(16N+|j|+1))^s$ and $(16N/(16N-|j|-1))^s$. Bound the Gaussian over the enclosing interval with Taylor terms 0 to 160 of the positive exponential and remainder at most twice term 161, valid through argument 33 by the ratio bound. Bound the absolute numerator using endpoint extrema and zero when in range, with numerator-root mesh $1/64$ or slope mesh $1/256$ (four corners for the bilinear expression). Scales are $10^6,10^4$ for Gaussian and numerator. All powers $2/3$ are bounded using integer cube roots of squared rationals after scaling.

⟨2⟩1. For a cut $m'/N$ keep $-m'\le j<m'-1$ in the inside lower bound, a union wholly inside. All other cells, plus the tail allowance, enter the outside upper bound. Thus boundary uncertainty only enlarges the ratio. With these integers $I_-,O_+$ test $(100-p)O_+\le pI_-$ for every pair of mesh cells. The nonnegative matrix products fit in signed 64 bits by the maximum-entry times maximum-row-sum assertion before summation. The separate assertion on $100(O_++I_-)$ validates the comparisons. The first twenty resulting integers are exactly the list above.

⟨1⟩4. **Other checks.** In `branch.py` use $10^7$ units, round the budgets and transfers down, then round the transferred numerator down to a multiple of 100 units. For $x=i/8000$ the exponential $e^{-x}$ is bounded above by $(1+x/2^{20})^{-2^{20}}$, using reciprocal and repeated squarings rounded up at $10^{15}$. Round square roots up. This bounds precisely the sums of 3A step 4, with outer triples enumerated independently and the low sum squared **after** integration over the first low site. In `constants.py` all comparisons are rational. The two inverse moments of step 1 use geometric tails with ratio $(4/5.647)^2$ and the differentiated geometric series. The bounds $|3b_0^2-6|<.403$ and $2+2\sqrt3<1/.182$ follow by squaring. For the minorant of the Gaussian exponent use the first 22 terms of the positive exponential, for an upper bound add twice the next term at arguments less than 5. All remaining fractional powers in those tests are compared by integer powers.

**3C. PROVED, sharper certificate.** The following rows supersede 3A for the applications. They have the same meaning for $B,w,\epsilon$. The last column $K_{\rm av}$ bounds a column average **under the relevant probability tilts** at $|\Im z|\le .04$. This distinction matters in the absorption step.

| $\lambda_*$ | $\epsilon$ | $w$ | $B$ | $k$ | $K_{\rm av}$ upper |
|---|---|---|---|---|---|
| $.201$ | $.003$ | $.002$ | $100000$ | $.012$ | $8700$ |
| $.206$ | $.00005$ | $.00005$ | $250000$ | $.010$ | $9300$ |

⟨1⟩1. **A sharper single-site integral.** In (2.2) the right hand side may be replaced by
\[
             M e^{-(A')^2/2}\,2.49\, A_0^{s-1},\qquad A_0=23/8.         \tag{3.4}
\]
By the real-mixture argument of 3B it suffices to take the real pole $z'\ge0$. Put $y=A'(z'-A')$. For $y\le0$ the positive-side scaled singular ratio $x^s/|x-y|^s$ is at most one. On the other side its analogue is at most $x^s/(A')^{2s}$. Jensen as in 2A gives coefficient at most $(1+1/A_0^2)^{s/2}(1+A_0^{-2s})<2.49$. For $y\ge0$ the denominator of (2.2) is at least $.995(z')^{-s}$. Indeed pair the Gaussian on $[-z',z']$ by convexity and bound the discarded mass by $2M e^{-A_0^2/2}/A_0<.005$. The substitution of 2A gives for the required coefficient the upper bound
\[
 \frac{(A_0/A')^{1/3}}{.995}
 \left[(1+y/(A')^2)^s I(A',y)
       +\left(\frac{1+y/(A')^2}{2(A')^2+y}\right)^s\right],
\quad I(A',y)=\int_0^\infty
     \frac{x^s e^{-x-x^2/(2(A')^2)}}{|x-y|^s}\,dx .
\]
For $y\ge8$, split at $y/2$ and replace $e^{-x}$ on the upper part by $e^{-y/4-x/2}$. Scaling and the $2.56$ integral bound of 2A give $I\le(2/y)^s+5.12e^{-y/4}$. After multiplication by $(1+y/A_0^2)^s$ both terms decrease on that ray. At eight the multiplier is below $1.6$ and the terms are at most $.4$ and $5.12\cdot .136$. Bound the other power by $A_0^{-2s}<.25$.

⟨2⟩1. For $0\le y\le8$ the integer upper sum in `overflow.py` splits $A'$ at $13/4$ and $4$. On each interval $[a,b]$ use $b$ in the exponential (drop its quadratic at infinity), $a$ elsewhere. The factors outside $I$ increase in $y$, so use the right endpoints of cells of size $1/N$, $N=256$. If $i/N\le y\le(i+1)/N$, integrate in $x-y$ on cells $[(j-i)/N,(j+1-i)/N]$, $-1\le j<24N$. These cover $0\le x\le24$. Use $x\le(j+2)/N$ for the power, $x\ge\max(0,j/N)$ for the exponential on the positive part. Integrate the singular factor by the signed cube-root primitive of 3B. The tail beyond 24 costs at most $2e^{-24}<2\cdot 10^{-10}$. Use scale $10^8$ for powers, primitives and weights and $10^{20}$ for reciprocal squaring at exponent $2^{28}$ as in 3B, rounding upwards. The integer cube-root iteration starts above the root and decreases to its floor by the arithmetic-geometric mean inequality for $a,a,x/a^2$ followed by flooring (if above the root the next integer is strictly smaller). Zero is handled separately. The resulting coefficient bounds are $2.4812,2.3728,2.2405$. This proves (3.4).

⟨1⟩2. **Extra tilted moment.** Under any conditional law (3.3) one has $\mathbb E_{\rm tilt}\min(v^2,24)\le3$. The last check of `finer.py` uses the real-mixture reduction and the very same cells as 3B. Round $\min(v^2,24)-3$ upwards to units of $1/32$ at the largest absolute argument in each enclosing interval. Multiply the positive part by upper weights and the negative magnitude by lower weights, reducing the numerator scale by a factor 100 with outward rounding. The tail allowance for the positive part uses $21\cdot32=672$. The maximum-product assertions again preclude signed overflow. Comparison of the two integer matrices proves the moment bound.

⟨1⟩3. **Averaging a column only when it is multiplied by the overflow.** Retain precisely the clipping of 3A with $r_*=\lambda_*/.2$ for the new row. Write $a'$ for the site of the residual, $y'$ for the original launch column, and
$F'=|D_{a'}G_{a'y'}|^s$. For each $x$ outside the sublattice $a'+3\mathbb Z^2$,
\[
 \mathbb E(F' V_c(x)^2)\le r_*^2\, .12\,\mathbb E F'.
\]
Indeed $D_{a'}$ depends only on that sublattice. Conditional on the complement of $x$ the only tilt is (3.3). Pointwise $V_c(x)^2\le .04 r_*^2\min(v_x^2,24)$ since $b^2+4a<.927<.04\cdot24$. On the sublattice itself we use the deterministic $.927 r_*^2$ bound. This argument does not condition on the value of $V_c$.

For $|\eta|\le .04$ put $f=(K_0-\gamma-i\eta)^{-1}\delta_{a'}$. Its norm is at most $.76$, and its restriction to $a'+3\mathbb Z^2$ has norm at most $.05$. Indeed with $z_0'=\gamma+i\eta$ the inverse is
\[
 (K_0^2+z_0'K_0+(z_0')^2-6)(p(K_0)-p(z_0'))^{-1}.
\]
The rightmost factor preserves each sublattice. The compression of the left factor there is $(z_0')^2-2$, of modulus at most $.18$. Since $\Re p(z_0')=L_0+3b_0\eta^2$, the squared norm of the rightmost column is bounded by the second inverse moment of step 3A.1, less than $.27^2$ by the checks. Thus
\[
             \mathbb E F'\|V_c f\|^2
             \le (.268r_*)^2\mathbb E F'.                              \tag{3.5}
\]

⟨2⟩1. Let $K_c(a')$ denote the actual sum on the left of (2.3) for this column. The folded conjugated inverse has norm at most $1/g$ by the same factorisation. Apply its resolvent identity **once** to $f$, the unweighted clean column. The norm of the resulting weighted clipped column is at most
\[
 .76+\frac{\|V_c f\|+.76(\epsilon+2.733(e^k-1))}{g}.
\]
Only the hopping and the real shift enter besides $V_c$ since the reference already has height $\eta$. Remove the fold. Hölder as in 2A and concavity in this displayed upper bound under the probability tilt $F'/\mathbb E F'$ give
\[
 \mathbb E[F'K_c(a')]\le K_{\rm av}\mathbb E F',\qquad
 K_{\rm av}=\left(.76+\frac{.268r_*+.76(\epsilon+2.733(e^k-1))}{g}\right)^s
               (1+2/(k-w/s))^{2-s}
\]
by (3.5), trivially also at zero tilt mass. For the unmultiplied initial column the same estimate holds in expectation since ordinary Gaussian clipped second moments meet the same bounds.

⟨1⟩4. In the weighted resolvent summation of §2A step 3 take expectation **before** bounding the inner clipped column. Use step 3 above, then bound $\mathbb E F'$ exactly as in 3A steps 3–4 but with (3.4). The absorption coefficient is at most
\[
        K_{\rm av} \cdot .4\cdot .0161\cdot 2.49
                       (\lambda_*^2/A_0)^{1/3}\cdot .02614 .
\]
The checks give $<.90$ and $<.96$ respectively, with $K_{\rm av}$ below the displayed upper bounds. For $|\eta|\ge.04$ instead apply the deterministic folded estimate directly to the full operator at $k=.0075$. The bound
$(.04-4(e^k-1))^{-s}(1+2/(k-w/s))^{2-s}$ is below both applicable $B$'s. This proves 3C.

## 4. Quantisation, clean gaps and their persistence

**4A. PROVED.** Let $P$ be a magnetically covariant projection on the plane, with the ergodic Gaussian shift (or deterministic), such that
$\mathbb E|P(x,y)|\le C e^{-w|x-y|_1}$, $w>0$. Then
\[
 \mathfrak c(P)=2\pi i\,\mathcal T(P[\partial_1P,\partial_2P])
 =2\pi i\sum_{x,y} (x_1y_2-x_2y_1)\mathbb E[P(o,x)P(x,y)P(y,o)]       \tag{4.1}
\]
is an integer. It is constant along any connected parameter interval on which the bound is uniform and fixed entries are continuous in probability. These conclusions require no spectral gap of the random operator.

⟨1⟩1. Hölder and $|P(x,y)|\le1$ bound the absolute mean of each loop of length $n$ by $C$ times the exponential of $-w/n$ times its total Manhattan length. This proves absolute convergence including any fixed polynomial factors, and the formula by entry multiplication. It proves continuity by truncation, since bounded random variables converging in probability converge in mean. For example, with $S_j(b)=\sum_{n\ge0}(4n+1)(1+n)^j e^{-bn}$, the error of dropping pairs with $|x|_1+|y|_1>L'$ in (4.1) is at most $2\pi C e^{-wL'/6}S_1(w/6)^2$. These sums are closed forms by differentiating $1/(1-e^{-b})$.

⟨1⟩2. **An integer in each sample.** Identify the plane with $\mathbb C$ and let $U_a(x)=(x-a)/|x-a|_2$ for $a\notin\mathbb Z^2$. The self-adjoint difference $D_a=P-U_a P U_a^*$ belongs almost surely to the Schatten class of order three and varies continuously there. For detail, on $|a|_2\le b$, $b\ge1$, the phase difference at $x,x+z$ is at most
$16(1+b)(1+|z|_1)/(1+|x|_1)$, by the bound two near the origin and $2|z|_2/|x-a|_2$ elsewhere. A displacement diagonal has Schatten cube norm cubed equal to the sum of the entry cubes. The expected sum of the suprema of these norms over displacements is bounded by
\[
 16(1+b)(10C)^{1/3}\sum_z(1+|z|_1)e^{-w|z|_1/3},
\]
using $\sum_x(1+|x|_1)^{-3}<10$. This gives the assertions by dominated convergence on each diagonal and uniform summability, exhausting in $b$. For $Q=U_aPU_a^*$, $P+Q-1$ anticommutes with $D_a$ and has square $1-D_a^2$. Thus eigenvalues strictly between $-1$ and $1$, other than zero, pair with their negatives with equal multiplicity. The trace of $D_a^3$ is the difference of the two endpoint multiplicities. It is continuous by the trace ideal product inequality for three Schatten-3 factors, hence constant on the connected punctured plane. Under a lattice translation the point $a$ translates, with phase factors conjugating away. Thus this integer is invariant almost surely under all lattice shifts and is deterministic. Indeed a shift-invariant event can be approximated in probability by cylinder events, independent of their sufficiently far translates, so its probability equals its square.

⟨1⟩3. **Value of the integer.** Average this trace over the unit square in $a$ and over disorder. Expand the three entries and translate the first vertex to zero, thereby tiling the plane of $a$. Absolute interchange follows from the same phase bound on a unit square, the loop estimate of step 1 and Hölder on the three translates of $(1+|x|_1)^{-1}$ in $\ell^3$. For three vertices $x_0=0,x_1=x,x_2=y$, write $r_j=|a-x_j|_2$, $u_j=U_a(x_j)$ and cycle indices modulo three. We have
\[
 \prod_{j=0}^2(1-u_j\bar u_{j+1})\,da_1\,da_2
   =2i\sum_{j=0}^2 dr_j\wedge dr_{j+1}.
\]
Indeed expand the product and use $\nabla r_j=-u_j$ as two-vectors. Integrate on a disk with small holes about the vertices, using the boundary primitive $2i\sum r_j\,dr_{j+1}$. The small circles contribute zero in the limit since gradients have norm one. On the outer circle $a=L'n(\theta)$ subtract the constant $L'$ in each primitive. Then $r_j-L'$ and its angular derivative converge uniformly to $-n\cdot x_j$ and its derivative, by rationalising the difference and differentiating. The integral is $2\pi i\sum_j x_j\wedge x_{j+1}=2\pi i\,x\wedge y$. This proves (4.1) equals the integer of step 2.

⟨1⟩4. **Application.** At the cut of §2 or §3, (2.5) gives one uniform bound along the entire coupling path from zero. By §1A the cut projection converges entrywise almost surely at each limit coupling, since the fixed cut has no atom there. Thus the comparison with the clean projection gives **equality of markers**. The identical argument as the cut traverses a certified interval gives constancy there. At a cut beyond a clean spectral extreme the clean marker is zero. For two nested cuts satisfying the bounds, the intermediate band projection has marker the difference of the markers. In fact for orthogonal projections $P_1,P_2$ with these bounds, insert $1=P_1+P_2+(1-P_1-P_2)$ into the trace of each curvature. Terms passing from $P_1$ to $P_2$ cancel the reverse terms by cyclicity and $P_1\partial_jP_2=-(\partial_jP_1)P_2$. Those through the complement give the curvature of the sum, using $P_i\partial_jP_iP_i=0$ and its complementary version. Every manipulation is justified by the loop estimate, including mixed loops with the larger envelope. The identity projection has zero marker.

**4B. PROVED.** At every reduced rational $\alpha=p/q$ with $q\ge3$ there exists an internal clean gap. At **any** such cut with $m$ bands below it, $1\le m<q$, the marker satisfies $p\mathfrak c\equiv m\bmod q$ in the conventions here. In particular it is nonzero. At irrational flux any internal clean gap also has nonzero marker. For any gap of half-width $\delta$ (cap at 2) choose its midpoint and use $0<\lambda\le\lambda_g(\delta)$ of §2. Use 3C for the larger range at $\pm1/3$. An outer cut can always be taken at distance two beyond the spectrum, since $\lambda_g$ increases on $(0,2]$ and $\lambda_g(2)>.206$.

⟨1⟩1. **Existence for rationals.** With $q$ sites per cell use the fibre of 3A with $q$ replacing three. Its characteristic determinant is
$p_q(E)+c_1\cos k_1+c_2\cos qk_2$ with $p_q$ monic real of degree $q$ and $|c_1|=|c_2|=2$. Indeed wrap terms with nonzero horizontal winding must traverse the full cycle, while the vertical dependence has frequencies divisible by $q$ by cyclic conjugation. The extreme vertical terms come only from the product of the $q$ diagonal exponentials, with phases $e^{\pm i\pi p(q-1)}$. This specifies a finite algebraic computation of every gap by $p_q(E)=\pm4$. At each $-4<c<4$ choose a fibre giving $p_q(E)=c$ with nonreal horizontal wrap phase. The scalar second-order recurrence has determinant-one real transfer over a period, so the two boundary multipliers are distinct conjugates. Each eigenspace therefore has dimension at most one. Hermiticity implies $q$ distinct real roots.

⟨2⟩1. These $q$ monotone inverse branches on $(-4,4)$ end at the spectral endpoints or internal band edges. The $q-1$ critical points of $p_q$ interlace the roots at zero and have absolute critical values at least four. If no gap existed, all those values would have modulus four. The spectrum would be $[-b,b]$ by bipartiteness, and comparison of roots and leading terms would give
\[
 (E^2-b^2)p_q'(E)^2=q^2(p_q(E)^2-16).
\]
Here the internal roots on the right are double and the outer ones simple, by the interlacing. Differentiating gives $(E^2-b^2)p_q''+E p_q'=q^2p_q$. On $E=b\cos\theta$ this says $p_q(b\cos\theta)=4\cos(q\theta)$ by the initial data. Monicity yields $b=2\cdot 2^{1/q}$. The mean square of the roots of $p_q=0$ would be $b^2/2$, by summing the cosines at the $q$ half-grid angles. But every fibre has normalised second trace moment four (two horizontal entries and the mean of $4\cos^2$ equal to two, since $q\ge3$). This would require $q=2$. At zero flux the symbol fills $[-4,4]$, and at half flux the two branches $\pm\sqrt{4\cos^2 k_2+|1+e^{ik_1}|^2}$ meet at zero. These real gauges also force any decaying real spectral projection's marker to vanish, by reality and the imaginary prefactor in (4.1).

⟨1⟩2. **Clean computation of the marker.** The trace per site is $1/q$ times the Haar-averaged matrix trace. The coordinates on the fibres act as $qi\partial_{k_1}+\operatorname{diag}(r)$ and $i\partial_{k_2}$. The smooth gap projection $P$ can be obtained by a contour enclosing the occupied bands. The diagonal part drops out since
$\operatorname{tr}P[[\operatorname{diag}(r),P],\partial_{k_2}P]=-\partial_{k_2}\operatorname{tr}(\operatorname{diag}(r)P)$ by block multiplication in the range and complement. Thus (4.1) is $(2\pi i)^{-1}\int\operatorname{tr}P[\partial_{k_1}P,\partial_{k_2}P]\,dk_1dk_2$.

⟨2⟩1. Choose $b'$ with $p b'\equiv1\bmod q$. Then $P(k_1,k_2+2\pi/q)=S^{b'}P(k_1,k_2)S^{-b'}$ by the explicit shift. Choose a smooth orthonormal frame $W$ periodic in $k_1$ on the first strip of height $2\pi/q$. To construct it, transport a frame along the lower edge by $W'=[P',P]W$ (differentiate $PW=W$ and $W^*W=1$). Cancel its end unitary by a linear-in-angle unitary exponential on the right using a skew-adjoint logarithm, then transport vertically. Along the top $W_{\rm top}=S^{b'}W_{\rm bottom}U(k_1)$ for a smooth periodic unitary $U$. On successive strips extend by applying $S^{b'}$ on the left and $U$ on the right each time. The frames and their tangential derivatives match at each seam. The final top mismatch has determinant $e^{-ib'm k_1}(\det U)^q$. Differentiating $P=WW^*$ shows the trace integrand is the curl of $\operatorname{tr}(W^*dW)$ (the trace of the frame connection commutator is zero). The vertical sides cancel, the horizontal seams cancel, and the result is minus the winding of the mismatch determinant. This gives $\mathfrak c=b'm-q\,{\rm wind}(\det U)$, as asserted.

⟨1⟩3. **A quantitative flux comparison.** For any integer $n\ge1$ the Hausdorff distance of the two clean spectra at $\phi,\phi'$ is at most
\[
                    4\sqrt{2/n}+2n|\phi-\phi'|.                       \tag{4.2}
\]
Use the indicators of all translates of an $n$ by $n$ square divided by $n$, whose squared sum is one. The sum of squared differences across a bond equals $2/n$. By row Cauchy–Schwarz and four neighbours the square sum of the commutator norms on a unit vector is at most $32/n$. Localising an arbitrarily accurate approximate eigenvector, the direct-sum triangle inequality gives some nonzero piece with relative residual at most the original error plus $\sqrt{32/n}$ (or arbitrarily close). Align the gauges at the first horizontal coordinate of this square by a vertical linear phase. The change on that piece costs at most $2n|\phi-\phi'|$ by the two vertical hops. The spectral theorem and exchange of fluxes prove (4.2).

⟨2⟩1. Near an irrational gap the cut therefore stays in an internal gap along a whole interval containing rationals, with uniform positive distance. By (2.5) at zero coupling and §1A, 4A applies also as flux varies. Rational values give a nonzero marker throughout. For **existence only** at every irrational I use the published Ten Martini theorem of Avila and Jitomirskaya, stated in §12. Fourier transform in the vertical coordinate gives one-dimensional almost Mathieu fibres at coupling one, up to overall sign. The spectra are phase-independent since a horizontal shift moves phase by $\phi$, those rotations are dense and phase dependence is norm continuous. The common spectrum equals that of the direct integral (norm continuity also puts every fibre spectral point in the full spectrum by local approximate vectors). The theorem gives a Cantor set, with internal gaps since the operator is not scalar. No particular gap label is assumed open. For a specified computable irrational one can search successively finer rational flux enclosures and rational gaps, subtracting (4.2) from the distance to the edges and checking spectrum on both sides. A fixed internal gap guarantees termination for a positive certified distance. This does not give a single positive threshold uniform over irrational fluxes.

**4C. PROVED.** Here is an explicit small-field choice. For $0<\theta=2\pi\,{\rm dist}(\alpha,\mathbb Z)\le10^{-8}$ one may take $\gamma=-4+2\theta$, $\delta=\theta/2$ in 4B. Thus an available disorder scale is $.45\theta/\sqrt{2\log(10000/(\theta/2)^{4/3})}$. In the opposite direction **every** clean gap closes in the small-field limit by (4.2) with $n=\lceil\theta^{-2/3}\rceil$ and zero flux. There is no inference of a physical transition at this sufficient scale.

⟨1⟩1. By conjugation use positive $\theta$. Let $U,V'$ be the two forward magnetic hops, $UV'=e^{-i\theta}V'U$. Denote them by $U_j$, put $C_j=(U_j+U_j^*)/2$, $B_j=(U_j-U_j^*)/(2i)$, $L_j=2-2C_j$, $\mathcal L=L_1+L_2=4+K_0$, $D=B_1+iB_2$. For a unit approximate eigenvector $f$ at $e\in[0,3\theta]$ with residual tending to zero, eventually $\|\mathcal L f\|\le4\theta$ and
\[
 \sum_j\|L_j f\|^2\le16\theta^2+8\theta^{3/2}\le 9\theta^{3/2}.
\]
Indeed $\Re\langle L_1 f,L_2 f\rangle$ is at least $-2\theta\|(1-U)f\|$ by commuting $1-U$ through $L_2$, retaining the nonnegative form of $L_2$ and using $\|[U,L_2]\|\le2\theta$.

⟨1⟩2. Expand $[U^a,(V')^b]=(e^{-iab\theta}-1)(V')^b U^a$ for $a,b=\pm1$ with remainder $\le\theta^2/2$ after the linear term. This gives
$\|[B_1,B_2]-i\theta C_2 C_1\|\le\theta^2/2$,
$\|[L_1,B_2]-2i\theta C_2B_1\|\le\theta^2$ and
$\|[L_2,B_1]+2i\theta C_1B_2\|\le\theta^2$ (reverse the order of the two hops in the last expansion). Since $B_j^2=L_j-L_j^2/4$, $\|(1-C_2C_1)f\|\le3\theta^{3/4}$, we get
\[
 |\|Df\|^2-\langle f,\mathcal Lf\rangle+\theta|\le10\theta^{3/2},
 \qquad
 \|([\mathcal L,D]+2\theta D)f\|\le14\theta^{7/4}.
\]
For the last bound commute $1-C_j$ past $B_{3-j}$ at norm cost $\theta$, leaving at most $\|L_j f\|/2$. Consequently $\mathcal L\ge .99\theta$. If $1.5\theta\le e\le2.5\theta$, the liminf of $\|Df\|$ is at least $.7\sqrt\theta$. Applying $\mathcal L-(e-2\theta)$ to $Df$ then costs at least $.49\theta\|Df\|$ but has limsup at most $14\theta^{7/4}\le .14\theta^{3/2}$, a contradiction.

⟨1⟩3. There is spectrum below that interval. At vertical momentum zero test with $g(n)=e^{-\theta n^2/2}$. The horizontal difference energy is at most $\int|g'|^2$ on the line by Cauchy–Schwarz on unit intervals. The vertical part is at most $\sum_n\theta^2 n^2 e^{-\theta n^2}$. Replacing a sum by its integral costs at most total variation by comparison on each unit interval, here at most $2\theta$ and for the squared norm at most two. The quotient is at most
$(\theta\sqrt{\pi/\theta}+2\theta)/(\sqrt{\pi/\theta}-2)<1.5\theta$.
Use continuity in momentum. The site expectation of $\mathcal L$ is four, giving spectrum above. This proves the claim without a semiclassical approximation.

## 5. A finite-distance test of the marker

**5A. PROVED.** Use the trace per lattice site, allowing extra finite label fibres at sites and an auxiliary uniformly shifted periodic tiling independent of the potential. All operators in this test are covariant under translations, including translation of this auxiliary randomness. Suppose $P$ on the physical lattice obeys (4.1)'s envelope with $C\ge1$, $|\mathfrak c(P)|\ge1$, and extend it by zero to the labels. Put
\[
 R_0(C,w)=\max\left(1,\left\lceil\frac4w
 \log\frac{100\sqrt{24C}}{(1-e^{-w/2})^2}\right\rceil\right).
\]
Suppose $Q$ is a diagonal projection on the labels and $W=PWQ$ is a contraction from labels to sites. For integers $m\ge R\ge R_0(C,w)$ put
\[
 \mathcal L_W=\mathcal T(Q-W^*W),\qquad
 \mathcal E_W=\mathbb E\sum_{\beta\text{ at }o}\ \sum_{|x|_\infty>m}|W(x,\beta)|^2 .
\]
Then
\[
 \frac{1}{(83m)^2}\ \le
 \mathcal T(P)-\mathcal T(Q)+4\mathcal L_W+2\pi^2\mathcal E_W.        \tag{5.1}
\]
In particular a basis of sharply localised vectors cannot span the band even approximately to arbitrary mean precision at fixed scale. No infinite-volume enumeration of such a basis is a hypothesis.

⟨1⟩1. **A bounded finite-range approximation.** Let $S_m$ act on matrix entries by the product in the two coordinates of the multiplier
$2(1-|n|/(2m))_+-(1-|n|/m)_+$. This is one through $m$, decreases linearly to zero at $2m$ and lies in $[0,1]$. Its operator norm as a map on bounded operators is at most three. In one variable this trapezoid is the cross-correlation of two interval indicators of lengths $3m$ and $m$ centred together, divided by $m$. The Fourier kernel therefore has normalised $L^1$ norm at most $\sqrt3$ by Parseval and Cauchy–Schwarz. Average conjugations by coordinate phases with the product kernel. Thus $A'=S_m W$ has norm at most three and $\|A'-W\|_2^2\le\mathcal E_W$.

For a matrix with coordinate range $n>0$ its commutator norm in that coordinate is at most $n$ times its norm. Indeed on $[-1,1]$ use
\[
 x=\frac8{\pi^2}\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}\sin((2j+1)\pi x/2).
\]
This is the Fourier series of the odd period-four triangular wave equal to $x$ on $[-1,1]$, reflected at one. Integration on its two linear pieces gives the coefficients, absolute convergence and uniqueness give equality, and evaluation at one gives absolute coefficient sum one. Substitute coordinate difference divided by $n$ into each entry. Each sine multiplier is the difference of two phase conjugations divided by $2i$ and costs at most one. Range zero gives zero. In particular $\|\partial_j A'\|\le6m$ and $\|\partial_j S_RP\|\le6R$.

For $P$ itself the error in the derivative in trace norm of order two is at most
\[
 \left(4C\sum_{n>R} n^3e^{-wn}\right)^{1/2}
 \le\frac{\sqrt{24C}}{(1-e^{-w/2})^2}e^{-wR/4}\le .01 .
\]
Use the $4n$ sites at Manhattan distance $n$ and $n^3\le6\binom{n+2}{3}$. Thus no bounded-commutator hypothesis on $P$ is required.

⟨1⟩2. **Rotation of labels.** For a rectangular operator $B$ extended by zero to the direct sum, put
$U(B)=\exp((\pi/2)(B-B^*))$. Let $Q'=U(A')Q U(A')^*$. Then
\[
 \|\partial_jQ'\|\le3\pi m,\quad \mathfrak c(Q')=0,\quad
 \|P-Q'\|_2^2\le \mathcal T(P)-\mathcal T(Q)+4\mathcal L_W+2\pi^2\mathcal E_W .
\]
Indeed use the derivation $i\partial_j$ (phase differentiation) in differentiating the exponential by Duhamel. The off-diagonal skew generator derivative has norm $(\pi/2)\|\partial_j A'\|$. Differentiation of the rotated projection is a commutator with the logarithmic derivative of the unitary, costing at most the latter norm since only the two off-diagonal blocks across the projection remain. For the marker use the frame $B'=U(A')Q$, with $B'^*B'=Q$. With $\nabla_j=i\partial_j$, the curvature trace for $Q'$ up to its scalar prefactor is
\[
 \mathcal T\big((\nabla_1 B')^*(1-Q')\nabla_2 B'-(\nabla_2 B')^*(1-Q')\nabla_1 B'\big).
\]
This follows by differentiating $Q'B'=B'$ and using cyclicity. The identity part vanishes by integration by parts and commuting derivations, since $\mathcal T(\nabla_j Z)=0$. The $Q'$ part is a trace of a commutator because $(\nabla_j B')^*B'=-B'^*\nabla_j B'$. All these bounded derivatives exist by norm differentiation of the exponential series for the finite-range generator.

⟨2⟩1. For the distance, $\|(1-P)U(W)Q\|_2^2\le\mathcal L_W$. The site component belongs to $P$ and the label component is $\cos((\pi/2)\sqrt{W^*W})Q$ by the series. Use $\sin(\pi x/2)\ge x$ for $0\le x\le1$. By Duhamel and trace cyclicity,
$\|U(W)-U(A')\|_2^2\le(\pi^2/2)\|W-A'\|_2^2$, the two off-diagonal blocks giving the factor two. Finally
$\|P-Q'\|_2^2=\mathcal T(P)-\mathcal T(Q)+2\|(1-P)U(A')Q\|_2^2$.
The squared triangle inequality gives the result.

⟨1⟩3. **Quadratic cancellation.** Write $D=P-Q'$, $\varepsilon=\|D\|_2$, $H'=3\pi m\varepsilon+.01$. The trilinear expression
\[
 \Omega(B_0,B_1,B_2)=
 \mathcal T\big(B_0(\partial_1 B_1\,\partial_2 B_2-\partial_2 B_1\,\partial_1 B_2)\big)
\]
is cyclic by integration by parts and commutation of derivatives. For factors chosen from $P,Q',D$ this follows first with $P$ replaced by $S_l P$ as $l\to\infty$ and then by passage to the limit. The derivatives converge in the trace Hilbert space by the exponential bound and the factors are uniformly bounded, converging in trace norm of order two. To pass an undifferentiated difference against two order-two derivatives, approximate each derivative in order two by a bounded truncation and use Cauchy–Schwarz first on the errors. This argument also justifies the differentiated projection identities by the product rule (or differentiate the phase action in order two by dominated convergence on matrix elements).

⟨2⟩1. For any one of the four derivatives $A_1$ of $P,Q'$,
$\|D A_1\|_2,\|A_1D\|_2\le H'$ by step 1 and $\|D\|\le1$ (the difference lies in $[-1,1]$ in operator order). $G'=2P-1$ anticommutes with derivatives of $P$ and satisfies $\{G',D\}=2D^2$, $\{G',\partial_jQ'\}=2\{D,\partial_jQ'\}$, where braces mean anticommutator. For derivatives $A_1,A_2$ both of $P$, insert $G'^2=1$ cyclically into $\mathcal T(D A_1 A_2)$. Anticommuting through all three factors leaves minus the original and the term with $2D^2$. Hence its modulus is at most $(H')^2$ by Cauchy–Schwarz. The same holds for two derivatives of $Q'$ using $2Q'-1$ and $-2D^2$.

⟨2⟩2. For $A_1$ a derivative of $P$ and $A_2$ one of $Q'$ the calculation is
\[
 2\mathcal T(D A_1 A_2)=
 2\mathcal T(D^2 A_1 A_2 G')+
 2\mathcal T(D A_1\{D,A_2\}G').
\]
The second trace after removing its coefficient is at most $2(H')^2$. For the first, cyclically pair $DA_1$ with $A_2G'D$ and use $G'D=-D(2Q'-1)$. It costs at most $(H')^2$. This last relation also justifies the pure estimates. Thus the mixed bound is $3(H')^2$.

⟨1⟩4. Telescope the marker difference, cycling $D$ to first position in each term. The three types just bounded give
\[
 1\le|\mathfrak c(P)-\mathfrak c(Q')|\le 2\pi\cdot2(1+3+1)(H')^2.
\]
At $\varepsilon\le1/(83m)$ the last side is at most $20\pi(.124)^2<1$. Here $3\pi/83+.01<.124$. This proves (5.1).

**5B. PROVED.** If $W^*W=Q$, the right hand side of (5.1) can be replaced by $\mathcal T(P)-\mathcal T(Q)+(\pi^2/2)\mathcal E_W$.

⟨1⟩1. Now $(1-P)U(W)Q=0$. In the Duhamel formula for $(U(A')-U(W))Q$ the right-hand factor at angle $v\in[0,\pi/2]$ is $\cos(v)Q+\sin(v)W$. Acting on it with $(A'-W)-(A'-W)^*$ gives orthogonal site and label parts with combined squared order-two norm at most $(\cos^2 v+\sin^2 v)\|A'-W\|_2^2$ since $W$ is a contraction. The left factor is unitary. Thus $\|(1-P)U(A')Q\|_2\le(\pi/2)\sqrt{\mathcal E_W}$. Insert this directly in the distance identity of 5A step 2.1 and retain the same lower estimate.

## 6. The escape theorem, at every scale

**6A. PROVED.** For $\lambda>0$ let $I$ be a bounded interval in hopping units with $P=\mathsf P_I$ satisfying 5A on the Gaussian plane. For a finite partition into intervals $I_j$ write $P_j=\mathsf P_{I_j}$ and put
\[
 \mathcal L_R(\{I_j\})=\mathbb E\sum_j\sum_{x\notin B_R}|P_j(x,o)|^2,
 \quad b_\lambda=\pi^2 M^2/\lambda^2=\pi/(2\lambda^2),\quad c_0=1/3125000,\quad c_{\rm at}=1/35000 .
\]
Then the first inequality holds at every $R\ge R_0(C,w)$ and the second at every $R\ge0$.
\[
 \begin{aligned}
 \mathcal L_R(\{I_j\})&\ge c_0/R^2-132 b_\lambda R^2\sum_j |I_j|^2,      \qquad\text{(6.1)}\\
 P_R(\infty)&\ge D_R(I)\ge c_{\rm at}/\max(R,R_0)^2 \quad(R\ge0).             \qquad\text{(6.2)}
 \end{aligned}
\]
The lower bound for $D_R$ counts the entire continuous part in $I$. If there is a mass defect it is **not** a lower bound of this size on $\sum_{x\notin B_R}\Pi_I(x,o)$ alone. No assumption on the localisation or even the existence of eigenvectors in $I$ enters this theorem.

⟨1⟩1. **Local rank estimate.** At distinct sites $x,y$ and an interval $I_j$ of length $a>0$,
\[
  \mathbb E\det(P_j|_{\{x,y\}})\le b_\lambda a^2,                       \tag{6.3}
\]
where the restriction means compression. Evaluate the resolvent at the midpoint plus $ia/2$. Then $\mathbf1_{I_j}(K)\le a\,\Im G$ by scalar comparison, so the determinant is bounded by $a^2$ times the two-site determinant of $\Im G$ by eigenvalue monotonicity. The compressed resolvent is $(\operatorname{diag}(u,v)-Z)^{-1}$ for $u,v$ the two site energies, with $Y'=\Im Z\ge(a/2)1$ independent of both. Its imaginary part has determinant $\det Y'/|\det(\operatorname{diag}(u,v)-Z)|^2$. For fixed $u$, the second denominator after elimination is $v-z_{\rm eff}$ where $z_{\rm eff}=Z_{22}+Z_{21}(u-Z_{11})^{-1}Z_{12}$. Its imaginary part as a centre is the $Y'$-form on $((u-Z_{11})^{-1}Z_{12},1)$ by multiplication, hence at least $\det Y'/Y'_{11}$. Integrate first in $v$, costing at most $\pi Y'_{11}/\det Y'$, then in $u$ at cost $\pi/Y'_{11}$. The density bound $(M/\lambda)^2$ gives (6.3). This works with complex magnetic hopping and infinite exterior.

⟨1⟩2. **Choose separated representatives at each energy.** Tile the lattice by squares of $R$ sites on a side, anchoring each at its lower left corner, with tile indices in $\mathbb Z^2$. Use distance in sup norm on tile indices. A uniform random grid offset modulo $5R$ in each direction includes a periodic colouring of tile indices modulo five, with the whole construction covariant under translations. For a tile $C'$ let $N,M',H'$ be the unions of tiles of index distance at most one, two, four from it. In this step for cell $j$ write
\[
 a_j(S)=\operatorname{Tr}\chi_S P_j\chi_S,\qquad
 l_j(S)=\sum_{x\in S}\sum_{|y-x|_\infty>R}|P_j(y,x)|^2 .
\]
Here $\chi_S$ is site restriction as a diagonal projection. A tile is eligible if $a_j(N)\ge1/2$. Process the 25 colours in a fixed order, selecting all eligible tiles with no previously selected tile within distance four. Tiles of the same colour are separated by at least five. Thus selected $M'$ are disjoint at fixed $j$, and every eligible tile is covered by some selected $H'$. This procedure is measurable and uses only finitely many rounds.

⟨2⟩1. In the next two steps take $m=3R$ in 5A. An ineligible tile has $a_j(C')\le2l_j(C')$. Indeed
$a_j(C')=\|\chi_NP_j\chi_{C'}\|_{\rm HS}^2+\|\chi_{N^c}P_j\chi_{C'}\|_{\rm HS}^2$.
The first term is at most $a_j(N)a_j(C')$ by positivity entrywise in two-site minors, and the second at most $l_j(C')$ by geometry. For each selected tile use a unit top eigenvector $f$ of $\chi_{M'}P_j\chi_{M'}$ supported there. Its eigenvalue $\beta$ satisfies $1-\beta\le2l_j(N)$. Indeed
\[
 a_j(N)-l_j(N)\le\|\chi_{M'}P_j\chi_N\|_{\rm HS}^2\le\beta\,a_j(N)
\]
by factoring through $P_j^2=P_j$ and using $\|\chi_{M'}P_j\|^2=\beta$.

⟨2⟩2. At the anchor of each selected tile place a label in channel $j$. Their diagonal projection is $Q$. Define the corresponding column of $W$ to be $P_j f$ and all unselected columns zero. Select $f$ by projecting the first site vector with nonzero projection in lexicographic order onto the top eigenspace and normalising. Under magnetic shifts this prescription picks up the phase of that pivot site. To make the column transform with the phase of the **anchor**, multiply by the hopping phase along a fixed translated path from anchor to pivot, horizontal first. Indeed that transport acquires the pivot phase divided by the anchor phase, whereas the projected pivot column transforms by the magnetic translation times the inverse pivot phase. Thus the labels may carry the ordinary magnetic translations at their anchors. The map is a contraction since the $f$'s for a fixed cell are orthonormal by disjoint supports, while the $P_j$ have orthogonal ranges. The column has squared norm $\beta$, and squared distance from $f$ equal to $1-\beta$. The support of $f$ is within $3R$ of its label. Hence
\[
 \mathcal E_W\le\mathcal L_W\le2\mathcal L_R(\{I_j\}).
\]
For the last step sum $2l_j(N)$ over selected anchors in mean per site. The $N$'s are disjoint at fixed $j$. Equivalently send each leakage term to its unique selected anchor if covered and use §1A.

⟨1⟩3. **Label count.** For $S$ finite and $A''=\chi_S P_j\chi_S$,
\[
 a_j(S)\le1+\sum_{x\ne y\in S}\det(P_j|_{\{x,y\}}).
\]
The ordered sum is $a_j(S)^2-\operatorname{Tr}((A'')^2)\ge a_j(S)(a_j(S)-1)$, which suffices above one, and all summands are nonnegative. Cover eligible tiles by selected $H'$, charging the other tiles by step 2.1. Use this last bound on each selected $H'$ and drop selection in its nonnegative error. By mass transport, or averaging per grid cell of the random offset, this yields
\[
 \mathcal T(P)-\mathcal T(Q)\le2\mathcal L_R(\{I_j\})+
                      6561 b_\lambda R^2\sum_j |I_j|^2 .
\]
Indeed there are $1/R^2$ candidate anchors per site and each $H'$ has $81R^2$ sites. The selection can depend on the potentials since (6.3) is used only after dropping selection.

⟨1⟩4. Insert these estimates into (5.1) with $m=3R$, using $83\cdot3<250$. The coefficient of $\mathcal L_R$ is at most $2+8+4\pi^2<50$. Divide by 50 and use $6561/50<132$ to get (6.1). For partitions of mesh tending to zero, the inside contribution at each landing is the product integral in §1A with indicator of membership in the same interval. This tends boundedly to the diagonal in $I\times I$. The total over all landings is always $\mathcal T(P)$, so $\mathcal L_R\to D_R(I)$ by subtracting the finite inside sum. Thus (6.2) already holds with $c_0$ by additivity and monotonicity. This step takes no limit of eigenvector centres, no exchange of conditional series and no infinite-volume spacing limit.

⟨1⟩5. **Sharpening just for the plateau.** For a normalised eigenvector $f$ in $I$ choose a centre $a(f)$ maximising $\sum_{x\in a(f)+B_R}|f(x)|^2$, resolving ties lexicographically. The maximum exists with finitely many ties since ball masses vanish at infinity. This is measurable and covariant by §2B. At each centre retain at most $L'$ vectors, ordered by decreasing maximal ball mass and then by energy. Indeed the sum of those masses for a fixed centre is at most $|B_R|$ by Bessel, so each positive threshold has a finite list. Use the retained vectors as the columns of $W$, fixing their phases by the first nonzero site in the centred ball and transporting the phase from the centre as in step 2.2. With the corresponding projection $Q$ on at most $L'$ labels per site, $W^*W=Q$. By transport, the expected number of all labels at zero equals $\mathcal T(\mathsf P_{I}\mathsf P_{\rm pp})$, sending each $|f(x)|^2$ from $x$ to its centre. Thus $\mathcal T(Q)$ increases to that quantity. With $m=R$ the error $\mathcal E_W$ is at most $\sum_{x\notin B_R}\Pi_I(x,o)$. In detail, for each $f$ the tail at its chosen centre is at most the average of its tails at sites $y$ with probabilities $|f(y)|^2$. Send those weighted tails from $y$ to the centre, summing over all $f$ and using nonnegative transport and simplicity. This proves the assertion without moments. Apply 5B and let $L'\to\infty$. The right side is at most $\pi^2 D_R(I)/2$ since the trace difference tends to the continuous mass. Now $83^2\pi^2/2<35000$, proving (6.2) at and above onset. Use monotonicity below onset. This sharpening uses simplicity, proved for the present model at every positive disorder.

**6B. PROVED.** At $\alpha=\pm1/3$ take $E_b=2+\sqrt3$, $g_0=(1+\sqrt3)/2$. The three intervals
\[
 [-E_b,-g_0-\epsilon],\qquad [-g_0+\epsilon,g_0-\epsilon],\qquad
 [g_0+\epsilon,E_b]                                                     \tag{6.4}
\]
all satisfy 6A at the corresponding disorder in 3C. One may use the common $C=2(B+4)$, $w$ of the row and
\[
 R_*=55000\quad(0<\lambda\le .201),\qquad
 R_*=3000000\quad(.201<\lambda\le .206)
\]
in place of $R_0$. Thus for every nonnegative integer $R$ and $N\ge R_*$,
\[
 \begin{aligned}
 P_R(\infty)&\ge 3c_{\rm at}/\max(R,R_*)^2,\\
 \sum_{R=0}^N(2R+1)P_R(\infty)&\ge 3c_{\rm at}+6c_{\rm at}\log((N+1)/R_*).
 \end{aligned}\tag{6.5}
\]
In particular a tail upper bound $C'R^{-a}$ requires $a\le2$. At any of the other fluxes of 4B take the two intervals cut out by the midpoint and the outer cuts $\pm6$, with the larger $B=16000/\delta^2$ and smaller $w=\delta/1000$, $C=2(B+4)$, $R_*=R_0(C,w)$. The same bounds hold with the factor three replaced by two (including in $6c_{\rm at}=2\cdot3c_{\rm at}$).

⟨1⟩1. At the outer cuts of (6.4) use 2A with distance one, since $.9/\sqrt{2\log 10000}>.206$. For the outer cuts one can use $w=.002$ with $B=18000$. Indeed in 2A step 4, $25^2(1+2/(1/70-.003))^4<9000^3$ and $9000\cdot .53/10000<1/2$. At the inner cuts use 3C. The clean lower gap has nonzero marker by 4B. Disorder sign reversal with the checkerboard conjugation takes the lower cut projection to the complement of the upper one in law. The conjugation commutes with the coordinates. Thus the opposite gap has negative that marker and the outer cuts have zero, so by 4A the three markers are $c,-2c,c$ with $|c|\ge1$. The endpoints have no atoms. Inserting the two rows in 5A gives the stated round onsets (use $1-e^{-x}\ge .99x$ here and $e>2.718$). In the general case the two markers are $c,-c$.

⟨1⟩2. Add (6.2) over the disjoint intervals, discarding the other nonnegative terms. Sum through $R_*-1$ using $\sum_{R=0}^{R_*-1}(2R+1)=R_*^2$, then use $\sum_{R=R_*}^N1/R\ge\log((N+1)/R_*)$. With full mass the left side in (6.5) is precisely the plateau expectation of $\min(|x|_\infty^2,(N+1)^2)$. With a defect add $(N+1)^2$ times that defect to the truncated atomic expectation. These are infinite-plane statements, with the time limit taken before increasing the radius.

**6C. Independent check of the qualitative implication.** Under full mass and a finite second plateau moment, **every** exponentially decaying band projection as in 4A has zero marker. This already follows for bounded intervals from 6A. The following direct proof spells out the eigenvector argument also for a half-line.

⟨1⟩1. Full mass implies $\mathsf P_{\rm pp}=1$ almost surely by §1A, positivity and translation to all sites. Use §2B step 3 for simplicity and measurability. For each eigenvector $f$ choose the lexicographically first maximum of $|f(x)|$ as centre $a(f)$. A nonzero square-summable vector attains its positive supremum on a finite set since there are finitely many sites above half its supremum. The centre is measurable by countably many comparisons, covariant under translation and independent of phase. Send from each $x$ to each centre the mass
$\sum_y |x-y|_2^2 |f(x)|^2 |f(y)|^2$, summed over vectors with that centre. The mean sent from zero is the second moment. By §1A the mean received is finite. Thus every vector at every centre almost surely has finite two-copy moment, hence finite position second moment by fixing one $x$ of positive mass. Expansion gives
\[
 2\mathbb E\sum_{a(f)=o}(\operatorname{Var}_f X+\operatorname{Var}_f Y)
      =\sum_y |y|_2^2\Pi_{yo}<\infty .
\]

⟨1⟩2. Put $B_j'=(\partial_jP)P$. The loop bound gives square-summable rows of $\partial_jP$ almost surely and finite expected squared norm at zero, also for the rows after multiplication by $P$. The first curvature term is $-\mathcal T((B_1')^* B_2')$ by skew adjoints and cyclicity. Translate column products into row products with the first factor conjugated. Apply row Parseval in the eigenbasis and then send each term from that row site to its eigenvector centre. The sum of absolute values in expectation is bounded by the geometric mean of the two expected squared row norms before sending. On occupied vectors $B_j'f=(1-P)X_j f$ by the entry formula and finite second moment, and on the rest it is zero. Translation adds only a constant multiple of $f$ before $1-P$, so the transported product is invariant. Consequently
\[
 \mathcal T((B_1')^*B_2')=
 \mathbb E\sum_{a(f)=o,\ Pf=f}\langle(1-P)X f,(1-P)Y f\rangle .
\]

⟨1⟩3. Take the imaginary part **before** averaging any uncentred coordinate terms. The full $\langle Xf,Yf\rangle$ and the same-vector term of the occupied expansion are real. For distinct occupied vectors $f,g$, the remaining terms $\langle Xf,g\rangle\langle g,Yf\rangle$ reverse to their conjugates. For fixed $f$ the absolute sum over $g\ne f$ is at most $\sqrt{\operatorname{Var}_f X\operatorname{Var}_f Y}$ by subtracting coordinate means, Cauchy–Schwarz and Bessel. This is integrable over centred $f$ by step 1. Transport from $a(f)$ to $a(g)$ therefore pairs the imaginary parts with their negatives, including pairs sharing a centre. This proves zero marker. No assumption on the mean absolute position of a randomly chosen centre is involved.

## 7. Time windows, including windows starting arbitrarily late

**7A. PROVED.** Use $b_{\rm n}=3$ bands as in (6.4), or $b_{\rm n}=2$ in the general case of 6B, or a single bounded interval as in 6A with $b_{\rm n}=1$ and $R_*=R_0$. Write $\mathcal B$ for the sum of their lengths (12 is an upper bound for 6B). Define
\[
 c=b_{\rm n}c_0,\qquad
 A_{\rm w}=141 b_\lambda\mathcal B+2b_{\rm n}M/\lambda,\qquad
 \eta_R=\frac{c}{4 A_{\rm w}R^4},\qquad L_{\rm w}=\frac{256 A_{\rm w}}{\pi c^2}.
\]
All time integrals in this section use $u=Jt$. For $R\ge R_*$, any real $u_0$ and $L\ge L_{\rm w}R^6$,
\[
 \begin{aligned}
 \int_{\mathbb R} k_{\eta_R}(v) P_R((u_0+v)/J)\,dv &\ge\frac{3c}{4 R^2},
 \qquad k_\eta(v)=\frac{\eta}{2\pi}\operatorname{sinc}^2(\eta v/2),      \qquad\text{(7.1)}\\
 L^{-1}\int_{u_0}^{u_0+L}P_R(u/J)\,du &\ge\frac{c}{4 R^2}.             \qquad\text{(7.2)}
 \end{aligned}
\]
Here $\operatorname{sinc}(x)=\sin(x)/x$ with value one at zero. The first bound has no condition on $L$. Consequently at $L=JT\ge L_{\rm w}R_*^6$ the ordinary and Abel means of $m_2$ are bounded below respectively by
\[
 \frac{c}{12}\log\frac{L}{L_{\rm w}R_*^6},\qquad
 \frac{c}{12(e-1)}\log\frac{L}{L_{\rm w}R_*^6}.                        \tag{7.3}
\]
The first estimate holds on any interval of that length. For any one time $t$ an explicit lower bound is given in 8B.

⟨1⟩1. **A phase bound inside a narrow cell.** For any spectral interval $I_j$ of length at most $\eta$,
\[
 |\langle x|e^{-iu_0 K}P_j|o\rangle|^2
       \le P_j(x,x)P_j(o,o)
       =|P_j(x,o)|^2+\det(P_j|_{\{x,o\}}),
\]
taking the determinant term as zero for $x=o$. This is Cauchy–Schwarz on the cell. The full column has squared norm $P_j(o,o)$. Subtract the inside bound. For a partition of one of the bands use (6.1), (6.3), $\sum_j |I_j|^2\le |I|\eta$ and $|B_R|\le9R^2$. The sum of the mean escaped squared norms of the phase-modulated cell columns is at least $c_0/R^2-141b_\lambda R^2 |I|\eta$. The estimate is independent of the phases in the cell, provided they have modulus one.

⟨1⟩2. **Uniform offset.** Use the grid of width $\eta$ on the whole real axis, first inserting band endpoints. To return to the original grid discard the lower bound contribution of split cells by subtracting at most their total mean spectral mass. This is at most $2b_{\rm n}M\eta/\lambda$ by §1A, counting endpoints with multiplicity. Contributions from all other non-band cells are nonnegative. Thus the original grid gives at least $c/R^2-A_{\rm w}R^2\eta$. Now average its offset uniformly over one period. The same-cell probability of two energies is $(1-|E-E'|/\eta)_+$, the Fourier transform of $k_\eta$, as follows by convolving the interval of width $\eta$ with its reflection and using Fourier inversion. At each landing the product measures have variation at most one. Integrate first at that landing then sum the nonnegative averages. This proves (7.1).

⟨1⟩3. Average (7.1) with its centre in the middle half of the proposed interval. The tail outside the whole interval costs at most $16/(\pi\eta_R L)$ by $k_\eta(v)\le2/(\pi\eta v^2)$. Inside the density is at most $2/L$ by convolution. For the stated $L$ the tail costs at most $c/(4R^2)$, proving (7.2). Sum (7.2) with weights $2R+1$ through $\lfloor(L/L_{\rm w})^{1/6}\rfloor$ starting at $R_*$. The sup-distance second moment has exactly that tail expansion when summed over all $R\ge0$, by Tonelli. The Euclidean second moment is finite at finite time, for instance by the pair-walk bound of 8B with the extra factor of length squared, at cost at most $(8|u|+64u^2)e^{8|u|}$. In fact each coordinate commutator with $K$ has norm at most two, giving $m_2(t)\le8u^2$ by Duhamel on the two coordinate phase conjugations and evaluation on $\delta_o$. Here phases preserve the multiplication domain and change only bounded hopping terms differentiably in norm. This gives the first of (7.3). For the second, apply the first on every interval $[jL,(j+1)L]$ and sum the lower density factors $e^{-j-1}$. These bounds prove growth of means without asserting growth at a prescribed rate at every instant.

## 8. Individual times and the limiting channel

**8A. PROVED.** Use $\widetilde H=K/\lambda$ only for the energy and gap variables of this section. Put $s_t=\sigma t=\lambda u$, $h=1/\lambda$, $g=E'-E$ in these units. For every fixed $\lambda>0$ and every flux on the plane, let $\mathcal R_a$ denote the gap pushforward of $\mathbb E(\mu_a\otimes\mu_a)$, with $\mu_a$ now for $\widetilde H$. For
\[
 b_{\rm p}=10^{12},\quad n\ge n_0=\max(2^{56},4h,1/h),\qquad
 C_{\rm p}=2^{60}(1+h^2),\quad D(n)=4\cdot10^6 M^2 n^{b_{\rm p}+1},
\]
and Borel $I'\subset\{|g|\ge1/n\}$,
\[
                 \mathcal R_a(I')\le C_{\rm p}/n+D(n)|I'| .            \tag{8.1}
\]
Every averaged positive mixed product $\mathbb E(\mu_a\otimes\mu_b)$ has absolutely continuous gap law off zero. In particular for each landing the pushforward of $\mathbb E(\omega_{xo}\otimes\bar\omega_{xo})$ equals $\Pi_{xo}\delta_0+\psi_{xo}(g)\,dg$, with $\psi_{xo}$ real even integrable. In the terminology of the record this supplies the density and a quantitative version of the estimate in `p-gap-measure` on the magnetic plane with enlarged witnesses. It gives the site and finite or cofinite observations of `p-pointwise` and `cu-pointwise`. I do not transfer a real sign argument to arbitrary graphs with complex phases.

⟨1⟩1. **Finite squares and one mark.** Work in arbitrarily large open squares containing the fixed witnesses below and a layer around them. Eigenvalues are almost surely simple since the discriminant polynomial is nonzero at well separated diagonals. Write $m_j(a)=|u_j(a)|^2$. At a single level with weight $m_j(a)$ let $r_i=u_j(i)/u_j(a)$. With a rectangle of interest and one extra layer $S$ of size $m$ (the size includes that layer), suppose $n\ge m$, $|E|\le n$, all potentials in $S$ at most $n$ in modulus. The following bound on the weighted event $|r_i|<n^{-b'}$ will be useful for any site of interest:
\[
      32 M m^4 h^2 n^{-10} +2n M\,20^m n^{(12m-b')/2}.                 \tag{8.2}
\]
The first term need only be paid once for all such $i$. Use a shortest path from $a$ to $i$ inside the rectangle. The root ratio itself is one.

⟨2⟩1. Integrate the root energy by §1A at cost $M\,dE$ in these units. The nonroot minor's eigenvalues are fixed in this integration and carry no root weight. Off them the nonroot ratios are fixed by solving the nonroot equations at $E$ with $r_a=1$, independently of $v_a$. Eliminate the exterior of $S$ first (its poles also form a finite null set). The exterior self-energy is a matrix of real-energy resolvent forms on the cut columns, with squared column norms summing to at most $4mh^2$. Its norm exceeds $n^{10}$ on a set of energy length at most $32m^4h^2 n^{-10}$. To see this, one entry then exceeds $n^{10}/m$ in modulus. Test on coordinate vectors and normalised pair sums and differences with phase $1$ or $i$, at most $2m^2$ tests. At least one real quadratic form has modulus exceeding $n^{10}/(2m)$ by polarisation. For a transform $\sum_j c_j/(e_j-E)$ of nonnegative residues the set of modulus above $a'>0$ has length $2\sum c_j/a'$. Indeed merge equal poles and discard zero residues, solve successively at $a'$ and $-a'$ by strict increase between poles, and clear denominators. For the positive level the roots are to the left of their respective poles, one in each preceding interval, with sum $\sum e_j-\sum c_j/a'$ by the next-to-leading coefficient. For the negative level they lie to the right with the opposite shift. The superlevel lengths are exactly these two differences. This proves the claimed allowance.

⟨2⟩2. On the retained set the nonroot determinant after elimination has modulus at most $n^{11m}$ since the matrix norm is bounded by $n^{10}+2n+4h$. Cramer's numerator is multiaffine in the free potentials of $S\setminus\{a\}$. The coefficient of the product on the complement of the chosen path has modulus $h^{|i-a|_1}$. Indeed selecting those diagonal terms leaves only the path, with no chords by shortest length, and no exterior self-energy on its rows by the extra layer. In the replaced-column determinant the path from the root to the endpoint is then forced at each step. This argument retains the complex coefficient, without choosing real signs.

For a complex multiaffine polynomial with specified coefficient $c'\ne0$ in $\le m$ independent standard Gaussians,
$\mathbb E|p|^{-1/2}\le20^m |c'|^{-1/2}$. Integrate one variable at a time retaining the desired coefficient or constant part of $A v+B$. Retaining $A$ costs at most $2|A|^{-1/2}$ by centring the singularity (interval masses are largest at the origin) and splitting at one, or the layer bound in §2. Retaining $B$ when $|A|\ge |B|/2$ costs at most $2\sqrt2|B|^{-1/2}$. Otherwise for $|v|\le |B|/(2|A|)$ use $\sqrt{2/|B|}$ and off it widen the Gaussian to variance two, at cost at most $2\sqrt2 e^{-|B/A|^2/16}|A|^{-1/2}$. The sum is below $20|B|^{-1/2}$ (maximise $x^{1/2}e^{-x^2/16}$ at $x=2$). Zero leading coefficient is handled directly, a zero retained part by the vacuous bound. Thus Markov's inequality, $h\ge1/n$ and length $2n$ give the second term of (8.2). The cutoffs are discarded after bounding the determinant, so no independence under a restricted law has been assumed.

⟨1⟩2. **A quantitative witness replacing the real signs.** For ordered weights $m_j(a)m_l(a)$ and $|E-E'|\ge1/n$, let $r,r'$ be the two ratio vectors and $\varepsilon=n^{-b_{\rm p}}$. In a rectangle of 322 columns and $W'=1284$ rows containing $a$, the mass where all intensity differences $||r_i|^2-|r_i'|^2|$ are at most $\varepsilon$ is at most $C_{\rm p}/n$, including the exceptions below. The horizontal hops are one. We give the count since a single real-variable sign comparison fails for complex solutions.

⟨2⟩1. Cut both energies, all ratios in the rectangle, and the potentials including its extra layer to modulus $n$. This loses at most $(2+8h^2+4\cdot10^6)/n^2$ by the root second moment $1+4h^2$, $\sum_jm_j(a)|r_i|^2\le1$ and the unit Gaussian variance. The enlarged size is less than $10^6$. By (8.2) with $b'=10^8$ the cost to require $|r_i|\ge n^{-10^8}$ at all test starts is less than $2/n$ (sum the second term over at most $10^6$ sites and the partner with weight one). These estimates are uniform as the square grows.

⟨2⟩2. Number columns from zero. For a site in the next column compute
\[
 r_{i+1,y}=h^{-1}(v_{i,y}-E)r_{i,y}-r_{i-1,y}
                     -\sum_{y'\sim y}^{\rm vert} A_\phi((i,y),(i,y'))r_{i,y'} .
\]
Starting from the first two columns, lose one row at each transverse edge at each step, leaving at least 644 rows through column 321. Net the two initial columns of both complex solutions and both energies on $[-n,n]$ in each real component with mesh at most $n^{-b_{\rm p}-10000}$. There are at most $n^{(b_{\rm p}+10004)(8W'+2)}$ grid choices. For a retained pair the sup error in propagation is at most $n^{-b_{\rm p}-5000}$, since each step multiplies the maximum previous and parameter error by at most $n^5$ using the cutoffs, and there are at most 320 steps. Thus require intensity differences at most $2\varepsilon$ on retained rows of the net, starts at least $n^{-10^8}/2$ for the first solution and energy separation at least $1/(2n)$.

⟨2⟩3. Fix a net point. Use test columns $i=1,3,\ldots,319$, choosing nonadjacent transverse rows surviving through $i+2$, at least $W'/4$ each time. Condition on earlier columns and reveal all untested sites in the present pair of columns. In a tested row write $v=v_{i,y}$, $w'=v_{i+1,y}$. The first two iterates are
\[
 r_{i+1,y}=vr_{i,y}/h+c',\qquad
 r_{i+2,y}=h^{-1}(w'-E)(vr_{i,y}/h+c')+d'.
\]
Here $c',d'$ are already determined since the neighbouring first iterates use untested rows. The difference of squared moduli of the second iterates minus $(w')^2/h^2$ times that of the first is affine in $w'$. The coefficient of $w'$ is quadratic in $v$, with leading coefficient
$-2(E|r_{i,y}|^2-E'|r'_{i,y}|^2)/h^4$.
Require the already determined starting constraints or reject. The modulus of the leading coefficient is then at least $n^{-3\cdot10^8}$ by separation and the intensity and start bounds. Success forces the affine expression to have modulus at most $n^5\varepsilon$. The chance of the quadratic having modulus below $n^{-2b_{\rm p}/3}$ is at most $4M n^{-b_{\rm p}/3+1.5\cdot10^8}$ by factoring and taking intervals about the two roots. Otherwise the allowed $w'$ interval costs at most $2Mn^{5-b_{\rm p}/3}$. Their sum is bounded by $n^{-.32b_{\rm p}}$. The tests within the pair use independent variables. At the next pair all its starting values are determined by the past, so the conditional bounds multiply. Taking the union over grid points costs at most
\[
 n^{(b_{\rm p}+10004)(8W'+2)-.32 b_{\rm p}\cdot40W'}<1/n .
\]
This is a field event, hence also bounds its ordered-pair mass. Together with the cuts this proves step 2.

⟨1⟩3. **Change of variables.** Otherwise there is a site $i$ witnessing a difference above $\varepsilon$. The Jacobian of $(v_a,v_i)\mapsto(E,E')$ has modulus greater than $m_j(a)m_l(a)\varepsilon$, by differentiating simple eigenvalues. The regular multiplicity over all indices is at most two. Indeed the two characteristic equations at fixed target values are bilinear in the two free potentials. Eliminate the second, obtaining degree at most two in the first. At a regular point some coefficient of the second variable is nonzero and fixes it uniquely. An identically zero resultant would on this chart give a curve of solutions, contradicting regularity. At simple levels regularity for the two equations is equivalent to that of the energy map by implicit differentiation. Change variables on disjointified countably many simple regular charts. The region with $|E|\le n$, $E'-E\in I'$ has area at most $2n|I'|$. With at most $10^6$ witnesses this costs at most $D(n)|I'|$. This proves (8.1) on sufficiently large squares.

⟨1⟩4. **The plane and mixed products.** Weak convergence in §1A gives (8.1) first on open subsets strictly off $[-1/n,1/n]$ by the open-set inequality. Use open covers of compact null sets away from zero and send $n$ to infinity. Regularity gives absolute continuity off zero, and outer approximation now includes the boundaries in (8.1). For fixed $a,b$ use (8.2) rooted at $b$ with target $a$, a fixed enlarged rectangle of size $m$, and $b'=100m$. For all sufficiently large squares the weight $m_l(b)$ can be replaced by at most $n^{200m}m_l(a)$ except for integrated mass at most
\[
 (1+4h^2+m)/n^2+32M m^4h^2 n^{-10}+2n M20^m n^{-44m}.
\]
The other weight sums to one. Thus on nonnegative continuous tests bounded by one, the same comparison holds in the weak limit. Approximate a compact off-zero null set by such tests and first use absolute continuity of the return product with $n$ fixed, then send $n$ to infinity. This proves the mixed assertion.

⟨1⟩5. Any averaged product of two matrix spectral measures with the second conjugated has absolute gap measure dominated by the arithmetic mean of the four positive products obtained by choosing a diagonal endpoint of each. Indeed use densities with respect to the sum of the four site measures, whose matrix of densities is positive almost everywhere by positivity on a countable dense set of vectors. Apply the two-by-two bound and the arithmetic-geometric mean inequality. For $\omega_{xo}\otimes\bar\omega_{xo}$ the sharper domination by $(\mathcal R_x+\mathcal R_o)/2$ follows by pairing equal sites at both energies. The return laws at $x,o$ agree by translations. Disorder reversal gives $p_t(x)=p_{-t}(x)$ since $K(-v)=-S K(v) S$, $S_{xx}=(-1)^{x_1+x_2}$. Its real even transform thus gives a real even measure by uniqueness. The atom is the diagonal sum of §1A. In particular
\[
 |p_t(x)-\Pi_{xo}|\le\tfrac12\|\psi_{xo}(\cdot+\pi/s_t)-\psi_{xo}\|_1
                 \ \longrightarrow\ 0 .                              \tag{8.3}
\]
Translate by half a period in the Fourier integral and use continuity of translation in $L^1$, obtained first on step functions then by density. The same argument applies to the sum over any fixed finite retention set. This proves instantaneous convergence of $P_R$ at each fixed $R$. The mixed result gives convergence of every matrix-unit channel entry to its diagonal spectral sum by the identical Fourier argument.

**8B. PROVED.** In 7A's setting $m_2(t)\to\infty$ at individual times. Moreover put $m_R=(2R+1)^2$,
\[
 n_R=\left\lceil\max\{n_0,8m_R R^2(C_{\rm p}+\lambda/\eta_R)/c\}\right\rceil,\quad
 E_R'=\frac{128\pi}{\lambda c^2}m_R^2 R^4 D(n_R).
\]
For $N\ge R_*$, outside a set of $u=Jt$ of Lebesgue measure at most $\sum_{R=R_*}^N E_R'$ on the **whole line**,
\[
                 m_2(t)\ \ge\ c\log((N+1)/R_*).                        \tag{8.4}
\]
For example put $a_{\rm p}=8(b_{\rm p}+1)+9$,
$B_{\rm p}=1+n_0+72(C_{\rm p}+4\lambda A_{\rm w}/c)/c$,
$C_{\rm e}=128\pi\cdot81 D(B_{\rm p})/(\lambda c^2)$. In any interval of dimensionless length $L\ge R_*^{2a_{\rm p}}$, except on a set of measure at most $C_{\rm e}\sqrt L$, the lower bound is
$c\log(L^{1/(2a_{\rm p})}/R_*)$. The high power in this estimate is a cost of the proof.

⟨1⟩1. Finite sums in the tail formula converge by (8.3). Increase their length using (6.2) to get the unconditional individual-time divergence. For the quantitative version subtract the smoothing in (7.1) from $P_R(u/J)$. Up to sign the difference is the Fourier transform at $\lambda u$ of the inside gap measure times $\min(1,\lambda|g|/\eta_R)$. The atom is killed. Inside $|g|<1/n_R$ the variation costs at most $m_R\lambda/(n_R\eta_R)$. Outside, the density of the positive return measure can be capped at $D(n_R)$ with excess at most $C_{\rm p}/n_R$ by applying (8.1) to the superlevel set. Domination in 8A step 5 therefore splits off, including the inner piece, at most $c/(8R^2)$ in variation. The remaining density has norms at most $m_R$ in $L^1$ and $m_R D(n_R)$ in $L^\infty$. Plancherel bounds the squared $L^2(du)$ norm of its transform by $2\pi m_R^2 D(n_R)/\lambda$. Hence $P_R(u/J)<c/(2R^2)$ costs measure at most $E_R'$ by Chebyshev and (7.1). Union and tail summation prove (8.4). Since $n_R\le B_{\rm p} R^8$, use $N=\lfloor L^{1/(2a_{\rm p})}\rfloor$ to get the example. Finite measure need not imply bounded last exceptional time.

⟨1⟩2. **An evaluable bound at every time.** Here is one alternative to a bound involving the unknown translation modulus in (8.3). Use $u=J|t|$, $a=1+u+\lambda^2u^2$, $n=\lceil 32 e a\rceil$. For each $R$ let $S_R(u)$ be the real part of the following finite sum. Take ordered pairs of nearest-neighbour walks from $o$ to the same $x\in B_R$, lengths $j,k$ with $j+k\le n$. Multiply $i^j(-i)^k$ by the product of the hopping phases of the first walk and conjugates of the second, and integrate
\[
 \sum_{l=0}^{n} \frac{(-\lambda^2\sum_y(d_y-d'_y)^2/2)^l}{l!}
\]
over their two time simplexes. The variables are the $j+1$ and $k+1$ nonnegative dwells, each list summing to $u$, with last variable eliminated in each, and $d_y,d'_y$ their total dwells at site $y$. These integrals are finite sums of monomial integrals $u^{j+\sum l_i}\prod l_i!/(j+\sum l_i)!$ and the corresponding second factors, by successive elementary beta integration. Then
\[
 m_2(t)\ \ge\sum_{R=R_*}^{\lfloor u\rfloor}(2R+1)
             (1-S_R(u)-2e^{-u})_+ .                                   \tag{8.5}
\]
The right hand side tends to infinity. Indeed the interaction expansion in the diagonal potential has the stated walk factors, with the full exponential by the independent Gaussian characteristic functions. The absolute bound at total length $m$ before Taylor expansion is $(8u)^m/m!$ by the two simplex volumes. The omitted length tail is below $e^{-u}$ by $m!\ge(m/e)^m$ and the geometric sum with ratio $1/4$. The nonnegative argument of the negative exponential is at most $\lambda^2u^2$ by disjoint-support maximisation. Its Taylor error costs at most $e^{8u}(\lambda^2u^2)^{n+1}/(n+1)!< e^{-u}$ by the same factorial bound. This proves (8.5), and for each fixed $R$ the positive part tends to $P_R(\infty)$. Use finite partial sums again. This computational bound is expensive. A simple diverging rate such as a fixed positive multiple of $\log u$ valid at **all** large $u$ is open here. A density-height bound away from zero alone cannot provide a Fourier decay rate, as the densities $\mathbf1_{[1,2]}(g)(1+\cos(2\pi n g))$ illustrate at frequencies $2\pi n$.

**8C. PROVED.** At every flux and every positive disorder, on trace-class inputs the instantaneous channel converges against compact tests, and likewise in both means, to
\[
                \Psi(\varrho)=\mathbb E\sum_E
                     \mathsf P_{\{E\}}\varrho\,\mathsf P_{\{E\}} .
\]
This is a completely positive, trace-nonincreasing, entanglement-breaking operation. The following conditions are equivalent on the plane.

* The site plateau has full mass.
* The operator is almost surely pure point in the sense $\mathsf P_{\rm pp}=1$.
* $\Psi$ preserves trace.
* The convergence is in trace norm on every fixed input.

⟨1⟩1. For a positive input the defining sum converges in trace norm with trace $\operatorname{Tr}(\varrho\mathsf P_{\rm pp})$ samplewise. Measurability and simplicity were proved in §2B. A rank-one projection on the system of a positive system-reference input gives a positive product with the corresponding reference block, hence the averaged sum belongs to the closed separable cone. Complete positivity follows by the same amplified formula. The maps are trace-norm contractions, also on nonpositive inputs by testing with bounded operators (the sample pinching has dual norm at most one by orthogonal blocks). Thus finite matrix units and finite-rank tests suffice by approximation of inputs in trace norm and compact tests in operator norm. Use 8A and §1A respectively for instantaneous times and windows.

⟨1⟩2. Full site mass implies that $1-\mathsf P_{\rm pp}$ kills the origin almost surely and then every site, by positivity and translation. The trace formula gives the equivalence with trace preservation. If trace is preserved in the limit, truncate a positive output to a fixed finite coordinate set containing all but a small trace of its limit. Its complementary trace is then small for large times by convergence inside. Each off-block trace norm is bounded by the geometric mean of the two diagonal traces by factoring through the positive square root. Finite-dimensional convergence, then increasing sets, proves trace norm convergence. Extend by linearity. In the opposite case even weak convergence in the trace class fails on the site input. Matrix units force the only possible limit to be $\Psi(|o\rangle\langle o|)$ while testing with the identity would give trace one. These topologies concern fixed inputs, with no assertion of a channel norm rate or convergence on arbitrary infinite co-infinite site sets in the defect case.

## 9. What the marker cannot decide

**9A. PROVED obstruction.** Even knowing the complete band projections, their exponential bounds and nonzero markers, and the density of states does not in general decide the mass alternative. In the pure point alternative the exponent two cannot be improved from the band geometry and orthonormality alone. The following comparison keeps the clean magnetic bands fixed. Its operators are **auxiliary**, outside the nearest-neighbour plus diagonal Gaussian family. It is not a counterexample to a sharper theorem using that family.

⟨1⟩1. Use the clean three-site **Bloch fibre of the infinite plane**, at flux $1/3$. For each of its three rank-one band projections $P_j(k_1,k_2)$ take the unit section
$f_j=P_j e_0/\|P_j e_0\|$ where defined, $e_0$ the first cell vector. The zeros can occur only in $Z=\{0,\pi\}^2$. In fact, for the fibre $K_{\rm f}$ with indices $0,1,2$, the determinant of the three columns $e_0,K_{\rm f}e_0,K_{\rm f}^2e_0$ has modulus
\[
 |2i\sin k_1+(K_{\rm f})_{22}-(K_{\rm f})_{11}|
    =2\sqrt{\sin^2 k_1+3\sin^2 k_2}.
\]
This follows by expanding the first column with the wrap phase in step 3A. In an eigenbasis the same modulus is the product of the three component moduli times the Vandermonde of the three levels, bounded by $6^3$ times any single component modulus. With $r$ the torus distance to $Z$ it follows that $\|P_j e_0\|\ge r/200$ by $|\sin k|\ge 2\,{\rm dist}(k,\pi\mathbb Z)/\pi$. Assign arbitrary unit sections at the finite exceptional points.

⟨1⟩2. **Spatial tails of the basis.** At any base point a fixed contour of radius $1/2$ about the chosen level works locally because the band separations exceed one. Resolvent differentiation at that point gives first and pure second coordinate derivative norms of the projection at most $4,36$ respectively, using $\|G\|\le2$ and both fibre derivative orders at most two. Normalising a vector $q'$ with those bounds gives second derivative norm at most $72/\|q'\|+96/\|q'\|^2$ by differentiating its norm twice. Thus $|\partial_i^2 f_j|\le5\cdot10^6/r^2$ for either coordinate, using $r\le\pi/\sqrt2$. For a centred second difference of step $v\in(0,1]$ in either coordinate the squared Haar $L^2$ norm is at most $10^{15}v^2$. Indeed on the four disks of radius $2v$ use norm four, outside use $2\cdot10^7 v^2/r^2$ by integrating the second derivative. For the latter integral use four full polar integrals $2\pi\int_{2v}^\infty r^{-3}dr$, then divide by $4\pi^2$.

Average in $v\in[0,2/N]$, $N\ge2$. For a Fourier index $|m|\ge N$ in that coordinate, the mean of $|e^{imv}-1|^4$ is at least one by Jensen and $2-2\operatorname{sinc}(2m/N)\ge1$. Parseval and the union of the two coordinates therefore bound the Fourier squared tail at sup index $\ge N$ by $8\cdot10^{15}/N^2$. Inverse Fourier transformation gives a vector $w_j$ on sites. Its translates by $(3l_1,l_2)$ form an orthonormal basis for the band, since multiplication by $f_j$ is a unitary from scalar $L^2$ onto the rank-one range. For $R\ge24$ the physical mass of $w_j$ outside radius $R/2$ is at most $8\cdot10^{15}(12/R)^2$ since site positions have sup distance at most three times the cell index norm plus two.

⟨1⟩3. Assign to these basis vectors independent Gaussian variables and use the standard Gaussian distribution function followed by the quantile of the normalised clean density of states of that band as eigenvalue. The clean measure is absolutely continuous. Indeed away from $\sin k_1=0$ the implicit derivative of the cubic level in $k_1$ is nonzero, so one-dimensional change of variables and Fubini prove this even for every vector spectral measure of the clean operator. Thus the independent levels are simple almost surely, and the new bounded operator has pure point type. To have stationarity at sites, average its magnetic translates over the three choices of cell origin (equivalently select by the thirds of an extra standard Gaussian's distribution function). Translations by $(3l_1,l_2)$ act on the unshifted basis by ordinary translation. Every band projection itself is unchanged, and the mean trace per site on any energy subset is the original density-of-states measure by the quantile choice.

By summing the site plateau over the cell origins its tail is exactly the average over the three bands of the probabilities that two independent draws from $|w_j|^2$ have sup separation larger than $R$. Indeed sum the products of the two translated squared components over all cell anchors, then average the three possible launch residues. The resulting first coordinate of the draw ranges over every site exactly once per band, with factor $1/3$. By step 2 this tail is at most $10^{19}/R^2$ for $R\ge1$ including small $R$ by the bound one. For the reverse bound apply 5A with $m=3R$ directly to the isometry of labels at the translated anchors of one band onto its basis. Then the two traces agree, $\mathcal L_W=0$, and $\mathcal E_W$ is $1/3$ times the single-vector tail beyond $3R$. Its column phases can be chosen by transport from the anchor as in §6, or by phase-fixing the translated prototype at a fixed nonzero component. Thus the latter tail is at least $3/(2\pi^2(250R)^2)$ at $R\ge R_0$. An independent second draw lies within $2R$ with probability at least $1/2$ for $R\ge10^{10}$ by step 2. Hence the full plateau is at least $1/(4\pi^2(250R)^2)$ for $R\ge\max(10^{10},R_0)$.

⟨1⟩4. The clean operator with the identical band projections and density of states has purely absolutely continuous type by step 3 and defect one. If desired both examples can be conjugated by the same diagonal of independent Gaussian phases $e^{iv_x}$, leaving the comparison and all site probabilities unchanged. The examples distinguish the missing information **within** the bands. In the original model one possible route to full mass would be a proof of pure point type off a deterministic Lebesgue-null exceptional set, since §1A would remove that set. Mere failure of a quantitative localisation condition at one or more energies gives no such result. I have neither this input nor a proof of positive continuous mass.

## 10. Spectral location, weight and intermediate distances

**10A. PROVED.** At the stated disorders for $\pm1/3$, all energies outside (6.4) have exponentially decaying averaged spectral correlator, in the integrated sense below. For every flux, one can also discard any parts at clean spectral distance at least $\delta\le2$ with $\lambda\le\lambda_g(\delta)$. In particular the windows can be intersected with the closed $\delta$-neighbourhood of the three clean bands when that condition is met. It is always possible here to take $\delta=1$. The excluded region can grow towards the entire clean resolvent set as $\lambda\downarrow0$. This gives no thin neighbourhood of a putative single critical energy **inside** a clean band.

⟨1⟩1. On the plane use $B_{\rm loc}=\max(B,16000/\delta^2)$ and $w_{\rm loc}=\min(w,\delta/1000)$ combining 3C with 2A. With no special row, use 2A alone for the excluded set at that distance. For a finite open patch of arbitrary shape use the same estimate with $\delta=1$ only on $|E|\ge5$ at $\lambda\le.206$. Indeed the norm bound four and the folded conjugation apply to the restriction. The special inner-gap estimates have only been proved on the plane. Write $I_{\rm loc}$ for the excluded set, $w'=w_{\rm loc}$ and
\[
 C_{\rm loc}=2M\lambda^{-1/3}B_{\rm loc}(10+4/w')+2,\qquad
 C_{\rm tail}=C_{\rm loc}(1+8/w')^2.
\]
Then with $n=|x-y|_1$,
\[
 \mathbb E|\omega_{xy}|(I_{\rm loc})\le C_{\rm loc}e^{-w'n/2},
 \qquad D_R(I_{\rm loc})\le C_{\rm tail}e^{-w'(R+1)/4}.               \tag{10.1}
\]
Indeed use (2.6) through $|E|\le5+n$. In any finite patch
$\mathbb E\langle x|e^{bK}|x\rangle\le e^{4|b|+\lambda^2 b^2/2}$ by expansion in hops. Absolute walk counts give $e^{4|b|}$ and Gaussian averaging over nonnegative dwell fractions of sum one costs at most $e^{\lambda^2 b^2/2}$. Pass to the plane on bounded continuous truncations and then by monotone convergence. Chernoff gives mean two-sided site tail at most $2e^{-(1+n)^2/(2\lambda^2)}$. Cauchy–Schwarz bounds the variation there by the same number. Use $\lambda\le\lambda_g(2)<1/2$ and $2ne^{-w'n/2}\le4/w'$. Summing the pointwise estimate outside the square with half its exponent gives (10.1) by the geometric series and pure point type from 2B.

⟨1⟩2. **Strict upper bounds.** For the union $I_{\rm win}$ of the remaining windows one has
\[
 \begin{aligned}
 \mathcal T(\mathsf P_{I_{\rm win}})&\le
   \min\{M|I_{\rm win}|/\lambda,\ 1-p_b\},\qquad
 p_b=\int_{b/\lambda}^\infty \rho(v)\,dv,\\
 P_R(\infty)&\le 1-p_b+C_{\rm tail}e^{-w'(R+1)/4}.
 \end{aligned}\tag{10.2}
\]
Here $b=E_b$ for (6.4), or take any $b$ with $I_{\rm win}\subset[-b,b]$ on the plane. To prove the second mass bound, in a large square the sites of one checkerboard parity with $\lambda v_x>b$ span a subspace where the form strictly exceeds $b$ times the squared norm. There is no hopping on that parity. Min-max bounds the level count above $b$ from below by their number. Repeat below $-b$ and average. The mean normalised counting measure tends weakly to the plane site measure averaged in disorder. For detail, root a square at a site tending away from the boundary. Translated restrictions, with the magnetic gauge corrected and the field coupled to the plane, converge on the core as in §1A. Thus mean continuous bounded tests converge uniformly once the distance to the boundary tends to infinity (otherwise take a contradicting sequence). The fraction at bounded distance vanishes. The endpoints have zero mean mass. This proves the claimed $p_b$, and §1A gives the length bound. Add (10.1). For a statement $P_R(\infty)\le1-p_b/2$ it suffices to take $R+1\ge(4/w')\log(2C_{\rm tail}/p_b)$.

⟨2⟩1. A version uniform over open patches including the plane holds with $b=5$ and $p_b$ replaced by
$p_{\rm u}=(2/5)\int_{6/\lambda}^\infty\rho(v)\,dv$.
At the launch the spectral mean is $\lambda v_o$ and variance at most four by the hopping row. If $\lambda v_o\ge6$ the mass above five is at least $1/5$ by the one-sided variance bound, obtained by applying Markov to the squared centred variable shifted by four toward the tested tail in absolute value (on a deviation $\le-1$, subtract four). Use also the negative side. Thus the uniform estimate follows with the patch constants of step 1. In fact set
$R_{\rm u}=\lceil(4/w')\log(2C_{\rm tail}/p_{\rm u})\rceil$.
The inside plateau at this radius is at least $p_{\rm u}/2$. By Cauchy–Schwarz over atoms and disorder, $\Pi_{xo}\le\sqrt{\Pi_{oo}\Pi_{xx}}\le\sqrt{\Pi_{oo}}$ (use positivity of each projection). Hence $\Pi_{oo}\ge[p_{\rm u}/(2(2R_{\rm u}+1)^2)]^2$ uniformly, a strict ceiling below one even for $P_0(\infty)$. These are very small improvements on one. They do not prove any positive lower bound on a decay exponent.

⟨1⟩3. **Lower bounds and meaning of weight.** Each interval of (6.4) has mean launch mass at least
\[
                \frac13\left(1-\frac{\lambda^2}{(\Delta-\epsilon)^2}\right).       \tag{10.3}
\]
To see this, for a clean spectral subinterval of mesh $r$ in one band let $P'$ be its clean projection and $E'$ a point of that subinterval in the band. The squared trace norm of order two of $(K-E')P'$ is at most $(r^2+\lambda^2)\mathcal T(P')$ by independence from the deterministic column and centring, using $\mathbb E\|V P'\delta_o\|^2=\mathcal T(P')$. By spectral calculus the complementary projection to the corresponding interval (6.4) times $P'$ has squared norm at most this divided by $(\Delta-\epsilon)^2$. Sum over the disjoint pieces using cyclicity and send $r$ to zero. The clean band trace is $1/3$. This proves (10.3) by tracing the overlap.

For the **escaping** mass at radius $R$ each interval supplies (6.2), and after any additional exclusions of step 1 it supplies at least that amount minus the right side of (10.1). At least one energy in each closed interval of (6.4) must fail to have a neighbourhood with pure point type and exponential mean correlator. Otherwise a finite cover and a disjoint Borel refinement would give an exponentially small $D_R$ there. Nothing here makes the set of such energies have positive site spectral weight. For instance a deterministic finite set has zero weight by §1A. For actual continuous mass the bounds proved are zero from below and the ceiling in (10.2) from above. Arbitrarily slowly decaying atomic tails and a defect are different possibilities for the same escape observable.

**10B. PROVED.** At $\pm1/3$ there are also the following stronger short- and intermediate-distance bounds, independent of the marker constants.
\[
 P_0(\infty)\ge1-\left(\sqrt{(1-q')/3}+\sqrt{2q'/3}\right)^2,\quad
 q'=(\lambda/\Delta)^2,\qquad
 P_R(\infty)\ge10^{-4}\quad(1\le R\le 1/(375\lambda)),                 \tag{10.4}
\]
for $0<\lambda\le .206$. The second range is nonempty only at sufficiently small disorder.

⟨1⟩1. Assign each atomic eigenvector $f$ to the nearest clean band to its energy $E$ (break ties by the lower band), with projection $P'$. Then $\|(1-P')f\|^2\le\lambda^2\|Vf\|^2/\Delta^2$ since every other band is at distance at least $\Delta$. The mean sum with weights $|f(o)|^2$ is at most $q'$ by nonnegative transport from $x$ to $y$ of $\sum_f|f(x)|^2v_y^2|f(y)|^2$ and $\sum_f|f(o)|^2\le1$. Use $P'(o,o)=1/3$ for every band. Split $f(o)$ into its two projected parts in the norm with these weights and expectation. By Minkowski this bounds $\sqrt{\Pi_{oo}}$ by $\sqrt{(1-q'')/3}+\sqrt{2q''/3}$, where $q''\le q'$ is the actual mean complementary squared norm with those weights. The expression increases up to $2/3$, and $q'<2/3$. This gives the first assertion.

⟨1⟩2. **Transfer a finite-time test to the plateau.** For every $R\ge1$ put $S'=\{|x_2|>3R\}$. Then
\[
                   \sqrt{p_t(S')}\le3\sqrt{P_R(\infty)} .              \tag{10.5}
\]
For each sample take the matrix $W_{x,(y,E)}=\mathsf P_{\{E\}}(x,y)$ with a label for each atom at each site. This is a contraction with $WW^*=\mathsf P_{\rm pp}$. Multiply it by the entry multiplier in the vertical displacement $x_2-y_2$ equal to one for modulus at most $R$, zero from $2R$, linear between. The resulting $W'$ has norm at most $\sqrt3$. Indeed the multiplier is the convolution on integers of two interval indicators of lengths $3R$ and $R$ with centres aligned after reflection, divided by $R$. Its Fourier kernel has normalised $L^1$ norm at most $\sqrt3$ by Parseval and Cauchy–Schwarz. The mean squared row norm of $W-W'$ at zero is at most $L'=\sum_{x\notin B_R}\Pi_{xo}$. Its mean squared column sum at site zero over all energy labels has the same bound, by entry symmetry. All these traces are finite by the projection identity. Measurability is as in §2B, with translations permuting the atom labels.

Let $D_u$ multiply each label by $e^{-iu E}$. The pp evolution is $W D_u W^*$. Use a second truncation $W''$ by the sharp indicator of vertical displacement of modulus at most $R$. The same squared error $L'$ applies and its norm is finite by summing $2R+1$ single diagonals in that coordinate. Write
\[
 W D_u W^*=(W-W')D_u W^*+W'D_u(W-W'')^*+W'D_u W''^* .
\]
The last term vanishes from the launch to $S'$. For the first take the mean squared row norm at zero, at most $L'$ by contraction, and translate to the mean squared column norm. For the second apply $\|W'\|\le\sqrt3$ directly to the launch column, giving $3L'$. The squared norm of the continuous evolution on the launch has mean equal to the defect $d_{\rm c}$. Thus the left side in (10.5) is at most $(1+\sqrt3)\sqrt{L'}+\sqrt{d_{\rm c}}\le3\sqrt{L'+d_{\rm c}}$ by Cauchy–Schwarz. This proves (10.5).

⟨1⟩3. **A clean ballistic test.** On the clean fibres let
$V_2'=6\sin(3k_2)(3K_{\rm f}^2-6)^{-1}$ and $v_2=\mathcal T((V_2')^2)$. This operator commutes with the fibre and gives the derivatives of its three levels by the cubic. Thus $\|V_2'\|\le2$ by the norm of the fibre derivative. Moreover
\[
 v_2\ge6(1/6^2+2/17^2)>.45^2,\qquad
 \|\partial_{k_2} V_2'\|\le15.
\]
Use the upper bounds $6,17,17$ on $|p'|$ on the central and two outer bands, then average the sine square. For the derivative use $\|(3K_{\rm f}^2-6)^{-1}\|\le .23$ by the band edges, giving $18\cdot.23+6(.23)^2\cdot12\cdot2.733<15$.

Put $U_0=e^{-iu K_0}$. In the trace inner product,
$\langle U_0 V_2',[Y,U_0]\rangle_2=u v_2$ by Duhamel and fibre trace cyclicity, since the band diagonals of $\partial_{k_2} K_{\rm f}$ are the level derivatives. These clean operators are magnetically covariant since the sine is a combination of translations by three and the other factors are functions of $K_0$. Thus this is a single-column inner product. On $|x_2|\le3R$ its modulus costs at most $3R\sqrt{v_2}$ and on the rest move $Y$ to the first factor, using $\|[Y,U_0 V_2']\|_2\le2u\sqrt{v_2}+15$ for $u>0$. Hence
\[
 \|\chi_{S'}U_0\delta_o\|\ge
             \frac{\sqrt{v_2}-3R/u}{2+15/(u\sqrt{v_2})}.
\]
The disordered column differs in root mean square by at most $\lambda u$, by Duhamel and $\mathbb E\|V U_0(u')\delta_o\|^2=1$. For unbounded diagonals first truncate in magnitude, use the same second moment upper bound and then take strong resolvent limits. At $u=30R$ the clean bound exceeds $.11$ and $\lambda u\le .08$ on the stated range. Now (10.5) proves (10.4). This argument uses a Bloch calculation for the infinite lattice and no finite-system extrapolation.

## 11. Checks, limitations and the next benchmark

**11A. Reproduction.** From the project root run

```bash
bash theory/large_t/scratch58/run.sh
```

The saved standard output is `theory/large_t/scratch58/checks.txt`. Python 3 and NumPy suffice, with assertions enabled. The script runs jobs sequentially at niceness 10, one numerical thread and a 6000000 KiB address-space cap. The only computer-assisted ingredients needed beyond elementary closed-form comparisons are the scalar enclosures in §3. They are deterministic integer or rational comparisons. In particular the arrays in the two quadratures are signed integers, with product bounds checked before multiplication. The successive checks are as follows.

1. `finer.py` bounds all one-variable conditional tails and the capped second moment. Use the first twenty tail entries of the printed list and the final True.
2. `branch.py` uses those twenty entries and bounds the average over the four directions, with upper ceiling $261367/10^7$.
3. `overflow.py` checks the three intervals of the scaled overflow calculation, all below $2.49$.
4. `constants.py` checks clean inverse moments, elementary rounding, gap margins and all four absorption comparisons. The two lines prefixed by `improved` report the bounds in 3C. The script also checks elementary rounded inequalities in §§2, 5, 6 and 10 and prints both onsets. No optimality is claimed.

The earlier partial text and the exploratory scripts in the scratch directory are not inputs. Floating-point optimisation and quadrature used to choose parameters are **exploratory only**. No sampled lattice evidence is used. The result is a research draft for a referee of the other model. No record status has changed.

**11B. What limits the argument.** A direct norm perturbation by the Gaussian diagonal has infinite norm almost surely, by independence at arbitrarily many sites. Replacing it by a bounded potential everywhere silently changes the question. The clipped resolvent identity leaves an error, and its cost in column summation is the limiting comparison. With the fixed parameters $A_0=23/8$ and $k=.010$, even sending the strip width to zero requires $(23/8)\lambda_*<\Delta-2.733(e^{.010}-1)$ in the displayed bound. The product test of 3C is already close to one before that. Keeping the positive form (3.1), accounting for correlations of the residual with the unmodified Green function, and using the first clean column in (3.5) are what made the stronger rows possible. The estimates use absolute values from the first residual onwards. Quantisation itself costs no extra factor in the disorder range. A further improvement should look at several sites of the resolvent together, especially the effect of the signs before the fractional power.

The spatial lower bound uses loss of rank information in an area proportional to $R^2$. The example in §9 attains that power in the wider class. To lower two for this Hamiltonian requires extra dynamical or probabilistic structure. A promising missing input for an **upper bound on the tail** would be localisation with controlled deterioration off a short list of energies. For precision, suppose for $0<r\le1$ in a compact window of total length $\mathcal B$ there are at most $m'$ exceptional intervals of length $2r$, while off them the integrated mean correlator is at most $C' r^{-p'}e^{-c' r^{\nu'} |x-y|_1}$ with $p'\ge0,c',\nu'>0$ independent of $r$. Then the tail is at most
\[
 2m'Mr/\lambda+
 C'r^{-p'}(1+4/(c'r^{\nu'}))^2 e^{-c'r^{\nu'}(R+1)/2}
 +C_{\rm tail}e^{-w'(R+1)/4}.
\]
Indeed use spectral averaging in the exceptional set, pure point type off it (or the following argument), and the sum of the exponential as in 10A. A summable correlator ensures pure point type there since the evolved projected column has uniformly small mean squared tail, and averaging inside then exhausting forces its full trace into atoms by §1A. Taking $r=[(2/c')(p'/\nu'+2+1/\nu')\log(R+1)/(R+1)]^{1/\nu'}$ when at most one makes the second term algebraically small. This is a conditional reduction. No such input is established here.

**11C. Recommendation and forecasts.** I would use $(\alpha,\sigma/J)=(1/3,1/5)$. This uses the wider strip, an exactly soluble clean band polynomial and separate lower bounds from three bands. It keeps some distance from the sufficiency limit. Very weak disorder makes the clean propagation regime a more serious distraction in finite patches. The large onset in (6.5) still precludes reading off an exponent by simulating at the certified scale.

* The upper restriction $a\le2$ on any power exponent already follows in this draft. My subjective odds for independent verification are 85%, and for improving it strictly below two in one further campaign 20%. For proving some **positive** lower bound on $a$ there in one further campaign I give 10%. Such a bound would already settle the mass alternative. I put 70% on full mass being true there, 55% on a genuine positive limiting power exponent and 20% on finding a simple all-large-times logarithmic lower rate for $m_2$ in one more campaign. These percentages express subjective judgements.
* I expect disappearance of the nonzero-marker regime on a scale of order $J$ in standard deviation, with low confidence even in a factor of two. I put 60% on that regime persisting past $\lambda=.5$ at $1/3$. There need not be a single monotone transition by anything proved here. The numerical width $5$ to $6$ often quoted for a different distribution corresponds only by second moments to $5/\sqrt{12}$ to $6/\sqrt{12}$. It is neither a Gaussian threshold nor a result for this benchmark flux. I found no verified value for the Gaussian model. The isolated-critical-energy scaling picture would give $a=1/\nu_{\rm loc}$ and moment exponent $1-1/(2\nu_{\rm loc})$ assuming smooth nonzero spectral density, lengths $|E-E_c|^{-\nu_{\rm loc}}$ and diffusion up to that length. Integrating $\min(u,|E-E_c|^{-2\nu_{\rm loc}})$ gives the latter power for $\nu_{\rm loc}>1/2$. This physical hypothesis needs information beyond (6.5).

## 12. Rung 3 and sources

**12A. REFUTED for a single wall site.** On $x_2\ge0$ with an open wall and launch at the origin the mean displacement parallel to the wall is **exactly zero at every time**, at all fluxes and disorders here. This holds also on a patch symmetric about the perpendicular through the launch.

⟨1⟩1. Checkerboard conjugation and Gaussian sign reversal give evenness in time on this graph, as in 8A. Complex conjugation reverses time and field, so the averaged populations are even in field. Reflection $x_1\mapsto-x_1$ reverses the field in the displayed gauge and preserves the disorder law. This makes the populations even in the parallel coordinate. First moments are finite by the absolute pair-walk bound in 8B with the extra factor of total length, at most $8|u|e^{8|u|}$. Every mixture of site launches likewise has zero mean change of the parallel coordinate on the half-plane by translation. A finite patch cannot sustain unbounded signed displacement for any input.

**Rung 3 target, CONJECTURE.** At the benchmark in 11C, on the infinite half-plane, take a fixed disorder-independent coherent packet supported on the first two rows and $|x_1|\le16$. Find one such unit vector $\psi$ and a direction $s'\in\{-1,1\}$ with
\[
 s'\left(\operatorname{Tr}X\Phi_t^{\rm wall}(|\psi\rangle\langle\psi|)
                         -\langle\psi,X\psi\rangle\right)
                      \ge 10^{-6}Jt-10^3\qquad(t\ge0).
\]
These are proposed target constants, with 35% subjective odds for the stated inequality and 10% for a proof next campaign. Start with $(|o\rangle+i|e_1\rangle)/\sqrt2$ and its conjugate. Its initial velocity in hopping units is $+1$ by $i[K,X]$, reversing for the conjugate. A positive late velocity requires more. A state formed by applying a filter of the *sample* Hamiltonian depends on the disorder and does not by itself answer this channel question. In a finite patch the natural version stops before the other walls are reached.

**12B. PROVED MODULO a recent preprint theorem, for spectral type only.** If Theorem 1.1 of Becker–Yang in the version linked below holds as stated, then in the open lower strip of 3C the Dirichlet half-plane has an absolutely continuous component of multiplicity at least one almost everywhere, and a wall launch has strictly positive mean continuous mass. This is a separate conditional observation. It is not used in §§1–11 and gives no signed velocity. Here is the check of applicability, including the unbounded diagonal.

⟨1⟩1. For the preprint's **bounded** discrete hypotheses use $\arctan K$ and $\arctan K_{\rm wall}$, with the interval mapped by arctangent. The symmetric resolvent formula is $\arctan K=\tfrac12\int_1^\infty(G(iv)+G(-iv))\,dv$ in the strong sense by scalar calculus. The folded estimate in 2B gives off-diagonal decay with prefactor $8e^{.1}$ and exponent $.1$, with the diagonal bounded by $\pi/2$. This is (D1). For (D2) decouple along the wall and apply the resolvent identity. At two sites above the wall each crossing contributes at most $4/v^2$ times $e^{-.1l}$ with $l$ the sum of the distances from the sites to the endpoints of that crossing. There is only one orientation coming from the decoupled half-plane. Since $l\ge\max(|x-y|_1,x_2+y_2)$, summing with half the exponent left gives the bound $164 e^{-.025(|x-y|_1+x_2+y_2)}$ after integration, using $1+2/.05=41$ for the parallel sum.

⟨1⟩2. For every bounded Borel function of modulus at most one constant on each of the two outer rays of the strip, bound its entries by the sum of the lower Fermi projection modulus, the upper complementary projection modulus and the spectral variation on the strip. Call this envelope $Z(x,y)$. By §§2–3 its mean is at most $[2(B+4)+1+4M\lambda^{-1/3}\epsilon B] e^{-w|x-y|_1}$. Thus $\sum_{x,y}(1+|x|_1)^{-4}e^{w|x-y|_1/2} Z(x,y)$ is finite almost surely by summability in expectation. This gives (D3) for all interior intervals by composition with arctangent, including every polynomial decay order, and (D4) is simplicity from 2B.

⟨1⟩3. The index is nonzero **simultaneously** at all cuts in this strip. Apply 4A step 2 with the same envelope $Z$ replacing the fixed projection bound (for entry cubes use $|P(x,y)|^3\le Z(x,y)$). This gives almost sure domination for all cuts, and one-sided Schatten-3 convergence of $P-U_a P U_a^*$ by entrywise one-sided convergence. Its cubic trace is integer. The compression $P U_a P+1-P$ is Fredholm because the conjugated projection differs compactly, with inverse modulo compact operators given by the adjoint. Its index is the negative of that cubic trace by the endpoint eigenspaces in 4A (the kernel maps by $U_a$ onto $\operatorname{ran}(U_a P U_a^*)\cap\ker P$). Moving the phase origin to a lattice site and defining its value there to have modulus one changes the compression by a compact operator since the diagonal phase difference tends to zero at infinity. At an atom the two limiting projections differ by finite rank, so the index has no jump. Here one uses the elementary Fredholm facts of invariance under compact perturbation and invertibility modulo compacts. Thus the integer is constant, and 4A at the midpoint supplies its nonzero value.

⟨1⟩4. The cited theorem now would give the stated multiplicity. On this bounded interval arctangent and its inverse preserve Lebesgue null sets, so the conclusion transfers to the original operator. The entire wall row is cyclic as a family by applying the Hamiltonian successively to site vectors and solving for the next row by its nonzero vertical bond. Thus the absolutely continuous subspace on the strip cannot be invisible to the whole row. Translation in law along the wall gives strictly positive expected mass at the origin, since zero expectation would imply zero at every wall site almost surely. By the time-window argument of §1A this yields a wall plateau defect. This implication gives no effective size of that defect. My odds that the imported assertion suffices after independent review are 75%.

### Literature and reading levels

* [Avila–Jitomirskaya, The Ten Martini Problem, Annals of Mathematics 170 (2009), 303–342](https://annals.math.princeton.edu/wp-content/uploads/annals-v170-n1-p08-p.pdf). Full-text introduction and Main Theorem read. The sole specialist external input to the bulk conclusions is the Cantor spectrum assertion for every irrational frequency and nonzero almost Mathieu coupling, used only for existence in 4B.
* [Aizenman–Graf, Localization bounds for an electron gas, §5 Theorem 5](https://arxiv.org/pdf/cond-mat/9603116) and [Becker–Han, Density of states and Delocalization for discrete magnetic random Schrödinger operators, Proposition 1.1, Theorem 2 and the compact support hypothesis](https://arxiv.org/pdf/2004.06189). Full-text excerpts read. They give context for quantisation on localised intervals and for the weak-field lattice problem respectively. [Germinet–Klein–Mandy](https://arxiv.org/abs/0902.4300), abstract read, treat an unbounded random perturbation of a Landau Hamiltonian. I have not used a continuum result for the lattice.
* [Monaco–Panati–Pisante–Teufel](https://arxiv.org/abs/1612.09552) and [Li–Dong–Ledwith–Khalaf](https://arxiv.org/abs/2407.02561), abstracts read, concern the localisation obstruction for periodic Wannier functions and real-space representations of Chern bands. Section 9 uses its own explicit section. Section 5 uses a mean trace estimate for a finite-distance approximation by label vectors.
* [Sheng–Weng–Gao](https://arxiv.org/pdf/cond-mat/9512098), discussion of the numerical $5<W_c<6$ range, and [Sheng–Weng](https://arxiv.org/pdf/cond-mat/9609095), introduction on field dependence, full-text excerpts read. Those numerical results are for box disorder and used only to interpret the literature question in the brief. [Nandkishore–Potter, equations (2)–(3)](https://arxiv.org/pdf/1406.0847), full-text excerpts read, give the heuristic for the energy-integrated second moment.
* [Elgart–Graf–Schenker, Equality of the bulk and edge Hall conductances in a mobility gap, (1.1)–(1.8), (1.12), (1.15), Theorem 1](https://arxiv.org/pdf/math-ph/0409017), full-text excerpts read. Their mobility-gap observables involve a localised-band correction or ordered limits with a time average. They are current traces. Their equality with a bulk invariant does not prescribe a packet trajectory. [Bols–Werner](https://arxiv.org/abs/2101.08603), abstract read, address an actual bulk spectral gap. [Becker–Yang, Don't mind the gap, arXiv:2609.25000v1, Theorem 1.1 and §2.1](https://arxiv.org/pdf/2609.25000), introduction and discrete hypotheses read in full-text excerpts, proof not audited. This preprint is the specific outstanding external dependency in 12B.
* The earlier magnetic draft, the later round of review of the preceding localisation proposal, and the project's magnetic literature notes prompted the questions about the marker, the two-step recurrence and the edge. None supplies a premise to a proof here.

