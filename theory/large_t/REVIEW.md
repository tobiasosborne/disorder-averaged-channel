# Referee report on the strong-disorder count

**Claim (3) and its finite-degree version are correct as written.** For \(a=Jt\ge2\) and \(\sigma/J\ge21\), the integrals with the indicator removed are absolutely summable by word pair, including the sum over landing sites. The constants in (3) hold. The cap \(h\le\lceil24a\rceil\) gives the stated finite-count bound for \(\sigma/J\ge12\).

**Section 8.3 is correct as written.** The window averages of the finite count converge to the actual infinite-volume Cesàro plateau in each fixed box. The proof uses the infinite-volume spectral measure from the outset. I found no error or missing estimate in the requested steps.

## Section 3 and claim (3)

**Step 1, shell domination — correct as written.** For \(v\le s<v+1/8\) and \(L=2v-3/4\), one has \(L-s\ge s-1\ge0\), hence the whole shell is within the positive slice at \(L\). For each simplex coordinate \(y_i\) and each \(u_i^\pm\ge0\),
\[
\big|(1-s)y_i+u_i^\pm\big|\le (s-1)y_i+u_i^\pm
\le (L-s)y_i+u_i^\pm .
\]
The outside factor obeys \(|1-s|^{c-1}\le(L-s)^{c-1}\). The triangle inequality under the simplex integral gives \(|B(u;1)|\le B(u;L)\). Integrating the majorant over the shell is bounded by the mass of its entire positive slice, \(L^{m+n}/(m!n!)\). This uses the positive slice **at \(L\)**, whose domain includes the entire shell.

**Step 2, degrees and Gaussian bound — correct as written.** The two words share at least their origin, so \(k\le(m+1)+(n+1)-1=h+1\). For \(h\le24La\), \(h+1\le25La\) since \(La\ge1\). On the shell,
\[
4v^2\le4s^2=\left(\sum_i|u_i|\right)^2\le k|u|^2 .
\]
At fixed \(m,n\), counting all pairs with a common landing is bounded by allowing arbitrary landings on both branches. Each hop has at most four choices, giving \(4^{m+n}\) including the sum over the common landing. The factorials from the slice mass give \(\sum_{m+n=h}1/(m!n!)=2^h/h!\). Thus the degree envelope before the Gaussian is \((8La)^h/h!\). With \(\rho=\sigma/J\), the low-degree sum is at most \(\exp[a(8L-2\rho^2v^2/(25L))]\). Using \(L\le2v\) and \(\rho\ge21\), the exponent divided by \(a\) is at most \((16-21^2/25)v=-1.64v\).

For the high degrees take \(N=\lfloor24La\rfloor+1\). The first term satisfies
\[
\frac{(8La)^N}{N!}\le\left(\frac{8eLa}{N}\right)^N
\le(e/3)^N\le e^{-\beta La},
\qquad \beta=24(\log3-1)=2.366694928035\ldots .
\]
Successive ratios from degree \(N\) onward are at most \(1/3\), giving the factor \(3/2\). Since \(L\ge v\), the shell envelope is \(e^{-1.64av}+(3/2)e^{-\beta av}\). Summing at \(v=1+j/8\) yields both denominators in (3).

The exchanges use Tonelli on the **nonnegative** integrals of \(a^h e^{-b|u|^2/2}|B(u;1)|\) outside the physical slice. The finite shell sum bound, together with the \(e^{8a}\) physical majorant, then gives absolute summability of the full *pair integrals*, jointly over pairs and landings. Subtraction and grouping by edge matrices are valid under this bound. The signed pair series is independent of the order of pairs. For a representation in homogeneous moments, the finitely many moments of a given pair are added within that pair as specified in the claim.

In particular, writing \(E(a)\) for the right side of (3), one obtains \(\|\mathcal C_t-p_t\|_1\le E(a)\) and \(\|\mathcal C_t\|_1\le1+E(a)\) by unitary mass conservation. The latter is a uniform large-time bound on the signed count. Summing over any escape set costs at most the same \(E(a)\).

