# A polynomial time window for local memory

This appendix proves a time-uniform estimate for the return loss in both models. It uses a local unitary rotation after the single-bond dynamics has been identified. For the Anderson model, the estimate applies at a specified vertex of any simple graph of bounded degree with hopping of modulus $|J|$ on every edge. For the interacting model, it applies in the bulk of the nearest-neighbour chain with interaction $Vn_jn_{j+1}$. In both cases the independent site fields are $N(0,W^2)$ and $J\ne0$.

Write $\varepsilon=|J|/W$, $\tau=|Jt|$, $T=1+\tau$, and divide the Hamiltonian by $|J|$. Orient each edge arbitrarily. Its dimensionless bare detuning is $d_e=(h_i-h_j)/|J|$. All constants below are uniform in the volume and in the fields, apart from the stated dependence through the $d_e$. They may depend on the degree bound, $|V/J|$ and the fixed integer moment order $k\ge1$.

## Theorem P. Local return and spin-memory losses

For the single particle set $Y=1-|\langle x|U|x\rangle|^2$. For the spin chain put $Y=1-2^{-L}\operatorname{tr}(Z_x U^* Z_x U)$ and take the full infinite-temperature trace. Let $I$ be the edges meeting $x$. Write $Y_e$ for the loss with just edge $e$ allowed to exchange particles locally, and with its two exterior occupations frozen in the spin-chain case. The latter still participate in the trace and their diagonal interactions are retained. The isolated-bond observable has exactly the same random detuning as in the full model.

For $0<\varepsilon T\le1$, one has
$$
\left|\mathbb E Y^k-\sum_{e\in I}\mathbb E Y_e^k\right|
\le C_k (\varepsilon T)^2
            [1+\log(1/(\varepsilon T))]^2. \tag{P1}
$$
In particular the error is $o(\varepsilon)$ uniformly on $0\le \tau\le\varepsilon^{-\alpha}$ for every fixed $0\le\alpha<1/2$. This gives a window in hopping units. It is not a bound uniform over all times.

### Proof of the local cutting estimate

**$\langle1\rangle1$.** Deleting one hopping edge $e$ changes the full unitary in operator norm by at most $C m_e$, where
$$
m_e=\min\{1,T/|d_e|\}.
$$
Set $m_e=1$ at $d_e=0$. The estimate holds after any subset of other hopping edges has already been deleted.

**$\langle2\rangle1$.** Write the remaining Hamiltonian as $H=F+B$, with $F$ the site fields. Write the hopping term as $K_e=A_e+A_e^*$, choosing its oriented partial isometry (including its phase) so that $[F,A_e]=d_e A_e$. If $d_e\ne0$, set $S_e=(A_e-A_e^*)/d_e$. Then $S_e^*=-S_e$, $[S_e,F]=-K_e$, and $\|S_e\|\le 2/|d_e|$.

**$\langle2\rangle2$.** Only boundedly many terms of $B$ meet $e$; all other terms commute with $S_e$. Hence $\|[S_e,B]\|+\|[S_e,K_e]\|\le C/|d_e|$. The same statement holds on one-particle graphs and for the even fermionic terms on the chain. For $R=e^{S_e}He^{-S_e}-(H-K_e)$, integrate the conjugation derivative from zero to one. The field part of $R$ is $K_e-\int_0^1e^{sS_e}K_e e^{-sS_e}\,ds$, of norm at most $\|[S_e,K_e]\|/2$. The remaining term has norm at most $\|[S_e,B]\|$.

**$\langle2\rangle3$.** Duhamel's formula for two unitary evolutions gives a propagator difference at most $\tau\|R\|$ in the rotated basis. Undoing the rotation costs at most $2\|e^{S_e}-1\|\le2\|S_e\|$. Taking the smaller of this estimate and the trivial bound $2$ proves the assertion, including $d_e=0$.

**$\langle1\rangle2$.** Deleting a set $D$ of edges costs at most $C\sum_{b\in D}m_b$. Apply $\langle1\rangle1$ successively and use the triangle inequality. The constant in each step is independent of the deletions. $\square$

### Proof of Theorem P

