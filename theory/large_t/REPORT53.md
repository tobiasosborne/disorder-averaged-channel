# Report 53. Coherent and scattered momentum in the static Gaussian channel

Author's results submitted for checking by a different-model referee. PROVED below means a proof is supplied here. Admission to the project record is the referee's decision.

## Summary

1. **PROVED.** On the square lattice, the Hilbert–Schmidt channel is the direct integral of norm-continuous fixed-transfer contractions (1). All fibres have canonical actions on momentum \(L^p\), \(1\le p\le\infty\). Their positivity constraint is a positive-definite covariance kernel at each common momentum kick. The zero fibre is bistochastic. The supremum of the fibre Hilbert norms gives exactly the Hilbert–Schmidt operator norm. It can underestimate diamond distance by an unbounded factor, even for random translations.
2. **PROVED.** The zeroth Gaussian chaos is the Fourier multiplier \(g_t\) of the mean unitary. Its squared modulus is exactly the mass of the specular atom of the zero fibre. The remaining momentum kernel has a continuous density at every finite time. Equations (3)–(5) give the clean, zero-hopping and fixed-\(Jt\), first-order-in-\(h\) fibres, with the explicit remainder from `d-hopping`.
3. **PROVED (computer assisted).** At \(w=\sigma/J=2309/1000\), the complex multiplier, its momentum supremum in modulus and its integral are enclosed through \(J|t|=7/2\). The squared supremum is enclosed to width at most **0.00953325 through \(27/8\)**. It is below 0.01 throughout \([71/32,27/8]\) in hopping time. The calculation uses exact counts through 19 hops and bounded-frequency reconstruction in the hopping coefficient.
4. **PROVED.** At the benchmark, for \(z=J|t|\), the coherent beam integrated over momentum satisfies \(\int|g_t|^2\le\min(1,C^2(1+z)^{-2\eta})\), with \(\eta=w^2/144\) and \(C<1.17\). This is an ordinary-time tail, requiring neither localisation nor spectral smoothness. It covers finite-aperture averages and every fixed bounded momentum profile. The proof spends the Gaussian shift on concentric shells. Uniformly at each incoming momentum, (10) proves time-mean-square decay and excludes energy atoms. The instantaneous supremum has limsup at most \(e^{-w^2/8}\). For \(w>4\sqrt{\pi/2}\), (11) gives exponential decay **uniform in momentum**.
5. **FALSE** at the benchmark that taking absolute values of individual hopping paths can yield a bounded long-time majorant. Already the two positive coordinate directions give a divergent Laplace integral at an explicit positive rate. The obstruction applies to the estimate. Decay of \(\sup_k|g_t(k)|\) at the benchmark remains open here.
6. **PROVED.** The zero fibre has a Cesàro limit in the strong topology on momentum \(L^2\) at all disorders. The projection bound (13) gives forward-bin enhancement even at the benchmark. On finite square tori, or on the plane in the explicit summable pure-point range \(w\ge11.85\), its density obeys \(P_\infty(-k|k)=P_\infty(k|k)\ge1+\epsilon(k)^2/(4J^2+\sigma^2)\) in Haar units. The hypotheses for this pointwise conclusion on the plane are essential to this proof.
7. **NUMERICS.** On a periodic \(48\times48\) square, 160 Gaussian fields at the benchmark give coherent weights \(0.35009,0.002400,0.0000012\) at \(Jt=0.5,2,8\) for incoming momentum \(2\pi(9,5)/48\). The last estimate is below its sampled standard error. Figure 1 separates the atom from the scattered density.
8. **PROVED.** The bridge formula of `in-ko` can be averaged walk by walk with its momentum phase intact. The bridge variance cancels the trajectory-independent damping except for the squared residence times. This gives an effective convergent expansion at finite time, and explains why its leading Gaussian factor alone gives no late-time certificate.
9. **ESTIMATE.** Fixed-aperture coherent observables have an effective all-time algorithm at the benchmark. Its elementary late-time cutoff is very large. Time-averaged coherent weights also have a uniform-in-momentum cutoff by (10). An all-time width-0.01 curve for the momentum supremum or for the full momentum kernel was not obtained.

## Notation

| Symbol or convention | Meaning and relation to the dictionary |
|---|---|
| \(H,J,\sigma,v,o,h,\varrho,\Phi_t\) | Dictionary definitions, real nearest-neighbour hopping, static iid Gaussian field. \(\rho\) is reserved for the Gaussian density. |
| \(z=J|t|,\ w=\sigma/J,\ U_t=e^{-itH},\ M_t=\mathbb E U_t\) | \(M_t\) is the brief's subscripted operator. Bare \(M=(2\pi)^{-1/2}\) keeps its dictionary meaning. |
| \(dk,dp\) | Haar **probability** on \(\mathbb T^2\). Fourier transform \(\hat u(k)=\sum_x e^{-ikx}u(x)\). A lattice torus of \(N\) sites has momentum mass \(1/N\) per point. |
| \(B_t(q), P_t(dk\mid p),\epsilon(k)\) | Schrödinger fibre, momentum transition probability, and \(-2J(\cos k_1+\cos k_2)\). \(P_t\) with two momenta is distinct from the spatial escape \(P_R\). |
| \(Z(q),T_a,\Delta\) | Multiplication by \(e^{iqx}\), shift \(T_a\delta_x=\delta_{x+a}\), site pinching. Write \(D(q,f)\) for \((D(q,f)u)^{\wedge}(k)=f(k)\hat u(k-q)\). |
| \(\widehat p_t(q)\) | The brief's density transfer function, with the minus sign in the Fourier transform. Bare \(F\) keeps its dictionary bridge-range meaning. |
| Plateau, patch | Cesàro limit starting at zero. Periodic square **torus** is specified wherever used. Bounds on the plane have no volume cutoff. Complex conjugation of scalars is denoted by an overline in formulas involving products. |

## 1. Fixed transfer and the positivity constraint

**Theorem.** Relative to \(f_q(k)=\hat\varrho(k,k-q)\), on \(\mathfrak S_2\),
\[
 \Phi_t=\int^\oplus B_t(q)\,dq,\quad
 B_t(q)f(k)=g_t(k)\overline{g_t(k-q)}f(k)
       +\int C_{k-p}(k,k-q) f(p)\,dp.                         \tag{1}
\]
For each \(u\), \(C_u(k,l)\) is a continuous positive-definite kernel in its two momentum arguments. Here and below positive definite permits null directions. The three arguments are jointly continuous. The Heisenberg fibre is \(B_t(q)^*=B_{-t}(q)\) in the \(L^2\) pairing. Both normal maps on bounded operators preserve each space \(D(q,L^\infty)\). In particular this describes their action on every individual Weyl operator, including the exceptional transfer zero of the direct integral.

⟨1⟩1. Averaging isometric unitary conjugations contracts each Schatten norm and the operator norm. The direct-integral norm identity below uses the Hilbert–Schmidt space. Simultaneous lattice translation is a symmetry of the Gaussian measure and translates each sample unitary by conjugation. Thus conjugation by \(T_a\) commutes with the averaged map. Plancherel in both site indices followed by \((k,l)\mapsto(k,q=k-l)\) is unitary onto \(L^2(dq;L^2(dk))\), where translations multiply by \(e^{-iqa}\). In relative coordinates the corresponding transform is \(\sum_y e^{-iqy}\varrho(y+r,y)\), followed by Fourier transform in \(r\). The anchored representation is periodic in \(q\). In the midpoint representation \(e^{iq(x+y)/2}\) the relative-coordinate coefficient acquires \((-1)^{r_j}\) across the \(j\)-th reciprocal period. Ignoring this twist would give an incorrect global trivialisation.

⟨1⟩2. Write \(u_a(x)=U_t(x+a,x),\ m_a=\mathbb E u_a(x),\ d_a(x)=u_a(x)-m_a\). Define
\[
 c_{ab}(s)=\mathbb E[d_a(s)\overline{d_b(0)}],\quad
 g_t(k)=\sum_a m_a e^{-ika},\quad
 C_u(k,l)=\sum_{a,b,s}c_{ab}(s)e^{-ika+ilb-ius}.              \tag{2}
\]
The deterministic majorant for the absolute sum of all length-\(n\) single-branch hopping terms out of a site is \((4z)^n/n!\). Indeed the diagonal phases have modulus one and the ordered time simplex has volume \(|t|^n/n!\). Duhamel around the diagonal group is valid on vectors for bounded hopping and gives a norm bound on the unexpanded factor. For two fixed path shapes of lengths \(n,m\), the covariance vanishes unless the visited sets overlap. There are at most \((n+1)(m+1)\) such translations \(s\), and the absolute covariance of two unit phases is at most two. Therefore the sum of absolute coefficients in the last series of (2) is at most \(2(1+4z)^2e^{8z}\). Each displacement and each overlapping offset has modulus in each coordinate at most \(n+m\). Polynomial weights of any fixed degree preserve summability by the factorials. These facts give continuity in all the torus arguments, also locally uniformly in time. They justify the following rearrangements.