**Step 3, subtracting exterior shells — correct as written.** For \(k\ge2\) each shell boundary is null in the dropped-coordinate measure. The singleton has \(s=0\). Subtracting the signed first-shell contribution removes exactly that part of the error, and the geometric series now start at \(v=9/8\). The same estimates give convergence of the subsequent shell subtractions.

**Step 4, finite-degree version — correct as written.** The ceiling is accounted for by
\[
k\le\lceil24a\rceil+1\le24a+2\le25a \quad (a\ge2).
\]
Summing the capped envelope gives the exponent \(a(16v-6-2\rho^2v^2/25)\). At \(\rho=12\) its value at \(v=1\), divided by \(a\), is \(10-288/25=-1.52\), and its derivative is \(16-576v/25\le-7.04\) for \(v\ge1\). Larger \(\rho\) decreases the shell bound. Summing over shells gives \(e^{-1.52a}/(1-e^{-7.04a/8})\). The omitted physical terms have the same factorial-tail estimate with \(L=1\) and first degree \(\lceil24a\rceil+1>24a\), giving \((3/2)e^{-\beta a}\).

**Step 5, time powers — correct as written for the stated power counting.** Fixed pairs can have growing signed contributions. For example, the repeated plaquette walk pair in the checks below has \(h=6\) and \(d=4\), giving a leading contribution proportional to \(t^2\) at fixed \(J,\sigma\).

## Section 8.3 and the infinite-volume window limit

**Step 3, finite-count integration and spectral plateau — correct as written.** On a fixed window there are finitely many retained words. For an integer degree \(h\), the inequality \(h\le\lceil24Jt\rceil\) is equivalent to \(t>(h-1)/(24J)\). The boundary has zero time measure. A homogeneous term of degree \(j\) carries \(t^{h-r-j}\) at fixed \(J,\sigma\), and \(0\le j\le h-r\). The stated integration limits and antiderivative follow. For \(JT\ge2\), the uniform spatial \(\ell^1\) error of the window average is bounded by the finite-count error from step 4 evaluated at \(a=JT\), since both terms of that bound decrease in \(a\).

For each realization with finite site potentials, the diagonal multiplication operator is self-adjoint on its maximal domain and \(-JA\) is bounded self-adjoint. Let \(\mu_x(E)=\langle x|P_H(E)|0\rangle\) for Borel sets \(E\). Applying Cauchy–Schwarz to the two lists of spectral projection norms for any Borel partition gives \(|\mu_x|(\mathbb R)\le1\). The square of the amplitude is the integral of a gap phase against \(\mu_x\otimes\overline{\mu_x}\). The window-averaged phase is bounded by one and tends to \(1\) at zero gap and to \(0\) at every nonzero gap. Dominated convergence for the finite product total variation therefore gives the diagonal measure. Integrating sections of that diagonal gives \(\sum_E|\mu_x(\{E\})|^2\), with at most countably many nonzero terms. The sample averages are bounded by one, so one can average over disorder and sum over a fixed finite box. The same phase argument for \(0<t<T\) gives the identical Cesàro plateau. This argument also applies in the presence of continuous spectral components.

## Section 2

**Step 1, word expansion — correct as written.** In the interaction picture of \(V\), the hopping perturbation is bounded in norm by \(4J\). Its ordered series produces \(m+1\) nonnegative dwell fractions with sum one, including the pre-first-hop and post-last-hop dwell. At each site, summing its \(v_i\) dwell fractions gives a simplex volume \(\ell_i^{v_i-1}/(v_i-1)!\). The product density integrates to \(1/m!\), the original ordered time volume. The conjugate branch has phase \((-iJt)^n\). The Gaussian characteristic function applied to the difference of the residence vectors gives \(e^{-b|u|^2/2}\). A common landing fixes both word lengths modulo two, giving \((-1)^{(m-n)/2}\). The absolute bound including landings is \(\sum_{m,n}(4a)^m(4a)^n/(m!n!)=e^{8a}\), which also justifies the Gaussian average of the expansion.