**$\langle1\rangle1$.** The square root $a(U)=\sqrt{Y}$ is nonnegative, bounded, and Lipschitz in $U$ with volume-independent constant.

**$\langle2\rangle1$.** For the particle, $a(U)=\|(1-|x\rangle\langle x|)U|x\rangle\|$. For the spin, $a(U)=\|[Z_x,U]\|_{2,\mathrm{tr}}/\sqrt{2}$, where $\|A\|_{2,\mathrm{tr}}^2=2^{-L}\operatorname{tr}(A^*A)$. Expand the square and use $Z_x^2=1$ and unitarity. The trace of the product of the two Hermitian spins is real by cyclicity. The triangle inequality gives Lipschitz constants $1$ and $\sqrt2$, respectively.

**$\langle1\rangle2$.** Choose $e\in I$ of smallest $|d_e|$, breaking ties deterministically. Write $a_e=\sqrt{Y_e}$. Then $a(U)+a_e\le C m_e$ and $|a(U)-a_e|\le C\sum_{b\in D(e)}m_b$, where $D(e)$ is a bounded set disjoint from $\{e\}$.

**$\langle2\rangle1$.** Deleting all edges in $I$ gives zero loss, since $|x\rangle$ is then an eigenvector or $Z_x$ commutes with the Hamiltonian. By the cutting estimate and Lipschitz continuity, $a(U)\le C\sum_{b\in I}m_b\le C|I|m_e$. Deleting $e$ in the isolated-bond experiment likewise gives $a_e\le C m_e$. If $I$ is empty the theorem holds identically.

**$\langle2\rangle2$.** In the particle case take $D(e)$ to consist of every other edge touching either endpoint of $e$. In the spin case, for $e=(i,i+1)$ delete the hopping on $(i-2,i-1),(i-1,i),(i+1,i+2),(i+2,i+3)$ when present. Both exterior occupation operators are then conserved. On fixing their values, the dimer and distant regions evolve independently up to scalar terms, so that the local full trace gives precisely $Y_e$. The analogous statement for the particle follows from its invariant two-site subspace. Apply the cutting estimate to these deletions.

**$\langle1\rangle3$.** Pointwise, relative to the selected edge, the difference between $Y^k$ and $\sum_{b\in I} Y_b^k$ is bounded in absolute value by a sum of $C_k m_b m_c$ over a fixed bounded set of pairs of *distinct* edges, independently of the choice of $e$.

**$\langle2\rangle1$.** Since $a(U)$ and $a_e$ are bounded, factorizing the difference of their $2k$-th powers gives $|Y^k-Y_e^k|\le C_k(a(U)+a_e)|a(U)-a_e|$. Apply $\langle1\rangle2$. For every omitted $b\in I$, $Y_b^k\le C_k m_b^2\le C_k m_e m_b$. Take the union of the possible pairs over all choices of $e$. The number of pairs depends only on the degree. This step uses the factor $a(U)+a_e$; estimating the difference of the two moments by a first power of the unitary error alone loses a disorder factor.

**$\langle1\rangle4$.** For two distinct edges of a simple graph and $0<\varepsilon T\le1$,
$$
\mathbb E[m_b m_c]\le C (\varepsilon T)^2[1+\log(1/(\varepsilon T))]^2 .
$$

**$\langle2\rangle1$.** The centered Gaussian vector $(\varepsilon d_b,\varepsilon d_c)$ has variances $2$ and covariance $0$ or $\pm1$ according to whether the edges meet. The joint density is bounded by $C\exp[-c(s^2+u^2)]$ with absolute positive constants. Thus the expectation is at most a constant times the square of $\int_\mathbb R e^{-cs^2}\min(1,\varepsilon T/|s|)\,ds$. Split the integral at $|s|=\varepsilon T$ and $|s|=1$ to obtain the bound.

