# What inverse-square saturation would force

Working research chapter. All new derivations are unrefereed. The plane has hopping Hamiltonian \(K=-A_\phi+\lambda V\), \(\phi=2\pi/3,\ \lambda=1/5\), with independent standard real Gaussian coordinates. Time \(u=Jt\) is in hopping units. No periodic approximation is used.

## Executive summary

The hypothesis studied here is
\[
  \tag{S}
 D_r:=P_r(\infty)\le C/r^2\quad(r=1,2,\ldots),\qquad C\ge1.
\]
An eventual bound gives (S) on increasing \(C\). The spatial exponent and even the compatibility of (S) with this Hamiltonian remain **open**. All uses of (S) below are conditional. It includes a zero continuous defect as a consequence.

The new argument is a comparison on **each temporal frequency range with a different spatial radius**. The square used for time \(T\) and output distance \(r\ll T\) has radius of order \(r^{2/5} T^{3/5}\). This choice will turn the sharp spectral width \(h\) into a positive power of \(rh\) in a spatial tail bound. A single square for the full smoothed Fermi projection would lose control of this sum over spatial scales.

## 1. Plane notation and estimates

Write \(r(x)=|x|_\infty,\ B_s=\{x:r(x)\le s\},\ U(u)=e^{-iuK}\). For a random matrix \(A'\) on sites put
\[
 b_s(A')=\mathbb E\sum_{x\notin B_s}|A'(x,o)|^2,\qquad
 p(s,u)=b_s(U(u)),\qquad
 P(e)=\mathbf1_{(-\infty,e]}(K).
\]
The real diagonal is self-adjoint on its multiplication domain with the finite vectors as a core by truncation, and the hopping has operator norm at most four by the row and column sums. The same domain and core therefore apply to \(K\). The spectral kernels, also jointly in the endpoint of a half-line, are measurable by strong resolvent approximation on open squares and bounded Borel extension, first on rectangles in energy and endpoint. We use **me-spectral** (REVIEW58 A1) for that approximation, magnetic covariance, traciality of \(\mathcal T(A')=\mathbb E A'(o,o)\), the bound \(\mathbb E\mu_x(I)\le 5M|I|<2|I|\) for intervals of positive length, and the escape measure
\[
 D_r(I)=\mathcal T(\mathsf P_I)-\sum_{x\in B_r}\Pi_I(x,o),\qquad
 D_r=D_r(\mathbb R).
\]
Missing atomic mass in \(I\) is counted as escaped. The individual-time plateau at fixed radius uses **mt-gaplaw** (A13). By **mt-channel** (A15) or A1 and positivity, (S) implies pure point type almost surely. By **me-moments** (A3) atoms are almost surely simple. No samplewise time reversal is used.

**Lemma 1 (propagation).** For every real \(u\) and integer \(s\ge1\),
\[
 p(s,-u)=p(s,u),\qquad
 p(s,u)\le 4(16|u|/s)^{2s}\quad (|u|\le s/32).
\]
Under (S) one has \(p(s,u)\le 10^3 C/s^2\) for all times. For \(|u|\le s/32\) the square-root bound \(2(16|u|/s)^s\) holds samplewise, also for the operator norm of an evolution block between sets separated by more than \(s\) and for open restrictions.

*Proof.* ⟨1⟩1. Adjunction exchanges the row and column, and translation exchanges the mean sums with the displacement reversed. The sup ball is symmetric, giving evenness. In the interaction picture of the diagonal the hopping is strongly continuous, supported on single bonds, and has norm at most four. The integral equation follows by differentiation on the common domain and extension by density. Its iterates converge on vectors by the summable bound \((4|u|)^j/j!\) from simplex volumes. A displacement greater than \(s\) requires at least \(s\) hops. Since \(j!\ge(j/e)^j\), the sum from \(j=s\) is bounded by the geometric series with ratio \(16|u|/s\le1/2\), proving the claim.

⟨1⟩2. By **mw-short** (A18) and the interchange of axes from **mf-symmetry** (REVIEW57 A1), for \(s\ge3\) the two coordinate tails together cost at most \(18D_{\lfloor s/3\rfloor}\). Use \(\lfloor s/3\rfloor\ge s/6\) and (S). For \(s<3\) use the unit norm. **QED** by steps 1–2.


## 2. A spatial tail estimate uniform in the cut

Let \(l(v)\) equal one on \([-1,1]\), vanish outside \([-2,2]\) and decrease linearly in \(|v|\) on the rest. The inverse Fourier transform of \(l(u/T)\), with Fourier convention \(\widehat f(u)=\int e^{-iue}f(e)\,de\), is denoted by \(k_T\). It is integrable, even and has integral one. Indeed \(l(v)=2(1-|v|/2)_+-(1-|v|)_+\), each tent having as inverse transform an integrable nonnegative squared sinc of unit mass, by Fourier inversion of an interval autocorrelation. Let
\[
 P_T(e)=(k_T*P)(e),\qquad \Delta_T(e)=P_{2T}(e)-P_T(e).
\]
Here the subscript \(T\) on a cut projection means energy smoothing only, with \(T>0\). The spectral theorem defines the convolution by bounded scalar calculus. These operators act on the plane unless a square is indicated.

**Lemma 2 (a Gaussian comparison on one time scale, under (S)).** For \(s\ge1\) integral and \(T>0\) one has, uniformly in \(e\),
\[
 \sqrt{b_s(\Delta_T(e))}\ \le\ \frac{10^5\sqrt C}{s}
 \begin{cases}1&T<s,\\(s/T)^{1/5}&T\ge s.\end{cases}                 \tag{2.1}
\]
For \(e_1<e_2\), the estimate holds for \(\Delta_T(e_2)-\Delta_T(e_1)\) with an additional factor \(4\min(1,T(e_2-e_1))\). In particular
\[
 \begin{split}
 \sqrt{b_s(P(e)-P_T(e))}&\le\frac{10^6\sqrt C}{s}(s/T)^{1/5}\qquad(T\ge s),\\
 \sqrt{b_s(\mathsf P_{(e_1,e_2]})}&\le
        \frac{10^7\sqrt C}{s}\,[s(e_2-e_1)]^{1/5}
                \qquad(0<e_2-e_1\le 1/s).                         \tag{2.2}
 \end{split}
\]

*Proof.* ⟨1⟩1. On a time band, write \(A(e)=\Delta_T(e)\) or \(A(e)=\Delta_T(e+h)-\Delta_T(e)\) for \(h>0\). We have
\[
 A(e)=\int a(u)e^{iue} U(u)\,du,\quad
 a(u)=\frac{l(u/(2T))-l(u/T)}{2\pi i u}\,d(u),\qquad
 d(u)=1\ \text{or}\ e^{iuh}-1 .
\]
The support is \(T\le |u|\le4T\). The formula follows by differentiating the scalar identity in the cut, using Fourier inversion for the kernels. The constants agree since both sides tend to zero at minus infinity, the right side by the integrable Fourier representation. Apply the spectral theorem. In the first case put \(d_*=1\), in the second \(d_*=4\min(1,Th)\), so \(|d(u)|\le d_*\) on the support. We have \(\|a\|_1\le d_*\) and \(2\pi\int|a|^2\le d_*^2/T\).

⟨1⟩2. Write \(g(e)=b_s(A(e))\). Lemma 1 and Minkowski give the bound \(g\le 10^3 C d_*^2/s^2\). Entrywise Plancherel, expectation and Tonelli give the stronger integrated estimate
\[
 \int_{\mathbb R} g(e)\,de
   =2\pi\int |a(u)|^2 p(s,u)\,du
   \le 10^3 C d_*^2/(Ts^2).                                       \tag{2.3}
\]
This is an integral over translates with \(h\) fixed.

⟨1⟩3. Compare with the function \(A_{\rm sq}(e)\) of the open square \(B_{2L+1}\) for an integer \(L\ge1\), embedding the output column by zero. No independence of the propagated column and the potentials on the square is required.

- ⟨2⟩1. Use a multiplier \(\chi\) equal to one on \(B_{L+1}\), decreasing linearly in \(r(x)\) to zero at \(2L+1\) and vanishing thereafter. The rectangular difference \(K_{\rm sq}\chi-\chi K\) cancels the diagonal. Each of four shifts has coefficients bounded by \(1/L\) and inputs outside \(B_L\). Differentiating \(U_{\rm sq}(u-v)\chi U(v)\delta_o\) and integrating, in either time direction, gives
\[
 (\mathbb E\|(U_{\rm sq}(u)-U(u))\delta_o\|^2)^{1/2}
 \le \sqrt{p(L,u)}+\frac4L\int_0^{|u|}\sqrt{p(L,v)}\,dv.
\]
The first term includes \((1-\chi)U(u)\delta_o\). Differentiation is legitimate on the common input domain since \(\delta_o\) is in the domain, \(U(v)\) preserves it, and \(\chi\) has finite support.
- ⟨2⟩2. For \(T\ge s\) choose \(L=\lceil s^{2/5}T^{3/5}\rceil\), so \(L\le2T\). Lemma 1 gives
\[
 (\mathbb E\|(A_{\rm sq}(e)-A(e))\delta_o\|^2)^{1/2}
 \le d_* \sqrt{10^3 C}\,(1/L+16T/L^2)
 \le d_*\,600\sqrt C\,T/L^2=:\sigma_0.
\]
This error is uniform in \(e\). It also applies on restricting the output to the exterior of \(B_s\).

⟨1⟩4. Put \(g_{\rm sq}(e)=b_s(A_{\rm sq}(e))\). The mean site energy in this square is a centred Gaussian of standard deviation \(s'=1/(5(4L+3))\), independent of the deviations by joint Gaussianity and zero covariance. Conditional on the deviations this variable simply translates the energy argument. Thus \(g_{\rm sq}\) is the convolution of a nonnegative function with that Gaussian. For the Gaussian density \(f\), \(f(z+t')+f(z-t')\ge2e^{-1/2}f(z)\) for \(0\le t'\le s'\), by the hyperbolic cosine formula. Consequently \(g_{\rm sq}(e)\le(\sqrt{\mathrm e}/(2s'))\int_{e-s'}^{e+s'}g_{\rm sq}(v)\,dv\), where \(\mathrm e\) denotes the base of natural logarithms. Step 3 gives both \(g\le2g_{\rm sq}+2\sigma_0^2\) and \(g_{\rm sq}\le2g+2\sigma_0^2\). Combining on this short interval first, then enlarging for the nonnegative \(g\) term only, gives
\[
 g(e)\le 140L\int g(v)\,dv+10\sigma_0^2
 \le 10^7 C d_*^2 s^{-2}(s/T)^{2/5}.
\]
Indeed \(2\sqrt{\mathrm e}/s'\le140L\), \(4\sqrt{\mathrm e}+2<10\), \(L/T\le2(s/T)^{2/5}\) and \(s^2T^2/L^4\le(s/T)^{2/5}\). This proves (2.1) with slack.

⟨1⟩5. For each fixed deterministic cut the spectral projection at its singleton vanishes almost surely by A1 at every site and positivity. The convolutions \(P_T(e)\) thus tend strongly to the sharp cut as \(T\to\infty\), by the approximate identity and bounded convergence of the scalar multipliers, bounded by three. As \(T\downarrow0\) they tend strongly to \(\mathbf1/2\) by evenness and scaling of the kernels. Both limits hold in the mean square column norm by boundedness.

- ⟨2⟩1. Telescope at \(T,2T,\ldots\) to prove the first line of (2.2), using \(1/(1-2^{-1/5})<8\).
- ⟨2⟩2. For the second line telescope the difference of cuts on the whole ladder \(T=2^k s,\ k\in\mathbb Z\). For \(T<s\), the sum of \(Th\) is \(sh\). For \(s\le T<1/h\), sum \(Th(s/T)^{1/5}\le (sh)^{1/5}(Th)^{4/5}\), costing at most \(3(sh)^{1/5}\) in total. For \(T\ge1/h\) the sum of \((s/T)^{1/5}\) is at most \(8(sh)^{1/5}\). Use \(sh\le1\) and the triangle inequality. **QED** by steps 1–5.

The second bound of (2.2) is a uniform improvement over transferring the whole plateau bound whenever the spectral width is \(o(1/s)\). Taking the sharp limit before summing the errors without decomposing in time would not give this improvement.


## 3. A finite index and the cost of changing it

Use the centre \(a=(1/2,1/2)\), or any lattice translate. Let \(q=10^6\), \(s\ge1\) integer, \(L=qs\), and write
\[
 t_x=\min(|x-a|_2/L,\pi/2),\quad z_x=(x-a)/|x-a|_2\ \text{in complex notation},
 \quad c_x=\cos t_x,\quad w_x=z_x\sqrt{1-c_x^4}.
\]
For an orthogonal projection \(P'\), write \(G=2P'-1\) and
\[
 S_{a,L}(P')=\begin{pmatrix}cGc&\bar w\\w&-cGc\end{pmatrix}.
\]
Count the strictly positive eigenvalues on the two copies of \(\{|x-a|_2\le2L\}\) and subtract the one-copy dimension, calling the result \(i_{a,L}(P')\). Outside this disk the matrix acts separately at each site with eigenvalues \(1,-1\). Enlarging the finite part by full site pairs therefore does not change the count.

Let \(S_s^{\rm cut}\) denote the displacement multiplier that multiplies each coordinate difference \(n\) by
\[
 s^{-1}\#\{j\in\{0,\dots,s-1\}:-s\le j+n\le 2s-1\},
\]
using the product over coordinates. It equals one through distance \(s\), vanishes from \(2s\) and lies in \([0,1]\). Its operator norm as a map on bounded operators is at most three. Indeed each Fourier polynomial is a product of the two interval polynomials with one conjugated, divided by \(s\), with normalised \(L^1\) norm at most \(\sqrt3\) by Parseval and Cauchy–Schwarz. Integrate the two-dimensional diagonal phase conjugations against the product kernel. Rectangular restrictions obey the same bound. Define
\[
 H_{a,s}(P')=\|\mathbf1_{\{|x-a|_2\le10qs\}}(P'-S_s^{\rm cut}P')\|.
\]
All unsubscripted matrix norms here are operator norms. We call the test good at \(s\) if \(H_{a,s}(P')\le10^{-4}\). For a covariant projection,
\[
 \Pr\{\text{failure at }s\}\le 10^{23}s^2 b_s(P').                    \tag{3.1}
\]
Indeed the squared norm is bounded by the squared Hilbert–Schmidt norm. There are at most \((20qs+2)^2\) rows and each expected row square costs at most \(b_s(P')\) by covariance and adjunction. Markov's inequality gives (3.1).

**Lemma 3 (finite comparison).**

1. On a good test \(S_{a,L}\) has gap \((-1/2,1/2)\) and its integer is unchanged throughout doubling the scale, including linear interpolation. Moving the centre by a vector of length at most \(2L\) is allowed in the same comparison.
2. Suppose \(P'\) is covariant and satisfies (3.2) below. Almost surely all large dyadic \(s\) at \(a\) give good tests and the limiting integer equals the multiplicity at \(+1\) minus that at \(-1\) of the compact difference \(P'-\bar zP'z\). In particular it equals \(-\mathfrak c(P')\) on the exponential projections of **mk-marker** (REVIEW58 A5).
3. For orthogonal covariant projections \(P_1,P_2\) satisfying (3.2), the limiting integers add almost surely. Their sum projection also satisfies (3.2) by the squared triangle inequality.

*Proof.* ⟨1⟩1. On interpolating the radius between \(L\) and \(2L\) and moving the centre as stated, \(c,w\) are respectively \(1/L,6/L\)-Lipschitz and \(c\) vanishes outside the original radius \(6L\). For \(w\) the radial amplitude is \(\sin t\sqrt{1+\cos^2t}\), of derivative at most three and at most \(\sqrt2\) times the radius divided by \(L\). Normalised phases differ by at most twice the distance divided by the greater radius. Set \(w=0\) at a lattice centre, obtaining continuity.

- ⟨2⟩1. Let \(G'=2S_s^{\rm cut}P'-1\). For either multiplier \(f=c,w\), \(\|[G',f]\|\le25\cdot7\cdot6\cdot5s/L<.006\). Tile by squares of side \(s\), split by the 25 possible tile displacements, and for each contributing pair subtract the value at the first tile centre on both sides. The sum of the maximal distances in the two tiles from this centre is at most \(5s\). Each block of \(G'\) costs at most seven and blocks for a given tile displacement have disjoint domains and disjoint ranges.
- ⟨2⟩2. Write \(D=cGc\). The diagonal error of \(S^2-1\) is \(cG[c^2,G]c\) and the off-diagonal error has norm \(\|c[G,w]c\|\). Use the preceding bounds on \(G'\), \(\|[G',c^2]\|\le 2\|[G',c]\|\) and \(\|(G-G')c\|,\|c(G-G')\|\le2\cdot10^{-4}\). The errors are at most \(.0124,.0064\), respectively. Thus \(S^2\ge1/4\). A common finite part contains the supports of \(c\) throughout interpolation, so the count cannot change.

⟨1⟩2. The hypothesis in assertions 2 and 3 is
\[
 \sum_{s=1,2,4,\dots}s^2 b_s(P')<\infty                            \tag{3.2}
\]
for each covariant projection used. We verify the required compactness directly.

- ⟨2⟩1. For dyadic \(s\), set \(B=(S_{2s}^{\rm cut}-S_s^{\rm cut})P'\). Each row has expected squared norm at most \(b_s(P')\), range at most \(4s\), and \(\|B\|\le6\). Split output rows inside \(|x-a|_\infty<16s\) and on the shells \(16s\,2^k\le |x-a|_\infty<32s\,2^k\) for \(k\ge0\). The expected squared Hilbert–Schmidt norm of each row part of \([z,B]\) is at most \(66^2s^2b_s(P')\). On the inner part use \(33^2s^2\) rows and phase difference two. On a shell use at most \((66s\,2^k)^2\) rows and phase difference \(\le2^{-k}\) by normalisation and the displacement bound.
- ⟨2⟩2. For the inner part, or for fixed \(k\), entries have overlap at most two across dyadic \(s\) by displacement support \(s<r(x-y)<4s\). By (3.2) and Tonelli the sum for that part converges in Hilbert–Schmidt norm almost surely, by the overlap bound on tails. Also the shell part at \(k\) has norm at most \(10^4 2^{-k}\), by the block proof of step 1.1 with side \(4s\) and nine displacements. Indeed subtract the phase at one selected output site, using a distance at most \(8\sqrt2 s\) to points of the two tiles and the selected site's radius at least \(16s2^k\). For fixed \(k\) split dyadic exponents into even and odd. The row sets as well as the column supports are disjoint within each parity, since \(4(16\cdot2^k-4)>32\cdot2^k+4\). Thus the summed norm at \(k\) is at most \(2\cdot10^4 2^{-k}\), also for partial sums. The same compactness for \(S_1^{\rm cut}P'\) follows from finite displacement range and vanishing phase differences at infinity along each fixed displacement. Telescoping and entrywise identification prove compactness of \([z,P']\). By (3.1), (3.2) also gives eventual goodness by the summable union bound.

⟨1⟩3. Put \(P''=\bar zP'z,\ G_1=2P''-1\). At a large good scale conjugate the second copy by \(\bar z\). Deform the resulting matrix by replacing \(c\) with \(c_b=\cos(bt_x)\) and the now real off-diagonal with \(w_b=\sqrt{1-c_b^4}\), \(0\le b\le1\). Its blocks on the diagonal are \(c_b G c_b,-c_b G_1 c_b\). Use as reference the same matrix with \(G_1\) replaced by \(G\). Both paths are norm continuous and differ by a compact operator.

- ⟨2⟩1. The multipliers are constant off the disk of radius \(2L\), of Lipschitz bound at most \(6/L\). After subtracting the exterior constant they have modulus at most one. Step 1.1 and goodness give commutator norms at most \(.0064\) for each multiplier against \(G\) or \(G_1\), the latter by phase conjugation. In the square of the matrix the diagonal errors are at most \(.0128\), and the off-diagonal error at most \(.0064+\|w_b(G-G_1)\|\), by writing \(G w_b-w_bG_1=[G,w_b]+w_b(G-G_1)\). The last term tends to zero uniformly in \(b\) by compactness, since \(w_b\to0\) strongly uniformly by bounded convergence on each vector. Thus both paths have absolute gap at least \(1/2\) for all sufficiently large dyadic scales.
- ⟨2⟩2. Their positive spectral projections differ compactly and continuously by approximating the same continuous extension of the positive indicator across the gap by polynomials. For projections \(M',N'\) with compact difference, the integer of that difference is locally constant under norm-continuous deformations through such pairs. Indeed \(M'+N'-1\) anticommutes with the difference and squares to one minus its square. Nonzero eigenvalues strictly between the endpoints pair with their negatives with equal multiplicity. Choose \(0<\gamma<1\) avoiding the spectrum at both signs. The integer equals the difference of the finite ranks above \(\gamma\) and below \(-\gamma\). These ranks are locally constant by continuous functional calculus and injectivity of one projection restricted to the range of another at norm distance below one.
- ⟨2⟩3. At \(b=0\) the difference is \(0\oplus(P'-P'')\). At \(b=1\) the two matrices agree off the finite part and the reference has equal sign counts on it by anticommutation with \(\left(\begin{smallmatrix}0&-i\\ i&0\end{smallmatrix}\right)\). The integer thus equals \(i_{a,L}(P')\), constant at subsequent good scales by step 1. On exponential projections the pairing gives the trace of the cube. Conjugation by \(z\) gives \(zP'\bar z-P'\), the negative of the difference in A5, proving the sign.

⟨1⟩4. For additivity use two copies of the physical space, starting with the diagonal projection \(\operatorname{diag}(P_1+P_2,0)\). Conjugate it by the rotation of the two copies through angle \(\theta\) on the \(P_2\) subspace, identity on the complement, \(0\le\theta\le\pi/2\). The commutator of this unitary with the doubled phase is compact by step 2. Thus the differences of each deformed projection and its conjugate by the doubled phase are compact and continuous. Their integer is constant by step 3.2. The final projection is \(\operatorname{diag}(P_1,P_2)\), whose two integers add by direct sum. **QED** by steps 1–4 with (3.2).


## 4. The staircase and simultaneous scale selection

For a fixed deterministic projection satisfying (3.2) with the Gaussian shift covariance, or a random covariant one on the same field, let \(\iota(P')\) denote the negative limiting integer of Lemma 3. This sign gives the marker convention in A5.

**Lemma 4 (cuts and increments, under (S)).** On a full-measure Borel set \(\mathcal G\subset\mathbb R\), \(c(e)=\iota(P(e))\) is a deterministic integer. Take \(\mathcal G\) to be all energies satisfying (3.2) for the cut. For two such endpoints \(e_1<e_2\) and \(Q=\mathsf P_{(e_1,e_2]}\), one has \(\iota(Q)=c(e_2)-c(e_1)\). Also
\[
 \int_{\mathbb R} b_s(P(e))\,de\le 10^5 C/s^3
 \quad(s\ge1),\qquad
 b_s(f(K))\le 10^3 D_{\lfloor s/3\rfloor}(I)\quad(s\ge3,\ |f|\le\mathbf1_I).
                                                                    \tag{4.1}
\]
The second bound holds for every deterministic bounded Borel test as indicated. In particular disjoint intervals can be summed. The first estimate is for the sharp cuts.

*Proof.* ⟨1⟩1. For \(x\ne o\) the complex spectral measure \(\omega_{xo}\) has mass zero, total variation at most one by spectral Cauchy–Schwarz, and first absolute moment at most \(\|K\delta_o\|\) by the same estimate with weight on the second vector. Its cumulative is bounded and integrable by integrating the left and right tails on the two half-lines. Fourier transformation of its distributional derivative followed by Plancherel, Tonelli and Lemma 1 gives
\[
 \int b_s(P(e))\,de=\frac1\pi\int_0^\infty p(s,u)\frac{du}{u^2}.
\]
Through \(s/32\) the right side before division by \(\pi\) costs at most \(128\cdot4^{-s}/(s(2s-1))\), and afterwards at most \(32\cdot10^3 C/s^3\) by Lemma 1. This gives the first estimate.

⟨1⟩2. The dyadic series in (3.2) is therefore integrable in the cut. At each good energy the eventual count is the same at all lattice translates of \(a\) almost surely, by intersecting countably many full-measure events and using the moving-centre part of Lemma 3 at sufficiently large scales. Magnetic translation of the field conjugates the counting matrices at corresponding centres by diagonal phases after translation. The limit is thus shift invariant and deterministic by independence. Indeed invariant events can be approximated in probability by cylinder events independent of sufficiently far translates, so have probability equal to its square. Every finite count is jointly measurable in field and energy by spectral measurability and finite matrix continuity. Taking the integer with probability one as the eventual count on \(\mathcal G\) gives a Borel representative. The difference projection satisfies (3.2) by the squared triangle inequality. Additivity in Lemma 3 proves the increment formula.

⟨1⟩3. For the second estimate of (4.1) put \(r=\lfloor s/3\rfloor\). Give every site \(y\) labels \((y,E)\) for the atoms in \(I\) and use the map \(W(x,(y,E))=\mathsf P_{\{E\}}(x,y)\). Then \(WW^*=\mathsf P_I\) by full mass, the projection identity and orthogonality. Enumeration is measurable by taking the quantiles at all rational probability levels of a convex combination of all site measures with positive deterministic weights, testing for jumps by shrinking intervals and removing repetitions. Every atom has a rational strictly inside its jump. The indices can be permuted under shifts and all site phases are transported at their own sites.

- ⟨2⟩1. Put \(W'=S_r^{\rm cut}W\). Then \(\|W'\|\le3\), and the expected squared norm of the row at zero of \(W-W'\) is at most \(D_r(I)\) by the multiplier and Hermiticity. For the column at \(o\) of \(f(K)=W f^\# W^*\), with \(f^\#(y,E)=f(E)\), replacing the first \(W\) by \(W'\) costs at most \(\sqrt{D_r(I)}\) in root mean square. Indeed the product error is covariant, so mean row and column squares agree by translation, and the factors after the row are contractions.
- ⟨2⟩2. Restrict \(W^*\delta_o\) to labels with \(y\in B_r\). This costs at most \(3\sqrt{D_r(I)}\) more after applying \(W'f^\#\). The approximation vanishes outside \(B_{3r}\). Thus the squared error is at most \(16D_r(I)\), sufficient for (4.1). All sums of squares used here pass by Tonelli. **QED** by steps 1–3.

Fix for the rest of the chapter an allowed exceptional probability \(0<\varepsilon\le1/10\). All constants are deliberately loose. Put
\[
 A=(10^{60} C/\varepsilon)^{10},\qquad
 r_0=\lceil A^4\rceil,\qquad
 \mathcal S_r=\{s=1,2,4,\dots:r/A\le s\le Ar\}.
\]
For \(e\in\mathcal G\) write
\[
 B_r(e)=10^{23}\sum_{s>Ar,\ s\ {\rm dyadic}} s^2 b_s(P(e)).
\]
In this one formula and its uses \(B_r(e)\) is a scalar function of a cut, distinguished from the spatial ball \(B_r\) by its argument. Then \(\int B_r(e)\,de\le 2\cdot10^{28} C/(Ar)\) by (4.1). Call a cut admissible at \(r\) if it belongs to \(\mathcal G\) and \(B_r(e)\le\varepsilon/100\). The excluded set has length below \(1/(100r)\), by Markov's inequality.

**Proposition 5 (a local witness, under (S)).** Suppose \(r\ge r_0\) is an integer and \(e_1<e_2\) are admissible, \(e_2-e_1\le 1/r\), \(c(e_1)\ne c(e_2)\). For \(Q=\mathsf P_{(e_1,e_2]}\),
\[
 \Pr\{\exists s\in\mathcal S_r:\ H_{a,s}(Q)>10^{-4}\}\ge1-\varepsilon/4.
                                                                    \tag{4.2}
\]
Consequently \(D_{\lfloor r/(4A)\rfloor}((e_1,e_2])\ge10^{-30}/(A^2 r^2)\).

*Proof.* ⟨1⟩1. On the initial disk of radius \(2q\), the count for the zero projection is zero and its matrix is an involution by the scalar formula. For \(Q\), if the disk compression has norm below \(1/4\) the count remains zero by a perturbation of norm below \(1/2\). The probability of failure is at most \(4(4q+2)^2\cdot2/r<\varepsilon/100\) by positivity, the first-moment trace bound A1 and \(r\ge r_0\).

⟨1⟩2. The dyadic tests below \(r/A\) have combined failure probability at most
\[
 10^{37} C \sum_{s<r/A,\ s\ {\rm dyadic}}(s/r)^{2/5}
 \le 5\cdot10^{37} C A^{-2/5}<\varepsilon/100
\]
by (3.1) and the narrow-interval bound (2.2). The dyadic tests above \(Ar\) have total failure probability at most \(2(B_r(e_1)+B_r(e_2))\le4\varepsilon/100\) by (3.1) and subtraction. The limit integer is nonzero by Lemma 4. If the initial integer is zero some doubling must fail by Lemma 3. This proves (4.2).

⟨1⟩3. Combining (3.1), (4.1) and \(\sum_{s\in\mathcal S_r}s^2\le2 A^2 r^2\) bounds the probability in (4.2) above by \(2\cdot10^{26} A^2 r^2 D_{\lfloor r/(4A)\rfloor}((e_1,e_2])\), since \(\lfloor s/3\rfloor\ge\lfloor r/(4A)\rfloor\). This proves the last assertion. **QED** by steps 1–3.

**Corollary 6 (finitely many fixed jumps, under (S)).** On \(\mathcal G\) the marker has at most \(10^{33}CA^4\) changes along any strictly ordered finite list, counting a change once whatever its magnitude. Up to isolated point values it is an integer staircase with finitely many jumps and absolute variation at least four. At every jump \(e_*\), for every sufficiently large integer \(r\), there are admissible endpoints
\[
 e_1\in(e_*-1/(2r),e_*-1/(4r)),\qquad e_2\in(e_*+1/(4r),e_*+1/(2r))
                                                                    \tag{4.3}
\]
having the one-sided integer values. It suffices that \(r\ge r_0\) and \(1/r\) be smaller than the distance to every other distinct jump.

*Proof.* ⟨1⟩1. For any fixed finite list of distinct cuts in \(\mathcal G\), each is admissible eventually by its own summability in (3.2). Take \(r\) large enough for that and the spacing to exceed \(2/r\). Subdivide each gap into equal pieces of lengths in \([1/(3r),1/(2r)]\) by using the ceiling of twice \(r\) times the gap length. Shift every interior point by at most \(1/(16r)\) to an admissible cut, possible by the excluded-length estimate. The new cuts are strictly ordered and spaced by at most \(1/r\). Each original change forces a change on at least one subinterval. By Proposition 5, summing over disjoint such intervals gives a total charge of at least the number of changes times \(10^{-30}/(A^2r^2)\). It is at most \(D_{\lfloor r/(4A)\rfloor}\le64 CA^2/r^2\) by (S), proving the count.

⟨1⟩2. Choose a list attaining the maximum number of changes and remove consecutive repetitions. Outside its extremes the values are constant up to the nearest extreme by maximality. Between two successive points only their two values can occur, since a third would allow an extra change. An occurrence of the right value cannot precede one of the left value there, since insertion of both adds two changes. Thus only finitely many separating locations occur. Disregard their point values and merge coincident locations to obtain the asserted staircase on a full-measure set.

⟨1⟩3. Choose the certified strips about \(\pm(1+\sqrt3)/2\) of half-width \(.003\) and outer strips \([-6,-5]\), \([5,6]\). By **me-gap**, **me-moments**, **me-certificate**, **mk-marker**, **mk-third** (REVIEW58 A2–A5, A10) the projections have exponential envelopes, and the successive values are \(0,c_*,-c_*,0\) with \(|c_*|\ge1\). This uses the checked certificate with its recorded computer-assisted scope and the clean outer values continued along the coupling path. Lemma 3 identifies the sign. Since the strips have positive lengths, the variation is at least \(4|c_*|\). Each interval in (4.3) has length \(1/(4r)\) so contains an admissible cut with the indicated value by the measure estimate. **QED** by steps 1–3.


## 5. A typical block and the atoms that carry it

Keep (S), a fixed jump \(e_*\), \(r\) as in Corollary 6, and any endpoints (4.3) supplied there. Define
\[
 m=\lfloor r/(16A)\rfloor,\quad d=4m,\quad T=A^5r,\quad
 \Lambda=\{x:|x-a|_\infty\le 20qAr\},\quad
 I_r=\{E:A^{-5}/r<|E-e_*|\le1/r\}.
\]
The sets, including the endpoints, are deterministic. Write \(Q^\circ=\mathsf P_{(e_1,e_2]\cap I_r}\), \(F=P_T(e_2)-P_T(e_1)\), and let \(f_r\) be the convolution of \(\mathbf1_{(e_1,e_2]\cap I_r}\) with four copies of the uniform probability density on \([-1/(4T),1/(4T)]\). For any operator \(B\) put
\[
 Z(B)=\sum_{x\in\Lambda}\sum_{r(y-x)>d}|B(y,x)|^2 .
\]
In this expression \(r(y-x)=|y-x|_\infty\), as throughout. There are fewer than \(10^{16}A^2r^2\) sites in \(\Lambda\).

For a normalized eigenvector \(\psi\), put \(q_m(\psi)=1-\max_y\sum_{x\in y+B_m}|\psi(x)|^2\). The maximum exists since the masses vanish at infinity. Denote by \(Q^+\) the subprojection of \(Q^\circ\) on eigenvectors with \(q_m\ge A^{-10}/r\). All statements are independent of eigenvector phases. The simplicity input is used for these marks only.

**Theorem 7 (concentration in a spectral annulus).** With probability at least \(1-\varepsilon/2\), for one and the same \(s\in\mathcal S_r\) all of
\[
 B\in\{Q,Q^\circ,Q^+,F,f_r(K),F\mathsf P_{I_r}\}
 \quad\text{satisfy}\quad H_{a,s}(B)>10^{-5},\quad Z(B)>10^{-10}.      \tag{5.1}
\]
Here \(H\) uses the same formula also for nonprojections. For each of these operators there are a tile \(D\subset\Lambda\) of side \(\lfloor r/(100A)\rfloor\) and a coordinate half-plane \(D'\) separated from \(D\) along that coordinate by at least \(d\), with
\[
 \|\mathbf1_{D'}B\mathbf1_D\|>A^{-4}.
                                                                      \tag{5.2}
\]
The tile and direction can depend on \(B\) and the sample. In particular
\[
 b_d(B)\ge A^{-3}/r^2,\qquad
 \mathbb E\sum_{\psi\in Q^+}|\psi(o)|^2 q_m(\psi)\ge A^{-4}/r^2.
                                                                      \tag{5.3}
\]
Sums over a projection use one normalized vector per atom in it. The annulus in energy and the order \(1/r\) minimum loss are simultaneous.

*Proof.* ⟨1⟩1. For a self-adjoint covariant \(B\),
\[
 \mathbb E\sum_{s\in\mathcal S_r}H_{a,s}(B)^2
 \le 10^{15}\sum_{s\in\mathcal S_r}s^2 b_s(B).
\]
Use the row argument of (3.1). We give bounds for the differences from \(Q\).

- ⟨2⟩1. Removing the central interval costs at most \(10^7\sqrt C\,s^{-1}(2s/T)^{1/5}\) in \(\sqrt{b_s}\), by (2.2). Smoothing \(Q^\circ\) to \(f_r(K)\) costs at most four times this, by the four moved endpoints, averaging and Minkowski. Smoothing \(Q\) to \(F\) costs at most \(2\cdot10^6\sqrt C\,s^{-1}(s/T)^{1/5}\).
- ⟨2⟩2. On the central interval \(|E-e_*|\le1/T\) the scalar \(F(E)\) differs from one by at most \(100 r/T\), and outside \(|E-e_*|\le1/r\) it has modulus at most \(100r/T\). Indeed the distance to either endpoint is at least \(1/(8r)\) there. The tent of width parameter \(b\) has inverse transform \((1-\cos(bx))/(\pi b x^2)\), so the absolute tail of \(k_T\) beyond \(1/(8r)\) is at most \(100r/T\). Thus \(F(1-\mathsf P_{I_r})\) differs from the central projection by a scalar test bounded by \(100r/T\). Its error in \(\sqrt{b_s}\) is at most \(10^5\sqrt C\,s^{-1} r/T\) by (4.1) and (S). Endpoints at deterministic energies can be ignored almost surely by A1.

⟨1⟩2. We give a second transfer estimate, valid for any covariantly selected family of simple atoms with sum \(P_0\),
\[
 b_{4m}(P_0)\le16\,\mathbb E\sum_{\psi\in P_0}|\psi(o)|^2 q_m(\psi).    \tag{5.4}
\]
- ⟨2⟩1. Choose for each atom the lexicographically first maximizing centre \(y_\psi\). The maximizing set is finite and nonempty. The choices are measurable by the enumeration in Lemma 4, using diagonal entries of the singleton projections. Choose a measurable phase by the first nonzero site in a fixed enumeration. The column map \(W\) with columns \(\psi\) is a contraction by orthogonality. Under translations it transforms by magnetic translation, a label permutation and column phases. The cut map \(W'=S_m^{\rm cut}W\), using column positions \(y_\psi\), has norm at most three by the same phase integral as in §3, even with repeated centres.
- ⟨2⟩2. The mean squared row error is bounded by the expected mass at the origin outside the assigned balls. This equals the expectation in (5.4) without the factor 16. Indeed send from \(x\) to \(y\) the weight \(\sum_\psi|\psi(x)|^2|\psi(y)|^2\mathbf1_{\{r(y-y_\psi)>m\}}\). Its mean incoming and outgoing totals agree by translation and Tonelli. The product error \(WW^*-W'W'^*=(W-W')W^*+W'(W-W')^*\) has root mean square column norm at most four times the root mean square row error, by row-column exchange for the first covariant product and the operator bound for the second. The approximation has range at most \(4m\), proving (5.4).
- ⟨2⟩3. Applied to \(Q^\circ-Q^+\), (5.4) gives \(b_s\le 32 A^{-10}/r^2\) on the ladder by A1 and \(s\ge4m\).

⟨1⟩3. For each difference \(B-Q\) in (5.1), steps 1–2 and the squared triangle inequality give
\[
 b_s(B-Q)\le 10^{18}C\,s^{-2}((s/T)^{2/5}+ A^{-10})
                   +100 A^{-10}/r^2.
\]
In summing the \(s^{-2}A^{-10}\) term one must avoid a logarithm growing with \(r\). The ladder has at most \(2+2\log_2 A\) elements. Also \(\sum(s/T)^{2/5}\le5 A^{-8/5}\), \(\sum s^2\le2 A^2 r^2\). Markov's inequality at \(10^{-5}\), step 1 and a union bound over the six tests cost at most \(10^{46}C A^{-1}<\varepsilon/4\). Proposition 5 and the reverse triangle inequality give the common scale. On each test \(H^2\le Z\) by self-adjointness, the multiplier bound on entries and \(s\ge d\). Taking expectations gives the first assertion of (5.3), since \(\mathbb EZ=|\Lambda| b_d\). The second follows from (5.4).

⟨1⟩4. Tile the lattice at the stated side length. At most \(10^{22}A^4\) tiles meet the row disk of \(H\), by enclosing it in a square of side \(20qAr+2\) and using tile side at least \(r/(200A)\). Each lies in \(\Lambda\). For a tile \(D\), entries to sites within sup distance \(d\) of \(D\) vanish after the complementary multiplier, because \(d+r/(100A)<s\). The remainder is covered by four coordinate half-planes, which can be made disjoint by restriction. The complementary multiplier costs at most four in operator norm. Thus if (5.2) fails for every tile and direction, each row block costs at most \(16A^{-4}\), using adjunction. Stacking them costs at most \(16\cdot10^{11}A^{-2}<10^{-5}\), by summing squared output norms. This contradicts the test. **QED** by steps 1–4.


## 6. Every translated time window in the same sample

Enlarge the launch region to \(\Gamma=\{x:|x-a|_\infty\le A^{10}r\}\) and put
\[
 Z_m^\Gamma(B)=\sum_{x\in\Gamma}\sum_{r(y-x)>m}|B(y,x)|^2,\qquad
 N_m^\Gamma(B)=\sup_{D_0\subset\Gamma}
  \|\mathbf1_{\{\operatorname{dist}_\infty(y,D_0)>m\}} B\mathbf1_{D_0}\|.
\]
The empty set costs zero. We have \((N_m^\Gamma)^2\le Z_m^\Gamma\) by Hilbert–Schmidt domination. For a finite time interval \(W\) let \(\langle\cdot\rangle_W\) denote uniform averaging.

**Theorem 8 (linear time, under (S)).** With probability at least \(1-\varepsilon\), simultaneously for \(P_0=1,\mathsf P_{I_r}\) and **all** real time intervals \(W\) of length at least \(8T\),
\[
 \left\langle (N_m^\Gamma(U(u)P_0))^2\right\rangle_W\ge A^{-20}.
                                                                    \tag{6.1}
\]
In each such interval the set where \(N_m^\Gamma(U(u)P_0)\ge A^{-10}/2\) has relative measure at least \(A^{-20}/2\). At a single launch site in the ensemble,
\[
 \left\langle b_m(U(u)P_0)\right\rangle_W\ge A^{-41}/r^2.              \tag{6.2}
\]
The ordinary, unfiltered conclusion is about propagation from an initially bounded region. The filtered variant includes the initial tails of its spectral projection.

*Proof.* ⟨1⟩1. On a further event of probability at least \(1-\varepsilon/2\) each of \(F P_0\) has \(\|\mathbf1_{\Gamma^c}F P_0\mathbf1_\Lambda\|\le A^{-4}/2\). Indeed \(\|F\|_\infty\le3\) as a scalar multiplier. The expected squared Hilbert–Schmidt norm is at most \(|\Lambda|\,9\cdot10^3 C/\lfloor A^{10}r/7\rfloor^2\) by separation, (4.1) and (S). The sum of both Markov bounds is at most \(10^{24} C A^{-10}<\varepsilon/2\). Intersect with Theorem 7. We have for each choice of \(P_0\) two sets \(D_1,D_2\subset\Gamma\) separated by at least \(4m\), with \(\|\mathbf1_{D_2}F P_0\mathbf1_{D_1}\|\ge A^{-4}/2\), by restricting (5.2).

⟨1⟩2. Write \(F=\int_{-2T}^{2T}a(u)U(u)\,du\), with \(a(u)=l(u/T)\int_{e_1}^{e_2} e^{iuv}\,dv/(2\pi)\), so \(|a(u)|\le 1/r\) by (4.3). This follows by scalar Fourier inversion and spectral integration. Put \(n(v)=N_m^\Gamma(U(v)P_0)\). For every \(v,u\),
\[
 U(u)P_0=(U(v)P_0)^* (U(v+u)P_0),\qquad
 \|\mathbf1_{D_2}U(u)P_0\mathbf1_{D_1}\|\le n(v)+n(v+u).
\]
Indeed restrict the two forward outputs to their respective \(m\)-neighbourhoods. Their inner product vanishes, and removing these restrictions costs the two displayed errors by contraction. Thus both terms concern forward launches. No samplewise reciprocity or probability estimate uniformised over translates is needed.

⟨1⟩3. Average the resulting bound on the block in step 1 over \(v\) in \(W\) trimmed by \(2T\) on each side. That interval has length at least \(|W|/2\). Both shifted integrals of \(n\) cost at most twice its average in \(W\), for each \(|u|\le2T\). Hence
\[
 A^{-4}/2\le (16T/r)\langle n\rangle_W .
\]
This gives (6.1) by squaring and Jensen. Use \(n\le1\) for the relative measure. The controls are measurable since the sets of inputs are finite and the evolution is strongly continuous on vectors. The simultaneous assertion follows pointwise from the single event of step 1. Taking expectations by Tonelli gives (6.2) by covariance and \(|\Gamma|\le 10 A^{20}r^2\). **QED** by steps 1–3.

**Corollary 9 (high moments, under (S)).** For \(p>0\) let
\[
 M_p(u)=\mathbb E\sum_x r(x)^p |U(u)(x,o)|^2.
\]
Let \(r_*\ge r_0\) be any integer for which Corollary 6 applies at a fixed jump for all \(r\ge r_*\). Put \(L_*=16 A^5 r_*\). For \(L=|W|\ge L_*\),
\[
 \begin{split}
 \langle M_p\rangle_W&\ge A^{-41}(32 A)^{-p}
 \sum_{\substack{r=2^k r_*,\, k\ge0\\8 A^5r\le L}}
   (1-2^{-p}) r^{p-2},\\
 M_p(u)&\le 10^4 C\,2^p\left(
    \sum_{j=0}^{\lceil\log_2(32(1+|u|))\rceil}2^{j(p-2)}
      +\sum_{j=0}^{\infty} 2^{jp}4^{-2^j}\right).
                                                                    \tag{6.3}
 \end{split}
\]
In particular the ordinary averages from zero have orders \(1,\log L,L^{p-2}\) for \(0<p<2,\ p=2,\ p>2\), respectively. The lower orders hold uniformly under all translations. Positive density in each window is also forced for escape of order \(r^{-2}\) at distance comparable to \(r\).

*Proof.* ⟨1⟩1. For the indicated dyadic \(r\), the thresholds \(m_r=\lfloor r/(16A)\rfloor\) at least double at each step. For each displacement the sum of \((1-2^{-p})m_r^p\) over thresholds strictly below it is at most its \(p\)-th power by a geometric sum. Apply (6.2) and \(m_r\ge r/(32A)\). The smallest term, the number of terms and the largest term give the three respective lower bounds, since the largest radius exceeds \(L/(16A^5)\) unless equality holds, which also suffices.

⟨1⟩2. Bound the contribution of the unit ball by one. On \(2^j<r(x)\le 2^{j+1}\) use Lemma 1 with threshold \(2^j\), using its exponential estimate beyond the indicated finite sum. This proves the upper bound. The last series converges by the ratio test. The first is a geometric sum or the count of its terms. For translations the upper bound depends on the absolute times. Finally \(p(m_r,u)\le 10^3 C(32A)^2/r^2\), so (6.2) gives \(p(m_r,u)\ge A^{-41}/(2r^2)\) on a relative measure of at least \(A^{-41}/(2\cdot10^3 C(32 A)^2)\) by splitting the integral. **QED** by steps 1–2.


## 7. A current estimate for nested energy intervals

Let \(X_j\) be coordinate multiplication and \(\partial_j=[X_j,\cdot]\) in the entry sense. Write \(V_j^{\rm cur}=i[K,X_j]\), so \(\partial_j K=iV_j^{\rm cur}\). These currents have norm at most two, by the two unit hops in that direction. Write \(g=E-E'\). We use the current measure convention
\[
 \mathcal J_{ij}(B\times D)=\mathcal T(\mathsf P_B V_i^{\rm cur}
                  \mathsf P_D V_j^{\rm cur}),\qquad
 \mathcal J=\mathcal J_{11}+\mathcal J_{22}.
\]
In this section \(\|\cdot\|_2\) is the tracial Hilbert norm, not a sample Hilbert–Schmidt norm. Set \(K_0=10^{25}C\).

**Theorem 10 (a uniform estimate, under (S)).** These are finite measures with \(\mathcal J\) positive symmetric of mass four and \(2|\Im\mathcal J_{12}|\le\mathcal J\) as measures. For all bounded nested intervals \(I\subset J\) of positive lengths \(h\le k\),
\[
 \boxed{\quad \mathcal J(I\times J)\le K_0 k^2(h/k)^{2/5}.\quad}        \tag{7.1}
\]
In particular there is no logarithm in the square bound, including at a jump. For \(0<\delta\le k\),
\[
 \mathcal J\{E\in J,\ |g|\le\delta\}\le18 K_0 k\delta.                \tag{7.2}
\]
No continuity of a current density is assumed.

*Proof.* ⟨1⟩1. Complete the bounded covariant kernels under \(\langle B,D\rangle=\mathcal T(B^*D)\), linear in the second variable. This is the space of mean square columns extended covariantly, since truncating displacements and entry size is dense by dominated convergence and gives bounded kernels by the row and column sums. The adjoint preserves norm, and bounded left and right multiplication have their usual bounds by traciality. Paired products with two Hilbert factors can be cycled by approximation and Cauchy–Schwarz. Left and right spectral multiplications are commuting projection-valued measures. Countable additivity follows by strong convergence on bounded columns and dominated convergence, using adjunction for the right action, then density. Use their joint spectral theorem, with \(E\) on the left. The transpose of the Gram matrix of the two current vectors against this joint measure gives exactly the displayed rectangles by cyclicity. It is positive Hermitian. Energy interchange transposes it. Taking densities relative to the trace gives positive matrices of trace one almost everywhere, by testing a countable dense set. The determinant inequality gives the asserted variation bound. The two current columns each have squared norm two, and each marginal of the trace measure is bounded by \(8\mathcal T(\mathsf P_\cdot)\).

⟨1⟩2. There is no diagonal mass. Conjugate \(K\) by \(e^{ivX_j}\). The domain is invariant and the change is a bounded norm-differentiable change in hopping. Differentiating the propagator by the bounded perturbation integral gives
\[
 \partial_j U(u)=\int_0^u U(u-w)V_j^{\rm cur}U(w)\,dw .
\]
Indeed the difference of the propagators is the integral with the changed evolution on the left, the generator change times \(-i\) in the middle and the original evolution on the right, by differentiation on the common domain. Its norm is at most \(|u|\) times the norm of the change, justifying division and passage to the derivative. The integral is oriented for negative \(u\). In the joint Hilbert space it acts on \(V_j^{\rm cur}\) by \(e^{-iuE}\int_0^u e^{iwg}dw\), by strong Riemann integration on columns with bounded norms. Hence
\[
 u^2\mathcal J\{g=0\}\le\sum_j\|\partial_j U(u)\|_2^2\le2 M_2(u).
\]
The upper proof in (6.3) gives \(M_2(u)=O_C(1+\log(1+|u|))\), proving the claim by division and passage to infinity.

⟨1⟩3. First bound \(\mathcal J(I\times(J\setminus I))\) for \(k\le1/8\). Write \(P=\mathsf P_I,\ L=\lfloor 1/k\rfloor\) and
\[
 \theta(z)=\min(1,(2-r(z)/L)_+),\qquad
 B_j(x,y)=(x_j-y_j)\theta(x-y)P(x,y).
\]
This is a bounded finite-range kernel for each \(L\). The point of the cutoff is to test the commutator equation inside the narrow square before paying for large spatial displacements.

- ⟨2⟩1. For all \(s\ge1\),
\[
 b_s(P)\le 10^{14}C s^{-2}(s h)^{2/5}.
\]
For \(sh\le1\) use (2.2), otherwise (4.1) and (S), using one for \(s<3\). On the unit ball use \(\mathcal T(P)\le2h\). On dyadic shells \(s<r(z)\le2s\) up to \(2L\), bound the weighted square by \(4s^2b_s(P)\). Summing the powers through \(s<2L\) gives \(\|B_j\|_2\le10^9\sqrt C(h/k)^{1/5}\), since \(\sum_{s<2L,\ {\rm dyadic}}s^{2/5}\le5(2L)^{2/5}\) and \(h\le(h/k)^{2/5}\).
- ⟨2⟩2. In the joint space, multiplication of \(B_j\) by \(g\) is its kernel commutator with \(K\). Indeed \(K\) itself has finite tracial square \(4+1/25\). Truncate its spectrum at \(\pm n\), replacing its tails by zero. The two products with \(B_j\) converge in the Hilbert space by bounded multiplication and the spectral theorem. They have the claimed kernels, since \(B_j\) has finite range and uniformly bounded entries, so finite sums of entries converge in mean square by covariance. This verifies the domain of both unbounded multipliers. The equality \(KP=PK\) also holds entrywise by the spectral theorem on the domain of \(K\).
- ⟨2⟩3. Writing \(z=x-y\), \(\beta(z)=z_j\theta(z)\), subtract \(\beta(z)[K,P](x,y)=0\) from \([K,B_j](x,y)\). The resulting sum runs over the four unit vectors with signs \(v=\pm e_1^{\rm coord},\pm e_2^{\rm coord}\) and has terms
\[
 (\beta(z+v)-\beta(z))
 \big(K(x,x+v)P(x+v,y)-P(x,y-v)K(y-v,y)\big).
\]
Replacing the coefficient by \(v_j\) gives \([[K,X_j],P]=-i[V_j^{\rm cur},P]\). The error coefficient vanishes for \(r(z)\le L-1\) and is at most five in modulus by the \(1/L\) Lipschitz bound and support through \(2L\). Thus
\[
 \|[K,B_j]+i[V_j^{\rm cur},P]\|_2
 \le40\sqrt{b_{L-2}(P)}
 \le 10^{10}\sqrt C\, k(h/k)^{1/5},
\]
using translation for the shifted column, \(1/(2k)\le L-2\le1/k\), and step 3.1. This is where unit hopping range is essential.
- ⟨2⟩4. Project in the joint space to \(I\times(J\setminus I)\). The commutator with \(P\) there is the negative of the current, and \(|g|\le k\). The preceding estimates and step 3.1 bound the norm of the projected current by \(2\cdot10^{10}\sqrt C\,k(h/k)^{1/5}\). Square and sum over \(j\) to get the exterior estimate with \(10^{21}C\) in place of \(K_0\).

⟨1⟩4. Partition \(I\) into dyadic halves recursively. At level \(n\), each of \(2^n\) parent intervals of length \(h2^{-n}\) contributes at most \(2\cdot10^{21}C(h2^{-n})^2\) on the opposite child rectangles by step 3, using the parent for \(J\). They partition \(I^2\) off the diagonal, with endpoints harmless by the marginal bound and A1. Summing and using step 2 gives \(\mathcal J(I^2)\le4\cdot10^{21}C h^2\). This plus step 3 proves (7.1) for \(k\le1/8\). For \(k>1/8\) use the marginal bound \(16h\le128 k^2(h/k)^{2/5}\). Cover \(J\) by at most \(2k/\delta\) intervals of length \(\delta\), enlarging each by \(\delta\) on either side. Their squares cover the set in (7.2), giving its bound. **QED** by steps 1–4.


## 8. Current of fixed operator size in typical regions

Consider the following deterministic list at a jump and radius as in §5. Put
\[
 H=A^{20},\quad \delta=A^{-400},\quad
 J_r=[e_*-(H+2)/r,e_*+(H+2)/r],\qquad
 I_n=J_r\cap\big(e_*+(\delta/r)[n,n+1)\big).
\]
Use nonempty intervals of positive length. Omit \(|n|\le2\). Use ordered pairs \((n,l)\) with \(|n-l|>2\), and set
\[
 W_{jnl}=\mathsf P_{I_n}V_j^{\rm cur}\mathsf P_{I_l},\quad j=1,2,\qquad
 \Gamma_0=\{x:|x-a|_\infty\le A^{405}r\}.
\]
Thus both energy distances from the jump and the energy separation are bounded below by \(\delta/r\) and above by \(2(H+2)/r\).

**Theorem 11 (a singular-value test, under (S)).** For every such \(r\),
\[
 \Pr\!\left\{\max_{j,n,l}\|W_{jnl}\mathbf1_{\Gamma_0}\|\ge A^{-860}\right\}
    \ge1-\varepsilon.                                             \tag{8.1}
\]
For \(p\ge2\) it follows that
\[
 A^{-2540-861p}r^{-2}
 \le\sum_{j,n,l}\mathcal T(|W_{jnl}|^p)
 \le 2^{p-2}K_0 |J_r|^2 .                                        \tag{8.2}
\]
Thus even a fourth-power estimate \(o(r^{-2})\) for the currents compressed to the whole \(J_r\), along a subsequence, would exclude saturation at this jump. This test distinguishes a few coherent transitions from the same trace weight spread over many weak ones.

*Proof.* ⟨1⟩1. On the event of Theorem 7 for \(f=f_r\), some \(j\) satisfies
\[
 \|(\partial_j f(K))\mathbf1_\Lambda\|\ge r A^{-6}.                 \tag{8.3}
\]
- ⟨2⟩1. Write \(f(K)=\int a_f(u)U(u)\,du\) by scalar Fourier inversion. Transformation of the two intervals and the four uniform kernels gives
\[
 |a_f(u)|\le \frac1{2\pi}\min(1/r,4/|u|)\min(1,(4T/|u|)^4).
\]
In particular \(\int |u a_f(u)|\,du\le100T\), and the part on \(|u|>B\ge4T\) costs at most \(100 T(4T/B)^3\), by elementary integration. By Theorem 10 step 2,
\[
 \partial_j f(K)=\mathcal D(V_j^{\rm cur}),\qquad
 \mathcal D(Y)=\int a_f(u)\int_0^u U(u-w)Y U(w)\,dw\,du .
\]
This defines a bounded operator entrywise by strong integration with norm at most \(100T\|Y\|\). In the joint Hilbert space its multiplier is \(i(f(E)-f(E'))/g\) with value \(i f'(E)\) on the diagonal, by integrating the exponentials.
- ⟨2⟩2. Take the coordinate of separation in (5.2) and orient its sign so the output is to the right of the input. If \(\xi\) is the extreme signed input coordinate, conjugating the block of the signed derivative by the left multiplier \(e^{-v(\pm X_j-\xi)}\) on the output and the right multiplier \(e^{v(\pm X_j-\xi)}\) on the input, then integrating \(v\) from zero to infinity, recovers the block of \(f(K)\). Indeed the entry multiplier integrates to the reciprocal of the positive signed displacement. The product of multiplier norms is at most \(e^{-vd}\). Therefore the derivative block costs at least \(d A^{-4}\ge r A^{-6}\). This proves (8.3) with no position domain assumption on half-plane outputs.

⟨1⟩2. Average \(\mathcal D(Y)\) under conjugation by \(U(Sv)\), where \(S=4r/H\), with density \(\rho(v)=c_0(\sin v/v)^4\) normalized to integral one. Denote the result by \(\mathcal B(Y)\). Its multiplier vanishes for \(|g|>H/r\), since the transform of \(\rho\) is supported on \([-4,4]\) by convolution of four interval densities. Its modulus is at most \(100T\). Also \(\int |v|\rho(v)dv\le20\) and \(\int_{|v|>b}\rho(v)dv\le 10 b^{-3}\) for \(b\ge1\), by \(\sin v/v\ge1/2\) through one and the bound \(1/|v|\) afterwards.
- ⟨2⟩1. For the uncompressed current,
\[
 \|\mathcal B(V_j^{\rm cur})-\partial_j f(K)\|\le80 S .
\]
Indeed \(U(t) f(K) U(-t)=f(K)\). Differentiate this identity with respect to the position conjugation used in Theorem 10, using the product rule and \(\|\partial_j U(t)\|\le 2|t|\). The other two terms together cost at most \(4|t|\) since \(0\le f\le1\).
- ⟨2⟩2. The support of \(f\) lies in \(|E-e_*|\le1/r\), so the averaged multiplier is supported in \(J_r^2\). Remove its action on the pairs of bins excluded above, including the omitted central bins and all pairs of index distance at most two. The discarded region lies in the union of a central strip of width \(5\delta/r\) in either energy and \(|g|\le3\delta/r\) in \(J_r^2\). By (7.1)–(7.2), its \(\mathcal J\)-mass is bounded by
\[
 2K_0 |J_r|^2(5\delta/(r|J_r|))^{2/5}+54K_0 |J_r|\delta/r
 \le A^{-100}/r^2 ,
\]
using \(K_0\le A,\ 1/r\le |J_r|\le A^{21}/r\). The sum over both directions of the expected squared Hilbert–Schmidt errors on input \(\Lambda\) is thus at most \(|\Lambda|(100T)^2 A^{-100}/r^2\le A^{-80}r^2\). This uses the joint multiplier formula, linearity and translation of the column norm. With exceptional probability at most \(A^{-66}<\varepsilon/2\) both operator errors there are at most \(r A^{-7}\).
- ⟨2⟩3. On the intersection with (8.3) one direction then has \(\|\sum_{n,l}\mathcal B(W_{jnl})\mathbf1_\Lambda\|\ge rA^{-7}\), by the two error estimates. There are fewer than \(A^{844}\) ordered pairs since the number of bins is at most \(2+r|J_r|/\delta<A^{422}\). At least one term has norm at least \(rA^{-851}\).

⟨1⟩3. For any one \(Y=W_{jnl}\), \(\|Y\|\le2\), and
\[
 \|\mathcal B(Y)\mathbf1_\Lambda\|
 \le100T\|Y\mathbf1_{\Gamma_0}\|+ r A^{-1000}.
\]
In fact first restrict the integrations to \(|u|\le A^{400}r\), \(|v|\le A^{400}\). Their discarded norm is at most
\(200T((4T/(A^{400}r))^3+10 A^{-1200})\) by steps 1–2. In the retained term the evolution on the right of \(Y\) has time \(w-Sv\) of modulus at most \(2A^{400}r\). Inserting the restriction to \(\Gamma_0\) immediately before \(Y\) costs at most \(400T\,2^{-\lfloor A^{404}r\rfloor}\) by Lemma 1 and the distance from \(\Lambda\). These errors sum to at most \(r A^{-1000}\) by \(A\ge10^{600},r\ge1\). Step 2.3 now gives (8.1).

⟨1⟩4. Put \(R_Y=\mathbf1_{[A^{-861},\infty)}(|Y|)\). The event in (8.1) forces for one \(Y\)
\[
 \|R_Y\mathbf1_{\Gamma_0}\|\ge(A^{-860}-A^{-861})/2\ge A^{-861}
\]
by splitting its singular values. Thus \(\sum_Y|\Gamma_0|\mathcal T(R_Y)\ge(1-\varepsilon) A^{-1722}\) by the squared Hilbert–Schmidt upper bound on this norm, expectation and covariance. Use \(|\Gamma_0|\le10 A^{810}r^2\) and \(|Y|^p\ge A^{-861p}R_Y\) for the lower bound. For the upper use \(|Y|^p\le 2^{p-2}|Y|^2\), disjoint rectangles and (7.1). Finally if \(Z_j=\mathsf P_{J_r} V_j^{\rm cur}\mathsf P_{J_r}\), each \(Y=P Z_j Q'\) with subprojections \(P,Q'\) has \(\mathcal T(|Y|^4)\le\mathcal T(|Z_j|^4)\). Indeed \(0\le Y^*Y\le Q' Z_j^2 Q'\), trace squares preserve order by cycling the product of the positive sum and difference, and \((Q' Z_j^2 Q')^2\le Q' Z_j^4 Q'\). The number of terms is independent of \(r\) up to the stated fixed bound. **QED** by steps 1–4.
