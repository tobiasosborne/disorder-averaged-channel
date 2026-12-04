
## 1. Statement

Let $d=2$ or $3$, $\mathcal{H}=\ell^2(\mathbb{Z}^d)$ and
$$
H=-JA+W\sum_z g_z |z\rangle\langle z|,\qquad
(Af)(x)=\sum_{|e|_1=1}f(x+e),
$$
where $J$ is real, $W\ge0$, and the $g_z$ are independent standard real Gaussians drawn once and held fixed. A constant diagonal energy drops out of the channel. The matrix-unit kernel of the averaged Schrödinger channel is
$$
K_{xy;uv}(t)=\langle x|\Phi_t(|u\rangle\langle v|)|y\rangle,
\qquad \Phi_t(\rho)=\mathbb{E}[e^{-itH}\rho e^{itH}].
$$
Theorem 1 is an integral-free formula for every one of these entries. Theorem 2 resums the clean hopping exactly and supplies a truncation error in diamond norm. Theorem 3 reduces the square and cubic answers to products of two or three explicitly specified one-dimensional Bessel factors under a common pairing and a common time integral. Theorem 4 performs the time integrals and gives a second integral-free evaluation. Theorem F expresses all disorder dependence through the one-site Stieltjes transform in a two-frequency quadrature. Theorem E replaces the quadrature by a sequence with one special-function value per cutoff. Theorem K gives a completely positive truncation, and Theorem C gives a block continued fraction for the Laplace transform. All four initial formulas apply in infinite volume at arbitrary finite real time and arbitrary disorder strength. Write $t\ge0$ below; for $t<0$ the reality of $H$ gives $K_{xy;uv}(t)=\overline{K_{xy;uv}(-t)}$.

## 2. Finite combinatorics in every Taylor coefficient

A lazy walk $p$ of length $N$ runs from $(u,v)$ to $(x,y)$ on the product lattice. At each step it either moves the first coordinate by one lattice edge, moves the second by one edge, or stays. Write $a(p),b(p)$ for its numbers of first- and second-coordinate moves. Record the positions at its $s=N-a-b$ stays as $(a_i,b_i)$ for $1\le i\le s$. Form the integer Gram matrix
$$
C_{ij}=\delta_{a_i,a_j}-\delta_{a_i,b_j}-\delta_{b_i,a_j}+\delta_{b_i,b_j}.
$$
For even $s$ put $h(C)=\sum_\pi\prod_{\{i,j\}\in\pi}C_{ij}$, summing over the perfect matchings of $\{1,\ldots,s\}$. This is the hafnian with its diagonal ignored. Set $h(\varnothing)=1$ and $h(C)=0$ for odd $s$.

**Theorem 1 (lazy-walk formula).**
$$
\boxed{K_{xy;uv}(t)=
 \sum_{N=0}^\infty \frac{t^N}{N!}
 \sum_{p:(u,v)\leadsto(x,y)}
     (iJ)^{a(p)}(-iJ)^{b(p)}(-iW)^{s(p)}h(C_p).}
\tag{1}
$$
In the inner sum $|p|=N$. Every coefficient uses only finite integer arithmetic and powers of $J,W$. Put $B=4d|Jt|$, $D=W^2t^2$. The total absolute contribution omitted at degree $N>L$ is at most
$$
\sum_{m+2n>L}\frac{B^m D^n}{m!\,n!}.
\tag{2}
$$
The same estimate holds after summing absolute values over *all* output locations for a fixed input matrix unit. In particular (1) is entire in the time variable entrywise.

**Proof.**

$\langle1\rangle1.$ First restrict the random potential to a finite set $B_0$. The deterministic hopping stays on the full lattice. Each sample Hamiltonian is bounded. Its trace-class evolution is the exponential of $-i[H,\cdot]$; expanding that exponential moves the left position with weight $iJ$, the right position with weight $-iJ$, and a stay has weight $-iW(g_{a_i}-g_{b_i})$ (put $g_z=0$ off $B_0$).

$\langle1\rangle2.$ Gaussian moments of an odd number of centered gaps vanish. For $s=2n$, the generating function of the gaps is $\exp(\frac12\sum C_{ij}z_i z_j)$, with the appropriate cropped covariance. Differentiating once in each variable labels every matching exactly once. This gives the stated hafnian. Expectations and Taylor summation at fixed $B_0$ can be exchanged because the finite maximum of the site Gaussians has finite exponential moments of every linear order.

$\langle1\rangle3.$ A walk with $m$ moves and $2n$ stays has at most $\binom{m+2n}{m}(4d)^m$ choices, allowing all endpoints. Each covariance has magnitude at most $2$. Thus the hafnian, even with its matching terms replaced by their absolute values, is bounded by $2^n(2n-1)!!$. Multiplication by $|J|^mW^{2n}|t|^{m+2n}/(m+2n)!$ gives the majorant in (2), whose full sum is $e^{B+D}$. This bound is uniform in $B_0$.

$\langle1\rangle4.$ The unbounded diagonal in the full model is self-adjoint on its multiplication domain, with finitely supported vectors a core; $-JA$ is bounded. Finite-set truncations converging on that core yield strong resolvent convergence and hence strong convergence of their propagators at each real time. Alternatively, expand only the bounded hopping in the interaction picture of the static diagonal: every fixed-length word starting at a fixed site is eventually unchanged, and the remaining word lengths have a factorial tail. Rank-one inputs therefore converge in trace norm, and their expectations converge by dominated convergence. Each fixed lazy walk eventually sees its full covariance. The majorant in step 3 proves (1), (2) and entire convergence of (1). $\square$

