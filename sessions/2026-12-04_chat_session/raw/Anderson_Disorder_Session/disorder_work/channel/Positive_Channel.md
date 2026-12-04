## A Kraus formula with a uniform bound on the discarded weight

Here $H=-JA+W\operatorname{diag}(g)$ on $\ell^2(\mathbb Z^d)$, $g_x$ are independent standard real Gaussians, and $t\ge0$. A scalar energy shift cancels out of the channel. The following formula makes positivity explicit and eliminates the continuous integrations from every Kraus matrix element. The Kraus index is a finitely supported array $\nu=(\nu_x)$ of nonnegative integers. Write $|\nu|=\sum_x\nu_x$ and $\nu!=\prod_x\nu_x!$.

**Theorem K.** For a walk $\omega=(v_0=a,\ldots,v_n=b)$ let $S$ be its visited sites and $m_x=\#\{j:v_j=x\}$, including both endpoints. Set $B=W^2t^2/2$. Define $Q_\omega(\nu)=0$ unless $\operatorname{supp}\nu\subseteq S$. Otherwise set
$$
Q_\omega(\nu)=
\sum_{j\in\mathbb N_0^S}
  \frac{(-B)^{|j|}}{(n+|\nu|+2|j|)!}
  \prod_{x\in S}\frac{(m_x+\nu_x+2j_x-1)!}{(m_x-1)!\,j_x!}.
\tag{K1}
$$
With the convention $0^0=1$, the complete channel is
$$
\begin{aligned}
(K_\nu)_{ba}
 &=\frac{(-iWt)^{|\nu|}}{\sqrt{\nu!}}\sum_{n=0}^\infty(iJt)^n
          \sum_{\omega:a\to b,\ |\omega|=n}Q_\omega(\nu),\\
\Phi_t(\rho)&=\sum_\nu K_\nu\rho K_\nu^* .
\end{aligned}
\tag{K2}
$$
In (K2) the inner series is absolutely convergent at every finite $t,J,W$ for each $\nu,a,b$. All dimensions enter (K1)–(K2) only through the allowed lattice walks. If $\Phi_{<m}$ retains $|\nu|<m$, put $\lambda=W^2t^2$. For any positive integer $m>\lambda>0$ the omitted channel is completely positive and
$$
 \|\Phi_t-\Phi_{<m}\|_\diamond
 \le e^{m-\lambda}(\lambda/m)^m .
 \tag{K3}
$$
At $\lambda=0$ only the index $\nu=0$ contributes. Here the diamond norm is the supremum of trace-norm amplification including an arbitrary finite ancillary system. The estimate counts Gaussian polynomial degree. The number of spatial indices at a specified positive degree is infinite on the infinite lattice.

**Proof.**

$\langle1\rangle1.$ **Obtain the Kraus operators.** In product Gaussian $L^2$, the functions $h_\nu(g)=\prod_x\mathrm{He}_{\nu_x}(g_x)/\sqrt{\nu_x!}$ form an orthonormal basis. Here the probabilists' Hermite polynomials have generating function $\exp(sg-s^2/2)=\sum_{j\ge0}\mathrm{He}_j(g)s^j/j!$. Orthogonality follows by taking the Gaussian expectation of two generating functions. Completeness in finitely many variables follows by the uniqueness of the Fourier transform: a Gaussian $L^2$ function orthogonal to polynomials has an entire Gaussian-weighted Laplace transform with all Taylor coefficients zero. Finite-coordinate functions are dense in the countable product, by conditional expectations on increasing finite sets.

$\langle2\rangle1.$ For every vector $\psi$, expand $g\mapsto U_g(t)\psi$ in this basis. Its coefficients $K_\nu\psi=\mathbb E[h_\nu(g)U_g(t)\psi]$ are bounded linear operators. Parseval and unitarity give $\sum_\nu K_\nu^* K_\nu=1$ strongly. Applying Parseval to matrix elements gives the asserted channel on rank-one inputs. Positivity, trace preservation and density give the equality on trace class, with trace-norm convergence of the series. In particular all coherences are retained. The same index must appear on the two sides of each term.