⟨1⟩3. Insert \(U_{x+a,x}=m_a+d_a(x)\) on both sides of the input. The deterministic pair gives the multiplier in (1). On a momentum pair \((p,p-q)\) translated by the same kick \(u=k-p\), the two displacement phases are \(e^{-ika+i(k-q)b}\). Subtracting the anchors in the two incoming plane-wave phases gives \(e^{-ius}\). Summation gives (1), first on finite site kernels and then by density. Equivalently insert \(D(q,f)(x,y)=e^{iqy}\int e^{ip(x-y)}f(p)dp\) in the site formula. This proves the claimed bounded-operator formula even at a prescribed \(q\). The input \(Z(q)T_a\) has \(f(k)=e^{-i(k-q)a}\). Fourier coefficients of its output in that same basis give the Weyl mixing amplitudes. Replacing \(U_t\) by \(U_t^*\) gives the trace adjoint and the Hilbert adjoint. Equality of fibre adjoints holds everywhere by continuity. In particular \(B_t(0)1=B_t(0)^*1=1\) since both maps fix the identity. In relative coordinates this fixed vector is \(\delta_0\). Testing the diagonal coefficient of \(\Phi_t(Z(q))\) at the origin gives \(\langle 1,B_t(q)1\rangle=\widehat p_t(q)\) by translation of the launch site.

⟨1⟩4. To see the positivity precisely, take any finite linear combination of the random functions \(Y_k(x)=\sum_a e^{-ika}d_a(x)\). The covariance matrix at kick \(u\) of the sums \(|B_L|^{-1/2}\sum_{x\in B_L}e^{-iux}Y_k(x)\) is positive semidefinite. Its entries tend to (2) since the overlap fraction of a square and each fixed translate tends to one and the covariance series is summable. Thus \(|C_u(k,l)|^2\le C_u(k,k) C_u(l,l)\). In particular the zero fibre is
\[
 P_t(dk\mid p)=|g_t(p)|^2\delta_p(dk)+C_{k-p}(k,k)\,dk .       \tag{3}
\]
Both marginals are one by step 3. Continuity extends the column normalisation from almost every \(p\) to every \(p\). This distinguishes a point mass from a finite forward value of the density.

⟨1⟩5. The absolute row mass in (1) is at most one by Cauchy–Schwarz on the atom and the common kick integral, using the zero-fibre row sums at \(k,k-q\). The column bound follows using the column sums at \(p,p-q\). Thus every fibre is a contraction on \(L^1,L^\infty\) and on all intervening \(L^p\) by interpolation. These constants are sharp as uniform constants (time zero). The sup norm of the difference of the multiplier coefficients plus that of the densities bounds the operator-norm change on each \(L^p\). Hence \(q\mapsto B_t(q)\) is norm continuous and measurable. Positivity on a single nonzero fibre is not implied by complete positivity on operators. Even clean evolution multiplies by a complex phase. For the scattered part the constraint is the full family of Gram matrices in step 4, pairing the two legs at a common kick.

There is an actual failure of order preservation for the *centred* remainder viewed as an operator on momentum functions. Its action on \(f=1\) has imaginary part \(-\sigma^2 t^3[\epsilon(k)-\epsilon(k-q)]/2+O(t^4)\). For this coefficient expand the centred propagator as \(-itV-t^2(H_0V+VH_0+V^2-\mathbb E V^2)/2\) through degree two, \(H_0=-JA\). One common Gaussian entry in the two legs has covariance \(\sigma^2\) in Haar density units (on an \(N\)-torus its variance is \(\sigma^2/N\)); the terms crossing \(V\) with \(V^2\) vanish. The two-leg cubic coefficient of the density is therefore \(-i\sigma^2[\epsilon(k)+\epsilon(p)-\epsilon(k-q)-\epsilon(p-q)]/2\). Integrating in \(p\) removes the two input energies. These Taylor coefficients pass to the plane by fixed-length matching: in the covariance expansion of step 2 the Gaussian averages are exponentials in \(t^2\) with bounded exponents on compact complex time discs (the residence fractions have norm at most one), and the two hopping factorials still dominate. At \(q=(\pi,\pi), k=0\) the cubic coefficient is nonzero for \(J,\sigma>0\). Intrinsically a nonzero operator with nontrivial translation character cannot itself be positive, since some translate multiplies it by a phase other than one.

⟨1⟩6. Averaging the centred unitary gives
\[
 \Phi_t(\varrho)=M_t\varrho M_t^*+
 \mathbb E[(U_t-M_t)\varrho(U_t-M_t)^*].
\]
Both terms are normal CP operations; the omitted trace on input \(\psi\) in the first is \(1-\int|g_t|^2|\hat\psi|^2\) for \(\|\psi\|=1\). Its unnormalised output wave is \(g_t\hat\psi\), and \(\|M_t\|=\max|g_t|\) by continuity and testing narrow packets. For a detector containing a unit vector \(u\) the total success probability on a pure input is at least \(|\langle u,M_t\psi\rangle|^2\); this lower bound need not equal total survival. On a finite torus the forward bin also contains scattered mass. On the plane the clustering in step 2 is what makes the coherent weight identifiable as an atom of this channel. An additional spatially constant random phase could change the mean propagator without changing the channel and would violate that clustering argument. This Kraus operator is already \(K_0\) of `x-ch-dilation` (b).

⟨1⟩7. For a normal covariant difference \(L\) with bounded predual and bounded action on both endpoints, the exact Hilbert–Schmidt norm is \(\mathop{\rm ess\ sup}_q\|L(q)\|_{2\to2}\) by the unitary integral (a countable dense set of tests gives the reverse inequality). For continuous representatives this is a supremum. The Heisenberg restriction to \(D(q,L^\infty)\) costs at most \(\|L\|_\diamond\) by trace duality and \(\|D(q,f)\|=\|f\|_\infty\). Dually \(\|L(q)\|_{1\to1}\le\|L\|_\diamond\) for the Schrödinger fibres here, and interpolation gives \(\|L(q)\|_{2\to2}\le\sqrt{\|L\|_\diamond\|L^*\|_\diamond}\) when both diamond norms exist (the second is for the reversed, Schrödinger-acting map). For a general measurable family these restriction statements use its normal bounded-operator representatives or hold a.e. No uniform upper comparison of diamond by the fibre Hilbert norm is possible. Start with \(R_0=S_0=1\) and use \(R_{j+1}=R_j+u^{2^j}S_j,\ S_{j+1}=R_j-u^{2^j}S_j\). Coefficients are signs and \(|R_j|^2+|S_j|^2=2N\) on the circle, \(N=2^j\), by adding the squares. The signed coefficients of \((1-u^N)R_j/N\) are the difference of two disjoint probabilities. Apply their random translations along axis 1. Each fibre is a scalar times the identity with norm at most \(2\sqrt{2/N}\), for *every* momentum \(L^p\) norm. The site input has disjoint outputs and gives diamond distance two. This example tests a norm comparison, independently of the Hamiltonian model.

## 2. Symmetries, exact limits and the bond correction

⟨1⟩1. Orthogonal square symmetries \(D\) act by \(k,p,q\mapsto Dk,Dp,Dq\) in (1). Indeed relabelling sites takes the field to an equal-law field and commutes with the hopping. The adjoint of the *input operator* takes \(D(q,f)\) to \(D(-q,\overline{f(\cdot+q)})\), so the output symbols transform by the same rule. Site conjugation sends \(D(q,f)\) to \(D(-q,\overline{f(-\cdot)})\) and interchanges times \(t,-t\). Finally \(Z(b)H(v)Z(b)^*=-H(-v)\), \(b=(\pi,\pi)\). Thus translating both leg momenta by \(b\) leaves \(q\) fixed and exchanges \(B_t(q)\) with \(B_{-t}(q)\). In particular \(g_{-t}(k)=\overline{g_t(k)}=g_t(k+b)\) and \(g_t(Dk)=g_t(k)\). On momentum probabilities, real symmetry of \(U_t^\mathsf{T}=U_t\) gives \(P_t(k|p)=P_t(-p|-k)\): transpose the plane-wave matrix element, or apply this identity on tori and use the summable path expansion. Reflection in the origin then gives interchange symmetry, and taking the adjoint gives time evenness. Simultaneous shift by \(b\) preserves \(P_t\). Statements about kernels include the transformed atom in (3).

