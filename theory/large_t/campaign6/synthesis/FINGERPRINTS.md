# Spectral fingerprints on the Gaussian magnetic plane

Working chapter, unrefereed. This does not change the result graph or the status of any prior claim.

## Executive summary

* **Derived here, unrefereed.** Lemma 1 and Theorem 2 prove existence and strict positivity on every finite support at **every real energy**. The raw density entries are Hölder with exponent \(49/40000\) uniformly in both sites. The proof does not differentiate the infinite-volume density.
* **Derived here, unrefereed.** Theorem 4 gives four fixed positive trace-one probes with least singular value at least \(567/1000\) on an open product in the actual windows. The positive central and outer sets have mean site mass greater than \(1/100\) and \(23/100\). Theorem 5 exploits the clean gap for prescribed centres. The positive outer exceptions to its scalar-density corollary have mean mass below \(1/300\).
* **Conditional.** Inequality (11) of Theorem 7 suffices at the two proposed positive centres. It is optimal given only the first two moments of the two infinite-support clean laws. The location of the transitions, that estimate there and the identification of the spectral functionals with escaping-state marks are missing independently.
* **Refuted with scope.** Even on the actual plane this two-moment test cannot cover a whole neighbourhood of zero for fixed outer energy. Proposition 8 bounds the signal at the offsets used in the fixed-width analytic argument as width vanishes. Proposition 9 refutes passage from positive-width injectivity to pointwise separation for auxiliary covariant measures.
* **Open.** Independence for every pair in the windows and at the unknown exceptional energies. No Hamiltonian counterexample is given.

## Scope

We examine the deterministic mean local spectra in the proposed rank law. Identifying them with coefficients of a dynamical or plateau limit is a separate problem. Put
\[
 C=K_{\phi,0}=-A_\phi,\quad K=K(V)=C+\lambda V,\quad V=\operatorname{diag}(v_x),\quad
 q_x=\lambda v_x,\quad \phi=2\pi/3,\quad\lambda=1/5,
 \qquad W=1/(\lambda\sqrt{2\pi}),\quad g(q)=W e^{-q^2/(2\lambda^2)}.
\]
Here \(v_x\) are independent standard real Gaussians on the plane. The forward horizontal and vertical entries of \(C\) are \(-1,-e^{i\phi x_1}\). For a Borel set \(I\), write \(\mathsf P_I=\mathbf1_I(K)\), \(\omega_{xy}(I)=\langle x|\mathsf P_I|y\rangle\), \(\mu_x=\omega_{xx}\). The trace per site is \(\mathcal T(F)=\mathbb E\langle o|F|o\rangle\) on bounded covariant families, with magnetic translations \(|j\rangle\mapsto e^{i\phi a_1 j_2}|j+a\rangle\). For a finite matrix \(B\) extended by zero use
\[
 m_B(I)=\mathbb E\operatorname{Tr}(B\mathsf P_I),\qquad
 m=m_{P_o},\qquad P_o=|o\rangle\langle o|.
\]
Write \(S_{xy}(E)\) for the density of \(\mathbb E\omega_{xy}\) once constructed and \(n=S_{oo}\). Kernels act on finite vectors unless boundedness is stated. Let \(\Gamma|x\rangle=(-1)^{x_1+x_2}|x\rangle\). In this static chapter \(u,v\) denote positive energy centres with \(0<u<v\). Write
\[
 b=2+\sqrt3,\quad d=(1+\sqrt3)/2,\quad
 I_c=(0,d-.003],\qquad I_o=[d+.003,b].
\]
These are the positive parts of the windows from mk-third, REVIEW58 A10, with the central window bisected at zero. The order of limits is infinite volume first. No sample spectral type is assumed. The interval upper bound from me-spectral, REVIEW58 A1, does not by itself give a continuous representative or strict lower bound. The arguments below develop the contour and block shifts suggested by the unrecorded REPORT60 §§4, 12A and REPORT59 §8C independently of their status.

## 1. Spectral regularity

**Lemma 1.** The mean entries have continuous densities on the entire real line. The matrices on finite sets are positive semidefinite and
\[
 |S_{xy}(E)|\le n(E)\le W,\quad
 S_{xy}(E)=e^{i\phi y_1(x_2-y_2)}S_{x-y,o}(E),\quad
 S(-E)=\Gamma S(E)\Gamma .
\]
There is a uniform Hölder estimate, even when both sites move. Set
\[
 \kappa=49/40000,\qquad a=7/2000,\qquad C_{\rm reg}=2^{22}a^{-2}.
\]
Then
\[
 |S_{xy}(E)-S_{xy}(E')|\le 10^4 C_{\rm reg} |E-E'|^\kappa,
 \qquad |S_{xy}(E)|\le 10C_{\rm reg}(1+|x-y|_1)^{-\kappa}.               \tag{1}
\]

⟨1⟩1. The real multiplication operator on its maximal domain is self-adjoint and the hopping bounded, of norm \(1+\sqrt3\) by me-certificate, REVIEW58 A4. Resolvent entries are measurable by open exhaustion (me-spectral, REVIEW58 A1), hence so are spectral measures by spectral calculus and monotone approximation. On every partition of a Borel set projection positivity bounds the absolute entry on each part by the arithmetic mean of the two diagonal masses. Thus the entry measures have variation at most one. A1 gives equal mean site laws and \(m\le W\,dE\).

⟨2⟩1. On a finite open restriction the bound \(W\,dE\) applies at every site too. Schur elimination at that site gives a diagonal resolvent \((q_j-\zeta)^{-1}\), with \(\Im\zeta\ge\eta>0\) independent of \(q_j\) at \(z=E+i\eta\). Gaussian integration of the imaginary part divided by \(\pi\) costs at most \(W\) by the Poisson kernel. Testing on nonnegative continuous functions of compact support and using bounded convergence in the site measure proves domination. The finite densities are smooth by convolution with the independent Gaussian arithmetic mean of all site energies, which translates the spectrum while fixing the deviations.

⟨2⟩2. It suffices to treat the two sites \(o,x\), by magnetic covariance from A1. Choose \(x'\) of even parity at distance at most one from \(x\). Put \(r_j=\min(|j|_1,|j-x'|_1)\), \(Y_N=\{r_j\le N\}\) for integer \(N\ge16\). Every edge changes \(r\) by one since the centres have equal parity. At positive radius \(k\) there are at most \(8k\) sites and at radius zero at most two. Let \(G_N\) be the resolvent of the open restriction to \(Y_N\) and \(S^N\) its mean density. Write \(G=(K-z)^{-1}\).

⟨1⟩2. In comparing \(G_N\) with \(G\) or \(G_{2N}\), shift each \(q_j\) in \(Y_N\) down by \(i a/(4+r_j)\). For all intermediate contours, both denominators have imaginary part at most \(-\eta I\) and are closed on their original domains. They and their adjoints have norm lower bound \(\eta\), giving closed dense range and inverse bound \(1/\eta\). Holomorphy follows from the inverse series for bounded perturbations. At fixed height the vertical sides of finite successive rectangle deformations vanish by Gaussian decay. Finite-rank update gives measurability and absolute integrability permits Fubini. The cost in absolute densities is
\[
 \exp\left(\frac{a^2}{2\lambda^2}
       \left[2/16+\sum_{k=1}^N8k/(4+k)^2\right]\right)
 \le2(N+1)^{\kappa},
\]
using \(k/(4+k)^2\le\log(1+1/k)\) and \(4a^2/\lambda^2=\kappa\).

⟨1⟩3. Put \(D_j=\eta+a\mathbf1_{Y_N}(j)/(4+r_j)\), \(f_j=(4+\min(r_j,N))^\kappa\). Each shifted inverse \(\mathcal G\) satisfies
\[
 \|D^{1/2}f^{\pm1}\mathcal G f^{\mp1}D^{1/2}\|\le32 .
\]