$\langle1\rangle2.$ **Evaluate every coefficient.** Expand the hopping in the interaction picture of the static diagonal. Each length-$n$ walk has ordered relative jump times, or $n+1$ nonnegative dwell fractions of sum one. At fixed fractions the stochastic phase is $\exp[-iWt\sum_x p_xg_x]$, with $p_x$ the summed dwell fraction at site $x$. Hermite orthogonality or its generating function gives the exact coefficient
$$
 \frac{(-iWt)^{|\nu|}}{\sqrt{\nu!}}\prod_xp_x^{\nu_x}
                      \exp[-B\sum_xp_x^2].
$$
Grouping simplex variables belonging to each site gives the measure $\prod_{x\in S}p_x^{m_x-1}/(m_x-1)!$ on the simplex $\sum_{x\in S}p_x=1$, with one coordinate eliminated. This measure has total mass $1/n!$. The reduction follows by scaling the internal simplex for each group at fixed group sum; the case of one group means evaluation at $p=1$.

$\langle2\rangle1.$ Expand $\prod_x\exp(-Bp_x^2)$ and integrate each monomial. The simplex integral of $\prod_xp_x^{c_x-1}$ is $\prod_x(c_x-1)!/(\sum_xc_x-1)!$ for positive integers $c_x$, by iterated beta integration. This gives (K1). The absolute exponential series under the integral is bounded by $e^B$, since $\sum p_x^2\le1$. Including the hopping series, the absolute sum before its fixed $\nu$ prefactor is at most $\exp(B+2d|Jt|)$. The same bounds justify the infinite-volume walk construction directly. At $W=0$ it reduces to the deterministic free propagator.

$\langle1\rangle3.$ **Bound the tail in Gaussian degree.** Consider any ordered $q$-tuple of sites $(x_1,\ldots,x_q)$, allowing repetitions. Differentiating $U_g(t)\psi$ in the corresponding real Gaussian coordinates gives a sum over permutations of $q$ ordered-time integrals, each with $q$ projectors $P_{x_j}=|x_j\rangle\langle x_j|$ inserted between unitary propagators and a prefactor $(-iW)^q$. This follows by repeated Duhamel differentiation with bounded perturbation $W P_x$ and holds also for the unbounded diagonal on its multiplication domain.

$\langle2\rangle1.$ At fixed times, permutation and disorder, the vector of all these projector products, indexed by site tuples, has squared norm $\|\psi\|^2$. Successively sum each squared norm at its last projection, using $\sum_xP_x=1$ and unitarity. The triangle inequality in the direct sum over site tuples now gives
$$
 \sum_{x_1,\ldots,x_q}\mathbb E\|
 \partial_{g_{x_1}}\cdots\partial_{g_{x_q}}U_g(t)\psi\|^2
 \le (W t)^{2q}\|\psi\|^2.
$$
The $q!$ ordered integrals have total volume $t^q$.

$\langle2\rangle2.$ Gaussian integration by parts and the Hermite generating function show that a derivative in coordinate $x$ lowers a normalized Hermite index $n$ with coefficient $\sqrt n$. Equivalently, the coefficient of index $\alpha$ in $\partial_x U_g\psi$ equals $\sqrt{\alpha_x+1}\,K_{\alpha+e_x}\psi$. The bounded coordinate derivatives above justify iterated integration by parts. Parseval and the sum over ordered tuples consequently identify the left side with $\sum_\nu (|\nu|)_q\|K_\nu\psi\|^2$, where $(m)_q=m(m-1)\cdots(m-q+1)$ for $m\ge q$, and zero otherwise. Interchanging these nonnegative sums is valid.

$\langle2\rangle3.$ Multiply by $s^q/q!$ and sum $q\ge0$. For any $s\ge0$ this gives
$$
 \sum_\nu(1+s)^{|\nu|}\|K_\nu\psi\|^2
 \le e^{\lambda s}\|\psi\|^2.
$$
The weight of degrees at least $m$ is at most $e^{\lambda s}/(1+s)^m$. Choosing $1+s=m/\lambda$ proves the scalar bound in (K3). To see it holds in diamond norm, form the omitted Stinespring operator $V_{\ge m}\psi=\sum_{|\nu|\ge m}K_\nu\psi\otimes e_\nu$. Its squared operator norm satisfies the same bound. Its channel is conjugation by $V_{\ge m}$ followed by a partial trace, so its amplification on trace class is at most $\|V_{\ge m}\|^2$ for every ancillary dimension. Equality follows by testing input vector states approaching the norm. This proves (K3). $\square$