⟨1⟩2. The clean fibre multiplies by \(\exp[-it(\epsilon(k)-\epsilon(k-q))]\). Its generator in midpoint momentum \(k-q/2\) is multiplication by \(-4iJ\sum_j\sin(q_j/2)\sin(k_j-q_j/2)\), i.e. opposite signed shifts of magnitude \(2J|\sin(q_j/2)|\) in each relative-coordinate direction. Thus the clean momentum kernel is the identity transition. At \(J=0\), phases at different sites are independent and \(g=e^{-\sigma^2t^2/2}\). Every fibre is \(D_0+e^{-\sigma^2t^2}(I-D_0)\) with \(D_0 f=\int f\), so the momentum law has a forward mass \(e^{-\sigma^2t^2}\) and uniform density \(1-e^{-\sigma^2t^2}\).

⟨1⟩3. For \(a=Jt>0\) define \(p_a=\sqrt\pi\int_0^a J_0(2s)ds,\ c_a=-\sqrt\pi J_1(2a)/2,\ b_a=\sqrt\pi J_0(2a)/2\) (Bessel functions). For orientation \(j\) and \(2\times2\) matrix \(S\), put \(s_j(k,p)=(1,e^{-ik_j})S(1,e^{ip_j})^{\mathsf T}\). Write \(i_j,d_j,x_j\) for this symbol at \(S=I,\operatorname{diag}(1,-1),\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\). Denote \(s\odot r=s_j(k,p)\overline{r_j(k-q,p-q)}\), with the orientation understood. The expansion as an operator on a fibre is the exact zero-hopping part plus an integral operator of kernel
\[
 h\sum_{j=1}^2\{c_a i\odot i-(c_a+p_a)d\odot d+p_a x\odot x
                 +i b_a(x\odot i-i\odot x)\}                    \tag{4}
\]
plus a remainder. The imaginary unit in front of \(b_a\) is a scalar. To check (4), insert each bond map \(S_e\varrho R_e^*\) of `d-hopping` (1) into a Fourier matrix element: translation of the anchor yields the shared kick, and the two local matrix elements are exactly the two factors displayed above. In particular at zero transfer the real phase-stripped symbols for \(i,x\) cancel the current term. Expanding the other three squared moduli gives the first-order density
\[
 4h\sum_j[(c_a+p_a)\cos k_j\cos p_j+c_a\sin k_j\sin p_j].       \tag{5}
\]
The zero-order atom in this *expansion* is distinct from the exact atom of (3).

⟨1⟩4. With \(w_a=\operatorname{erfc}(a/h)\), the diamond error from `d-hopping` (a) is
\[
 r(a,h)=20h^2\sum_{n\ge2}(n+1)^5 8^na^{n-2}/n!+
 40a e^{-a^2/(4h^2)}+
 8h\sqrt\pi\{a(h^2/8+w_a/2)+(ah^2/2+h/\sqrt\pi)+(h^2/2+w_a)/2\}.
\]
This is \(o(h)\) at fixed \(a>0\). The reversed remainder has the same diamond bound: adjoint reverses the current term and conjugation by \(Z(b)\) also reverses it while preserving each other term. Apply §1 step 7 at both endpoints. Each fibre error is at most \(r(a,h)\) on all \(L^p\); at zero transfer this controls column total variation (total mass norm of the signed error, by testing approximate point inputs and continuous output tests). It does not bound its density pointwise. At tiny \(h\) the plateau expansion of `d-plateau` instead uses \(c_a=b_a=0\), \(hp_a\) replaced by \(h\sqrt\pi/2\), zero-order pinching. Its (a),(b) give the diamond error \(D(h)\) there, \(D(h)\le h/100\) for \(h\le2^{-512}\).

For a window ending at \(JT=a\), `d-hopping` (b) gives \(D_0+h[(\sqrt\pi/(2a))(I-D_0)+a^{-1}\int_0^a L_s(q)ds]\), where \(L_s(q)\) has the kernel (4) without \(h\). The remainder on each of the same spaces is bounded by \(a^{-1}\int_0^a r(s,h)ds+(2/a)\int_a^\infty e^{-(s/h)^2}ds\), by the same adjoint argument.

⟨1⟩5. Static Gaussian fibres do not form time semigroups for \(\sigma>0\). Expand to second order at zero using the Gaussian moments in `x-ch-series` (a), or differentiate the two legs on site units. The first derivative is the bounded clean generator. The second derivative differs from its square by \(-2\sigma^2(I-D_0)\): mixed hopping/disorder terms average to zero and the variance of the difference of distinct site energies is \(2\sigma^2\). The bounded-operator expansion on each fibre follows also by grouping the zero-, one- and two-hop simplex terms and bounding higher orders by their factorial tail (the one-hop damping changes the linear term by \(O(t^3)\)). In the distinct model with independent on-site Brownian phases of variance \(\gamma t\), averaging one independent time increment instead gives generator \(-i(\epsilon(k)-\epsilon(k-q))-\gamma I+\gamma D_0\): the two distinct site increments have characteristic factor \(e^{-\gamma dt}\), and interleaving clean evolution adds its bounded generator. That rank-one perturbation describes a different time law.

## 3. One-path computation and bounded hopping frequencies

⟨1⟩1. We set \(J=1\) in this section by using \(z=Jt\ge0\), with \(w\) fixed even when a test parameter \(\lambda\) multiplies the hopping. The anchored single-particle Hilbert space is \(L^2(\Omega)\). A field-dependent wave of the form \(e^{ikx}F(\theta_xv)\), with \((\theta_xv)_y=v_{x+y}\), evolves there with
\[
 H_k(\lambda)=w v_o-\lambda\sum_{|e|_1=1}e^{ike}S_e,\qquad
 S_eF=F\circ\theta_e,\qquad
 f(\lambda)=\langle1,e^{-izH_k(\lambda)}1\rangle .
\]
The shifts are unitary, \(H_k(\lambda)\) is self-adjoint on the domain of multiplication for real \(\lambda\). Expanding the bounded hopping proves \(f(1)=g_t(k)\): the Fourier phase for a path from the observation site to its source is \(e^{ik\sum e}\), and reflection gives the identical endpoint sum with minus sign. In particular \(g_t(k)\) is the characteristic function of a probability spectral measure at every \(k\). Its mean energy in physical units is \(\epsilon(k)\) and its variance is \(\sigma^2\), since \(H_k(1)1=w v_o+\epsilon(k)/J\). Duhamel with respect to \(k_j\) gives \(|\partial_{k_j}^2g|\le2z+4z^2\), from the first and second generator derivatives of norms at most 2 each and the two possible time orders. The time curvature in \(z\) is at most \(16+w^2\), by the second spectral moment. For \(|g|^2\) it is at most \(2w^2\), by taking the energy difference of two independent copies of this probability measure.

