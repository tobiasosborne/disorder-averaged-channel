**Occupation times, resonant intervals, and the accuracy of the Brownian-bridge expansion**

A particle released at one lattice site can transfer order-one probability to a neighbor whose energy nearly matches its own. This note gives the probability law of such excursions, its time dependence, and the error made by discarding larger clusters. On the infinite chain the same calculation gives the leading probability of reaching a site at any fixed distance. A separate single-path estimate controls the averaged density of states on the whole real energy axis.

## 1. Model, scales, and conventions

Let $G$ be a finite or countable simple undirected graph of degree at most $D<\infty$, $A$ its adjacency, and $x$ the starting vertex. Write $d_x=\deg x$. For independent standard real Gaussians $g_v$, set
$$
 H=cI-JA+W\,\mathrm{diag}(g_v),\quad U(t)=e^{-itH},\quad
 P_{yx}(t)=|U_{yx}(t)|^2,\quad L_x(t)=1-P_{xx}(t).
$$
Here $J,W>0$, $\hbar=1$, and $\varepsilon=J/W,\ a=J|t|,\ u=Wt$. The density of states changes appreciably on the energy scale $W$. A resonant bond transfers weight on the time scale $1/J$. Fixed $u$ and fixed $a$ are different limiting regimes. On $\mathbb{Z}$, $D=d_x=2$. Kurečić and Osborne take $c=2,\ J=1$ on a ring and use $e^{+itH}$ for their trace. Removing $c$ eliminates a common phase; changing the sign of $t$ conjugates the averaged trace. We use open restrictions for isolated clusters. The Gaussian diagonal is self-adjoint on its multiplication domain, and $\|A\|\le D$, so the bounded perturbation theorem defines $H$ on that domain even in infinite volume.

In proofs, **$\langle1\rangle 2$** denotes a step, and **$\langle2\rangle 2a$** supplies a reason for that step. Estimates on general graphs are uniform in volume except for the explicitly fixed-volume Cesàro result. Real symmetry allows $t\ge0$ in proofs. Theorem 4 gives the rare-event moments, Theorem 5A gives the typical law, and Theorem 6 resolves the spatial dependence. Section 9 compares these results with the literature. The appendix proves the longer time window for the root return-loss moments.

## 2. Integrating out the bridge

For a walk $\pi=(v_0,\dots,v_m)$ with nearest-neighbor steps, use physical jump times $0<s_1<\cdots<s_m<t$, $s_0=0,\ s_{m+1}=t$. Its residence-time vector is
$$
 \ell_\pi=\sum_{j=0}^m(s_{j+1}-s_j)e_{v_j}.
$$
An empty time integral has mass one. An unconjugated path for $U$ has sign $\sigma=+1$, and a conjugated path has sign $-1$.

**Proposition 1 (shared-disorder walk formula).** Expand any product of $b$ matrix elements of $U$ and $\overline U$, all at the same time and in the same realization, as a sum over $b$ walks with prescribed endpoints. For lengths $m_i$, the integrand after averaging is
$$
 e^{-ict\sum_i\sigma_i}\prod_{i=1}^b (i\sigma_iJ)^{m_i}
 \exp\!\left[-\frac{W^2}{2}\left\|\sum_i\sigma_i\ell_{\pi_i}\right\|_2^2\right].
 \tag{1}
$$
Integrate over the product of ordered time simplices. Even on summing all permitted endpoints, the absolute series is bounded by $e^{bDJt}$ when starting vertices are fixed.

**Proof.**

**$\langle1\rangle 1$.** Expand the bounded hopping in the interaction picture of the static diagonal.

**$\langle2\rangle 1a$.** Between two hops a path at $v$ picks up $e^{-i(c+Wg_v)(s_{j+1}-s_j)}$. Their product is $e^{-ict-iWg\cdot\ell_\pi}$. The conjugate has the reversed signs. The time-ordered bounded perturbation expansion converges strongly with norm tail bounded by $\sum_{m>M}(DJt)^m/m!$.

**$\langle1\rangle 2$.** Multiply the expansions. Each collection of walks uses a finite number of Gaussian variables. Their joint characteristic function equals the last exponential in (1). A path has at most $D^m$ choices and the time simplex has volume $t^m/m!$. The product of these majorants justifies expectation, endpoint sums, and rearrangements.

**$\langle1\rangle 3$.** Identify the Brownian-bridge measure. On relative time $s\in[0,1]$, let $f_v(s)=\sum_i\sigma_i{\bf1}_{\{\pi_i(ts)=v\}}$, and $B_v(s)=B^0_v(s)-sB^0_v(1)$ for independent Brownian motions $B^0_v$. For the deterministic step function $f_v$, the bridge integral is a finite increment sum with variance $\int f_v^2-(\int f_v)^2$. Therefore the expectation of
$$
 \exp\!\left[-\tfrac12(Wt)^2\sum_v\int f_v^2
             +Wt\sum_v\int f_v\,dB_v\right]
$$
equals the Gaussian in (1), since $t\int f_v=(\sum_i\sigma_i\ell_{\pi_i})_v$. This verifies the compensated bridge factors on each timed walk without an operator-valued stochastic integration convention. **QED.**

Independent disorder for different paths would replace the squared norm of the sum by the sum of squared norms. The missing cross terms permit paths with matching occupations to survive when $W$ grows.

## 3. The trace approximation of Kurečić and Osborne

On $\mathbb{Z}$ set $X(t)=e^{ict}\mathbb{E}\,U_{xx}(t)$, and $b_0=W^2t^2/2$. The normalized averaged trace on rings tends to $e^{-ict}X(t)$. For lengths $m<N$ a closed walk on the $N$-ring lifts to a closed walk on $\mathbb{Z}$ and its visited sites project injectively, while the two tails are bounded by $2\sum_{m\ge N}(2Jt)^m/m!$.

**Proposition 2 (all bridge orders and certified second order).** On each one-path term write $h_\pi=(W^2/2)(t^2-\|\ell_\pi\|^2)$. Replace $e^{-b_0}e^{h_\pi}$ by $e^{-b_0}\sum_{j=0}^{M}h_\pi^j/j!$ and call the resulting diagonal sum $X_{[M]}$. Then
$$
 |X-X_{[M]}|\le e^{2Jt}\left(1-e^{-b_0}\sum_{j=0}^M b_0^j/j!\right).
 \tag{2}
$$
For $M=1$,
$$
 X_{[1]}=e^{-b_0}\left[(1+b_0)J_0(2Jt)-
           \frac{W^2t}{4J}\sin(2Jt)\right].
 \tag{3}
$$
This is the sign in Kurečić–Osborne Eq. (37) and Supplement Eq. (118). The intervening positive expressions evaluate the magnitude of the subtracted contraction. Formula (2) bounds the error by $e^{2Jt}W^4t^4/8$ at this order.

**Proof.**

**$\langle1\rangle 1$.** All residence times are nonnegative and sum to $t$, hence $0\le h_\pi\le b_0$. The scalar Taylor remainder after multiplication by $e^{-b_0}$ is bounded by its value at $h_\pi=b_0$. Apply Proposition 1. The Poisson tail is at most $b_0^{M+1}/(M+1)!$ by the factorial moment bound.

**$\langle1\rangle 2$.** Fourier transformation on $\mathbb{Z}$ gives the free diagonal $k(t)=(2\pi)^{-1}\int_{-\pi}^{\pi} e^{2iJt\cos q}dq=J_0(2Jt)$. The constant part $1+b_0$ contributes $(1+b_0)k(t)$ inside the brackets.

**$\langle1\rangle 3$.** Insert two coincident-site indicators at ordered physical times. The identity $\|\ell_\pi\|^2=2\int_{s_2<s_1}{\bf1}_{\{\pi(s_1)=\pi(s_2)\}}ds_2ds_1$ makes the remaining term $-W^2\int_0^t(t-v)k(v)k(t-v)\,dv$ inside the brackets.

**$\langle2\rangle 3a$.** Sum over the common site of the two insertions. The middle free kernel is $k(v)$ and composition of the two outer kernels gives $k(t-v)$.

