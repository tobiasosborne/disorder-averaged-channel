# One page for the owner

**Derived here (§§1–5).** G4 holds for the Gaussian square lattice. Put \(\ell=\log(1/h)\), \(p=\ell^{1/8}\), \(m=\lfloor p\rfloor\), \(M=1/\sqrt{2\pi}\), and \(b=4Mh\ell\). For every \(0<h\le\exp[-\exp(10000)]\), let \(r_-,r_+\) be the lower and upper limits of \(-d^{-1}\log Q_d(\infty)\) as \(d\to\infty\) **at that fixed disorder**. Then
\[
 -\log b-\frac{20\log\ell}{m+2}\ \le r_-\le r_+
 \le -\log b+\frac{10}{p^2}.                                      \tag{1}
\]
Thus the explicit upper and lower plateau bases have ratio at most
\(\exp[20\log\ell/(m+2)+10/p^2]\). Both inverse rates have the constant \(-\log(4M)\) after subtracting \(\ell-\log\ell\). The upper bound on the population uses a two-cut fractional-moment estimate on squares. Inside each square, retaining the joint constraint on successive amplitude ratios gives the factor \(4M\). The lower bound uses a strip of detuned sites surrounding the axial segment, with a cut well inside the strip. Its width depends on disorder alone. Integrating signed, confined amplitude walks in the enclosed component gives the same factor. All remaining disorder outside the strip is unrestricted.

**Derived here (§6).** G1 has a one-sided answer on the window polynomial in \(1/h\). For every joint sequence \(h\downarrow0,\ d\to\infty,\ d\le h^{-1/1000}\),
\[
 Q_d(\infty)\ \ge\ (1-o(1))\,\frac{\sqrt{3\pi/8}}{\ell d^2}
                       [2Mh K_0(h^2)]^d .
\]
Equation (10) is the explicit finite-parameter version. The soft step width satisfies \(K_0(h^2)=2\ell+\log2-\gamma+o(1)\). In particular any G1 equivalent with the proposed expansion on \(d\le\ell^c,\ c>1\), interpreted with \(d\to\infty\), must have \(c_0\ge(\log2-\gamma)/2\). The argument pays for the sea uniformly on a set of typical height increments, without truncating the single-step density at a fixed multiple of its edge scale.

**Derived here (§7).** G3 remains open. Formula (1) is an estimate on two limits, with an error going to zero in a *second*, disorder limit. G1 as literally uniform down to \(d=2\) is false, independently of how \(A(h),\lambda(h)\) are chosen. The substantive G1 with \(d\to\infty\), including the requested wider windows and the additive correction \(c_0\) to the lattice step width, remains open. G2 on those windows also remains open. Section 7 gives G5 obstructions and specific sufficient missing estimates. The isolated path has \(c_0=(\log2-\gamma)/2\) for its zero-marked-energy rate. Neither that value nor the bridge diffusivity is identified here for the lattice.

## 1. Quantities that pass from a finite patch to the lattice

1. **Proved input.** Use energy units \(\sigma\) and translate the origin to zero. On any finite induced graph write \(G(z)=(H-z)^{-1}\) in these units. At real deterministic energy every principal resolvent block of a fixed induced graph exists almost surely, since its determinant is a nonzero polynomial in Gaussian variables. For \(0<s<1\) a depleted self-avoiding expansion bounds each length-\(k\) term in \(\mathbb E|G_{xy}|^s\) by \(c_s^{k+1}h^{sk}\), with \(c_s\le1+2M/(1-s)\). Indeed each successive diagonal denominator has a shift independent of its own Gaussian. Splitting at modulus one gives this bound, also for variance-two Gaussians. The estimate for a *specified path* is conditional on all potentials off that path. [REPORT2 §3.1](REPORT2.md) and [REVIEW2 §3](REVIEW2.md).

2. **Proved input.** After removing the source, put \(w=(H^{(0)}-E)^{-1}h\mathbf1_{j\sim0}\), and extend to \(u=(1,w)\). The real-energy plateau integrand for a projection onto sites \(S\) is \(\mathbb E[\rho(E+h\sum_{j\sim0}w_j)\|1_Su\|^2/\|u\|^2]\). Thus for a set excluding zero it is bounded by \(M\sum_{y\in S}\mathbb E|w_y|^s\). The expected root spectral mass outside \([-K,K]\) is at most \(2\exp[-(K-4h)^2/2]\). The first identity is root spectral averaging, with eigenvalue derivative equal to the squared root amplitude. The tail follows by a Gaussian exponential moment bound for the root heat kernel. [REPORT2 §§3.3, 3.6, 4.1](REPORT2.md) and [REVIEW2 §§2–4](REVIEW2.md).

3. **Proved input.** The static error on replacing the lattice by its centered open square of radius \(L\), for a single site or a site projection, is at most
\[
 4e^{-(K-4h)^2/2}+2KC_h h^{1/4}
       \sqrt{2D_L(8L+4)c_{1/2} X},\qquad C_h=3M+2h\|\rho'\|_\infty .
\]
Here \(X\le1+\sum_{k\ge1}(8\sqrt h)^k\), \(D_L\le\sum_{k\ge L}(8\sqrt h)^k\) by the walk count and \(c_{1/2}<2\) (the centered Gaussian moment). This comparison comes from the resolvent identity for the root-deleted column across the cut, followed by Cauchy–Schwarz and the Lipschitz bound after averaging the root. The constants are independent of the projection. Finite subsets exhausting a half-plane give the same comparison by positivity. [REPORT2 (5)–(6)](REPORT2.md) and [REVIEW7 §1](REVIEW7.md).

4. **Proved input.** REVIEW9 became available during this work. It accepts the earlier narrow-window law, the proportional-log correction, and the earlier fixed-disorder bounds, and identifies the gluing estimate as unproved. Sections 2.3, 3.2–3 and 6.2–7 give the versions of the predecessor arguments used here, including the changes of range, event and observable. [REVIEW9 §§2, 5–7](REVIEW9.md)

## 2. Upper bound on the lattice population