⟨1⟩2. For length \(n\) and a walk \(\omega\), put \(m_x=\#\{j:\omega_j=x\}\), \(0\le j\le n\). On the unit time simplex let \(L_x\) be the sum of residence fractions on visits to \(x\), \(S=\sum_x L_x^2\), \(B=w^2z^2/2\). With simplex volume \(1/n!\), Gaussian integration gives the walk weight \((i\lambda z)^n e^{-ik\omega_n}\int e^{-BS}\). Grouping residence fractions gives the Dirichlet moment formula
\[
 \int e^{-BS}
 =\sum_{j\ge0}\frac{(-B)^j}{(n+2j)!}
    [u^j]\prod_{x:m_x>0}\left(\sum_{l=0}^j
          \frac{(m_x+2l-1)!}{(m_x-1)!l!}u^l\right).            \tag{6}
\]
Indeed the joint integral of \(\prod L_x^{2l_x}\) is \(\prod(m_x)_{2l_x}/(n+2\sum l_x)!\), by integrating monomials over the original \(n+1\) spacings or by successive beta integrals. Multinomial expansion of \(S^j/j!\) gives (6), the degree-zero-chaos case of `x-ch-dilation` (3). Since \(0\le S\le1\), truncating after \(j=D\) costs at most \(B^{D+1}/(n!(D+1)!)\) per walk, including for large \(B\) where the early terms alternate with large magnitude.

⟨1⟩3. A bounded-frequency reconstruction improves the raw \((4z)^{N+1}/(N+1)!\) hopping remainder. For \(z>0\) use the differential operator \(D_\lambda=(4iz)^{-1}\partial_\lambda\), the ordinary Chebyshev polynomials \(T_m\), and the approximation
\[
 f(1)\simeq J_0(4z) f(0)+2\sum_{m=1}^N i^m J_m(4z)
                           [T_m(D_\lambda) f](0).                \tag{7}
\]
To justify it first work on a periodic field of side \(L\) with arbitrary twist \(k\) in the anchored generator. Its hopping has finite spectrum (the joint shifts have orders dividing \(L\)). Trotter products alternating diagonal evolution with hopping thus give exponential polynomials in \(\lambda\) with frequencies \(4zs\), \(|s|\le1\), and modulus at most one on the real axis. On each exponential the full series (7) is the Fourier cosine expansion of \(e^{4izs}\) at \(s=\cos\theta\); expanding the two exponentials of \(2iz e^{\pm i\theta}\) gives the Bessel coefficients. The product converges strongly for real \(\lambda\) by the unitary product formula (the perturbation is bounded). For convergence of its finite derivatives one may differentiate the interaction-picture product at zero: the sums are Riemann sums of the strongly continuous conjugated hopping on a compact time simplex; terms with coincident slices are \(O(1/\#\text{slices})\) at each fixed degree. On taking \(L\to\infty\), the walk coefficients agree up to any fixed length for \(L\) greater than that length, since a single walk then visits distinct plane sites iff it visits distinct torus sites. The summable absolute Dyson tail implies convergence of the value. At \(z=0\) use the continuous extension of the normalised moments of step 2.

⟨1⟩4. Here is a polynomial bound **independent of the number and coefficients of the frequencies**. Extend \(T_m(s)\) on \([-1,1]\) linearly from its two endpoint values to zero at \(\pm2\), and by zero outside, calling the extension \(h_m\). Its inverse Fourier transform \(K_m(x)=(2\pi)^{-1}\int e^{ixs}h_m(s)ds\) has
\[
 \|K_m\|_1\le (\|h_m\|_2\|h_m'\|_2)^{1/2}.
\]
Indeed apply Cauchy–Schwarz with weight \(b^2+x^2\), use \(\int (b^2+x^2)^{-1}dx=\pi/b\), Plancherel, and minimise over \(b>0\). The multiplier operator is convolution with a rescaled \(K_m\); its norm on bounded exponential polynomials is at most this \(L^1\) norm. Now \(\|h_m\|_2^2\le8/3\), \(|T_m'|\le m^2\) by \(|\sin(m\theta)|\le m\sin\theta\) on \([0,\pi]\), so the norm is at most \(2(m+1)\). For \(1\le m\le44\) also \(|T_m'(s)|^2\le m^2/(1-s^2)\). On each half interval split at \(1-m^{-2}\): the end costs at most \(m^2\), the interior at most \(2m^2\log m\) by \((1-s^2)^{-1}\le(1-s)^{-1}\). Thus \(\|h_m'\|_2^2\le2+2m^2(1+2\log m)\le2+22m^2\) and the multiplier norm is bounded by \(3\sqrt{m+1}\). For real \(x\), \(|J_m(x)|\le(|x|/2)^m/m!\): expand \(e^{ixu}\) under the probability weight proportional to \((1-u^2)^{m-1/2}du\) on \([-1,1]\); the even beta integrals reproduce the Bessel series divided by \((x/2)^m/m!\). The bounds prove absolute convergence in (7) on every finite time interval and justify passing the uniform tail through both limits in step 3. In particular the discarded sum costs at most
\[
 2\sum_{m=N+1}^{44}3\sqrt{m+1}|J_m(4z)|
 +\frac{4\cdot46(2z)^{45}}{45!\,[1-2z\cdot47/46^2]}.          \tag{8}
\]
The last denominator bounds the successive ratios starting at mode 45. All fully counted quantities in (7) are hopping derivatives at zero, even though (7) need not equal their Taylor polynomial at one.

⟨1⟩5. To evaluate (7), the term \([D_\lambda^n f](0)\) is the endpoint-phase sum of (6) multiplied by \(n!/4^n\). In particular the sum of the unsigned exact shape weights here is at most one. Reflection in both axes replaces each endpoint orbit by cosines, and exchanging axes symmetrises \(\cos(ak_1)\cos(bk_2)\) for \(a\ne b\). Recurrence \(T_{m+1}=2sT_m-T_{m-1}\) both generates the polynomial and bounds its sum of absolute coefficients by \(3^m\). Even \(m\) contribute to the real part and odd \(m\) to the imaginary part, with sign \((-1)^{\lfloor m/2\rfloor}\). These rules fix the hopping and Fourier signs without numerical differentiation.

## 4. Benchmark arithmetic and continuous time

The numerical table for this section follows the proofs, under **Checks and reproduction**. \(N=19\) in the final run. All times used by the verifier are rational.

⟨1⟩1. `count.cpp` walks recursively out to depth 19 with a mutable array of site visit counts. A partition of the visits is encoded by the product of the \(m\)-th primes over occupied sites of multiplicity \(m\), the empty product one. Removing the old factor and inserting the next is exact integer arithmetic. The first step is east and the first vertical step, if present, is north. These representatives have orbit size four while collinear, eight once a perpendicular step occurs, and one at length zero. The only possible stabiliser after the first step fixes the horizontal axis pointwise, and is destroyed by the first vertical step. The endpoint labels are the sorted absolute coordinates. The array fits the enclosing square of side 43; the product is at most \(2^{20}\) (each prime actually used is at most \(2^m\)); each bin count is at most \(4^{19}<2^{64}\). The 12 shards partition prefixes of length five; only shard zero records the shorter prefixes. The merged counts are checked to equal \(4^n\) at every depth in the merger and the verifier.

⟨1⟩2. `certify.py` contracts (6) by integer polynomial convolution to \(D=150\). On \(0\le z\le7/2\) set \(B_*=(49/8)w^2\), use the variable \((2z/7)^2\in[0,1]\), and normalise each cosine coefficient by the factor \(n!/4^n\) of §3. Coefficients rounded to the nearest multiple of \(1/P\), \(P=10^{36}\), and every Horner division rounded down, cost at most \(2(D+1)/P\) per coefficient. The Taylor error summed over endpoints for any one normalised moment is at most \(B_*^{D+1}/(D+1)!\). Use the Bessel series through its term with index 54 and round to denominator \(P\). For retained modes its unrounded error is at most \(d_J=2(7^{55}/55!)^2 7^N\), since the ratio after the first omitted term is at most \(49/56^2\). Absolute coefficient sum \(\le3^N\), \(|J_m|\le1\) (Fourier coefficient of a unit phase), and at most \((N+1)^2\) cosine coefficients give, *before* final array rounding, the error
\[
 2(N+1)3^N\left[d_J+P^{-1}+
 (1+d_J+P^{-1})\left(\frac{B_*^{D+1}}{(D+1)!}
              +\frac{2(N+1)^2(D+1)}P\right)\right]<10^{-11}.
\]
This inequality is checked as a rational. In (8) each resolved tail coefficient uses the same Bessel expansion plus \(P^{-1}+7^{m+110}/(55!(m+55)!)\) (alternating tail with decreasing terms), and \(3\sqrt{m+1}\) is rounded up. Call the resulting total analytic error \(e\). It bounds the torus-uniform function error, also the error of its integral.

⟨1⟩3. Store the real and imaginary cosine matrices rounded to denominator \(S_0=10^8\). For \(k_j=i\pi/G\), \(G=256\), the cosine table has denominator \(S_c=10^7\) and error at most \(1/S_c\). Indeed eight outward integer square-root half angles starting from \(-1\) bracket \(\cos(\pi/G)\) with denominator \(10^{65}\); the low rational is raised by the exact Chebyshev recurrence up to degree \(G\), with argument error times \(G^2\) checked below \(1/(2S_c)\). Reduce higher indices by symmetry and periodicity. With \(V\) the sum of absolute integer entries of each cosine matrix, add the following errors for each real component:
\[
 (N+1)^2/(2S_0)+(V/S_0)(2/S_c+1/S_c^2)+(N+2)/S_0 .
\]
These cover array rounding, the two cosine errors and the two floor divisions in separable matrix multiplication. A row of the first quotient has component errors below one integer unit; multiplication by the second cosine row sums at most \(N+1\) such errors since its absolute entries are at most \(S_c\) (the rounded table is in this range). Integer dot-product absolute sums and squared moduli fit signed 64 bits as verified by the guards. The sum of both component errors plus \(e\), rounded upward at \(S_0\), is a complex-disc radius. The integral is the single real \((0,0)\) cosine coefficient, with error \(e+1/(2S_0)\); the imaginary part has zero integral by checkerboard symmetry.

⟨1⟩4. A complex function with pure second derivatives bounded by \(b\) differs from its bilinear interpolant on a square of side \(s\) by at most \(bs^2/4\): in one coordinate the interpolation error is an integral against a one-sign Green kernel of mass at most \(s^2/8\); interpolate successively using convex weights. Thus for the global supremum add \((2z+4z^2)(22/(7G))^2/4\) to the largest grid modulus and its error. The lower bound tests that largest grid point. Symmetry covers the whole torus. An integer square root of the squared modulus adds at most \(1/S_0\) to the upper bound. Between time nodes spaced \(\Delta z=1/64\), interpolate the complex grid discs or the origin intervals and enlarge the radius by \((16+w^2)(\Delta z)^2/8\). These formulas provide continuous-time enclosures for the requested linear observables.

⟨1⟩5. For the squared supremum interpolate the two upper squared bounds on a time cell. For the lower chord test **one and the same** maximising grid point of the left approximate array at both endpoints, squaring its lower moduli. Decrease each lower and increase each upper by \(w^2(\Delta z)^2/4\), using the variance bound in §3 step 1 before taking the supremum. The pointwise uncertainty width is at most the larger of the two endpoint widths after this adjustment. Thus no assumption about motion of the maximiser, or monotonic decay, enters the horizon. Clipping to \([0,1]\) is optional. Square roots give continuous-time bounds on the unsquared supremum.

## 5. Late times

### 5.1 A radial Gaussian shift for the integrated beam

**Theorem.** At the benchmark put \(b=w/24,\ \gamma=wb/3,\ \eta=\gamma-4b^2=w^2/144\) and
\[
 C=e^{b^2/18}4^{4b^2}2^\gamma(1+3\gamma e^{-3/2}).
 \qquad \|g_t\|_{L^2(dk)}=\|M_t\delta_o\|_2\le
             \min(1,C(1+z)^{-\eta}).                            \tag{9}
\]
The same proof applies to any \(w>0\) with this choice when \(\gamma\le1\), or any \(b>0\) with \(0<\gamma-4b^2,\ \gamma\le1\).

⟨1⟩1. Fix the terminal \(z\). For \(r=|x|_\infty\le m=\lfloor3(z+1)\rfloor\) set \(f_x=b/(3+r)\), zero elsewhere. Move those finitely many integration lines from \(v_x\) to \(v_x-if_x\). The modulus of the new Gaussian weight is the old density times \(\exp(\sum f_x^2/2)\); its residual phase has modulus one. Positive time evolution on the shifted contour has generator \(-iH/J-w\operatorname{diag}f\). Intermediate contours are dissipative, so their evolutions have norm at most one by the squared-norm derivative. Bounded finite-rank complex perturbations are entire in each shifted parameter by Duhamel; Gaussian vertical sides vanish as their real parts tend to infinity. Apply the argument to scalar tests then dualise. The cost is at most \(e^{b^2/18}(1+m)^{4b^2}\): each shell of radius \(r>0\) contains \(8r\) sites and \(r/(r+3)^2\le1/(r+1)\), whose sum for \(1\le r\le m\) is at most \(\log(1+m)\).

⟨1⟩2. Write \(\psi(s)\) for this dissipative sample evolution from \(\delta_o\). For \(j=1,2\), either sign, \(\|e^{\pm X_j/2}\psi(s)\|\le e^{2\sinh(1/2)s}\). On an open finite square, conjugating the generator by the weight leaves the diagonal and transverse hopping unchanged. The Hermitian part of the changed hopping has norm at most \(2\sinh(1/2)\) (two shifts with coefficients of modulus \(\sinh(1/2)\)). Integrate the norm derivative. Taking expanding squares gives the inequality by Fatou; the bounded hopping path expansion converges on vectors from the origin and phases are contractions. The four half-spaces outside \(|x|_\infty\le3(s+1)\) consequently carry combined norm at most \(2e^{-3/2}e^{-s/3}\), since \(3/2-2\sinh(1/2)>1/3\). For example \(\sinh(1/2)\le(1/2)/(1-1/24)=12/23\) by its positive series.

⟨1⟩3. Inside that cone at time \(s\le z\), \(w f_x\ge a(s)=\gamma/(s+2)\). Use as comparison the time-dependent diagonal loss \(\max(wf_x,a(s))\); the homogeneous propagator from \(u\) to \(s\) has norm at most \(((2+u)/(2+s))^\gamma\). The true evolution solves its inhomogeneous equation with source \((a(s)-wf_x)_+\psi(s)\), bounded by \(a(s)\) times the outside norm. Variation of constants bounds \(\|\psi(z)\|\) by
\[
 (1+z/2)^{-\gamma}
 \left[1+2e^{-3/2}\int_0^z(1+s/2)^\gamma\frac{\gamma}{s+2}e^{-s/3}ds\right]
 \le(1+z/2)^{-\gamma}(1+3\gamma e^{-3/2}).
\]
Combine with step 1 and \(1+m\le4(1+z)\) to obtain (9). Plancherel identifies the two norms. The trivial ceiling one follows from contractivity.

⟨1⟩4. In particular every spatial matrix element of the mean wave, including the mean return amplitude, obeys (9). For any momentum aperture of Haar mass \(a>0\), its uniformly illuminated mean specular weight is at most \(C^2(1+z)^{-2\eta}/a\). For a normalised packet with bounded \(\hat\psi\), its coherent weight is bounded by the same numerator times \(\|\hat\psi\|_\infty^2\). Truncation of \(|\hat\psi|^2\in L^1\), using \(|g_t|\le1\) on the remainder, proves ordinary decay for every fixed packet. A fixed aperture has an effective width-0.01 tail once \(1+z\ge (100 C^2/a)^{1/(2\eta)}\). Finite Taylor/simplex bounds before this explicit horizon are effective, albeit prohibitively costly. No shrinking-aperture limit is taken in (9).

### 5.2 Uniformity in the incoming momentum in time mean square

**Theorem.** In dimensionless energy let \(A_k\) be the spectral probability from §3 step 1 at the benchmark. Define
\[
 d_*=w/17,\qquad \delta=\frac{8}{340}\left(\frac{d_*}{4\pi}\right)^4,\qquad r_*=1-\delta .
\]
For \(s\ge1\), \(K(y)=(\sin(y/2)/(y/2))^2\), one has
\[
 \sup_{k,E}\int K(s(E'-E))A_k(dE')\le 2 r_*^{\lfloor\log_2 s\rfloor},\qquad
 \sup_k\frac1s\int_0^s|g_{u/J}(k)|^2du
       \le4r_*^{\lfloor\log_2(2s)\rfloor}.                      \tag{10}
\]
The rates are weak but effective. Every individual plane-wave spectral measure is atomless.

⟨1⟩1. For a side \(L=\lceil16s\rceil\) torus with twist \(k\) in the anchored generator, let \(A_{k,L}\) denote the corresponding averaged probability. The torus Gaussian mean is independent of the centred field and contributes the scalar \(wL^{-2}\sum v_x\); the variance of this scalar is \(w^2/L^2\). Hence \(A_{k,L}\) is a convolution with that Gaussian. For \(|u|\le s\) the torus and plane characteristic functions differ by at most \(2(4s)^L/L!\le2(3/4)^{16s}\). Indeed hopping terms through \(L-1\) coincide by §3 step 3. The integral Duhamel remainder after \(L-1\) insertions leaves one exact unitary and \(L\) bounded hoppings of norm at most four, giving \((4s)^L/L!\) in each model. The factorial bound uses \(L!\ge(L/e)^L\) and \(e<3\). The Fourier representation of \(K\) as the characteristic function of the triangular probability density \((1-|u|)_+\) transfers this *same* absolute error to the integrals of \(K(s(E'-E))\) and \(K(s(E'-E)/2)\), uniformly in \(E,k\).

⟨1⟩2. For \(Y=x+G\), \(G\) centred normal of standard deviation \(d=sw/L\in[d_*,1]\), the following strict relative loss holds uniformly in \(x\):
\[
 \mathbb E K(Y)\le(1-\delta)\mathbb E K(Y/2).
\]
Indeed \(K(y/2)-K(y)=16\sin^4(y/4)/y^2\) with its continuous value at zero. In \([x-d,x+d]\) a set of length at least \(d\) has distance at least \(d/2\) from \(4\pi\mathbb Z\), since at most one excluded interval of length \(d\) intersects it. There \(|\sin(y/4)|\ge d/(4\pi)\), \(y^2\le2(1+x^2)\), and the Gaussian density exceeds \(1/(5d)\). Thus the mean difference is at least \(8(d_*/(4\pi))^4/[5(1+x^2)]\). Meanwhile \((1+y^2)K(y/2)\le17\) and \(1+x^2\le2(1+y^2)(1+G^2)\), so \(\mathbb E K(Y/2)\le68/(1+x^2)\). Dividing gives the stated constant. The inequality may be integrated over any distribution of centres \(x\), hence applies to \(A_{k,L}\).

⟨1⟩3. Let \(m(s)\) denote the supremum on the left of (10). Steps 1–2 yield \(m(s)\le r_* m(s/2)+4(3/4)^{16s}\). Start at \(s_0\in[1,2)\) with \(m(s_0)\le1\), iterate to \(s=2^n s_0\). After dividing by \(r_*^n\) the total error is at most \(4\sum_{j\ge1}2^j 64^{-2^j}<1\), using \(r_*\ge1/2\), \((3/4)^{16}<1/64\) and \(2^j\ge j\). This proves the first inequality and excludes every atom since \(K(0)=1\). Integrate its left hand test at scale \(2s\) against a second independent energy of law \(A_k\). The result is \((2s)^{-1}\int_{-2s}^{2s}(1-|u|/(2s))|g_{u/J}(k)|^2du\), at least \((2s)^{-1}\int_0^s |g_{u/J}(k)|^2du\). This proves the second claim. The supremum is outside the time integral. In particular the portion of such a time window above any fixed beam weight tends uniformly to zero. This argument uses the Gaussian scalar on a torus at *successive resolutions*, not an energy-density bound deduced from the integrated density of states.

### 5.3 Individual momenta, absolute-path obstruction and stronger disorder

⟨1⟩1. The same torus gives an instantaneous benchmark ceiling with a nonzero limiting value. For any integer \(L\ge3\), \(v>0\), set
\[
 A_L=2L(L+1),\qquad
 b_L=4e^{2z\sinh v-Lv}
 \left(\frac{L+1}{1-e^{-v}}+\frac{e^{-v}}{(1-e^{-v})^2}\right).
\]
Then
\[
 \sup_k|g_t(k)|\le
 \min\{1,e^{-w^2 z^2/(2L^2)}+2(2 A_L b_L+b_L^2)\}.
\]
In particular \(\limsup_{z\to\infty}\sup_k|g_t(k)|\le e^{-w^2/8}\). To prove this introduce two real hopping coefficients \(\lambda_1,\lambda_2\) in §3. The two clean hopping operators are commuting sums of shifts. Each Trotter product has joint frequencies \((2zs_1,2zs_2)\), \(|s_i|\le1\). Apply (7) in the two coordinates. The product of multiplier norms bounds each term, by the tensor product of its convolution kernels. Terms of degrees below \(L\) in both coordinates agree between torus and plane: in each coordinate the total number of hops is below \(L\), so two different visited sites cannot alias. For the absolute norm sum of modes below \(L\) in one coordinate use \(4\sum_{m<L}(m+1)=A_L\). For modes \(m\ge L\), Cauchy's formula on \(|u|=e^v\) for \(\exp(z(u-u^{-1}))\) gives \(|J_m(2z)|\le e^{2z\sinh v-mv}\); geometric summation gives \(b_L\). The discarded product terms in either model cost at most \(2 A_L b_L+b_L^2\). The torus characteristic function has modulus at most \(e^{-w^2z^2/(2L^2)}\) by the independent mean. For each \(c>2\), choose \(v>0\) sufficiently small that \(2\sinh v<cv\), then \(L=\lceil cz\rceil\) for large \(z\). The errors vanish exponentially times a polynomial. Taking \(c\downarrow2\) gives the claimed limsup. The infimum of the displayed explicit finite-\(z\) bounds can be used without choosing an asymptotic velocity.

⟨1⟩2. There is also a uniform **decaying** envelope if \(w>4\sqrt{\pi/2}\). In physical units take
\[
 d_b=\min\{1/4,(w/4-\sqrt{\pi/2})/6\},\qquad
 |g_t(k)|\le\min\left(1,\frac{e^{d_b^2/2-d_b\sigma|t|}}
 {1-4(\sqrt{\pi/2}+3d_b)/w}\right).                           \tag{11}
\]
For actual dwell times \(s_j\) a revisit gives a nonnegative cross term, so a walk weight is bounded by the convolution \(\phi^{*(n+1)}(|t|)\), \(\phi(s)=e^{-\sigma^2s^2/2}1_{s\ge0}\). Exponential tilting by \(d_b\sigma\) multiplies the convolution by \(e^{d_b\sigma|t|}\). The tilted single factor has sup norm \(e^{d_b^2/2}\) and integral at most \((\sqrt{\pi/2}+3d_b)/\sigma\). Indeed the derivative of \(\int_0^\infty e^{-u^2/2+du}du\) on \([0,1/4]\) is bounded by \(e^{1/16}\int_0^\infty u e^{-u^2/4}du<3\). Bound a convolution by one sup norm times \(n\) integral norms and sum \((4J)^n\); the denominator in (11) is positive by construction.

⟨1⟩3. In the opposite direction keep only the walks stepping east or north and sum **magnitudes**. They never revisit a site, so the lower bound on the absolute majorant is exactly the sum of \((2J)^n\phi^{*(n+1)}\) from this family. Writing \(\widehat\phi(b)=\int_0^\infty e^{-bs}\phi(s)ds\), Tonelli gives for this subfamily
\[
 \int_0^\infty e^{-bt}\sum_{n\ge0}(2J)^n\phi^{*(n+1)}(t)dt
 =\widehat\phi(b)\sum_{n\ge0}(2J\widehat\phi(b))^n.             \tag{12}
\]
It diverges whenever \(2J\widehat\phi(b)\ge1\). At the benchmark take \(b=\sigma(\sqrt{\pi/2}-w/2)/2>0\). Using \(e^{-bs}\ge1-bs\) gives an integral at least \((\sqrt{\pi/2}-b/\sigma)/\sigma>1/(2J)\). This even rules out a polynomial-in-time bound on the absolute majorant. It leaves cancellations between paths and between hopping orders available. The improvement in §3 resums signed hopping derivatives.

⟨1⟩4. One-site Wegner averaging (`in-wegner`, or the diagonal spectral averaging used in `d-structure`) gives a further check: the origin spectral density has mass one and height at most \(M/\sigma\). Plancherel bounds \(\int_{\mathbb R}|\int g_t(k)dk|^2dt\le2\pi M/\sigma\). Marginal control in energy alone cannot establish pointwise decay of the multiplier: even an energy measure averaged over \(k\) with a smooth density can be a family of point masses at energies depending on \(k\) (e.g. use a measurable Gaussian quantile on a uniform torus coordinate). The positive-height resolvent balls of REPORT51/REVIEW51 control a different limit: their diameter bound has \(b^{-3}(1+b/(8J))^{-2(n-1)}\) at imaginary part \(b>0\). At fixed depth this degenerates as \(b\downarrow0\); it provides no strip for the real-energy boundary value. The erfcx/channel resolvent in `x-ch-laplace` (a),(b) likewise supplies a finite-time approximation or a positive-height formula. Neither is used as a continuation across the spectrum.

## 6. The plateau and the two peaks

**Theorem.** For the zero fibre, take the ordinary **time window** before evaluating the limit in \(L^2(dk)\). There is a self-adjoint positive-semidefinite bistochastic contraction \(B_\infty\) with \(T^{-1}\int_0^T B_t(0)dt\to B_\infty\) strongly. For any \(f\in L^2(dk)\),
\[
 \langle f,B_\infty f\rangle\ \ge\ \left|\int f\right|^2+
        \frac{|\int\epsilon f|^2}{4J^2+\sigma^2}.                \tag{13}
\]
In particular a uniform input in a bin \(D\) of positive Haar measure has plateau probability of detection in the same bin at least
\( |D|+|\int_D\epsilon|^2/[(4J^2+\sigma^2)|D|]\).

⟨1⟩1. Complete bounded covariant random operators in the norm \(\|X\|_{\rm tr}^2=\mathbb E\|X\delta_o\|^2\), identifying zero norm; this is the trace-per-site Hilbert space used by `k-moment` (a). The trace is tracial: expanding \(\mathbb E(XY)(o,o)\), translating each summand by minus its intermediate site, and exchanging scalar factors gives \(\mathbb E(YX)(o,o)\); absolute summability follows by row/column Cauchy–Schwarz. Thus conjugation by the sample \(U_t\) is unitary for this norm. Strong continuity on bounded operators follows from strong continuity of the sample group on \(\delta_o\) and \(X\delta_o\), dominated by \(4\|X\|^2\) for the squared difference. Extend by density. Deterministic Fourier multipliers embed isometrically by \(If=D(0,f)\) (initially bounded \(f\)), and compression by \(I^*\) on bounded random operators takes the disorder expectation as Fourier multiplier. This follows by the trace pairing with every bounded multiplier, or directly from the expected column. Consequently \(B_t(0)=I^*\mathcal U_t I\) on \(L^2\). For the spectral resolution of the unitary group the averaging factor converges to the indicator of frequency zero, bounded by one; dominated convergence in each vector's spectral probability proves strong convergence to the orthogonal projection \(Q\) on invariants before compression. The compression is \(B_\infty=I^*QI\). Positivity in the order sense and both normalisations pass from the Markov averages (positive cone closed in \(L^2\), self-adjoint limit and fixed one). Bounded real inputs are bounded in order between scalar constants. The time-averaged joint laws on the compact momentum torus squared converge weakly: product tests converge by the compression formula and finite sums of continuous product tests uniformly approximate continuous tests. The limiting probability has both Haar marginals and hence a conditional Markov kernel defined Haar-almost everywhere.

⟨1⟩2. The invariants include the identity and the sample \(H\), the latter obtained as a tracial-norm limit of its bounded spectral clippings by integrability of the site second moment. They are orthogonal with squared norms one and \(4J^2+\sigma^2\). Against \(If\) the pairings are \(\int f\) and \(\int\epsilon f\), since the onsite mean vanishes. Bessel's inequality inside the range of \(Q\) proves (13). This forward-bin inequality survives continuous spectrum. It gives a strict excess over the Haar-bin probability whenever the energy integral over the bin is nonzero.

⟨1⟩3. On a periodic square of side at least three, with \(N\) sites and normalised momentum kets, ordinary-window dephasing gives the density with respect to the discrete Haar probability
\[
 P_\infty(k|p)=N\,\mathbb E\sum_j |\hat u_j(k)|^2|\hat u_j(p)|^2.            \tag{14}
\]
Here the finite Fourier transform on eigenvectors is unitary. Degeneracies have probability zero: the discriminant polynomial is nonzero on widely separated site energies by the bound \(4J\) on hopping, hence its zero set has Lebesgue measure zero by successive one-variable polynomial integration. The time factors for distinct eigenvalues average to zero; real normalised eigenvectors have equal weights at \(\pm k\). Thus the forward and reversed densities agree in (14). The formula is a Gram kernel and \(P_\infty(k|p)^2\le P_\infty(k|k)P_\infty(p|p)\). Taking a single momentum bin in the finite version of (13) (normalised expected trace, same two invariants) gives
\[
 P_\infty(-k|k)=P_\infty(k|k)\ \ge\ 1+\epsilon(k)^2/(4J^2+\sigma^2).          \tag{15}
\]
This compares to Haar density one, the column average. It does not assert that every column has its maximum there, a factor two, or a peak width. At \(J=0\) equality with one occurs throughout. The finite-torus instantaneous channel has the same limit in ordinary time by `ko-inner` (b) at \(\nu=0\) in finite dimension; (14) only needs the elementary window argument.

⟨1⟩4. In infinite volume `d-structure` (a) is an atomic pinching for trace-class inputs, in matrix elements. A plane wave or nonzero translation-invariant multiplier is outside that input space. In general the limit in step 1 projects onto invariants in a different Hilbert space, and even the identity always survives. Under a.s. pure-point type the two descriptions do agree on bounded multipliers when the atomic formula is extended by the sample pinching: on a sample eigenvector of energy \(E\) the window applied to \(X\) converges in vector norm to \(\mathsf P_{\{E\}}X\) on that vector, by spectral integration of the other energy. Finite combinations are dense and the averages and pinching have norm at most \(\|X\|\), so convergence holds on \(\delta_o\), and in mean squared column norm by domination. For \(w\ge11.85\), `d-structure` (c),(2) bounds the expected absolute four-index atomic moments by \(\min(1,\sqrt{\mathcal U}e^{-\theta n/4})\) at diameter \(n>0\), with the explicit positive constants of that node. With one index fixed there are at most \((2n+1)^6\) triples at each diameter. Consequently
\[
 P_\infty(k|p)=\sum_{y,u,v}m(o,y,u,v)e^{iky+ip(u-v)}
\]
is absolutely convergent and continuous. This is obtained by inserting \(X=D(0,f)\) in the pinching. The full symmetry of \(m\) from `d-structure` gives invariance under \(p\mapsto-p\) by swapping \(u,v\); joint inversion gives the independent output sign symmetry too. Shrink the common bin in (13) to \(k\), divide the quadratic form by the squared bin measure, and use continuity. This proves (15) on the plane in the stated range. Positive semidefiniteness also gives the Gram inequality by testing two shrinking bins. Under pure-point type alone, evenness for bounded detectors follows directly from real simple eigenvectors, \(\langle u_j,D(0,f)u_j\rangle=\int f|\hat u_j|^2\); no pointwise density is implied. At the benchmark the bin bound is unconditional. Neither `d-structure` nor the Hilbert–Schmidt weak limit of `ko-inner` justifies evaluating a limit at a single exceptional fibre or interchanging the finite-volume and infinite-window limits. At finite times a reversed-point lower bound of one for the scattered density already fails in the zero-hopping example (and at time zero with hopping).

## 7. Stochastic integral on the one-particle space

⟨1⟩1. On a finite torus let \(Z_x(s)\) be independent unit Brownian bridges on \([0,1]\). In `in-ko` (3) take \(D_x=|x\rangle\langle x|\) and replace time by \(-t\); \(\sum_xD_x^2=I\). The drift in the ordered exponential is \(itJA-BI\), with \(B=\sigma^2t^2/2\), and the bridge coupling can be taken as \(-\sigma t\) by symmetry. Its twisted plane-wave matrix element after bridge expectation gives \(g_{t,L}(k)\): use the normalised constant wave in the gauge which puts phases \(e^{ike}\) on hops. A single bridge realisation still mixes momenta. Equivalently Fourier-sum the rooted bridge amplitude, averaging before passing to the plane. This prescription avoids interpreting an infinite unbounded diagonal bridge as a bounded operator on the plane.

⟨1⟩2. Expand only in hopping. For a history with visits \(x_j\) during \([s_j,s_{j+1}]\), the stochastic diagonal factor is
\[
 e^{-B}\exp\!\left[-\sigma t\sum_j(Z_{x_j}(s_{j+1})-Z_{x_j}(s_j))\right].
\]
Indeed on each constant-site segment the scalar Itô solution supplies the quadratic-variation correction \(-B(s_{j+1}-s_j)\), equivalently already included in the ordered-exponential drift. There is only one such correction. The sum of increments is centred Gaussian of variance \(1-\sum_xL_x^2\): disjoint Brownian increments at a given site contribute the total time there, and subtracting the linear endpoint of its bridge subtracts its squared total time. The sites are independent. Thus the mean factor is \(e^{-B\sum L_x^2}\). Multiplying by the endpoint phase and \((iJt)^n\) gives precisely §3 step 2. Integrals, expectation and sums interchange because the sum of *expected absolute* hopping contributions is at most \(e^{4z}\). Each fixed order stabilises as the torus grows. This also verifies the lattice specialisation of the bridge formula directly against the static Gaussian average.

⟨1⟩3. To mark fluctuation pairs, multiply the bridge term in the **ordered exponential**, keeping its deterministic drift fixed, by \(\alpha\). After bridge expectation the last factor becomes \(e^{-B}\exp[\alpha^2B(1-\sum L_x^2)]\). Its series in \(\alpha^2\) is entire after summing paths, locally uniformly. At \(\alpha=1\) discarding pair orders greater than \(D\) has uniform modulus error at most \(e^{4z-B}\sum_{j>D}B^j/j!\). This is an explicit convergence proof for this one-particle expansion. For real \(0\le\alpha\le1\) the entire resummed quantity is exactly \(e^{-(1-\alpha^2)B}g_t(k;\alpha\sigma)\), by evaluating each path. It is contractive, but the damping prefactor equals one at the physical endpoint \(\alpha=1\). At \(\alpha=0\) it is the clean phase times \(e^{-B}\). Inferring the same Gaussian envelope for the full series discards the compensating positive variance. The pair series supplies no benchmark uniform-in-\(k\) decaying tail from this majorant. The interpolation and projected inner limits of `ko-inner` concern the *two*-leg channel.

## Checks and reproduction

### Certified benchmark values

All endpoints below are outward bounds on the **infinite lattice**. The first pair encloses an amplitude in modulus, before squaring. The last pair encloses the real mean return amplitude.

| \(J\lvert t\rvert\) | Lower \(\max\lvert g\rvert\) | Upper \(\max\lvert g\rvert\) | Lower return | Upper return |
|---:|---:|---:|---:|---:|
| 1/2 | 0.65813505 | 0.65822020 | 0.25294323 | 0.25294325 |
| 1 | 0.39819066 | 0.39842625 | −0.02232700 | −0.02232698 |
| 3/2 | 0.22818109 | 0.22864258 | 0.02190788 | 0.02190796 |
| 2 | 0.12689128 | 0.12766865 | −0.00645457 | −0.00643987 |
| 5/2 | 0.06816179 | 0.07017450 | 0.00284369 | 0.00371703 |
| 3 | 0.02663169 | 0.04892110 | −0.01139823 | 0.00929971 |
| 27/8 | 0 | 0.09424665 | −0.07066877 | 0.07093041 |
| 7/2 | 0 | 0.14443740 | −0.12463663 | 0.12543123 |

At \(k=(\pi/2,0)\) and positive times \(Jt=1,2,5/2\), three **certified discs** (centre and radius) are respectively \((-0.20539886+0.12153697i,0.00000475)\), \((0.02481416-0.04179017i,0.00001188)\) and \((0.02069193+0.00818987i,0.00044115)\). Here “disc” refers to a deterministic enclosure. The 225 time nodes and 45 symmetry representatives of the \(\pi/8\) grid are in [grid.csv](scratch53/grid.csv); [curve.csv](scratch53/curve.csv) gives the supremum and return at the same nodes. Counts and trig reconstruction are independent of any finite-patch sampling.

For every real \(z\) in each row of [beam_cells.csv](scratch53/beam_cells.csv), linearly interpolate the two lower and two upper entries at the cell fraction and divide by \(10^8\). All cells through \(z=27/8\) have width at most 0.00953325. The next cell, through \(217/64\), has a verified width ceiling 0.01040610, and its upper endpoint exceeds 0.01 even after clipping. The continuous upper polygon itself is below 0.01 on \([71/32,27/8]\). This interval of low beam weight does not certify anything about later revivals.

### Sampled illustration

![Sampled scattered momentum density at three times on a 48 by 48 torus](scratch53/sample.png)

**Figure 1 (NUMERICS).** The two axes span one reciprocal period; the marked circles identify the incoming \(p=2\pi(9,5)/48\) and its reverse. Pixel values are \(48^2\) times bin probability after subtracting the estimated coherent mass from the incoming bin. The common colour scale saturates at Haar density four. The omitted forward mass and representative *total* bin densities are given below. All rows use the same fields.

| \(Jt\) | Coherent mass estimate ± one jackknife SE | Total forward density | Reverse density | Density at \(2\pi(6,12)/48\) |
|---:|---:|---:|---:|---:|
| 0.5 | 0.350090 ± 0.000832 | 807.309 | 0.850 | 0.765 |
| 2 | 0.002400 ± 0.000136 | 7.167 | 2.873 | 1.275 |
| 8 | 0.0000012 ± 0.0000093 | 2.198 | 3.301 | 1.426 |

For \(n=160\) independent fields and forward sample amplitudes \(a_i\), the mass estimate is \((|\sum a_i|^2-\sum|a_i|^2)/(n(n-1))\). Cross terms average to the squared mean, which removes the usual finite-sample upward bias. Its sampling error can exceed the mass itself. Propagation uses a sparse periodic Hamiltonian in double precision followed by a unitary FFT. The norm is checked to \(10^{-10}\). These data concern the finite torus at the three stated times; they do not establish an infinite-plane peak or its onset time.

## What failed and what is there instead

- The midpoint gauge needs its reciprocal-period boundary condition. The identity belongs to a bounded-operator fibre; it is not a Hilbert–Schmidt vector on the full plane. Complete positivity couples separated momentum legs through the Gram kernel (2).
- The uniform box shift in the brief pays area for a time-proportional radius. The radial shift (9) pays only a logarithmic squared norm and accumulates logarithmic damping along a cone. It bounds a launched column, which controls an integral over momentum. Passing to the norm of the Fourier multiplier would require controlling concentrations on shrinking momentum sets. The torus shift separately yields (10) and the nonzero pointwise ceiling in §5.3.
- The positive directed-path subfamily in §5.3 grows too fast for an absolute walk certificate even though the physical evolution is contractive. Analyticity of the **density of states** alone concerns the momentum integral. The abstract of Kaminaga, Krishna and Nakamura places its local DOS analyticity theorem at large disorder. I used no literature strip estimate for the plane-wave measure. [Kaminaga, Krishna and Nakamura, abstract](https://arxiv.org/abs/1205.0077)
- The total forward peak includes a coherent point mass at finite time. Time reversal gives reciprocity, and a plateau Gram argument gives (15) with its stated hypotheses. Neither symmetry is a finite-time peak-height theorem. At the benchmark the unconditional statement is the bin inequality (13). A full kernel certificate includes two-leg correlations, for which the one-path decay arguments do not close.
- I read the project's `LIT_fourier.md` and the bridge derivation and fluctuation discussion on pp. 2–4 of the local arXiv v1 PDF of Kurečić–Osborne, including (19)–(26). The convergence and radius in §7 step 3 are derived here for the site projectors. No peak contrast from a continuum or kinetic-limit paper is used. [Kurečić and Osborne, arXiv v1](https://arxiv.org/abs/1809.04341v1)

## What to do next

**ESTIMATE (subjective).** I would test a signed return/resolvent expansion for the coherent propagator first. It needs a bound on the real-time remainder uniform in momentum, or quantitative absolute continuity of the plane-wave spectral measure with uniform translation modulus. For example, an explicit bound \(\sup_k\|a_k(\cdot+s)-a_k\|_1\le m(|s|)\to0\) for spectral densities in physical energy would give \(2\sup_k|g_t(k)|\le m(\pi/|t|)\) by a half-period energy shift. My odds are 0.25 for an effective decaying supremum bound at 2.309 in a follow-up campaign, 0.10 for an *evaluated* width-0.01 all-time supremum curve, and below 0.05 for an all-time resolved momentum kernel at that width in the same effort. For a bounded, computably specified fixed aperture the effective all-time reduction already follows from (9) and finite-time quadrature; my odds are 0.5 of making its late-time cutoff computationally useful in a follow-up. No infinite-time supremum curve is inferred from the small finite-time beam values.


## Reproduction

From the project root run

```sh
bash theory/large_t/scratch53/reproduce.sh
```

The exact count can be skipped on replay using the archived [counts.txt](scratch53/counts.txt), SHA-256 `3c5bf28bf176734b8ecd8e010ab71be67e786a9899cc8d9330e395b11abc39e0`. From `theory/large_t/scratch53/`, the independent stages are

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 certify.py > certify.out
nice -n 10 python3 check.py > check.out
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 sample.py > sample.out
```

- [build_counts.sh](scratch53/build_counts.sh) compiles [count.cpp](scratch53/count.cpp) with C++17 and executes 12 disjoint prefix shards on at most four cores. The wrapper runs it at niceness 10. [certify.py](scratch53/certify.py) uses Python integers, rational arithmetic, integer square roots and range-checked NumPy integer products. The CSV numerical columns other than time and angular indices have unit \(10^{-8}\).
- [check.py](scratch53/check.py) independently enumerates every unsymmetrised walk up to length seven, with a fresh site histogram on each walk, and checks all 21,845 contributions after aggregation against the archived counts. It audits the cell widths and verifies \(\eta=5331481/144000000\) and \(C\le1.164816\) by rational Taylor bounds. The table and complex discs can be compared to [check.out](scratch53/check.out).
- [sample.py](scratch53/sample.py) uses NumPy 1.26.4's default PCG64 generator, seed 530240, SciPy 1.11.4 sparse matrix exponentiation and Pillow 10.2.0. [sample.npz](scratch53/sample.npz) contains each sampled momentum probability grid, forward amplitudes, selected individual bin outputs, the mean grids, dimensions, times and seed. [sample.out](scratch53/sample.out) gives the unrounded sampled estimates. The PNG and NPZ contain sampled data only.