⟨2⟩1. Invert this product. Its factors preserve the multiplication domain for fixed \(N,\eta\). The imaginary part is \(-I\) plus a hopping correction supported inside \(Y_N\). For the positive exponent, the correction in row of radius \(k+1\) and adjacent column of radius \(k\) is the original entry times \(-i\sinh(\kappa\log((L+1)/L))/\sqrt{D_kD_{k+1}}\), with \(L=4+k\) and shell values of \(D\). The reverse is its adjoint, and the negative exponent reverses the correction. Remove the diagonal unitary \((-i)^{r_j}\) and diagonal contractions \(\sqrt{a/((4+r_j)D_j)}\) on the diamond union. The remaining matrix is the compressed hopping with edge multipliers
\[
 \frac{\sqrt{L(L+1)}}a\sinh(\kappa\log((L+1)/L))
        \in(\kappa/a)[1-1/160,1+1/160].
\]
Indeed \(\log(1+1/L)\ge1/(L+1/2)\) by Jensen, and \(t\le\sinh t\), \(\sinh(\kappa t)\le\kappa\sinh t\) for \(t\ge0\). The resulting upper ratio is \(\sqrt{1+1/(4L(L+1))}\le1+1/160\) and the lower its reciprocal.

⟨2⟩2. The correction norm is at most \((7/20)(1+\sqrt3+4/160)<31/32\) by compression and the error row and column sums. The inverse estimate follows by the negative imaginary part and Cauchy–Schwarz.

⟨1⟩4. Before paying the density cost the shifted entry difference in either ordering is at most \(2^{18}a^{-2}(N+1)^{-2\kappa}\).

⟨2⟩1. Insert the multiplication map from \(Y_N\) to the larger domain which equals one through radius \(N/2\), zero from \(3N/4\) on, linear in between. The two shifted denominators times the map in opposite orders differ only by hopping terms, of norm at most \(16/N\) by row and column sums. Both ends are in \(N/3\le r\le N\). Multiplying by the inverses gives the desired difference up to sign since both anchor values are one.

⟨2⟩2. A column or row from either anchor restricted to that annulus has norm at most
\[
 32 a^{-1}\sqrt{5(4+N)}(15/(4+N))^\kappa
\]
by ⟨1⟩3 with the appropriate sign. Square and multiply by \(16/N\), using \((4+N)/N\le5/4\), \(15^{2\kappa}<2\).

⟨1⟩5. For the pair of finite volumes comparison of first derivatives costs only an extra factor \(30N\).

⟨2⟩1. Translate all the real integration variables in \(Y_{2N}\) by the same increment as the energy. This leaves both resolvents unchanged, including the smaller restriction. Differentiation multiplies the integrand by the score \(-\sum_{j\in Y_{2N}}q_j/\lambda^2\), by Gaussian domination at fixed height. Apply the same contour deformation with this polynomial factor. After the absolute density cost, its expected modulus is at most
\[
 \sqrt{|Y_{2N}|}/\lambda+(a/\lambda^2)(1/2+8N)\le 30N ,
\]
since \(|Y_{2N}|\le2+8N(2N+1)\). The bound on the real part uses its Gaussian second moment before any absolute values on individual summands.

⟨2⟩2. Take the operator imaginary part divided by \(\pi\) using both entry orderings. This gives Poisson smoothing. At fixed finite size the densities and derivatives are bounded and uniformly continuous by Gaussian convolution, so both comparisons pass to zero height. For \(T_N=S^{2N}_{xo}-S^N_{xo}\) we obtain
\[
 \|T_N\|_\infty\le C_{\rm reg} N^{-\kappa},\qquad
 \|T_N'\|_\infty\le30 C_{\rm reg} N^{1-\kappa}.
\]
The same undifferentiated comparison with the plane passes against continuous compact tests by Poisson convergence in the finite-variation measures. It bounds the essential supremum of the density difference by \(C_{\rm reg}N^{-\kappa}\). Thus the finite entries are uniformly Cauchy, since differences are continuous. Their continuous limit represents the plane measure and the same approximation error is valid pointwise.