**$\langle2\rangle 3b$.** Symmetry makes the integral $t(k*k)(t)/2$. The Laplace transform of $k$ is $(s^2+4J^2)^{-1/2}$ for $s>0$ by the defining angular integral. Its square is the transform of $\sin(2Jt)/(2J)$. Substitution gives (3). **QED.**

The exponential factor in (3) alone gives no uniform relative control when $Wt$ grows. In (1), a walk occupying $n$ distinct sites for equal times has damping $e^{-W^2t^2/(2n)}$. The bound (2) tends to zero as $M\to\infty$ at fixed $t,W$; its finite-order value can exceed one.

## 4. A Gaussian rank estimate for transport

For integers $b,r\ge1$ define
$$
 B_{b,r}(a,\varepsilon)=
 \frac{(\sqrt{2\pi}\,bD\varepsilon)^r}{\sqrt{r+1}}e^{bDa}.
 \tag{4}
$$

**Lemma 3 (discarding walks with many visited sites).** Suppose every walk in a product starts at $x$. Restrict (1) to any family whose union visits at least $r+1$ vertices. The sum of its absolute values integrated over time is at most $B_{b,r}$. Endpoint restrictions may be imposed or summed.

**Proof.**

**$\langle1\rangle 1$.** Choose $r$ traversed edges forming a connected tree on $r+1$ vertices; this is possible since every walk starts at $x$. Select one jump variable for each edge by a rule depending only on the discrete walks.

**$\langle2\rangle 1a$.** The derivative of $\sigma\ell_\pi$ in jump time $s_j$ is $\sigma(e_{v_{j-1}}-e_{v_j})$. Thus the signed occupation vector is $Ms+v$ in the selected variables, where the $r$ columns of $M$ form an oriented tree incidence matrix up to signs.

**$\langle2\rangle 1b$.** Every $r$-row minor obtained by deleting one of the $r+1$ tree rows has determinant $\pm1$, by orienting toward the deleted root and ordering remaining vertices by depth. Minors involving a zero row vanish. Cauchy–Binet gives $\det(M^{T}M)=r+1$.

**$\langle1\rangle 2$.** Fix the other jump times and enlarge the selected integration domain to $\mathbb{R}^r$. Orthogonal projection onto the column space of $M$ and the elementary Gaussian integral bound the result by $(2\pi)^{r/2}/(W^r\sqrt{r+1})$, uniformly in $v$.

**$\langle1\rangle 3$.** If the $i$-th walk supplies $r_i$ variables, the remaining ordered simplex has volume at most $t^{m_i-r_i}/(m_i-r_i)!$. Put $m=\sum m_i$ and $(m)_r=m!/(m-r)!$.

**$\langle2\rangle 3a$.** $\prod_i(m_i)_{r_i}\le(m)_r$ since selecting ordered distinct slots within prescribed walks gives a subset of all ordered selections. Multiplying the remaining volume by the hopping and path-count bounds gives at most $(DJ)^m t^{m-r}(m)_r/\prod_i m_i!$ times the Gaussian constant.

**$\langle2\rangle 3b$.** For total length $m$, $\sum_{\sum m_i=m}1/\prod_i m_i!=b^m/m!$. Summing $m\ge r$ gives $(bDJ)^r e^{bDJt}$. This proves (4), including $t=0$ by continuity. **QED.**

The lemma estimates a signed quantum expansion after disorder averaging. Its exponential in time records where absolute summation has lost cancellations.

## 5. Resonant pairs determine the excursion law

Write
$$
 p_a(z)=\frac{\sin^2(a\sqrt{1+z^2})}{1+z^2},\qquad
 C_k(a)=\frac1{\sqrt\pi}\int_{\mathbb{R}}p_a(z)^k\,dz,\quad k=1,2,\ldots .
 \tag{5}
$$
The dimensionless half-gap $z=W(g_y-g_x)/(2J)$ across an edge has density $\varepsilon e^{-\varepsilon^2 z^2}/\sqrt\pi$.

**Theorem 4 (excursion moments).** For every $a,\varepsilon,k$,
$$
 \left|\mathbb{E} L_x(t)^k
 -\frac{d_x\varepsilon}{\sqrt\pi}\int p_a(z)^k e^{-\varepsilon^2z^2}\,dz\right|
 \le B_{2k,2}(a,\varepsilon).
 \tag{6}
$$
Replacing the integral with its prefactor by $d_x\varepsilon C_k(a)$ costs at most $4d_x\varepsilon^2/\sqrt\pi$, uniformly in $a,k$. For a specific neighbor $y$ the same estimates hold for $\mathbb{E} P_{yx}^k$ with $d_x$ replaced by $1$ in the leading term and its flattening error. The sum of mean probabilities beyond the nearest neighbors is at most $B_{2,2}$.

**Proof.**

**$\langle1\rangle 1$.** By unitarity $L_x=\sum_{y\ne x}P_{yx}$. Expand its $k$th power and apply Proposition 1 to $2k$ paths, pairing conjugates with equal endpoints. The expansion is absolutely summable.

**$\langle1\rangle 2$.** At least two sites are visited. With exactly two sites every path traverses the same edge $xy$, and every endpoint different from $x$ equals $y$. Summing all hopping orders on that edge recovers exactly the $k$th power of the transition probability on the isolated two-site restriction. The remaining paths visit at least three vertices, so Lemma 3 bounds their sum. The same argument applies to a prescribed neighbor. For endpoints farther away every pair of paths visits at least three vertices.

**$\langle2\rangle 2a$.** Subtract the mean diagonal energy from the two-site matrix. The resulting traceless matrix squares to $J^2(1+z^2)I$. Exponentiation gives $p_a(z)$. Averaging its $k$th power gives the integral in (6). Neighboring gaps sharing $g_x$ are correlated. This calculation needs only the one-edge marginal, since all mixed-edge terms are in the remainder.

**$\langle1\rangle 3$.** Use $0\le p_a^k\le(1+z^2)^{-1}$ and $1-e^{-\varepsilon^2z^2}\le\min(1,\varepsilon^2z^2)$. Integrating separately over $|z|\le1/\varepsilon$ and its complement bounds the flattening integral by $4\varepsilon$ before the prefactor. **QED.**

**Corollary 5 (a distribution, an observable, and a time window).**

1. For fixed $a>0$, on $(0,1]$ the measures $\varepsilon^{-1}\mathbb{P}(L_x\in dq)$ converge vaguely to $d_x/\sqrt\pi$ times the image of Lebesgue measure $dz$ under $p_a$, restricted to positive values. In particular for $0<h<1$,
$$
 \lim_{\varepsilon\downarrow0}\varepsilon^{-1}\mathbb{P}(L_x>h)
 =\frac{d_x}{\sqrt\pi}\,|\{z:p_a(z)>h\}|.
 \tag{7}
$$
This describes rare excursions of fixed size. Typical excursions shrinking with $\varepsilon$ require another scale.

2. In the joint limit $a\to\infty,\ \varepsilon e^{2kDa}\to0$,
$$
 \varepsilon^{-1}\mathbb{E} L_x^k\longrightarrow
 d_x\,\frac{\binom{2k}{k}}{4^k}\frac{\Gamma(k-1/2)}{\Gamma(k)}.
 \tag{8}
$$
On the infinite chain the mean loss is asymptotic to $\sqrt\pi\,J/W$, or $\sqrt\pi\,J/(2W)$ per neighbor. An infinite-time plateau at a fixed disorder width is a different limit.

3. For the site projectors $Q_x,Q_y$, put $B=U^\dagger Q_yU$. The unnormalized projector OTOC $\operatorname{Tr}(Q_x BQ_x B)=P_{yx}^2$, and $\operatorname{Tr}([Q_x,B]^\dagger[Q_x,B])=2P_{yx}(1-P_{yx})$. Thus (6) computes both on an adjacent pair. At infinite temperature on $N$ sites divide by $N$.

**Proof.**