**Step 2, disintegration — correct as written.** Drop the same pivot site in \(C\) in each branch. At every other shared site the two-coordinate transformation is \((\ell_i,\ell_i')\mapsto(\ell_i-\ell_i',\min(\ell_i,\ell_i'))\). Its determinant has absolute value one on either sign region. At each exclusive site the retained difference coordinate is the occupation up to sign, again with unit absolute determinant. The dropped difference is fixed by \(\sum u_i=0\). The shared mass left on each branch is \(L-s\), hence the shared pivot occupation is determined by the other shared coordinates and feasibility is exactly \(u\in K,\ s\le L\). Scaling the \(c-1\) shared coordinates by \(L-s\) gives the prefactor in \(B(u;L)\). The full physical mass at \(L\) is the product \(L^m/m!\cdot L^n/n!\) by scaling both original dwell simplices. The point-mass conventions for \(c=1\) in the shared integral and \(k=1\) in the difference integral cover both zero-dimensional cases.

**Step 3, power and first correction — correct as written.** In dropped coordinates the quadratic form is \(I+\mathbf1\mathbf1^\top\), with eigenvalues \(1\) in the orthogonal directions and \(k\) along the all-ones vector when \(r\ge1\). The Gaussian mass in that measure is \((2\pi)^{r/2}/\sqrt{k}\). The projected standard Gaussian gives the normalized mass law. Each exclusive site supplies its entire visit power of \(|u_i|\), giving the minimum degree \(e\). At that degree the remaining shared integral is strictly positive in the relative interior of \(K\), which has positive Gaussian mass because the common coordinates can enforce the zero-sum constraint. Scaling \(u\) by \(1/(\sigma t)\) gives the volume power \(r\) and the additional powers \(e,e+1\) for the first two terms. The degree bound is \(c-1+(m+1-|S_P|)+(n+1-|S_Q|)=h-r\). The exterior error for a fixed pair is exponentially small in \(b\) by \(|u|^2\ge4/k\) there and Gaussian integrability of the polynomial. At matching occupations the exclusive dwells vanish and the \(c-1\) shared matches are independent linear constraints. Their codimension including the forced exclusive dwells is \(d=c-1+\sum_{i\in E}\max(v_i,w_i)=r+e\).

**Step 5, edge multiplicities — correct as written.** In a labeled trail each non-root's last outgoing edge points along a last-exit tree into \(x\). Following these edges away from any non-root, last departure times increase until the root. Conversely, build the ordered outgoing lists by putting each chosen tree edge last. Starting at 0, list traversal can stop only at \(x\) by the flow constraint. If it stops early there, the unused edges have zero divergence. Any vertex with an unused departure then has an unused last-exit edge, and following the tree forces an unused departure at the already exhausted root. This proves exhaustion for both \(x=0\) and \(x\ne0\). The order counts are \((d_i-1)!\) off the root and \(d_x!\) at the root. There are \(\tau_x(k)\) ways to choose the labeled tree, and every unlabeled trail has \(\prod_{ij}k_{ij}!\) labelings. The root receives a final dwell in addition to its departure dwells. The stated simplex monomial integral gives the shared polynomial.

**Step 6, cone quadrature — correct as written.** Eliminating one coordinate in \(\delta(\sum_i s_i x_i)\) has derivative of absolute value one. It gives the dropped-coordinate measure, so the Fourier inversion already includes its normalization. Each half-line weight and its derivative in the open half-line are integrable, giving \(M_n(q)=O(1/|q|)\) by integration by parts. The Fourier product is integrable for \(k\ge2\), and conjugation symmetry gives the \(1/\pi\) real-half-line formula. The integration-by-parts boundary contribution is \(1\) for \(M_1\) and zero for the higher recurrences. The shared leading coefficient follows by taking each shared factor at \(u=0\) and evaluating the Dirichlet integral. It has the stated binomial numerator and factorial denominator. The singleton uses its point mass directly.

## Section 4

**Step 1, tree resummation — correct as written.** The site factorial in the residence density is exactly the numerator factorial in (2). For each tree edge, its multiplicity in \(\tau_x(k)\) cancels the factorial shift when one copy is removed. Removing the tree changes the source by \(-\operatorname{div}T\) and removes one outgoing edge at every non-root, so the remaining occupation exponents are exactly the residual outdegrees. Expanding the oriented-edge exponential and extracting the residual divergence gives (4), with the forced \(k-1\) hopping factors outside. The tree enforces the full support and permits arbitrary nonnegative residual counts with the specified divergence.

**Step 2, currents — correct as written.** On the torus obtained by replacing \(z_i\) with \(z_i/\sqrt{\ell_i}\), opposite edge weights both become \(\sqrt{\ell_i\ell_j}\). Coefficient extraction on that torus supplies the factor \(\prod_i\ell_i^{q_i/2}\). The Fourier series of each edge exponential gives the stated \(i^{f_{ij}}J_{f_{ij}}\), and coefficient extraction imposes \(\operatorname{div}f=q\). The regrouping is absolute at positive occupations by the underlying factorial expansion in the two directed counts per edge. Equation (4) also gives the face values directly.

**Step 3, support sum and inclusion–exclusion — correct as written.** The original absolute word majorant allows grouping by supports at each finite time. In the fixed-potential inclusion–exclusion identity a word with visited set \(R\subseteq S\) has multiplier \(\sum_{R\subseteq B\subseteq S}(-1)^{|S\setminus B|}=\mathbf1_{R=S}\). Each finite-volume propagator matrix element has modulus at most one by unitarity, giving the \(2^{|S|}\) bound for each exact-support amplitude. The product bound is \(2^{|S|+|S'|}\) before disorder averaging as well.

## Numerical checks and scope

- For the words \(O,A,O,A,X\) and \(O,B,X\), with plaquette corners \(O=(0,0),A=(1,0),X=(1,1),B=(0,1)\), the slice is \(B(u;L)=u_A[(L-s)^2/2+(L-s)u_O^+]\). At \(s=17/16\) with \(u=(s/4,3s/4,-s/2,-s/2)\) in this site order, \(B(u;1)=-0.0116729736\) and \(B(u;5/4)=0.0536956787\). The positive first-shell integral is \(0.01050194105\), below the full positive mass \(0.07947285970\), which matches \(L^6/(4!2!)\). The next shell and \(v=2\) also passed the mass check. The domination and norm bound held at all 49,152 sampled shell points across the four admissible sign patterns.
- On the open \(5\times5\) square, every edge class agreed with (2) at lengths \(2,4,6,8\), for return to the center and landing at \((1,1)\) relative to it. This includes 4,644 return words and 3,456 open words at length 8.
- For the two crossing shortest plaquette words, the Fourier cone probability was \(0.304086724\), agreeing with the bivariate Gaussian value. Fourier and projected-Gaussian integration of \(B_1=-s\) gave unnormalized moments \(-3.325298834\) and \(-3.324607369\), respectively. At \(b=9\), direct jump-time and clipped difference-coordinate cubature gave \(0.047717371\) and \(0.047711337\). The uncut Fourier integral gave \(0.047636693\).
- For an induced plaquette at a fixed potential, integrating the tree-current density agreed with exact-support inclusion–exclusion to \(1.25\times10^{-15}\) for the return and \(8.67\times10^{-16}\) for the opposite corner.

The checks used the supplied single-threaded, niced, time-limited launcher. They test low-order arithmetic and normalization. I did not evaluate the high-hopping-degree signed count or approximate the infinite-volume plateau numerically. [Check script](/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/review_scratch/check_review.py)
