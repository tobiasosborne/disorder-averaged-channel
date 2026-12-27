# A fixed-energy alternative without assuming a real Green-function limit

Working proof. Unrefereed. The setting is the Gaussian magnetic plane of the campaign, with hopping units, $\theta_x=\lambda v_x$, $K=-A_\phi+\operatorname{diag}\theta$, $\lambda=1/5$, $\phi=2\pi/3$. The notation $\mathbb P$ denotes the iid law on the field. The energy $e$ below is **any fixed deterministic real number**. It need not be a Lebesgue point selected in advance. Symbols in this file are local.

The principal question is whether conditioned spectral measures can lose the memory of the field at the launch site. This proof develops the weighted change of root also found in the independent drafts [D1](D1.md) and [D2](D2.md). I use a real finite-volume conditioning at exactly $e$ and keep the exterior data in the limit. The strategy bypasses convergence of the sample Green functions. A new point is a phase uniqueness argument for the magnetic difference equation. A separate transversality argument identifies intensities on the singular part of a *measure on disorder fields*. That singularity is distinct from spectral type as a measure on energies.

## 1. Phase uniqueness on a generic field

Let $\psi,\chi$ be complex functions on $\mathbb Z^2$ solving the eigenvalue equation entry by entry at energies $e,e'$ for the same field, with
$$
             0<|\psi_x|=|\chi_x| \quad\text{for all }x .