**$\langle1\rangle 1$.** Define finite measures $d\mu_\varepsilon(q)=\varepsilon^{-1}q\,d\mathbb{P}(L_x\in dq)$ on $[0,1]$. Theorem 4 gives all their moments, including the total mass. The proposed limit weighted by $q$ has those moments and finite mass by (5). Polynomial approximation on $[0,1]$ implies weak convergence, hence vague convergence after division by $q$ on compact sets away from zero. The nonconstant real analytic function $p_a$ has level sets of Lebesgue measure zero for $h>0$, and $p_a(z)\to0$ at infinity. The boundary criterion gives (7).

**$\langle1\rangle 2$.** In (5) expand $\sin^{2k} v$ into its finite cosine series with constant coefficient $\binom{2k}{k}/4^k$. For nonzero harmonics, changing variable from $z>0$ to $s=\sqrt{1+z^2}$ gives the Fourier transform of an integrable density on $[1,\infty)$, which vanishes at infinity. The remaining integral is $\int_{\mathbb{R}}(1+z^2)^{-k} dz=\sqrt\pi\,\Gamma(k-1/2)/\Gamma(k)$. Divide (6) by $\varepsilon$ and apply the assumed scale condition.

**$\langle1\rangle 3$.** Since $Q_x BQ_x=P_{yx}Q_x$, the OTOC is $P_{yx}^2$. Expanding the norm square of the commutator and using $Q_x^2=Q_x,\ B^2=B$ completes the trace calculation. **QED.**

For example $a=o(\log(1/\varepsilon))$ allows (8) simultaneously at each fixed moment order as $a\to\infty$. The separate local-cut argument in the companion treatment permits a polynomial window for local return loss. Lemma 3 also controls the full hierarchy by number of visited sites.

### 5.1. The probability law at a typical site

The loss of order one in (7) occurs with probability of order $\varepsilon$. Most realizations have a smaller loss. The following limit resolves its distribution and allows a longer time window.

**Theorem 5A (typical fluctuations over polynomial times).** Fix $K>0$. Let $0<a=a(\varepsilon)\le\varepsilon^{-K}$ and $a/\varepsilon\to\infty$ as $\varepsilon\downarrow0$. At a fixed vertex of any graph in Section 1,
$$
 \frac{L_x(t)}{\varepsilon^2}\ \Longrightarrow\
 Y_x=\sum_{y\sim x}\frac{4\sin^2(\Theta_y/2)}{(g_y-g_x)^2},
 \qquad
 \lim_{s\to\infty}\sqrt s\,\mathbb{P}(Y_x>s)=\frac{4d_x}{\pi^{3/2}}.
 \tag{8a}
$$
The $\Theta_y$ are independent uniform angles on $[0,2\pi]$, independent of the Gaussians. The gaps in the denominators retain their correlations through $g_x$. The joint law of the individual neighbor probabilities divided by $\varepsilon^2$ converges to the corresponding summands. For $d_x>0$ the limit has infinite mean, so its convergence in law cannot by itself give the coefficient in (6). The hypothesis includes every fixed nonzero hopping time and arbitrary fixed polynomial powers of $W/J$. The approximation in probability has no uniform integrability at this scale.

**Proof.**

**$\langle1\rangle 1$.** Build finite-support quasimodes to any fixed order $M>K+1$. Work in units of $W$, writing $H_\varepsilon=\mathrm{diag}(g)+\varepsilon S$ with $S=-A$ and dimensionless evolution time $\tau=a/\varepsilon$. For each $j\in\{x\}\cup\{y:y\sim x\}$ set $v_{j,0}=e_j,\ b_{j,0}=g_j$. Seek $v_j=\sum_{n=0}^M\varepsilon^n v_{j,n}$ and $b_j=\sum_{n=0}^M\varepsilon^n b_{j,n}$ with $(v_{j,n})_j=0$ for $n>0$.

**$\langle2\rangle 1a$.** For $1\le n\le M$ use the explicit recursion
$$
 b_{j,n}=(Sv_{j,n-1})_j,\qquad
 (v_{j,n})_\ell=
 \frac{(Sv_{j,n-1})_\ell-\sum_{p=1}^n b_{j,p}(v_{j,n-p})_\ell}
 {g_j-g_\ell}\quad(\ell\ne j).
$$
Define the coefficient to be zero outside the radius-$n$ ball. All denominators needed are nonzero almost surely since there are finitely many distinct variables involved. Induction shows the indicated support and cancellation of all coefficients through order $M$ in $(H_\varepsilon-b_j)v_j$. Thus $\|(H_\varepsilon-b_j)v_j\|\le C_\omega\varepsilon^{M+1}$ for $0<\varepsilon\le1$, with finite realization-dependent $C_\omega$. The coefficients are smooth functions of the finitely many Gaussian variables on the open set excluding those coincidences. This construction needs no spectral gap to energies elsewhere on the infinite graph.

**$\langle2\rangle 1b$.** Duhamel gives $\|e^{-i\tau H_\varepsilon}v_j-e^{-i\tau b_j}v_j\|\le C_\omega a\varepsilon^M$. Since $w_y=(v_{x,1})_y=S_{yx}/(g_x-g_y)$ on neighbors and vanishes elsewhere,
$e_x=v_x-\varepsilon\sum_{y\sim x}w_y v_y+O_\omega(\varepsilon^2)$ in norm. Evolve this expression and project orthogonally to $e_x$. The result is
$$
 \varepsilon\sum_{y\sim x}w_y(e^{-i\tau b_x}-e^{-i\tau b_y})e_y
 + O_\omega(\varepsilon^2+a\varepsilon^M)
$$
in norm. After division by $\varepsilon$ the error vanishes almost surely under the time hypothesis. The sum of the leading amplitudes divided by $\varepsilon$ has bounded norm for each fixed realization.

**$\langle1\rangle 2$.** The Gaussian variables and the angles $\tau(b_y-b_x)$ modulo $2\pi$ converge jointly in law to the same variables and independent uniform angles.

**$\langle2\rangle 2a$.** For each nonzero integer vector $m=(m_y)$, write $\phi_\varepsilon=\sum_y m_y(b_y-b_x)$. On compact subsets away from the finite coincidences this converges in $C^2$ to the linear function $\sum_y m_y(g_y-g_x)$. Pick $y$ with $m_y\ne0$. The derivative in $g_y$ is bounded away from zero there for small $\varepsilon$. For any smooth test of the finitely many fields supported in such a compact set, integration by parts in $g_y$ bounds its Gaussian-weighted integral against $e^{i\tau\phi_\varepsilon}$ by $C/\tau\to0$. Removing the cutoff and approximating bounded continuous tests in Gaussian $L^1$ is valid since the coincidence sets have measure zero. Trigonometric polynomial approximation on the angle torus proves the joint convergence.

**$\langle2\rangle 2b$.** Apply this convergence to the continuous amplitude formula away from the zero-gap sets, which have probability zero. The squared norm is the sum of the squared neighbor amplitudes. The vanishing error from step 1b gives (8a) and the joint neighbor statement.

**$\langle1\rangle 3$.** For one summand, its gap is $N(0,2)$ with density at zero $1/(2\sqrt\pi)$. Conditional on its angle, exceeding $s$ requires a gap of absolute value below $2|\sin(\Theta/2)|/\sqrt{s}$. Density continuity and $\mathbb{E}|\sin(\Theta/2)|=2/\pi$ give tail coefficient $4/\pi^{3/2}$.

**$\langle2\rangle 3a$.** For two different neighbors, the joint gap vector has nonsingular covariance with diagonals two and off-diagonal one. Its bounded density implies that two summands both exceeding $\delta s$ has probability $O_\delta(s^{-1})$. For $d_x\ge2$ and $0<\delta<1$, if the sum exceeds $s$ but its maximum is at most $(1-\delta)s$, then at least two summands exceed $\delta s/d_x$ (one may replace the strict bounds by non-strict bounds). A union bound and the single-term tail sandwich the coefficient between $4d_x/\pi^{3/2}$ and $4d_x/(\pi^{3/2}\sqrt{1-\delta})$. Let $\delta\downarrow0$. For $d_x=0,1$ the result follows directly. **QED.**

### 5.2. Taking the infinite-time average first in a fixed sample volume