The atomic limit supplies a normalization test. At $J=0$ and input $|a\rangle$, the squared norm carried at total degree $m$ is exactly $e^{-\lambda}\lambda^m/m!$. Retaining a finite number of degrees gives a completely positive, trace-nonincreasing map. The trace deficit bounds the probability lost to unretained degrees for every input.

## A two-resolvent formula in one-site special functions

The previous formulae are in real time. There is also an exact two-frequency representation in which *all repetitions at any one site* enter via derivatives of a single scalar function. It applies to population and coherence inputs alike.

**Theorem R.** Write $a\to x$ and $b\to y$ for the forward and conjugate walks, of lengths $n,m$. Define
$$
 \mathcal R_{xy;ab}(z,w)
   =\mathbb E\!\left[(z+iH)^{-1}_{xa}(w-iH)^{-1}_{by}\right].
$$
For $\operatorname{Re}z,\operatorname{Re}w>2d|J|$ this equals the absolutely convergent walk sum
$$
 \mathcal R_{xy;ab}(z,w)=
 \sum_{\omega:a\to x}\sum_{\eta:b\to y}(iJ)^{|\omega|}(-iJ)^{|\eta|}
       \prod_{v\in S(\omega)\cup S(\eta)}
                F_{m_v(\omega),m_v(\eta)}(z,w). \tag{R1}
$$
Real symmetric hopping is understood. For $r,s\ge1$ and $W>0$,
$$
\begin{aligned}
 F_{r,s}(z,w)
 &=\frac{(-\partial_z)^{r-1}(-\partial_w)^{s-1}}{(r-1)!(s-1)!}
           \frac{G(z)+G(w)}{z+w},\\
 G(z)&=\frac{\sqrt{\pi/2}}{W}
       \exp\!\left(\frac{z^2}{2W^2}\right)
       \operatorname{erfc}\!\left(\frac{z}{\sqrt{2}W}\right).
\end{aligned}\tag{R2}
$$
If $s=0$, use $(-\partial_z)^{r-1}G(z)/(r-1)!$; if $r=0$ use the corresponding $w$ expression. At $W=0$ take $G(z)=1/z$. For $p>4d|J|$, the ordinary one-time channel kernel $C_{xy;ab}(t)$ has transform
$$
 \int_0^\infty e^{-pt}C_{xy;ab}(t)\,dt
  =\int_{\mathbb R}
      \mathcal R_{xy;ab}(p/2+i\xi,p/2-i\xi)\frac{d\xi}{2\pi}. \tag{R3}
$$

**Proof.** $\langle1\rangle1.$ Expand each resolvent in its bounded hopping, leaving every site diagonal in the denominators. A walk contributes a factor $(z+iWg_v)^{-r}(w-iWg_v)^{-s}$ at a site visited $r,s$ times. Symmetry of the right-hand resolvent permits reversing the second walk. Bound the total absolute walk sums by the two geometric series in $2d|J|/\operatorname{Re}z$ and $2d|J|/\operatorname{Re}w$, including the two initial inverse real parts. Independence factors the Gaussian average over sites.

$\langle1\rangle2.$ The one-site average of $(z+iWg)^{-1}$ is $\int_0^\infty e^{-zt-W^2t^2/2}dt=G(z)$ by Gaussian integration; symmetry gives the same function for the second sign. For two first powers use the scalar partial-fraction identity
$$
 \frac1{(z+ih)(w-ih)}=\frac{(z+ih)^{-1}+(w-ih)^{-1}}{z+w}.
$$
Differentiation under the average supplies all powers in (R2), which proves (R1).

$\langle1\rangle3.$ Apply Fourier Plancherel, with the half-lines extended by zero, to the two scalar functions $e^{-pt/2}U_{xa}(t)$ and $e^{-pt/2}U_{yb}(t)$. Their transforms are resolvent matrix elements. Each squared $L^2$ norm is at most $1/p$, permitting interchange of expectation and the frequency integral by Cauchy–Schwarz. This gives (R3). Ordinary Laplace uniqueness determines the continuous bounded kernel. This argument integrates the summed resolvent in (R3); it does not require term-by-term absolute integration of its geometric walk majorant over $\xi$. $\square$

In particular, at a shared site the factor is $[G(z)+G(w)]/(z+w)$, generally different from $G(z)G(w)$. This displays explicitly the static-disorder correlation between the two branches.