1. **Derived here.** Throughout take the range of (1). Set \(\delta=\ell^{-2}, s=1-\delta, C=4\ell^2\), so \(c_s\le C\), \(h^s=h e^{1/\ell}\). In a square of radius \(m\) about \(x\), intersected with *any deterministic induced subgraph*, the real resolvent of this intersection satisfies, for every inner boundary site \(u\) of the geometric square and all real \(E\),
\[
              \mathbb E |G_{xu}(E)|^s\le \ell^6 b^m.                  \tag{2}
\]
Missing sites give zero. We prove (2) in steps 2–5. It is the coefficient that the box criterion needs.

2. **Derived here.** Every path to such a boundary has length at least \(m\). At length exactly \(m\) it must be a straight axis segment and is unique. All terms of length at least \(m+1\) together cost at most \(2C(4Ch^s)^{m+1}\le b^m e^{-\ell/2}\), by §1.1 and a geometric sum. These estimates also bound the contribution of the long terms with any event inserted by an indicator. Write \(N\le(2m+1)^2\). The part where some square potential exceeds \(\ell/2\) in modulus costs at most \(2^{N/2}e^{-\ell^2/16}\,2C(4Ch^s)^m\le b^m e^{-\ell/2}\), by widening all the Gaussian densities before applying §1.1. For \(|E|>\ell\) on the complementary cube, the Neumann expansion gives \(|G_{xu}|\le(4/\ell)(8h/\ell)^m\), sufficient for (2). For \(|E|\le\ell\) and an intact straight segment, exclude a sea potential within \(a=e^{-\sqrt\ell}\) of \(E\). The length-\(m\) term on this event costs at most \(2MNa\,C(Ch^s)^m\le b^m e^{-\sqrt\ell/2}\) by conditional integration along the segment. If there is no straight segment, the long-path estimate suffices on every event. The inequalities here use \((m+1)\log(100\ell^3)<\sqrt\ell/10\).

3. **Derived here.** On the remaining cube eliminate the sea at the fixed real energy, obtaining a path matrix with entry errors at \(i,j\) bounded by \(e_0 h^{|i-j|}\), \(e_0=2h^2(8/a)^{m+3}\). Indeed a sea bypass takes at least \(|i-j|+2\) hops, with absolute sum bounded by \(\sum_{k\ge |i-j|+2}4^k h^k a^{1-k}\). In row \(i\), subtract \(K_{ij}/K_{i,i+1}\) times column \(i+1\) from column \(j>i+1\), with the transposed row operation. Earlier tridiagonal rows stay fixed. If the error coefficient is \(e_i<1/2\), each multiplier costs at most \(2e_i h^{j-i-1}\). Each of the two linear corrections to an entry \(k,j\) costs at most \(2e_i(2\ell+2)h^{|k-j|}\), and the quadratic one costs at most \(4e_i^2(2\ell+2)h^{|k-j|}\), using \(k+j-2i-2\ge|k-j|\) in the trailing block. Thus \(e_i\le e_0[40(\ell+1)]^m\le h^{3/2}\) throughout, since \((m+3)\log(8/a)+m\log[40(\ell+1)]+\log2<\ell/2\). Rescale successive coordinates, starting at \(D_0=1\), by \(D_i=h/[(-K_{i-1,i})D_{i-1}]\) to restore links \(-h\). Then \(|\log D_i|\le2m h^{3/2}\). The new diagonal is \(w_i-E\); \(|w_i-v_i|\le 20(m+1)(\ell+1)h^{3/2}\). At fixed sea the change in the segment variables is triangular with positive slopes \(D_i^2\). Indeed column \(i\) before rescaling equals its original column plus earlier columns, with coefficients using potentials strictly earlier than \(i\); the link used for its rescaling also has this property. Solving in increasing order gives injectivity on the cube. For the inverse matrix the two physical endpoint rows of the congruence on the path block are the endpoint rows times \(1,D_m\); their components on the eliminated block are zero. The physical resolvent element is therefore \(D_m G^{\rm chain}_{0m}(w;E)\). The Jacobian, Gaussian density ratios at all \(m+1\) sites and \(|D_m|^s\) together cost at most 2, by the bounds just given and \(|v_i|\le\ell/2\). We may enlarge the image to \(|w_i|\le\ell\). This rederives the small-block congruence of REPORT9 §2 for this real resolvent observable.

4. **Derived here (isolated-chain integral used only inside (2)).** Take the forward solution at \(E\) with \(u_{-1}=0,u_0=1\). Write \(r_i=u_i/u_{i-1}=\pm e^{y_i}\), \(1\le i\le m\). The first \(m\) potentials equal \(E+h(r_i+1/r_{i-1})\), omitting the reciprocal for \(i=1\). Their log-coordinate Jacobian is \(h^m|u_m|\). By the endpoint cofactor, \(|G_{0m}|=|u_m|^{-1}|w_m-E-h/r_m|^{-1}\). Integrate the last potential at cost \(C\). Bound the other densities by \(M\) but keep \(|r_i+1/r_{i-1}|\le B=2\ell/h\). What remains is bounded by \(C(2Mh)^m\) times the largest log integral of \(e^{\delta\sum y_i}\) on any sign sheet. This step keeps the pole and its neighbour in the same integral.

5. **Derived here.** Put \(D=\log(2B)\), \(g=2D e^{\delta D}\). If \(1/|r_i|>2B\) for \(i<m\), or \(|r_{i+1}|>2B\), the paired magnitudes \(t=1/|r_i|, v=|r_{i+1}|\) satisfy \(|v-t|\le B\). On this event both exceed \(B\) and their ratio lies in \([1/2,2]\). The pairs are disjoint, and the log integral of each, with its weight \((v/t)^\delta\), is at most 16. For instance integrate twice over \(t>2B\) the area bound \(\int(dt/t)\log[(t+B)/(t-B)]\le4\), and allow the weight 2. Every other coordinate costs at most \(g\), except that the unpaired last coordinate may range down to \(-\infty\) at additional cost at most \(1/\delta\). Summing over pair positions gives at most \((1+1/\delta)g^m(1+16/g^2)^m\). Since \(g/(2\ell)\le\exp(5\log\ell/\ell)\), the two factors raised to power \(m\), after taking out \((2\ell)^m\), cost at most 2. Including step 3 and the discarded contributions proves (2). The scalar-pivot envelope of REPORT8 F3 would replace this width estimate by an optimized moment at each site.