⟨1⟩6. For \(0<h=|E-E'|\le1/16\), take a dyadic multiple \(N\) of 16 with \(1/h\le N<2/h\). Sum the derivative bounds for successive doublings up to \(N\). The initial derivative has norm at most \(10^6\) by convolution with the common Gaussian (its derivative supremum is at most \(|Y_{16}|/\lambda^2\)). Since \(2^{1-\kappa}-1>1/2\), the resulting Lipschitz bound is at most \(61C_{\rm reg} N^{1-\kappa}\). Adding two approximation errors proves the first part of (1). Larger increments use \(2W\). For \(|x|_1\ge80\) take \(N=\lfloor |x|_1/4\rfloor\), so the two diamonds are disconnected and the finite entry vanishes. This gives the spatial estimate, with the remaining distances covered by \(W\). Magnetic covariance and \(\Gamma K(V)\Gamma=-K(-V)\) give the two symmetries first as measures and then everywhere by continuity. Finite positivity and entry domination pass by interval averaging. QED by ⟨1⟩1–6.

**Theorem 2 (finite probes and pointwise existence).** Let \(X\) be a finite nonempty set, \(Y\) its union with its nearest neighbours, and \(\psi\) a unit vector supported on \(X\). For any \(t'>0\) put \(l=|X|+(t')^2|Y\setminus X|\), \(r=(C-E)\psi\), and let \(r_Z\) denote restriction to \(Z\). Then
\[
 W\sqrt l\exp\left[-\frac l{2\lambda^2}
  \left(\|r_X\|^2+\frac{\|r_{Y\setminus X}\|^2}{t'}\right)
       -\frac{l-1}2\right]
 \le\langle\psi,S(E)\psi\rangle\le W\sqrt{|X|}.                 \tag{2}
\]
In particular \(n(E)\ge n_0(E)=\sqrt2 W e^{-25(E^2+8)-1/2}\). Every finite compression is positive definite, and at **every** real point
\[
 f_E(B)=\operatorname{Tr}(B S(E))/n(E)
      =\lim_{\epsilon\downarrow0}\frac{m_B([E-\epsilon,E+\epsilon])}
                                               {m([E-\epsilon,E+\epsilon])}.
\]

⟨1⟩1. Work first in an open finite volume containing \(Y\). On \(Y\) set \(d_j=1\) in \(X\), \(d_j=t'\) elsewhere, \(D=\operatorname{diag}d\). Resolve the Gaussian vector into \(s d+q'\) by orthogonal projection. The scalar \(s\) is independent of the deviations \(q'\) and exterior, centred Gaussian of variance \(\lambda^2/l\). With exterior complement \(Z\), the compressed inverse at \(z=E+i\eta\) equals
\[
 D^{-1/2}(s I+L(z))^{-1} D^{-1/2},\qquad
 L(z)=D^{-1/2}\left[C_{YY}+\operatorname{diag}q'-z
             -C_{YZ}(K_{ZZ}-z)^{-1}C_{ZY}\right]D^{-1/2}.
\]
This follows by solving the two block equations, omitting the exterior term for empty \(Z\).

⟨2⟩1. The imaginary part of \(L(z)\) is at most \(-\eta D^{-1}\). Thus averaging its middle inverse in \(s\) gives
\[
 i\int_0^\infty e^{-\lambda^2 s_0^2/(2l)}e^{-is_0 L(z)}\,ds_0 .
\]
Before averaging, integrate the matrix exponential derivative to get the inverse. Differentiation of its squared action norm gives decay at least \(e^{-\eta s_0/\|D\|}\) in norm, permitting Fubini. After averaging, the scalar Gaussian dominates uniformly.

⟨2⟩2. At each fixed real \(E\) the finite exterior inverse exists almost surely since its determinant has the product of the diagonal variables as leading monomial and a nonzero polynomial has null zero set by induction and Fubini. Hence \(L(z)\to L(E)\) Hermitian. Take the operator imaginary part divided by \(\pi\) and let \(\eta\downarrow0\). Dominated convergence and the cosine transform in the finite spectral calculus give \(\sqrt l W\exp[-l L(E)^2/(2\lambda^2)]\) for the middle density. The remaining expectation with the two factors \(D^{-1/2}\) gives the finite continuous density by Poisson convergence.

⟨1⟩2. Both outer factors fix \(\psi\). Also \(C_{ZY}\psi=0\), so
\[
 \mathbb E\|L(E)\psi\|^2
   =\|r_X\|^2+\|r_{Y\setminus X}\|^2/t'+\lambda^2(1-1/l)
\]
by the residual coordinate variances on \(X\) and centring. Convexity of \(s\mapsto e^{-ls/(2\lambda^2)}\) first in the spectral measure of \(L(E)^2\), then in expectation, proves the lower bound. For the upper bound redo ⟨1⟩1 with block \(X\) alone, \(D=I\), and bound the exponential by the identity. No vanishing exterior coupling is needed for this direction.

⟨1⟩3. Pass to the plane by open exhaustion against nonnegative continuous compact tests, using strong resolvent convergence from A1, bounded convergence, and continuity from Lemma 1. The site bound uses \(X=\{o\}\), \(t'=1/2\). For \(|E|\le B_0\) and any set \(X\) of size at most \(k\), taking \(t'=1\), \(|Y|\le5k\) gives the uniform lower matrix bound \(W e^{-5k(B_0+1+\sqrt3)^2/(2\lambda^2)-(5k-1)/2}I_X\). Consequently a nonzero positive local probe has strictly positive value at every energy. The ratio follows by continuity and the positive denominator. In fact for **any** positive-mass Borel subset of \([E-h,E+h]\), the ratio error is bounded by
\[
  2\cdot10^4 C_{\rm reg} h^\kappa\sum_{x,y}|B_{xy}|/n_0(E),
\]
by averaging the pointwise normalised entries, using (1) on numerator and denominator and modulus at most one for each normalised entry. QED by ⟨1⟩1–3.

## 2. Clean energies as conditional probabilities

Write \(c=\sqrt3-1\), \(C_0=[-c,c]\), \(O=[2,2+c]\), \(\mathcal X=C_0\cup O\cup(-O)\), the spectrum of \(C\) by A4.

**Lemma 3 (two conditional directions).** There is a weakly continuous family of probabilities \(\nu_y\) on \(\mathcal X\) with
\[
 f_y(B[P])=\nu_y(P),\qquad B[P]=\tfrac12(P_o P(C)+P(C)P_o)
\]
for real polynomials \(P\). Reflection sends \(\nu_y\) to \(\nu_{-y}\). The joint law \(\nu_y(dx)m(dy)\) has clean site measure as first marginal and
\[
 \mathbb E[y\mid x]=x,\quad \mathbb E[(y-x)^2\mid x]=1/25,
 \qquad q(y):=\nu_y((x-y)^2)\le 2\lambda^2\log(W/n(y)).            \tag{3}
\]
Here \(q(y)m(dy)=\mathbb E[q_o^2\mu_o(dy)]\). For a real polynomial \(P\ge0\) on \([-4,4]\) of degree \(\le 2k\), the same values \(\nu_y(P)\) are realised by a **positive** local probe supported on \(|x|_1\le k\), with trace equal to the clean mean of \(P\).

⟨1⟩1. By cyclicity per site (me-spectral, REVIEW58 A1),
\(m_{B[P]}(I)=\mathcal T(P(C)\mathsf P_I)\). For \(P\ge0\) on \(\mathcal X\) cycle a square root to obtain a nonnegative trace. Hence by continuity and \(n>0\), the polynomial evaluation at each \(y\) is positive, normalised and bounded by the supremum norm on \(\mathcal X\). Polynomial approximation and the representation theorem for positive functionals on continuous functions give \(\nu_y\), weak continuity by uniform approximation, and Borel measurability on sets by monotone approximation. Reflection follows from Lemma 1 and \(\Gamma C\Gamma=-C\).

⟨2⟩1. Integrate with weights \(1,y,y^2\). The necessary entry variations weighted by \(1+y^2\) have finite means by projection positivity and \(\mathbb E\|K|j\rangle\|^2=4+\lambda^2\). The corresponding mean powers on finite vectors are \(I,C,C^2+\lambda^2I\) by expansion of the finite sums and centring. Multiplication by \(P(C)\) and the site spectral theorem therefore give the integrals of \(P(x)\) against the clean site law with weights \(1,x,x^2+\lambda^2\). Polynomial density gives the first marginal and both forward conditional assertions.

⟨2⟩2. Expand the spectral measure of \((K-C)|o\rangle=q_o|o\rangle\) on bounded intervals before expectation. The squared terms yield \(y^2m(dy)\) and \(\nu_y(x^2)m(dy)\), the latter by cycling the bounded factors of \(C\mathsf P_I C\). The cross terms give \(-2y\nu_y(x)m(dy)\) by bounded spectral integration. Exhaust the line to obtain the asserted weighted root measure. This accounts for the correlation with the potential.

⟨1⟩2. Multiplying the root law by \(e^{q_o^2/(2\lambda^2)}\) gives \(W\,dq_o\). For fixed exterior, the integral of the diagonal Poisson kernel in \(dq_o\) is one by the same scalar Schur calculation as Lemma 1. Test on nonnegative continuous functions of compact support and apply Fatou as the height vanishes. Thus \(\mathbb E[e^{q_o^2/(2\lambda^2)}\mu_o]\le W\,dy\). Jensen with the probability proportional to the sample measure on an interval times the field law gives
\[
 \exp\left(\frac{\int_I q\,dm}{2\lambda^2m(I)}\right)
 \le W|I|/m(I).
\]
Shrink the interval and use continuity of \(q,n\) for the pointwise bound.

⟨1⟩3. To realise positive probes put \(T=C/4\). Any such polynomial has a decomposition
\[
 P(4z)=|A_1(z)|^2+(1-z^2)|A_2(z)|^2\quad (-1\le z\le1),
 \qquad \deg A_1\le k,\quad\deg A_2\le k-1 .
\]

⟨2⟩1. For completeness write \(P(4\cos\theta)\) as a nonnegative Laurent polynomial of actual order \(l\le 2k\) at \(w=e^{i\theta}\). The zero polynomial is trivial. After multiplication by \(w^l\) the nonzero roots pair by reciprocal conjugation, and roots on the circle have even multiplicity by real nonnegativity in \(\theta\). There is no root at zero. Choose one from each pair with multiplicities and half of each circle multiplicity. The polynomial \(Q\) of these \(l\) roots has squared modulus proportional on the circle to the original Laurent polynomial by equality of the roots after multiplication by \(w^l\). The positive constant is absorbed into \(Q\). This also handles constants.

⟨2⟩2. The frequencies of \(w^{-k}Q(w)\) lie in \([-k,k]\). Its even and odd parts in \(\theta\) are \(A_1(\cos\theta)\) and \(\sin\theta A_2(\cos\theta)\) by the elementary trigonometric recursions. Averaging the squared modulus at \(\theta,-\theta\) gives the formula.

⟨2⟩3. Let \(U_j\) be the four signed directed hopping unitaries of \(C\), including the minus signs. Each commutes with the magnetic translations by direct substitution of the two bond phases. Then
\[
 I-T^2=\tfrac14\sum_{j=1}^4(U_j-T)(U_j-T)^* .
\]
Thus \(P(C)=\sum_i L_iL_i^*\) with \(L_i=A_1(T)\) and \(L_i=A_2(T)(U_j-T)/2\) for the four directions. Use the positive probe
\[
                       B^+[P]=\sum_i L_i P_o L_i^* .
\]
Indeed \(\sum_i\mathcal T(L_i^*\mathsf P_I L_i)=\mathcal T(\sum_i L_iL_i^*\mathsf P_I)\) by cyclicity, and continuity gives pointwise equality. Range gives the support and integrating over the line gives the trace. QED by ⟨1⟩1–3.

## 3. Four fixed positive probes without energy smoothing

**Theorem 4.** There are four positive trace-one probes on \(|x|_1\le704\) and open sets \(U_c\subset(0,4/3)\subset I_c\), \(U_o\subset(7/5,37/10)\subset I_o\) such that
\[
 m(U_c)>1/100,\qquad m(U_o)>23/100,\qquad
 |U_c|>1/(100W),\qquad |U_o|>23/(100W).
\]
For every selection of one energy from each of \(U_c,-U_c,U_o,-U_o\), the real evaluation matrix has least singular value **at least \(567/1000\)**. Each energy can independently be replaced by any probability mixture on its set. The same bound holds for four fixed normalised averages against \(m\) with weights
\[
 w(y)=(2/3-|y-2/3|)_+,\quad w(-y),\quad
 \mathbf1_{J_o}(y),\quad \mathbf1_{-J_o}(y),\qquad J_o=(7/5,37/10).
\]

⟨1⟩1. We need two clean moments. Each band has mass \(1/3\). Conditional on the positive half of \(C_0\) the first two moments satisfy
\[
                         \mu_1>.278,\qquad \mu_2<.136.             \tag{4}
\]

⟨2⟩1. In the first coordinate use cells \(3l+r\), \(0\le r\le2\). Fourier transformation in \(l,x_2\) with negative signs gives a three-dimensional fibre with diagonal \(-2\cos(k_2-\phi r)\) and minus the forward and backward cyclic shifts with forward wrap \(e^{-ik_1}\). Its characteristic polynomial is \(x^3-6x+z\), \(z=2\cos k_1+2\cos(3k_2)\), since the diagonal product contributes \(x^3-3x+2\cos(3k_2)\), transpositions \(-3x\) and cycles \(2\cos k_1\). There is one root of \(6x-x^3=z\) in each band by monotonicity. The three site laws agree by magnetic translation, so the clean site law is the integrated fibre trace divided by three.

⟨2⟩2. Under Haar probability the law of \(z\) is that of \(4\cos u'\cos v'\) for independent uniform angles, since \((u'+v',u'-v')\) is Haar by integrating its Fourier modes. It is symmetric with no atom at zero. Thus on the central branch \(x>0\), \(x\ge |z|/6+|z|^3/1296\) by substitution, and \(x^2\le |z|^2/(6-9/16)^2\). The first three absolute moments of \(z\) are \(16/\pi^2,4,1024/(9\pi^2)\) by integration of cosine powers. They are unchanged conditioning on the positive sign. Use \(\pi<22/7\) to get (4).

⟨1⟩2. Construct a clean partition by polynomials on \([-4,4]\). With \(t=x^2/16\) let
\[
 Q(x)=\sum_{j=0}^{24}\binom{192}{j}t^j(1-t)^{192-j}.
\]
Let \(H(4\cos\theta)\) be the convolution on the circle, with normalised Haar measure, of \(\operatorname{sgn}(\cos\theta)\) with
\[
 K_L(s)=\frac{\sin^2(Ls/2)}{L\sin^2(s/2)},\qquad L=1024
\]
using the continuous extension. For \(\epsilon=\pm1\) put
\[
 P_{c\epsilon}=Q(1+\epsilon H)/2,\qquad
 P_{o\epsilon}=(1-Q)(1+\epsilon H)/2 .                             \tag{5}
\]
These nonnegative polynomials sum to one. Use \(B^+[P_i]\) from Lemma 3 before normalising the traces.

⟨2⟩1. On \(C_0\), \(t\le9/256<1/24\). Apply Markov to \(4^Z\) with \(Z\) binomial of parameters \(192,t\). On the outer bands \(t\ge1/4\) use \(2^{-Z}\). Thus
\[
 |Q-\mathbf1_{C_0}|\le
 \max\{(9/8)^8/4,\ 2(7/8)^8\}^{24}<(.69)^{24}<1/5000
 \quad\text{on }\mathcal X .
\]

⟨2⟩2. The kernel is \(L^{-1}|\sum_{j=0}^{L-1}e^{ijs}|^2\), nonnegative of integral one. Its convolution is an even trigonometric polynomial of degree at most \(L-1\), odd under translation by \(\pi\). Thus \(H\) is an odd polynomial of degree at most 1023 bounded by one on the interval. For \(0<x\le4\) put \(a'=\arcsin(x/4)\). Then
\[
 0\le H(x)\le1,\qquad x(1-H(x))\le 32/(\pi L)<11/L .
\]
Indeed, at \(\theta=\pi/2-a'\) the positive part of the cosine sign integrates the kernel on \([-a',\pi-a']\). Starting at \(a'=0\) the convolution thus increases by \(\pi^{-1}\int_0^{a'}(K_L(s)-K_L(\pi-s))\,ds\), nonnegative since \(L\) is even and the numerators agree. For the error, twice the kernel probability of \(|s|\ge a'\) in \([-\pi,\pi]\) is at most \(4\cot(a'/2)/(\pi L)\) by integrating \(1/(L\sin^2(s/2))\). Use \(\cot(a'/2)\le2/a'\), \(a'\ge x/4\).

⟨2⟩3. Degree is at most 1407, so radius 704 suffices. Oddness and symmetry show that each trace is half the clean mean of \(Q\) or \(1-Q\), hence the central and outer traces \(d_c,d_o\) are within \(1/10000\) of \(1/6,1/3\), respectively.

⟨1⟩3. Put \(s_i(y)=2\nu_y(P_i)-1\), the diagonal entry minus the sum of the others in the corresponding row of evaluations before trace normalisation. Then
\[
 \int w\,dm<3/40,\qquad
 \int w s_{c+}\,dm> 1/50+1/2000 .                                \tag{6}
\]

⟨2⟩1. Put \(k=2/3\). By reflection the contribution of the clean central band to \(\mathbb E[w(y)H(x)\mathbf1_{C_0}(x)]\) equals \(1/6\) times the conditional mean of \(H(x)(w(y)-w(-y))\) on \(x\in C_0,x>0\). For all real \(y\), \(w(y)-w(-y)\ge k-|y-k|\), by equality on \([0,2k]\), nonnegativity above, and \(w(-y)\le-y\) below. Given \(x\), Cauchy–Schwarz and (3) bound its mean below by
\(l(x)=k-\sqrt{(x-k)^2+1/25}\le x\). Hence \(H(x)l(x)\ge l(x)-11/L\) on the positive half. By (4) and Jensen the central contribution is at least
\[
 \tfrac16\left(k-\sqrt{k^2-2k\mu_1+\mu_2+1/25}-11/L\right)
 >\tfrac16(1/6-11/L),
\]
since the radicand is less than \(1/4\).

⟨2⟩2. For \(x\in O\), \(w(y)+w(-y)\le (x-y)^2/[4(x-2k)]\). On \(0<y<2k\) use \(w(y)\le2k-y\) and square \((x-2k)-(2k-y)\). On \(y<0\) use \(w(-y)\le-y\le (x-y)^2/(4x)\). The other cases have zero weight. By reflection, (3) and \(x\ge2\), the two clean outer bands together contribute at most \((1/3)(1/25)/(4(2-2k))=1/200\) to \(\int w\,dm\). On the central band use \(w(y)+w(-y)\le|y|\), symmetry and Cauchy–Schwarz to bound its contribution by \(\sqrt{\mu_2+1/25}/6\). The sum is below \(3/40\).

⟨2⟩3. With the ideal filter \(Q=\mathbf1_{C_0}\), the central score integrand is \(H(x)\) in \(C_0\) and \(-1\) outside. By ⟨1⟩2 its perturbation is at most \(1/2500\). Thus the weighted surplus exceeds \((1/6-11/L)/6-1/200-(3/40)/2500>1/50+1/2000\).

⟨1⟩4. On \(J_o\) we have
\[
 m(J_o)<37/100,\qquad \int_{J_o}s_{o+}\,dm>26/100 .               \tag{7}
\]
Indeed, given \(x\in O\) the chance of missing \(J_o\) is at most \(1/9\) by (3) and distance \(3/5\). On \(C_0,-O\) the chances of hitting it are at most \(16/169,1/289\), respectively, by distances \(13/20,17/5\). Each band has mass \(1/3\), proving the first assertion. On \(O\) the ideal score is \(H(x)\ge1-11/(2L)>.994\), elsewhere it is at least \(-1\). The integral is therefore at least
\[
 (.994\cdot8/9-16/169-1/289)/3-1/2500>26/100 .
\]

⟨1⟩5. Use \(U_c=\{0<y<4/3:s_{c+}(y)>1/5\}\), \(U_o=\{y\in J_o:s_{o+}(y)>1/5\}\), open by continuity. The negative sets are their reflections. Since each score is at most one, (6) gives
\[
 (4/5)(2/3)m(U_c)>1/50+1/2000-(3/40)/5,
\]
while (7) gives \((4/5)m(U_o)>.26-.37/5\). These imply the stated masses, and \(m\le W\,dy\) gives the lengths.

⟨2⟩1. Each row for the unnormalised probes has nonnegative entries and diagonal surplus at least \(1/5\). This persists after the indicated mixtures, and (6)–(7) show it also for each fixed weight divided by its positive integral. Denote this stochastic matrix by \(M\) and the diagonal matrix of probe traces by \(D\), so the desired matrix is \(MD^{-1}\).

⟨2⟩2. For any complex vector \(z\) order the coordinates so that \(a_i=|z_i|\) decrease, permuting both axes of \(M\) accordingly. Set \(b_i=|(Mz)_i|\). By row domination,
\[
 3a_1\le 5b_1+2a_2,\qquad 3a_i\le 5b_i+2a_1\quad(i>1).
\]
Solving the first two inequalities and substituting in the others gives \(a\le T b\) coordinatewise, where
\[
 T=\begin{pmatrix}3&2&0&0\\2&3&0&0\\2&4/3&5/3&0\\2&4/3&0&5/3\end{pmatrix},
 \qquad D_* = \operatorname{diag}(d_o,d_o,d_c,d_c).
\]
Pairing the largest traces with the largest moduli increases the sum of squared products, by swapping inverted pairs. Thus \(\|Dz\|\le\|D_* a\|\le\|D_*T\|\|Mz\|\), so the least singular value is at least \(1/\|D_*T\|\). This is sharp given just stochasticity, the surplus and the traces. Indeed in trace order set each diagonal to \(3/5\), putting the remaining \(2/5\) in column two for row one and column one for the other rows. Conjugate this matrix by \(\operatorname{diag}(1,-1,-1,-1)\). Its inverse after conjugation is exactly \(T\) by multiplication. This extremal stochastic example need not be realised by the model.

⟨2⟩3. Put \(D_0=\operatorname{diag}(1,1,1/2,1/2)\), so \(D_*\le(1+3/5000)D_0/3\). For \(T^{\mathsf T}D_0^2 T\) conjugation by the diagonal of \((25,24,4/3,4/3)\) with the inverse on the left gives row sums \(251/9,2255/81,1895/72,1895/72\), all below \(279/10\). Nonnegativity bounds each eigenvalue in modulus by this maximum via a largest coordinate of an eigenvector. Hence
\[
 s_{\min}(MD^{-1})\ge 1/\|D_*T\|\ge
 \frac{3}{(1+3/5000)\sqrt{279/10}}>567/1000 .
\]
QED by ⟨1⟩1–5. Positive probes can discriminate through their relative responses even though (2) prohibits a zero value on any one centre.

## 4. Prescribed centres and the clean gap

**Theorem 5 (sharp test given two upper bounds).** Put \(e_1=u\in I_c\), \(e_2=v\in I_o\) and take \(Q_i\ge q(e_i)\), for instance equality or the scalar bounds in (3). Write \(D_i(x)=(x-e_i)^2\) and
\[
 \begin{split}
 H(t)&=t(1-t)(v-u)^2+\operatorname{dist}(tu+(1-t)v,\mathcal X)^2
                  -t Q_1-(1-t)Q_2,\\
 \Delta&=\min\{u^2-Q_1,\ v^2-Q_2,\ \max_{0\le t\le1}H(t)\}.
 \end{split}                                                    \tag{8}
\]
If \(\Delta>0\), the four pointwise functionals at \(u,-u,v,-v\) are independent. In fact **\(\Delta\ge0\) suffices for the benchmark**. For the strict test there are explicit finite witnesses below. In the larger class of arbitrary probabilities on \(\mathcal X\) and their reflections, with only the two upper bounds on expected \(D_i\), strict positivity is necessary and sufficient to force independence in every such assignment.

⟨1⟩1. By completing the square, \(H(t)\) is the minimum over \(x\in\mathcal X\) of \(t(D_1-Q_1)+(1-t)(D_2-Q_2)\). It is continuous, and each endpoint value is nonpositive by feasibility. For a strict test fix a maximiser \(0<t<1\) and set \(t_1=t,t_2=1-t\), \(s=\Delta/2\). For \(0\le r\le4\) let
\[
 A_i(r)=t_i(Q_i+s-D_i(r)),\qquad
 h(r)=(A_1(r))_+-(A_2(r))_+ .
\]
On the nonnegative clean spectrum \(A_1+A_2\le-s\), so \(h\ge A_1\), \(-h\ge A_2\). Both \(A_i(0)<0\). For both the even extension \(h_e\) and odd extension \(h_o\) of \(h\) to \([-4,4]\),
\[
 h_{e,o}(x)\ge t_1(Q_1+s-D_1(x)),\quad
 -h_{e,o}(x)\ge t_2(Q_2+s-D_2(x))\qquad (x\in\mathcal X).        \tag{9}
\]

⟨2⟩1. For the even extension this uses \(D_i(-r)\ge D_i(r)\). For the odd extension at negative arguments, the positive parts satisfy
\[
 (A_i(r))_+\le t_i(D_i(-r)-Q_i-s)
\]
since \(D_i(-r)\ge e_i^2\) and \(D_i(-r)+D_i(r)=2(e_i^2+r^2)\). This proves both inequalities. Integrating gives at least \(t_1s\) on the first positive centre and at most \(-t_2s\) on the second, for both extensions. Also \(a_i=\nu_{e_i}(x)\ge(e_i^2-Q_i)/(2e_i)\ge\Delta/8\) by expansion of the second moment.

⟨2⟩2. The functions have modulus at most 16 since \(Q_i+s\le e_i^2\), and Lipschitz constant at most eight since \(|D_i'(r)|\le8\) on \([0,4]\), \(t_1+t_2=1\) and \(h(0)=0\). Approximate each extension \(H'\) by the polynomial \(\mathbb E H'(-4+8Z/k)\) with \(Z\) binomial of parameters \(k,(x+4)/8\). It preserves parity and the bound, and costs at most \(32/\sqrt k\) by the binomial variance. Take
\[
 k=\left\lceil(64/(s\min(t_1,t_2)))^2\right\rceil .
\]
Use \(B[P]\) for the four polynomials one, the even approximation, \(x\), and the odd approximation. The sign margins are now at least \(t_i s/2\). Orthogonal sums and differences of paired rows give two blocks scaled by \(\sqrt2\). Before scaling their determinants have modulus at least \(s/2\) and \(\Delta s/16\) respectively, by the sign margins and the first moments. Both unscaled Frobenius norms are below 24. Thus the least singular value is at least \(\sqrt2\min(s/2,\Delta s/16)/24\).

⟨1⟩2. We prove the non-strict assertion directly. Each \(\nu_y\) has infinite support. For any nonzero polynomial \(P\) of degree \(l\), \(P(C)|o\rangle\ne0\) by the unique horizontal shortest path to \(l\mathbf e_1\), with coefficient \((-1)^l\) times the leading coefficient. By cycling as in Lemma 3 and applying (2), \(\nu_y(|P|^2)>0\). A law supported on finitely many points would contradict this by taking its annihilating polynomial. In particular \(a_i>0\) when \(Q_i\le e_i^2\).

⟨2⟩1. Take a maximiser of \(H\). It is interior, since at each endpoint the minimum squared cost is strictly below the mean by infinite support. For each \(i\) let \(\rho_i\) be the law of \(|x|\) under \(\nu_{e_i}\), and \(\sigma_i\) the signed difference of the positive and reflected negative parts on \((0,2+c]\), extended by zero at zero. Then \(|\sigma_i|\le\rho_i\). If the even columns are dependent the two probability laws \(\rho_i\) agree by polynomial approximation in \(x^2\). Their common law has expected costs \(D_i\) at most \(Q_i\), since replacing \(x\) by \(|x|\) lowers cost. This is impossible. The weighted cost excess is nonnegative by (8), and can vanish only at the at most two roots of a monic quadratic. The common law has infinite support.

⟨2⟩2. Dependence on odd polynomials would imply proportional \(\sigma_i\), by odd approximation of continuous functions vanishing at zero and the absence of a signed atom there. Neither is zero by \(a_i>0\). Thus \(|\sigma_i|=b_i\rho\) with a common probability \(\rho\) and \(0<b_i\le1\). Then
\[
 Q_i\ge q(e_i)\ge b_i\rho(D_i)+(1-b_i)e_i^2 .
\]
Indeed expand the square, replace \(\sigma_i\) by its variation in the linear term and drop \(\int r^2 d(\rho_i-|\sigma_i|)\). This implies \(\rho(D_i)\le Q_i\). Again the common law is forced onto the roots of the weighted quadratic and both inequalities on its costs must be equalities since both weights are positive. The dropped nonnegative second moments must then vanish because \(e_i^2\ge Q_i\). Hence each \(\rho_i\) is supported on those roots and possibly zero, a contradiction. Both parity blocks have rank two, giving independence on finite polynomials by finite-dimensional span.

⟨1⟩3. For sharpness under upper bounds alone, if \(Q_i\ge e_i^2\) one may assign \(\delta_0\) there and its reflection, losing that pair. Otherwise failure of the strict test gives \(\max H\le0\).

⟨2⟩1. Consider the convex hull of \((D_1(r)-Q_1,D_2(r)-Q_2)\) for \(r\in\mathcal X\cap[0,\infty)\). It is compact, since in the plane any convex combination reduces to at most three points by removing an affine dependence while preserving nonnegative weights. If disjoint from the closed negative quadrant, a closest pair exists at positive distance. The vector from the quadrant to the hull has nonnegative coordinates and has strictly positive scalar product with every point of the hull. Indeed the closest quadrant point is obtained by clipping positive coordinates to zero, and differentiating squared distance along segments in the hull gives the separating inequality. Normalise this vector to sum one. Its scalar product then has strictly positive minimum \(H(t)\), since replacing negative clean points by their absolute values cannot increase either cost. Contradiction.

⟨2⟩2. An intersection point yields a common probability on nonnegative clean energies satisfying both bounds. Assign it to both positive centres, and its reflection to the negatives. This proves sharpness in the stated class. These atomic assignments are excluded by (2) in the actual model. QED by ⟨1⟩1–3.

**Corollary 6 (a uniform exclusion in the windows).** Put \(\gamma=(3-\sqrt3)/2\) and
\[
 r_*(y)^2=\min\{y^2,(y-d)^2+\gamma^2\},\qquad
 \mathcal B=\{y\in I_c\cup I_o:n(y)<g(r_*(y))\}.
\]
All pairs \(u\in I_c\setminus\mathcal B\), \(v\in I_o\setminus\mathcal B\) pass (8) with \(\Delta\ge0\). For \(a'>0\),
\[
 m(\mathcal B\cap I_o)\le\tfrac12 e^{-\gamma^2/(2\lambda^2)}<1/300,
 \quad
 m(\mathcal B\cap I_c\cap[a',\infty))
 \le \frac{\lambda}{a'\sqrt{2\pi}}e^{-(a')^2/(2\lambda^2)}
                  +\tfrac12 e^{-\gamma^2/(2\lambda^2)} .           \tag{10}
\]

⟨1⟩1. Use (3) and choose \(t=(v-d)/(v-u)\), so \(tu+(1-t)v=d\), at distance \(\gamma\) from the clean spectrum. The weighted squared distance of the two centres to \(d\) is \(t(1-t)(v-u)^2\). Thus (8) holds whenever both costs are at most \(r_*(y)^2\).

⟨1⟩2. On \(I_o\) the minimum uses the second term. Integrating its Gaussian bound gives at most half the full Gaussian mass times \(e^{-\gamma^2/(2\lambda^2)}\). Here \(25\gamma^2/2>5.02\) by \(\sqrt3<1.7321\) and the exponential series through degree twelve at \(5.02\) exceeds 150. On \(I_c\) bound the maximum of the two densities by their sum. For the first integrate \((y/a')g(y)\) above \(a'\) and for the second take the other half-Gaussian. QED by ⟨1⟩1–2. These bounds are on mean spectral mass. No inference about a deterministic exceptional energy follows merely because the mass is small.

## 5. A stronger test retaining the two clean moments separately

The cost \(q(u)\) cannot be below \(u^2\) arbitrarily near zero. Indeed \(q(0)>0\) by (2) on \(C|o\rangle\), and \(q\) is continuous. The following argument drops that requirement and also exhibits an obstruction near zero for the actual moment data.

**Theorem 7 (optimal information from degrees one and two).** For \(e_1=u,e_2=v\) write
\[
 A_i=|\nu_{e_i}(x)|,\qquad B_i=\nu_{e_i}(x^2),\qquad L=2+c.
\]
These numbers come from two probes of radii one and two in Lemma 3. On \((0,L]\) let \(\varphi(r)=L^2/r-r\) except that on the clean gap \([c,2]\) interpolate linearly between its endpoint values. If \(A_1 A_2>0\), set
\[
 p=\min\{L,B_1/A_1,B_2/A_2\},\qquad
 q'=\min_i(L^2-B_i)/A_i .
\]
Then the following single test suffices at the prescribed centres,
\[
                    A_1A_2>0\quad\text{and}\quad
                         \varphi(p)\ge q'.                       \tag{11}
\]
It is necessary and sufficient for these moment data alone to force independence among **all** assignments of infinite-support probabilities on \(\mathcal X\) and their reflected partners. Necessity in this assertion is about forcing a conclusion from the data. A particular assignment may be independent beyond the test. In particular (11) passes whenever (8) passes with \(\Delta\ge0\) and the true costs.

⟨1⟩1. Write \(\rho_i,\sigma_i\) as in Theorem 5. Reverse individual orientations if necessary to ensure positive first moments. This only interchanges members of a pair. The assumption of infinite support implies \(0<B_i<L^2\). Suppose the odd columns are dependent. Then \(\sigma_i=A_i\tau\) with a single real signed measure \(\tau\) on positive radii, \(\int r\,d\tau=1\) and \(A_i|\tau|\le\rho_i\).

⟨2⟩1. Set \(s=\int r\,d|\tau|\ge1\), \(d\beta=r\,d|\tau|/s\). This is a probability with mean \(\bar r\le p\). The function \(\varphi\) is strictly decreasing and convex by its derivative off the gap and the chord slopes on the gap. Since \(\beta\) is supported on positive clean radii,
\[
 \varphi(p)\le\varphi(\bar r)\le\int\varphi\,d\beta
     =s^{-1}\int (L^2-r^2)\,d|\tau|\le q'/s\le q' .
\]
The integral is finite by domination by \(\rho_i/A_i\).

⟨2⟩2. Equality throughout forces \(s=1\), since \(q'>0\). Equality in Jensen forces support on the contact set of a supporting line at \(\bar r\), since the excess over that line is nonnegative with zero mean. By strict convexity off the gap this gives at most two clean radii. For an index attaining \(q'\), the leftover measure \(\rho_i-A_i|\tau|\) is supported on \(L\) by equality in the last integral bound. Thus \(\rho_i\) has finite support, impossible. This excludes odd dependence under (11).

⟨2⟩3. Even dependence would give \(\rho_1=\rho_2\). Keep this common law and the signed part of the larger-\(A_i\) column, and scale that signed part for the other column by the ratio of the smaller to the larger \(A_i\). This preserves all four data, infinite support and positivity by variation domination. Indeed on positive radii the two sign masses are half the sum and difference of the radial and signed parts, with any atom at zero kept separately. The new odd parts are proportional, already excluded. Thus both blocks are independent. Reflection and polynomial approximation as in Theorem 5 give a finite separating family.

⟨1⟩2. Conversely if either first moment vanishes, symmetrise its law, preserving its moments and infinite support but losing that pair. Otherwise let \(\varphi(p)<q'\).

⟨2⟩1. Choose \(0<p'<p\) so close that \(\varphi(p')<q'\) by continuity. Take \(\beta=\delta_{p'}\) on the clean set, or use the mixture of the gap endpoints of mean \(p'\) if \(p'\) lies in the gap. Define \(d\tau=d\beta/r\). Then \(\int r\,d\tau=1\), \(\int r^2 d\tau=p'\), and \(\int (L^2-r^2)d\tau=\varphi(p')\).

⟨2⟩2. Assign \(A_i\tau\) to the positive side in the chosen orientation. The remaining required second moment \(B_i-A_i p'\) and complementary moment \(L^2-B_i-A_i\varphi(p')\) are both strictly positive. Their sum is \(L^2\) times the remaining mass. Add a symmetric measure giving these two moments. Explicitly, first use the clean site law multiplied by half the smaller required moment divided by \(L^2\). This leaves both remainders positive. Divide the remaining second moment by \(L^2\) and place that mass equally at \(\pm L\), and place the remaining complementary moment divided by \(L^2\) at zero. This gives infinite support and the required probability with odd part \(A_i\tau\). Undo any orientation reversals. These two pairs lose odd rank. The construction is at the level of laws of clean energy. It need not obey the other joint constraints of the random Hamiltonian.

⟨1⟩3. Finally the proof of Theorem 5 ⟨1⟩2 needed only infinite support and the costs, which are fixed by the signed first and second moments. If (8) passes, all assignments retaining these moments are independent, so (11) follows by the converse just proved.

⟨1⟩4. **Actual obstruction to using only two moments.** Fix any \(v\) in the positive outer window. Then (11) necessarily fails for all sufficiently small \(u>0\). If \(A_2=0\) this is immediate. Otherwise set
\[
 d_*=\exp[-65(1+L)^2/(2\lambda^2)-32],\qquad
 u_*=\min\{1,[d_* A_2 n_0(0)/(16\cdot10^4 C_{\rm reg} L^2)]^{1/\kappa}\}.
\]
All \(0<u\le u_*\) fail.

⟨2⟩1. On \(|u|\le1\) use Theorem 2 ⟨1⟩3 on the radius-two diamond of size 13 and divide by \(n(u)\le W\). On \(C|o\rangle\) and \((L^2-C^2)|o\rangle\), cycling as in Lemma 3 gives
\[
 B_1\ge4d_*,\qquad L^2-B_1\ge \nu_u((L^2-x^2)^2)/L^2
       \ge (L^2-4)^2d_*/L^2>d_*.
\]
Here the second norm is bounded below using just its origin coordinate and \((L^2-4)^2=12>L^2\).

⟨2⟩2. Reflection gives \(\nu_0(x)=0\). The normalised entry estimate of Theorem 2 at zero, applied pointwise to \(B[x]\) of absolute entry sum four, gives \(A_1\le 8\cdot10^4 C_{\rm reg} u^\kappa/n_0(0)\). If \(A_1>0\), both ratios with denominator \(A_1\) thus exceed \(L^2/A_2\) throughout the claimed range. The test then uses exactly the minima one would get by duplicating the outer law. Such a duplicate fails (11) by ⟨1⟩1, since it is dependent and that argument uses only the laws. If \(A_1=0\), (11) already fails. This limits the inference from two moments, without establishing any dependence of the actual functionals. QED by ⟨1⟩1–4.

## 6. Why positive Gaussian widths do not settle the pointwise question

Write \(g_s\) for the centred Gaussian density of standard deviation \(s>0\), and
\[
 w_{x,s}(E)=\frac{(g_s*S_{xo})(E)}{(g_s*n)(E)},\qquad
 w_{x,0}(E)=S_{xo}(E)/n(E).
\]
The convolution precedes normalisation. For a fixed finite list \((e_i)\subset[-b,b]\) define
\[
 A_s=\min_{\sum_i|z_i|=1}\ \max_{|x|_1\le R_s}
             \left|\sum_i z_i w_{x,s}(e_i)\right|,
 \quad R_s=\left\lceil 64\exp(1)s^{-1}\sqrt{\log(1/s)}\right\rceil,
 \quad 0<s\le e^{-1},
\]
using real coefficients.

**Proposition 8 (a test of the limit on the actual plane).** With \(n_0\) from Theorem 2,
\[
 \sup_{|E|\le b,x}|w_{x,s}(E)-w_{x,0}(E)|\le
     \frac{2\cdot10^4 C_{\rm reg}}{n_0(b)}s^\kappa,
 \quad
 \sup_{|E|\le b,\ |x|_1>R_s}|w_{x,s}(E)|\le
                 \frac{12}{n_0(b+1)}s^{31}.                     \tag{12}
\]
The unsmoothed list is independent exactly when \(s^{-\kappa} A_s\) is unbounded as \(s\downarrow0\). Information restricted to offsets \(\gtrsim s^{-2}\) contributes only \(o(s^\kappa)\) in this comparison.

⟨1⟩1. By (1), convolution changes each raw entry by at most \(10^4 C_{\rm reg} s^\kappa\) since \(\mathbb E|v_o|^\kappa\le1\). Subtract ratios using the unsmoothed denominator and \(|w_{x,s}|\le1\), giving the first estimate. Also \((g_s*n)(E)\ge n_0(b+1)/2\) on the stated range since a centred Gaussian of variance \(s^2\) has mass at least \(1-s^2\) in \([-1,1]\).

⟨1⟩2. For \(l=|x|_1\ge1\) the propagator entry in modulus is at most \(\min(1,e^{4e|t'|-l})\) at hopping time \(t'\). Indeed expand in the hopping about the diagonal on a finite open restriction. The ordered integrals have norm at most \((4|t'|)^j/j!\) since the diagonal evolution is unitary. Iterating Duhamel gives the same bound on the remainder of order \(j\), which tends to zero. Terms before \(l\) vanish by range. Insert \(1\le e^{j-l}\) in the tail sum. Pass to the plane by A1 and strong convergence of the unitaries at fixed time.

⟨2⟩1. Fourier inversion of \(g_s\) is absolutely integrable in time and the spectral entries have variation at most one. Split the integral at \(|t'|=l/(8e)\), using the exponential bound inside and one outside. The Gaussian tail bound gives
\[
 |(g_s*S_{xo})(E)|\le
 \frac1{\sqrt{2\pi}s}\left(e^{-l/2}+2e^{-s^2 l^2/(128e^2)}\right).
\]
For \(l>R_s\) both exponentials are at most \(s^{32}\) since \(s^{-1}\ge\sqrt{\log(1/s)}\). Division proves (12).

⟨2⟩2. In particular the large-offset route of E2 §5 has a scale obstruction. In its Gaussian Fourier integral the nominal maximum of \(t'^l e^{-s^2 t'^2/2}\) on positive times is at \(\sqrt{l}/s\) by differentiation. Any argument using a majorant \(e^{C t'^2/l}\) with fixed \(C>0\) and absorbing it by even half the Gaussian requires \(l\ge4C/s^2\), eventually outside \(R_s\). At fixed width this causes no contradiction. As the width vanishes, (12) proves that a nonzero witness there alone cannot dominate the available approximation error. It does not impose an upper bound of that size on shorter offsets.

⟨1⟩3. Entry tests at all offsets recover all finite probes by magnetic covariance. If a null combination exists at zero width, its coefficients bound \(A_s\) by the first right side of (12). Otherwise finitely many offsets already have trivial kernel by finite-dimensional span, splitting real and imaginary parts. Compactness of the real coefficient sphere gives a positive minimum there, preserved up to the error in (12) as the radius grows. A complex relation on Hermitian probes would split into two real ones. QED by ⟨1⟩1–3.

**Proposition 9 (failed implication, auxiliary setting).** Even with the exact benchmark diagonal \(n\), continuous positive densities on every finite support, the two symmetries in Lemma 1 and finite hopping range of every moment, injectivity on compactly supported signed measures at every positive Gaussian width allows rank one throughout all three windows at width zero.

⟨1⟩1. Put \(h(y)=(1-||y|-6|)_+\) and form real orthogonal polynomials \(p_j\) of degree \(j\) for \(h(y)m(dy)\), normalised to supremum one on its support and positive leading coefficient. Gram–Schmidt works since the density is positive on two intervals. They have parity \((-1)^j\) by evenness and uniqueness. Write \(U|x\rangle=|x+\mathbf e_1\rangle\), commuting with the magnetic translations. Use the auxiliary operator density
\[
 S'(y)=n(y)\left[I+h(y)\sum_{j\ge1}2^{-j-2}p_j(y)(U^j+U^{-j})\right].
\]
The perturbation in brackets has norm at most \(1/2\) by uniform summation. The diagonal is unchanged, and the symmetries follow from commutation and \(\Gamma U\Gamma=-U\). Orthogonality gives total integral \(I\) and range at most \(k\) at moment \(k\), with all moments finite by finite paths and Gaussian moments in the true site measure. On \([-b,b]\) the normalised kernel is identically \(I\).

⟨1⟩2. At width \(s>0\) a null complex measure \(\mu\) of centres with compact support gives an entire weight \(F'(y)=\int g_s(y-z)\,d\mu(z)\) tending to zero at real infinity by compactness. Fubini is valid by boundedness on the real axis and finite variation. The axial entries force \(\int p_j F' h\,dm=0\) for all \(j\ge1\). Subtract the weighted mean of \(F'\), then approximate the conjugate of the difference by polynomials on the compact support. Its squared integral vanishes, so by continuity \(F'\) is constant on an interval and hence entire constant, necessarily zero. The Fourier transform of the Gaussian never vanishes, giving \(\widehat\mu=0\), hence \(\mu=0\) by Fourier inversion against smooth compact tests. Dividing by the smoothed diagonal simply changes \(\mu\) by a positive continuous bounded reciprocal on its support. QED by ⟨1⟩1–2. The auxiliary measure does not have the benchmark first hopping moment in all directions or the iid diagonal representation.

## 7. Composition and the remaining estimate

**Conditional use in the channel law.** Once four spectral centres are given, Theorem 2 supplies the ordinary ratios and also their limits along arbitrary positive-mass cores shrinking to those points. Existence needs neither a temporal separation assumption nor a nonzero channel minor. It does not show that the escaping part samples those ratios.

⟨1⟩1. Assume separately a limiting bilinear form \(\sum_i w_i f_{e_i}\otimes f_{e_i}\) with \(w_i>0\) at the four centres, and one of the independence tests above. Choose a separating real Hermitian frame with evaluation matrix \(Z\), energies indexing rows. On this frame the form has matrix \(Z^{\mathsf T}\operatorname{diag}(w_i)Z\) with smallest eigenvalue at least \(\min_i w_i\,s_{\min}(Z)^2\) by its quadratic form.

⟨1⟩2. Rank is therefore four there and at most four on every finite family by factorisation. For the same factorisation at a given scaled time, rank four holds precisely when every scalar coefficient is nonzero, by invertibility on this frame. QED by ⟨1⟩1–2. No claim has used reciprocity of individual random samples.

**Comparison and independent extras.** The pointwise proof combines E1's clean norm bound with E2's uniformity question. Using two centres of like parity and differentiating the finite-volume difference gives (1) with no loss from balancing a single volume's derivative. The weighted block shift in (2) includes E1's choice \(t'=1\), improves its site constant and gives a support-size bound independent of diameter as sought in G1 §8. Theorem 4 combines E1's clean conditional law and E2's positive-probe requirement. Its support is larger than E2's tapered packets. It gives substantial masses and a common normalised positive frame. The gap term in (8) improves the disjoint-interval test of E2 §8, and (11) retains information lost by both squared-error tests. For example if \(\sqrt{Q_1}+\sqrt{Q_2}<v-u\), the cost sets cannot intersect even on the line by the \(L^2\) triangle inequality. The extra cost of a missing clean midpoint is explicitly visible in (8).

Other unrefereed arguments are kept separate. See [E1 §§5–6 and §8](../proofs/E1.md) for arbitrarily close lists far out in the tails and for an auxiliary obstruction preserving any prescribed finite number of benchmark moments. See [E2 §§1, 4–5, 7 and 10](../proofs/E2.md) for shorter window probes, the fixed-width axial argument, seven simultaneous point sets and a different auxiliary obstruction retaining the leading axial limits. [G1 §§8 and 11–12](../proofs/G1.md) treats the finite-support obstruction and the separate dynamical identification problem. No conclusion in this chapter uses those drafts as a premise.

**Open.** At the proposed actual \(u,v\) the outstanding estimate using these two moments is (11), with the inequality interpreted as failing if either first moment vanishes. It is optimal for the clean moment data specified there. Neither the small exceptional-mass bounds (10) nor a nonzero smoothed witness forces it at the prescribed pair. If it fails, one still has the full entry tests of (12). A genuine dependence requires identical even parts or proportional odd parts, including the possibility of a zero odd part. Indeed taking sums and differences of each reflected pair separates the two parity spaces and both even parts have value one on \(P_o\). At zero itself the odd part must vanish. Theorem 7 shows exactly where two moments alone permit such a failure, and Proposition 9 realises collapse in an auxiliary model despite analytic injectivity. No such collapse has been established on the Gaussian plane. Independence for all choices in the windows and for the unknown Hall centres remains open.
