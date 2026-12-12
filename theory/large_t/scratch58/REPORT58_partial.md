# Report 58. A lower bound on escape in a magnetic field

**Rung 2 · 12 December 2026 · Research draft for a referee of the other model**

## Summary

PROVED means there is a proof in this draft, subject to that review. No status in the record changes. The model is the Gaussian square lattice of the brief. Times in formulas below are in hopping units, $u=Jt$.

1. **PROVED, computer-assisted.** At $\alpha=\pm1/3$, for **every $0<\lambda=\sigma/J\le0.201$**, on the infinite plane, the limiting escape satisfies $P_R(\infty)\ge c/R^2$ at **each** sufficiently large integer $R$. In particular the weighted sum through $N$ grows at least logarithmically and an upper power $C R^{-a}$ requires $a\le2$. Explicit $c$ and onset are in §6. The proof uses the clean cubic twice, for the Chern number and to bound the effect of spatial fluctuations in a clipped Gaussian potential. The fractional moment at the lower cut $\gamma=-(1+\sqrt3)/2$ obeys $\sum_x e^{w|x|_1}\mathbb E |G_{xo}|^{2/3}\le240000$ on $|\Re z-\gamma|\le 0.00005$, $w=0.00005$. Through $0.20$ the strip half-width is $0.0005$ and $w=0.0004$. Rerun **all** proof arithmetic from the root with `bash theory/large_t/scratch58/run.sh` (Python 3 and NumPy, one niced process at a time, integer arithmetic, saved output `scratch58/checks.txt`). There is also a short analytic certificate, §2.
2. **PROVED.** A compact spectral band with nonzero marker already gives this bound, counting its continuous mass as escaped. The proof uses finite energy cells and local rank estimates. It needs no assumption about the point spectrum. Ordinary and Abel mean $m_2$ have explicit logarithmic lower bounds. Instantaneously $m_2(t)\to\infty$ and a logarithmic lower bound holds with an explicit bound on the measure of exceptional times up to **any** horizon (§§7–8). We give a computable lower estimate at individual times. A prescribed logarithmic rate for **all** large times remains open.
3. **PROVED.** At every positive disorder and every flux the instantaneous channel converges against compact tests on every trace-class input, to the atomic operation. Trace-norm convergence on every input is equivalent to full mass. The other alternative precludes even weak trace-class convergence on the site input. Section 9 gives an obstruction to deciding between them with the Chern data, including an example attaining exponent two. The spectral type in the specified model and any positive lower bound on its decay exponent remain **open**.
4. **PROVED.** For reduced rationals with denominator at least three, use any internal clean gap, of half-width $\delta$ capped at 2, and $0<\lambda\le .9\delta/\sqrt{2\log(10000/\delta^{4/3})}$. The same implication holds for irrational flux. Existence for all irrationals uses the published Ten Martini theorem (§4). Zero and half flux have no such gap. Section 10 gives exponential correlator bounds off explicit windows, a strict upper bound on the escaping mass, and an intermediate-distance lower bound. I propose $(1/3,0.2)$ for the next benchmark.
5. **REFUTED** for a wall **site** launch in the reflection-symmetric half-plane, the proposed signed drift is zero. Section 12 gives a coherent-input conjecture, the distinction from a quantised current, and reading levels.

## 1. Notation and elementary spectral facts

| Dictionary | Use here |
|---|---|
| $H,A,\widetilde H$ | insert the Peierls phases of the brief. $K=H/J=K_0+\lambda V$, $K_0=-A_\phi$, $V=\operatorname{diag}(v)$, $\phi=2\pi\alpha$. |
| energy, resolvent and time | $J$ units, $G=(K-z)^{-1}$, $u=Jt$, $L=JT$. In §8 only, the gap argument is given in $\sigma$ units with $s_t=\sigma t$, $h=1/\lambda$. |
| $\mathsf P_I$, marks | spectral projection in the indicated units. $b_j=u_j(x)\overline{u_j(o)}$, ratios complex. $P$ without a subscript is a projection. $P_R$ is always escape, $d=R+1$. |
| $\mathcal T$, coordinates | $\mathcal T(B)=\mathbb E B_{oo}$ with ordinary internal trace when there are fibres. $X,Y$ are multiplication by the two coordinates. $\partial_j B=[X_j,B]$. $m_2$ uses Euclidean distance. The lower bounds also hold with sup distance. |

All constants are rounded outwards. A conditional implication below is a theorem under the hypothesis displayed there. The report uses no unrefereed mathematical assertion. In particular we give new proofs of the magnetic convergence and of the obstruction. The lead from Report 57 was the choice of invariant and the idea of using two propagation steps in place of real signs.

**1A. PROVED.** The atomic definition, spectral averaging, translations and limits used below hold also in the presence of the field.

⟨1⟩1. Real multiplication by the field of site energies is self-adjoint on its multiplication domain. The hopping has norm at most four by row and column sums. Finitely supported vectors form a core by truncation. Open restrictions extended by the exterior diagonal agree eventually on each core vector. Applying the resolvents to the dense image of that core under $K-z$, and using $1/|\Im z|$, proves strong resolvent convergence. Continuous compactly supported spectral tests converge by the resolvent algebra. Site spectral measures then converge weakly since their masses are fixed. The same applies to matrix elements by polarisation with $1,i$ and to products by tightness and approximation by finite sums of tensor products on compact rectangles. The spectral kernels are measurable, first for continuous tests and then by monotone approximation for Borel sets. The same core argument works for varying coupling or flux tending to a limit. For a fixed spectral cut without an atom, approximate its indicator in the scalar spectral measures from above and below, with the tails controlled by tightness. This proves convergence of projection entries there.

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
It is nonnegative, counts continuous mass in $I$, and is additive on disjoint pieces. These equalities concern the lattice itself.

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
In fact $\mathbb Ef\ge(1+|z'|^2)^{-s/2}$ by Jensen. Reflect so $\Re z'\ge0$. On $v\le-A'$ the normalising ratio $\sqrt{1+|z'|^2}/|v-z'|\le1$. On $v\ge A'$ use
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

⟨1⟩4. For (2.1) take $\gamma=E$, $\epsilon=0$, clip at $.9\delta$, $q_0=.9$, $N_0=1/\delta$, $D_0=4$, $k=\delta/70$. Then $g>.04\delta$, $K_c<8000\delta^{-2}$ by (2.3). Use §1A step 3 and (2.2) at $A'=.9\delta/\lambda\ge23/8$. The bracket there is at most $4(A')^{s-1}$, since $2.56+s(3.32+1.28)/(23/8)^2+2/(23/8)^{2s}<4$. Multiplying by $\lambda^s$ gives $b_*\le .53\,\delta^{2/3}e^{-(A')^2/2}$ and $K_cb_*<1/2$. At $\lambda=0$ the clean bound follows directly. This proves 2A.