A direct evaluation can group many equal gaps before computing $h$. For each ordered pair $(a,b)$ of distinct sites let $m_{ab}$ be its multiplicity among the stays. In the product $\prod_{ab}(g_a-g_b)^{m_{ab}}$, choose $l_{ab}$ factors of $g_a$ for each pair. The coefficient is $\prod_{ab}\binom{m_{ab}}{l_{ab}}(-1)^{m_{ab}-l_{ab}}$. For each site $z$ count $n_z=\sum_b l_{zb}+\sum_a(m_{az}-l_{az})$. A choice contributes zero unless all $n_z$ are even; otherwise multiply its coefficient by $\prod_z(n_z-1)!!$, using $(-1)!!=1$. Summing gives $h(C_p)$ by independence and the one-variable Gaussian moments. A stay with $a=b$ has weight zero by definition of the gap.

## 3. Momentum transfers and a bound for the whole channel

Put $\mathcal{F}_s(\rho)=e^{iJs A}\rho e^{-iJs A}$. Let $Z(q)|z\rangle=e^{iq\cdot z}|z\rangle$ for $q\in\mathbb{T}^d=[-\pi,\pi)^d$, with Haar probability measure. Define two maps $M_L(q)\rho=Z(q)\rho$, $M_R(q)\rho=\rho Z(q)$, and $\eta_L=1,\eta_R=-1$.

For a matching $\pi$ of $r=2n$ ordered times, independently associate a torus integration variable $q_p$ with each pair $p$. At endpoint $j$ of this pair write $Q_j=q_p$ for its first endpoint, $Q_j=-q_p$ for its second endpoint. Given branch indicators $b_j\in\{L,R\}$, let
$$
\mathcal{D}_{\pi,b}(t)=\int_{0<s_1<\cdots<s_r<t}ds
 \int_{(\mathbb{T}^d)^n}dq\,
 \mathcal{F}_{\ell_r} M_{b_r}(Q_r)\cdots
 \mathcal{F}_{\ell_1}M_{b_1}(Q_1)\mathcal{F}_{\ell_0}.
\tag{3}
$$
Here $s_0=0,s_{r+1}=t$, $\ell_j=s_{j+1}-s_j$. The products of maps act from right to left. At $n=0$, (3) means $\mathcal{F}_t$.

**Theorem 2 (all hopping resummed).**
$$
\Phi_t=\sum_{n=0}^{\infty}(-1)^nW^{2n}
 \sum_{\pi}\sum_{b\in\{L,R\}^{2n}}
 \left(\prod_{j=1}^{2n}\eta_{b_j}\right)\mathcal{D}_{\pi,b}(t),
\qquad
 \|\Phi_t-\Phi_t^{[N]}\|_{\diamond}
 \le\sum_{n>N}\frac{(2W^2t^2)^n}{n!}.
\tag{4}
$$
$\Phi_t^{[N]}$ retains $n\le N$. The diamond norm is the supremum of the induced trace norm after adjoining a finite-dimensional ancillary identity channel.

**Proof.**

$\langle1\rangle1.$ In the finite-potential problem from Theorem 1, use the Duhamel expansion in the disorder about the clean propagation. A term with $r$ insertions carries $(-iW)^r$ and the commutator expands into the two indicated branches. The finite-site Gaussian moments justify exchanging integrals, expectation and summation, and Wick's identity pairs the insertions.

$\langle1\rangle2.$ In a pair, one sums over two locations constrained to be equal. Represent $\delta_{zz'}=\int dq\,e^{iq\cdot z}e^{-iq\cdot z'}$. The site projectors, summed with these phases, are $Z(\pm q)$ with the finite-set projection on the corresponding side. This produces (3) with cropped kicks. The same $q$ acts at the two paired times even when one acts on the ket and one on the bra.

$\langle1\rangle3.$ Left and right multiplication by a unitary preserve the trace norm, also after tensoring an ancilla. Cropped kicks are contractions. Thus each diagram has diamond norm at most $t^{2n}/(2n)!$. The operator integrals act strongly on trace-class inputs, where the integrands are norm continuous in the torus angles; no operator-norm continuity of the infinite-lattice $Z(q)$ is needed. There are $2^{2n}(2n-1)!!$ signed terms. Summing this bound proves the tail in (4).

$\langle1\rangle4.$ As the finite set increases, each cropped diagram converges in trace norm on each fixed trace-class input, by strong convergence of the projections and finite-rank approximation. The original expectations converge by Theorem 1, finite-rank density, and contractivity. The bound in step 3 passes to the limit for each trace-class input of each amplified map and then to the supremum defining the diamond norm. This identifies the channel with the diamond-convergent series (4). $\square$

## 4. Square and cubic lattices from one-dimensional Bessel factors

For an individual diagram, denote by $\theta_p$ the component of $q_p$ on one chosen spatial axis and by $\theta_j$ its signed value at endpoint $j$. For $b=L,R$, set
$$
k_{j,b}=\sum_{1\le h\le j:\,b_h=b}\theta_h,\qquad
z_b=\sum_{j=0}^{r}\ell_j e^{ik_{j,b}}.
$$
Define $B_m^\pm(z)=(\pm i)^m J_m(2J|z|)e^{-im\arg z}$ for integers $m$. At $z=0$ use $B_m^\pm(0)=\delta_{m0}$. These are one-dimensional functions. For scalar integer positions define
$$
\mathcal{B}_{\pi,b}(x,y;u,v\mid\ell)=
 \int_{\mathbb{T}^n}\prod_p\frac{d\theta_p}{2\pi}\,
 e^{i k_{r,L}x+i k_{r,R}y}
 B^+_{x-u}(z_L)B^-_{y-v}(z_R).