**Proposition 5B (finite-volume time-averaged coefficient).** Fix a finite graph and average the actual unitary dynamics over arbitrarily long times before sending $\varepsilon$ to zero. Then for all $k\ge1$,
$$
 \lim_{\varepsilon\downarrow0}\varepsilon^{-1}\,
 \mathbb{E}\!\left[\lim_{T\to\infty}\frac1T\int_0^T L_x(t)^k\,dt\right]
 =d_x\,\frac{\binom{2k}{k}}{4^k}\frac{\Gamma(k-1/2)}{\Gamma(k)}.
 \tag{8b}
$$
This distinguishes a true finite-volume Cesàro plateau from the growing-time statement (8). The order of the volume limit matters.

**Proof.**

**$\langle1\rangle 1$.** The inner mean exists since in finite dimension $L_x^k$ is a finite sum of exponentials. Work with $H_\varepsilon=\mathrm{diag}(g)-\varepsilon A$ in units of $W$. Write $d=\min_{y\ne x}|g_y-g_x|$. A graph with one vertex is immediate. Fix $R>4D$.

**$\langle2\rangle 1a$.** On $d>R\varepsilon$, the circle centered at $g_x$ of radius $d/2$ separates a rank-one spectral projection $P$ of $H_\varepsilon$ with $\|P-Q_x\|\le4D\varepsilon/d$. Indeed, on the circle the unperturbed resolvent norm is at most $2/d$ and the perturbed one at most $4/d$. Integrating the resolvent identity gives the bound and continuity along the perturbation preserves rank. Since $P$ commutes with the dynamics, $\|(1-Q_x)U(t)e_x\|\le2\|P-Q_x\|$. Thus $L_x^k\le L_x\le64D^2\varepsilon^2/d^2$ for every time.

**$\langle2\rangle 1b$.** The law of $d$ on the positive half-line is dominated by the sum of the laws of $|g_y-g_x|$, whose densities are bounded by $1/\sqrt\pi$. Consequently the contribution of $d>R\varepsilon$, divided by $\varepsilon$, is $O_N(D^2/R)$ uniformly in time. Two distinct gaps within $R\varepsilon$ have probability $O_N(R^2\varepsilon^2)$ by bounded two-gap densities. Thus at fixed $R$ only the sum of single near-gap events contributes in the limit.

**$\langle1\rangle 2$.** On $|g_y-g_x|\le R\varepsilon$ change variable $g_y=g_x+\varepsilon z$, $|z|\le R$. For fixed other fields, exclude the null set where some other energy equals $g_x$. The limiting diagonal matrix has an isolated doublet on $\{x,y\}$.

**$\langle2\rangle 2a$.** Write $P_0=Q_x+Q_y$. At fixed $z$ the perturbation of that limiting matrix is $\varepsilon(zQ_y-A)$. Its isolated rank-two spectral projection tends to $P_0$ by the same circle argument. On the doublet the first-order matrix is $M=P_0(zQ_y-A)P_0$. To see that the two eigenvectors converge up to phases to its eigenvectors when its eigenvalues differ, take normalized eigenvectors along any subsequence. Their components outside $P_0$ are $O(\varepsilon)$, their eigenvalue shifts divided by $\varepsilon$ are bounded by Weyl's inequality, and projection of the eigenvalue equation gives $M v=\lambda v$ for any limiting pair. The two orthogonal limits exhaust the simple eigenspaces. For adjacent $x,y$ this matrix has gap $\sqrt{z^2+4}$. For nonadjacent $x,y$ it is diagonal with distinct entries whenever $z\ne0$, enough almost everywhere.

**$\langle2\rangle 2b$.** Let $p_\pm$ be the exact squared overlaps of $e_x$ with the two eigenvectors and $\lambda_\pm$ their exact eigenvalues. All other squared overlaps sum to $o(1)$. Uniformly for all times, $L_x(t)$ differs by $o(1)$ from $4p_+p_-\sin^2((\lambda_+-\lambda_-)Wt/2)$, by the spectral expansion of $U_{xx}$. Raising to fixed power $k$ preserves this error. The time mean of $\sin^{2k}$ at any nonzero frequency is $\binom{2k}{k}/4^k$. For adjacent $x,y$, $4p_+p_-\to4/(z^2+4)$ by the two-site diagonalization. For nonadjacent $x,y$ the product tends to zero for almost every $z$.

**$\langle1\rangle 3$.** After division by $\varepsilon$, the change of variable gives the product of Gaussian densities $\phi(g_x)\phi(g_x+\varepsilon z)$ for this pair; the remaining independent densities integrate to one. Dominated convergence on bounded $z$ applies since $\phi$ is bounded and $\phi(g_x)$ integrable. The $g_x$ integral tends to $\int\phi^2=1/(2\sqrt\pi)$. Sum the $d_x$ contributing neighbors, let $R\to\infty$ using step 1b, and substitute $z=2s$. The integral of $(1+s^2)^{-k}$ gives (8b) by the beta integral in Corollary 5. The constants controlling distant and double gaps depend on $N$, preventing a thermodynamic conclusion from this proof. **QED.**


## 6. Probability of reaching a site at any fixed distance on the line

Let $r=|y-x|\ge1$, let $I$ be the $r+1$ sites between $x$ and $y$, and index them as $0,\ldots,r$ starting at $x$. For $h\in\mathbb{R}^r$ define
$$
 K_I(h)=\mathrm{diag}(0,h_1,\ldots,h_r)-A_I,\quad
 F_{r,k}(a,h)=|\langle r|e^{-iaK_I(h)}|0\rangle|^{2k}.
$$
With $\Sigma_r=I_r+{\bf1}{\bf1}^{T}$, put
$$
 c_r=(2\pi)^{-r/2}/\sqrt{r+1},\qquad
 A_{r,k}(a)=c_r\int_{\mathbb{R}^r} F_{r,k}(a,h)\,dh.
$$

**Theorem 6 (minimal interval).** The following bounds hold on $\mathbb{Z}$ for each integer $k\ge1$:
$$
 \left|\mathbb{E} P_{yx}^k-
 c_r\varepsilon^r\int F_{r,k}(a,h)
     e^{-\varepsilon^2 h^T\Sigma_r^{-1}h/2}\,dh\right|
 \le B_{2k,r+1}(a,\varepsilon).
 \tag{9}
$$
At each fixed $a>0$, $0<A_{r,k}(a)<\infty$ and
$$
 \mathbb{E} P_{yx}^k=\varepsilon^r A_{r,k}(a)+o(\varepsilon^r).
 \tag{10}
$$
The remainder in (9) is explicit. Equation (10) does not give the same order of error after flattening the density in dimension $r$. On every bounded-degree graph, $\sum_{\operatorname{dist}(x,y)\ge r}\mathbb{E} P_{yx}\le B_{2,r}$.

**Proof.**

**$\langle1\rangle 1$.** Each walk from $x$ to $y$ visits all of $I$. If the union visits precisely $r+1$ sites it lies in $I$, so this part of (1) is the exact averaged isolated interval moment. All other terms visit at least $r+2$ sites. Lemma 3 proves (9), since subtracting the first diagonal energy yields $h_j=(g_j-g_0)/\varepsilon$ with covariance $\varepsilon^{-2}\Sigma_r$ and $\det\Sigma_r=r+1$. The last assertion follows directly from distance and Lemma 3.

**$\langle1\rangle 2$.** On the isolated graph $I$, every path contributing to the endpoint probability also visits at least $r+1$ sites. Lemma 3 therefore bounds the entire positive isolated expectation by $B_{2k,r}$. Divide by $\varepsilon^r$ and send $\varepsilon$ down to zero. Monotone convergence bounds the flat integral by a finite constant. Equation (9), divided by $\varepsilon^r$, gives (10).

**$\langle1\rangle 3$.** Prove strict positivity for each $a>0$. It suffices to find one $h$ with nonzero amplitude, as finite matrix exponentials are continuous.

**$\langle2\rangle 3a$.** Take $h_j=Lj$ and let $L$ tend to infinity. The eigenvalues $\lambda_j$ of $K_I$ satisfy $\lambda_j=Lj+O(L^{-1})$. Indeed, dividing by $L$ perturbs the diagonal matrix with simple eigenvalues $j$ by $-A_I/L$. The roots are analytic near zero perturbation by the implicit function theorem for the characteristic polynomial, and their linear coefficients are the zero diagonal entries of $-A_I$ (differentiate the simple-eigenvalue equation).