6. **Derived here.** In an arbitrary finite induced graph \(\Omega\) take \(B_0=\Omega\cap B_m(x)\), \(B_1=\Omega\cap B_{m+1}(x)\) (squares), and \(D_1=\Omega\setminus B_1\). For \(y\in D_1\), applying the resolvent identity at both cuts expresses \(G^\Omega_{xy}\) as a sum of
\[
 h^2 G^{B_0}_{xu}\,G^\Omega_{vw}\,G^{D_1}_{ty}
\]
over oriented edges \(u\to v\) leaving \(B_0\), \(w\to t\) leaving \(B_1\); \(v,w\) both lie in the intermediate layer. This identity follows by expanding first on the left at the inner cut and then on the right at the outer cut. Conditional on the rest, \(\mathbb E_{v,w}|G^\Omega_{vw}|^s\le 2C\). For distinct sites fix the difference of the two Gaussians. Their mean, independent of the difference, has variance \(1/2\); the real two-site Schur complement has the form of this scalar times identity plus a fixed real symmetric matrix. The spectral resolution, subadditivity and splitting the scalar integral at one give the bound. Coincident sites use the one-site estimate. After this integration the two remaining factors live in independent volumes. This is the finite-volume fractional-moment criterion needed here, proved directly; it is of the Aizenman–Schenker–Friedrich–Hundertmark type.

7. **Derived here.** Weight endpoints by \(e^{\theta|y_1-x_1|}\), where \(\theta=-\log b-20\log\ell/(m+2)>0\). For the sum over \(y\in D_1\), the coefficient multiplying the maximal weighted susceptibility in a smaller graph is at most
\[
 [8(m+2)+4]^2\,2C h^{2s}\ell^6 b^m e^{\theta(m+2)}
 \le \ell^{15} b^{m+2}e^{\theta(m+2)}\le\ell^{-5}.
\]
Each square cut has at most \(8(m+2)+4\) edges, and \(|t_1-x_1|\le m+2\). The local terms inside \(B_1\) have bounded total \((2m+3)^2\,2C e^{\theta(m+1)}\), using the same two-site averaging. Induction on volume bounds the susceptibility uniformly by twice this local constant. Apply §1.2 with \(|\sum hG|^s\le h^s\sum|G|^s\) at the at most four source neighbours, and use \(K=4h+\sqrt{2\theta d}\). The half-plane plateau is at most a fixed \(h\)-dependent constant times \((1+K)e^{-\theta d}\), uniformly in finite squares, hence on the lattice by §1.3. This proves the left inequality of (1).

## 3. A buffered strip and a lower comparison for a positive-width resolvent

1. **Derived here.** Keep \(h,p,b\) as in (1). Set
\[
 a=e^{-\sqrt\ell},\quad D=\ell-4\sqrt\ell,\quad W=p\ell,\quad
 R=\lceil100p\rceil,\quad \eta=e^{-10W},\quad \epsilon=e^{-\sqrt\ell/2}.
\]
In the square of radius \(L=100(d+R+1)\) let \(P\) be the horizontal segment with vertices \(0,\ldots,d\). Distances from it in this section are graph distances. Require \(|v_j|>a\) at every site with distance \(1\le k\le2R\). The probability is at least \((1-2Ma)^{4Rd+8R^2+4R}\), since the size of shell \(k\) is \(2d+4k\). Conditional potentials there are independent, with an even density. We leave all sites beyond the strip free. All inner estimates below are uniform over its allowed potentials.