\tag{5}
$$
In (5) the symbol $b$ in the subscript denotes the complete list of branches.

**Theorem 3 (dimension lift).**
$$
 \langle x|\mathcal{D}_{\pi,b}(t)(|u\rangle\langle v|)|y\rangle
 =\int_{0<s_1<\cdots<s_r<t} ds\,
   \prod_{\nu=1}^d
   \mathcal{B}_{\pi,b}(x_\nu,y_\nu;u_\nu,v_\nu\mid\ell).
\tag{6}
$$
Use two factors for the square lattice or three for the cubic lattice. With all coordinates equal to zero the integrand is the literal $d$th power of a one-dimensional diagram amplitude.

**Proof.**

$\langle1\rangle1.$ Fourier transform the matrix kernel as a function of its *two position variables*, using $e^{-i(k\cdot x+l\cdot y)}$. The free generator is the multiplier $2iJ\sum_\nu(\cos k_\nu-\cos l_\nu)$. A kick on the first or the second variable adds its signed momentum to that variable. At the end the plane-wave factor on one axis is $e^{ik(x-u)+il(y-v)}e^{ik_{r,L}x+ik_{r,R}y}$.

$\langle1\rangle2.$ In a clean interval the shifted momenta remain constant. Multiplication over intervals therefore gives $e^{2iJ\operatorname{Re}(e^{ik}z_L)-2iJ\operatorname{Re}(e^{il}z_R)}$ on that axis. Fourier integration in $k,l$ gives exactly the two Bessel factors by Jacobi–Anger (equivalently by the integral defining $J_m$). The integrals over the $q_p$ factor across axes by the product Haar measure. This proves (6). $\square$

The diagram and the ordered time variables are shared by all axes. Independent tensor products of completed one-dimensional disorder-averaged channels would describe a different random field. Already at $J=0$ a coherence differing in two coordinates has attenuation $e^{-W^2t^2}$ here; a tensor product of independent one-dimensional channel averages would give $e^{-2W^2t^2}$. The first factor follows from the variance $2W^2$ of the difference of two independent site energies and the second from multiplying two one-dimensional factors.

## 5. Divided differences and an integral-free evaluation of each diagram

Introduce independent Laurent variables $z_\nu,w_\nu$ for the initial ket and second position momenta and $\zeta_{p,\nu}$ for the transferred momentum in pair $p$. In interval $j$, let $h_{j,b,\nu}$ be the product of $\zeta_{p,\nu}^{\pm1}$ for endpoints up to $j$ on branch $b$, with the plus sign at the first and minus at the second endpoint. Empty products equal one. Set
$$
\begin{aligned}
\lambda_j={}&iJ\sum_{\nu=1}^d
 \big[z_\nu h_{j,L,\nu}+(z_\nu h_{j,L,\nu})^{-1}\\
 &\hspace{35mm}-w_\nu h_{j,R,\nu}-(w_\nu h_{j,R,\nu})^{-1}\big],\\
P={}&\prod_{\nu=1}^d z_\nu^{x_\nu-u_\nu}w_\nu^{y_\nu-v_\nu}
                  h_{r,L,\nu}^{x_\nu}h_{r,R,\nu}^{y_\nu}.
\end{aligned}
$$
For $m\ge0$ write $H_m(\lambda_0,\ldots,\lambda_r)=\sum_{m_0+\cdots+m_r=m}\prod_j\lambda_j^{m_j}$. Let $\operatorname{CT}$ denote the coefficient of the monomial with exponent zero in **every** Laurent variable.

**Theorem 4.** The diagram entry in (6) also equals
$$
\sum_{m=0}^{\infty}\frac{t^{2n+m}}{(2n+m)!}
 \operatorname{CT}\!\left\{P\,H_m(\lambda_0,\ldots,\lambda_{2n})\right\}.
\tag{7}
$$
The integrated free factor before Fourier inversion is the confluent divided difference $[\lambda_0,\ldots,\lambda_r]\exp(t\,\cdot)$. At distinct nodes it equals
$$
\sum_{j=0}^r e^{t\lambda_j}/\prod_{h\ne j}(\lambda_j-\lambda_h).
$$
Formula (7) includes coincident nodes, which occur identically for some choices of diagrams.

**Proof.**

$\langle1\rangle1.$ By Theorem 3's Fourier calculation, the integrand before angular integration is $P\prod_j e^{\ell_j\lambda_j}$. On the unit tori $|\lambda_j|\le4d|J|$. Taylor-expand each exponential uniformly on the compact joint domain.

$\langle1\rangle2.$ The simplex integral of $\prod \ell_j^{m_j}/m_j!$ is $t^{r+\sum m_j}/(r+\sum m_j)!$ by repeated beta integration. Integration of each remaining Laurent polynomial over the Fourier tori kills every nonconstant monomial. Regroup by $m=\sum m_j$ to obtain (7).

$\langle1\rangle3.$ The Laplace transform in $t$ of the interval convolution $\int ds\,\prod_j e^{\ell_j\lambda_j}$ equals $\prod_j(s-\lambda_j)^{-1}$ for $\operatorname{Re}s>0$ on the Fourier tori. At distinct nodes partial fractions give the quoted exponential formula. The power series from step 2 is continuous in all nodes and gives the confluent values, also when nodes collide.