**$\langle1\rangle5$.** Take expectations in $\langle1\rangle3$ and insert $\langle1\rangle4$. Dividing the bound by $\varepsilon$ gives a quantity tending to zero uniformly in the stated time window. All bounds hold in every finite volume with the prescribed local geometry. Passing to the infinite-volume local observable at fixed parameters preserves them, by bounded convergence and the local thermodynamic limit. For the particle this limit also follows by a hopping expansion with bounded hopping in the interaction picture of $F$. For the spin chain a nearest-neighbour locality estimate after removing the site fields applies. $\square$

### Corollary P. Coefficients and order of limits

For $u=d_e/2$ its density is $(\varepsilon/\sqrt\pi)e^{-\varepsilon^2u^2}$. Define $p(u)=\sin^2(\tau\sqrt{1+u^2})/(1+u^2)$ and set $v=V/(2|J|)$. For the particle let $f=p$; for the bulk spin chain let $f(u)=[p(u-v)+2p(u)+p(u+v)]/4$. Writing $z=|I|$, one has
$$
\mathbb E Y^k=\frac{z\varepsilon}{\sqrt\pi}\int_{\mathbb R} f(u)^k\,du
 + O_k\left(\varepsilon^2+
 (\varepsilon T)^2[1+\log(1/(\varepsilon T))]^2\right). \tag{P2}
$$

**$\langle1\rangle1$.** The transition matrix on the singly occupied dimer, up to a scalar and a choice of hopping phase, is the exponential of $u\sigma_z+\sigma_x$. Squaring this matrix's generator gives $(1+u^2)I$ and evaluating its exponential gives $p$. For the spin, half the central configurations are flippable, and a flip changes the spin product from $+1$ to $-1$. The outside occupations shift $u$ by $-v,0,v$ with probabilities $1/4,1/2,1/4$. This proves $Y_e=f(u)$.

**$\langle1\rangle2$.** Uniformly in time, $0\le f^k\le f\le C_v/(1+u^2)$. The error in replacing $e^{-\varepsilon^2u^2}$ by one inside the integral, including its prefactor, is $O_v(\varepsilon^2)$. Indeed $1-e^{-\varepsilon^2u^2}\le\min(1,\varepsilon^2u^2)$ and the two pieces at $|u|=1/\varepsilon$ have the required order. Substitution in (P1) proves (P2). $\square$

The logarithms come from averaging inverse field gaps. The proof bounds many realizations in absolute value and controls the *local observable*; it makes no assertion about an optimal exponent, spectral localization, a growing spatial separation, or the limit $t\to\infty$ at fixed $W$. In physical units the window includes $|t|\le |J|^{-1}(W/|J|)^\alpha$ for every fixed $\alpha<1/2$. A derivative of the analysis that retains coherent phase cancellations or treats larger resonant clusters exactly would be needed to decide what happens at longer times.

### The rare-event distribution

Fix $\tau>0$ and model parameters $v,k$ as above. For each fixed threshold $0<h<1$ in either model, the return or memory loss satisfies
$$
\lim_{\varepsilon\downarrow0}\frac{\mathbb P(Y>h)}{\varepsilon}
     =\frac{z}{\sqrt\pi}\,|\{u\in\mathbb R:f(u)>h\}|. \tag{P4}
$$
The same result extends to continuous probes supported away from zero, by integration against the image of $z\,du/\sqrt\pi$ under $f$. Formula (P4) concerns losses of specified positive size. It does not characterize the much smaller loss in a typical sample.

**$\langle1\rangle1$.** On $[0,2]$ define the finite measure $\eta_\varepsilon(B)=\varepsilon^{-1}\mathbb E[Y\,\mathbf{1}_{\{Y\in B\}}]$. By (P2) its total mass and each integer moment converge to those of the image of $(z/\sqrt\pi) f(u)\,du$ under $u\mapsto f(u)$. These measures have bounded masses. The polynomial approximation theorem on a compact interval now gives weak convergence.

**$\langle1\rangle2$.** The real-analytic function $f$ is nonconstant at $\tau>0$, tends to zero at infinity and has a discrete level set at positive $h$. The limiting measure assigns that level zero mass. Integrating $\mathbf{1}_{\{y>h\}}/y$ against $\eta_\varepsilon$ gives (P4) by approximation by continuous functions. Division by $y$ is bounded on every compact set separated from zero. $\square$