**$\langle2\rangle 3b$.** By polynomial interpolation of the exponential on the distinct eigenvalues, its endpoint entry is $(-1)^r\sum_{j=0}^r e^{-ia\lambda_j}/\prod_{\ell\ne j}(\lambda_j-\lambda_\ell)$. Indeed lower powers have zero endpoint entry and $(K_I^r)_{r0}=(-1)^r$ because the shortest path is unique. Multiplying by $L^r$, the expression equals $(-1)^r(e^{-iaL}-1)^r/r!+O_{a,r}(L^{-1})$ by the binomial identity. Choose $L=(2m+1)\pi/a$. The leading magnitude is $2^r/r!$, giving the required nonzero amplitude. **QED.**

The power $r$ persists for every moment $k$. A single realization with appreciable transfer contributes to every positive moment. An expansion treating each path's disorder as independent would miss this behavior.

## 7. A convergent strong-disorder density-of-states expansion

Let $\nu_x$ denote the averaged spectral measure of $(H-cI)/W$ at $x$ and let $\widehat\nu_x(u)=\int e^{-iuE}d\nu_x(E)$. On $\mathbb{Z}^d$, translation invariance and growing boxes identify this with the density-of-states measure: the normalized expected trace of any fixed-time propagator tends to the one-site mean because bounded-length walks starting away from the boundary coincide and the higher walk lengths have a uniform factorial tail. Uniqueness of characteristic functions identifies the limiting measure. The physical density at energy $E$ is $W^{-1}\rho_x((E-c)/W)$, where $\rho_x$ is the scaled density below.

Write $g_q(E)=(2\pi q)^{-1/2}\exp(-E^2/(2q))$. The parameter $q$ is a variance.

**Proposition 7 (absolute error throughout a strip).** Pick $\eta\ge0,\ \beta>0$ with
$$
 Q=\frac{D\varepsilon}{\beta}\exp((\eta+\beta)^2/2)<1,\qquad
 C=\sqrt{2/\pi}\exp((\eta+\beta)^2/2).
$$
Fourier inversion of the closed-walk series gives the continuous density of $\nu_x$, with analytic extension to $|\operatorname{Im} E|<\eta$ when $\eta>0$. In the closed strip, deleting terms of length $m\ge M$ costs at most
$$
 C\sum_{m\ge M}\sqrt{m+1}\,Q^m.
 \tag{11}
$$
For a bipartite graph, in particular $\mathbb{Z}^d$, only even lengths contribute, and
$$
 \rho_x(E)=g_1(E)+d_x\varepsilon^2
   \int_0^1(1-v)g_{(1-v)^2+v^2}''(E)\,dv+\mathcal{R}_4(E),
 \tag{12}
$$
where (11) applies with $M=4$. Thus $\|\mathcal{R}_4\|_\infty=O_D(\varepsilon^4)$ as $\varepsilon\to0$, uniformly over the entire real scaled-energy line. For an explicit real-axis test one can take $\beta=1,\eta=0$ and $D\sqrt e\,\varepsilon<1$.

**Proof.**

**$\langle1\rangle 1$.** For a walk of length $m$ the residence fractions on relative time $[0,1]$ sum to one on at most $m+1$ sites. Cauchy–Schwarz bounds the sum of their squares below by $1/(m+1)$. The absolute length-$m$ contribution to $\widehat\nu_x(u)$ is therefore at most
$$
 (D\varepsilon |u|)^m e^{-u^2/(2(m+1))}/m!.
$$

**$\langle1\rangle 2$.** Fourier inversion at complex $E$ costs $e^{\eta|u|}/(2\pi)$. Since $|u|^m/m!\le e^{\beta|u|}\beta^{-m}$, completing the square yields
$$
 \frac1{2\pi}\int_{\mathbb{R}}e^{(\eta+\beta)|u|-u^2/(2(m+1))}\,du
 \le \sqrt{2(m+1)/\pi}\, e^{(m+1)(\eta+\beta)^2/2}.
$$
Summing establishes absolute inversion and the error (11). Integrable Fourier transform gives the continuous density, and each summand is entire by Gaussian integrability. Local uniform convergence proves analyticity.

**$\langle1\rangle 3$.** For length two a closed walk is $x,y,x$ with $y$ a neighbor. If $v$ is the fraction spent at $y$, the other two pieces sum to $1-v$ and simplex measure becomes $(1-v)\,dv$. The scaled Fourier coefficient is $-d_x\varepsilon^2 u^2\int_0^1(1-v)e^{-u^2[(1-v)^2+v^2]/2}dv$. Fourier inversion gives (12). Bipartiteness excludes odd closed walks. **QED.**

As a check, the correction integrates to zero. Its second-energy moment is $d_x\varepsilon^2$ since $\int E^2g_q''(E)dE=2$. This matches $\mathbb{E}[((H-cI)/W)^2]_{xx}=1+d_x\varepsilon^2$. The error is absolute. It need not be small relative to the far Gaussian tails.

## 8. What the normalized spectral form factor measures

On an $N$-site graph write $Z_N(t)=N^{-1}\operatorname{Tr}U(t)$ and $K_N(t)=\mathbb{E}|Z_N(t)|^2$. The two-copy expansion (1) is an exact finite-volume formula with shared fields and closed endpoints. Figure 2 of the original paper uses this normalization at zero inverse temperature.

**Proposition 8 (connected part and the two orders of limits).**
$$
 0\le K_N(t)-|\mathbb{E} Z_N(t)|^2
 \le \min(1,W^2t^2/N).
 \tag{13}
$$
For finite $N$ and $W>0$, $\lim_{T\to\infty}T^{-1}\int_0^T K_N(t)\,dt=1/N$. When $J=0$, $K_N(t)=N^{-1}+(1-N^{-1})e^{-W^2t^2}$ exactly.

**Proof.**

**$\langle1\rangle 1$.** The difference in (13) is a variance. Differentiating the exponential by Duhamel and using cyclicity gives $\partial_{g_j}Z_N=-iWt\,U_{jj}(t)/N$. The Gaussian Poincaré inequality now bounds the variance by $W^2t^2/N$, since $|U_{jj}|\le1$. Also $|Z_N|\le1$.

**$\langle2\rangle 1a$.** For a complex function of independent standard Gaussians expand in the normalized multivariate Hermite basis. The variance is the sum of squared coefficients of positive degree. The mean squared gradient is that sum with each summand multiplied by its degree, by Hermite differentiation. Polynomial closure gives the inequality for the bounded smooth trace with square-integrable gradient here.

**$\langle1\rangle 2$.** The finite spectrum is simple almost surely. The discriminant of the characteristic polynomial is a polynomial in the diagonals. It is nonzero for one choice with diagonal gaps bigger than $2DJ$, since the disjoint Weyl intervals each contain one eigenvalue. Its zero set has Lebesgue measure zero under the Gaussian law.

**$\langle1\rangle 3$.** In $N^{-2}\sum_{j,k}e^{it(E_k-E_j)}$, the Cesàro average of each off-diagonal term vanishes for a simple spectrum. The diagonal terms sum to $1/N$. Bounded convergence passes through expectation. For $J=0$ each distinct pair of independent diagonal energies has averaged phase $e^{-W^2t^2}$, giving the last formula. **QED.**

At fixed $t,W$ the large-ring normalized form factor tends to $|X(t)|^2$ by (13) and Section 3. Resolving microscopic eigenvalue spacings requires an energy window and a volume-dependent spectral or time scale. Similarity of raw 30-site and infinite-volume form factors at fixed times does not test microscopic level repulsion.

## 9. Comparison with prior results

