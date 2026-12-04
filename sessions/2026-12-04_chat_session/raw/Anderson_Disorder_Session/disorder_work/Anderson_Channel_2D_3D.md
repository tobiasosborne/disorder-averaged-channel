# The exact Gaussian Anderson density-matrix channel on the square and cubic lattices

## 1. Statement

Let $d=2$ or $3$, $\mathcal H=\ell^2(\mathbb Z^d)$ and
$$
H=-JA+W\sum_z g_z |z\rangle\langle z|,\qquad
(Af)(x)=\sum_{|e|_1=1}f(x+e),
$$
where $J$ is real, $W\ge0$, and the $g_z$ are independent standard real Gaussians drawn once and held fixed. A constant diagonal energy drops out of the channel. The matrix-unit kernel of the averaged Schrödinger channel is
$$
K_{xy;uv}(t)=\langle x|\Phi_t(|u\rangle\langle v|)|y\rangle,
\qquad \Phi_t(\rho)=\mathbb E[e^{-itH}\rho e^{itH}].
$$
Theorem 1 is an integral-free formula for every one of these entries. Theorem 2 resums the clean hopping exactly and supplies a truncation error in diamond norm. Theorem 3 reduces the square and cubic answers to products of two or three explicitly specified one-dimensional Bessel factors under a common pairing and a common time integral. Theorem 4 performs the time integrals and gives a second integral-free evaluation. All four formulas apply in infinite volume at arbitrary finite real time and arbitrary disorder strength. Write $t\ge0$ below; for $t<0$ the reality of $H$ gives $K_{xy;uv}(t)=\overline{K_{xy;uv}(-t)}$.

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

Put $\mathcal F_s(\rho)=e^{iJs A}\rho e^{-iJs A}$. Let $Z(q)|z\rangle=e^{iq\cdot z}|z\rangle$ for $q\in\mathbb T^d=[-\pi,\pi)^d$, with Haar probability measure. Define two maps $M_L(q)\rho=Z(q)\rho$, $M_R(q)\rho=\rho Z(q)$, and $\eta_L=1,\eta_R=-1$.

For a matching $\pi$ of $r=2n$ ordered times, independently associate a torus integration variable $q_p$ with each pair $p$. At endpoint $j$ of this pair write $Q_j=q_p$ for its first endpoint, $Q_j=-q_p$ for its second endpoint. Given branch indicators $b_j\in\{L,R\}$, let
$$
\mathcal D_{\pi,b}(t)=\int_{0<s_1<\cdots<s_r<t}ds
 \int_{(\mathbb T^d)^n}dq\,
 \mathcal F_{\ell_r} M_{b_r}(Q_r)\cdots
 \mathcal F_{\ell_1}M_{b_1}(Q_1)\mathcal F_{\ell_0}.
\tag{3}
$$
Here $s_0=0,s_{r+1}=t$, $\ell_j=s_{j+1}-s_j$. The products of maps act from right to left. At $n=0$, (3) means $\mathcal F_t$.

**Theorem 2 (all hopping resummed).**
$$
\Phi_t=\sum_{n=0}^{\infty}(-1)^nW^{2n}
 \sum_{\pi}\sum_{b\in\{L,R\}^{2n}}
 \left(\prod_{j=1}^{2n}\eta_{b_j}\right)\mathcal D_{\pi,b}(t),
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
\mathcal B_{\pi,b}(x,y;u,v\mid\ell)=
 \int_{\mathbb T^n}\prod_p\frac{d\theta_p}{2\pi}\,
 e^{i k_{r,L}x+i k_{r,R}y}
 B^+_{x-u}(z_L)B^-_{y-v}(z_R).
\tag{5}
$$
In (5) the symbol $b$ in the subscript denotes the complete list of branches.

**Theorem 3 (dimension lift).**
$$
 \langle x|\mathcal D_{\pi,b}(t)(|u\rangle\langle v|)|y\rangle
 =\int_{0<s_1<\cdots<s_r<t} ds\,
   \prod_{\nu=1}^d
   \mathcal B_{\pi,b}(x_\nu,y_\nu;u_\nu,v_\nu\mid\ell).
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
The integrated free factor before Fourier inversion is the confluent divided difference $[\lambda_0,\ldots,\lambda_r]\exp(t\,\cdot)$. At distinct nodes it equals $\sum_{j=0}^r e^{t\lambda_j}/\prod_{h\ne j}(\lambda_j-\lambda_h)$. Formula (7) includes coincident nodes, which occur identically for some choices of diagrams.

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

**Proposition.** At $W=0$ the kernel is the product over coordinates of $i^{x_\nu-u_\nu}J_{x_\nu-u_\nu}(2Jt)(-i)^{y_\nu-v_\nu}J_{y_\nu-v_\nu}(2Jt)$. At $J=0$ it is $\delta_{xu}\delta_{yv}\exp[-W^2t^2(1-\delta_{xy})]$. For any nearest neighbor $e$ of the origin,
$$
K_{ee;00}(t)=J^2\left[
 \frac{\sqrt\pi\,t}{W}\operatorname{erf}(Wt)
 -\frac{1-e^{-W^2t^2}}{W^2}\right]+\mathcal R,
\qquad
|\mathcal R|\le\sum_{m\ge4}\frac{(4d|J|t)^m}{m!}.
\tag{8}
$$
Use the continuous $W=0$ limit in (8).

**Proof.**

$\langle1\rangle1.$ At $W=0$, only the empty diagram survives and (5) gives the product. At $J=0$, the propagators are diagonal, and averaging their single gap gives the stated Gaussian characteristic function. These formulas include off-diagonal inputs.

$\langle1\rangle2.$ For (8) expand the bounded hopping in the interaction picture of the static diagonal. A ket and bra both reaching $e$ have odd hopping lengths, hence total length at least two and even. At length two each has just one hop. For ket and bra times $s,s'$, the Gaussian phase has mean $e^{-W^2(s-s')^2}$. The double integral equals $2\int_0^t(t-u)e^{-W^2u^2}du$, giving (8). Each signed diagonal phase has modulus one, and summing all higher lengths on both branches gives the displayed factorial remainder. $\square$

Complete positivity, trace conservation and simultaneous translation covariance hold for the full sum. Every realization is unitary, a convex average preserves positivity with every ancilla and trace, and translating all sites preserves the joint law. A finite signed Wick truncation can lose positivity. The tail in (4) grows with $Wt$ at fixed cutoff. Thus this exact formula controls the entire finite-time channel and supplies certified coefficients, while large-time transport and localization still require estimates which exploit cancellations between increasing numbers of diagrams. The results characterize any trace-class input by continuity from finite linear combinations of matrix units. We do not infer a finite elementary expression or a finite fixed set of scalar special functions for generic $J,W$.

The original bridge identity and its tensor-copy use appear in [I. Kurečić and T. J. Osborne (2018 preprint, including supplementary derivation)](https://arxiv.org/abs/1809.04341). The Gaussian time-ordered averaging background includes [R. Kubo, Stochastic Liouville equations (1963)](https://doi.org/10.1063/1.1703941) and [L. Diósi and L. Ferialdi, General Non-Markovian Structure of Gaussian Master and Stochastic Schrödinger Equations (2014)](https://doi.org/10.1103/PhysRevLett.113.200403). Augmented-space averaging also has a long history, including [A. Mookerjee (1973)](https://doi.org/10.1088/0022-3719/6/10/003). The claims here are the displayed formulas with their hypotheses and estimates. These references do not establish priority for a particular regrouping.