$$
No boundedness or summability of these solutions is required. Write $a_{xy}=A_\phi(x,y)$ for the hopping phases. For a common neighbour $y$ of two distinct sites $x,x'$ on an open side of a Manhattan diamond, let $z,z'$ be their respective other outward neighbours. Specifically the centres are lattice points, the radii are positive integers, an open side excludes the two axis vertices, and $x,x'$ are consecutive vertices along it (diagonal neighbours). Then $y$ is the unique common **outward** neighbour. Put
$$
 r=\frac{a_{xz}\psi_z}{a_{xy}\psi_y},\qquad
 r'=\frac{a_{x'z'}\psi_{z'}}{a_{x'y}\psi_y}.
$$
The following is a local genericity condition on $\psi$ for every such pattern.
$$
            \Im\big[(1+r)\overline{(1+r')}\big]\ne0 .
 \tag{G}
$$

### Lemma 1. Sparse disagreements

Assume the variables $\theta_x$ other than possibly $\theta_o$ are algebraically independent over the algebraic numbers. Then $e=e'$. Moreover in $[-n,n]^2$, $n\ge1$, the number of nearest-neighbour edges where $\chi_x/\psi_x$ differs at the endpoints is at most $30(64n+107)$.

**Proof.**

⟨1⟩1. We first count vertical edges by propagation in the positive horizontal direction. Write $u_{j,k}=\psi(j,k)$, and use the same recurrence for $\chi$ with $e'$:
$$
 u_{j+1,k}=(\theta_{j,k}-e)u_{j,k}-u_{j-1,k}
      -e^{i\phi j}u_{j,k-1}-e^{-i\phi j}u_{j,k+1}.
 \tag{1}
$$
This sign follows from the dictionary entries of $A_\phi$ and the minus sign in $K$. With $j=-n-1,-n$ retain both initial columns of both functions on $[-4n-6,4n+6]$. Adjoin their real and imaginary parts and the two energies to the field of algebraic numbers. The transcendence degree so added is at most $8(8n+13)+2=64n+106$, without any independence assumption on the initial data. The two magnetic phases are algebraic. Propagating through $j=n+3$ removes at most $2n+3$ rows at either transverse end. In the retained region all entries of column $j$ are polynomials in the earlier potential columns over this initial field.

⟨1⟩2. Fix $-n\le j,k\le n$. Regard the potential columns $j,j+1,j+2$ as new variables. Put $z_l=\theta_{j,l}$, $w_l=\theta_{j+1,l}$, $t_l=\theta_{j+2,l}$, $b_i=e^{-i\phi i}$. The equality of the two squared moduli at sites $(j+2,k)$ and $(j+3,k)$ gives two polynomial equations in the fifteen variables for $k-2\le l\le k+2$. Their coefficients belong to the initial field extended by the earlier columns.

⟨2⟩1. For a single solution the coefficient of $w_k z_k^2$ in $|u_{j+2,k}|^2$ is $-2e|u_{j,k}|^2$. Indeed the entire coefficient of $z_k$ in $u_{j+2,k}$ is $(w_k-e)u_{j,k}$. Consequently if $e\ne e'$ the first equation is nonzero as a polynomial for each of the chosen sites.

⟨2⟩2. The coefficient of $w_k z_k z_{k+1}$ in that same squared modulus is
$-2\Re(b_{j+1}u_{j,k+1}\overline{u_{j,k}})$.
It comes from the two terms $w_kz_ku_{j,k}$ and $-b_{j+1}z_{k+1}u_{j,k+1}$. In $|u_{j+3,k}|^2$ the coefficient of $t_k w_k w_{k+1} z_k z_{k+1}$ is
$-2\Re(b_{j+2}u_{j,k+1}\overline{u_{j,k}})$.
Indeed $w_{k+1}$ enters only through $-b_{j+2}u_{j+2,k+1}$, whose $w_{k+1}$ coefficient is $z_{k+1}u_{j,k+1}$ plus an earlier-column constant. The remaining required factors must come from the term $t_k w_k z_k u_{j,k}$. The two real linear forms on the complex product are independent since $\sin\phi\ne0$. Thus if the edge from $(j,k)$ to $(j,k+1)$ has different ratios, the two products differ by the strictly positive intensity assumption and at least one polynomial equation is nonzero. All real and imaginary parts used here are polynomials in the real site variables.

⟨1⟩3. Fix a residue class of $j$ modulo three and of $k$ modulo five. Within a group of three fresh columns the fifteen-variable rectangles in step 2 are disjoint. The groups of three columns from different $j$ are disjoint as well. If a location in the class provides a nonzero equation, the fifteen values there increase the transcendence degree over the preceding field by at most fourteen. This is just the definition of algebraic dependence. To sum the losses, adjoin the potentials in the rectangle of columns $[-n,n+2]$ and rows $[-4n-6,4n+6]$ in increasing column groups. Adjoin gaps one by one, and within a group adjoin the disjoint tested rectangles successively, followed by any remaining sites. For each tested rectangle all coefficients already belong to the preceding field, and a nonzero polynomial stays nonzero upon adjoining other numbers. No independence of the seed solutions from the field is used.

⟨2⟩1. If this rectangle has $N$ sites and there are $m$ such losses in the class, the total degree including the initial data is at most $64n+106+N-m$. The potentials alone have degree at least $N-1$. Hence $m\le64n+107$. Summing over the fifteen classes gives $15(64n+107)$. For different energies all $(2n+1)^2$ sites would give losses counted over these classes, impossible for all $n$. Therefore $e=e'$. For equal energies the same bound applies to the vertical disagreements.

⟨1⟩4. Interchange the coordinates and use the gauge $\widetilde u(j,k)=e^{-i\phi jk}u(k,j)$. The new horizontal hopping is one and the new vertical flux is $-\phi$, by substitution in (1). The ratios are unchanged up to coordinate interchange and the two forms in step 2 remain independent. Apply the same proof to horizontal disagreements. QED by steps 1–4.

### Lemma 2. A generic solution has unique phases

Under Lemma 1 and (G), $\chi$ is a constant of modulus one times $\psi$.

**Proof.**

⟨1⟩1. Some radius-three Manhattan diamond has constant ratio. Indeed partition the large square into disjoint squares of side seven (discard an incomplete strip at its edges). At least $\lfloor(2n+1)/7\rfloor^2$ such squares fit. For sufficiently large $n$ their number exceeds the linear bound of Lemma 1. One square has no internal disagreeing edge. It is connected and contains the diamond. Divide $\chi$ by its constant ratio there.

⟨1⟩2. Suppose $\chi=\psi$ on a Manhattan diamond of radius $m\ge3$. At any open-side vertex $x$, the two inward neighbours and the vertex itself agree. Subtract the equations at $x$, with the common energy from Lemma 1. For the two outward neighbours $y,z$, writing $\omega_v=\chi_v/\psi_v$, this yields
$$
                  \omega_y+r\omega_z=1+r .
$$
Both ratios are unit complex numbers. Since $r\ne0$, one of the two ratios equals one if and only if both do. Hence a single disagreement on the outward chain of a side propagates along the whole chain. Each side has $m-1\ge2$ consecutive open-side vertices.

⟨2⟩1. For two consecutive such vertices, $1+r$ and $1+r'$ are nonzero by (G). In the equation at the first vertex the possibilities for $\omega_y$ are $1$ and $(1+r)/\overline{(1+r)}$. Indeed $|\omega_y|=1$ and $|\omega_y-(1+r)|=|r|$. Subtracting squares gives a line intersecting the unit circle at $1$ and its reflection in the line through the origin and $1+r$, with a double point allowed. At the second vertex the same calculation with $r'$ gives an incompatible second value by (G). Therefore $\omega_y=1$ and there is no disagreement along that chain.

⟨2⟩2. All non-axis vertices on the next diamond are covered by these four chains. At each old axis vertex there is one inward and three outward neighbours. Two outward ones are now known to agree. Subtracting the equations forces the remaining axial neighbour to agree since its hopping has modulus one. This proves equality up to radius $m+1$.

⟨1⟩3. Induct from step 1 and undo the constant phase. QED by steps 1–2.

## 2. A real pinned solution at a prescribed energy

We construct a probability law up to its site density factor on pairs $(\theta,\psi)$ of a field and a formal solution with $\psi_o=1$. The argument uses real-energy finite problems, **not** a real boundary value of a plane Green function. Write $\rho_\lambda(t)=W\exp(-t^2/(2\lambda^2))$, $W=(\sqrt{2\pi}\lambda)^{-1}$. On finite sets the iid law always concerns the site energies before tuning. In the torus of odd side $N$ divisible by three, use the Landau phases modulo $N$. We take $N\to\infty$ through these integers, ignoring $N<9$. The phases and the magnetic translation factors are then periodic, the operator is covariant, and torus fields and functions are viewed in centred coordinates on the plane by periodic extension. Only fixed finite sets of coordinates are used in each limit.

### Lemma 3. Finite changes of root

For a fixed torus and root $a$, remove the root and let $D=K^{(a)}-e$, $b=A_\phi(\cdot,a)$ off $a$. Set
$$
       \psi_a=1,\quad \psi_{\ne a}=D^{-1}b,\qquad
       \zeta=e+b^*D^{-1}b,\quad \theta_a=\zeta .
 \tag{2}
$$
The finite positive measure $\mu_N^a$ on $(\theta,\psi)$ is the image of
$\rho_\lambda(\zeta)\,d\mathbb P_{\ne a}$ under (2). The solution is almost surely nonzero at every site. For every site $y$ and nonnegative Borel $F$,
$$
 \int |\psi_y|^2 F(\theta,\psi/\psi_y)\,d\mu_N^a
          =\int F\,d\mu_N^y .
 \tag{3}
$$
For $|e|\le B$, $B\ge1$, its mass lies in $[w_B,W]$ with
$w_B=(1-1/\sqrt{2\pi})W\exp(-(B+64/\lambda)^2/(2\lambda^2))$.

**Proof.**

⟨1⟩1. The determinant for the deletion in (2) has the full diagonal monomial of coefficient one. Every nonzero polynomial in finitely many real variables vanishes on a Lebesgue-null set by induction, separating the last variable and applying Fubini to its finitely many roots and the exceptional leading coefficient. Use squared modulus for complex polynomials. Thus the inverse exists almost surely and (2) is measurable. The two block equations show $(K-e)\psi=0$. The kernel has dimension one, since a vector vanishing at $a$ would vanish on the complement.

⟨1⟩2. Each remaining entry in (2) is a nonzero rational function of the nonroot diagonals. To see it, keep a shortest path from $a$ to $y$ and send the other diagonal entries to $+\infty$ simultaneously. The inverse on the remaining path tends to that of the corresponding path restriction whenever this is invertible, by Schur elimination and the bounded norm of the finite off-diagonal matrix. Choose the retained energies large enough for invertibility. There is no chord between nonconsecutive path vertices by shortest length. With the root removed the source is at the first path vertex only. The inverse entry connecting its ends has numerator the nonzero product of the intervening hoppings, by cofactor expansion. This proves nonvanishing almost surely. The same proof works for a finite effective block with arbitrary Hermitian corrections supported on its boundary if the path and its root lie in the interior.

⟨1⟩3. Fix $y\ne a$ and first condition off $\{a,y\}$. The complementary restriction is invertible at $e$ almost surely by step 1. Its Schur complement has the Hermitian form
$$
       \begin{pmatrix}\theta_a-A&-\bar c\\-c&\theta_y-B'\end{pmatrix}
$$
with real $A,B'$ and complex $c$ independent of both remaining diagonals. The case $c=0$ has probability zero by step 2 and Fubini, since it forces $\psi_y=0$ for almost every $\theta_y$. With $t=\theta_y$, the tuned value is $f(t)=A+|c|^2/(t-B')$, and $\psi_y=c/(t-B')$. This is a bijection of the two punctured lines onto one another and $|f'(t)|=|\psi_y|^2$. The measure density in $t$ is $\rho_\lambda(t)\rho_\lambda(f(t))$. Changing variables by $f$ proves (3), since renormalising the common one-dimensional kernel at $y$ gives exactly (2) there. The case $y=a$ is immediate. The same calculation compares the two field marginals, and magnetic translations carry these finite measures to the corresponding re-rooted ones with the translated solution phase normalised at the new root.

⟨1⟩4. The mass upper bound follows from $\rho_\lambda\le W$. Remove the four neighbours after removing $a$. The eliminated matrix exists almost surely by the same polynomial test. Conditional on the remaining variables and the centred deviations of the four neighbour diagonals, their mean $t$ has density bounded by $2W$ and $b^*D^{-1}b=b^*(tI-Z)^{-1}b$ with $Z$ Hermitian independent of $t$. Outside an event of probability at most $4(2\lambda/16)2W=1/\sqrt{2\pi}$ the distance from $t$ to its spectrum is at least $\lambda/16$ and $|\zeta|\le B+64/\lambda$, since $\|b\|^2=4$. Integrating the tuned density gives the lower bound. All arguments apply also to a large finite diamond with an arbitrary Hermitian correction on its boundary when the root and neighbours are interior. QED by steps 1–4.

### Lemma 4. Limits with exterior data and genericity

Pass to an arbitrary weakly convergent subsequence of $\mu_N^o$, writing its limit as $\mu$. Such subsequences exist. Its field marginal is denoted by $\sigma$. Almost surely for $\mu$ the field off the root is algebraically independent over the algebraic numbers, the solution is everywhere nonzero and satisfies (G). For every fixed finite Manhattan diamond $F$ about $o$ of radius at least three, this limit admits the following representation.

First draw exterior fields and the entries of a Hermitian matrix $G^{(F)}$ on $F^c$ with a probability law independent of the interior iid variables. No bounded operator on the plane is claimed for this matrix. Let $L$ be the hopping from $F$ to its exterior in $K$, and use on $F$ the matrix
$$
              K_F-e-L^*G^{(F)} L .
 \tag{4}
$$
Its random correction is supported on the boundary on both sides. Tune the root in this matrix as in (2), weight the draw by $\rho_\lambda(\zeta)$, and extend the solution by
$\psi_{F^c}=-G^{(F)}L\psi_F$ entrywise. For fixed exterior data, all entries of $\psi$ are rational in the true interior nonroot diagonals with the *same* denominator and degree at most $|F|$. The representation can use different auxiliary probability spaces for different $F$.

**Proof.**

⟨1⟩1. The measures have uniformly bounded masses away from zero and infinity by Lemma 3. Nonroot coordinates of the field are dominated by $W$ times the original law (for any fixed finite set once the torus contains it without repetitions). Solution coordinates have squared integral at most $W$ by (3). The root equation $\theta_o=e+\sum_{y\sim o}a_{oy}\psi_y$ gives tightness of the remaining field coordinate. Tightness on the countable product follows by choosing individual compact sets with summable tail probabilities. Equivalently compactify each real variable by both endpoints, take a diagonal subsequence of integrals on a countable dense set of continuous tests on the compact product, and use the representing measure and the tail bounds to remove all added endpoints. The same argument applies to real and imaginary parts. Local equations and the root normalisation pass as closed conditions on each finite set. The exterior field marginal is dominated by $W\mathbb P_{\ne o}$ by the cylinder inequalities and a monotone class argument. Countability of polynomials over the algebraic numbers and the polynomial null-set property of Lemma 3 imply the assertion on algebraic independence.

⟨1⟩2. To obtain (4), leave the exterior of $F$ in its **original** product law, before tuning. In the finite torus let $G_N^{(F)}=(K^{(F)}-e)^{-1}$ be its inverse, almost surely defined by the monomial argument. At a fixed pair of exterior sites the entries are tight uniformly in $N$. Indeed, keep just that pair, or one site on the diagonal, and eliminate its complement. At the fixed energy this complement is invertible almost surely. Condition on the centred differences of the remaining $k=1$ or $2$ Gaussian energies and the other sites. Their common mean has density at most $\sqrt k W$. The compression of the inverse is $(tI-Z)^{-1}$ for Hermitian $Z$ independent of the mean. The probability its norm exceeds $A>0$ is at most $2k^{3/2}W/A$ by the union of intervals. Thus along a further subsequence the joint law of exterior coordinates and all these inverse entries converges as in step 1. Hermiticity passes to the limit.

⟨2⟩1. Independence of the interior nonroot field from this data before weighting passes by the product law, first on bounded product tests. In the finite torus perform Schur elimination of the exterior and then tune the root in (4) with $G_N^{(F)}$. This is exactly (2) by block substitution, including the exterior formula for the solution. Only finitely many entries of $G_N^{(F)}$ enter each evaluated coordinate. In the limit the determinant of the interior nonroot block still contains its full diagonal monomial of coefficient one for every fixed exterior, so there is no discontinuity with positive probability. Bounded continuous cylinder tests of the weighted variables pass by convergence in law, since the tuning weight is bounded and continuous wherever the determinant is nonzero. More explicitly first cut off determinants of modulus less than $\epsilon$ and then let $\epsilon$ decrease, bounding the lost mass by $W$ times the corresponding probability. This proves the claimed representation. The numerator and denominator degrees follow from the adjugate formula and linear extension to the exterior. No convergence of any unweighted plane inverse was used.

⟨1⟩3. Any fixed site is joined to $o$ by a shortest path inside a sufficiently large $F$ avoiding its boundary. Use the nonvanishing argument of Lemma 3, step 2 in (4). The nonroot diagonals have density and the tuning weight is strictly positive wherever the inverse exists. Intersect over sites. The identical argument gives nonvanishing in every subsequential limit of the measures based at any fixed $y$.

⟨2⟩1. Along the chosen subsequence, for fixed $y$, the variables $|\psi_y|^2$ are uniformly integrable under $\mu_N^o$. By (3) the integral over $|\psi_y|>T$ is the mass under $\mu_N^y$ where the solution coordinate at $o$ has modulus $<1/T$. The laws $\mu_N^y$ are obtained by a fixed magnetic translation of the laws at $o$ (the normalisation at the new root uses a fixed phase). Thus they converge, with no atom at zero in the specified coordinate by step 3. The closed-set bound as $T\to\infty$ gives the asserted uniform integrability, including the finite initial segment by integrability. This passes (3) to the limit for bounded continuous cylinder tests by truncating the weight and excluding a vanishing neighbourhood of $\psi_y=0$, then for all Borel tests by uniqueness of measures. In particular the field marginals for the different roots are equivalent, with the marginal for $y$ obtained by weighting by $|\psi_y|^2$ before forgetting the solution. Products $\psi_x\bar\psi_y$ are uniformly integrable too, by the same argument for squares and Cauchy–Schwarz on tail events.

⟨1⟩4. We verify (G) for one prescribed pattern. By step 3.1 it suffices to do this after rerooting at the common exterior neighbour $y$ and normalising $\psi_y=1$. The ratios are invariant under this normalisation, and under magnetic translations the phases in the hopping and in the two coordinates cancel. Use (4) for a diamond centred at $y$ of radius at least five. Each of $z,z'$ differs from $y$ by a diagonal unit-square displacement, and they are opposite such displacements. The expression in (G) is rational in the nonroot diagonals. We prove that it is not identically zero for **each** fixed exterior data set.

⟨2⟩1. Put the interior nonroot energies equal to $M d_v$ with $d_v>0$ fixed and $M\to+\infty$. The inverse on those sites is the inverse of $M\operatorname{diag}(d_v)+C$ with $C$ fixed finite Hermitian. Expand to second order by the geometric series, valid for $M>2\|C\|/\min d_v$, with remainder in norm at most $2\|C\|^2 M^{-3}(\min d_v)^{-3}$. The first-order contribution to $\psi_z$ is zero. At second order the two two-step paths from $y$ to $z$ give
$$
 r=M^{-2}d_z^{-1}
       \big(d_x^{-1}+e^{\pm i\phi}d_v^{-1}\big)+O(M^{-3}),
$$
where $v$ is the other intermediate vertex of the elementary square. Indeed the path through $x$ acquires coefficient $a_{xz}a_{zx}a_{xy}/a_{xy}=1$ and the other path differs by the plaquette phase. All path vertices are interior. The primed pattern has the corresponding expression with $z',x',v'$. The error estimate for each ratio follows from the displayed operator remainder times $\|b\|=2$.

⟨2⟩2. Choose all $d_v=1$ except $d_{z'}=2$. In the coefficient of $M^{-2}$ in (G) the two imaginary contributions have moduli $|\sin\phi|$ and $|\sin\phi|/2$, so cannot cancel. The rational function is nonzero. Clearing denominators and applying the polynomial null-set property shows (G) almost surely for this pattern. Countably many patterns suffice. QED by steps 1–4.

## 3. Conditioning and the infinite plane

Use **me-spectral**, [REVIEW58 §6, A1](../../REVIEW58.md) for the strong plane limit, magnetic covariance, the site spectral measure bound and trace per site. The following comparison develops the Gaussian contour idea in [REPORT60 §4](../../REPORT60.md), including arbitrary boundary blocks and tests depending on the real field. No assertion from that report is assumed.

### Lemma 5. Uniform locality of the mean density, tested against the field

For fixed $x,y$ and any finite real list $(\xi_z)$ consider the signed (possibly complex) measure
$$
     \mathbb E\big[\exp(i\sum_z\xi_z\theta_z)\,P_{dE}(x,y)\big].
$$
Its plane density is continuous on the whole real line. Use the same test on the Manhattan diamond $F_m=\{|v|_1\le m\}$ with open boundary and any fixed Hermitian correction supported on its boundary on both sides. The resulting density differs from the plane density uniformly in $E$ by at most
$$
       C_{k,\xi}(m+1)^{-b/64},\qquad
 b=\min(1,\lambda^2/4096),\qquad
 C_{k,\xi}=10^5 b^{-2}(1+k)^2 e^{b\sum_z|\xi_z|},
 \tag{5}
$$
where $k$ contains $x,y$ and the support of $\xi$ in $F_k$ and $m\ge8(k+1)$. Likewise a torus embedding $F_m$ without wrap edges there has this error compared with the plane. The boundary correction may have arbitrarily large norm.

**Proof.**

⟨1⟩1. Compare either system with the plain open diamond using resolvents at $E+i\eta$, $\eta>0$. Move the integration contour of each $\theta_v$ in $F_m$ down by $ib/(1+|v|_1)$. All intermediate denominators have imaginary part at most $-\eta$, and their adjoints have the opposite bound. They are closed on their common diagonal domain. Thus their inverses exist with norm at most $1/\eta$ by the lower norm bounds and the closed and dense range argument. Holomorphy follows by the bounded perturbation inverse formula. The finitely many rectangular contour changes are valid by Gaussian decay at fixed $\eta$ on the remote sides, Fubini, and the bound on the test. The change in modulus of the joint integrand outside the resolvent contributes a factor at most
$$
 e^{b\sum_z|\xi_z|}
 \exp\left[\frac{b^2}{2\lambda^2}
       \left(1+\sum_{j=1}^m\frac{4j}{(1+j)^2}\right)\right]
 \le 2 e^{b\sum_z|\xi_z|}(m+1)^{2b^2/\lambda^2}.
$$
Use $j/(1+j)^2\le\log(1+1/j)$. The contour for the adjoint resolvent moves upwards instead.

⟨1⟩2. Write $D_v=\eta+b/(1+|v|_1)$ in $F_m$ and $\eta$ outside it. Let $f_v=(1+\min(|v|_1,m))^{b/32}$, constant at its maximum outside the diamond also on the torus. Denote the shifted inverse by $\mathcal G$. Then
$$
          \|D^{1/2}f^{\pm1}\mathcal G f^{\mp1}D^{1/2}\|\le2 .
$$
Indeed the shifted denominator between $D^{-1/2}$ factors has imaginary part $-1$ and inverse norm at most one by the same domain argument. Phase-free multiplication by $f^{\pm1}$ commutes with the diagonal and the entire boundary correction. On a bond between radii $j$ and $j+1$, $j<m$, the relative change is at most $2(b/32)/(1+j)$ by the exponential bound. Both endpoint weights $D$ are at least $b/(2+j)$. Thus the perturbation after normalisation has entries bounded by $4/32$, and row and column sums at most $1/2$. Apply the geometric series. The same proof gives the estimate for the adjoint.

⟨1⟩3. For either shifted inverse, a row or column from $F_k$ restricted to $m/3\le |v|_1\le m$ has Euclidean norm at most
$$
    \frac{2\sqrt{(1+k)(1+m)}}b
            \left(\frac{3(1+k)}{1+m}\right)^{b/32}.
$$
Use step 2 with the increasing weight on the remote side. Put a diagonal cutoff equal to one through radius $m/2$ and zero from $3m/4$, linear in between. As a map between the open diamond and the other system the difference of the two shifted denominators composed on opposite sides of this cutoff has norm at most $16/m$ by row and column sums. It has both ends in the specified outer region since $m/2-1\ge m/3$. The boundary correction is killed exactly. Sandwiched by the two inverses this gives their entry difference up to sign. Multiply the squared row bound by $16/m$ and the factor of step 1. Since $b/16-2b^2/\lambda^2\ge b/64$, the result is below $\frac12 C_{k,\xi}(m+1)^{-b/64}$ before taking the Poisson normalisation. Combining the two signs to get the operator imaginary part divided by $\pi$ and using the triangle inequality via the open diamond gives (5) for Poisson averages of the measures.

⟨1⟩4. Every finite-system density in the assertion is continuous. Decompose the site variables into their common Gaussian mean and independent deviations. The mean adds a scalar identity to the operator. Integrating it gives a finite spectral sum with translated Gaussian densities, multiplied by phases of modulus one. Continuity follows by dominated convergence at fixed volume, since the total absolute sum of projection entries is bounded by one and the Gaussian density is bounded. The proof applies to any fixed boundary correction.

⟨2⟩1. Finite density differences are bounded by the step 3 estimates at all energies on letting $\eta\downarrow0$, since the Poisson kernel is an approximate identity for these continuous bounded functions. Larger open diamonds and the plain diamond of radius $m$ satisfy exactly the same comparison. The finite densities thus converge uniformly as $m\to\infty$ to a continuous function. Against compactly supported continuous energy tests this limit is the plane density by strong resolvent convergence on finite vectors and bounded convergence. The latter follows as in A1 since the real diagonal has the finite vectors as a core and the hopping is bounded. The same finite comparisons and uniform limit give (5). QED by steps 1–4.

### Lemma 6. The limiting spectral measure on disorder fields

For any limit $\mu$ of Lemma 4, define finite complex measures on fields by
$$
           \Gamma^{xy}(H)=\int H(\theta)\psi_x\bar\psi_y\,d\mu ,
           \qquad \sigma=\Gamma^{oo}.
$$
The matrix $\Gamma$ is positive, covariant under magnetic conjugation and independent of the selected subsequence. In entrywise weak convergence on fields one has
$$
     \Gamma^{xy}=\lim_{r\downarrow0}
      \frac{P_{[e-r,e+r]}(x,y;\theta)}{2r}\,d\mathbb P(\theta).
 \tag{6}
$$
In (4) the conditional, unnormalised integral of a Fourier field test on $F_k$, $k\le m/8-1$, against the density for the field pinned at the root differs from $\sigma$ on that test by at most the right hand side of (5), uniformly over all exterior data for $F=F_m$.

**Proof.**

⟨1⟩1. In a finite torus at a deterministic energy the integrals of the products $\psi_x\bar\psi_y$ against the pinned law and a Fourier field test give the finite-system density in Lemma 5. First verify the equality almost everywhere in energy.

⟨2⟩1. Condition on nonroot variables. Almost surely the root is cyclic for the finite matrix for every root diagonal. Here is a justification. For an arbitrary real diagonal on a finite connected graph with Hermitian fixed off-diagonal entries, one can achieve cyclicity at a chosen vertex by ordering the vertices with that one first and appending one adjacent vertex at a time. Suppose the older matrix $M$ is cyclic and append a nonzero coupling column $b'$ with new diagonal $t$. An eigenvector with final component zero is an old eigenvector and cannot vanish on the root. For final component one and eigenvalue $z$ outside the old spectrum the old part is $(z-M)^{-1}b'$. Its root coordinate is a nonzero rational function, since otherwise expansion at infinity would make $b'$ orthogonal to the span of all powers of $M$ on the root. Its finitely many zeros force at most one $t$ each. At a pole $z$ in the old spectrum, solvability requires $b'$ orthogonal to its eigenspace. Then the old part is fixed modulo this eigenspace, so the final equation again fixes at most one $t$. Avoiding the finite list yields no eigenvector with zero root. This implies simplicity and cyclicity by the Vandermonde determinant on the simple eigenvalues. Thus the finite Krylov determinant is a nonzero polynomial in the diagonals. It is nonzero almost surely, and the Krylov span is invariant under a change of the root diagonal by induction on powers. This gives the conditional assertion.

⟨2⟩2. On the complement of the deleted spectrum $\zeta(E)=E+b^*(K^{(o)}-E)^{-1}b$ has derivative $1+\|(K^{(o)}-E)^{-1}b\|^2=\|\psi(E)\|^2$. The eigenvalue equation at a given root variable is precisely $\theta_o=\zeta(E)$. No deleted eigenvalue can be an eigenvalue of the full cyclic matrix. Indeed a deleted eigenspace vector orthogonal to $b$ would be a full eigenvector vanishing at the root, while a nonorthogonal one obstructs solving the deleted equation at that energy with nonzero root. On each component use the increasing change of variables from $E$ to $\theta_o$. The projection entry is $\psi_x(E)\bar\psi_y(E)/\|\psi(E)\|^2$. Its denominator cancels the Jacobian. Summation over the finitely many components proves the density formula almost everywhere. The absolute exchanges follow from finite-dimensional spectral Cauchy–Schwarz and the bounded field test, or first with compact energy tests and then by polarisation.

⟨1⟩2. The pinned formula is continuous in the prescribed energy. At a deterministic limit energy the deleted determinant is nonzero almost surely. Under the original exterior law the tuned configuration and normalised-at-root coordinates therefore converge along every sequence of nearby energies. The integrands for the pinned law include the bounded continuous tuning weight. For uniform integrability of the weighted squares, apply (3) at each energy. The tail above $T$ in $|\psi_x|$ is bounded, after rerooting at $x$, by $W$ times the exterior probability there that the root coordinate has modulus less than $1/T$. At the limit energy this latter coordinate is almost surely nonzero by Lemma 3 and converges almost surely along the sequence by the same determinant argument. This proves uniform integrability as in Lemma 4, step 3.1. Thus the integral is continuous by truncation, and its equality to the continuous density of Lemma 5 holds everywhere. For an arbitrary Hermitian boundary correction on a diamond, the root diagonal version requires no cyclicity. Conditional root integration of the imaginary part of the one-site Schur resolvent against $\rho_\lambda(t)e^{i\xi_o t}$ gives its Poisson extension evaluated at the Schur centre. This is bounded by $W$, converges at every real energy outside the deleted spectrum to $\rho_\lambda(\zeta)e^{i\xi_o\zeta}$, and after averaging is continuous in energy by the determinant argument. This proves the density formula on the root even when other eigenvectors are invisible there.

⟨1⟩3. Apply (5) to the tori and pass to $\mu$ using uniform integrability from Lemma 4. Every finite-coordinate characteristic function of $\Gamma^{xy}$ is the plane density of Lemma 5 at $e$. This identifies all the measures by Fourier uniqueness, first in finite projections and then by the cylinder algebra. Positivity is immediate from the representation and covariance follows from the torus formula or from (6). The diamond assertion follows from step 2 and (5) with the exterior matrix held fixed.

⟨1⟩4. It remains to justify the weak limit in (6). The characteristic functions of its right hand measures converge by averaging the continuous densities of Lemma 5 over the shrinking interval. Total variations are bounded by the average of the two diagonal masses by projection positivity. For the $xx$ diagonal, all coordinates except $\theta_x$ are dominated in measure by $W$ times their original law by conditional site averaging. For the remaining coordinate put $P=P_{[e-r,e+r]}$ and use
$$
       |\theta_x-e|^2 P(x,x)\le 2r^2 P(x,x)+8\sum_{y\sim x}P(y,y).
$$
This follows by applying $P$ to $(\theta_x-e)\delta_x=(K-e)\delta_x+A_\phi\delta_x$ and squaring. Its integrated value after division by $2r$ is at most $(2r^2+32)W$ by stationarity. Thus the same compactness argument as Lemma 4 gives subsequential weak limits on the field. Each is uniquely specified by the characteristic functions already computed. This proves (6). QED by steps 1–4.

## 4. A singular field marginal fixes the intensities

For the remainder of this section two energies $e,e'$ may be different or equal. Use possibly different subsequential pinned laws $\mu_e,\mu_{e'}$. A singular part always means singularity **on the field space** relative to the original product law. It does not refer to an atom of a site spectral measure.

### Lemma 7. Transversality after deleting two sites

Fix $y\ne o$. Restrict $\mu_e$ and $\mu_{e'}$ respectively to $|\psi_y|^2$ in two Borel sets of $[0,\infty)$ at distance at least $\epsilon>0$. Push the restrictions to the field. The two resulting finite measures have no common nonzero singular submeasure relative to $\mathbb P$.

**Proof.**

⟨1⟩1. Write $w$ for the field outside $o,y$, $t=\theta_y$, $v=\theta_o$. The same exterior tightness and subsequence argument as in Lemma 4, now deleting $\{o,y\}$ instead of a diamond, gives real $A,B'$ and complex $c$ with a joint law with $w$ and independent of $t$ before weighting. Indeed the pair Schur entries are finite linear combinations of finitely many exterior inverse entries and the fixed hopping. Their unweighted laws are tight as in Lemma 4. The law of $w$ is its original iid product. At the root pin one has
$$
      v=f(t)=A+|c|^2/(t-B'),\qquad
      |\psi_y|^2=|c|^2/(t-B')^2=-f'(t).
 \tag{7}
$$
This follows by the same two-site elimination as in Lemma 3. The possible discontinuity $t=B'$ has zero probability by the independent Gaussian. The joint image law, including $|\psi_y|^2$, is weighted by $\rho_\lambda(t)\rho_\lambda(f(t))\,dt$ after conditioning on $w,A,B',c$. Bounded continuous tests suffice to identify it, and hence the formula holds for all Borel restrictions of this law. The primed energy admits a second such representation, with a graph denoted by $g$.

⟨1⟩2. Disintegrate both auxiliary laws over the same base probability $\mathbb P_w$ of the exterior and take their conditional product. This uses regular conditional probabilities on countable products of Euclidean spaces. For the two projected restrictions $\nu_1,\nu_2$, convolve only in $v$ with the density $\mathbf1_{[-h,h]}/(2h)$, $h>0$, obtaining densities $p_1^h,p_2^h$ relative to $\mathbb P_w\,dt\,dv$. Then
$$
       \int p_1^h p_2^h\,d\mathbb P_w\,dt\,dv
       \ \le\ \frac{W^4}{2h}\,
        \mathbb E\int_{\{|f-g|\le2h,\ |f'-g'|\ge\epsilon\}}dt
       \ \le\ \frac{12W^4}{\epsilon}.
 \tag{8}
$$

⟨2⟩1. Indeed the product of the two mollifiers integrates to at most $(2h)^{-1}$ and vanishes for separation larger than $2h$. The two derivative restrictions give the displayed separation by (7). The four Gaussian factors are bounded by $W^4$. Fubini uses nonnegative integrands.

⟨2⟩2. For each fixed pair of graphs, the difference is a constant plus at most two simple real pole terms. Its derivative has at most two zeros off the poles unless identically zero, by clearing the squared denominators. In the zero case the derivative restriction is empty. Otherwise the line splits at the at most two poles and two derivative zeros into at most five open monotone pieces, with the splitting points negligible. On each, the integral of $|f'-g'|$ over $|f-g|\le2h$ is at most $4h$ by monotonicity and change of variables. This bounds the length in step 2 by $20h/\epsilon$ and proves (8) with slack.

⟨1⟩3. If $0\le\nu\le\nu_1,\nu_2$, its convolved density $p^h$ satisfies $(p^h)^2\le p_1^h p_2^h$. Thus (8) bounds its $L^2(\mathbb P_w\,dt\,dv)$ norm uniformly. A weakly convergent subsequence in this Hilbert space as $h\downarrow0$ identifies $\nu$ with the corresponding density. In detail, against a bounded cylinder test continuous with compact support in $(t,v)$ and bounded in $w$, convolution tends to the test pointwise and boundedly. Such product tests determine the finite measure on each bounded $(t,v)$ rectangle by continuous approximation and the cylinder algebra. The weak $L^2$ limit is nonnegative by testing nonnegative functions, so exhaustion identifies a density on the entire space. Since $\rho_\lambda(t)\rho_\lambda(v)>0$ everywhere, this gives $\nu\ll\mathbb P$. QED by steps 1–3.

### Theorem 8. Rank one and separation on the singular part

On the singular part of $\sigma_e$, the conditional solution $\psi$ of the pinned law given the entire field is almost surely unique, even among solutions from other subsequential limits at the same energy. The matrix of Radon–Nikodym derivatives of $\Gamma_e$ relative to $\sigma_e$ there is $\psi\psi^*$ and has rank one on every finite block. For distinct fixed $e,e'$ the singular part of $\sigma_e$ is mutually singular with $\sigma_{e'}$. These statements hold for every flux $2\pi/3$ model in the setting of this file without a hypothesis on samplewise Green-function convergence.

**Proof.**

⟨1⟩1. For the same energy disintegrate any two pinned laws over their common marginal $\sigma_e$ from Lemma 6. At a different energy use the measure with density the minimum of the two singular densities relative to their sum, if nonzero. On the common singular part take the conditional independent product of the two solution laws at the field. For each $y\ne o$, the squared intensities must agree almost surely. Otherwise a pair of rational intervals at positive distance would have positive joint mass there, and the field projection of that restriction would be a nonzero common singular submeasure forbidden by Lemma 7. Countably many sites suffice. The roots are both one.

⟨1⟩2. Under each of the restricted laws the generic conditions of Lemma 4 still hold by absolute continuity. Lemma 1 now forbids distinct energies. For the same energy, Lemma 2 forces the two solutions to agree, since both have root one. A probability whose independent pair agrees almost surely is a point mass. Indeed every event of a countable separating generator has probability zero or one by independence, and the intersection of its countably many full-measure choices contains at most one point. This proves conditional uniqueness, including across subsequences. The conditional expectation of $\psi_x\bar\psi_y$ is therefore that product itself. All diagonal measures are equivalent by Lemma 4. A singular measure is automatically disjoint from the other absolutely continuous part. QED by steps 1–2.


## 5. Ergodicity from an infinite normalised column

Let $\tau_z\theta$ denote the field with coordinates $\theta_{z+x}$ at $x$. A field event is invariant if its indicator is preserved by these countably many shifts, up to $\sigma$-null sets. Here $\sigma=\sigma_e$ is the finite measure of Lemma 6, with $n_e=\sigma(1)>0$. The shifts preserve its null sets by (3), although they need not preserve its values. Set $B_R=[-R,R]^2\cap\mathbb Z^2$ and $M_R=\sum_{x\in B_R}|\psi_x|^2$. The following suffices for the next argument.
$$
         M_R\longrightarrow\infty\quad\text{for }\mu\text{-almost every pair}
         \quad\text{in at least one limit of Lemma 4}.
 \tag{I}
$$
A criterion entirely in the original iid model is
$$
     b=A_\phi(\cdot,o)|_{\{o\}^c}
          \notin\operatorname{Ran}(K^{(o)}-e)
          \quad\mathbb P_{\ne o}\text{-almost surely}.
 \tag{N}
$$
Here the range uses the self-adjoint operator domain, with no closure.

### Theorem 9. A zero-one law at a prescribed energy

Condition (N) implies (I). Under (I) every invariant field event has $\sigma$-mass zero or $n_e$. In particular $\sigma$ is either singular or absolutely continuous relative to $\mathbb P$.

**Proof.**

⟨1⟩1. A solution in $\ell^2$ obeys $\operatorname{diag}(\theta)\psi=e\psi+A_\phi\psi\in\ell^2$, hence lies in the diagonal domain. Its restriction off $o$ would solve $(K^{(o)}-e)\psi_{\ne o}=b$. The field off $o$ under $\mu$ is dominated by $W\mathbb P_{\ne o}$ by Lemma 4. The range assertion is measurable. Indeed it is equivalent to finiteness of the increasing limit of $\|(K^{(o)}-e-i/j)^{-1}b\|^2$ as $j\to\infty$, by the spectral theorem applied to $b$ (an atom at $e$ makes the limit infinite). These resolvents are measurable by finite restrictions. This proves the first implication.

⟨1⟩2. For every nonnegative field function $H$ one has
$$
   \int \frac{\sum_{x\in B_R}|\psi_x|^2 H(\tau_x\theta)}{M_R}\,d\mu
       \le 4\int H\,d\sigma.
 \tag{9}
$$

⟨2⟩1. Apply (3) and translation back from $x$ to $o$ term by term. The new solution has squared moduli $|\psi_{x+y}|^2/|\psi_x|^2$ at $y$. The reciprocal of the original $M_R$ in these coordinates equals the new squared modulus at $-x$ divided by the sum of the new squared moduli on $B_R-x$. Thus the left side equals
$$
  \int H(\theta)\sum_{z\in B_R}
           \frac{|\psi_z|^2}{\sum_{y\in z+B_R}|\psi_y|^2}\,d\mu .
$$
Partition $B_R$ into four disjoint quadrants by taking the negative and nonnegative half of each coordinate. Every quadrant has $\ell^\infty$ diameter at most $R$. For each of its points the denominator includes the entire quadrant, so their contributions sum to at most one. Nonvanishing was proved in Lemma 4. QED for (9).

⟨1⟩3. Fix an invariant indicator $I$ and a diamond $F=F_m$ in Lemma 4. Choose cylinder functions $0\le g_j\le1$ with finite supports $S_j$ and $\int |I-g_j|\,d\sigma\le2^{-j}$. These exist by approximation by the cylinder algebra for a finite measure. Omit the finitely many $x\in D_j=F-S_j$ from the numerator of the left side of (9) with $H=g_j$. For fixed $j$, the omitted weight divided by $M_R$ tends to zero almost surely by (I) and is bounded by one. Choose a deterministic integer $R_j\ge j$ large enough that its integral is at most $2^{-j}$. Define
$$
       Q_j=\frac{\sum_{x\in B_{R_j}\setminus D_j}
                  |\psi_x|^2 g_j(\tau_x\theta)}{M_{R_j}}.
$$
By invariance on a common full-measure set and (9),
$\int |I-Q_j|\,d\mu\le5\cdot2^{-j}$. Hence $Q_j\to I$ almost surely by summability.

⟨1⟩4. Use the representation (4) of this same $\mu$. Fix exterior data outside a null set. All $g_j$ occurring in the numerator depend only on the fixed exterior. Every $\psi_x$ in all of these ratios has, as a function of $t=(\theta_v)_{v\in F\setminus\{o\}}$, the same denominator and numerator degrees at most $|F|$. The tuning weight and the nonroot product density are strictly positive almost everywhere. Consequently $Q_j(t)$ is a ratio $p_j(t)/q_j(t)$ of real polynomials of degree at most $2|F|$, with $0\le p_j\le q_j$ everywhere and $q_j>0$ almost everywhere. The inequalities follow by summing squared moduli after clearing the denominator, including the root entry in $q_j$. It converges to the indicator $I$ on the tuned field for Lebesgue-almost every $t$ by step 3 and Fubini.

⟨2⟩1. Divide both polynomials by $\sup_{[-1,1]^{|F|-1}}q_j>0$. The sup norm on this cube is a norm on polynomials of bounded degree by the polynomial null-set property. Its unit ball is compact in the finite-dimensional coefficient space. Choose a subsequence converging in coefficients to $p,q$ with $\sup q=1$ on the cube. Then $q>0$ off a null set and the ratio converges there to $p/q$. Since its almost everywhere limit is an indicator, the polynomial $p(p-q)$ vanishes identically. The polynomial ring has no zero divisors, so $p=0$ or $p=q$. Thus $I$ is constant almost everywhere in the interior at this exterior data.

⟨2⟩2. No measurable choice of subsequence is necessary. A measurable version of that constant $J_m$ is the weighted conditional interior integral of $I$ divided by the conditional interior mass, which is positive by Lemma 3. It takes values in $[0,1]$. It may depend on the full auxiliary matrix. An iid tail law cannot be applied to those extra variables.

⟨1⟩5. Instead use the last assertion of Lemma 6. Let $d\pi_m$ be the original law of the extended exterior before weighting and let $h(\theta)=\exp(i\sum\xi_z\theta_z)$ involve fixed finitely many sites. Multiply the conditional integral estimate there by $J_m$ and integrate. It gives
$$
 \left|\int Ih\,d\sigma-\sigma(h)\int J_m\,d\pi_m\right|
       \le C_{k,\xi}(m+1)^{-b/64}.
$$
With $h=1$ it follows that $\int J_m\,d\pi_m\to\sigma(I)/n_e$. Taking the limit for general $h$ gives the measure identity $I\sigma=\sigma(I)\sigma/n_e$ by finite-coordinate Fourier uniqueness. An indicator equal to a constant almost everywhere has that constant zero or one.

⟨1⟩6. Choose a $\mathbb P$-null set carrying the singular part of $\sigma$. Its union over all shifts is still $\mathbb P$-null by stationarity and is invariant. Thus it carries either no mass or all mass under $\sigma$ by step 5. This proves the dichotomy. QED by steps 1–6.

### Corollary 10. Extremality in the singular branch

Assume (I) and $\sigma_e\perp\mathbb P$. If $H$ is a covariant matrix of finite complex field measures with $0\le H\le\Gamma_e$ on every finite block, then $H=c\Gamma_e$ for one constant $0\le c\le1$.

**Proof.**

⟨1⟩1. Positivity on Borel sets gives absolute continuity of every entry with respect to $\sigma_e$ by the diagonal bounds and Cauchy–Schwarz. On a common full-measure set the derivative matrices have the same ordering, by testing countably many finite vectors with rational real and imaginary parts. The dominant matrix there is $\psi\psi^*$ by Theorem 8.

⟨1⟩2. At each field where this holds, every vector in the null space of the dominant matrix on a finite block belongs to the null space of the smaller one by positivity. On blocks including $o$ the latter must be $c(\theta)\psi\psi^*$, with the same factor $c(\theta)=dH^{oo}/d\sigma_e\in[0,1]$ for all blocks since $\psi_o=1$.

⟨1⟩3. The derivative $dH^{xx}/d\Gamma_e^{xx}$ is both $c(\theta)$ and $c(\tau_x\theta)$ by covariance. Since $\Gamma_e^{xx}$ is equivalent to $\sigma_e$ by Lemma 4, every rational superlevel set of $c$ is invariant up to null sets. Theorem 9 makes each trivial. Hence $c$ is constant. QED by steps 1–3.


## 6. The channel at a moving time

We now combine the matrix-measure idea of [D2 §9](D2.md) with the smooth spatial multipliers of [LEAD §1](LEAD.md). Let $\tau$ denote the trace per site and $\|V\|_2^2=\tau(V^*V)$. For a deterministic finite-range covariant kernel $c$ write
$$
     t_e(c)=\sum_y c(o,y)\Gamma_e^{yo}(1).
$$
For a local matrix $A$, put $a=\mathcal L(A)=\sum_xT_xAT_x^*$ and $m_A=\sum_{i,j}|A_{ij}|$. Define
$$
 f_e(A)=t_e(a)/n_e
       =\lim_{r\downarrow0}
         \frac{\mathbb E\operatorname{Tr}(A P_{[e-r,e+r]})}
              {\mathbb E P_{[e-r,e+r]}(o,o)} .
 \tag{10}
$$
This equality follows from (6) and [LEAD Lemma 1](LEAD.md). Thus $f_e$ is positive with $f_e(P_o)=1$ and $|f_e(A)|\le m_A$, by tracial positivity and the norm bound on the lift. The symbol $\alpha_q(V)=e^{iq\cdot X}Ve^{-iq\cdot X}$ is the displacement twist. It preserves covariance and trace.

### Lemma 11. Compression with two independently vanishing twists

Take distinct real $e_1,\dots,e_p$. For each centre assume (I) and $\sigma_{e_i}\perp\mathbb P$. Write
$Q_i(q)=\alpha_q(P_{[e_i-r,e_i+r]})$.
For any deterministic finite-range covariant $c$ define
$$
   c_{ij}=
   \begin{cases}
       c-t_{e_i}(c)1/n_{e_i}, & i=j,\\
       c, & i\ne j .
   \end{cases}
$$
Then, as $r\downarrow0$, $q,q'\to0$ jointly without a rate restriction,
$$
            \|Q_i(q)c_{ij}Q_j(q')\|_2^2=o(r).
 \tag{11}
$$

**Proof.**

⟨1⟩1. Write $d=c_{ij}$ and $D=\max(1,\|d\|)$. For any sequence in these limits, the covariant block measure
$$
 \frac{d\mathbb P}{2r}
 \begin{pmatrix}
    Q_i(q) & Q_i(q)d Q_j(q')/D\\
    Q_j(q')d^* Q_i(q)/D & Q_j(q')
 \end{pmatrix}
$$
is positive on every finite block. Indeed the cross term in a vector test has magnitude at most twice the product of the two projected norms. Diagonal block limits are $\Gamma_{e_i},\Gamma_{e_j}$ by (6), since each fixed entry is multiplied by a phase tending to one. Each off-diagonal entry's total variation on a Borel set is bounded by the half-sum of the corresponding diagonal measures, by the two-by-two inequality summed over partitions. These are tight by Lemma 6. Pass to a simultaneous entrywise weak subsequence by the compactness argument there. The limit is positive by testing finite vectors against nonnegative continuous functions, then by regularity on Borel sets. Magnetic covariance passes by the coordinate shift homeomorphisms and fixed phases. Denote the upper right block by $B$.

⟨1⟩2. If $i\ne j$, its entries are absolutely continuous with respect to both corresponding diagonals by the same two-by-two inequality on the limit. The diagonals are equivalent to $\sigma_{e_i}$ and $\sigma_{e_j}$ respectively, and these are mutually singular by Theorem 8. Hence $B=0$.

⟨1⟩3. For $i=j$, write $\Gamma=\Gamma_{e_i}$. Testing the positive limit on $(v,v),(v,-v),(v,iv),(v,-iv)$ gives $-\Gamma\le\Re B,\Im B\le\Gamma$, where the real and imaginary parts are Hermitian matrix parts. Corollary 10 applied to the two half-sums with $\Gamma$ gives $B=z\Gamma$ for a constant complex $z$.

⟨1⟩4. Tracial cyclicity and projection idempotence give
$$
     \frac{\|Q_i(q)dQ_j(q')\|_2^2}{2rD}
           =\frac{\tau(d^* Q_i(q)d Q_j(q'))}{2rD}
           \longrightarrow \sum_y d^*(o,y)B^{yo}(1).
$$
Only finitely many entries are used. The result is zero by step 2 or by $t_{e_i}(d^*)=\overline{t_{e_i}(d)}=0$ in step 3. Conjugation of the trace functional follows by tracial cyclicity at positive width and (6). Every sequence has a subsequence giving zero, proving the asserted joint limit. QED by steps 1–4.

### Theorem 12. Scalar escape determines all coherent probes under a field-law test

Fix any $\delta_R>0$ decreasing to zero and distinct $e_i$. Use the following three inputs.

1. For each centre, (I) and $\sigma_{e_i}\perp\mathbb P$. One may use (N) for (I).
2. The concentration assumption (C) of [LEAD §4](LEAD.md) with $\delta=\delta_R$. More explicitly, set $I_i=[e_i-M\delta,e_i+M\delta]$, $J=\mathbb R\setminus\bigcup_i I_i$ and $D_r(J)$ equal to the expected site mass in $J$ less the atomic plateau mass there inside $B_r$. For every $\rho>0$ assume
$$
       \lim_{M\to\infty}\limsup_{R\to\infty}
                D_{\lfloor\rho R\rfloor}(J)/\delta=0 .
 \tag{12}
$$
3. Use a single observation time $u_R$ for each $R$, an ordinary mean over a clock interval with any positive length and starting time depending on $R$, or the plateau. For $r$ in a neighbourhood of one let $S_{i,R}(r,M)$ be the observation of
$\mathbb E\sum_{|x|_\infty>rR}|(U_uP_{I_i})(x,o)|^2$,
using $D_{\lfloor rR\rfloor}(I_i)$ at the plateau. Assume for each $i$ there is $s_i(r)$ continuous at one such that
$$
       \lim_{M\to\infty}\limsup_{R\to\infty}
          \left| S_{i,R}(r,M)/\delta-s_i(r)\right|=0 .
 \tag{13}
$$

For that same observation, denoted by $\mathcal A_R$, the local channel from [the plan](../PLAN.md) satisfies
$$
   \lim_{R\to\infty}\delta^{-1}\mathcal A_R K_{R,u}(B,A)
                 =\sum_{i=1}^p s_i(1)f_{e_i}(B)f_{e_i}(A).
 \tag{14}
$$
In particular there is no restriction tying $\delta_R$ to the spatial Fourier width $R^{-1}$ in this implication. Its rank is exactly the dimension of the span of the $f_{e_i}$ whose $s_i(1)>0$.

**Proof.**

⟨1⟩1. By (12), for fixed $\rho>0$ there is $M_0$ such that eventually
$D_{\lfloor\rho R\rfloor}(\mathbb R)\le(2+2WpM_0)\delta$.
Indeed the $p$ windows have total site mass at most $2WpM_0\delta$ by A1 and the complement costs at most $2\delta$. Since the continuous mass is included on the left, its expectation vanishes. By covariance and positivity this proves full mass almost surely at every site and hence pure point spectrum for the operator. This conclusion uses (12).

⟨1⟩2. Fix a smooth real spatial mask $0\le g\le1$ vanishing on $|x|_\infty\le c_0$ for $c_0>0$ and equal to one outside a compact set. Let $V^g(x,y)=g((x-y)/R)V(x,y)$ and $S_r(V)=\mathbb E\sum_{|x|_\infty>r}|V(x,o)|^2$. We use the finite bounds [LEAD Lemmas 1–2](LEAD.md) including their proofs. In the response with weight $g(x/R)^2$ replace the local probes by the tracial expression $\tau(bU_u^g a(U_u^g)^*)$, where $b=\mathcal L(B)$. The absolute error is at most
$$
  2\|\nabla g\|_{\infty,1}(l_A+l_B)m_A m_B
       S_{c_0R-l_A-l_B}(U_u)/R ,
$$
where $l_A,l_B$ are the respective support radii. By the strip bound $S_{3r}(h(K))\le18D_r(L)$ for $|h|\le1$ supported in $L$, step 1 with $\rho=c_0/4$ makes this $O(\delta/R)$ uniformly in $u$ for large $R$. In particular $\|U_u^g\|_2\le C\sqrt\delta$ with $C$ independent of $M,u,R$ for large $R$.

⟨2⟩1. Put $Z_i=(U_uP_{I_i})^g$. Dropping the complement in the response costs at most
$$
       m_A m_B z(2C\sqrt\delta+z),
          \qquad z=\sqrt{18D_{\lfloor c_0R/3\rfloor}(J)}.
$$
Indeed the omitted masked operator has Hilbert norm at most $z$ by the same strip bound, and telescope the two copies using tracial Cauchy–Schwarz. This estimate divided by $\delta$ tends to zero in the order $\lim_{M\to\infty}\limsup_R$ by (12). There is no growing factor of $\sqrt M$ in this step.

⟨1⟩3. Keep $M$ fixed. The remaining terms are $\tau(b Z_i a Z_j^*)$. By Fourier inversion with
$d\omega_g(k)=d\delta_0(k)-\widehat{(1-g)}(k)\,dk$
in the convention of LEAD, each is the double integral against $d\omega_g(k)d\bar\omega_g(k')$ of
$$
       \tau\big(b\,U_q Q_i(q)\,a\,Q_j(q')U_{q'}^*\big),
       \qquad q=k/R,\quad q'=k'/R.
$$
Here $U_q=\alpha_q(U_u)$, and the half-width for $Q$ is $M\delta$. The Fourier measure has finite variation by smooth compact support of $1-g$. Integrating matrix coefficients is justified by bounded operator norms, joint measurability and tracial Cauchy–Schwarz, first on simple quadratures and then by dominated integration on root columns. Each $U_q$ commutes with the corresponding $Q_i(q)$.

⟨2⟩1. For $i\ne j$, by cyclicity the absolute value of this integrand is at most
$m_B\sqrt{2WM\delta}\,\|Q_i(q)a Q_j(q')\|_2$.
Indeed insert the two projection factors a second time next to their commuting unitaries and apply tracial Cauchy–Schwarz to the two compressed factors. The estimate is $o(\delta)$ at every fixed $k,k'$ by (11), independently of $u$. Divided by $\delta$ it is bounded by $2WMm_A m_B$ using the projection trace. Thus integration preserves $o(\delta)$.

⟨2⟩2. For $i=j$ replace $a$ by $f_{e_i}(A)1$. The same estimate with the centred $a$ uses (11), with the dominating bound doubled. Next cycle the trace so the two projections abut $b$ and replace $b$ by $f_{e_i}(B)1$ using (11) in the reverse order of twists. The remaining integrated expression is $f_{e_i}(A)f_{e_i}(B)\|Z_i\|_2^2$. This proves the claimed replacement with errors $o(\delta)$ at fixed $M$, uniformly for every clock time. No identification of separate spectral projections at distinct twists has been used.

⟨1⟩4. The estimates pass to every indicated finite clock interval by integration. For the plateau take an ordinary mean over $[0,L]$ and let $L\to\infty$ at fixed $R,M$ first. Full mass and the local channel limit of **mt-channel**, [A15](../../REVIEW58.md), identify the masked response at this limit. Indeed $\sum_x g(x/R)^2B_x$ is bounded with norm at most $m_B$ by the matrix-unit decomposition of the lift. On the scalar side subtract from $N(I_i)$ the finite sum weighted by $1-g(x/R)^2$. The ordinary mean of each site probability is the atomic sum by the product spectral theorem and bounded convergence. Thus $\|Z_i\|_2^2$ averages to the corresponding masked atomic exterior since full mass holds. All error estimates were uniform in the averaging length. The same applies to sharp scalar cutoffs.

⟨1⟩5. For positive $A,B$ every summand of the original response is nonnegative, at the plateau as well. Choose $0<\epsilon<1/2$ with $1\pm\epsilon$ in the neighbourhood of (13). Convolving the indicators of exteriors of radii $1\pm\epsilon/2$ with a nonnegative smooth probability density supported within the open square of radius $\epsilon/4$ gives masks satisfying
$$
 \mathbf1_{\{|y|_\infty>1+\epsilon\}}\le g_-^2
  \le\mathbf1_{\{|y|_\infty>1\}}\le g_+^2
  \le\mathbf1_{\{|y|_\infty>1-\epsilon\}} .
$$
Apply steps 2–4 to both fixed masks. On the scalar side the outer indicators provide bounds by positivity too. First let $R\to\infty$ in lower and upper limits, then $M\to\infty$ as in (12)–(13). The resulting lower and upper bounds are the right side of (14) with $s_i(1+\epsilon)$ and $s_i(1-\epsilon)$ respectively. Continuity at one gives (14). Spectral decomposition of both finite Hermitian matrices into positive and negative parts and bilinearity give the conclusion for all probes.

⟨1⟩6. Each $s_i(1)$ is nonnegative by (13). The map $A\mapsto(\sqrt{s_i(1)}f_{e_i}(A))_{i=1}^p$ has dimension of range equal to the stated span dimension by finite-dimensional duality. Its image has a positive definite Euclidean inner product. The associated Gram form on probes has that same rank by restricting to preimages of a basis and factoring through the image. QED by steps 1–6.

### Scope

The unrefereed derivation gives the field measure, its singular-part phase rigidity, and the analytic implications (9)–(14). At each proposed Hall centre the outstanding local tests are infinite norm and singularity of the field law. A real diagonal resolvent limit in probability is a possible sufficient route to the second test, as pursued in D2. The two scalar hypotheses (12)–(13) concern escape including any continuous defect. Neither those hypotheses nor the existence, number, or fingerprint independence of the proposed centres is established here. Even (14) by itself imposes no common profile on the functions of scaled time.