**The original bridge calculation.** Kurečić and Osborne give the exact representation, the second stochastic trace approximation (their Eq. 37), and a two-copy form-factor approximation. Formula (3) recovers their trace expression. The additional information here is the volume-independent error for each truncation, the signed occupation formula for arbitrary replicas, and the explicit resummation of local return, transfer, and projector-OTOC moments with a controlled remainder. The latter resolves strong disorder at fixed hopping time, where truncating a series in $W$ gives no useful small parameter. [Kurečić and Osborne, 2018, including supplement](https://arxiv.org/pdf/1809.04341)

**Resonant-pair and cluster methods.** Exact two-site diagonalization has been used to explain features of Anderson-localized eigenstates and their inverse participation ratios. Large-disorder real-space renormalization groups for the one-dimensional Anderson model also identify and diagonalize clusters of strongly coupled sites. Virial expansions of almost-diagonal random matrices organize form-factor coefficients by the number of participating levels, including explicit two- and three-level terms. Those ensembles have random off-diagonal entries and the observable in the cited virial calculation is spectral. The specific statements furnished here are the error (6) for the deterministic-hopping lattice, the rare-excursion limits (7)–(8), the typical-loss law (8a) over polynomial times, and the controlled minimal-interval reduction (9). The two-level mechanism and the organization by cluster size predate this note. A literature comparison does not certify publication priority of the precise estimates. [Johri and Bhatt, 2012](https://arxiv.org/abs/1205.5096) · [Large-disorder renormalization group, 2014](https://doi.org/10.1103/PhysRevB.90.060205) · [Yevtushenko and Kravtsov, 2003](https://doi.org/10.1088/0305-4470/36/30/305)

**All-time localization.** Carmona, Klein, and Martinelli prove one-dimensional spectral localization for any nondegenerate independent identically distributed potential with a finite positive moment, including a Gaussian at every $W>0$. Aizenman and Molchanov prove localization by fractional moments at large disorder in arbitrary dimension; Aizenman and Graf give associated bounds in localized regimes. Exponential estimates on energy-restricted propagators uniform over all times address a stronger time question. The estimates here yield coefficients and a distribution for specified local observables on bounded or growing time windows. Their $e^{bDa}$ factor precludes an all-time deduction. Conversely a spatial localization inequality alone does not determine $C_k(a)$ or the coefficient in (10). [Carmona, Klein and Martinelli, 1987](https://doi.org/10.1007/BF01210702) · [Aizenman and Molchanov, 1993](https://doi.org/10.1007/BF02099760) · [Aizenman and Graf, 1998](https://doi.org/10.1088/0305-4470/31/32/004)

**Density of states.** Bellissard and Hislop prove strong-disorder strip analyticity for a class of analytic single-site laws and more general multi-energy correlation results. Kaminaga, Krishna, and Nakamura allow local analyticity of the single-site law. Kaminaga's 2026 preprint develops a convergent expansion for averaged local densities on regular trees and comparisons with high-girth graphs, using occupation profiles of closed walks. Equation (12) supplies a Gaussian-specific real-time proof, a one-dimensional integral for the first correction, and the directly evaluable absolute error (11) over the whole scaled real line. These facts give no improvement in the class of site laws, no optimal strip width, and no new general DOS analyticity theorem. [Bellissard and Hislop, 2007](https://doi.org/10.1007/s00023-006-0297-1) · [Kaminaga, Krishna and Nakamura, 2012](https://arxiv.org/abs/1205.0077) · [Kaminaga, 2026 preprint](https://arxiv.org/abs/2605.00478)

**Spectral statistics.** Minami proves a local Poisson point-process limit under fractional-moment localization and density-of-states hypotheses. Proposition 8 is a fixed-time statement for the global trace plus a finite-volume Cesàro identity. It neither strengthens a Minami estimate nor derives universal spacing statistics. An isolated avoided crossing may enhance finite-time local transfer even where the microscopic bulk point process is Poisson. [Minami, 1996](https://doi.org/10.1007/BF02099544)

**Weak disorder and dimension.** For Gaussian disorder of small strength $\lambda=W/J$ on $\mathbb{Z}^d$, $d\ge2$, Black, Drogin, and Hernández derive diffusive behavior in time average beyond the kinetic scale, at resolvent imaginary parts of order $\lambda^{2+\kappa_d}$, with positive dimension-dependent $\kappa_d$ and the stated losses in their dynamical theorem. Their result includes $d=2$. In contrast the small parameter in (6) is $J/W$, and its observable is a site-resolved excursion. Bridge damping of the mean amplitude has no implication by itself for spatial diffusion of the squared amplitude. A September 2026 manuscript also claims all-energy pure-point spectral type in dimension two for a uniform single-site law at every disorder strength. That is a different law and spectral question; no assertion here relies on that claim. [Black, Drogin and Hernández, 2025, revised version](https://arxiv.org/abs/2506.06468) · [OpenAI, September 2026 manuscript](https://github.com/openai/math/tree/main/preprints/Pure-Point-Spectrum-for-the-Two-Dimensional-Anderson-Model-at-Every-Positive-Disorder-September-23-2026)

**Remaining limitations.** Formula (7) describes fixed thresholds, and (10) fixes the distance before taking strong disorder. The bounds deteriorate with replica number, time, and degree. Uniformity over arbitrarily high moments or a diverging distance at fixed time would require further estimates. Gaussian averaging provides a nonnegative integrand after the hopping phases have been factored out; different site laws or spatial correlations require fresh decay estimates for their joint characteristic function. The present results do not give a mobility edge, a transport coefficient, a localization length, or a thermodynamic infinite-time return-loss coefficient.

\newpage

## Appendix. A polynomial time window for local memory

This appendix proves a time-uniform estimate for the return loss in both models. It uses a local unitary rotation after the single-bond dynamics has been identified. For the Anderson model, the estimate applies at a specified vertex of any simple graph of bounded degree with hopping of modulus $|J|$ on every edge. For the interacting model, it applies in the bulk of the nearest-neighbour chain with interaction $Vn_jn_{j+1}$. In both cases the independent site fields are $N(0,W^2)$ and $J\ne0$.

Write $\varepsilon=|J|/W$, $\tau=|Jt|$, $T=1+\tau$, and divide the Hamiltonian by $|J|$. Orient each edge arbitrarily. Its dimensionless bare detuning is $d_e=(h_i-h_j)/|J|$. All constants below are uniform in the volume and in the fields, apart from the stated dependence through the $d_e$. They may depend on the degree bound, $|V/J|$ and the fixed integer moment order $k\ge1$.

### Theorem P. Local return and spin-memory losses

For the single particle set $Y=1-|\langle x|U|x\rangle|^2$. For the spin chain put $Y=1-2^{-L}\operatorname{tr}(Z_x U^* Z_x U)$ and take the full infinite-temperature trace. Let $I$ be the edges meeting $x$. Write $Y_e$ for the loss with just edge $e$ allowed to exchange particles locally, and with its two exterior occupations frozen in the spin-chain case. The latter still participate in the trace and their diagonal interactions are retained. The isolated-bond observable has exactly the same random detuning as in the full model.

For $0<\varepsilon T\le1$, one has
$$
\left|\mathbb{E} Y^k-\sum_{e\in I}\mathbb{E} Y_e^k\right|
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
\mathbb{E}[m_b m_c]\le C (\varepsilon T)^2[1+\log(1/(\varepsilon T))]^2 .
$$

**$\langle2\rangle1$.** The centered Gaussian vector $(\varepsilon d_b,\varepsilon d_c)$ has variances $2$ and covariance $0$ or $\pm1$ according to whether the edges meet. The joint density is bounded by $C\exp[-c(s^2+u^2)]$ with absolute positive constants. Thus the expectation is at most a constant times the square of $\int_{\mathbb{R}} e^{-cs^2}\min(1,\varepsilon T/|s|)\,ds$. Split the integral at $|s|=\varepsilon T$ and $|s|=1$ to obtain the bound.

**$\langle1\rangle5$.** Take expectations in $\langle1\rangle3$ and insert $\langle1\rangle4$. Dividing the bound by $\varepsilon$ gives a quantity tending to zero uniformly in the stated time window. All bounds hold in every finite volume with the prescribed local geometry. Passing to the infinite-volume local observable at fixed parameters preserves them, by bounded convergence and the local thermodynamic limit. For the particle this limit also follows by a hopping expansion with bounded hopping in the interaction picture of $F$. For the spin chain a nearest-neighbour locality estimate after removing the site fields applies. $\square$

### Corollary P. Coefficients and order of limits

For $u=d_e/2$ its density is $(\varepsilon/\sqrt\pi)e^{-\varepsilon^2u^2}$. Define $p(u)=\sin^2(\tau\sqrt{1+u^2})/(1+u^2)$ and set $v=V/(2|J|)$. For the particle let $f=p$; for the bulk spin chain let $f(u)=[p(u-v)+2p(u)+p(u+v)]/4$. Writing $z=|I|$, one has
$$
\mathbb{E} Y^k=\frac{z\varepsilon}{\sqrt\pi}\int_{\mathbb{R}} f(u)^k\,du
 + O_k\left(\varepsilon^2+
 (\varepsilon T)^2[1+\log(1/(\varepsilon T))]^2\right). \tag{P2}
$$

**$\langle1\rangle1$.** The transition matrix on the singly occupied dimer, up to a scalar and a choice of hopping phase, is the exponential of $u\sigma_z+\sigma_x$. Squaring this matrix's generator gives $(1+u^2)I$ and evaluating its exponential gives $p$. For the spin, half the central configurations are flippable, and a flip changes the spin product from $+1$ to $-1$. The outside occupations shift $u$ by $-v,0,v$ with probabilities $1/4,1/2,1/4$. This proves $Y_e=f(u)$.

**$\langle1\rangle2$.** Uniformly in time, $0\le f^k\le f\le C_v/(1+u^2)$. The error in replacing $e^{-\varepsilon^2u^2}$ by one inside the integral, including its prefactor, is $O_v(\varepsilon^2)$. Indeed $1-e^{-\varepsilon^2u^2}\le\min(1,\varepsilon^2u^2)$ and the two pieces at $|u|=1/\varepsilon$ have the required order. Substitution in (P1) proves (P2). $\square$

The logarithms come from averaging inverse field gaps. The proof bounds many realizations in absolute value and controls the *local observable*; it makes no assertion about an optimal exponent, spectral localization, a growing spatial separation, or the limit $t\to\infty$ at fixed $W$. In physical units the window includes $|t|\le |J|^{-1}(W/|J|)^\alpha$ for every fixed $\alpha<1/2$. The dressed-observable estimate below gives a longer window.

### The rare-event distribution

Fix $\tau>0$ and model parameters $v,k$ as above. For each fixed threshold $0<h<1$ in either model, the return or memory loss satisfies
$$
\lim_{\varepsilon\downarrow0}\frac{\mathbb{P}(Y>h)}{\varepsilon}
     =\frac{z}{\sqrt\pi}\,|\{u\in\mathbb{R}:f(u)>h\}|. \tag{P4}
$$
The same result extends to continuous probes supported away from zero, by integration against the image of $z\,du/\sqrt\pi$ under $f$. Formula (P4) concerns losses of specified positive size. It does not characterize the much smaller loss in a typical sample.

**$\langle1\rangle1$.** On $[0,2]$ define the finite measure $\eta_\varepsilon(B)=\varepsilon^{-1}\mathbb{E}[Y\,\mathbf{1}_{\{Y\in B\}}]$. By (P2) its total mass and each integer moment converge to those of the image of $(z/\sqrt\pi) f(u)\,du$ under $u\mapsto f(u)$. These measures have bounded masses. The polynomial approximation theorem on a compact interval now gives weak convergence.

**$\langle1\rangle2$.** The real-analytic function $f$ is nonconstant at $\tau>0$, tends to zero at infinity and has a discrete level set at positive $h$. The limiting measure assigns that level zero mass. Integrating $\mathbf{1}_{\{y>h\}}/y$ against $\eta_\varepsilon$ gives (P4) by approximation by continuous functions. Division by $y$ is bounded on every compact set separated from zero. $\square$


## Extending the time window by dressing the local spin

In this section energies are in hopping units. Write $d_x=h_x/|J|$, $v=V/(2|J|)$ and use $Y$, $p$, $f$ as in Theorem P. In the chain $g=f$, and $I_k$ denotes the integral of $g^k$. For the bounded-degree Anderson graph see the corollary below. Write \(H=D_0+I+T\), where \(D_0=\sum d_xn_x\), \(I=2v\sum n_xn_{x+1}\), and \(T=\sum T_b\) is the nearest-neighbor hopping. Let \(\delta_b=d_x-d_{x+1}\), \(M=1+\tau\), and \(\ell_\epsilon=1+\log(1/\epsilon)\), for \(0<\epsilon\le1/2\). Constants may depend on fixed \(v,k\).

**Theorem.** Uniformly in chain length for a marked bulk site, if \(\epsilon M\ell_\epsilon\to0\), then
\[
  \mathbb{E} Y^k=\frac{2\epsilon}{\sqrt\pi} I_k(\tau,v)+o(\epsilon).
\]
In particular this covers \(0\le\tau\le\epsilon^{-\alpha}\) for each fixed \(\alpha<1\). More explicitly, on the indicated window the additive error is at most \(C_{k,v}\epsilon\sqrt{\epsilon M\ell_\epsilon}\). This is an absolute error at times approaching zero.

**Proof.**

\(\langle1\rangle1.\) **Establish local estimates for deleting hops.**

\(\langle2\rangle1.\) Write \(R_b=c_x^\dagger c_{x+1}\), \(T_b=R_b+R_b^\dagger\), and \(S_b=(R_b-R_b^\dagger)/\delta_b\) whenever \(\delta_b\ne0\). Then \([D_0,S_b]=T_b\). If \(H'=H-T_b\), then
\[
 H S_b-S_bH'=T_b+[I+T,S_b]+S_b T_b .
\]
Only finitely many local terms occur in the commutator, so the norm of the last two terms is at most \(C_v/|\delta_b|\). Integration of the derivative of \(e^{-i(\tau-s)H}S_be^{-isH'}\), followed by Duhamel's formula, gives
\[
 \|e^{-i\tau H}-e^{-i\tau H'}\|\le C_v\min(1,M/|\delta_b|).
\]
The same proof works with any subset of the other hopping terms present.

\(\langle2\rangle2.\) To isolate an incident dimer, delete the bonds crossing the boundaries of that dimer and the outer incident bonds of its two spectator sites. There are at most four deleted bonds, none equal to the dimer bond. The spectators are conserved. Conditioning on their occupations splits the dimer and exterior Hamiltonians into commuting factors, giving exactly the singleton \(Y_i=g(\delta_i/2)\) in the normalized trace. The memory difference is at most twice the unitary norm difference, and \(x\mapsto x^k\) is Lipschitz on \([0,2]\). Thus the error in \(Y^k\) on isolating dimer \(i\) is bounded by \(C_{k,v}\sum_{b\text{ deleted}}\min(1,M/|\delta_b|)\).

\(\langle1\rangle2.\) **Construct an almost conserved spin when the two incident gaps are large.** Let \(i\) range over the two incident bonds. Work on the event \(G_D=\{\min_i|\delta_i|>D\}\), with \(D\ge1+4|v|\).

\(\langle2\rangle1.\) For \(i=(x,x+1)\), \([D_0+I,R_i]=L_iR_i\), where \(L_i=\delta_i+2v(n_{x-1}-n_{x+2})\) and a missing spectator occupation is taken as zero. Let \(s_i=1\) if 0 is the left endpoint and \(s_i=-1\) if 0 is the right endpoint. Since \([T_i,Z]=-2s_i(R_i-R_i^\dagger)\), the Hermitian operator
\[
 A_i=2s_i L_i^{-1}T_i
\]
satisfies \([D_0+I,A_i]=-[T_i,Z]\). The inverse acts only on exterior spectator occupations, commutes with \(T_i\), and has norm at most \(2/|\delta_i|\). Thus \([T_i,A_i]=0\).

\(\langle2\rangle2.\) The remaining commutators \(C_{ij}=[T_j,A_i]\) involve only \(j\ne i\) at index distance at most 2. Split each into at most four oriented commutators \(C_{ij}^{\sigma\rho}=[R_j^\rho,2s_iL_i^{-1}R_i^\sigma]\), where \(R^+=R\), \(R^-=R^\dagger\), and signs in frequencies have values \(\pm1\). By the derivation property and commutation of \(D_0\) with \(L_i\),
\[
 [D_0,C_{ij}^{\sigma\rho}]=(\sigma\delta_i+\rho\delta_j)C_{ij}^{\sigma\rho},
 \qquad \|C_{ij}^{\sigma\rho}\|\le 8/|\delta_i|.
\]
All these nonconstant Gaussian denominators are nonzero almost surely. Put
\[
 B_{ij}=-\sum_{\sigma,\rho}
  \frac{C_{ij}^{\sigma\rho}}{\sigma\delta_i+\rho\delta_j}.
\]
This operator is Hermitian: adjunction negates the commutator and negates the frequency of its oppositely oriented term. It has fixed bounded support and \([D_0,B_{ij}]=-C_{ij}\).

\(\langle2\rangle3.\) Set \(Q=Z+\sum_i A_i+\sum_{ij}B_{ij}\). All first-order terms and the \(C_{ij}\) cancel. Only \([H,Q]=\sum_{ij}[I+T,B_{ij}]\) remains. Each summand is bounded by \(C_v\|B_{ij}\|\), because only a bounded number of terms overlap the support. The exact inequality \(\|Z(\tau)-Z\|\le2\|Q-Z\|+\tau\|[H,Q]\|\) now gives on \(G_D\)
\[
 \|Z(\tau)-Z\|\le C_v\sum_i\frac1{|\delta_i|}
 + C_v M\sum_{i,j,\sigma,\rho}
    \frac1{|\delta_i|\,|\sigma\delta_i+\rho\delta_j|}.
 \tag{D1}
\]
No small-denominator truncation of \(B_{ij}\) is required in this pointwise inequality.

\(\langle1\rangle3.\) **Average (D1) on the far event.**

\(\langle2\rangle1.\) For \(i\ne j\) the two gaps have variances \(2\epsilon^{-2}\) and covariance of magnitude at most \(\epsilon^{-2}\). Thus \(\delta_j\mid\delta_i=x\) has density bounded by \(C\epsilon\), uniformly in \(x\). The same holds for \(y=\sigma\delta_i+\rho\delta_j\) conditional on \(\delta_i=x\). For every \(a>0\), integrating the cap on the line gives
\[
 \mathbb{E}[\min(1,a/|y|)^2\mid x]\le C\epsilon a .
\]
The first term of (D1) squared and integrated on \(|x|>D\) costs at most \(C\epsilon/D\). For a product term in (D1), use the displayed bound with \(a=M/|x|\). Then integrate \(x\) on \(|x|>D\ge1\); splitting at \(1/\epsilon\) gives \(\mathbb{E}[|x|^{-1};\ |x|>D]\le C\epsilon\ell_\epsilon\).

\(\langle2\rangle2.\) The trace identity \(Y=\tfrac12\langle (Z(\tau)-Z)^2\rangle\), together with \(Y\le2\), bounds \(Y^k\) by a constant times the square of the norm in (D1) capped at 1. There is a bounded number of terms, and \(\min(1,\sum u_j)^2\le N\sum\min(1,u_j)^2\) for \(N\) nonnegative summands. Step 3.1 consequently shows
\[
 \mathbb{E}[Y^k;G_D]\le C_{k,v}(\epsilon/D+\epsilon^2 M\ell_\epsilon).
\]
Each singleton has \(Y_i^k\le C_v/(1+\delta_i^2)\), so both singleton contributions on this event cost at most \(C_v\epsilon/D\).

\(\langle1\rangle4.\) **Compare with the two singletons on the near event.**

\(\langle2\rangle1.\) In \(G_D^c\), choose one incident bond \(i\) with \(|\delta_i|\le D\) by a fixed priority. Bound the error on its selection event by the error on \(|\delta_i|\le D\). For every deleted \(b\ne i\) the conditional Gaussian bound, integration on \(|\delta_b|\le1/\epsilon\) and the trivial tail bound give
\[
 \mathbb{E}[\min(1,M/|\delta_b|)\mid\delta_i=x]\le C\epsilon M\ell_\epsilon
\]
when \(1\le M\le1/\epsilon\). Also \(\mathbb{P}(|\delta_i|\le D)\le C\epsilon D\). By step 1 the error in the selected single-dimer comparison costs at most \(C\epsilon^2DM\ell_\epsilon\).

\(\langle2\rangle2.\) The unselected incident dimer \(j\) on the same event costs at most \(C\epsilon^2 D\), because its integrable envelope \(C_v/(1+\delta_j^2)\) has conditional expectation at most \(C_v\epsilon\). This includes configurations with both incident gaps small.

\(\langle1\rangle5.\) **Optimize and pass to the bulk.** Together these bounds give
\[
 \left|\mathbb{E} Y^k-\sum_{i\,\mathrm{incident}}\mathbb{E} Y_i^k\right|
 \le C_{k,v}\,[\epsilon/D+\epsilon^2(D+1)M\ell_\epsilon].
\]
Set \(D=(\epsilon M\ell_\epsilon)^{-1/2}\), which eventually exceeds \(1+4|v|\). The exact singletons differ from their flat-density leading coefficient by \(O_v(\epsilon^2)\), absorbed in the stated bound. Every estimate is uniform over finite open chains; the factorial locality lemma gives the infinite-volume statement at each \(\epsilon,\tau\). \(\square\)

The proof also works at \(v=0\). It does not control \(\tau\) of order \(\epsilon^{-1}\), where a typical second-order energy shift can accumulate a phase of order one. That scale remains outside this estimate.

**Corollary (Anderson graphs).** Let the one-particle Hamiltonian on a simple graph of uniformly bounded degree have independent \(N(0,\epsilon^{-2})\) site energies, unit nearest-neighbor hops, and root \(o\) of degree \(z\). For \(Y_{\rm A}=1-|\langle o|e^{-i\tau H}|o\rangle|^2\), the same window and uniform error hold with leading term
\[
     \frac{z\epsilon}{\sqrt\pi}\int p_\tau(u)^k\,du .
\]
The constants can depend on the degree bound and \(k\).

**Proof.**

\(\langle1\rangle1.\) Use \(Z=2|o\rangle\langle o|-1\), \(R_i=|x\rangle\langle y|\), and \(I=0\). For rank-one projections, \(\|Z(\tau)-Z\|=2\sqrt{Y_{\rm A}}\): restrict to the span of \(|o\rangle\) and \(e^{i\tau H}|o\rangle\) and diagonalize their projection difference. The mean-value bound on the memory when deleting edges also follows directly from \(||U_{oo}|^2-|U'_{oo}|^2|\le2\|U-U'\|\).

\(\langle1\rangle2.\) Sum \(A_i\) over the \(z\) root edges and \(B_{ij}\) over overlapping edges. The matrix-unit commutators and bare frequency eigenoperator identities from step 2 apply unchanged. Each term now has support on at most three vertices. The number of terms and the number of overlaps in every residual commutator are bounded using the degree bound. Distinct simple edges have the same two-gap covariance bound whether or not they share a vertex.

\(\langle1\rangle3.\) In the near event, select any root edge of gap at most \(D\) by priority and cut every other edge incident to its two endpoints. This leaves an isolated dimer with \(Y_i=p_\tau(\delta_i/2)\). There are at most \(2(\deg_{\max}-1)\) deleted edges. The other root dimers each have integrable envelopes. Apply the same far and near estimates and sum \(z\) identical single-edge densities. For an infinite bounded-degree graph the adjacency operator is bounded and the diagonal random operator is self-adjoint on its multiplication domain. Finite-ball dynamics converge on the root vector: expand in the diagonal interaction picture, where the hopping norm is bounded by the degree bound, and retain words of order less than the graph distance to the boundary. The remaining exponential-series tail tends to zero at fixed time. \(\square\)

**Remark (cutoffs and frequency denominators).** The threshold \(D\) in this theorem belongs only to the large-time estimate. The fixed-time rank-two coefficient separately takes \(\epsilon\downarrow0\) with the full Gaussian kernel on each support and its own factorial spatial cutoff. No threshold or deletion from the present proof enters those coefficients.
