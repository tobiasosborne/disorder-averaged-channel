# The cofactor on the closed simplex and the Gaussian Anderson kernel

## Results in one page

**Grassmann result (D).** One boson and one fermion per site on each branch give the exact marked integral (19), with \(\tau^\pm_i=|\phi^\pm_i|^2+\bar\chi^\pm_i\chi^\pm_i\), constraints \(\sum_i\tau^\pm_i=t\), and interaction \(\exp[-\sigma^2\sum_i(\tau_i^+-\tau_i^-)^2/2]\). Antisymmetrization gives a positive squared-minor identity that removes repeated levels. A separate diagonal-source response bounds the Cesàro interference across **any fixed energy cut**, uniformly in volume, by \(1/(\sqrt{2\pi}\sigma T)\) per landing. At \(\sigma/J=2.309\), escape from the radius-10 square equals twice the negative-energy contribution within \(16.6271/(JT)\). Within-band evolution remains in that contribution. With the refereed spatial truncation at \(\sigma/J\ge17.40\), the improved infinite-volume fixed-box Cesàro error is \(O_{h,B}((1+\log(\sigma T))^2/(\sigma T))\). [Proofs and benchmark application](#a-positive-source-response-across-an-energy-cut-uniform-in-volume)

**Closed form (D/N).** Write \(B=itJA,\ \psi_i=\sqrt{l_i}e^{i\theta_i}\) and use probability Haar angles. In column-vector convention the source-\(o\), destination-\(x\) residence measure \(D_{xo}\) is the slice at \(\sum l=1\) of
\[
  \mathcal D_{xo}(B)=C_{ox}(\operatorname{diag}\partial_l-B)
      [\mathbf1_{l\ge0}\int e^{\psi^*B\psi}\,d\theta].                  \tag{1}
\]
The cofactor deletes row \(o\), column \(x\). Differentiating before slicing generates all faces for any finite complex matrix. The population is exactly
\[
 p_t(x)=\int D_{xo}(dl)\,\overline{D_{xo}(dl')}\,
                          e^{-\sigma^2t^2|l-l'|^2/2}.                    \tag{2}
\]
Plaquette cubature gives \(0.1744721\) at the opposite corner, versus \(0.1742512\pm0.0001875\) by independent diagonalization.

**Large \(b\) and plateau (D).** For fixed \(a=Jt,\ \epsilon=1/(\sigma t)\), uniformly over patch size in \(\ell^1\),
\[
 p=\delta_o+\epsilon L(a)\sum_{y\sim o}(\delta_y-\delta_o)+O_a(\epsilon^2),
 \qquad L(a)=\sqrt\pi\,a^2\int_0^1 J_0(2a\sqrt{s(1-s)})^2\,ds .         \tag{3}
\]
At fixed disorder the hopping phase rotates across this layer. Empty sites give finite Berezin boundary terms that diverge under naive delta normalization. On every fixed connected patch the physical time average satisfies
\[
 \bar p_T(x)=\Pi_{xo}+O_{\Lambda,J,\sigma}(T^{-1-\beta_N}),\qquad
 \Pi_{xo}=\int l_xl_o\,w(l)\,dl .                                       \tag{4}
\]
The positive weight and exponent are explicit in (12) and §6. Equations (16)–(17) give infinite-volume representations.

**Threshold and remaining problem (D/C).** The positive eigenvector ray gives exactly the normalized Green column in the Sabot–Tarrès–Zeng change of variables, but the Gaussian law leaves a full absolute tree determinant and excited-state sign sectors. Even the positive sheet fails log-concavity at the benchmark by an exact open-square counterexample. The Grassmann formulation supplies no lower infinite-volume threshold for the uncut count and no benchmark plateau value. The next theorem is (23), a volume-uniform bound on the local weight of small gaps within the same energy band. My odds are about 20% for the source-response route with a new local estimate and below 10% for direct symmetry transfer.

Throughout, P means proved in the cited literature, D derived here, N numerically checked, and C conjecture or judgment.

## 1. A fixed-time cofactor for a general finite matrix

**D.** Let \(B\in\mathbb C^{N\times N}\), \(B_{ji}\) the weight of \(i\to j\), including arbitrary diagonal entries. The entry under discussion is \((e^{TB})_{xo}\), \(T>0\). In the row-as-source convention of [the exact-arithmetic check](scratch_bhk/bhk_expand.py), transpose \(B\), so the entry is then \(ox\) and the cofactor deletes \(x,o\). The angle reversal interchanges the two usual torus-exponent conventions. The following proof also identifies the measure uniquely against every continuous residence observable.

1. **D.** For \(Z=\operatorname{diag}(z_i)\) with every \(\Re z_i\) sufficiently large, Gaussian integration gives
   \[
   \frac1{\det(Z-B)}=\int_{\mathbb C^N}e^{-\phi^*(Z-B)\phi}
                       \prod_i d^2\phi_i/\pi
    =\int_{l\ge0}e^{-z\cdot l}F_B(l)\,d^Nl .
   \]
   The first equality follows for positive Hermitian matrices by unitary diagonalization and extends to strictly accretive matrices by holomorphy (alternatively triangularize by a unitary and integrate successively). Polar coordinates give the second. Multiplying by \(C_{ox}(Z-B)\) gives the \(xo\) entry of the resolvent. Inverse multivariate Laplace transformation gives (1), since distributional differentiation of a zero extension multiplies its Laplace transform by \(z_i\).

2. **D.** For the interpretation and the slice, expand the inverse in off-diagonal hops about \(Z-\operatorname{diag}B\). A word \(o=i_0,\ldots,i_m=x\) on support \(S\) has numerator the ordered product of its hop weights and a factor \((z_i-B_{ii})^{-v_i}\) for each visited \(i\), with \(v_i\) the number of occurrences including endpoints. Inverse transformation gives
   \[
   e^{\sum B_{ii}l_i}\prod_{i\in S}\frac{l_i^{v_i-1}}{(v_i-1)!}\,dl_i
                         \prod_{j\notin S}\delta_0(dl_j)
   \]
   on the orthant. Disintegrate in \(T=\sum l_i\), dropping one visited coordinate with Jacobian one. This produces the usual fixed-time Dyson expansion, including its endpoint mass. On compact \(T\)-intervals it converges absolutely by the exponential series for the absolute hopping matrix. This construction removes any ambiguity about restricting derivatives or delta functions to a hyperplane. Its slice exists at every \(T>0\). The fraction coordinates are obtained equivalently by using \(TB\) at total mass one. The total weighted slice with diagonal tilt \(v\) is \((e^{T(B+\operatorname{diag}v)})_{xo}\) when the tilt is \(e^{v\cdot l}\) in physical-time coordinates.

3. **D/P.** Each \(\partial_i\) occurs at most once in the minor. The product rule on the orthant gives either an interior derivative or \(F|_{l_i=0}\delta_0(dl_i)\). Selecting the delta option for all indices of \(S^c\) deletes those rows and columns as diagonal selections, leaving exactly \(C_{ox}(\operatorname{diag}\partial_S-B_{SS})F_{B_{SS}}\) in the interior of the \(S\)-face, with the cofactor sign in the induced ordering. Endpoints must belong to \(S\). Disconnected extra components cancel by the word proof. There are no normal derivatives of delta measures. Regular boundary values follow also by balanced Fourier expansion because every surviving monomial has integer powers of the \(l_i\). A one-site return has unit mass for zero diagonal. These are precisely the range-resolved BHK densities when the matrix is a Markov generator. [BHK, Theorem 2.1 and Proposition 2.5](https://arxiv.org/abs/math/0611525) · [Local reference notes](LIT_local_times.md)

4. **D.** On the unit slice the polar variables parameterize the complex unit sphere. Its probability measure is \((N-1)!\,dl\,d\theta\) in the interior, dropping one density coordinate. Global angle is redundant. On projective space the site torus has moment map \(l_i=|\psi_i|^2\), with image the probability simplex. The law (1) is a complex measure obtained by acting on this polar representation. Integrating a smooth function just against sphere area would miss the proper faces. A diagonal potential can be factored out of (1) because conjugating \(\partial_i-B_{ii}\) by \(e^{B_{ii}l_i}\) removes \(B_{ii}\), including in the distributional identity.

## 2. Two copies and a check of the actual integral

1. **D.** Set \(T=1\) in (1), \(B=iaA\), and put \(e^{-it V\cdot l}\) outside the clean cofactor. Multiply by the conjugate representation with the *same* \(V\). The independent Gaussian characteristic functions give (2), with total variation is finite at fixed \(a\). Equivalently (2) pairs the Gaussian with the tensor product of the two distributional determinants of (1), sliced separately after differentiation. This single closed-simplex integral includes the corners and all mixed-dimensional products. No integration by parts onto a function defined only on a simplex is needed.

2. **D.** A stable evaluation at a face uses an equivalent analytic torus representation. Set \(r_i(z)=\sum_j B_{ij}z_i/z_j\) with \(|z_i|=1\). Then \(F_B(l)=[z^0]\exp(\sum_i l_i r_i(z))\). Both torus formulas retain exactly the same balanced monomials. Thus on its own open face the density is the angle average of \(C_{ox}(\operatorname{diag}r-B)\exp(\sum_i l_i r_i)\), with \(B\) restricted to that face. This identity is entire in the occupations, also at zero. It avoids square-root differentiation. An identically singular full matrix can have nonzero cofactors.

3. **N.** Open four-cycle in cyclic order, launch at 0. Gauss–Jacobi stick breaking integrates dropped-coordinate simplex volume, periodic trapezoids integrate angles modulo the common one, then the Gaussian of the difference is summed directly over **every pair** of resulting nodes, including different faces. The independent computation uses 262,144 iid four-site Gaussian fields and real symmetric diagonalization. Values in parentheses below are marginal sampling SEs. This is an identity check only. [Code](scratch3/check.py) · [Output](scratch3/check.out)

| Landing | Simplex order 6, 12 angular nodes per angle | Order 9, 16 nodes | Independent direct sampling |
|---|---:|---:|---:|
| 0 | .412363639 | .412362998 | .412569312 (.000396098) |
| 1 | .206582439 | .206582445 | .206545968 (.000264385) |
| 2 | .174472115 | .174472112 | .174251170 (.000187475) |
| 3 | .206582439 | .206582445 | .206633550 (.000265089) |

**N.** The higher-order kernel sums to one within the displayed rounding. Computation used one thread, positive niceness and a 180-second timeout. The quadrature-order difference is a convergence diagnostic, not an interval enclosure.


**D. A formula with ordinary sphere probability measures.** It is also possible to keep every integral smooth and move the determinants to external variables. Let \(d\nu\) be Haar probability on the unit sphere, \(s,s'>0\) two radial parameters, \(k\in\mathbb R^N\) a dummy difference of occupations, \(l_i=|\psi_i|^2,\ l_i'=|\psi_i'|^2\), and define
\[
 {\cal I}(s,s',k)=\frac{(ss')^{N-1}}{[(N-1)!]^2}
 \int d\nu(\psi)d\nu(\psi')\,
 e^{s\psi^*B\psi+s'\overline{\psi'^* B\psi'}}
 e^{-b|k+s l-s'l'|^2/2}.
\]
Then the whole two-copy expression can be written
\[
 p_t(x)=
 \left.
 C_{ox}(\partial_s I-B-\operatorname{diag}\partial_k)
 C_{ox}(\partial_{s'} I-\bar B+\operatorname{diag}\partial_k)
 {\cal I}(s,s',k)\right|_{s=s'=1,\ k=0}.
\]
For the proof take a one-variable resolvent Laplace transform for a fixed matrix \(M\). The inverse transform of \(1/\det(\lambda I-M)\) is \(s^{N-1}\int e^{s\psi^*M\psi}d\nu/(N-1)!\) on \(s>0\). The adjugate numerator becomes \(C_{ox}(\partial_s I-M)\). Evaluating at \(s=1\) gives the exponential entry. Apply this twice with \(M=B-itV\) and its conjugate, inserting \(e^{-itV\cdot k}\) before averaging. A ket numerator's \(+itV_i\) acts as \(-\partial_{k_i}\), and a bra numerator has the opposite sign. The Gaussian average now gives \({\cal I}\). Differentiation under these compact sphere integrals is valid for each finite patch. In this version the radial and source derivatives carry exactly the lower-face contributions that are explicit measures in (1). Gaussian derivatives can equivalently be evaluated as ordinary Hermite polynomials.

## 3. Gaussian matching of the resummed kernel

1. **D.** For an exact-support face \(S\) let \(f_S\) denote the analytic cofactor density from §2. For two faces \(S,S'\), put \(U=S\cup S'\), \(k=|U|=r+1\), \(C=S\cap S'\), \(c=|C|\), and embed densities by zero outside their faces. Both endpoints are common. Define \(u=l-l'\), \(u_i^\pm=(\pm u_i)_+\), \(s=\sum u_i^+=\|u\|_1/2\), \(K=\{u:\sum u_i=0,\ u|_{S\setminus C}\ge0,\ u|_{S'\setminus C}\le0\}\). For \(y\) on the unit simplex on \(C\), put \(h=(1-s)y\) with zeros off \(C\). In dropped coordinates the exact overlap function is
   \[
   W(u)=(1-s)^{c-1}\int f_S(h+u^+)\overline{f_{S'}(h+u^-)}\,dy .       \tag{5}
   \]
   The face pair integrates \(W(u)e^{-|u|^2/(2\epsilon^2)}\) on \(K\cap\{s\le1\}\). Subtracting the shared coordinates and retaining their minimum has unit Jacobian on each orthant. Their remaining total mass is \(1-s\). Complex conjugation here is on real arguments. This is a finite face decomposition of the **resummed** measure, with no truncation in hopping order.

2. **D.** Write \(W_0=\int f\bar g\,dy\), where \(f=f_S(y)\), \(g=f_{S'}(y)\) are evaluated on the common face. The one-sided first homogeneous term is
   \[
   W_1(u)=\int\left[-(c-1)s f\bar g+
    (u^+-sy)\cdot\nabla f\,\bar g+
                f (u^--sy)\cdot\nabla\bar g\right]dy .                   \tag{6}
   \]
   With \(Z\) a unit Gaussian in the Euclidean zero-sum subspace on \(U\), the integral is
   \[
     H_k\epsilon^r\left[\mathbb E\mathbf1_K(Z)W_0+
           \epsilon\mathbb E\mathbf1_K(Z)W_1(Z)+O_{S,S',a}(\epsilon^2)\right],
       \qquad H_k=(2\pi)^{r/2}/\sqrt{k}.                                 \tag{7}
   \]
   For \(k=1\) it is exactly \(W_0\). In the other cases the Hessian in dropped coordinates is \(I+\mathbf1\mathbf1^t\) with determinant \(k\). Taylor's theorem on each compact physical orthant gives the error by a second Gaussian moment. Extending the two displayed homogeneous terms to the cone has exponentially small error for fixed \(k\). Substituting individual word monomials in (5) recovers the cone polynomials and the exclusive-visit zero orders of [REPORT, §2](REPORT.md). With all orders present \(W\) is generally analytic on each orthant, **not polynomial**. If the boundary trace vanishes, (7) holds with its indicated zero coefficient. Higher orders come by further directional differentiation.

3. **D.** For a landing at graph distance \(d\), \(r\ge d\). Define \(A_d\) by summing \(H_k\mathbb E\mathbf1_K W_0\) for \(r=d\). Define \(B_d\) by summing \(H_k\mathbb E\mathbf1_K W_1\) for \(r=d\) and \(H_k\mathbb E\mathbf1_K W_0\) for \(r=d+1\). Then
   \[
                   p_t(x)=\epsilon^d A_d(a,x)+\epsilon^{d+1}B_d(a,x)
                                      +O_{a,d}(\epsilon^{d+2}).          \tag{8}
   \]
   This gives both orders for every component of the kernel at once. For \(d>0,r=d\), the union is a geodesic path, and both faces must be the whole path. Thus \(W_0=\int |f_S|^2dy\). For \(d=0\) the singleton gives 1. For a nearest neighbor the two-vertex **face of the full patch** has \(f=ia J_0(2a\sqrt{s(1-s)})\), from its constant term. Equation (7) then gives \(L(a)\). Summing the probabilities and using mass conservation supplies the return coefficient in (3). No isolated-system approximation enters this calculation.

4. **D.** Here is a uniform tail justification for (8) and the spatial norm in (3). Fix \(j\le r\), drop the origin, and select \(j\) distinct union coordinates. Assign each to the ket if it occurs there, and otherwise to the bra. Under the normalized dwell simplex of an \(m\)-hop ket the marginal density of any \(v\) selected occupations is bounded by \((1+m)^v\). The marginal is a Dirichlet density with integer parameters, with the unselected coordinates merged (at least the origin remains). After extracting \(m!/(m-v)!\), the remainder is a multinomial probability. Condition first on the bra. Integrating the selected ket differences against their one-dimensional Gaussians costs at most \([(1+m)\sqrt{2\pi}\epsilon]^v\). The remaining selected coordinates are exclusive to the bra and cost at most \([(1+n)\sqrt{2\pi}\epsilon]^{j-v}\). Dropping other Gaussians increases the absolute majorant. The sum over all such words and landings is therefore bounded by
   \[
        (\sqrt{2\pi}\epsilon)^j\sum_{h\ge0}(1+h)^j(8|a|)^h/h! .          \tag{9}
   \]
   Use \(j=d+2\) for union size at least \(d+3\), and (7) with the requisite Taylor order on the finitely many smaller rooted shapes. The constants for fixed \(d,a\) are independent of the patch. For (3) use \(j=2\) for the entire tail of unions of size at least three. At fixed time the same bounds pass to the lattice. These constants grow with \(a\).

5. **D.** On the physical long-time ray, (3) assigns zero to every landing of distance two or more through its first correction, whereas on any connected patch the true plateau at those landings is strictly positive by (12). In the smooth interior let \(u=\epsilon Z\). The hopping phases change by \(a\epsilon\,\partial_l(\psi^* A\psi)\cdot Z\), which has finite size as \(t\to\infty\). Even a purely linear normal phase multiplies a full Gaussian integral by \(\exp[-(a\epsilon)^2|\nabla_\perp\phi|^2/2]\). Arbitrarily many Taylor terms survive. Angular amplitudes and the derivatives of the square roots become singular in this parametrization on the faces. The failure of a fixed-\(a\) truncation along this ray therefore occurs before any interchange of volume limits.

6. **D.** The refereed finite-patch shell estimate in [REPORT2, §6.5](REPORT2.md) gives an all-orders large-time result on the whole finite kernel at any disorder. In the shell proof of [REPORT, §3 and its referee report](REVIEW.md) replace the union-size estimate by \(k\le N=|\Lambda|\). On \(v\le s<v+1/8\), \(v=1+j/8\), use the same positive enlarged simplex \(L=2v-3/4\le2v\). Its summed absolute mass at all hopping orders is at most \(e^{8La}\). The Gaussian contributes at most \(e^{-2b v^2/N}\). If \(\kappa=2b/N-16a>0\), the spatial \(\ell^1\) error of the all-orders uncut cone count is bounded by \(e^{-\kappa}/(1-e^{-\kappa/8})\). Thus every fixed patch and sequences \(N=o(t)\) work at fixed \(J,\sigma>0\). This estimate uses no signed cancellation. Such patches do not cover a ballistic light cone on the square lattice, and their late-time agreement with the infinite lattice needs another estimate.


### The tilted normal Gaussian at fixed disorder

**D.** There is a local physical-ray version of (7) for a shared open face. It identifies exactly the disorder factor at a regular stationary pair. Let \(S=S'\) have \(k=r+1\) sites, set \(q=(l+l')/2,\ u=l-l'\), and insert a smooth cutoff compactly inside both open faces.

1. **D.** In the asymmetric constant-term formula of §2.2 change the contour radii by \(z_i\mapsto z_i/\sqrt{l_i}\). This recovers the oscillatory polar exponent. The diagonal in the angle cofactor becomes \(\sum_j B_{ij}\sqrt{l_j/l_i}\,z_i/z_j\). With \(B=itJA\) the minor is homogeneous of degree \(r\) in \(t\). The combined amplitude, including the cutoff and angular normalization, is thus \(t^{2r}A(q,u,\theta,\theta')\) with smooth \(t\)-independent \(A\). Let \(h(l,\theta)=\psi^*H_0\psi\) on this face and set \(\varphi=h(q-u/2,\theta')-h(q+u/2,\theta)\). The determinant of the midpoint/difference change of variables is one in dropped coordinates.

2. **D.** Define \(g=\nabla_u\varphi|_0,\ K=\nabla_u^2\varphi|_0\) in the Euclidean zero-sum subspace. At each fixed \(q,\theta,\theta'\) the normal integration gives the factor
   \[
   t^{2r} H_k\epsilon^r e^{it\varphi(q,0)} e^{-|g|^2/(2\sigma^2)}
   \left\{ A_0+i\epsilon\left[
       \nabla_u A_0\cdot g/\sigma+
       {A_0\over2\sigma}
         \big(\mathrm{tr}K-g^tKg/\sigma^2\big)\right]
            +O_{\chi,\sigma,J,S}(\epsilon^2)\right\},
   \]
   where \(\nabla_u A_0\) means the derivative evaluated at zero. Taylor-expand after \(u=\epsilon Z\), keeping \(\exp(ig\cdot Z/\sigma)\) intact. The zeroth, first, and second tilted Gaussian moments are its characteristic function times \(1,ig/\sigma,\ I-gg^t/\sigma^2\), respectively. Bounded third phase and second amplitude derivatives on the cutoff, with Gaussian moment bounds and exponentially small tails, justify the additive error inside the braces.

3. **D.** At a constrained eigenpair (11), the tangent density gradients of both \(h\)'s equal \(-V_\perp\), with the constant part projected out. Consequently \(g=V_\perp\), so the retained normal Fourier factor is precisely the relative-site Gaussian density factor of that potential. The large prefactor \(t^{2r}\epsilon^r\) still needs oscillatory tangential integration. The local error in braces cannot be summed over cutoffs tending to the boundary by this proof. In particular on unequal supports the matched point lies on a proper face and square roots need not have bounded derivatives in the scaled normal coordinate. Equations (4) and (14) treat the *whole* physical-ray kernel after time averaging and avoid that attempted interchange.

## 4. Which stationary points survive?

1. **D/P.** In an eigenbasis of a fixed Hermitian \(H\), normalized sphere intensities are uniform Dirichlet. Successive simplex integration gives the rank-one orbital (divided-difference) identity for distinct eigenvalues
   \[
   \int_{\mathbb{CP}^{N-1}} e^{z\psi^*H\psi}d\nu
    ={(N-1)!\over z^{N-1}}\sum_j {e^{zE_j}\over\prod_{k\ne j}(E_j-E_k)} .
                                                                         \tag{10}
   \]
   One direct proof takes the Laplace transform in total mass of the unnormalized radial integral, obtaining \(\prod_j(\lambda-zE_j)^{-1}\). Invert by partial fractions and set the mass to one. Repeated eigenvalues give confluent divided differences, with projective eigenspaces as fixed manifolds. Thus exact Duistermaat–Heckman localization is a per-sample identity in the **eigenbasis**. Applying the adjugate before the inverse transform replaces the scalar residues by spectral projectors. For instance, for a simple eigenvalue the projector is \(\operatorname{adj}(E_j I-H)/\prod_{k\ne j}(E_j-E_k)\). The orbital integral alone computes a scalar, not a population.

2. **D.** Match \(l=l'\) in the interior, and write \(u_i=\sqrt{l_i}e^{i\theta_i},v_i=\sqrt{l_i}e^{i\theta'_i}\). Modulo two global phases this space has real dimension \(3(N-1)\). A site-dependent phase rotation of *both* vectors changes the hopping phase in general. One may integrate the common angles to a nontrivial amplitude, but dividing out that torus would change the integral. The phase before any such integration is \(\Phi=v^*H_0v-u^*H_0u\), \(H_0=-JA\). At fixed \(l\) the two angular equations are separately current conservation:
   \[
   \sum_{j\sim i}\sqrt{l_i l_j}\sin(\theta_j-\theta_i)=0
   \]
   and likewise on the other copy. The angular Hessian of \(u^*H_0u\) is \(2J\) times the weighted graph Laplacian with conductances \(\sqrt{l_i l_j}\cos(\theta_i-\theta_j)\). Aligned phases give a strict minimum modulo global angle and checkerboard phases a strict maximum on a connected bipartite graph. Mixed real signs may have indefinite or singular Hessian. Cycles allow divergence-free nonzero currents. Angular stationarity alone is insufficient even when the two phase configurations coincide.

3. **D.** For *joint* density and angular stationarity, the constraint \(\mu(v)-\mu(u)=0\), \(\mu_i=|\psi_i|^2\), has rank \(N-1\) in the full-support interior on projective space. Introducing its real multiplier \(V\), unique up to a common scalar at a stationary point, gives the necessary and sufficient equations
   \[
    (H_0+\operatorname{diag}V)u=E_i u,\qquad
    (H_0+\operatorname{diag}V)v=E_j v,\qquad |u|^2=|v|^2 .               \tag{11}
   \]
   The first two equations follow by variation in each projective tangent space. Conversely they make the constrained derivative vanish. Uniqueness modulo a constant follows from the rank condition. In particular a generic complex \(u=v\) has zero relative phase everywhere yet fails the angular current equations. Identical rays that *are* simple stationary eigenvectors may be taken real. Every full-support real ray gives one through \(V_i=E+J(Au)_i/u_i\).

4. **D.** At simple distinct levels one may choose real eigenvectors. Matching implies \(v=Su\) for site signs \(S\) modulo global sign. Define \(A_c=(A-SAS)/2\). Subtracting the eigenvector equations gives \(A_c u=\lambda u\), \(E_j-E_i=2J\lambda\ne0\). Conversely a full-support unit eigenvector of this cut-edge adjacency at \(\lambda\ne0\) reconstructs \(V\) by the preceding formula and gives the second eigenvector \(Su\). Their orthogonality also follows from \(SA_cS=-A_c\). If \(q\) is the multiplicity of \(\lambda\), the regular simple stratum in disorder space has dimension \(q\), including the scalar shift, and codimension \(c_*=N-q\ge N/2\). For stability, the Hessian of the gap \(g\) maps \(\delta V\) to \(\delta(|v|^2-|u|^2)\). Nullity at full support forces \(\delta v=S\delta u\). Differentiating the cut equation gives \((A_c-\lambda)\delta u=0\). With the normalization and free scalar shift these are exactly the tangents of the reconstructed stratum. Thus its normal Hessian is invertible. This also tests constrained stability: augment the phase by the multiplier, eliminate the two projective variables by their invertible single-level Hessians, and the remaining Schur complement is precisely \(g''(V)\). Eliminating the multiplier together with independent constraint-normal coordinates instead leaves the constrained Hessian. After fixing the scalar gauge the two reductions have identical nullities. At any full-support stationary pair, including repeated levels, the actual constrained quadratic form is \(2\Re[\delta v^*(H-E_j)\delta v-\delta u^*(H-E_i)\delta u]\) on the projective tangents satisfying \(\Re(\bar v_k\delta v_k)=\Re(\bar u_k\delta u_k)\) at each site. This gives a direct signature and degeneracy test for a specified pair. For the identical simple branch the reduced phase is clean, its stationary manifold has dimension \(N-1\), and its transverse signature is balanced by interchange of the copies. [Prior gap and signature derivation, §7](REPORT.md)

5. **D.** The safest way to attach a population weight to these points is to do (10) with its cofactors **exactly first**. Identical simple levels give the full plateau (12). A compactly cut-off regular distinct-level stratum contributes to the ensemble oscillation at leading order
   \[
   (2\pi/t)^{c_*/2}e^{2iJ\lambda t+i\pi\,\mathrm{sgn}(g''_\perp)/4}
   \int_{\rm stratum}{\chi(V)\rho(V)u_xu_o v_xv_o\over
                              \sqrt{|\det g''_\perp|}}\,dS ,
   \]
   with the signature evaluated locally (partition the cutoff when necessary). In normal Morse coordinates with unit diagonal signature matrix \(D\), the next coefficient applies \(i\,\mathrm{tr}(D\partial_y^2)/(2t)\) to the smooth transformed amplitude and Jacobian at normal coordinate zero. A smooth compact nonstationary piece is \(O(t^{-m})\) for each fixed \(m\) by integration by parts. These assertions are local in simple spectral charts. They do not assign a physical probability to each matched hopping history.

6. **D.** Equations (11) also classify the remaining full-support points implicitly. At a repeated eigenvalue one takes any two rays in the specified real-symmetric matrix's complexified eigenspaces having the same entry moduli. A genuinely non-real current-carrying ray requires a repeated eigenvalue, since its real and imaginary parts are independent real eigenvectors. These possibilities actually occur on square patches. For a clean open \(10\times10\) square the separable sine modes \(f_{12},f_{21}\) have the same eigenvalue; \(u=(f_{12}+i f_{21})/\sqrt2,\ v=\bar u\) (orthonormal real modes) have identical positive intensities and nonconstant relative phases. Neither mode has interior zeros since 11 is prime. Multiplying \(\bar u\) by the checkerboard sign moves it to the opposite hopping energy while preserving the densities. The clean example verifies the geometry and makes no disorder-frequency claim. At a node the missing angles are not coordinates. Vary the complex amplitudes there or use (1) on face pairs. In a spectral calculation simple nodal eigenpairs still satisfy \(|u_i|=|v_i|\) but the nullity proof by division fails. Repeated eigenvalues form a null set for Gaussian disorder. Their neighborhoods and those of nodal saddles can contribute to the first nonzero global oscillatory correction. The exact contribution of all such neighborhoods is their weighted gap Fourier integral. A universal local Morse power for them has not been established here.

7. **D.** On the product of projective spaces with opposite symplectic forms the diagonal site torus has moment map \(\mu-\mu'\). The Gaussian alone is a function of its squared norm. Fourier-transforming it introduces the *original* Gaussian potential and restores (10) sample by sample. For an invariant symplectic volume without hopping, the moment pushforward is the convolution of uniform simplex laws and is piecewise polynomial. With hopping, even the simplest nonconstant resummed face traces involve Bessel functions. Torus-averaging an observable yields an invariant function but does not make its product with the equivariant symplectic exponential equivariantly closed: the ordinary differential of a nonconstant invariant scalar remains. Moreover zero is a singular moment value at the proper faces. What survives is exact per-sample orbital integration, analytic one-sided face expansions (5)–(7), and exponentially small errors for removing the cutoff in the regimes proved above. Neither the finite degree of a fixed word's cone polynomial nor the absolute summability in [the refereed estimate](REVIEW.md) is a consequence of Witten localization.


**D.** One can actually perform the common-angle integral on the matched open face. Orient its edges, set \(\delta=\theta'-\theta,\ \eta=(\theta'+\theta)/2\) by translating the common angle for each fixed \(\delta\), and write \(\Delta_e f=f_{\rm head}-f_{\rm tail}\). The matched phase is
\[
  t\Phi=\sum_e k_e\sin(\Delta_e\eta),\qquad
  k_e=4a\sqrt{l_{\rm head}l_{\rm tail}}\sin(\Delta_e\delta/2).
\]
For a cofactor amplitude \(P(\eta)=\sum_m P_m e^{im\cdot\eta}\) the common-angle average is exactly
\[
  \sum_m P_m\sum_{\partial n=-m}\prod_e J_{n_e}(k_e),
\]
where \(\partial n\) is incoming minus outgoing integer current at each vertex. Indeed \(e^{ik\sin v}=\sum_n J_n(k)e^{inv}\), so integration retains precisely the indicated divergences. The angles left to integrate are \(\delta\) alone, in addition to the one density vector. Local choices of half-angles do not change the original periodic integral. On an open face the pure cofactor product is a finite Laurent polynomial. An additional smooth angular amplitude, such as the tilted Gaussian of §3, enters by its own Fourier coefficients. This identity exhibits the surviving cycle currents and explains why simply discarding the common angles gives a different answer. It is not a bound uniform in time or face size.

## 5. The plateau as an explicit measure on wavefunction densities

1. **D.** On a connected finite patch, generic Gaussian potentials give simple eigenvalues and full-support eigenvectors. For simplicity use the nonzero discriminant on a diagonal with widely separated entries. For absence of nodes, the characteristic determinant in independent diagonal variables is irreducible on a connected graph. Its multi-affineness partitions the variables of any two factors, and the coefficient missing one variable is zero while that missing two adjacent variables is \(-J^2\), excluding edges across a factor partition (normalize both leading monomials). With \(v_i\mapsto v_i-E\) this remains true after adjoining \(E\). The characteristic polynomials for the patch and a deleted vertex have no common factor in \(E\) over the rational function field in the potentials, by monicity and Gauss's lemma. A nodal eigenvector would give them a common eigenvalue. The exceptional resultant has zero probability. This argument also explains why phases on a fixed, generic sample can be represented by real signs. [Parallel derivation, §1](REPORT2.md)

2. **D.** Time averaging at fixed sample selects equal *spectral* levels. For \(l\) in the open simplex, fix \(s_o=1\), set \(u_i=s_i\sqrt{l_i}\), \(h_i=J(Au)_i/u_i\), and \(\tau(u)=\sum_{T}\prod_{\{i,j\}\in T}J u_i u_j\) over spanning trees. The following probability kernel uses the expected **counting** measure of eigenvector intensities (mass \(N\)):
   \[
   \Pi_{xo}=\int_{\Delta}l_xl_o\,w(l)\,dl,\qquad
   w(l)=\frac{\displaystyle\sum_{s:s_o=1}|\tau(u)|
       \exp[-\sum_i(h_i-\bar h)^2/(2\sigma^2)]}
       {2^{N-1}\sqrt N(2\pi\sigma^2)^{(N-1)/2}(\prod_i l_i)^2}.         \tag{12}
   \]
   This is independent of \(t\), and applies for all \(\sigma>0,J>0\). The root sign only fixes the double cover. The same \(w\) works for the entire matrix. It gives \(\int l_o w\,dl=1\) by completeness, as well as positivity at every landing. It is not the marginal of uniformly distributed wavefunctions conditioned on matching.

3. **D.** To verify the Jacobian, write \(z_i=\log|u_i/u_o|,\ i\ne o\). The map \((E,z,s)\mapsto V_i=E+h_i\) counts each simple full-support eigenpair once. Multiply differential row \(i\) by \(l_i\). Its energy column is \(l_i\). The other columns are columns of minus the Laplacian with signed conductances \(Ju_i u_j\). Cofactor expansion and the matrix-tree theorem give absolute Jacobian \(|\tau|/\prod_i l_i\), since \(\sum l_i=1\). Also \(dz=dl/(2^{N-1}\prod_i l_i)\) by differentiating log odds. The common-energy Gaussian integral yields the remaining factor \(e^{-\sum(h_i-\bar h)^2/(2\sigma^2)}/[\sqrt N(2\pi\sigma^2)^{(N-1)/2}]\). The area formula with multiplicity proves (12), including integrability at the boundary. The log-coordinate version and an independent numerical check already appear in [REPORT2, §2](REPORT2.md). Thus summing the orbital residues identifies a closed positive density for the plateau. It does not impose a further pointwise restriction on the two residence simplexes.

## 6. A fixed-disorder time-average estimate on every finite connected patch

**D.** The ensemble coefficient of \(1/T\) in the ordinary Cesàro average vanishes. A bound on the measure of small spacings is needed here. Simplicity alone does not justify dividing by a gap. Here is a finite-dimensional proof using the nonzero hopping connection between each pair of sites. All constants in this section may depend on the graph, \(J\), and \(\sigma\). Measure energy in a fixed unit. For \(N\ge2\), writing \(\delta_{\min}\) for the least level spacing, the proof gives, for sufficiently small \(\eta>0\),
\[
             \mathbb P(\delta_{\min}<\eta)\le C\eta^{1+\gamma},
                   \qquad \gamma=1/[2(N+1)].                            \tag{13}
\]

1. **D.** Truncate to \(\max_i|V_i|\le M\) with \(M=C_0\sqrt{\log(1/\eta)}\) chosen to leave probability \(O(\eta^3)\). All levels then lie in \([-M-4J,M+4J]\). For \(z=E+i\eta\) put \(G=(H-z)^{-1}\). The sum of the two-row principal minors of \(\Im G\) is its second elementary symmetric function. In the eigenbasis this is a sum over level pairs of products of two positive Cauchy kernels \(\eta/[(E-E_j)^2+\eta^2]\). A pair spaced by less than \(\eta\) contributes at least \(c/\eta\) after integrating \(E\) on the spectral interval enlarged by one unit. Consequently it suffices to bound by \(C\eta^\gamma\) the expected integral of the sum of those minors, restricted to the truncated event.

2. **D.** For two retained sites \(i,j\) and fixed remaining potentials, Schur complementation gives \(G_{\{i,j\}}=(\operatorname{diag}(V_i,V_j)-W)^{-1}\), with
   \[
   W=zI-H_{0,\{i,j\}}+T^*(H_{\rm del}-z)^{-1}T ,
   \]
   where \(T\) connects the retained pair to its complement. \(W\) is complex symmetric, \(\Im W\ge\eta I\). Write \(p=\Im W_{11},q=\Im W_{22},W_{12}=u+iv\). Integration of the minor over the two free potentials with unit Lebesgue density is exactly
   \[
      \int_{\mathbb R^2}\det\Im G_{\{i,j\}}\,dV_i dV_j
           =\pi^2\sqrt{(pq-v^2)/(pq+u^2)}
           \le\pi^2\min(1,\sqrt{pq}/|W_{12}|).
   \]
   Indeed its integrand is \((pq-v^2)/|\det(\operatorname{diag}V-W)|^2\). Shift the real diagonal parts away. Integrating the second variable leaves \(\pi(pq-v^2)/[q x^2+2uv x+q p^2+p(u^2-v^2)]\), giving the formula. Integrating over the original two Gaussian densities, including the truncation, costs at most \(\|\rho_\sigma\|_\infty^2\) times the displayed flat integral. No independence of minor and off-diagonal effective hopping has been assumed.

3. **D.** Write \(W_{12}=P(z)/Q(z)\), \(Q=\det(H_{\rm del}-z)\) of degree \(m=N-2\). The numerator has degree \(m-d+1\) for graph distance \(d=d(i,j)\), with **nonzero constant leading coefficient independent of the diagonal potentials**. To see it expand the deleted resolvent at infinity. A direct edge contributes its constant. Otherwise the first available term runs along a shortest \(i\)-to-\(j\) path. Its internal vertices are in the deleted complement, each product has the same sign and absolute weight \(J^d\), and a diagonal step cannot occur on a shortest path. This includes the case of a constant numerator. Cancellations of common factors of \(P,Q\) need not be performed.

4. **D.** For the fixed complementary potentials, omit intervals of radius \(\eta^\gamma\) around the real parts of the roots of both polynomials. Their total length is at most \(4N\eta^\gamma\). Use the flat bound \(\pi^2\) there. Elsewhere \(|P(E+i\eta)|\ge c_J\eta^{m\gamma}\) by its leading coefficient and factorization, and \(|Q(E+i\eta)|\le C(1+M)^m\) on the energy interval with the retained truncation on the complementary potentials. Since the poles of the deleted resolvent are real, \(p,q\le C\eta^{1-2\gamma}\). The flat integral on this good set is consequently \(O((1+M)^m\eta^{1-(m+2)\gamma})\). Its energy integral is \(O(\eta^\gamma)\) because \(1-(m+2)\gamma>\gamma\). Powers of \(M\) are logarithmic. Average and sum over the finitely many site pairs, then apply step 1. This proves (13). In particular \(\mathbb E[\delta_{\min}^{-1}]<\infty\). The proof uses the entire graph even in the final two-variable integration.

5. **D.** Put \(q_{ij}(x)=u_i(x)u_i(o)u_j(x)u_j(o)\) with real normalized eigenvectors, \(g_{ij}=E_j-E_i>0\) for \(i<j\). The ensemble Cesàro correction is exactly
   \[
      {2\over T}\sum_{i<j}\mathbb E\left[q_{ij}(x){\sin(Tg_{ij})\over g_{ij}}\right].
                                                                         \tag{14}
   \]
   Each gap on simple charts is analytic and nonconstant on every open set. A constant nonzero gap on an open set would force the resultant of the characteristic polynomial with its shift by that gap to vanish identically, contradicted by widely separated diagonals. The critical set is therefore null. The coarea formula on noncritical charts gives an absolutely continuous pushforward of any integrable amplitude. Apply this to \(q_{ij}/g_{ij}\), integrable by (13). The Fourier transform of this integrable density tends to zero at infinity by Riemann–Lebesgue, proving (4) simultaneously for the finite matrix. The same argument with \(q_{ij}\) gives the ordinary ensemble limit \(p_t\to\Pi\), as in [REPORT, §7](REPORT.md). For averages on \([T,2T]\) subtract two ordinary time integrals. The estimate does not identify a first *nonzero* global correction, or one uniform as \(N\) increases. Almost-sure sample Cesàro errors can oscillate at order \(1/T\).



**N.** A two-dimensional check on an open \(9\times9\) patch at \(\sigma=2.309\) used retained sites at displacement \((2,1)\). Direct integration over both retained potentials at \(E=.7\), \(\eta=.2,.02,.002\) gave \(9.6635366843,\ 5.4838959798,\ 0.6679735741\), matching the flat-minor formula to the ten decimals shown. The leading large-\(z\) coefficient of \(W_{12}\) matched the three shortest paths within \(2\times10^{-7}\). These are checks of the identities used in (13), not empirical estimates of a small-gap exponent. [Code](scratch3/minor_check.py) · [Output](scratch3/minor_check.out)

### A quantitative fixed-patch remainder

**D.** Both Fourier remainders above have a positive, generally very small, inverse-time power. For \(N\ge2\) take \(D_*=2N(N-1)^2\) and \(\beta_N=\gamma/[8D_*(2+\gamma)]\), with \(\gamma\) from (13). In fixed time units the following simultaneous bounds hold:
\[
  \max_{x,o}|p_t(x)-\Pi_{xo}|=O_{\Lambda,J,\sigma}(t^{-1/(8D_*)}),
  \qquad
  \max_{x,o}\left|T^{-1}\int_0^T p_t(x)\,dt-\Pi_{xo}\right|
          =O_{\Lambda,J,\sigma}(T^{-1-\beta_N}).
\]
They give a controlled physical-ray remainder for the zero \(1/(\sigma T)\) coefficient in (4). These exponents bound the decay from above in magnitude. The leading nonzero power is unknown.

1. **D.** Choose a unit diagonal direction \(d\) with all \(N\) entries distinct, and write \(V=rd+V_\perp\). Conditional on \(V_\perp\), \(r\) is an independent scalar Gaussian. Put \(p(E,V)=\det(E-H)\), and let \(p_r,p_E\) denote partial derivatives. At simple levels define the polynomial
   \[
   P(V)=\prod_{i<j}
    [p_r(E_i,V)p_E(E_j,V)-p_r(E_j,V)p_E(E_i,V)]^2
       =\prod_{i<j}\bigl(|g'_{ij}(r)|^2\,|g_{ij}(r)|^{4(N-1)}\bigr) .
   \]
   The first expression is symmetric in all characteristic roots and hence polynomial in \(V\). The second follows by implicit differentiation and \(|p_E(E_i)|=\prod_{j\ne i}|E_i-E_j|\). Along each line parallel to \(d\) the degree is \(D_*\), with the same nonzero leading coefficient. In fact as \(r\to+\infty\), \(H/r\to\operatorname{diag}d\), so the scaled gaps approach the ordered differences of \(d_i\) and the eigenvalue slopes approach the corresponding \(d_i\) by Hellmann–Feynman. The product then grows exactly as a nonzero constant times \(r^{D_*}\), independent of \(V_\perp\).

2. **D.** On \(\max|V_i|\le M\) all gaps are \(O(1+M)\) and all slopes \(g'\) are bounded by 2. Thus any \(|g'_{ij}|\le2\delta\) forces \(|P|\le C(1+M)^{D_*}\delta^2\). For any degree-\(D_*\) polynomial of fixed leading coefficient \(c\), the real sublevel set \(|P|\le h\) lies within distance \((h/|c|)^{1/D_*}\) of some complex root. The conditional Gaussian probability is at most the total length of those intervals times \(\|\rho_\sigma\|_\infty\). Taking \(M=C_0\sqrt{\log(1/\delta)}\), averaging over the other coordinates, and adding the Gaussian tail gives probability \(O(\delta^{1/D_*})\). By (13) this also bounds the probability of the union with \(\delta_{\min}<2\delta\).

3. **D.** Insert smooth cutoffs into each gap integral, equal to one for \(|g'_{ij}|,\delta_{\min}\ge2\delta\), zero if either is at most \(\delta\), with transition slopes \(O(1/\delta)\). A Lipschitz cutoff in the minimum suffices for one integration by parts. The omitted integral of the bounded weight \(q_{ij}\) is \(O(\delta^{1/D_*})\). For \(q_{ij}/g_{ij}\), (13) implies \(\delta_{\min}^{-1}\in L^{1+\gamma/2}\), so Hölder bounds the omitted integral by \(O(\delta^{\gamma/[D_*(2+\gamma)]})\).

4. **D.** Differentiate on the retained simple charts in \(r\). Projector perturbation gives \(|q'_{ij}|+|g''_{ij}|\le C/\delta\) by the inverse gaps, while \(|g'_{ij}|\ge\delta\). Hence for either amplitude \(a_0=q_{ij}\) or \(q_{ij}/g_{ij}\) the derivative of the cut-off \(a_0/g'_{ij}\) is bounded by \(C\delta^{-4}\), using one derivative of the cutoffs. The Gaussian derivative in \(r\) is integrable. The cutoffs vanish near crossings, so integration by parts across all remaining charts costs \(O(t^{-1}\delta^{-4})\). Set \(\delta=t^{-1/8}\), sum the finitely many level pairs, and apply (14) for the time average. This proves both estimates. The degree \(D_*\) and the inverse-spacing exponent in (13) explicitly display the loss with volume.

## 7. An intensity integral for the entire evolution and its infinite-volume meaning

1. **D.** There is another finite-patch formulation of the correction which integrates out the original potentials completely. Keep the signs resolved in (12), calling their individual weights \(w_s(l)\). Form
   \[
        K_s(l)=-JA+\operatorname{diag}h,\qquad K_s u=0,\qquad
        \operatorname{diag}(u)K_s\operatorname{diag}(u)=L(Ju_i u_j),
   \]
   where \(L\) is the edge-weighted Laplacian. This identity is just the eigenvector equation at every vertex, including its diagonal part. For every \(t\),
   \[
      p_t(x)=\sum_s\int_\Delta w_s(l)\,u_xu_o\,[\cos(tK_s(l))]_{xo}\,dl .
   \]
   To prove it, expand the population in two spectral indices, keep one eigenpair fixed, and sum the other exactly. Subtracting the fixed eigenvalue from the reconstructed Hamiltonian leaves \(K_s\), independent of the common energy integrated in (12). The imaginary parts cancel by exchanging the two spectral indices. In this expression the time average selects the rank-one kernel projector \(uu^t\) almost everywhere. In particular the matrix-valued signed pushforward of the **nonzero** spectral projections of these explicit weighted graph Laplacians gives the full gap measure. The signed tree sum has a precise spectral meaning given by \(\prod_{\lambda\ne0}\lambda(K_s)=\tau(u)/\prod_i l_i\) when the zero is simple, by summing the principal cofactors. This cancellation near a repeated zero does not by itself control small densities in the denominator of (12). The geometric task on a patch is thus to bound the nonzero spectrum *with its projected weights* under the explicit \(w_s\), rather than count angles with vanishing currents.

   **N.** At \(t=2.3\) the same \(9\times9\) test constructs every \(K_s\) from a sample eigenvector with its signs. The reconstructed population \(0.0496562743044\) agrees with direct sample propagation at the displayed precision. [Reconstruction check](scratch3/minor_check.out)

2. **P/D.** On \(\mathbb Z^2\) take the disorder operator on its diagonal domain with bounded hopping perturbation. For each fixed \(x\), Wiener time averaging of its scalar spectral measure gives
   \[
      \Pi^\infty_{xo}=\mathbb E\sum_{\lambda\in\mathbb R}
                         |\langle x|P_{\{\lambda\}}(H)|o\rangle|^2 .
                                                                         \tag{15}
   \]
   Indeed the bounded averaged exponential on the product of two finite-variation spectral measures tends to the indicator of equal energies. Only atoms charge the diagonal. This also applies to window averages. The plateau for escape is \(1-\sum_{|x-o|_\infty\le R}\Pi^\infty_{xo}\). The missing mass in a sum over all sites, if any, is the expected continuous spectral mass at the source. Fixed-time finite Dirichlet boxes converge by the absolute hopping expansion, so taking volume first and then averaging is legitimate. Passing (12) directly through an exhaustion interchanges large time and large volume. [REPORT2, §3](REPORT2.md) supplies a sufficient fractional-moment regime for that interchange. There is no uniform probability measure on an infinite-dimensional unit sphere analogous to the finite Haar measure, and this work does not prove that the patch plateaus converge at the benchmark. [Refereed infinite-volume time-average argument](REVIEW.md)

3. **D.** One can instead express (15) directly by a positive integral in infinite volume. Delete the launch site, write \(C=H^{(o)}\), let \(w=(H_{io})_{i\ne o}\) be its deterministic hopping column, and define the random measurable energy set
   \[
     {\cal G}=\{E:\int |\lambda-E|^{-2}\,d\langle w,P_\lambda(C)w\rangle<\infty\}.
   \]
   Here the integral means integration against the spectral measure of \(w\). Discard the countable set of eigenvalues of \(C\) in the following Lebesgue integral. On \({\cal G}\) put \(r=-(C-E)^{-1}w\) by spectral calculus, \(m=\langle w,(C-E)^{-1}w\rangle\), \(U_o=1,\ U_{i\ne o}=r_i,\ D=1+\|r\|^2\). Then
   \[
          \boxed{\displaystyle
          \Pi^\infty_{xo}=
             \mathbb E_{V_{i\ne o}}\int_{\cal G}
                     \rho_\sigma(E+m(E))\, {|U_x(E)|^2\over D(E)}\,dE .} \tag{16}
   \]
   Formula (16) gives the energy distribution of square-summable responses from which to sample a normalized intensity. On a finite patch \({\cal G}\) has full Lebesgue measure and the formula agrees with the real-energy conditional integration in [REPORT2, §3](REPORT2.md). The good-set restriction matters on the infinite lattice.

4. **D.** To prove (16), condition on \(C\) and denote the variable source potential by \(v\), its spectral measure at the source by \(\mu_v\). Its scalar resolvent is \([v-z-\langle w,(C-z)^{-1}w\rangle]^{-1}\). Flat spectral averaging gives \(\int dv\,\mu_v(dE)=dE\), by the normalized Poisson kernel in \(v\) and Stieltjes inversion. More explicitly, for compact continuous \(f(v)\), the averaged measure \(\int f(v)\mu_v(dE)dv\) has bounded density since its Poisson regularization in \(E\) is the convolution of \(f\) with a normalized Poisson kernel in \(v\), centered at \(\Re(z+\langle w,(C-z)^{-1}w\rangle)\) and with its imaginary part as width. On \({\cal G}\) the width tends to zero and the center tends to \(E+m(E)\) by spectral calculus. Bounded convergence against energy tests, or differentiation of the bounded density, therefore identifies the joint measure \(dv\,\mu_v(dE)\) over \({\cal G}\) as \(dE\,\delta_{E+m(E)}(dv)\). This can be made simultaneous for a countable dense family of \(f\). Flat spectral averaging also gives zero joint mass to the deleted operator's countable point spectrum.

5. **D.** An eigenstate with nonzero source entry, away from that countable set, must solve \((C-E)r=-w\) after normalization at the source, so \(E\in{\cal G}\) and \(v=E+m(E)\). Conversely on this graph \(U\) is a square-summable eigenvector, in the operator domain because \(Cr=Er-w\). With \(E\) outside the point spectrum of \(C\) its eigenline is unique. In the source measure an atom carries source weight \(1/D\). The conditional destination intensity is \(|U_x|^2/D\). Thus (15) integrates destination intensity against the atomic source measure. Weight the joint law of step 4 by \(\rho_\sigma(v)\) to obtain (16). This argument does not posit localization or completeness of the point spectrum.


### A limit involving only finite simplices, valid at the benchmark

**D.** There is an unconditional way of taking the volume limit in the density variables. For the open square \(\Lambda_L=\{|i-o|_\infty\le L\}\) put \(T_L=(L+1)/(8eJ)\), use \(w_{s,L},K_{s,L}\) from (12) and §7.1, and set \(\mathrm{sinc}(0)=1,\ \mathrm{sinc}(z)=\sin(z)/z\) elsewhere. At every \(\sigma>0\),
\[
 \Pi^\infty_{xo}=\lim_{L\to\infty}
   \sum_s\int_{\Delta_{\Lambda_L}}w_{s,L}(l)\,u_xu_o\,
                [\mathrm{sinc}(T_L K_{s,L}(l))]_{xo}\,dl .                \tag{17}
\]
In particular this is a geometric problem on explicit finite square graphs, with no infinite-volume wavefunction measure and no level selection ambiguity.

1. **D.** Integrate the cosine identity of §7.1 from zero to \(T_L\) and divide by \(T_L\). Functional calculus gives the sinc factor, including eigenvalue zero.
2. **D.** Couple the finite patch to the lattice using the same potentials inside. In the interaction picture of the diagonal potential each missing path has at least \(L+1\) hops. Extend the finite wavefunction by zero. Its difference in \(\ell^2\) norm from the full state is at most \(\sum_{h\ge L+1}(4Jt)^h/h!\) by the absolute path sum. For \(t\le T_L\) the first term is at most \(2^{-(L+1)}\) by the factorial bound, and the ratio of successive terms is at most \(1/(2e)\). Cauchy–Schwarz bounds the \(\ell^1\) difference of the two populations by twice the wavefunction norm difference. Hence the finite geometric integral approximates the infinite-lattice average on that same time window with spatial error at most \(2^{-L}/(1-1/(2e))\).
3. **D.** The infinite-volume finite-window averages converge componentwise by (15). This proves (17), also for retention in a fixed square and hence its complement. The exponential bound is for the finite-box replacement within the chosen window. The convergence rate of those windows to the infinite-volume plateau remains open at the benchmark. In particular (17) retains the nonzero eigenvalues of \(K_{s,L}\) at their window resolution. Replacing the sinc by the kernel projection before taking the limit is the stronger interchange question.

## 8. What Grassmann variables give at fixed time

### One superfield per site

1. **D.** Use physical time and let \(M=iJA\). At each site take a commuting complex field \(\phi_i\) and independent odd symbols \(\chi_i,\bar\chi_i\). Put \(\tau_i=|\phi_i|^2+\bar\chi_i\chi_i\). Write \(D\Phi\) for flat \(\prod_i d^2\phi_i/\pi\) times Berezin integration ordered so that \(\int D\chi\, e^{-\bar\chi K\chi}=\det K\). In particular \(\int D\chi_i\,\bar\chi_i\chi_i=-1\). Write \(O_{xo}=\chi_x\bar\chi_o\), \(S_M=\bar\phi M\phi+\bar\chi M\chi\). Then
   \[
     U(t)_{xo}=\int D\Phi\, O_{xo}\,
       \delta\!\left(t-\sum_i\tau_i\right)
          \exp\!\left[S_M-i\sum_i V_i\tau_i\right],\qquad t>0.          \tag{18}
   \]
   The delta function is a distribution with a **finite nilpotent Taylor expansion**. Its meaning is fixed by pairing against smooth time tests, or inverse Laplace transformation. Ordinary bosonic radii have compact support at fixed time after expansion. Gaussian damping can be used before inversion. The Berezin integral is not a probability expectation.

2. **D.** Laplace transform (18) in \(t\), keeping the full origin distribution as necessary. With \(K=\lambda I-M+iV\), \(\Re\lambda>0\), the bosonic integral is \(1/\det K\) and the marked fermionic one is \(\det K\,(K^{-1})_{xo}\). Their product is the required resolvent entry. For the site-resolved version insert \(\prod_i\delta(l_i-\tau_i)\) and keep the potential outside. For \(r_i=|\phi_i|^2\),
   \[
       \prod_i\delta(l_i-\tau_i)
            =\exp[-\textstyle\sum_i\bar\chi_i\chi_i\partial_{l_i}]
                           \prod_i\delta(l_i-r_i).
   \]
   Together with \(e^{\bar\chi M\chi}\) the odd integral is exactly \(C_{ox}(\operatorname{diag}\partial_l-M)\). Commuting polar integration supplies \(\mathbf1_{l\ge0}F_M(l)\), including its zero extension. This gives (1) with all supports, including the no-hop atom, and fixes the insertion and its sign. It also shows how to include any site-time probe by evaluating that probe at \(\tau\). The cofactor-to-Euler-trails identity and the time-derivative/face integration-by-parts rule are already proved and refereed in [REPORT2, §6](REPORT2.md) and [REVIEW2, §5](REVIEW2.md).

3. **D.** The unmarked resolvent partition integral equals one. Its inverse time transform is \(\delta(t)\), which vanishes for strictly positive time. Hence fixed-time amplitudes are **marked** integrals and normalizing an unmarked fixed-time partition function would divide by zero. The same conventions apply to an independent advanced field.

### Retarded and advanced fields, symmetry and Ward identities

1. **D.** Let \(\Phi^\pm\) be independent copies with occupations \(\tau_i^\pm\). The \(-\) copy represents complex conjugation of the propagator. In physical coordinates the exact population is
   \[
    \int D\Phi^+D\Phi^-\,O^+_{xo}O^-_{xo}
       \prod_{\nu=\pm}\delta\!\left(t-\sum_i\tau_i^\nu\right)
       \exp\!\left[S^+_{iJA}+S^-_{-iJA}
                    -{\sigma^2\over2}\sum_i(\tau_i^+-\tau_i^-)^2\right].
                                                                         \tag{19}
   \]
   The Gaussian characteristic function holds termwise in the nilpotent algebra. The onsite interaction is local and quartic in the fields, with the boson, mixed and fermion parts all required. Rescaling every commuting and anticommuting variable by \(\sqrt{t}\) gives unit constraints, hopping \(a=Jt\), and interaction coefficient \(b/2\). The bosonic and fermionic measure factors cancel. The factor \(t\) of each marked insertion cancels its delta-function factor \(1/t\).

2. **D.** Here is the continuous symmetry with its conventions made explicit. In the complex-linear, number-preserving notation the quadratic form at a site is \(B_+-B_-\), \(B_\nu=\bar\Phi^\nu\Phi^\nu\). The interaction permits independent site isometries of that form. Its commuting bosonic body has signature \((1,1)\). With the usual advanced convention absorbing a minus sign into the **independent fermionic dual** of the advanced species, the fermionic body can be taken compact \(U(2)\), giving the usual \(U(1,1|2)\)-type notation. The hopping contracts that same form across an edge, so connected hopping leaves a *global* isometry. The two time constraints fix both sums of \(B_\nu\) separately and break the continuous transformations mixing branches, in particular the retarded–advanced boost. In complex-linear notation the remaining global block stabilizer is \(U(1|1)_+\times U(1|1)_-\) with the corresponding dual conventions or its algebraic complexification. Marked insertions transform as tensors and are sources in the identities.

   **D.** For real symmetric hopping there is an extra convention behind any claim to a *maximal* group. Allow mixing of fields with their conjugates and polarize the real quadratic superforms. Each branch has two real commuting components and a symplectic pair of odd generators. In doubled real notation the kinetic symmetry before fixing times is the orthosymplectic isometry of \(B_+-B_-\), with boson body \(O(2,2)\) and complexified odd-sector even block \(Sp(4,\mathbb C)\). The fixed-time continuous group is the blockwise orthosymplectic stabilizer of the two forms (one \(OSp(2|2)\)-type block per branch, boson body \(O(2)\) in each). The fermionic reality convention chooses the real form. These statements follow by polarization: preserving each quadratic form preserves its corresponding bilinear pairing, while preserving the edge contraction forces neighboring transformations to coincide. This specifies the symmetry without identifying this one-orbital real-symmetric model with the unitary symmetry class. The discrete exchange of branches with complex conjugation leaves equal-time populations invariant.

3. **D.** One explicit odd Ward operator on each branch is \(Q\phi_i=\chi_i,\ Q\bar\chi_i=-\bar\phi_i,\ Q\chi_i=Q\bar\phi_i=0\), extended by the graded product rule and summed over the sites. It annihilates each \(\tau_i\) and the combined hopping form \(S_M\) and satisfies \(Q^2=0\). Flat Berezin integration and ordinary Cartesian integration by parts give \(\int QF=0\) for regulated test insertions. In particular \(Q(\phi_x\bar\chi_o)=\chi_x\bar\chi_o-\phi_x\bar\phi_o\), so either propagating line in (19) can be marked by a boson or by a fermion. An arbitrary diagonal source shared by a branch's boson and fermion leaves its unmarked Laplace partition equal to one. Differentiating gives all vacuum occupation-insertion cancellations, with the origin contact term of §8.1.3. None of these statements requires large time.

4. **D.** The mass Ward identity has a useful off-equal-time version. On contracting the destination index at times \(s,s'\), unitarity gives \(\sum_x U(s)_{xo}\overline{U(s')_{xo'}}=U(s-s')_{o'o}\), sample by sample. At equal times this is \(\delta_{o'o}\). Equivalently for \(G(z)=(H-z)^{-1}\), \(G(z)-G(\bar z)=(z-\bar z)G(z)G(\bar z)\), whence \(\eta\sum_x|G_{xo}(E+i\eta)|^2=\Im G_{oo}(E+i\eta)\). At fixed energy the disorder-averaged right side is at most \(\pi\|\rho_\sigma\|_\infty\) by one-site spectral averaging. This uniform bound on total mass does not specify how far that mass travels. It follows already from the resolvent identity, so attributing it solely to an odd symmetry would be misleading.

5. **D.** Additional identities include cancellation of a common energy shift (\(\sum_i(\tau_i^+-\tau_i^-)=0\) on the constraints), Gaussian integration by parts (\(\mathbb E[V_i|U_{xo}|^2]=-i\sigma^2\int(\tau_i^+-\tau_i^-)O^+O^-\,d\mu\) with \(d\mu\) the unmarked integrand in (19)), and the local continuity equation \(\dot p_t(x)=-\sum_{y\sim x}2J\,\mathbb E\Im[\overline{U_{xo}}U_{yo}]\). Reflection pins the ensemble first displacement moment on a symmetric patch. Higher moments involve unclosed current correlations. For instance on the infinite square lattice the mean-square displacement is \(4J^2t^2-(2/3)J^2\sigma^2t^4+O(t^6)\). To check the disorder coefficient, the two one-hop amplitudes to any neighbor have Gaussian factor \(\exp[-\sigma^2t^2(s-s')^2]\) on the two unit dwell intervals; its integral starts \(1-\sigma^2t^2/6\). Other nonzero-displacement disorder corrections start at higher order, and the clean walk has exact MSD \(4J^2t^2\) by Fourier transformation. There is no Ward closure fixing the spreading law.

### Why a hard superconstraint is insufficient

1. **D.** On a single independent, smooth normal coordinate \(d\), write \(n=\bar\chi_+\chi_+-\bar\chi_-\chi_-\). Then \(n^3=0\) and, as a distribution on smooth tests whose derivatives stay bounded,
   \[
   \sqrt{b/(2\pi)}\,e^{-b(d+n)^2/2}
      =e^{n\partial_d}\left[\delta(d)+{1\over2b}\delta''(d)+O(b^{-2})\right].
                                                                         \tag{20}
   \]
   This follows by translation and the heat-kernel expansion. Products use independent normal directions only. After fixed-time slicing, the sum of all superdifferences is identically zero. Keeping all site delta functions as well as both time constraints would insert a redundant delta function. The nilpotents turn the other delta functions into derivatives, including boundary contributions when commuting radial coordinates vanish. Already on smooth resummed face densities those boundaries give half-integer powers of \(1/b\) in §3.

2. **D.** In the commuting body the proposed pointwise target is \(\{|z_+|=|z_-|\}\subset\mathbb C^2\). Away from zero it has one radius and two angles and at zero it has a cone tip. The global time fixes the sum of squared radii, leaving the normalized simplex and its faces. Its odd thickening in (20) is a distribution on a null cone. It has neither a fixed nonzero pseudo-norm nor a fixed matrix orbit \(Q^2=I\) that would give a smooth nonlinear sigma-model target. Unmarked fixed-time vacuum mass is zero. Inserting a delta into it and calling it a Gibbs measure would lose precisely the Jacobians and marks of (18).

3. **D.** At fixed \(\sigma/J\), test functions contain hopping frequencies \(a=(J/\sigma)\sqrt b\). Each \(b^{-j}\partial_d^{2j}\) in (20) can therefore act at order \((J/\sigma)^{2j}\). There is no standalone first \(1/b\) correction to the physical kernel from (20). On the smooth shared-face interior §3 gives the correct first normal correction with the linear phase retained. Its leading tilt is the finite \(\exp[-|g|^2/(2\sigma^2)]\). The tangential hopping action still oscillates at frequency \(t\). This explains both the appearance of a finite normal coupling and the failure to obtain an autonomous fixed-coupling lattice sigma model by that scaling. A Hubbard–Stratonovich transformation of this single onsite squared superdifference simply restores one real Gaussian potential per site. No large orbital multiplicity or independent massive-mode estimate is generated.


4. **D. The cone tip can be tested exactly.** Even before hopping and slicing, the usual *normalized* hard-constraint limit fails as a distribution on a site's full superfield. This is a calculation of the local factor in (19), independent of lattice size. Take a smooth compact test superfunction, average its commuting angles, and write its saturable terms as \(F_{00}+\eta_+F_{10}+\eta_-F_{01}+\eta_+\eta_-F_{11}\), \(\eta_\pm=\bar\chi_\pm\chi_\pm\). Each coefficient is smooth in \(r=|\phi_+|^2,r'=|\phi_-|^2\) up to the boundary. Define
   \[
     H_F(d)=\int_0^\infty F(y+d_+,y+d_-)\,dy,\qquad K_b(d)=e^{-bd^2/2}.
   \]
   Direct Berezin expansion gives the integral of
   \(K_bH_{11}+K_b'(H_{01}-H_{10})-K_b''H_{00}\) over the real \(d\)-axis, where \(H_{ij}=H_{F_{ij}}\). The sign follows from \((\eta_+-\eta_-)^2/2=-\eta_+\eta_-\). The derivative jump \(H'_F(0+)-H'_F(0-)=-F(0,0)\) follows by integrating the derivative along \(r=r'=y\). Consequently the *exact* local integral is
   \[
     F_{00}(0,0)+\int_{\mathbb R}K_b(d)\,B_F(d)\,dd,\qquad
     B_F=H_{11}-(H_{01}-H_{10})'-H_{00,\mathrm{reg}}'' ,
   \]
   where “reg” takes the ordinary derivatives on the two open half-lines. For fixed smooth tests its first two corrections are
   \[
    \sqrt{\pi/(2b)}[B_F(0+)+B_F(0-)]
       +b^{-1}[B'_F(0+)-B'_F(0-)]+O_F(b^{-3/2})
   \]
   by the one-sided Gaussian moments. The unnormalized local factor therefore converges weakly to **evaluation of the test body at the empty site**. Multiplying it by \(\sqrt{b/(2\pi)}\) to produce the naive delta on the null cone makes it diverge on a test with \(F_{00}(0,0)\ne0\). For example \(F_{00}=e^{-r-r'}\) gives \(H_{00}=e^{-|d|}/2\) and local integral \(1-\frac12\int K_b(d)e^{-|d|}\,dd\). Regular interior tests miss this contact entirely. Fixed-time marks, time deltas and hopping at frequency \(a\) prevent tensorizing this smooth-test asymptotic into a physical long-time limit. This explicit boundary contact is one advantage of retaining the nilpotent variables, and is consistent with the face measures in (1).

### Horospherical coordinates, positive measures and a convexity test

1. **D.** Integrating (19) over all odd variables and commuting angles returns the cofactor/Bessel form, with signed face terms. For example, on any square patch containing an edge out of the launch site, the return density on that edge's exact-support face starts \(-a^2 l_o+O(a^4)\). Its cross term with the singleton return face has negative real weight for small nonzero \(a\). This is an algebraic sign test on a face of the full integral. The complete population is nonnegative, but the angularly integrated occupation measure is signed. Time averaging and resolving spectral projectors instead gives the genuinely positive (12).

2. **P/D.** There is an **exact common change of variables on the positive branch**. In the notation of Sabot–Tarrès–Zeng (STZ), take \(W_{ij}=J A_{ij}\), \(u_o=1,\ u_i=e^{z_i}>0,\ h_i=\sum_j W_{ij}u_j/u_i\), and \(K=\operatorname{diag}h-W\). Then \(K u=0\) and \(\operatorname{diag}(u)K\operatorname{diag}(u)\) is a positive conductance Laplacian. For any \(\gamma>0\), choose \(2\beta_i=h_i+2\gamma\delta_{io}\). The strictly positive operator \(2\beta-W=K+2\gamma|o\rangle\langle o|\) obeys \((2\beta-W)^{-1}\delta_o=u/(2\gamma)\). Thus its normalized Green column is **exactly** the positive Anderson eigenvector ray, and its rooted tree Jacobian is the same matrix-tree calculation, up to the extra variable: STZ adds a root shift, whereas (12) adds a common energy. This is a deterministic identity. For a connected graph the positive eigenvector is only the ground-state branch. In an excited sign sector use \(u_i=s_i e^{z_i}\). The signed Laplacian is indefinite or negative semidefinite for higher/top levels and the conductances can be negative. A positive inverse-column representation of all rays as above fails. [STZ, Proposition 2 and Theorems 1–3](https://arxiv.org/abs/1507.04660) · [Literature check, full-text item A4](LIT_susy.md)

3. **P/D.** Their probability laws already differ on the positive branch. STZ assigns \(\beta\) a density with indicator \(2\beta-W>0\), an inverse square root of its determinant and an exponential linear in \(\beta\). The root-shift change of variables yields a full tree determinant in the Jacobian and its inverse square root in the input law. The resulting pinned \(z\)-density is proportional (unit site parameters) to
   \[
   e^{-\sum_i z_i}\sqrt{\tau(e^z)}\,
       e^{-\sum_{\{ij\}}W_{ij}(\cosh(z_i-z_j)-1)} .
   \]
   The Anderson log-coordinate plateau integrand for a given landing, on **each** sign branch, is instead proportional to
   \[
    e^{-\|h-\bar h\|^2/(2\sigma^2)}
       {|\tau(u)|\,u_x^2\over D\prod_i u_i^2},\qquad
       D=\sum_i u_i^2,\quad u_o=1.                                     \tag{21}
   \]
   The independent Gaussian law has no determinant denominator, and integrating the common energy centers the squared drift. Moving one \(z_i\to+\infty\) with other \(z\)'s fixed on an open square makes the centered Gaussian cost on the positive sheet grow on the \(e^{2z_i}\) scale, whereas the STZ edge cost grows on the \(e^{z_i}\) scale. A constant change of coupling cannot make these densities equal. The fixed-time integral (19) is further removed: its commuting density is a residence intensity and its odd determinant is oriented. The absolute value of the Jacobian in (21) comes from counting spectral preimages. It cannot be obtained by simply dropping signs in a Berezin integral. [STZ](https://arxiv.org/abs/1507.04660) · [Refereed Gaussian density, REPORT2 §2](REPORT2.md)

4. **D/N. An exact obstruction at the benchmark.** The positive-sign log-amplitude plateau density (21) is **not log-concave**, even on an open \(9\times9\) square. To see it fix \(o=(4,4)\), use sites with coordinates 0 through 8, take \(f_i=i_1-4\), and set \(z_i=\lambda f_i\). The negative log-density has the same second derivative for all \(x\), since the landing factor is log-linear. At zero its curvature is
   \[
       {J^2\over\sigma^2}\,32+{80\over3}
                    -{10899256588\over207122781}.
   \]
   At \(J=1,\sigma=2309/1000\) this equals \(-22034019179215868/1104271171568661<-19\). For verification, put \(q_i=\sum_{j\sim i}e^{\lambda(f_j-f_i)}\): \(\|P q'\|^2+\langle Pq,q''\rangle=32\), \(P\) subtracts the mean. The \(\log D\) contribution is \(4\operatorname{Var}_{\rm unif} f=80/3\). The tree term is minus \((\log \tau)''\), the uniform-spanning-tree variance of \(\sum_{\{ij\}\in T}(f_i+f_j)\). The linked script computes the stated rational by fraction-free elimination of the rooted \(80\times80\) Laplacian, propagating its value and first two derivatives at zero and checking every division exactly. This counterexample rules out a direct application of a convex-potential Brascamp–Lieb bound on the individual plateau sheets, **even the ground-state sheet**. It does not settle convexity of every possible marginal or change of variables. [Exact arithmetic](scratch3/curvature.py) · [Certificate](scratch3/curvature.out)

5. **P/D.** The Mermin–Wagner and field-shift arguments for \(H^{2|2}\)/VRJP use structure beyond bare log-concavity: hyperbolic boosts with a controlled spatial deformation, and a positive reinforced-walk or mixing representation for the observables. The unpinned RA hopping has a boost, but the two fixed-time constraints break it. The time-averaged positive measure instead carries the centered Gaussian drift cost and signed-tree sheets of (21). On a regular periodic square even the positive-sheet Gaussian Hessian at constant \(z\) gives \(J^2\|L f\|^2/\sigma^2\), with \(L\) the ordinary Laplacian. This is a squared-Laplacian contribution, not the usual Dirichlet energy of a gradient perturbation. These facts preclude direct transfer of the known inequalities and recurrence theorems. They leave room for an inequality specially proved for this Gaussian law. The checked literature reports recurrence and polynomial bounds in two dimensions for the VRJP/hyperbolic setting. A recent preprint claims all-coupling exponential decay of certain fractional moments for its zero-energy Green function (abstract only in the literature check). That operator and observable differ from (19). [Bauerschmidt–Helmuth–Swan](https://arxiv.org/abs/1802.02077) · [Kozma–Peled](https://arxiv.org/abs/1911.08579) · [Sabot](https://arxiv.org/abs/1907.07949) · [Literature status and preprint caveats](LIT_susy.md)

### An actual fermionic cancellation and the first theorem to attempt

1. **D.** Antisymmetrizing two propagators produces a positive observable after pairing the branches. In the resolvent version of (19) a four-Grassmann insertion on one branch gives the two-by-two minor of \(G\) by Wick's rule, with bars in reverse order. Multiplying by its conjugate on the other branch gives the squared modulus. The harmless retarded/advanced Laplace prefactors cancel. For \(I=\{i,j\}\),
   \[
      \det[(\Im G)_{I,I}]
          =\eta^2\sum_{a<b}|\det G_{\{a,b\},I}|^2 .                     \tag{22}
   \]
   This is exactly the resolvent Ward identity \(\Im G=\eta G^*G\) and Cauchy–Binet. In the energy basis a pair from the **same level cancels identically**. The quantity is positive, and the section 6 two-site integration retains the factor \(\sqrt{(pq-v^2)/(pq+u^2)}\) from the effective hopping in the full graph. Replacing it by one at the outset loses the finite-patch level-repulsion gain. Equations (13)–(14) and the quantitative remainders are consequences with no walk counting: \(\mathbb E[1/\delta_{\min}]<\infty\) and a zero \(1/T\) coefficient on every fixed patch at every \(\sigma>0\). The Grassmann representation identifies and preserves this exclusion. The quantitative bound also requires spectral averaging and the connected-graph polynomial argument. Exterior algebra gives exactly the same proof without Grassmann notation. Ordinary mass conservation alone lacks the two-line cancellation.

2. **D/C.** For the original *single* retarded–advanced population, (22) does not remove all troublesome near-degenerate pairs. The local spectral weights can be nearly parallel on the observation region, where their antisymmetric minors are small. Turning this positive sector into a useful estimate for the complementary component is the missing inequality. Thus the representation does more than enumerate words, but no presently derived Ward identity lowers the infinite-volume instantaneous uncut-count thresholds or supplies a benchmark localization length. The separately refereed threshold \(\sigma/J\ge17.40\) concerns the grouped **static** plateau via fractional moments. It has no conflict with the \(12\) and \(21\) thresholds for the uncut time-dependent approximations. [Refereed plateau results](REVIEW2.md)

3. **C.** My first theorem to attempt would be local, on the whole Gaussian energy spectrum at \(2.309J\). For \(B=\{|x-o|_\infty\le10\}\) and all boxes containing \(B\), establish for some \(0<\alpha<1\), with a volume-independent \(C_B\),
   \[
   \mathbb E\sum_{0<|E_i-E_j|\le\delta}
     |u_i(o)u_j(o)\,\langle u_i,\mathbf1_Bu_j\rangle|
                   \le C_B(\delta/J)^\alpha,\qquad 0<\delta<J.          \tag{23}
   \]
   To bound the total absolute mass by \(|B|\), expand the projection by sites and use \(\sum_i |u_i(o)u_i(x)|\le1\). Dyadic summation of \(\min(1,2/(T|g|))\) then gives \(O_B((JT)^{-\alpha})\) error of the finite-box time average from its plateau, uniformly in the box. Taking volume at fixed \(T\) before \(T\to\infty\) would prove convergence of (12) to (15) at the benchmark and a time-window error there. One route is to keep both frequency variables and combine the positive exterior-square identity (22) with the occupied-spectrum estimate (25) below. One still needs a bound on local, nearly parallel eigenvector components within the same narrow energy band. This last estimate has not been proved. I give about 20% odds that this route, supplemented by a new local spectral averaging inequality, proves (23) at the benchmark. I give below 10% for a direct Ward or hyperbolic-symmetry transfer alone. These are research judgments, not probabilities inferred from the simulations.

4. **P/C.** The targeted literature check found energy-domain SUSY bounds for certain single Green functions (Fresta), and rigorous band-matrix and sigma-model results in other settings. It found neither a corresponding single-orbital Gaussian two-copy result at fixed time nor an earlier Gaussian Anderson spanning-tree pushforward. The super-resolvent Gaussian and the BHK identity have clear antecedents. Equation (18) is their distributional fixed-time version. The spectral pushforward parallels the positive-branch STZ map as shown above. A search with those limits cannot establish priority for either formulation. [Literature check, B2–B4](LIT_susy.md) · [Fresta, abstract checked there](https://arxiv.org/abs/2004.00145)

### A positive source response across an energy cut, uniform in volume

**D.** There is a stronger result than mass normalization for part of the original, non-antisymmetrized observable. Choose an arbitrary deterministic energy \(E_*\) and split the propagating state into components below and above it. At a single landing the interference between these components in the ordinary time average has absolute ensemble expectation bound \(\|\rho_\sigma\|_\infty/T=1/(\sqrt{2\pi}\sigma T)\), uniformly on all patches. The bands may touch at the cut. For a finite observation set \(B\) of \(m\) sites the bound is \(m^{3/4}\|\rho_\sigma\|_\infty/T\). This is a diagonal-source susceptibility estimate of the same theory. Its proof uses positivity of a spectral response in addition to the Ward structure.

1. **D.** Write \(P_D\) for the projection on a set \(D\) of \(n_D\) sites, and decompose their Gaussian potentials into the common mean \(v\) and centered residuals. Conditional on the residuals and the other sites, \(v\sim N(0,\sigma^2/n_D)\) is independent and \(H(v)=H(0)+vP_D\). Choose either the lowest \(k\) eigenvalues for fixed \(k\), or those below the fixed energy \(E_*\). Denote the selected indices by \(L\) and the upper ones by \(U\). In the first case let \(F(v)=\sum_{i\in L} E_i(v)\), and in the second \(F(v)=\sum_i\min(E_i(v)-E_*,0)\). Both functions are concave. The first is the minimum of \(\operatorname{Tr}(PH(v))\) over rank-\(k\) projections. The second is the infimum of \(\operatorname{Tr}(P(H(v)-E_*))\) over positive contractions. Both have all slopes in \([0,n_D]\). Their distributional negative second derivatives are positive measures of total mass at most \(n_D\).

2. **D.** On simple charts away from changes of \(L\), second-order perturbation theory and cancellation of the pairs internal to \(L\) give
   \[
     -F''(v)=2\sum_{i\in L,j\in U}
                    {|\langle u_i,P_Du_j\rangle|^2\over E_j-E_i}.
   \]
   Other contributions to the curvature measure at corners are nonnegative. Fubini gives simple charts for almost every conditional configuration and almost every \(v\). Flat integration and the maximum density of the common mean prove
   \[
    2\,\mathbb E\sum_{i\in L,j\in U}
       {|\langle u_i,P_Du_j\rangle|^2\over E_j-E_i}
           \le n_D^{3/2}\|\rho_\sigma\|_\infty .                         \tag{24}
   \]
   Equivalently one can integrate by parts in \(v\) against the Gaussian density, with \(F'\) the occupied spectral weight in \(D\). The occupied/unoccupied pairing is essential to the sign. This works even if the global minimum gap is extremely small. The common spectral cutoff or fixed index must be chosen independently of the potentials.

3. **D.** For the population in \(B\), apply Cauchy–Schwarz in the combined level-pair and disorder measure \(1/(E_j-E_i)\). Use (24) for \(D=\{o\}\) on one factor and \(D=B\) on the other. The resulting bound is
   \[
   2\mathbb E\sum_{i\in L,j\in U}
       {|u_i(o)u_j(o)\langle u_i,P_Bu_j\rangle|\over E_j-E_i}
                    \le m^{3/4}\|\rho_\sigma\|_\infty .                  \tag{25}
   \]
   The real eigenvectors give a cosine for each pair, whose time average is \(\sin(Tg)/(Tg)\). Thus (25) proves the stated interference bound, even for the expectation of the *absolute sample* cross contribution. For several deterministic energy cuts, deleting all cross-band terms costs at most the number of cuts times this bound. This already holds at \(\sigma/J=2.309\), with no asserted decay of states in space. It passes to the lattice for each fixed time window and finite \(B\): Dirichlet strong resolvent convergence gives the projected dynamics for a deterministic cutoff almost surely, since the expected spectral mass of a single deterministic energy is zero by one-site spectral averaging.

   **D. A benchmark application.** Take \(E_*=0\). The checkerboard sign matrix \(S\) satisfies \(SH(V)S=-H(-V)\), and \(V,-V\) have the same Gaussian law. The lower- and upper-half-band squared amplitudes therefore have the same disorder mean at every site and time (complex conjugation reverses time for the real matrix). Their cross interference sums to zero over all destinations by orthogonality of the spectral projections. For the escape from the radius-10 square one may thus evaluate only the negative-energy component:
   \[
    \left|\bar P_{10}(T)-
        {2\over T}\int_0^T
          \mathbb E\sum_{|x-o|_\infty>10}
         |\langle x|e^{-itH}\mathbf1_{H<0}|o\rangle|^2\,dt\right|
       \le {441^{3/4}\over\sqrt{2\pi}\sigma T}.
   \]
   This applies directly on the infinite lattice as well as centered open squares containing the retention box. Almost surely there is no spectral atom at the prescribed cut. At \(\sigma/J=2.309\), the bound is \(16.6271/(JT)\), or \(0.01624\) at \(JT=1024\) and \(0.00812\) at \(JT=2048\), rounded upward. It bounds exactly the error from deleting interference between opposite energy signs. Dynamics within the lower half-band still enter the reduced observable.

4. **D.** On an \(N\)-site patch use the \(N-1\) fixed-index cuts in (25). Every unordered distinct pair crosses at least one of them. The expectation of the absolute sample error of the finite-box time average in \(B\) from its sample plateau is bounded by
   \[
       {(N-1)\,m^{3/4}\over\sqrt{2\pi}\,\sigma T}.                      \tag{26}
   \]
   In particular the weighted inverse gaps needed to prove that the *ensemble* coefficient at \(1/T\) vanishes in (4) are already integrable by a source derivative. The stronger minimum-gap estimate (13) provides a quantitative improvement of the finite-box power. A \(9\times9\) finite-difference check of the curvature identity is included in the [check output](scratch3/minor_check.out).

5. **D, conditional only on the refereed strong-disorder estimates cited here.** Combining (26) with the spatial truncation in [REPORT2, §6.1–3](REPORT2.md) improves its infinite-volume time-average estimate. Put \(T'=\sigma T\), and take the same radius \(L=C_h\log(2+T')\) in the regime certified there (in particular \(\sigma/J\ge17.40\)). The known finite-time boundary error and plateau truncation error are \(O_h((T')^{-2})\) by choosing \(C_h\) sufficiently large. Then \(N=(2L+1)^2=O_h((1+\log T')^2)\). For fixed finite \(B\), (26) gives
   \[
    |\bar p^\infty_T(B)-\Pi^\infty(B)|
      =O_{h,B}\!\left((1+\log T')^2/T'\right).
   \]
   Uniformly over all site projections use \(m\le N\) on the truncated patch and obtain \(O_h((1+\log T')^{7/2}/T')\). The earlier refereed bound used the exponent \(13/2\) uniformly. Neither improvement changes the strength needed for that spatial truncation. No Minami bound, tree enumeration or Grassmann saddle is used in this improvement. It comes from retaining the local matrix elements in the spectral response, with the Gaussian common shift providing the explicit volume factor. [Referee's verification of the truncation and prior rate](REVIEW2.md)

6. **D.** A fixed energy cut separates even arbitrarily close levels on opposite sides, so (25) gives a genuine all-disorder part of the time-asymptotic problem. It cannot be summed over infinitely many cuts at fixed cost. Closely spaced levels on the *same* side of all chosen cuts are the unresolved part of the proposed volume-uniform theorem (23).

## 9. What the structure buys and what remains

**D.** The commuting cofactor sums excursions while retaining exact face terms. The per-sample orbital formula sums the oscillations on the unit sphere all the way to spectral projectors. For the Cesàro plateau, the second cancellation gives the positive intensity formula (12), and the root spectral integral (16) requires no disorder threshold at all. For the *instantaneous uncut walk count on the infinite lattice*, neither cancellation bounds the exterior contribution after analytic continuation beyond a simplex face. The supersymmetric representation encodes the same cofactor as a finite Grassmann Gaussian. Its algebraic equality supplies no inequality on sums over growing supports. Thus **no lowering of \(21J\) (all orders) or \(12J\) (capped orders) for that approximation follows here**. The plateau identity at \(2.309J\) and the all-orders finite-volume estimate of §3.6 answer different questions. **C.** My odds are below 10% that the standard equivariant localization identities alone give a benchmark uniform-in-volume exterior estimate without a new analytic bound.

**D.** For the benchmark time-averaged escape the remaining positive geometric problem is to estimate, at \(J=1,\sigma=2.309\), the complement of
\[
  \mathbb E_{C}\int_{\cal G}\rho_\sigma(E+m(E))\,
           {\displaystyle\sum_{|x-o|_\infty\le10}|U_x(E)|^2
             \over\displaystyle 1+\|r(E)\|^2}\,dE .
\]
This specifies the domain, weight, random operator and observable, including the continuous-spectrum alternative. A finite-volume alternative is to bound the error from replacing this expression by the signed-tree intensity integral (12) over expanding squares. For the instantaneous approach one can seek a volume-uniform Fourier decay estimate on the nonzero spectral pushforward in §7.1, at least after summing over the observation box. The fixed-patch inverse-spacing estimate (13) becomes weak as \(N\) increases. No first nonzero global temporal decay coefficient, benchmark numerical value, or benchmark limit interchange has been verified here.

## Question for the owner

- Would a volume-uniform rate for time-averaged retention in the benchmark square, as targeted in (23), answer the next physics question even before its plateau value is certified?

## Literature to look up

- **P.** D. Brydges, R. van der Hofstad and W. König, *Joint density for the local times of continuous-time Markov chains*, Annals of Probability 35 (2007), 1307–1332, especially Theorem 2.1, Proposition 2.5 and the Gaussian proof. [Journal version](https://arxiv.org/abs/math/0611525) · [Extended version](https://arxiv.org/abs/math/0511169)
- Duistermaat and Heckman on Fourier transforms of Hamiltonian moment maps, and Witten, *Two dimensional gauge theories revisited*, for the hypotheses on equivariant integrands and singular reductions.
- Minami on two-level estimates, and determinant spectral averaging for finite-rank compressions, for comparison with the effective-coupling factor retained in the proof of (13).
- Sabot–Tarrès–Zeng on the exact determinant and root-shift map, Bauerschmidt–Helmuth–Swan on recurrence, and Fresta on supersymmetric cluster expansion. The checked note distinguishes full-text, abstract and bibliographic verification. [The literature note](LIT_susy.md)
- Simon's review of spectral analysis of rank-one perturbations and the Simon–Wolff criterion, for the square-integrability set in (16) and rank-one spectral disintegration.