$\langle1\rangle4.$ Since $|H_m|\le\binom{m+2n}{2n}(4d|J|)^m$ on the tori, the sum of absolute contributions from fixed $(n,m)$, including all signs and diagrams in (4), is at most
$$
 \frac{(2W^2t^2)^n}{n!}\frac{(4d|J|t)^m}{m!}.
$$
This proves absolute convergence and gives a rigorous tail by summing that majorant outside any chosen set of retained indices. $\square$

## 6. First physical checks and scope

**Proposition.** At $W=0$ the kernel is the product over coordinates of the factors
$$
i^{x_\nu-u_\nu}J_{x_\nu-u_\nu}(2Jt)(-i)^{y_\nu-v_\nu}J_{y_\nu-v_\nu}(2Jt).
$$
At $J=0$ it is $\delta_{xu}\delta_{yv}\exp[-W^2t^2(1-\delta_{xy})]$. For any nearest neighbor $e$ of the origin,
$$
K_{ee;00}(t)=J^2\left[
 \frac{\sqrt\pi\,t}{W}\operatorname{erf}(Wt)
 -\frac{1-e^{-W^2t^2}}{W^2}\right]+\mathcal{R},
\qquad
|\mathcal{R}|\le\sum_{m\ge4}\frac{(4d|J|t)^m}{m!}.
\tag{8}
$$
Use the continuous $W=0$ limit in (8).

**Proof.**

$\langle1\rangle1.$ At $W=0$, only the empty diagram survives and (5) gives the product. At $J=0$, the propagators are diagonal, and averaging their single gap gives the stated Gaussian characteristic function. These formulas include off-diagonal inputs.

$\langle1\rangle2.$ For (8) expand the bounded hopping in the interaction picture of the static diagonal. A ket and bra both reaching $e$ have odd hopping lengths, hence total length at least two and even. At length two each has just one hop. For ket and bra times $s,s'$, the Gaussian phase has mean $e^{-W^2(s-s')^2}$. The double integral equals $2\int_0^t(t-u)e^{-W^2u^2}du$, giving (8). Each signed diagonal phase has modulus one, and summing all higher lengths on both branches gives the displayed factorial remainder. $\square$

Complete positivity, trace conservation and simultaneous translation covariance hold for the full sum. Every realization is unitary, a convex average preserves positivity with every ancilla and trace, and translating all sites preserves the joint law. A finite signed Wick truncation can lose positivity. The tail in (4) grows with $Wt$ at fixed cutoff. Thus this exact formula controls the entire finite-time channel and supplies certified coefficients, while large-time transport and localization still require estimates which exploit cancellations between increasing numbers of diagrams. The results characterize any trace-class input by continuity from finite linear combinations of matrix units. We do not infer a finite elementary expression or a finite fixed set of scalar special functions for generic $J,W$.