2. **Derived here.** Delete every site of the shell at distance \(R\), one at a time, at energy \(z=i\eta\). If \(j\) is the next site and \(G'\) the resolvent with it deleted as well, the one-site Schur complement gives
\[
 G_{0d}=G'_{0d}+c/(v_j-\zeta),\qquad
 \zeta=i\eta+B_j^tG'B_j,\qquad \|B_j\|\le2h .
\]
Here \(B_j\) is the hopping vector to the surviving neighbours; signs in \(c\) will be immaterial. We claim \(|\zeta|\le t=\eta+16h^2/a\), uniformly during all deletions. Intersect the surviving graph with the graph-distance ball of radius \(R-2\) about \(j\), using the original lattice metric. All its sites satisfy the detuning requirement. Its Dirichlet inverse has norm at most \(2/a\), and the compression between neighbours of \(j\) and the inner boundary has norm at most \((2/a)(4h/a)^{R-3}\). These follow by the operator-norm Neumann series, whose terms of order below the indicated distance vanish between the two sets. Reconnect the ball by a hopping operator of norm at most \(4h\). The resolvent identity and \(\|G'\|\le1/\eta\) bound the neighbour-to-neighbour compression by \(2/a+(8h/(a\eta))(4h/a)^{R-3}\le4/a\). The last inequality follows from \(\log(a/(4h))\ge .9\ell\) and \(R-3\ge90p\). This gives the asserted bound despite arbitrary poles in both components away from the deleted shell.

3. **Derived here.** In the squared Schur formula replace the denominator by \((|v_j|+t)^2\). The term linear in \(v_j\) in the squared numerator integrates to zero against the even conditional density times the even reciprocal bound. The quadratic term alone gives
\[
 \mathbb E_j |G_{0d}|^2\ge (1+t/a)^{-2}|G'_{0d}|^2 .
\]
This proves a lower comparison at the narrow width \(\eta\) with factor \((1+t/a)^{-2(2d+4R)}\) after all deletions. The remaining endpoint element is that of the finite island at distances \(<R\). This verifies the reverse deletion algebra of REPORT9 §6.2 and changes the estimate for its Schur shift. The global norm bound \(4h^2/\eta\) used there would be too expensive at the present width.

## 4. Integrating a confined walk on the enclosed segment

1. **Derived here.** Eliminate the detuned sites of the island onto \(P\). Write \(F(z)\) for the segment Schur matrix. Its diagonal contains the adjustable physical potentials with slope one. Write its entries as those of the bare path minus \(zI\) plus \(H_{ij}(z)\). For \(z=0,i\eta\), \(k=|i-j|\),
\[
 |H_{ij}(z)|\le H_k:=\frac{32h^2}{a}(4h/a)^k,qquad
 \|F(i\eta)-F(0)\|\le 2\eta .                                      \tag{3}
\]
A walk contributing to the correction passes through at least \(k+1\) detuned vertices and has length at least \(k+2\). Summing \(4^l h^l a^{1-l}\) gives the first bound. The eliminated block has resolvents of norm at most \(2/a\) at both energies and the coupling has norm at most \(4h\). Their difference uses the resolvent identity and costs at most \(64h^2\eta/a^2\) in addition to the bare \(\eta\).

2. **Derived here.** Choose real signed amplitudes \(u_0=1\), \(u_i=\pm e^{s_i}\), \(1\le i\le n=d+1\), with \(|s_i|\le W\) and \(|s_i-s_{i-1}|\le D\), \(s_0=0\). Denote by \(u\) their vector through index \(d\). Solve for the \(n\) physical segment potentials from
\[
                      F(0)u=h u_n e_d .                              \tag{4}
\]
Each row gives exactly one potential. The two nearest ratios, including the terminal forward ratio where appropriate, cost at most \(2he^D\). The sea costs at most \(H_0+2\sum_{k\ge1}H_k e^{kD}\). Since \(4he^D/a=4e^{-3\sqrt\ell}\), all \(|v_i|\le 3e^{-4\sqrt\ell}\). The changes in the diagonal implement the real self-energy of every allowed sea.

3. **Derived here.** For either energy the endpoint cofactor of \(F(z)\) has modulus at least \(h^d(1-\epsilon)^d\). Indeed take the submatrix with rows \(0,\ldots,d-1\) and columns \(1,\ldots,d\), divide by \(h\) and conjugate so that entry in row \(i\), original column \(j\), is multiplied by \(q^{j-1-i}\), \(q=e^{\ell-2\sqrt\ell}\). Its bare part is minus identity plus a first subdiagonal of modulus at most \((3e^{-4\sqrt\ell}+\eta)/(hq)\) and a second of modulus \(q^{-2}\). The row and column sums of the absolute sea error are at most
\[
 \frac{H_0}{hq}+\frac{1}{hq}\sum_{k\ge1} H_k(q^k+q^{-k})
 \le \frac{3H_0}{hq},
\]
since \(4hq/a=4e^{-\sqrt\ell}\). Combining these bounds gives operator-norm error from minus identity at most \(\epsilon\) (use the geometric mean of maximal row and column sums). Conjugation does not affect the determinant. This argument uses the small *physical* potentials constructed in step 2.

4. **Derived here.** The parametrization (4) is injective on the union of all sign sheets in the specified domain. Given the potentials, the first \(d\) rows, with \(u_0=1\), have a unique solution for \(u_1,\ldots,u_d\) by the cofactor bound; the last row gives \(u_n\) uniquely. Differentiating (4) with respect to the free amplitudes gives \(\operatorname{diag}(u_i)\,dv=h e_d\,du_n-F(0)\,du\), with \(du_0=0\). Expansion along the last column and conversion to log moduli gives the absolute Jacobian \(h|\operatorname{cof}_{0d}F(0)|\,|u_n|\), at least \(h^n(1-\epsilon)^d e^{-W}\). The independent Gaussian density on the segment is at least \([M\exp(-5e^{-8\sqrt\ell})]^n\). These estimates are uniform even for paths whose signed amplitudes change sign at each site.

5. **Derived here.** For independent uniform increments on \([-D,D]\), the probability to stay within \([-W,W]\) through \(n\) steps is at least \(\operatorname{sinc}(\pi D/(2W))^n\ge(1-p^{-2})^n\). For the killed walk apply its positive kernel to \(\cos(\pi x/(2W))\) on this interval. Removing the negative part of the cosine outside the interval can only increase its full convolution there, since \(D<W\). Iterate from \(x=0\) and use that the cosine is at most one. From steps 4–5 the probability of the constructed segment set, conditional on any allowed island sea, is at least
\[
       e^{-W}(1-\epsilon)^d
       [4M hD\,e^{-5e^{-8\sqrt\ell}}(1-p^{-2})]^n .                 \tag{5}
\]
The factor 4 consists of two signs at every free amplitude and the two sides of the increment interval of width \(2D\).

6. **Derived here.** We need a determinant *upper* bound at positive imaginary energy. Put \(U=\operatorname{diag}(u_0,\ldots,u_d)\), \((Lv)_i=v_i-v_{i+1}\) for \(i<d\), \((Lv)_d=v_d\) (here \(L\) denotes a matrix only in steps 6–7). Let \(C_0=\operatorname{diag}(h|u_i u_{i+1}|)_{i=0}^d\) including the free terminal amplitude. In coordinates \(w=C_0^{1/2}Lv\), the real quadratic form \(v^t U F(0) U v\) has a matrix of norm at most \(1+\epsilon\). To see this, (4) gives row sums zero except for the terminal \(hu_d u_n\). Thus the form is a sum of signed edge squares with conductances \(-F_{ij}(0)u_i u_j\) and terminal term \(hu_d u_n v_d^2\). The bare conductances and terminal term give a diagonal sign matrix in \(w\). For an error edge \(i<j\), use
\[
 |v_i-v_j|^2\le k\sum_{r=i}^{j-1}|v_r-v_{r+1}|^2,\qquad
 |u_i u_j|/|u_r u_{r+1}|\le e^{(k-1)D}.
\]
At most \(k\) intervals of length \(k\) cover any fixed bond. The form error relative to \(\|w\|^2\) is at most \(\sum_{k\ge1} k^2 H_k e^{(k-1)D}/h\le\epsilon\), a geometric-power sum with ratio \(4e^{-3\sqrt\ell}\). This uses the row-sum identity also for all diagonal sea corrections; a separate per-site bound on those diagonal terms in gradient coordinates would grow with distance.

7. **Derived here.** Write \(S=U L^{-1} C_0^{-1/2}\). Then \(S^tF(0)S\) is the matrix in step 6. The decreasing singular values obey \(s_j(S)\le 2n e^{2W}/(j\sqrt h)\), \(1\le j\le n\). Indeed those of \(L^{-1}\) are \([2\sin((2j-1)\pi/(4n+2))]^{-1}\le 2n/j\), by the difference equation of \(L^t L\) with one free and one anchored end (eigenvectors \(\cos((i+1/2)(2j-1)\pi/(2n+1))\)). Also \(\|U\|\le e^W,\ \|C_0^{-1/2}\|\le e^W/\sqrt h\). From (3) and the singular-value product inequality \(s_{2j-1}(AB)\le s_j(A)s_j(B)\), the perturbation \(S^t[F(i\eta)-F(0)]S\) has \(j\)-th decreasing singular value at most \(g(n/j)^2\) with \(g=32\eta e^{4W}/h\). The product inequality follows by restricting inputs to the intersection of the subspace for the second factor and the preimage of that for the first; their codimensions add. Adding the real matrix of norm \(1+\epsilon\) gives singular values at most \(1+\epsilon+g(n/j)^2\). Therefore the normalized absolute determinant is at most \(\exp[n(\epsilon+\pi\sqrt g)]\), since
\(\sum_{j=1}^n\log(1+g(n/j)^2)\le n\int_0^\infty\log(1+g/x^2)dx=\pi n\sqrt g\) by integration by parts. Finally \(|\det S|^{-2}=h^n |u_n|\) by telescoping. This gives
\[
 |\det F(i\eta)|\le h^n e^W\exp[n(\epsilon+\pi\sqrt g)],\qquad
 |G^{\rm island}_{0d}(i\eta)|\ge
 h^{-1}e^{-W}(1-\epsilon)^d e^{-n(\epsilon+\pi\sqrt g)} .             \tag{6}
\]
The second inequality uses step 3 at the *same* imaginary energy and the block inverse formula. The determinant estimate keeps the cumulative effect of the small imaginary part exponential in \(n\sqrt g\) uniformly in length.

8. **Derived here (algebra check).** Exact rational arithmetic on a six-by-three two-dimensional patch verifies both Jacobian determinant identities, the common Laplacian cofactor, the anchored gradient form and the reconstructed marked vector. The inequalities in this section follow from steps 1–7 for every allowed strip. [Exact verification](scratch10/cofactor_check.py)

## 5. Lower bound on the lattice population

1. **Derived here.** An \(N\)-site patch satisfies, sample by sample, \(\sum_j |u_j(0)u_j(d)|^2\ge (\eta^2/N)|G_{0d}(i\eta)|^2\) by spectral expansion and Cauchy–Schwarz. The spectrum is simple almost surely. Multiply the strip probability in §3.1, the deletion factor in §3.3, the conditional probability (5), the square of (6), and \(\eta^2/N\). These operations are legitimate in that order: shell sites are integrated after fixing the other potentials under the strip conditioning. Once they are removed, the lower estimate integrates potentials of the segment with the surviving sea held fixed. No independence of two weighted copies of a plateau enters the argument. At fixed \(h\), all factors of the resulting bound that depend on \(R,W\) alone have zero log cost per unit distance. The square has \(N=(2L+1)^2\) with \(L=100(d+R+1)\), so its dimension has the same property.

2. **Derived here.** In particular the liminf of the \(d\)-th root of the patch plateau is at least
\[
 b\,(1-2Ma)^{4R}(1+t/a)^{-4}
 (D/\ell)(1-p^{-2})\,e^{-5e^{-8\sqrt\ell}}
 (1-\epsilon)^3 e^{-2(\epsilon+\pi\sqrt g)}\ \ge b e^{-10/p^2}.    \tag{7}
\]
For explicit checks, \(-\log(1-x)\le 2x\) on \([0,1/2]\), \(R\le101p\), \(1-D/\ell=4/\sqrt\ell\), \(g=32e^{-6W+\ell}\). Each of \(8R(2Ma),4t/a,8/\sqrt\ell,5e^{-8\sqrt\ell},8\epsilon,2\pi\sqrt g\) is at most \(p^{-2}\) in the stated range; the confinement costs at most \(2p^{-2}\). In §1.3 choose \(K=4h+\sqrt{2L\ell}\). Both error terms have inverse exponential rate at least \(50(\ell/2-\log8)>2\ell\) per unit \(d\). Subtraction preserves (7) for the infinite-lattice axial plateau; that site belongs to the half-plane. This proves the right side of (1). Other paths in the island were included in the Schur matrix, and the shell comparison integrated over all couplings to the exterior before using the segment construction.

3. **Derived here.** The factor-of-four loss in the previous lower estimate has a different origin from a sign restriction. In REPORT9 §6.3 the Jacobian already sums **both** signs. Its independent heights range over a band of length \((1/2-1/\sqrt\ell)\ell\) at each site. This gives asymptotic log volume \(\ell/2\) per step compared with \(2\ell\) in (5). The original deletion factor tends to one and contributes no limiting constant either. The issue there is that a global bound \(4h^2/\eta\) on the Schur shift discourages choosing a smaller \(\eta\), while the direct forward-solution estimate ties the permitted total height range to \(\eta\). Here the shell makes a much smaller \(\eta\) affordable, and a confined walk in a broad band recovers almost the whole signed increment volume. The explicit estimates (5) and (7) quantify both costs.

## 6. A one-sided plateau equivalent on the wider windows

1. **Derived here.** There is also a joint-limit lower bound with its polynomial prefactor. For the same \(h\) as in (1), along **every** sequence \(h\downarrow0,\ d\to\infty,\ d\le h^{-1/1000}\),
\[
 \liminf\ \frac{Q_d(\infty)}
 {\displaystyle \frac{\sqrt{3\pi/8}}{\ell d^2}
                [\,2Mh K_0(h^2)\,]^d}\ \ge 1.                       \tag{8}
\]
Here \(K_0(h^2)=\int_{\mathbb R}\exp[-h^2\cosh(2y)]dy\). This one-sided G1 result uses a different sea comparison from §3. It allows tall excursions by controlling displacements on *all subintervals* and uses the cofactor on the segment instead of successive shears. In particular there is no fixed truncation of the soft step width in (8).

2. **Derived here.** Use the square of radius \(100(d+1)\). Fix a deterministic real marked energy \(E\). With probability at least \(1-10^6(d+1)^2 h^{1/4}\) over the sea outside the segment, its block has inverse norm at most \(2h^{-1/4}\) and all segment Schur corrections obey
\[
                  |H_{ij}(E)|\le h^{3/2}(256h)^{|i-j|}.              \tag{9}
\]
For the norm exclude any sea potential within \(2h^{1/4}\) of \(E\), then use the hopping norm \(4h\). For (9), before making this exclusion, expand the sea resolvent between the two neighbour sets by §1.1 at exponent \(1/2\). Each route with \(l\) edges including both external hops costs at most \(h^{l/2}2^{l-1}\), has \(l\ge k+2\), \(k=|i-j|\), and there are at most \(4^l\) choices. This holds also on the diagonal, where the sea vertices within each expansion are distinct. Markov's inequality at the square root of the threshold in (9) gives at most \(128 h^{1/4}2^{-k}\). Sum over entries and add the detuning exclusion. This independently checks the sea estimate used in REPORT9 §7; no weight on the sea has yet been imposed.

3. **Derived here.** Let \(Z=K_0(h^2)\). Take independent increments \(Y_i\) with density \(e^{-h^2\cosh(2y)}/Z\), partial sums \(s_i\), \(s_0=0\), and define the sign-independent event
\[
 \mathcal G=\{\ |s_j-s_i|\le(j-i)(\ell-\log512)+\ell/8
                                  \quad(0\le i<j\le d)\ \}.
\]
Then \(\Pr(\mathcal G^c)\le2d h^{1/8}\). In fact \(Z\ge\ell\) by integration on \([-\ell,\ell]\) and \(1-e^{-x}\le x\), and \(h\mathbb E e^{\pm Y}\le\sqrt{\pi/2}/Z\) by substituting \(v=he^y\) on the full real line for the positive moment. Exponential Markov and the union bound cost at most \(2d h^{1/8}\sum_{k\ge1}(512\sqrt{\pi/2}/Z)^k\). The additive allowance \(\ell/8\) in this estimate is spent only twice for any given bypass, even if it skips almost the entire segment.

4. **Derived here.** On \(\mathcal G\) prescribe the segment amplitudes \(u_0=1,u_i=\pm e^{s_i}\), \(1\le i\le d\), with all signs free. Set all physical segment potentials by \(F(E)u=0\), where \(F(E)\) is the sea Schur matrix for \(H-E\). The bare potentials are \(w_i=E+h\sum_{j\sim i,\,j\in P}u_j/u_i\). By (9), \(|v_i-w_i|\le 4h^{11/8}\), since \(|u_j/u_i|\le h^{-1/8}(512h)^{-k}\) at distance \(k\). Also \(|w_i-E|\le2h^{-1/8}\). The cofactor of this physical segment has modulus at least \(h^d(1-h)^d\). To verify it, \(U F(E)U\) has row sums zero, so it is a signed weighted Laplacian. Fix one vertex at zero in its quadratic form; differences on the \(d\) nearest bonds are now independent coordinates with absolute Jacobian one. As in §4.6, the absolute relative form error in the nearest-bond conductance metric is at most
\[
 \sum_{k\ge1} k^2 h^{3/2}(256h)^k h^{-1}
                  (512h)^{-(k-1)}h^{-1/4}\le 10^4h^{5/4}\le h .
\]
Here the two subintervals from \(i\) to \(r\) and from \(r+1\) to \(j\) supply the two allowances. The normalized form is within \(h\) in norm of a diagonal sign matrix, so its absolute determinant is at least \((1-h)^d\). Undoing normalization multiplies by \(\prod_{i<d}h|u_i u_{i+1}|\). In a row-sum-zero symmetric matrix with a nonzero reduced determinant, every signed cofactor equals this reduced determinant, by the adjugate identity and the one-dimensional constant nullspace. Undoing \(U\) on the endpoint minor cancels all amplitude factors, giving the asserted cofactor bound.

5. **Derived here.** Average first over the last physical potential at fixed sea and other segment potentials. The resulting plateau density in \(E\) has observable the squared *normalized* amplitude at zero, since the eigenvalue derivative is the squared normalized amplitude at the last site. On the constructed states this observable is at least \((1+64h^{3/2})^{-1}/\sum_{i=0}^d u_i^2\) by the sea inverse bound. At fixed \(E\) the Jacobian for \((s_1,\ldots,s_d)\mapsto(v_0,\ldots,v_{d-1})\) is \(|\operatorname{cof}_{0d}F(E)|\,|u_d|\), by differentiating the first \(d\) rows as in §4.4. The cofactor guarantees uniqueness for fixed earlier potentials and \(u_0=1\); it does not depend on \(v_d\). The solved last-site density is included in the product of all \(d+1\) Gaussian densities. For \(|E|\le h^{-1/6}\) their ratio to the bare product is at least \(\exp[-16(d+1)h^{11/8-1/6}]\), by step 4. Thus the mark density on these signs and heights bounds the bare-chain density from below with an explicit multiplier. The comparison is made before integrating the common energy, and uses the norm of the reconstructed physical state.

6. **Derived here.** In the bare product write \(q_i=(w_i-E)/h\). Completing the common-energy square gives \(M^d/\sqrt{d+1}\) times \(\exp[-h^2\sum q_i^2/2+h^2(\sum q_i)^2/(2(d+1))]\). Its conditional Gaussian common energy has mean of magnitude at most \(2h^{-1/8}\) and variance \(1/(d+1)\), so our energy cut loses at most the relative fraction \(2\exp[-(d+1)h^{-1/3}/8]\). Drop the positive exponent. Sum the remaining term over the signs of ratios: this gives \(2^d\prod_i e^{-h^2\cosh(2Y_i)}\prod_{i<d}\cosh(h^2 e^{Y_{i+1}-Y_i})\), as the adjacent sign products are independent uniform signs. Drop the coshes. The surviving height weight is \(A=e^{s_d}/\sum_{j=0}^d e^{2s_j}\le1\). Combining steps 2–5, and (for the volume error) §1.3 with \(K=4h+\sqrt{2L\ell}\), gives the explicit bound for \(2\le d\le h^{-1/1000}\)
\[
 Q_d(\infty)\ge (1-10^8(d+1)^2 h^{1/4})
       \frac{(2MhZ)^d}{\sqrt{d+1}}
       [\,\mathbb E A-2d h^{1/8}\,]- h^{2d}.                          \tag{10}
\]
For the volume error, \(L=100(d+1)\), \(8\sqrt h\le h^{.49}\); the square-root boundary tail costs \(h^{.245 L}\) times the prefactor in §1.3, which is at most \(10^5(L+1)(1+\sqrt\ell)\). All losses before this subtraction are multiplicative, except for removing \(\mathcal G^c\) under the independent reference steps.

7. **Derived here.** For any cyclically exchangeable increments and \(v=s_d\), set \(\pi_k=e^{2s_k}/\sum_{j<d}e^{2s_j}\) for \(0\le k<d\). Under rotation after index \(k\) the weight is \(e^v\pi_k/[(1+e^{2v})\pi_k+\sum_{j>k}^{d-1}\pi_j+e^{2v}\sum_{j<k}\pi_j]\ge\pi_k/(2\cosh v)\). Thus \(\mathbb E A\ge d^{-1}\mathbb E[1/(2\cosh s_d)]\). For the independent reference in step 3 the density of \(s_d\) at bounded \(v\), times \(\ell\sqrt d\), tends uniformly there to \(\sqrt{3/(2\pi)}\). For detail, the density of \(Y/\ell\) tends in \(L^1\) to the uniform density on \([-1,1]\). The missing unnormalized mass inside \([-\ell,\ell]\) is at most \(h^2\sinh(2\ell)\le1/2\), and the tails at \(\ell+x\) and its negative are bounded by \(e^{-e^{2x}/2}\) for \(x\ge0\). This gives convergence of the variance to \(1/3\) and a bounded fourth moment as well. Total variation of the scaled density is at most \(2\ell/Z\le2\). In Fourier inversion its characteristic function is therefore bounded by \(2/|t|\), converges uniformly to \(\sin(t)/t\), and from the symmetric Taylor expansion is bounded in modulus by \(e^{-t^2/12}\) in a fixed neighbourhood of zero for sufficiently small \(h\). Split the Fourier integral at that neighbourhood and at \(|t|=4\). The middle interval is exponentially small in \(d\), the far integral is bounded by \(8\cdot2^{-d}/(d-1)\), and rescaling \(t=u/\sqrt d\) at zero gives the stated limit by Gaussian domination. Integration over bounded \(v\), then exhaustion, gives \(\liminf \ell d^{3/2}\mathbb EA\ge\sqrt{3\pi/8}\). The discarded \(2d h^{1/8}\) is \(o(1/(\ell d^{3/2}))\) throughout our window. Equation (10) proves (8).

8. **Derived here.** By the Bessel expansion \(Z=2\ell+\log2-\gamma+O(h^4(1+\ell))\) (REPORT7 §2.3, REVIEW7 §2), (8) implies a necessary condition on *any* candidate G1 law with the stated width expansion and a window containing every \(d\to\infty\) up to \(\ell^c\), \(c>1\):
\[
                          c_0\ge(\log2-\gamma)/2.                     \tag{11}
\]
Indeed its prefactor must satisfy \(A(h)\sim\sqrt{3\pi/8}/\ell\) by the refereed slow joint limit of REPORT7 (1) at, for instance, \(d=\lfloor\sqrt{\log\ell}\rfloor\), and the candidate expansion. Use (8) at \(d=\lfloor\ell\rfloor\) to get (11). More generally if \(d/\ell\to\alpha\in(0,\infty)\), the liminf relative to the uncorrected large-\(d\) equivalent is at least \(\exp[\alpha(\log2-\gamma)/2]\). This removes the truncated-tail loss in REPORT9 (11). It is one-sided even when its lower side grows exponentially relative to the uncorrected formula.

## 7. Exact obstructions and missing inequalities

1. **Derived here (fixed distances).** Write \(U_d=h^d\ell^{d-1} C_d\), \(C_d=2^{d-1}\pi M^d V_d/\sqrt{d+1}\). The fixed-distance half-plane equivalent \(Q_d\sim U_d\) is the refereed lattice theorem: the unique shortest axial route contributes at leading order, with off-path bypasses and the farther half-plane landings estimated by depleted paths and volume truncation. The exact excursion volumes for \(d=2,3,4\) are \(1,1,4/3\), respectively. Thus
\[
 \lim_{h\downarrow0}\frac{(2^2Q_2)(4^2Q_4)}{(3^2Q_3)^2}
        =\frac{1024}{243\sqrt{15}}\ne1 .
\]
Any common \(A(h)d^{-2}\lambda(h)^d(1+o(1))\) at all three distances gives precisely one for this limit. The correct bounded-distance prefactors are \(C_d\); the \(d^{-2}\) asymptotic requires a lower endpoint tending to infinity. [REPORT2 (13)–(14)](REPORT2.md) and [REVIEW7 §§1, 3](REVIEW7.md).

2. **Proved input (isolated chain only).** At marked energy zero the chain rate is \(2Mh\Lambda_h\), where \(\Lambda_h\) is the top eigenvalue of \(T_{ij}=(h^2)^{i+j}K_{i-j}(h^2)/\sqrt{(2i)!(2j)!}\) on nonnegative integer indices. In particular \(Z(\Lambda_h-Z)\to\pi^2/8\). The coshes change the log rate by \((\pi^2/8+o(1))/Z^2\), leaving the additive constant in the width unchanged. This distinction matters at \(d\asymp\ell^2\) even on the chain. For the unpinned zero-energy transfer ensemble the candidate range scale is \(s_{\rm path}(h)=2\sqrt{(\log\Lambda_h(t))''|_{t=0}}\) with Bessel order \(i-j+t/2\) in the tilted matrix. The 2 converts a height range to a largest adjacent height sum. These inputs establish a central limit theorem before imposing either the endpoint weight or the gap test. [REPORT7 §§2.4–2.7](REPORT7.md) and [REVIEW7 §2](REVIEW7.md).

3. **Derived here (static criterion).** For example target \(d\to\infty,\ d\le\ell^{3/2}\), let \(B_d=\sqrt{3\pi/8}(2MhZ)^d/(\ell d^2)\). In the patch of §6 let \(\mu\) be the unnormalized half-plane mark measure, assigning \(|u_j(0)u_j(x)|^2\) to eigenpair \(j\) and landing \(x\), followed by disorder averaging. Let \(\mathcal T\) require the axial landing, energy cut of §6.5, sea norm bound and (9), and the own segment log ratios in \(\mathcal G\). Two sufficient missing inequalities for this first G1 window are
\[
  \mu(\mathcal T^c)=o(B_d),\qquad
  h^d\sum_{\pm}\int_{\mathcal G,\ |E|\le h^{-1/6}}
          A(y)\prod_{i=0}^d\rho(E+h q_i)\,d^dy\,dE
          \le (1+o(1))B_d .                                         \tag{12}
\]
Here the second integral has exactly the bare \(q_i\) of §6.4 and counts every ratio sign once. For sufficiency, on \(\mathcal T\) the same singular-value argument of §6.4 gives the upper cofactor \(h^d(1+h)^d\), the inverse Gaussian comparison in §6.5 holds as well, and the normalization observable is at most its bare value. The sea indicator can then be integrated at cost at most one. Equations (8) and (12), with §1.3, would give the equivalent. Section 6 controls the complement under a *reference* product measure, whereas (12) involves the actual marks. The second inequality must handle the positive common-energy exponent, the adjacent coshes and the cyclic endpoint factor without losing the sharp constant. An exponential rate alone permits a relative factor exponential in \(o(d)\). Also §2.7 discards a factor polynomial in \(\ell\) at every box crossing. Both losses exceed the accuracy needed in (12). The first off-axis landings with one extra transverse hop each have \(d+1\) shortest routes and the axial two-extra-edge detours number \(d(d+1)\), by choosing two distinct transverse-hop columns and the first vertical sign. These counts give no upper bound for their *marked* weight at growing \(d\). Equations (1) and (8) do not identify orders in \(h\) for a lattice detour or sea correction to a transfer eigenvalue.

4. **Derived here (time criterion).** Under the normalized half-plane mark law \(\nu=\mu/\mu(1)\) on a patch put \(b_k=u_k(0)u_k(x)\), and choose \(k_*\ne j\) minimizing \(b_k/b_j\). Set \(Y=\log(h/|E_j-E_{k_*}|)\) and \(e_j=|1+b_{k_*}/b_j|+\sum_{k\ne j,k_*}|b_k/b_j|\). One sufficient missing joint estimate, with an explicit scale to test, is a coupling of this law to a standard Brownian bridge of range \(R_B\) such that, with \(s=s_{\rm path}(h)\),
\[
 \mathbb E_\nu e_j+
 \mathbb E\min\{1,|Y/(s\sqrt d)-R_B|\}=o(1),\qquad s\sqrt d\longrightarrow\infty .
                                                                        \tag{13}
\]
Use the radius of §6, or increase it to control the time range. To verify the implication, spectral expansion gives the marked row \(1+\sum_{k\ne j}(b_k/b_j)\operatorname{sinc}(\sigma T(E_k-E_j))\). The error on replacing it by \(1-\operatorname{sinc}(e^{\log(JT)-Y})\) is at most \(e_j\). Outside a transition band of half-width \(w=(s\sqrt d)^{1/2}\) in log time, replacing the latter by \(\mathbf1_{Y\le\log(JT)}\) costs at most \(e^{-w}\); inside it the error is at most two. The coupling implies uniform convergence of the distribution functions to the continuous bridge-range law after scaling. This controls the transition band uniformly, including all earlier times for a first crossing. Strict increase at \(F^{-1}(f)\) then gives the quantile by bracketing. For the lattice choose a radius large enough that the absolute static and dynamical errors divided by (8)'s scale vanish, e.g. for \(JT\le e^{H s\sqrt d}\), \(L=\lceil100(d+1+H s\sqrt d/\ell)\rceil\) for fixed \(H>0\). Indeed the dynamical Duhamel loss is at most \(8JT\) times the expected boundary norm, bounded by the square root of REPORT2 (7) with walk tail \((8\sqrt h)^L/(1-8\sqrt h)\) and \(K=4h+\sqrt{2L\ell}\); §1.3 covers the static error. Condition (13) is sufficient, stronger than necessary when several companion levels share the opposite-sign weight. Neither a real-energy cofactor comparison on a lower-mass subset nor a CLT for the unconstrained transfer process bounds the signed row under the *actual* normalization. [REPORT7 §1](REPORT7.md) and [REVIEW7 §2](REVIEW7.md).

5. **Derived here (rate existence criterion).** A single direction suffices for G3. For example, with \(l_d=-\log Q_d(\infty)\), it suffices to show
\[
                 l_{i+j}\le l_i+l_j+C(h)\sqrt{i+j}
                     \quad(i,j\ge1).                                  \tag{14}
\]
Indeed, iterated doubling from block length \(k\) costs at most \(3C(h)/\sqrt k\) per site. Form a general multiple of \(k\) by joining its binary blocks from smallest to largest. These joins have total cost at most \(6C(h)\sqrt{d}\) for total length \(d\), by the geometric series. Append the remainder of length less than \(k\); its cost divided by \(d\) vanishes at fixed \(k\). Then \(\limsup l_d/d\le l_k/k+3C(h)/\sqrt k\). Take \(k\to\infty\) along the liminf. The finite logs used here follow from the positive lower construction for large \(d\) and monotonicity in \(d\). The opposite one-sided inequality suffices by changing signs. Section 2 establishes submultiplication for a real fractional resolvent susceptibility with cuts, taking a supremum over depleted graphs. It gives an upper bound on the plateau. Sections 3–5 lower bound a squared resolvent at a positive width on selected strips. Replacing an *actual* \(Q_i Q_j\) in (14) by the product of those two strip floors need not bound it from above. Quantitatively (1) allows a log gap proportional to \((i+j)(20\log\ell/(m+2)+10/p^2)\) at fixed \(h\), which is not summable per site along doublings.

## Next theorem and odds

1. **Conjecture (65% subjective odds).** For \(d\to\infty\), \(d\le\ell^{3/2}\), the Gaussian half-plane plateau is asymptotic to \(B_d\) in §7.3. The next estimates to prove are (12), particularly the actual marked mass of atypical segment ratios. The estimates here already give the full lower constant on this window.

2. **Conjecture (70% subjective odds).** The fixed-disorder rate exists throughout the range of (1). Equation (14) would turn the two-limit estimate into a single spatial inverse rate at each such \(h\).

3. **Conjecture (45% subjective odds).** The actual time fraction has the Brownian-bridge range shape with leading scale \(2\ell/\sqrt3\) for \(d\to\infty,\ d\le\ell^{3/2}\). The reference-step variance has the required order, while the actual marked spectral-row estimate (13) remains open.