The original bridge identity and its tensor-copy use appear in [I. Kurečić and T. J. Osborne (2018 preprint, including supplementary derivation)](https://arxiv.org/abs/1809.04341). The Gaussian time-ordered averaging background includes [R. Kubo, Stochastic Liouville equations (1963)](https://doi.org/10.1063/1.1703941) and [L. Diósi and L. Ferialdi, General Non-Markovian Structure of Gaussian Master and Stochastic Schrödinger Equations (2014)](https://doi.org/10.1103/PhysRevLett.113.200403). Augmented-space averaging also has a long history, including [A. Mookerjee (1973)](https://doi.org/10.1088/0022-3719/6/10/003). The claims here are the displayed formulas with their hypotheses and estimates. These references do not establish priority for a particular regrouping.

\newpage

## A two-frequency formula valid at any disorder strength

The full channel has a second representation with just **two real integrals**. The dimension of this quadrature stays fixed at every hopping order. All dependence on the disorder distribution comes through its one-site Stieltjes transform. This alternative also applies to independent site fields with any common real probability law $\mu$, including distributions without moments. Use the same hopping $-JA$ and write $D=2d$ for the coordination number. If $\eta>D|J|$ and $t>0$, set $z=E+i\eta$, $w=E'-i\eta$, and define $g(z)=\int(z-h)^{-1}d\mu(h)$.

For nonnegative integers $a,b$ let $M_{0,0}=1$. Compute the other functions by
$$
\begin{aligned}
M_{a,0}&=\frac{(-1)^{a-1}}{(a-1)!}\partial_z^{a-1}g(z) &&(a\ge1),\\
M_{0,b}&=\frac{(-1)^{b-1}}{(b-1)!}\partial_w^{b-1}g(w) &&(b\ge1),\\
M_{a,b}&=\frac{(-1)^{a+b-2}}{(a-1)!(b-1)!}
  \partial_z^{a-1}\partial_w^{b-1}
  \frac{g(w)-g(z)}{z-w} &&(a,b\ge1).
\end{aligned}
$$
In the Gaussian case $W>0$, for $\operatorname{Im}z>0$ the standard Gaussian Cauchy integral gives
$$
g(z)=-\frac{i}{W}\sqrt{\frac{\pi}{2}}\,
 w_{\rm F}\!\left(\frac{z}{\sqrt{2}\,W}\right),\qquad
w_{\rm F}(\xi)=e^{-\xi^2}\operatorname{erfc}(-i\xi),
$$
with $g(w)=\overline{g(\bar w)}$ in the lower half-plane. One can take as the defining upper-half-plane integral $w_{\rm F}(\xi)=(i/\pi)\int_{\mathbb{R}}e^{-s^2}/(\xi-s)\,ds$; rescaling the Gaussian verifies the formula. When $W=0$ use $g(z)=1/z$.

Let $\alpha$ run over ordinary nearest-neighbour hopping walks $u\leadsto x$ and $\beta$ over walks $y\leadsto v$. Denote their lengths by $m,n$ and their site visit counts, **including both endpoints** (the zero-length walk counts once), by $a_j,b_j$. Set
$$
F_{\alpha,\beta}(z,w)=\prod_{j:a_j+b_j>0}M_{a_j,b_j}(z,w).
$$

**Theorem F (two-frequency formula).**
$$
\boxed{\displaystyle
K_{xy;uv}(t)=
 \frac{e^{2\eta t}}{4\pi^2t^2}
 \sum_{\alpha,\beta}(-J)^{m+n}
 \int_{\mathbb{R}^2} e^{-i(E-E')t}
  \partial_z\partial_w F_{\alpha,\beta}(z,w)\,dE\,dE'.}
\tag{F1}
$$
Every term is a two-dimensional integral of an explicit finite product and its derivatives. The sum of integrals of absolute values is finite. Retaining $m+n\le N$ incurs entrywise error at most
$$
\frac{e^{2\eta t}}{4\eta^2t^2}
 \sum_{h>N}\binom{h+3}{3}
       \left(\frac{D|J|}{\eta}\right)^h .
\tag{F2}
$$
The estimate is independent of the potential law, its width, the volume, and the four positions. Return to the identity channel at $t=0$.

**Proof.**

$\langle1\rangle1.$ Write $R(z)=(z-H)^{-1}$ and $R_0(z)=(z-\operatorname{diag}h)^{-1}$. Since $\|R_0(z)JA\|\le D|J|/\eta<1$, the resolvent identity gives an operator-norm-convergent Neumann series. A path $\alpha$ contributes $(-J)^m\prod_j(z-h_j)^{-a_j}$. The lower-half-plane resolvent is treated identically. Products at a site have mean $M_{a,b}$: when $a=b=1$ this follows by partial fractions, and repeated differentiation gives the stated formulas. All derivatives at nonreal arguments may be passed through expectation because the inverse distances from the real axis are bounded. Independence across distinct sites then gives $F_{\alpha,\beta}$.

$\langle1\rangle2.$ For real $\lambda$ and $t>0$, contour integration of the double pole, or differentiation of the elementary exponential Fourier transform, gives
$$
\int_{\mathbb{R}} e^{-iEt}\partial_z(z-\lambda)^{-1}dE
   =2\pi t\, e^{-\eta t}e^{-it\lambda}.
$$
With $w=E'-i\eta$ and the conjugate Fourier sign, the result is $2\pi t e^{-\eta t}e^{it\lambda}$. The integrals are absolutely convergent, bounded in absolute integral by $\pi/\eta$. For a matrix element the complex scalar spectral measure has total variation at most $1$, by Cauchy–Schwarz for orthogonal spectral projections. Spectral integration therefore proves these inversion formulas for the differentiated matrix resolvents, including in infinite volume. Multiply the inversions and average.

$\langle1\rangle3.$ A $z$ derivative of the individual upper path product produces $m+1$ summands with a total of $m+2$ denominator factors in each. Bound $m$ factors by $\eta^{-1}$ each. The remaining two satisfy
$$
\int_{\mathbb{R}}|E+i\eta-h_j|^{-1}|E+i\eta-h_k|^{-1}\,dE
 \le \frac{\pi}{\eta}
$$
by Cauchy–Schwarz, for arbitrary real $h_j,h_k$ including equality. Hence the upper absolute integral is at most $(m+1)\pi/\eta^{m+1}$, and the lower one is at most $(n+1)\pi/\eta^{n+1}$. These bounds apply before disorder averaging. Each starting point admits at most $D^m$ walks of length $m$. Summing the product bound and using $\sum_{m=0}^h(m+1)(h-m+1)=\binom{h+3}{3}$ proves absolute convergence and (F2), and justifies all exchanges in (F1). $\square$

The site counts make explicit how repeated visits to the same impurity couple the two histories. Even in the solvable Cauchy one-particle example, $g(z)=1/(z+i\gamma)$ above the axis and $g(w)=1/(w-i\gamma)$ below it. The displayed partial fraction then gives $M_{1,1}=g(z)g(w)[1+2i\gamma/(z-w)]$. Replacing the two-branch average by the product of two single-branch averages loses this term. The Gaussian formula likewise retains all repeated-visit correlations.


## A single scaled error function suffices at each accuracy

The two Fourier integrals in Theorem F can both be removed. This yields finite special-function expressions converging to the entire channel in diamond norm. At each truncation there is only one nonalgebraic value to evaluate, independently of the size of the spatial region and the number of scattering events. The expressions can be expensive and ill-conditioned at high truncation orders.

Use the walk counts and $F_{\alpha,\beta}$ from Theorem F. Let $t>0$, set $z=iN/t$, $w=-iN/t$, take an integer $N>D|J|t$ and a total hopping cutoff $M\ge0$. Define the following explicit kernel:
$$
\begin{aligned}
K^{[N,M]}_{xy;uv}(t)
 ={}&\frac{(N/t)^{2N}}{[(N-1)!]^2}
 \sum_{\substack{\alpha:u\leadsto x,\ \beta:y\leadsto v\\
                  |\alpha|+|\beta|\le M}}
    (-J)^{|\alpha|+|\beta|}\\[-2pt]
 &{}\times
 \left.\partial_z^{N-1}\partial_w^{N-1}
         F_{\alpha,\beta}(z,w)\right|_{z=iN/t,\ w=-iN/t}.
\end{aligned}
\tag{E1}
$$
Call the associated map $\Phi_t^{[N,M]}$. Each requested entry has only finitely many summands. Put $a=D|J|t$ and $C=(D|J|)^2+2D|J|W+\sqrt3\,W^2$.

**Theorem E.** For iid centered Gaussian onsite disorder,
$$
\|\Phi_t-\Phi_t^{[N,M]}\|_\diamond
 \le \frac{t^2 C}{N}
 +\sum_{h>M}\binom{2N+h-1}{h}(a/N)^h.
\tag{E2}
$$
For $N\ge4a$ the second term is at most $2^{-M-1}e^{8a}$. For $W>0$, (E1) uses rational arithmetic in $i,J,W,N/t$, numerical constants, and the single scalar
$$
\operatorname{erfcx}\!\left(\frac{N}{\sqrt2 Wt}\right)
=e^{N^2/(2W^2t^2)}
  \operatorname{erfc}\!\left(\frac{N}{\sqrt2 Wt}\right).
\tag{E3}
$$
For instance, take any integer $N_0\ge\max(1,4a)$, set $N_l=2^lN_0$, $M_l=M_0+l$, and let $A_l=\Phi_t^{[N_l,M_l]}$. Then the *single* series
$$
                   \Phi_t=A_0+\sum_{l\ge1}(A_l-A_{l-1})
\tag{E4}
$$
converges absolutely in diamond norm, with error at stage $l$ at most
$2^{-l}[t^2 C/N_0+2^{-M_0-1}e^{8a}]$. At $W=0$ the Bessel expression in Theorem 3 applies directly.

**Proof.**

$\langle1\rangle1.$ Let $U=e^{-itH}$ and $C_N=(1+itH/N)^{-N}$. Both are contractions. For real $\lambda$, $(1+it\lambda/N)^{-N}$ is the characteristic function at $t\lambda$ of a gamma random variable with shape $N$, rate $N$, mean $1$ and variance $1/N$. Taylor's inequality $|e^{-iy}-1+iy|\le y^2/2$ about the mean implies
$$
 |e^{-it\lambda}-(1+it\lambda/N)^{-N}|
       \le t^2\lambda^2/(2N).
$$

$\langle2\rangle1a.$ In $L^2(\Omega;\mathcal{H})$ and for a deterministic finite-support unit vector $\psi$, expand $H^2\psi$ as the sum of hopping squared, the two ordered mixed products, and the squared random diagonal. The norms of these four terms are at most $(D|J|)^2$, $D|J|W$, $D|J|W$, and $\sqrt3 W^2$, respectively, by independence from the deterministic input, $\mathbb{E} h_j^2=W^2$, $\mathbb{E} h_j^4=3W^4$, and $\|A\|\le D$. Minkowski gives $(\mathbb{E}\|H^2\psi\|^2)^{1/2}\le C$. The spectral theorem and the scalar inequality then give $(\mathbb{E}\|(U-C_N)\psi\|^2)^{1/2}\le t^2 C/(2N)$.

$\langle2\rangle1b.$ Regard $V\psi(\omega)=U(\omega)\psi$ and $V_N\psi(\omega)=C_N(\omega)\psi$ as contractions from $\mathcal{H}$ to $L^2(\Omega;\mathcal{H})$. Their norm difference is at most $t^2 C/(2N)$ by density and the previous step. The two averaged maps are partial traces of $V\rho V^*$ and $V_N\rho V_N^*$. Their diamond distance is at most $2\|V-V_N\|$, by the ideal inequality for trace norms also after adjoining any ancilla. This proves the first term of (E2).

$\langle1\rangle2.$ As $C_N=z^N R(z)^N$ and $R(z)^N=(-1)^{N-1}\partial_z^{N-1}R(z)/(N-1)!$, the averaged rational-propagator kernel is (E1) without its finite hop cutoff. Indeed the product of the opposite-branch derivative signs is $+1$ and $z^Nw^N=(N/t)^{2N}$. Theorem F's independent-site factorization can be differentiated termwise: at the evaluation points the distances from the real axis strictly exceed $D|J|$, so the Neumann series is uniformly convergent on a complex neighborhood.

$\langle2\rangle2a.$ To bound the complete-map truncation error, expand each of the $N$ resolvent factors in $C_N$ in its convergent hopping Neumann series, keeping the diagonal resolvents exact. The coefficient operator containing a total of $m$ hops has norm at most $\binom{N+m-1}{m}(a/N)^m$ in every sample. The binomial coefficient counts distributions of the $m$ hopping events among the $N$ factors; the factor $|z|^N$ exactly compensates the $N$ mandatory resolvent norms. The same bound holds on the other branch. For fixed $m,n$ the averaged two-sided multiplication therefore has diamond norm bounded by the product of the two bounds. The kernel of these operators is exactly the corresponding group in (E1), since they are the same coefficients in the norm-convergent power series in hopping.

$\langle2\rangle2b.$ The convolution of the two binomial generating functions is $(1-s)^{-2N}$. Its tail gives the second term of (E2). If $N\ge4a$, multiplying the summands in the tail by $2^{h-M-1}\ge1$ bounds it by $2^{-M-1}(1-2a/N)^{-2N}\le2^{-M-1}e^{8a}$, since $-\log(1-x)\le2x$ for $0\le x\le1/2$.

$\langle1\rangle3.$ Gaussian integration by parts gives $W^2g'(z)+zg(z)=1$. All derivatives are obtained recursively by differentiating this ordinary differential equation. The lower-half-plane value is the complex conjugate of the upper-half-plane value, and the latter is $-i\sqrt{\pi/2}\operatorname{erfcx}(N/(\sqrt2 Wt))/W$. Because $z\ne w$, the mixed quotient in Theorem F entails only rational arithmetic and its derivatives at these points. For the dyadic sequence (E2) gives the stated approximation error; $\|A_l-A_{l-1}\|_\diamond$ is bounded by the sum of two successive errors, proving absolute convergence of (E4). $\square$


## A Kraus formula with a uniform bound on the discarded weight

Here $H=-JA+W\operatorname{diag}(g)$ on $\ell^2(\mathbb{Z}^d)$, $g_x$ are independent standard real Gaussians, and $t\ge0$. A scalar energy shift cancels out of the channel. The following formula makes positivity explicit and eliminates the continuous integrations from every Kraus matrix element. The Kraus index is a finitely supported array $\nu=(\nu_x)$ of nonnegative integers. Write $|\nu|=\sum_x\nu_x$ and $\nu!=\prod_x\nu_x!$.

**Theorem K.** For a walk $\omega=(v_0=a,\ldots,v_n=b)$ let $S$ be its visited sites and $m_x=\#\{j:v_j=x\}$, including both endpoints. Set $B=W^2t^2/2$. Define $Q_\omega(\nu)=0$ unless $\operatorname{supp}\nu\subseteq S$. Otherwise set
$$
Q_\omega(\nu)=
\sum_{j\in\mathbb{N}_0^S}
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

$\langle2\rangle1.$ For every vector $\psi$, expand $g\mapsto U_g(t)\psi$ in this basis. Its coefficients $K_\nu\psi=\mathbb{E}[h_\nu(g)U_g(t)\psi]$ are bounded linear operators. Parseval and unitarity give $\sum_\nu K_\nu^* K_\nu=1$ strongly. Applying Parseval to matrix elements gives the asserted channel on rank-one inputs. Positivity, trace preservation and density give the equality on trace class, with trace-norm convergence of the series. In particular all coherences are retained. The same index must appear on the two sides of each term.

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
 \sum_{x_1,\ldots,x_q}\mathbb{E}\|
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
 \mathcal{R}_{xy;ab}(z,w)
   =\mathbb{E}\!\left[(z+iH)^{-1}_{xa}(w-iH)^{-1}_{by}\right].
$$
For $\operatorname{Re}z,\operatorname{Re}w>2d|J|$ this equals the absolutely convergent walk sum
$$
 \mathcal{R}_{xy;ab}(z,w)=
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
  =\int_{\mathbb{R}}
      \mathcal{R}_{xy;ab}(p/2+i\xi,p/2-i\xi)\frac{d\xi}{2\pi}. \tag{R3}
$$

**Proof.** $\langle1\rangle1.$ Expand each resolvent in its bounded hopping, leaving every site diagonal in the denominators. A walk contributes a factor $(z+iWg_v)^{-r}(w-iWg_v)^{-s}$ at a site visited $r,s$ times. Symmetry of the right-hand resolvent permits reversing the second walk. Bound the total absolute walk sums by the two geometric series in $2d|J|/\operatorname{Re}z$ and $2d|J|/\operatorname{Re}w$, including the two initial inverse real parts. Independence factors the Gaussian average over sites.

$\langle1\rangle2.$ The one-site average of $(z+iWg)^{-1}$ is $\int_0^\infty e^{-zt-W^2t^2/2}dt=G(z)$ by Gaussian integration; symmetry gives the same function for the second sign. For two first powers use the scalar partial-fraction identity
$$
 \frac1{(z+ih)(w-ih)}=\frac{(z+ih)^{-1}+(w-ih)^{-1}}{z+w}.
$$
Differentiation under the average supplies all powers in (R2), which proves (R1).

$\langle1\rangle3.$ Apply Fourier Plancherel, with the half-lines extended by zero, to the two scalar functions $e^{-pt/2}U_{xa}(t)$ and $e^{-pt/2}U_{yb}(t)$. Their transforms are resolvent matrix elements. Each squared $L^2$ norm is at most $1/p$, permitting interchange of expectation and the frequency integral by Cauchy–Schwarz. This gives (R3). Ordinary Laplace uniqueness determines the continuous bounded kernel. This argument integrates the summed resolvent in (R3); it does not require term-by-term absolute integration of its geometric walk majorant over $\xi$. $\square$

In particular, at a shared site the factor is $[G(z)+G(w)]/(z+w)$, generally different from $G(z)G(w)$. This displays explicitly the static-disorder correlation between the two branches.


## A block continued fraction for the channel resolvent

One can also package all the contractions in a single recursion. This representation uses a Laplace variable $p$ with $\operatorname{Re}p>0$, includes the hopping exactly, and has no unknown correlation functions on its right-hand side. Its blocks are operators. This distinction matters for any attempt to obtain a scalar closed form.

Use $\mathcal{H}_2=\ell^2(\mathbb{Z}^d\times\mathbb{Z}^d)$ for Hilbert–Schmidt operator kernels. Put $L_0=[-JA,\,\cdot\,]$. For $n\ge0$ let $\mathcal{F}_n$ be the Hilbert space with orthonormal basis the Hermite multi-indices of total degree $n$; write $e_v$ for the unit multi-index at $v$. Define $B_n:\mathcal{H}_2\otimes\mathcal{F}_n\to\mathcal{H}_2\otimes\mathcal{F}_{n+1}$ on basis vectors by
$$
B_n|x,y,\nu\rangle=
 \sqrt{\nu_x+1}\,|x,y,\nu+e_x\rangle
 -\sqrt{\nu_y+1}\,|x,y,\nu+e_y\rangle. \tag{C1}
$$
In particular this map vanishes at $x=y$. Write $D_n(p)=p+iL_0\otimes 1_n$.

**Theorem C.** Start at any integer cutoff $N$ with $R_N^{[N]}(p)=D_N(p)^{-1}$ and recursively set
$$
 R_n^{[N]}(p)=
 \big[D_n(p)+W^2 B_n^*R_{n+1}^{[N]}(p)B_n\big]^{-1},
 \qquad n=N-1,\ldots,0. \tag{C2}
$$
On $\mathcal{H}_2$,
$$
 \int_0^\infty e^{-pt}\Phi_t\,dt=\lim_{N\to\infty}R_0^{[N]}(p)
 \tag{C3}
$$
in operator norm. At time $t$ the corresponding degree-$N$ vacuum-propagator approximation has Hilbert–Schmidt induced operator-norm error bounded by $\sum_{j>N}(W^2t^2)^j/j!$. Formula (C3) determines the full channel on density operators by Laplace uniqueness and the inclusion of trace class in Hilbert–Schmidt class. Finite-depth kernels in this recursion have no asserted positivity property; the separate Kraus truncation (K3) preserves complete positivity.

**Proof.**

$\langle1\rangle1.$ In Gaussian $L^2$ of the site variables tensor $\mathcal{H}_2$, evolve the kernel in each realization by $U_g(t)\,\cdot\,U_g(t)^*$. This is a unitary group; its self-adjoint generator is, in each realization, multiplication by $W(g_x-g_y)$ plus the bounded $L_0$. Embedding a kernel as a constant function of $g$ and projecting back to constants gives $\Phi_t$. Multiplication by $g_v$ in the normalized Hermite basis has raising coefficient $\sqrt{\nu_v+1}$ and lowering coefficient $\sqrt{\nu_v}$, by the Hermite recurrence. Thus the generator has diagonal blocks $L_0\otimes1_n$ and off-diagonal blocks $WB_n,WB_n^*$. At fixed $x,y$ this raising map creates one particle with vector $e_x-e_y$ in the usual symmetric tensor realization of $\mathcal{F}_n$. Its norm is at most $\sqrt{2(n+1)}$ because creation is $\sqrt{n+1}$ times orthogonal symmetrization of a tensor product and $\|e_x-e_y\|\le\sqrt2$. This gives the same bound on the full block. The adjoints supply the lowering estimate.

$\langle1\rangle2.$ Let $L^{[N]}$ be the compression to degrees $0,\ldots,N$. It and every tail submatrix are bounded self-adjoint. The corresponding block resolvents at $\operatorname{Re}p>0$ exist. Inverting starting at the last block and using the Schur complement yields (C2) for the left-upper block of each tail resolvent. The plus sign follows from the two factors $iW$.

$\langle1\rangle3.$ In the interaction picture of the block-diagonal $L_0$, each Dyson term from degree zero is a sum over nearest-neighbour degree paths on $\mathbb{N}_0$. At step $j$ the total norm bound per vector over the two directions is no larger than $2W\sqrt{2j}$ times its preceding norm. Thus the series from any vacuum vector converges for finite $t$, majorized by $\sum_{j\ge0}(2\sqrt2 W|t|)^j/\sqrt{j!}$. Polynomially weighted versions in the terminal degree converge as well. This permits termwise differentiation on compact time intervals, including one application of the off-diagonal generator, whose norm on degree $j$ grows at most as $\sqrt{j+1}$. On finite-degree vectors the direct-integral generator agrees with these blocks. Closedness and the differentiated series show that it solves the Schrödinger equation for that generator with the specified initial vector. Unitary uniqueness identifies it with the exact evolution. The same expansion in the compression simply omits paths crossing above $N$.

$\langle1\rangle4.$ For paths returning to zero, only even lengths $2j$ occur. Crossing above $N$ requires $j>N$. For a fixed $j$, the sum of all scalar products of raising/lowering norm bounds equals $(\sqrt2 W)^{2j}\langle0|(a+a^*)^{2j}|0\rangle$ for a single auxiliary oscillator, because the scalar steps have precisely the oscillator square-root coefficients. This vacuum moment is $(2j-1)!!$, the standard Gaussian moment, again by the Hermite recurrence. The free-evolution factors have norm one. The ordered time volume $|t|^{2j}/(2j)!$ now yields $(W^2t^2)^j/j!$. Summing the omitted paths proves the stated time bound. Both vacuum compressions have norm at most one by unitarity, so the error is also at most two. Integrating the smaller bound against $e^{-(\operatorname{Re}p)t}$ and using dominated convergence proves (C3). $\square$

The blocks $\mathcal{F}_n$ carry the positions of previously encountered fields. Forgetting them changes the model to one with a different temporal memory. The recursion retains this information at every depth. Its norm and cutoff estimates do not require a separate localization or diffusion assumption.


**Finite-system check.** As a check on the off-diagonal signs and the two uses of the same disorder field, take the open four-site square in the order $(0,0),(0,1),(1,0),(1,1)$, with $J=0.73$, $W=0.90$, and $t=0.61$. For input $|0\rangle\langle3|$, ten-node Gaussian quadrature per site gives output matrix element $(1,3)$ equal to $0.239611757594059\,i$ up to rounding. Direct exponentiation of the Hermite generator truncated at total degree nine gives $0.239611757594058\,i$. Across all sixteen matrix elements for this input the largest discrepancy was $9.0\times10^{-15}$. This checks the finite square only; the infinite-lattice claims follow from the estimates above.
