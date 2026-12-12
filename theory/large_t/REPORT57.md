# Report 57. Magnetic hopping, resonant paths and the averaged channel

**Summary • Rung 1 • 12 December 2026 • Draft for independent review**

The table records the verdict for the Gaussian square lattice. “Same” means the mathematical assertion and the cited proof steps use no reality assumption beyond the indicated convention. “Changed” means a modified argument or statement is needed. A failure identifies a specific assertion or method. PROVED below means proved in this draft, with review by another model still due. No status in the record has changed.

| Family | Verdict and change | Proof |
|---|---|---|
| s, l, p-single-time | Same leading constants. Changed endpoint phase and true pencil. Real graph sign chart fails on non-real loops. | §§1–2, 5, 6A |
| h-criterion, h-certificate, h-spatial, z-threshold | Changed numerator allocation and new enclosed loss tests. Same half-lines. | §3 |
| w, m-joint, l-sqrt | Same laws through $d\le\ell/100$. Adjoint shears, complex product, real-part companion selection. | §6A |
| p-gap-measure, p-pointwise, cu-gap, cu-pointwise | Same plane conclusion for every disorder. Real sign argument replaced by propagation and two-site area estimates. | §§4A, 7A |
| f-cut, p-window, p-rate | Same ensemble rates. Complex sample windows can cost twice the real-kernel bound. | §4B |
| d-structure, d-four-site, d-plateau | Same norm constants, phased bonds. Full permutation symmetry and exact antisymmetric annihilation fail. | §7 |
| a-abel-rate, js-enclosure | Same bounds. Transpose at reversed field, solve phases on the lower-bound strip. | §6B |
| ft-certificate, fc-curve | Real orbit compression fails in general. Complex residual proof and explicit near-zero transfer of the table. | §8A |
| fb | Magnetic conjugation fibres survive. Ordinary scalar momentum multiplier fails. | §8B |
| df | Density laws survive. Fourth moment changes. Sample reciprocity and the two-diagonal clock bound fail. New finite-query proof. | §8C |

1. **PROVED.** Site probabilities have full square symmetry and are even in field. Every plateau bond current vanishes. At fixed $a=Jt>0$ the four outgoing launch currents are $Jh\sqrt\pi\,\mathcal J_0(2a)+o(Jh)$. Other currents are bounded by $256\pi Jh^2 e^{8a}$.
2. **PROVED.** Per shortest path the leading plateau and time coefficient is $k_nV_n(\tau)$ at $h^n\ell^{n-1}$, $k_n=2^{n-1}\pi(2\pi)^{-n/2}/\sqrt{n+1}$, $n=|x|_1$. Multiply by four for square escape with $n=d=R+1$. The first nonconstant field function for nonaxial landings is $2^{n-2}\pi I_n(\phi)\sum W_{n,s}$ at $h^n\ell^{n-2}$. For escape it is $b_d2^{d-1}\pi I_{d+1}(\phi)\sum_{s=1}^d W_{d+1,s}$ at $h^{d+1}\ell^{d-1}$, $b_1=4,b_{d>1}=8$. See (5.2)–(5.4) for the integral, time cut, crossover and explicit errors. The nonaxial formula holds both instantaneously (§5G) and in ordinary average. The square correction is for ordinary averages and the plateau. The nearest axial plateau changes by $\pi h^3 K_{\rm nn}(\phi)$ within $h^{3.0001}$ in (5.15), with the same coefficient for late ordinary windows $\tau>2$. Fixed hopping time has a different coefficient (5.10).
3. **PROVED.** The bond-pinching weights are $\sqrt\pi h$ for each of four matchings, with remaining site weight and diamond error (7.2), $\le h/100$ for $h\le2^{-512}$. Coherent probability separation is $(\sqrt\pi/2)h|\sin(\phi-\phi')|+O(D(h))$. A site launch has transported diagonal-step coherence $e^{i\phi}\pi h^2/(6\sqrt3)+o(h^2)$.
4. **PROVED.** Uniform confinement for $\sigma/J\ge11.249903$, $\sup_t P_R(t)\le U_h\nu^{d/2}$ with $\nu<.999999945852$ in (3.1). The test cannot distinguish fields. **PROVED MODULO** the respective published walk estimates only for the extensions to $11.135,11.110$. Rerun the sole new computer-assisted proof by `bash theory/large_t/scratch57/run.sh` from the repository root. See §§3,10.
5. **PROVED.** For $\alpha=\pm1/3$, $0<\sigma/J\le10^{-700}$, $\sum_R(2R+1)P_R(\infty)=\infty$ and the instantaneous second moment tends to infinity (§9). **Open** are its exponent, the axial plateau coefficient for $n\ge2$ beyond the bound in §5E, the instantaneous square correction on the logarithmic time scale, and general-field replacements for the frozen numerical tables.

## 1. Conventions, scope and two symmetries

I use dictionary units and $\tau=\log(JT)/\ell$. In this report PROVED means a derivation here, pending independent review by the other model. I have not changed any record status. I use accepted and checked nodes as indicated below. Neither the unrefereed localisation draft nor its conclusions are inputs.

| Dictionary object | Magnetic convention here |
|---|---|
| $A,H,\widetilde H$ | insert the field of the brief. $a_{ji}=\langle j|A_\phi|i\rangle$ transports from $i$ to $j$. Products in traversal order are denoted $a(P)$. |
| real mark and ratio | $b_j=u_j(x)\overline{u_j(o)}$, diagonal weight $|b_j|^2$. A real ratio in an endpoint chart always follows a rephasing at that energy. |
| $\mathcal D_{xo}$ | gap $E'-E$ from $\omega_{xo}\otimes\bar\omega_{xo}$, $\omega_{xo}(dE)=\langle x|\mathsf P_{dE}|o\rangle$ in $\sigma$ units. The transform uses $e^{i\sigma tg}$. |
| $d=R+1$ | unchanged. Use $n=|x|_1$ for an individual landing unless a proof explicitly uses $n$ as a cutoff or slab length. |
| matrix elements | row first, $E_{ij}=|i\rangle\langle j|$, $\mathcal P_i=E_{ii}$. All stars on matrices mean adjoints. |

A change of site phases $D$ acts by $a_{ji}\mapsto D_j a_{ji}\bar D_i$ and simultaneous conjugation of operators, inputs, outputs and tests. Population, currents, transported coherences (divided by the indicated transport), spectral and norm bounds and loop products are invariant. The channel intertwines the two conjugations. Constant flux on a patch means restriction from the plane, including around holes.

**1A. PROVED.** For any open patch and on the plane, $p_t(x;\phi)=p_{-t}(x;\phi)=p_t(x;-\phi)$, including at the plateau. On the plane it has full square symmetry. The gauge invariant current from $i$ to $j$ in the state $B(t)=\Phi_t(\mathcal P_o)$ is
\[
 j_{i\to j}(t)=-2J\,\Im [a_{ji} B(t)_{ij}].
\]
It is odd in time and **even** in field. Every plateau bond current vanishes, at every disorder. In particular there is no mean orbital moment from these currents.

⟨1⟩1. Write $S_{xx}=(-1)^{x_1+x_2}$. Then $H_\phi(-v)=-S H_\phi(v) S$, and complex conjugation sends $H_\phi(v)$ to $H_{-\phi}(v)$ in the displayed gauge. Thus $B_\phi(-t)=S B_\phi(t)S$, $B_{-\phi}(t)=\overline{B_\phi(-t)}$. These imply both population identities. For the plateau use the atomic formula in §2, which is unchanged by time reversal of the averaging window. Its opposite-parity entries are exactly zero.

⟨1⟩2. The diagonal commutator equation gives $\dot p_t(j)=\sum_{i\sim j}j_{i\to j}$, with the sign above. For example $B(t)_{oj}=-iJt\,\bar a_{jo}+o(t)$ on an initial bond. Only the finite hopping row enters the diagonal derivative, so averaging is legitimate. Insert the identities of step 1 on opposite parities. Any square rotation preserves the flux and any reflection reverses it. Link configurations of equal flux on the plane differ by a site gauge, by integrating their quotient along paths and filling closed walks with plaquettes. This proves covariance also of the directed bond pattern under all these symmetries fixing $o$, on a patch only for symmetries preserving it. A circulation on a reflection-symmetric circuit about the launch is zero. The moment obtained by summing $(i_1j_2-i_2j_1)j_{i\to j}$ over unoriented bonds is zero by reflection, with convergence at finite time by the factorial bound in §1B. On an asymmetric patch this reflection conclusion need not apply. This argument does not assert samplewise vanishing.

**1B. PROVED.** At fixed $a=Jt>0$ the four outgoing launch currents are
\[
 J h\,\sqrt\pi\mathcal J_0(2a)+o(Jh)
\]
each, all other bonds $o(Jh)$, uniformly on compact subintervals of $(0,\infty)$. The pattern at negative times follows by oddness (there is a boundary layer at the origin of time). At zero the exact current is zero.

⟨1⟩1. In the interaction expansion a pair of walks of total length $m$ has factor $(iJ)^k(-iJ)^{m-k}a(P)\overline{a(P')}$ times the simplex integral with factor $\exp[-\sigma^2\|l-l'\|^2/2]$. This follows by averaging the diagonal evolution on each dwell by the Gaussian characteristic function. Absolute summation is bounded by $\exp(8|a|)$, with the $m$th term bounded by $(8|a|)^m/m!$. Reaching distance $r$ costs at least $r$ hops. This proves the claimed summability. If the union has at least three vertices, choose two distinct nonroot vertices, one dwell at each on a branch visiting it, eliminating a root dwell on each branch. The two chosen coordinates enter the two differences with slopes $\pm1$ independently. In units $J^{-1}$ the integral in them costs at most $2\pi h^2$. The remaining simplex volumes sum at fixed $m$ over the split of lengths to at most $4(2|a|)^{m-2}/(m-2)!$ (allow either assignment of branches). Thus the error in a current is at most $256\pi J h^2 e^{8|a|}$. Every term on a bond away from the launch uses such a union.

⟨1⟩2. The remaining terms are the exact subseries of paths on that launch edge, in the full patch expansion. With $z=(v_j-v_o)/(2h)$, diagonalising the traceless two by two generator gives transition probability $\sin^2(a\sqrt{1+z^2})/(1+z^2)$. Differentiation gives the outward current on that edge. Thus, including the boundary layer, its leading expression is
\[
 \frac{Jh}{\sqrt\pi}\int_{\mathbb R}
 e^{-h^2z^2}\frac{\sin(2a\sqrt{1+z^2})}{\sqrt{1+z^2}}\,dz .
\]
For $z>L\ge1$ integration by parts in the phase costs $\le1/(aL)$ on each half-line, since the amplitude divided by the phase derivative is $e^{-h^2 z^2}/(2az)$. On $[-L,L]$ dropping the Gaussian costs at most $h^2 L^2$. The unregularised integral is $\pi\mathcal J_0(2a)$ for $a>0$. Indeed its Laplace transform for real $p>0$ is $\int 2/(p^2+4+4z^2)\,dz=\pi/\sqrt{p^2+4}$, also the transform of $\pi\mathcal J_0(2a)$ by its angular integral. To interchange use truncation and the tail bound with $L=\max(1,1/a)$, giving a majorant $4+2\log(1+2/a)$, then uniqueness and continuity. Take $L=h^{-1/2}$ for $h\le1$. This gives the stated coefficient and an explicit error on every such subinterval.


## 2. Positive estimates and the endpoint chart

**2A. PROVED.** The atomic identity, the connected-set difference, the unsigned path bounds and the box comparison of `s-series` (a)–(d), `s-remainder`, `s-rate`, `s-threshold` hold with complex hopping of unit modulus. Take the modulus square of the cofactor. The real sign/log-amplitude graph integral `s-series` (3) does **not** extend as written. It is valid on a tree after gauging. Here are the details and the replacement on loops.

⟨1⟩1. A spectral matrix element is a measure of variation at most one by orthogonality and Cauchy–Schwarz. The product of it and its conjugate, with either time kernel, selects its energy diagonal by bounded convergence. Thus $\Pi_{xo}=\mathbb E\sum_\lambda |P_\lambda(x,o)|^2$ for the atomic projections, and $P_R(\infty)=1-\sum_{B_R}\Pi_{xo}$. The finite restrictions converge on finitely supported vectors, a core by bounded perturbation, and hence in strong resolvent sense (apply the resolvents to the dense image of the core under $\widetilde H-i$). This also gives convergence of unitaries at each time. In the finite graph, the discriminant is nonzero for separated diagonals. The determinant polynomial in the shifted diagonal variables of a connected graph is irreducible. A factorisation would partition the variables by multiaffinity, whereas the two-site principal coefficient across any crossing edge differs from the product of the one-site coefficients by $-h^2$. The full monomial has coefficient one. This remains true adjoining the energy as a free variable by translating the diagonals. Hence distinct connected restrictions have relatively prime characteristic polynomials over the rational function field in the potentials (monicity), and their resultant vanishes only on a null set. Deleting a site gives the nonvanishing of every eigenvector coordinate. This proves the spectral inputs even with phases. Support inclusion-exclusion follows term by term from §1B and cancels disconnected components. The singleton/bond inner product is $-1$ by disjoint spectra. A full real eigenbasis in a site gauge would make the whole Hermitian matrix real, impossible for a plaquette with $\sin\phi\ne0$. At $\phi=\pi$ one can keep real **signed** hopping, with edge signs in both the equations and the tree polynomial. On paths all phases gauge away. Tree/cofactor expansions for directed walks use the factor $a_{ji}$ on each directed occurrence, including in `s-cofactor` (the determinant and integration by parts there are algebraic).

⟨1⟩2. Delete $o$, put $b_o=(h a_{io})_{i\ne o}$, $w=G^{(o)}b_o$, $u=(1,w)$, $N_u^2=1+\|w\|^2$, $\zeta=z+b_o^*w$. Schur gives $G_{\cdot o}=u/(v_o-\zeta)$ and $\Im\zeta=\Im z\,N_u^2$ by the resolvent identity. At real $E$ the root substitution $v_o=\zeta(E)$ has derivative $N_u^2$, cancelling the root spectral weight. Poles need not be included by the preceding minor argument. At height $\eta>0$ the integrated density for a projection $D$ is $(\mathrm{Pois}_{\eta N_u^2}*\rho)(\Re\zeta)\|Du\|^2/N_u^2$, by Plancherel as in `s-remainder` (4). The Lipschitz bound $C_h=3M+2h\|\rho'\|_\infty$ there applies also for an arbitrary orthogonal projection. Indeed the normalised vector and log norm squared have real derivative norms at most one, the location derivative at most $2h$ and $|\partial_{\log b}\mathrm{Pois}_b|\le\mathrm{Pois}_b$. The heat expansion used for the root spectral tail takes absolute values of the hopping and gives $\mathbb E\langle o|e^{u'\widetilde H}|o\rangle\le e^{4h|u'|+(u')^2/2}$ in finite volume, since the nonnegative dwell fractions sum to one. Hence the same $2e^{-(K-4h)^2/2}$ tail for $K>4h$ by Chernoff, also in the limit.

⟨1⟩3. Each peeled resolvent contributes a diagonal denominator $(v_i-\xi_i)^{-1}$ and an outgoing phased hop. At $0<s<1$ the negative moment is at most $c_s$ by dropping the imaginary part and using layer cake on the centred Gaussian. Subadditivity gives `s-remainder` (a) with the old weights, on all deletions. Tilts and suffix counts are purely geometric. If a column costs $c_s X$ in summed $s$-moment and the root response beyond radius $L-1$ costs $D_L$, expand the difference of responses across the cut, take power $s/2$, and use Cauchy–Schwarz first in disorder and then over the $8L+4$ edges. Each inner boundary site occurs at most twice ($L\ge1$). The bound is $h^{s/2}\sqrt{2D_L(8L+4)c_sX}$. At $L=0$ the inner response is zero and the full response has summed $s$-moment at most $4h^sc_sX$ by the four neighbours. Taking the square root suffices since $D_0\ge1$. This proves (5) there. Integrate the Lipschitz bound on $[-K,K]$ and use the two spectral tails off it, first passing in volume at positive height, then in height by the atomic identity. This proves (6), including for a fixed finite-support projection and for intersections with patches. On a column restricted to an energy interval, Hölder gives the squared transition amplitude at $x$ bounded by $\sum_j|u_j(o)|^{2-s}|u_j(x)|^s$ on that interval (first raise the sum to $2/(2-s)$ and use that it is at most one). Root substitution now gives `s-rate` (1) by Minkowski, even with supremum inside expectation. The substitution for its lower bound solves for the previous site through a unit phase and takes absolute values before counting products in distinct columns, hence the same $b=3+(4h+3+\sqrt{2/\pi})/h$ and $\omega^3 b^{-2d}/8$ there. All remaining tilt optimisation and relative counting in that node use just these inequalities.

**2B. PROVED.** Use the deleted two-endpoint interior resolvent $G_c$ at real $E$ and columns $w_i=G_cb_i$, $a_i^{\rm self}=b_i^*G_c b_i$, $i=o,x$, where $b_i$ is restricted to that interior. Write the coupling **from** $o$ as $g=h a_{xo}+b_x^*G_cb_o$, $e=g/|g|$. The exact marked integral, conditional on the remaining potentials, per $dE\,dr$, is
\[
 \frac{|g|\rho(E+a_o^{\rm self}+|g|r)\rho(E+a_x^{\rm self}+|g|/r)}
 {1+r^2+\|w_o+er w_x\|^2}.                                      \tag{2.1}
\]
The integrand after $r$ integration is at most $\min(M,\pi M^2|g|)$. For connected endpoints the zero sets ignored are null. The analogous estimate for the sum of **absolute first** marks is $2M(1+2M/(1-s))|g|^s$ per $dE$.

⟨1⟩1. Rephase $x$ by $e$ in the basis. At this energy the off-diagonal becomes $-|g|$. Solve the last equation for $v_x$, so that $u_x/u_o=er$ and $|dv_x/dr|=|g|/r^2$. Step 2 of 2A gives (2.1). For the first-mark estimate the remaining observable under root substitution is $|u_x/u_o|=|g|/|v_x-E-a_x^{\rm self}|$. Its unconstrained first moment need not be bounded this way. Instead before substitution use
\[
 |u_xu_o|\le |u_o|^{2-s}|u_x|^s+|u_x|^{2-s}|u_o|^s ,
\]
using the term with larger anchor. Root substitute in both directions. Thus the absolute **first** mark estimate used below is **$2M(1+2M/(1-s))|g|^s$**. Both allow conditions on $E$ and the interior. Each simple path of length $j$ in $g$ costs $h^{sj}c_s^{j-1}$ by successive conditional integration at its internal vertices in traversal order. The same bound holds conditionally on all off-path variables. Indeed each inverse diagonal pivot depends only on unpeeled sites, with slope one at its own site. This expansion also proves generic nonvanishing of $g$, e.g. by taking the cofactor monomial complementary to a shortest path (there is only one order on that induced path).

⟨1⟩2. Widen all Gaussian variances to two before the estimates to gain the envelope $2^{N/2}e^{-(|E|-4h)_+^2/4}$ on an $N$-site patch, by the eigenvalue equation at a maximal coordinate. For $\ell\ge2$ use $s=1-1/\ell$, $c_s\le2\ell$, $h^s=eh$. Thus for $8eh\ell\le1/2$ an integrated bound for paths of length $\ge n$ is $20\,2^{N/2}(8eh\ell)^n/\ell$ for diagonal mass, or $80\,2^{N/2}(8eh\ell)^n$ for first marks. This gives `s-distance` (a)–(e) with (2.1), the positive axial lower bound following also from §5. In (f) the embedded path gauges to the bare one. The leading power of a detour in a fixed graph can therefore be separated from any fixed power of $\ell$. All bounds in 2A and 2B use only unit moduli except for exact Schur identities.


## 3. Confinement with phases

**3A. PROVED, computer-assisted.** The spatial bounds of `h-spatial` (1),(2) on all three original half-lines, and `z-threshold` (1),(2), hold uniformly in the field. In the latter put $s=12/13$, $h_0=1/11.25$, $\Lambda=.333664$,
\[
 L_h=1-(1-\Lambda)\min(1,(h/h_0)^{2(1-s)}),\quad
 \alpha_*=c_sh^sL_h,\quad \nu=2.683139\alpha_*,
 \quad S_*=\frac{4\cdot3^{54}}{1-\nu}.
\]
Then for $\sigma/J\ge11.249903$, $\nu<.999999945852$ and
\[
 \sup_t P_R(t)\le U_h\nu^{d/2},\qquad U_h=4M L_h^{-1} S_*(4h+1)+4 .         \tag{3.1}
\]
There is almost surely pure point spectrum. For the three $s=6/7$ rows in the table below use the corresponding $h_0,\Lambda$, $2.693851$ and $3^{51}$ in place of $2.683139$ and $3^{54}$. For the last two rows the conclusions are conditional on the respective walk bounds of `in-saw2`, exactly as in `zb-threshold`. The field changes none of the thresholds in this test.

⟨1⟩1. **The real scalar criterion needs a change.** At a real energy the diagonal Schur shift is real and the complex numerator is $\mathcal N=\sum_j Y_j$ with $Y_j=h a_{xj}G^{(x)}_{jy}$ for the current graph and source $y$. For $\mathcal N\ne0$,
\[
 |\mathcal N|^s\le\sum_{Y_j\ne0}|Y_j|^s\,\Omega(\mathcal N/Y_j),\qquad
 \Omega(z)=|z|^s\min(1,(\Re(1/z))_+),\quad\Omega(0)=0.
\]
Indeed $\sum\Re(Y_j/\mathcal N)=1$, so clipping to $[0,1]$ leaves sum at least one. Also $0\le\Omega(z)\le\min(1,|z|^s,(\Re z)_+^{s/2})$, by maximising $\min(r^s,(\Re z)_+r^{s-2})$ over radii. For real arguments it is the old $\omega$. A two-site Schur complement gives
\[
 u=v_j-b,\quad \xi_x=a+h^2|k|^2/u,\qquad
 \mathcal N/Y_j=k+\varsigma u ,
\]
where $a,b$ are the respective shifts with the other site removed. Indeed with $C$ the doubly deleted resolvent and $b_i$ the coupling columns in §2, the effective $x,j$ link is $K=h a_{xj}+b_x^* C b_j$. Hence $k=K/(h a_{xj})$ and the remaining constant term in $\mathcal N$ divided by $h a_{xj}\mathcal N_j$ is $\varsigma$, independent of $v_j$. A zero summand can be omitted. Require (1) of `h-criterion` with these changes for **complex** $k,\varsigma$ and real shifts. The proof then proceeds by conditioning on the next site with the deleted graph fixed. Each step transfers the weight $f(\xi_x)|\mathcal N|^s$ to the sum of $f(b)|\mathcal N_j|^s$ with factor $c_sh^sL_h$, until the source, where the numerator is one. The initial density integration costs $c_s$ and $f\ge\mathfrak d$. The real-energy estimate extends above the axis by the subharmonic Poisson majorant as in step 6 there, using only finitely many integrable $|E-E_j|^{-s}$ singularities and decay at infinity. This proves the claimed path bound given the test.

⟨1⟩2. **Scalar losses.** Write $k_0=|k|$, $y=|\varsigma|u$ for $u>0$, $a_*=k_0^{s/2}$, $w(y)=\min(y^s,y^{s-1})$ ($w(0)=0$). If both real parts of $k\pm\varsigma u$ are positive, concavity gives the sum of the two multipliers at most $2a_*$. Otherwise at most one contributes. Thus always a deficit at least
\[
 H=2-\min(2,\max(1,2a_*)).
\]
For $k_0\le1$ a single contributing multiplier is at most $k_0^s+w(y)$. For $y\le1$ use the triangle inequality and subadditivity. For $y>1$ a reduction in radius by $k_0$ can increase the radial cap by at most $(1-s)k_0$ on $[1,\infty)$, also if the reduction crosses one. Therefore the sum is at most $\max(2a_*,a_*+w(y))\le 2a_*+(1-a_*)w(y)$. For $k_0\le1/4$ use the sharper two-positive bound $\min(2a_*,2(k_0^s+w(y)))$ for $y\le1$, and $w(y)$ for $y>1$, since $2k_0(y-k_0)^{s-2}\le y^{s-1}$ ($s\ge6/7$). These bounds hold as well when one argument vanishes. The old proof by signs alone would not have justified the numerical tables.

⟨1⟩3. **Reduction to positive quadrature.** Let $m=1/(1-s)$, $U=.11$, $\mathfrak p=MmU^{1-s}/c_s$, $\mathfrak D=2\mathfrak p U/((m+1)(1-\Lambda))$, $e_b=\exp(-b^2/2-\mathfrak D |b|)$,
\[
 f=\min(1,(\mathfrak d-(1-\Lambda)e_b)/\Lambda).
\]
Gaussian pairing and unimodality give $e_b\le\mathfrak d\le f\le1$. Use an increasing (nonstrict) lower bound $g(x)\le\inf_{|v|\ge x}(1-f(v))$. Put $\delta=h_0^2 k_0^2/u$, $g_1=g(\delta+|a|)$, $g_2=g(|\delta-|a||)$. For any certified sum deficit $0\le\Xi\le2$ from step 2, the paired deficit after multiplying by $f$ is at least
\[
 W=g_1+g_2+\Xi(1-g_1)+(\Xi-1)_+(g_1-g_2).
\]
Allocate the first unit of multiplier deficit to the smaller remaining weight, then the rest to the larger. This is increasing in the three lower bounds when $g_1\ge g_2$. With measure $\rho(u)u^{-s}du/c_s$ on $u>0$ it suffices to find a **submeasure** of the deficit having mass at least
\[
 \mathcal L=\max(1-\Lambda,\sup_b(\mathfrak d(b)-\Lambda)/e_b)
\]
and first moment at most $(1-\Lambda)\mathfrak D$. The smaller shifted Gaussian is $\rho(u)e^{-b^2/2-|b|u}$, so Jensen gives loss $\ge e_b\mathcal L$ and verifies both branches of $\Lambda f(b)$. On $(0,U)$ the moment bound is automatic by $W\le2$. Outside it one may still use the remaining budget. The small-coupling preliminary test on $(0,U)$ subtracts $(1-a_*)\mathfrak p e^{-s}$ from $2(1-a_*)$ times the positive half-mass. Indeed for $u=Ux^m$ the integral of $w$ in $dx$ on $[0,1]$ is bounded by the maximum of $z/m+z\log(1/z)$ for $0<z\le1$ and $1/m$ for $z>1$, with $z=(|\varsigma|U)^{-1/m}$. This maximum is $e^{-s}$.

⟨1⟩4. **Computation.** These are the new checks. Entries are in billionths, lower against upper, and split rows give $k_0\le1/4$ then $k_0\ge1/4$. Equality of rounded integers suffices. The common analytic $f$ does not depend on the mesh.

| $1/h_0$ | $m$ | $\Lambda$ | lower losses | required upper | walk multiplier upper at $h_0$ before any extra tilt |
|---|---:|---:|---:|---:|---:|
|12|7|.552200|447930430|447930378|.999663396|
|11.90|7|.548300|451831697|451831644|.999748440|
|11.85|7|.546400|453732291|453732263|.999886168|
|11.25|13|.333664|666434541, 666423494|666432781, 666423494|.999991987|
|11.135|12|.355084|645021050, 645018109|645018109, 645018109|.999898954|
|11.110|12|.354854|645251734, 645238967|645248196, 645238967|.999923799|

⟨2⟩1. The files are `scratch57/cert.py`, `gaussian.py`, `run.sh` and the nine `*.txt` outputs, plus `endpoint.py` and `endpoint.log` for the endpoint multipliers. The verifier adapts `scratch42/pivot42.py`. The scalar enclosures use the Kummer and even-binomial bounds of `z-threshold` step 6. Specifically $\mathfrak d(b)=e^{-t}\sum ((1-s)/2)_j t^j/((1/2)_j j!)$, $t=b^2/2$. For $|b|\le12$ after degree 180 the remainder before the exponential is at most $2t^{181}/181!$. Otherwise use the even binomial terms through order 14 on $|v|\le4|b|/5$ with full Gaussian moments and bound the rest by $25\cdot15!!/(9b^{16})$ times $|b|^{-s}/c_s$. Widen variance to two on the complement, adding $2^{(1-s)/2}e^{-4b^2/25}$. Unimodality bounds each radial cell by the value at its left end and $e_b$ by its right end from below (zero at infinity). Take the running minimum from infinity. The required upper test stops once $\mathfrak d\le\Lambda$. The Gamma integral uses exactly integrated degree 256 Taylor on $[0,48]$, first omitted term for the remainder and tail $\le48^{z-1}e^{-48}$ at $z=1/(2m)$. Scalar endpoints use 35-place mpmath interval arithmetic with an additional outward unit on conversion.

⟨2⟩2. For $x=i/N_0$, take the right-end Gaussian weight and bound both pole distances over the whole cell. The free shift is parameterised by its resonance quantile, so both distances scale as $k_0^2$ before applying $g$. Round each reciprocal interval outward, saturate at the same cap (this contracts differences), and use distance between the intervals. The last coupling cell covers $[1,\infty)$ by monotonicity of these distances and zero required multiplier loss. Zero coupling uses the preliminary test or the trivial zero pole lower bounds. The slope breakpoint $Y$ in mesh units has $w$ bounded by the smaller of one, the upper increasing power and the upper reciprocal branch. A cell meeting $y=1$ allows the small-$y$ bound for both-positive multipliers because it also dominates $w(y)$ when the upper cap is one or the $2a_*$ bound applies. The code only declares the large-$y$ case when the right integer index exceeds the upper integer breakpoint. Covers test both children, including unbounded end cells. The coarse premature returns can only reject a rectangle.

⟨2⟩3. The extension beyond $U$ takes enough cells to reach $.55$ in $u$, still below $.70$. If the core test fails, take the floored mass contributions in order up to and including the first cell reaching the required integer. Bound its first moment by charging each whole contribution at its upper $u$ endpoint rounded up. This discrete charging certifies a continuous submeasure by thinning within each cell to its guaranteed mass. The fixed-point scale is $10^9$ for both moments. Products for $W$ fit in $3\cdot10^{18}$, the mass dot product is checked against $2^{63}$ by the total free mass, and the moment dot product uses smaller entries than the mass-times-scale bound. Pole sums fit below $2\cdot10^{15}$, scalar powers and subdivision indices use Python integers. The lower check uses the same $f$ on both grids. The pilot using only the coarser slope estimate failed to cover small couplings (one example was $k_0$ in $[.019466,.019467]$ at 11.110). It is not a counterexample to the scalar inequality. Step 2 and the moment budget are what the final program uses.

⟨1⟩5. For $h=rh_0$, $r\le1$, scale $u$ by $r^2$, absorbing that factor into the free complex slope. The Gaussian lower bound improves, the loss has factor $r^{2(1-s)}$, and $\mathfrak d\le f$ gives $L_h$. For $r\ge1$ rescale $|a|$ at reference by $1/r^2$, using monotonicity of both pole lower bounds and the very same submeasure. The derivative of the edge weight for $r\le1$ has sign $s-(2-s)(1-\Lambda)r^{2(1-s)}>0$. Thus the remaining scalar calculations are literally those of `z-threshold` step 7, `h-certificate` (4) and `zb-threshold` steps 2–4. In particular use the **unrounded** $c_s$ to extend the 11.25 row to 11.249903.

⟨1⟩6. `z-walk` bounds the path count by $4\cdot3^{54}(2.683139)^j$. Prepending the root hop to a depleted walk gives the extra $1/L_h$ in its tail. In §2A substitute $X=S_*$ and $D_d=L_h^{-1}S_*\nu^d$, then $K=4h+\sqrt{2d|\log\nu|}$, using $\sqrt{2y}e^{-y/2}\le1$. This gives (3.1), and the same substitution with the earlier count gives `h-spatial` including its box error. Let $R\to\infty$ after taking the atomic limit. The mean missing mass is zero, hence all site measures are almost surely atomic. The two conditional rows use the walk constants $2.662343,2.6586513$ respectively, with the finite prefactor $\mu^2 e^{\delta+4/\delta}/(1-e^{-\delta/2})$ from the geometric unfolding in `zb-threshold` step 3, $\delta=.00005$. The same substitution gives $(4+e^{80027})\, .999975^{d/2}$ on the two stated half-lines. I have not independently recomputed those literature walk bounds.

**Obstruction.** This certificate tests every complex slope and coupling and every real shift and counts the same walks. Consequently its feasible set is independent of $\phi$ exactly. Even a test restricting to real direct links cannot assume a strict reduction of effective hopping on all deletions at a favourable field. The deleted graph may be a tree, with $k=1$ on a cut edge and slope zero when the source lies across it. This says nothing about monotonicity of the actual localisation length.


## 4. Every-disorder convergence and rates

**4A. PROVED on the plane and on open rectangles.** The conclusions (b),(c) of `p-gap-measure`, `p-pointwise`, including the old **numerical** constants, hold for arbitrary fixed unit link phases on the square lattice. In (a) enlarge the witness ball to the rectangle specified below. In (b) the bound is
\[
 \mathcal R_a(I)\le2C_*/n+52M^2 n |I|/k(n),\quad
 C_*=2^{60}(1+h^2),\quad k(n)=(hn^{-100\cdot32^7}/(4n+8h))^2
\]
for $n\ge\max(4,4h,1/h)$ and $I\subset\{|g|\ge1/n\}$. In (c) $\mathcal D_{xa}=\Pi_{xa}\delta_0+\psi_{xa}\,dg$ with $\psi_{xa}$ real even in $L^1$, $|\mathcal D_{xa}|\le(\mathcal R_x+\mathcal R_a)/2$. There is no spectral-type assumption here. On any **finite** induced patch the qualitative assertion also holds. This is a replacement for the real argument of `cu-gap` in the model of the brief. I do not extend its arbitrary infinite graph generality to non-real edges.

⟨1⟩1. A failure of the old argument. From almost equal intensities one can only deduce almost equal moduli. No sign choice can make $1$ close to $i$, and the local phase differences are not a discrete set. Also the retained ratio chart in `cu-gap` step 4 would have twice as many real variables. The replacement below uses *two successive column equations*. Only the coefficient of a polynomial in fresh real potentials is needed.

⟨1⟩2. Write $m_j(i)=|u_j(i)|^2$, $r_i=u_j(i)/u_j(a)$, $r'_i=u_l(i)/u_l(a)$ and use ordered weights $m_j(a)m_l(a)$, ignoring zeros. It suffices to treat $n>2^{55}$ since otherwise the $C_*/n$ allowance exceeds one. Put
\[
 b=10^{12},\quad \epsilon=n^{-b}.
\]
We bound by $C_*/n$ the weight at $|E-E'|\ge1/n$ with $\big||r_i|^2-|r'_i|^2\big|\le\epsilon$ at every witness. Here $E,E'$ are the paired eigenvalues of $\widetilde H$. Cut $|E|,|E'|$, both sets of ratios and all potentials in the local rectangle **including the one-layer enlargement of step 3** to $n$. This costs at most $(2+8h^2+4\cdot10^6)/n^2$ by the second moment $1+4h^2$, $\sum_jm_j(a)|r_i|^2\le1$ and the Gaussian tail. Use the whole box if both sides have fewer than 322 sites.

⟨1⟩3. Otherwise choose a direction with length at least 322, choose 322 consecutive columns containing $a$ and $W=\min(1284,\text{transverse size})$ consecutive rows containing $a$. If truncated, place the transverse interval so each artificial edge is at least 321 rows from $a$, unless it can be placed at the actual boundary (centre, then clip by translation). These sites are the witnesses. Gauge propagation bonds to one. In columns numbered $0,\ldots,321$ the recurrence is
\[
 r_{i+1,y}=h^{-1}(v_{i,y}-E)r_{i,y}-r_{i-1,y}
                 -\sum_{y'\sim y}^{\rm vert}a_{(i,y),(i,y')}r_{i,y'} .       \tag{4.1}
\]
To avoid artificial edges, after the two initial columns lose one row per step at each artificial edge only. At least $W/2$ rows remain through the end. Use the centred or one-sided real boundary as appropriate.

⟨2⟩1. We can demand $|r_i|\ge n^{-10^8}$ at all sites **used as the starting values of the polynomial tests below**, losing less than $2/n$. Here is a uniform one-mark argument. Use an enlarged rectangle $S$ obtained by adding one layer on each side inside the graph, $m=|S|<10^6$. At the marked energy integrate $v_a$ first, at cost $M\,dE$ by §2. Schur-eliminate the exterior of $S$. The self-energy has norm at most $n^{10}$ outside an energy set of length at most $8m^4\cdot4h^2/n^{10}$. Indeed a norm excess forces an entry exceeding $n^{10}/m$ and hence one quadratic form exceeding $n^{10}/(2m)$ using coordinate vectors and normalised pair sums/differences with phases $1,i$ (at most $2m^2$ tests). For a positive-residue transform $\sum c_j/(e_j-E)$ the two-sided superlevel length at $u$ equals $2\sum c_j/u$ by interlacing and comparing the coefficient of next highest degree after clearing denominators (`cu-gap` step 5). The sum of residues is at most $4mh^2$ by the squared Hilbert–Schmidt norm of the cut. The exceptional set costs less than $1/n$.

⟨2⟩2. Cramer's rule for $r_i$ now divides a multiaffine cofactor in the free potentials of $S\setminus\{a\}$ by the nonroot determinant, at most $n^{11m}$ in modulus on the cutoffs. The coefficient on the product complementary to a fixed shortest path from $a$ to $i$ inside the original rectangle has modulus $h^{|i-a|_1}$. On those path vertices the Schur correction vanishes since none touches the cut, and the induced path cofactor is a single product. For $i=a$ no bound is needed. A complex multiaffine polynomial with a specified coefficient $c\ne0$ in at most $m$ standard Gaussians satisfies $\mathbb E|P|^{-1/2}\le 20^m |c|^{-1/2}$. Integrate one variable at a time, retaining either coefficient of $Av+B$ as required. Retaining $A$ costs $c_{1/2}<2$. For $B$ and $|A|\ge |B|/2$ use that bound times $\sqrt2$. Otherwise on $|v|\le|B|/(2|A|)$ use $\sqrt{2/|B|}$ and off it widen variance to two, at cost $\sqrt2 e^{-|B/A|^2/16}$ times $2|A|^{-1/2}$, bounded in total by $20|B|^{-1/2}$. Zero coefficients give the vacuous inequality. Thus the remaining cost is at most $2nM m\,20^m n^{(12m-10^8)/2}<1/n$. This integrates the first mark and sums the partner at cost one. No density for the complex phases of the ratios was assumed.

⟨2⟩3. Net both initial columns of both complex solutions and both real energies in real and imaginary parts on $[-n,n]$, mesh $\le n^{-b-10000}$, with at most $n^{(b+10004)(8W+2)}$ points. For a fixed net point propagate exactly on the given field. Along a retained pair the sup error in each propagation is bounded by $n^{-b-5000}$ since each step costs at most $n^5$ times the maximum previous and parameter error (use $1/h\le n$, true ratios $\le n$). Thus the intensity differences have modulus $\le2\epsilon$, net energy separation at least $1/(2n)$ and required starting moduli at least $n^{-10^8}/2$.

⟨2⟩4. Test at columns $i=1,3,\ldots,319$, choosing nonadjacent surviving rows, at least $W/4$ per test column. Conditional on the past, reveal all untested sites of these two columns. In a tested row let $v=v_{i,y}$, $w=v_{i+1,y}$. The second iterate is
\[
 r_{i+2,y}=h^{-1}(w-E)(v r_{i,y}/h+c)+d',
\]
with $c,d'$ already known since the neighbouring first iterates use untested rows. The difference of squared moduli of the two second iterates, **less** $w^2/h^2$ times the difference of the two first intensities, is affine in $w$, with $w$ coefficient quadratic in $v$, leading coefficient
\[
 -2(E|r_{i,y}|^2-E'|r'_{i,y}|^2)/h^4 .
\]
On previous successes, including the starting constraints (otherwise reject), this has modulus $\ge n^{-3\cdot10^8}$ by the separation, intensity and modulus bounds. On success the polynomial has modulus $\le n^5\epsilon$. The polynomial multiplying $w$ therefore has modulus below $n^{-2b/3}$ with conditional probability at most $4M n^{-b/3+1.5\cdot10^8}$ by factoring its quadratic in $v$. Otherwise the allowed $w$ interval has probability at most $2Mn^{5-b/3}$. Their sum is at most $n^{-.32b}$. These tests use independent pairs in the same step. Iterating conditional probabilities, the net union costs at most
\[
 n^{(b+10004)(8W+2)-.32b\cdot40W}<1/n .
\]
We have bounded a field event so the total ordered-pair mass there is no larger. In particular no eigenvalue count enters this estimate.

⟨1⟩4. Short rectangles, $2\le N\le321^2$. If all witnesses pass then $|m_j(i)-m_l(i)|\le 2N\epsilon$ by normalisation (divide the profiles by their sums). Along the Gaussian line $v=v^\perp+t(1,2,\ldots,N)$ every corresponding ordered gap $g$ has derivative at most $2N^3\epsilon$ in modulus. The conditional density of $t$ is at most $N^{3/2}$. Here is an explicit length bound.

⟨2⟩1. Use $P(t,z)=\prod_{j\ne l}(z-E_j(t)+E_l(t))$. It is a polynomial by symmetry or the commutator determinant after division by $z^N$, of total degree $D=N(N-1)$ and leading $t$ coefficient of modulus at least one by distinct slopes. Outside at most $D$ discriminant points of the original matrix the levels are analytic (the original discriminant has degree $D$ and nonzero leading term). The two products over ordered pairs of $g'\pm 2N^3\epsilon$, multiplied by the product over ordered pairs of the corresponding denominators $\chi'(E_j)\chi'(E_l)$ for **each** product separately, are polynomials of degree at most $2ND$ each. This follows by implicit differentiation of $\chi(t,E)$ and symmetry with the degree filtration assigning weight one to each root and to $t$. Neither vanishes identically since the slopes at infinity tend to nonzero distinct-site differences by simple perturbation of $\mathrm{diag}(1,\ldots,N)$ at $1/t=0$.

⟨2⟩2. Thus at most $2+D+4ND$ intervals per ordered pair suffice after intersection with $\|v\|_\infty\le n$. On a retained interval of length $l\le2n$ freeze the gap at one point $z$. Then $|P(t,z)|\le 4nN^3\epsilon(8n)^{D-1}$, since $\|\widetilde H\|\le2n$. Factoring the univariate polynomial in $t$ bounds the interval length by $2D[4nN^3\epsilon(8n)^{D-1}]^{1/D}$ (cover by disks about its roots). Multiply by $D(2+D+4ND)N^{3/2}$, obtaining $<1/n$ for $n>2^{55}$ since $D<1.1\cdot10^{10}$. A singleton has no such pair. The polynomial argument with any fixed $N$ also proves absolute continuity off zero on an arbitrary finite patch by integration on the analytic intervals of nonzero derivative.

⟨1⟩5. This proves the claimed critical mass bound, **with enlarged witnesses**. Otherwise at some site $i$ the map $(v_a,v_i)\mapsto(E,E')$ has Jacobian modulus $>m_j(a)m_l(a)\epsilon$ by Hellmann–Feynman. Its regular multiplicity over all indices is at most two. The two real characteristic equations are bilinear in the two free variables. Eliminate the second, obtaining degree at most two in the first. At a regular point some coefficient of the second variable is nonzero and fixes it uniquely. An identically zero resultant would on this chart give a curve of solutions, contradicting regularity. Apply change of variables on countably many disjointified simple regular charts. The area with $|E|\le n$, $E'-E\in I$ is at most $2n|I|$. Thus the second term costs at most $4\cdot10^6 M^2 n |I|/\epsilon$, less than the printed $52M^2n|I|/k(n)$. This also explains why the original rate exponent can be retained.

⟨1⟩6. Weak convergence of site spectral probabilities by §2A, tightness, and products give convergence on continuous gap tests. Polarise with phases $1,i$ as well for cross measures. Portmanteau on open covers of compact null sets off zero gives zero mass by sending $n$ to infinity. Regularity and atomlessness off zero transfer the same bound on Borel sets, endpoints included. Absolute weights satisfy the geometric mean bound by the two return weights, hence domination by their arithmetic mean, preserved by weak convergence on continuous tests. The diagonal is as in §2A. Fourier uniqueness and §1A give the real even convention, also without a spatial reflection. For $s=\sigma t>0$, translating the density $\psi$ by $\pi/s$ reverses its transform at $s$. Subtracting and halving gives the bound $\tfrac12\|\psi(\cdot+\pi/s)-\psi\|_1$ both for a site and for a finite sum of sites, tending to zero by continuity of translation. Riemann–Lebesgue thus gives ordinary-time convergence at each site and outside any finite set, at **every** $h$. Mass conservation of the plateau is equivalent to pure point type by summing the atomic formula over sites and intersecting countably many events, as in `cu-pointwise`. In the presence of full mass, finite truncation gives total variation convergence. Without full mass, summing over an arbitrary infinite co-infinite set is not justified.


**4B. PROVED.** Use `f-cut` (1),(2) unchanged, twice its stated **sample** window bound including (4) and twice the bound for a single nonsymmetric cut. For the zero cut on centred squares (3) holds as printed **for ensemble means**. All of `p-window` and `p-rate` on boxes and the plane hold with the original constants, in particular the exponent $1/[64(100\cdot32^7+10)]$ for $\sigma/J\ge11.85$.

⟨1⟩1. Conditioning on the mean over a set $D$ gives the same scalar Gaussian and the same affine Hermitian pencil, with the sum of the lower levels concave by minimisation over projections (positive contractions at a fixed energy cut). Its slope is in $[0,|D|]$. The negative curvature has density $2\sum_{-+}|\langle u_i,\mathbf1_D u_j\rangle|^2/(E_j-E_i)$ on simple pieces by differentiation of the normalised eigenvectors in parallel phase, and nonnegative corner contributions. Thus its integral against the mean density is at most $|D|^{3/2}M/\sigma$. Use Cauchy–Schwarz for $D=\{o\},B$. The ordinary complex window multiplier has modulus at most $2/(T|\Delta E|)$, whereas its real part is sinc. For the **whole** averaged window, reflection of the disorder in §1A replaces the complex kernel by its real part before the index-cut triangle inequality. Hence the ensemble bound $(N-1)m^{3/4}M/(\sigma T)$ with $m=|B|$ survives. At cut zero the cross contribution alone is invariant under exchange of bands and reversal of time after averaging. The positive-band population equals the negative-band population at reversed time, and the negative-band ensemble is even in time for a centred square by conjugation and spatial reflection. This proves the claimed (3). For a nonsymmetric sample discarding the imaginary part has no such justification.

⟨1⟩2. The dyadic telescope of `p-window` uses exactly the ensemble version. With $\nu,U_h$ from the 11.85 row of §3, $\theta=-\log\nu$, $D_h=(3+16/\theta)^2$, $\mathfrak b(s)=1+\log(2s)$, $W_m=12(8h\sqrt{U_h}+2Mm^{3/4}D_h)$, use the same cut radius $\lceil8\log(2s)/\theta\rceil$ at $s,2s$ ($s=\sigma T\ge1$). The boundary norm has mean $\le\sqrt{U_h}e^{-\theta L/4}$, the cut has norm $\le4h$, so Duhamel costs $4h\sqrt{U_h}/s$ each. The two patch errors sum to at most $2Mm^{3/4}D_h\mathfrak b(s)^2/s$. Summing the telescope gives $W_m\mathfrak b(s)^2/s$ since $\sum(j+1)^2/2^j=12$. The return kernel for triangular weighting is $\mathrm{sinc}^2(sg/2)$, positive and at least $1/2$ on $|g|\le1/s$. Integrating the window estimate gives $(2+4W_1)\mathfrak b(s)^2/s$ for the punctured return mass. Cauchy–Schwarz for the absolute products of eigenvector entries gives the same bound at one landing, hence the factor $m$ in (b) there. Combining with 4A at $n=|I|^{-1/(2A_*+4)}$, $A_*=100\cdot32^7$, yields exactly (3) and part (c) there since the numerical bound of 4A is unchanged. For example $52/k(n)\le1872 h^{-2}n^{2A_*+2}$, and the level sets of the density satisfy $|\{|\psi|>u\}|\le\min(1/u,(\mathcal B_0/u)^{1/(1-\beta)})$. Layer cake gives the printed $L^p$ bound.

⟨1⟩3. In `p-rate` step 1 interlacing and two successive one-site averages work for Hermitian matrices, with factorial count at most $M^2 N(N-1)|I|^2$. Step 2 uses only intensities. A gradient smaller than $2\varepsilon$ with both root intensities at least $1/(nN)$ forces every profile difference below $4(nN)^2\varepsilon\le k(n)$ on **all** sites, enough for the enlarged witnesses in 4A. The cut mass is therefore still at most $(C_*+2)/n$ before taking the square root. In step 3 use $q_{jk}=b_j\bar b_k$ or its conjugate, invariant on phase charts. The orthogonal derivative of a normalised eigenvector has norm at most $n$ on the spacing cutoff (resolve on the orthogonal complement). Phase derivatives cancel, so the four-factor derivative and gap Hessian bounds are both $4n$. Gaussian integration by parts on the same cutoffs costs at most $1000N^4 n/(s\varepsilon^2)$ including all ordered pairs, exactly as there. The extension by zero is locally Lipschitz since the cutoffs vanish around actual degeneracies. Step 4 uses the ensemble bound above and step 5 only powers and logarithms. This proves (1)–(5) of that node with no further changes. For a different certified row one can use its $\theta,U_h$ in this argument.


## 5. The first field term in the populations

### 5A. Statements (PROVED below)

Use $F_x(\infty)=\Pi_{xo}$ and $F_x(\tau)=\bar p_T(x)$ at $JT=h^{-\tau}$. Use $F_{\rm out}$ for the corresponding escape. Write $\Delta$ for value at $\phi$ **minus** value at zero. These statements are for fixed distances on the plane. The coefficients of the powers of $h,\ell$ are functions of the field. A first field term means the first *nonconstant function*, with no assertion of a nonzero difference at every pair of fields.

1. For $n=|x|_1\ge2$,
\[
 F_x(\tau)=h^n\ell^{n-1}\left[\binom n{|x_1|} k_n V_n(\tau)+O(\ell^{-1/8})\right],
 \qquad k_n=2^{n-1}\pi(2\pi)^{-n/2}/\sqrt{n+1}.                       \tag{5.1}
\]
The same leading formula holds instantaneously. At the plateau take error $O(\ell^{-1/4})$. Use exactly the old excursion volume of `l-volume`, including $V_n(\infty)=\sum_{j\le n/2}(-1)^j\binom nj(n-2j)^{n-1}/n!$. For $n=1$ the convention is $V_1=1$ for positive $\tau$, zero for negative $\tau$, and the special crossover of `l-axial` (c) at $\tau=0$. The escape has coefficient $4k_d V_d$ at $h^d\ell^{d-1}$, with these same errors and convention. There is no area sum in any of these coefficients.

2. Here is the first field term for **every nonaxial landing**. Take all shortest paths, delete one internal site at which the path turns, and retain each different resulting ordered list just once. Denote the collection by $\mathcal T_x$. The lists have $m=n-1$ links of lengths $L_i$, all one except one two at $s$. Define $W_{n,s}(\tau)$ to be the volume in $m-1=n-2$ variables of
\[
 \begin{split}
 D_i&=\sum_{j\le i}L_j,\quad S_i=D_i-\sum_{j\le i}t_j,\quad S_0=0,
 \quad G=n-\sum_{i<m}t_i,\quad q=G-1,\\
 0&<t_i<2L_i,\quad S_i>0,\quad
 B_{ki}=G+S_i-2S_k-t_k>0\quad(1\le k\le i<m),\quad G>0,\quad q<\tau .
 \end{split}                                                         \tag{5.2}
\]
For $m=1$ this is the indicator of $\tau>1$. Put
\[
 I_n(\phi)=\int_{\mathbb R^3}\rho(E)^n\rho(E+u)\rho(E+v)
 \left(\left|1/u+e^{i\phi}/v\right|-\left|1/u+1/v\right|\right)\,dE\,du\,dv .
\]
Then
\[
 \Delta F_x(\tau)=h^n\ell^{n-2}[D_x(\tau,\phi)+O(\ell^{-1/10})],\quad
 D_x=2^{n-2}\pi I_n(\phi)\sum_{\mathcal T_x} W_{n,s}(\tau).              \tag{5.3}
\]
At $n=2,\tau=1$ use $W=1$ and replace **both** moduli $z$ in $I_2$ by
\[
 H(z)=\frac{z}{\pi}\int_{\mathbb R}\frac{1-\mathrm{sinc}(z(r+1/r))}{1+r^2}\,dr .
\]
For $n>2$ the volume vanishes for $\tau\le1$ and is positive for $\tau>1$. For example, on the plane
$\Delta\Pi_{(1,1),o}=\pi h^2[I_2(\phi)+O(\ell^{-1/10})]$.
For axial $x$ I get the bound $|\Delta F_x|\le h^{n+1.01}$ in the range below. For $n=1$ the first nonconstant plateau coefficient is given in (5.15). For longer axial landings I do not have that coefficient.

3. For the square,
\[
 \Delta F_{\rm out}(\tau)=h^{d+1}\ell^{d-1}
 \left[b_d\,2^{d-1}\pi I_{d+1}(\phi)\sum_{s=1}^d W_{d+1,s}(\tau)+O(\ell^{-1/10})\right],
 \quad b_1=4,\quad b_{d>1}=8 .                                       \tag{5.4}
\]
Use the same exception for $d=1,\tau=1$. The return difference is the negative of (5.4) at $d=1$. In particular the first **relative** field effect on square escape is of order $h$, whereas at a nonaxial site it is of order $1/\ell$. For the change in *fraction of plateau* subtract the plateau field coefficient times $V_j(\tau)/V_j(\infty)$ from the time field coefficient, divide by the leading plateau constant (including multiplicity), and multiply by $h$ or $1/\ell$, respectively. Here $j=d$ or $n$, with the neighbour crossover convention. This follows by cross multiplication using (5.1). At finite $\tau$ the square correction (5.4) concerns **ordinary averages** only. The nonaxial result (5.3) holds also instantaneously, with cosine replacing sinc in the crossover kernel (§5G). The axial power bound above is for the plateau and ordinary averages.

4. Constants convention for §5. For a common bound for (5.1)–(5.4) take $j=\max(n,d+1,2)$ using just the distances under discussion, $a_0=|\tau|$ (zero for the static case), $L=\lceil64(j+a_0+4)\rceil$, $N=(2L+1)^2$,
\[
 B=(10^6(N+j+a_0+2))^{100(N+2)^2},\qquad A=B^2,\qquad
 \ell\ge\exp[(10A)^{10}].
\]
For finite $\tau$ also require $\ell\ge|\tau-q_*|^{-3}$ for $q_*=0,1$ whenever $\tau\ne q_*$. This handles the constant cuts with no pivot variables. The additive $O$ constants inside these brackets can all be taken to be $B^{100}$, uniformly in the field. I give loose majorants below to specify the slack in these choices. Inside the proofs “small” for a factor on the interior of a pivot region means at most $\exp(-\ell^{2/3}/10)$, after the polynomial losses specified there. No claim is made about optimal onset.

### 5B. Proof, assigning the paths

⟨1⟩1. Work in $B_L$. In §2A take $s=1/2$, $c_s<2$, $X\le2$, $D_L\le4(8\sqrt h)^L$ by counting walks, $K=4h+\sqrt{2L\ell}$. Use the boundary estimate and Duhamel with multiplier $8JT$ as in `w-congruence` step 1. Both errors are bounded by $1000(1+L\ell)^2 8^L h^{L/4-a_0}<h^{j+4}$. At any fixed field configuration write a marked row as
\[
 \bar b_j\langle x| f(\widetilde H-E_j)|o\rangle,\qquad
 f(\lambda)=\mathbf1_{\lambda=0},\quad
 \mathrm{sinc}(\sigma T\lambda),\quad\text{or}\quad\cos(\sigma T\lambda).
                                                                    \tag{5.5}
\]
For time kernels this represents the time-even part, sufficient by §1A. At each field any set of rows of diagonal mass $b$ contributes at most $N\sqrt{b\,p}$ where $p=\sum|b_j|^2$, by expanding the two amplitudes and using Cauchy–Schwarz. This works also after integration with any common nonnegative field weight, with both masses integrated. For a **field** exclusion it costs only $N$ times its diagonal mass. All masses for a site at distance $n$ are bounded by §2B, in particular $p$ integrated is at most $B h^n\ell^{n-1}$. These bounds handle every landing beyond the orders retained, including more distant axial sites.

⟨1⟩2. Let $\delta=\ell^{-A}$, $\epsilon=\ell^{-12}$. Use the piecewise linear cutoff $l(z)$ equal to one for $|z|\le\delta$, zero for $|z|\ge2\delta$. Split the disorder integral over all labels on sites other than $o,x$, with product weights $l(v_i-v_o)$ for low and $1-l(v_i-v_o)$ for high. The sum is one and the labels are common to **all marks**. On a marked row assume $|v_o-E|,|v_x-E|\le\delta^2$. The loss in diagonal mass for failure is at most $8h\delta^{-2}$ times the absolute first-mark bound by the endpoint equation. The resulting time loss is bounded by step 1. We can also truncate $|E|$ at $K=4h+\sqrt{200\log\ell}$ for the pivot integrals using §2B with the widened envelope, at loss $\le B h^n\ell^{n-1}\ell^{-20}$ in diagonal weight. For comparisons accurate to a power of $h$ below use instead a cube of radius $\ell$, with the outer and inner radii $2\ell,\ell/2$. The discarded Gaussian and energy tails then cost $\le B e^{-\ell^2/100}$ even in first marks.

⟨1⟩3. Here is the counting bound used for the labels. At fixed $E$ every high site has $|v_i-E|\ge\delta/2$, every low site $|v_i-E|\le3\delta$. Eliminate the high block by a norm convergent Neumann series, $\|D^{-1}\|\le4/\delta$. On the low sites and endpoints this leaves a matrix whose diagonal still has slope one in its own variable, other entries independent of the low variables. Expand $g$ by self-avoiding paths on this reduced matrix as in §2B. Expand the links by their walks through high sites. A term of total length $k$ has a factor $h^k$, a factor $1/(v_i-E)$ for each visit at high sites and one inverse diagonal pivot for each low interior visit. A given walk determines its segmentation by the labels. Apply subadditivity at $s'=1-1/\ell$ to the endpoint majorant. In a length-$n$ walk each high visit costs at most
\[
 H_\delta=3+2\log(2/\delta)
\]
by integrating the absolute power outside $\delta/2$ and splitting at one. Each visited low site costs $2\ell$ by peeling, conditionally on the others left over. A low site off that walk costs at most $6\delta$. The powers of $h$ cost $(eh)^n$. These estimates are valid after dropping the label weights in favour of the stated necessary conditions. Walks of length $>n$ together cost at most $\sum_{k>n}(16eh\ell/\delta)^k$ per label at fixed energy, using only the worst high denominator, and counting at most $4^k$ walks. All bounds permit the variance-two envelope of §2B.

⟨1⟩4. Keep two types of label sets.
* The low sites are the interior of a full geodesic.
* They are those of a geodesic with one internal site removed (a shortened list). A length-two straight link as well as a turn is allowed.

Indeed every length-$n$ walk in any other set either misses a low site or uses at least two high sites. Thus the loss in units $h^n\ell^{n-2}$ is bounded, even for the time kernels, by
\[
 B^3\left[\ell\delta+H_\delta^2/\ell+h^{1/2}\right]+B^3\ell^{-8}.
\]
Here and below taking a square root for a **mark** exception as in step 2 occurs separately, before using the field estimate. The factors $N,2^N,4^n,2^{N/2},10$ for row count, labels, shortest walks, variance widening and energy integral fit together inside $B$. The same reasoning bounds the total shortened mass by $B^3 H_\delta h^n\ell^{n-2}$. The ordering of a retained set is unique since geodesics increase their distance from $o$ by one at every step. For a full list we can further multiply by ramps on all off-list sites equal to zero at $|v_i-v_o|\le\epsilon$ and one at $\ge2\epsilon$, with slope bounded by $1/\epsilon$. The additional loss in the displayed units is at most $B^3(\ell\epsilon+\ell\delta+h^{1/2})+B^3\ell^{-8}$. For its own geodesic condition on the off-path variables and use the necessary off-path event $|v_i-E|\le3\epsilon$, and for any other geodesic use the unused low site. The ramps avoid paying a boundary logarithm at the full-to-shortened transition.

### 5C. Proof, the pivot integral on a retained list

⟨1⟩1. Use (5.2) also for a full list with $m=n,L_i=1$. Orient links from lower to higher index and use the convention minus the off-diagonal entry. The coefficients of the consecutive links after high elimination are
\[
 h^{L_i}\big(c_i+O(h\ell^{4A(n+2)})\big).
\]
Here $c_i=a_{i,i-1}$ on a single step and on a double step it is the sum of $a(P')/(v_y-E)$ over the one or two two-step routes $P'$ via $y$. This follows by taking shortest terms of the Neumann expansion, whose tail starting at $k$ is bounded by $2(8h/\delta)^k$. All longer links have modulus at most $\ell^{4A(n+2)}h^{D_i-D_j}$ for $i>j$, diagonal shifts at most $32h^2/\delta$. Put $c=\prod c_i$. On a shortened list omit $|c|<\ell^{-12}$, keeping the **sum** in the consecutive double link in the reduced path expansion. Its cost at fixed energy for the ordered term is at most $(2eh)^n(2\ell)^{m-1}(2\ell^{-12})^{s'}$, the other reduced walks missing low sites or of length $>n$. This restriction is on marks, so use the square root bound with the shortened mass. In an integral over the remaining high potentials $\int|c|\le2H_\delta$ on the cutoff, also for the widened density. For a full list $|c|=1$.

⟨1⟩2. Let $p_i$ be the inverse diagonal Green function after deleting endpoints and all earlier interior vertices, equivalently the pivot from eliminating later interiors first. At fixed high variables and energy the map is triangular with Jacobian one. Let $g_*$ be the product of consecutive reduced links divided by $\prod_{i<m}p_i$. Terms in $g-g_*$ miss a low site or have length $>n$. As in `s-coefficient` step 1 discard $|g-g_*|>|g_*|/2$ at cost at most three times the corresponding bound of 5B. On what remains, $\min(1,|g|)\le2\min(1,|g_*|)$. If any $|p_i|>1$ that visit costs one in place of $2\ell$. For the rest put $p_i=\pm h^{t_i}$, $t_i\ge0$. The Jacobian times $|g_*|$ is $h^n\ell^{m-1}$ times the modulus of the consecutive coefficient product. Using the cap one instead for $\sum t_i>n+1$ bounds that tail in these units by $B h^{1/2}$ after integration, since its integrand is bounded by $e^{-\ell(\sum t_i-n)}$ (slice volume $u^{m-2}/(m-2)!$ if there are pivots).

⟨1⟩3. On $0\le\sum t_i\le n+1$ remove strips where any nonconstant defining linear form in (5.2), or any difference of two $B_{ki}$ at fixed $i$, has absolute value $\le\ell^{-1/3}$. Use the strip also at $q=\tau$ for a finite window. Distinct indices $k$ have distinct forms since $2S_k+t_k=S_k+S_{k-1}+L_k$. A strip costs at most $2(n+1)^{m-2}\ell^{-1/3}$ by slicing on an integer coefficient of modulus at least one. Restrict $\ell^{-2}\le |r|\le\ell^2$, costing $4\ell^{-2}$ in the integral of $(1+r^2)^{-1}$. Combined with step 2 the losses of diagonal mass on a list, divided by $h^n\ell^{m-1}$, are bounded by
\[
 B^6(1+H_\delta)(1+\sqrt{200\log\ell})\,\ell^{-1/3}.                   \tag{5.6}
\]
For a full list drop $H_\delta$. This uses the compact energy cutoff, and includes the negligible unused-site and earlier mark exclusions. In dimension zero skip the strips and use the actual value of $q$.

⟨1⟩4. I detail the power counting because a long edge of a bent path **can** have the same hopping degree as the segment it skips. Eliminate interior sites in descending index, leaving the right endpoint free. Among vertices strictly to the left of the current pivot $p_j$, a correction to a link $(a,b)$, $a\le b<j$, after dividing by $h^{D_b-D_a}$, has extra power at least $2L_j-t_j$. This follows by multiplying the two links to $j$ and dividing by $p_j$. Thus as long as these powers are positive the initial bounds persist, and consecutive coefficients change by less than a small factor in relative modulus and phase. If there is a rightmost $t_j>2L_j$, reconstruction at $j-1$ requires the term $|c_j+o(1)|^2 h^{2L_j-t_j}$ in its diagonal. All later updates at $j-1$ are small. Its own pivot has modulus at most one. For $j=1$ the other endpoint term there is $|g|r$, small on $G>0$ with the retained comparison to $g_*$. Thus the potential is outside the cutoff or its density is exponentially suppressed. On $G<0$ off the strip the Jacobian with the cap one already gives $e^{-\ell^{2/3}}$.

⟨2⟩1. When all the overshoot powers are positive, the right-end link to $k$ after eliminating sites $>k$ has leading exponent $G-S_k$. Its consecutive product uses the factors $c_{k+1},\dots,c_m$ and the signs of $p_{k+1},\dots,p_{m-1}$. Indeed substitution expands in increasing chains to the right endpoint, and skipping an index $j$ loses at least the factor $h^{t_j}$. The triangular inverse coefficient from $k$ forward to $i\ge k$ likewise has exponent $S_i-S_k$, dividing by the pivots of arrivals, and leading coefficient the consecutive product with signs. These assertions follow by induction in the scalar substitution, or by multiplying the unit triangular inverse as a finite geometric sum. Every retained nonconsecutive alternative loses at least $h^{\ell^{-1/3}}$. In particular $g=h^G c\,\prod\mathrm{sgn}(p_i)$ times $1+$ a small complex error. This automatic good comparison on the interior justifies filling back the former bad-$g$ exclusion there.

⟨2⟩2. The left response at $i$ has exponent $S_i$ by forward substitution from zero. A right injection at $k\le i$ has exponent $G-S_k-t_k+S_i-S_k=B_{ki}$. Conjugate links when traversing in the reverse direction, leaving the modulus of each leading coefficient unchanged. The largest term on the right is unique off the tie strips. If any response grows, the $r$ integral is negligible since, for complex columns $a,b$,
\[
 \int\frac{dr}{1+r^2+\|a+rb\|^2}
 \le\pi(1+\|a\|^2+\|b\|^2)^{-1/2}
\]
by completing the square and Cauchy–Schwarz. It suffices to keep the growing coordinate. In the interior all responses decay, and the high block adds at most $16h/\delta$ times the retained vector norm. Both endpoint shifts decay, the right one by squaring each updated right link and dividing by its pivot, using $B_{ii}>0$ and $t_i>0$. Also $|g|\|G_c\|$ is small. The reduced inverse factors as a unit triangular inverse times the diagonal inverse pivots times the adjoint, so each scaled term has exponent $G+S_i+S_j-2S_k-t_k=B_{ki}+S_j$ for $k\le\min(i,j)$. Reattach the high block by the block inverse with factors $16h/\delta$ and $4/\delta$.

⟨2⟩3. For explicit control of the preceding small errors one may start the coefficient bound (including reciprocal consecutive coefficients) at $\ell^{8A(n+2)}$, iterate $b\mapsto 4b^2$ at most $n$ times for trailing updates, then take at most $2^n$ products of length $\le2n+2$ for the chains and inverse. The margin factors remain at most $\ell^{AB}\exp(-\ell^{2/3})$ even including $\ell^{12}$ for a reciprocal and the high block factors. In particular a dominant term of negative exponent has modulus at least $\exp(\ell^{2/3}/2)$ on the retained strips' complement. These estimates also control the relative errors after division by leading coefficients. All reconstructed low and endpoint diagonals differ from $E$ by at most $\exp(-\ell^{2/3}/2)$ in the interior. Consequently the low ramps are one. Replace $v_o$ by $E$ in the high ramps with error at most $N\delta^{-1}\exp(-\ell^{2/3}/2)$, extending by zero outside the high region. The same holds for the additional full-list ramps. The Gaussian factors on the list can be replaced by $\rho(E)^{m+1}$ using $|\rho'|\le1$ on the compact energy interval. Also $1/(1+r^2+\|w_o+er w_x\|^2)$ can be replaced by $1/(1+r^2)$ with small relative error. Thus the interior has no additional unaccounted restriction from the original disorder labels.

⟨1⟩5. For time observations use the rephased exact pencil at $E+|g|z$, with $W=(w_o,e w_x)$,
\[
 \begin{pmatrix}r&-1\\-1&1/r\end{pmatrix}-zI
      - zW^*(I-|g|zG_c)^{-1}W .
\]
This follows by subtracting the resolvent at $E$. Resolvent expansion on $|z|\le4\ell^2+4$ gives determinant error $\le e^{-\ell^{2/3}/3}$ from $z(z-r-1/r)$, including for $r$ extended to disks of radius $\ell^{-6}/100$. The adjoint here is of the fixed $W$, independent of $r$. On circles of radius $e^{-\ell^{2/3}/7}$ around $r+1/r$ the unperturbed determinant dominates, giving one simple companion by Rouché, real for real $r$. The first two derivative errors cost at most $10^5\ell^{12}$ times this radius by Cauchy. By projecting the endpoint equation onto the two separated unperturbed directions, the normalised states are within a small error up to phase of $(1,r)$ and $(r,-1)$ normalised, since the cavity part is $(I-|g|zG_c)^{-1}W$ times the endpoint part. Thus $b_{j'}/b_j=-1+$ a small error, and the sum of absolute remaining marks is small by completeness on both endpoints. In (5.5) divide by $|b_j|^2$ to obtain $1-f(|g|z(r))$ to small error ($1/|b_j|\le4\ell^2$).

⟨2⟩1. For $q>\tau$ the row is negligible, for $q<\tau$ the sinc term is negligible, by $\sigma T |g|=h^{q-\tau}|c|(1+o(1))$. For cosine on the fast side the second derivative has modulus at least $\ell^{-6}$ and constant sign on each sign interval. With $b=\sigma T|g|$, remove $|z'|\le\ell^{-3}/\sqrt b$ at length cost $2\ell^3/\sqrt b$, and integrate by parts on the two monotone outer intervals for a total bound $20\ell^3/\sqrt b$ per sign including the removed part, since the weight $(1+r^2)^{-1}$ has variation at most one there. This uses the **true** splitting. No fast phase is replaced pointwise. When there are no pivots and $q=\tau$ use the actual limiting factor $1-f$ in the $r$ integral, by $|c|\le4/\delta$ and the small absolute phase error. For a single step this is exactly the elementary bond coefficient (the dwell expansion argument of §1B also shows that the other terms are $O(h^2)$ for fixed $a$). Integrating the two-level transition probability of §1B gives the form of `l-axial` (c) by `f-expansion` (3). For a doubled step and the ordinary window it gives $H$.

⟨1⟩6. Sum the pivot signs, integrate $dr/(1+r^2)$, and use (5.6) with 5B step 1. For a full list the ramps cost at most $4N\epsilon$ in the limiting high integral. This gives (5.1), since (5.2) for the all-one list is the dictionary pivot polytope, identified by `l-volume` (a) entirely on the real **bare path**. The square leading result follows by counting its four minimal sites. For a shortened list the contribution, divided by $h^n\ell^{n-2}$, is
\[
 2^{n-2}\pi W_{n,s}(\tau)
 \int \rho(E)^n\, dE\ \mathbb E_{\rm high}
   \left[ |c|\prod_{y\ {\rm high}}(1-l(v_y-E))\right]
\]
up to $B^{12}\ell^{-1/10}$, with the crossover convention. Here the expectation is over the original independent variables on the high set. The size of the error follows since the square root of (5.6) times the square root of $B^3H_\delta$ and $N$ fits this bound. This integral separately can grow like $\log\ell$. Only its **difference** will be used. The full-list leading estimate alone has insufficient precision to take this difference.


### 5D. Proof, comparison on full paths

⟨1⟩1. A useful time-uniform estimate. For self-adjoint $A_1,A_2$ with $X^* A_1 X=A_2$,
\[
 \|f(A_1)X-X f(A_2)\|\le4N\|X^{-*}-X\|                               \tag{5.7}
\]
for the first two functions in (5.5). In the two eigenbases the entry on the left before taking the norm is the corresponding entry of $X^{-*}-X$ multiplied by
$\mu[f(\lambda)-f(\mu)]/(\lambda-\mu)$, by $A_1X=X^{-*}A_2$. Set the factor zero at equality. It is bounded by four by splitting at $|\lambda-\mu|=|\mu|/2$ and using $|t\,\mathrm{sinc}'(t)|\le2$. The indicator at zero satisfies the same bound directly. This proves (5.7), including the entrywise version for selected columns. **Cosine has no such bound.**

⟨1⟩2. On a full list gauge all path links to one. At fixed $E$ first eliminate the other sites with the lower triangular block $Z=-D^{-1}C$ for the matrix with lower off-diagonal block $C$. Tridiagonalise the path part $K$ by subtracting $c_j=K_{ij}/K_{i,i+1}$ times column $i+1$ from column $j>i+1$ and doing the adjoint row operations, in increasing order of $i$. Scale by $D'_0=1$, $D'_{i+1}=-h/(\overline{D'_i}K_{i,i+1})$. With $T$ the product of path transformations and $X=\left(\begin{smallmatrix}T&0\\ ZT&I\end{smallmatrix}\right)$ we get
\[
 X^*(\widetilde H-E)X=(H_{\rm path}(w)-E)\oplus D .                    \tag{5.8}
\]
Here and in this comparison $H_{\rm path}$ is in $\sigma$ units. The endpoint rows of $T$ are $e_0^*$ and $D'_n e_n^*$. Each $w_i$ has slope $|D'_i|^2$ in $v_i$, otherwise depending only on earlier path variables, because a finished column only uses earlier columns and its scaling uses only the preceding row. The same holds for the last diagonal solved from the determinant.

⟨2⟩1. For a bent full list, work first with $|v_i-E|\le 5\delta$ on the path, $|v_y-E|\ge\epsilon/2$ off it. In this paragraph the power $\ell^B$ suffices for all coefficient bounds since only $\epsilon$, not $\delta$, is inverted in Schur elimination. After division by $h^{b-a}$ for $a<b$, long links have bound $\ell^{40(n+2)}$, nearest links differ from $-1$ by at most $h^2\ell^{40(n+2)}$, diagonal shifts by that same bound before division. Indeed bypasses of one step have length at least three. In the trailing block $a\le b$, $a\ge i+1$, the correction is
\[
 -c_b K_{a,i+1}-\bar c_a K_{i+1,b}+\bar c_a c_b K_{i+1,i+1},\quad c_{i+1}=0 .
\]
When $a>i+1$ the power left after division is at least two, and when $a=i+1$ there is a diagonal factor at most $6\delta$. Thus after each step one can bound the long coefficients, relative nearest errors divided by $\delta+h^2$, and diagonal shifts divided by $h^2$ by iterating $b\mapsto100 b^3$ from $\ell^{40(n+2)}$. In particular the nearest denominators exceed $h/2$. The scaling obeys $|D'_i-1|\le \ell^{B/4}(\delta+h^2)$ by multiplying at most $n$ near-one factors or inverse conjugates. Including $\|Z\|\le16h/\epsilon$, the bounds become
\[
 \|X-I\|\le\ell^{B/2}(\delta+h),\quad |w_i-v_i|\le\ell^{B/2}(\delta^2+h^2).
\]
The root $w_0$ has error only $\ell^{B/2}h^2$. The same bounds apply inversely on $|w_i-E|\le4\delta$ by solving successively and bracketing each target by $v_i-E=\pm5\delta$.

⟨2⟩2. For the comparison insert endpoint ramps in $|v_o-E|,|v_x-E|$ with inner radius $\delta$ and outer $2\delta$. This changes only the endpoint exception of 5B step 2. Compare with the **same functions** of bare variables, including the low and off-list ramps of 5B, and the same sea. If one product is nonzero then its path deviations are at most $4\delta$. For the forward and reverse comparison one can use the preceding estimates on the union of supports, by extending to $6\delta$ if necessary (replace $6\delta$ in the induction by $7\delta$). The discrepancy of the products is at most $\ell^B(\delta+h)$ by their Lipschitz constants. At large cube boundaries discard both outer annuli using the bounds of 5B step 2, or work on $|E|\le\ell$ and use the path restrictions there.

⟨1⟩3. For the marked rows integrate the last diagonal first with $dv_n=dE/|u_j(x)|^2$ as in §2A. At each energy change all earlier variables by (5.8). If $v$ is a normalised bare nullvector extended by zero, $u_j=Xv/\|Xv\|$ up to phase. The factor $\bar b_j/|u_j(x)|^2=u_j(o)/u_j(x)$ therefore changes by exactly $1/D'_n$ relative to the bare first mark. In particular this comparison requires **no lower bound** on the last coordinate. The inverse Jacobian and the product density ratio including the solved last variable differ from one by at most $\ell^B(\delta+h)$ by the slope and shift bounds and $|\log\rho(v)-\log\rho(w)|\le2\ell|v-w|$ on this cube. Equation (5.7) and the near identity of $X$ bound the remaining matrix element discrepancy by $20N\ell^{B/2}(\delta+h)$. Integrate against the absolute bare first-mark bound of §2B, at most $B h^n\ell^n$. The comparison error in units $h^n\ell^{n-2}$ is $\le B^3\ell^{B+2}(\delta+h)$ apart from the stated truncation errors. The bare answer with the common ramps has no field dependence. This proves the required cancellation for the full labels, without computing their larger field-independent corrections.

⟨1⟩4. In the shortened expression the straight double links cancel exactly in the difference. On a turn the two transports have ratio $e^{\pm i\phi}$ by filling the plaquette. For real detunings the two choices give the same modulus. The difference is bounded by $2/\max(|u|,|v|)$ by subtracting after aligning the larger term. For the crossover multiply this bound by four since $H$ is 4-Lipschitz by the derivative estimate of step 1. Removing the high ramps in the difference therefore costs $\le1000N\delta(1+|\log\delta|)$ after energy integration, by splitting each denominator at $2\delta$ and one and integrating on the two triangles. This proves (5.3).

⟨1⟩5. The coefficient is genuinely field dependent. After the energy integral the weight in $I_n$ is a positive constant times
$\exp(-(u^2+v^2-(u+v)^2/(n+2))/2)$. At fixed absolute values equal signs have strictly greater weight. Hence $I_n(\pi)<0$ by exchanging the two moduli for the two sign choices. As a function of $c_0=\cos\phi$ the integral is strictly concave by the square root of the affine squared modulus. Near $c_0=1$ the derivative from the opposite-sign quadrant tends to $-\infty$ by monotone convergence already on $1<|u|,|v|<2$ (the limiting singularity is $1/||u|-|v||$). The positive derivative on the same-sign quadrant is bounded there and integrable globally by $2/\max(|u|,|v|)$ for $c_0\ge1/2$. Thus the difference is positive near zero field and has precisely one further root in $-1<c_0<1$. This argument concerns $I_n$, not its crossover replacement. For (5.2) with the long link internal, $B_{ss}=G-S_{s-1}-2>0$. With it last, $G=S_{m-1}+2$. For $m>1$ this gives $q>1$. For any $\tau>1$ choose $S_i=i\eta$ before $s$ and $1+i\eta$ from $s$ onwards, with $0<\eta<\min(1,\tau-1)/(2m)$. Then $B_{ki}=G+S_i-S_k-S_{k-1}-L_k>0$ and all other inequalities hold strictly, giving positive volume. At $m=1$ the splitting is concentrated at the threshold in exponent, the reason for the crossover.

### 5E. Proof, a stronger comparison on an axis

The needed scale here is one **power** beyond leading accuracy. A worst-case inverse norm cutoff in the preceding proof would not suffice.

⟨1⟩1. For a straight axis use (5.8) at fixed $E$ without labels. Gauge path links and all links attaching to the sea real positive in $A$. Each sea site has at most one path neighbour. Write
\[
 P=\prod_{\rm sea}\max(1,|v_y-E|^{-1}),\qquad \mathbb E_{\rm sea}P^{.99}\le201^N .
\]
At either field discard $P>h^{-1.05}$ at a first-mark cost $\le B^3 h^n\ell^n(h^{1.0395}+h^2\ell^2)$. Indeed condition on all the sea variables for the unique shortest route in §2B and use Markov's inequality. Other routes cost at least two further hops by parity. Widening the density to integrate $E$ preserves the moment bound. Use the $\ell$ cubes of 5B and allow their outer annuli as there. This is a mark restriction and is estimated in **absolute first marks**, requiring no square root.

⟨1⟩2. On the retained set the determinant of $D$ divided by the product of its diagonal entries differs from one by at most $N!h^2P$. In its permutation expansion a nonidentity term moves at least two vertices, and each reciprocal occurs at most once. In the cofactor for $D^{-1}_{ab}$ there is an open path from one index to the other, together with disjoint cycles. Thus off the diagonal the bound is $2N! h^{\mathrm{dist}(a,b)}P$ (distance inside the sea), and on the diagonal the difference from $1/(v_a-E)$ is at most $4N!h^2P^2$ using the determinant bound. In particular
\[
 \|Z\|\le B hP,\qquad
 \|Z_\phi-Z_0\|\le B(h^2P+h^3P^2).
\]
All Schur corrections after division by $h^{|i-j|}$ on the path are bounded by $B h^2P$, since any bypass costs two additional edges and a diagonal sea inverse is bounded by $2N!P$. The induction in 5D now uses the linear envelope $e\mapsto40(2\ell+1)e$ from `w-congruence` (6), starting at $B h^2P$, valid since the coefficient is below $1/2$ throughout and the diagonals are bounded by $4\ell+1$. Thus $\|T-I\|$, the changes in the path variables, and the Jacobian, density and first-mark ratio errors of 5D are all at most $\ell^{B/4}h^2P$. These estimates include the inverse on the inner cube by the same bracketing. At fixed $E,w$ the two physical fields now have a common bare path. Integration is against its absolute first marks times the **independent** sea density.

⟨1⟩3. Compare the sea blocks by $R^*D_\phi R=D_0$ with
$\|R-I\|\le B^3(h\sqrt P+h^2P)$. Here is a construction. Eliminate all sites but the smallest absolute diagonal in decreasing order of absolute diagonal. For every site eliminated $1/|v_y-E|\le\sqrt P$ when $|v_y-E|\le1$ because another reciprocal is at least as large. On any principal subset the same determinant estimate applies. The scalar pivot divided by its original signed diagonal therefore differs from one by at most $4N!h^2P$. The uneliminated off-diagonals stay bounded by $2h$ since each correction is at most $8h^2\sqrt P$ and $8Nh\sqrt P<1$. All unit triangular elimination multipliers cost at most $4h\sqrt P$. The final signed pivot too obeys the determinant-ratio estimate, even when that diagonal is very small. Match the two diagonal forms by the positive square roots of their pivot ratios, then undo the second elimination. Multiplying the stated bounds gives the displayed estimate and deals with an empty or one-site sea as well.

⟨1⟩4. Write $X_i$ for (5.8) at the two fields. The congruence $Y=X_\phi(I\oplus R)X_0^{-1}$ between the physical matrices differs from identity by at most
\[
 \ell^{B/2}\big(h\sqrt P+h^2P+h^2P^{3/2}+h^3P^2\big).                  \tag{5.9}
\]
Indeed its lower left block is $Z_\phi T_\phi T_0^{-1}-RZ_0$, so one uses the **difference** bound of step 2 as well as $\|R-I\|\|Z_0\|$. All terms are small in norm on the retained set. Apply (5.7), at cost $20N$ times (5.9) for the matrix element. The last three terms integrate to at most $3\cdot201^N h^{1.4}$ before the $\ell$ factor by truncating powers at $h^{-1.05}$. The first integrates over $P>h^{-.1}$ to at most $201^N h^{1.049}$.

⟨1⟩5. For $P\le h^{-.1}$ exclude also any sea diagonal within $h^{.1}$ of a bare path diagonal $w_i-E$ (compare the two shifted diagonals). Its conditional probability at fixed $E,w$ is at most $2N^2h^{.1}$. On it (5.9) costs at most $4\ell^{B/2}h^{.95}$, gaining the required power after integration. Off it every physical eigenvector is either within $16h^{.9}$ in norm of the path subspace or within $16h^{.9}$ of the sea subspace. Indeed its eigenvalue is within $4h$ of a physical diagonal by the maximal coordinate equation, and the opposite diagonal block, shifted by that eigenvalue, has inverse norm at most $2h^{-.1}$ by separation and the hopping norm. Use the equation in the opposite block.

⟨2⟩1. Compare now with the bare matrix separately in each field. In (5.7) take a bare path eigenvector on the right, and project the output to the path. On such input $X_i^{-*}-X_i$ has path part bounded by $4\ell^{B/4}h^2P$ and sea part bounded by $2BhP$, by the triangular formula. For each physical eigenvector either its inner product with the sea part or its output projection gains $16h^{.9}$, by the dichotomy just proved. Sum the entrywise estimate of (5.7) over at most $N^2$ pairs. To remove the factor $X_i$ on the input side, the path-to-sea block of $f(\widetilde H-E)$ or its adjoint has norm $\le16Nh^{.9}$ by the same eigenvector estimate. The remaining factors on path coordinates differ from identity by $\ell^{B/4}h^2P$. This gives a bound $\ell^{B/2}h^{1.8}$ per comparison.

⟨1⟩6. Including density errors and §2B the result is bounded by
$B^{10}\ell^{B+n}h^{n+1.0395}+B^{10}e^{-\ell^2/100}\le h^{n+1.01}$,
which proves the axial assertion. The escape differences from the four nearest sites therefore disappear at the scale in (5.4). The next distance shell outside the square consists of four more axial sites and $b_d$ sites equivalent to $(d,1)$. For the latter the shortened turning lists have exactly one double step at each possible $s=1,\ldots,d$ (put the vertical step before or after its horizontal partner). The two orders have already been counted together. Sites at distances $\ge d+2$ cost at most $NB^2 h^{d+2}\ell^{d+1}$ after the patch reduction by the geometric bound of §2B. This proves (5.4), including the different count for $d=1$.


### 5F. A different first field term at fixed hopping time (PROVED)

For clarity about the zero of the cut-volume correction at early times, there is a separate **instantaneous** statement at fixed $a=Jt>0$. It includes the axial sites. In the following formulas one can integrate the coefficient from $0$ to $a$ and divide by $a$ for an ordinary window. Put
\[
 b(x)=
 \begin{cases}
 n+1 & x\ \text{nonaxial},\\
 n+2 & x\ \text{axial},\ x\ne o ,
 \end{cases}
 \quad b({\rm out})=d+2,\qquad k=b+1 .
\]
Then $\Delta p_t(x)=h^b[A_x(a,\phi)+O(h)]$, and with $b=b({\rm out})$ the same formula holds for escape with $A_{\rm out}$. Here is an absolutely convergent coefficient and its first Taylor term. Unlike (5.3), the coefficient uses residence times.

⟨1⟩1. Sum ordered ket and bra walks from $o$ to the same specified landing (all allowed landings for escape), total length $m$, union **exactly $k$ sites**. Let $c$ be the number of sites common to the walks. Denote the two visit counts by $p_i,q_i$ including endpoints. A site visited by only one walk must have count one on that walk, or its contribution to this coefficient is zero. Use the weight
\[
 i^{m_1}(-i)^{m_2}\,[a(P)\overline{a(P')}-1]\ a^{m-b}\,
 \frac{(2\pi)^{b/2}}{\sqrt k}\,
 \Pr\{\text{specified signs}\}
 \ \frac{\prod_{i\ {\rm common}}\binom{p_i+q_i-2}{p_i-1}}
                 {(m-b)!}.                                          \tag{5.10}
\]
The sign probability refers to a standard Gaussian on the hyperplane of $k$ coordinates summing to zero, positive on ket-only sites and negative on bra-only sites. There is no restriction on common coordinates. A deterministic integral over this Gaussian cone suffices. Terms with transport one can be omitted. This defines $A$. For example put
\[
 p_\pm(k)=\tfrac14\pm\frac{\arcsin(1/(k-1))}{2\pi},\quad
 G_k=(2\pi)^{(k-1)/2}/\sqrt k .
\]
The initial Taylor terms of $A$ at zero are
\[
 \begin{array}{ll}
 \text{nonaxial} &2|\mathcal T_x|(\cos\phi-1)G_{n+2}\,p_+(n+2)\,a^{n-1}/(n-1)!,\\
 \text{axial} &-4n(\cos\phi-1)G_{n+3}\,p_-(n+3)\,a^n/n!,\\
 \text{escape} &2d(\cos\phi-1)G_{d+3}
       [b_d p_+(d+3)-8p_-(d+3)]\,a^d/d! .
 \end{array}                                                         \tag{5.11}
\]
The next powers are at least two higher. The return is minus escape at $d=1$. None of these initial coefficients vanishes for nonzero flux. For $d=1$, $p_+(4)<1/3$ and $p_-(4)>1/6$ since $\arcsin(1/3)<\pi/6$. For $d>1$ the two probabilities are strictly ordered. This also proves field sensitivity at a generic fixed time, without excluding isolated zeros.

⟨1⟩2. **Minimal support.** On a tree the two transports agree. Any support from $o$ to $x$ has at least one vertex on each distance layer $0,\ldots,n$. With just $n+1$ vertices it is a path since edges join consecutive layers. With $n+2$ a cycle requires a doubled internal layer, joined on both sides to its two surrounding unique neighbours. This gives a turning geodesic around a unit square (two different common neighbours at distance two), impossible for an axial landing. For the square count the distance-$d$ axial sites and distance-$(d+1)$ nonaxial sites as in 5E. This proves the claimed lower support sizes. At the smallest total hopping length for a nonaxial field term both walks are geodesics differing at the doubled layer. For an axial field term the smallest possible total is $2n+2$, because lengths have the same parity and the geodesic is unique. The longer path must bypass one axial bond by two off-axis sites. Indeed a backtrack carries no phase, and a simple walk with two extra steps must go one row aside, advance horizontally, then come back. The union-size constraint allows exactly one horizontal advance off the axis, on either side at each bond. These pairs give $2n$ choices before exchanging walks. At shortest order all visits on each walk are single, so the two unmatched signs in the nonaxial case are opposite, and in the axial case the same. Their normalised correlation is $-1/(k-1)$ by orthogonal projection of independent Gaussians. The angular wedge in the two-dimensional normal representation gives probability $1/4+\arcsin(\mathrm{correlation})/(2\pi)$ for two positive signs. This proves (5.11) from (5.10), including the minus sign from the two extra hops.

⟨1⟩3. **Face and error.** Use dwell variables in hopping units with total $a$ on each walk. Eliminate a shared root dwell sum on each side. At each visited coordinate the volume density in its dwell sum $x$ is $x^{p-1}/(p-1)!$ by cutting a simplex (one for a single visit). Use all nonroot differences $z_i$ and put $z_o=-\sum_{i\ne o}z_i$. For a common site write the two sums as $l_i+(z_i)_+,l_i+(-z_i)_+$, and for an unmatched site set $l_i=0$ and impose its sign. The linear Jacobian is one in absolute value on each orthant. The $l_i$ lie on a common simplex of total $a-\sum (z_i)_+$, with the root eliminated. The Gaussian factor is $\exp(-\sum z_i^2/(2h^2))$. Scale $z_i=hZ_i$ and let $h\downarrow0$. At an unmatched site higher counts kill the limit, and at common sites the simplex integral gives the binomial product in (5.10) by repeated integration of monomials. Its degree including the simplex volume is $m-b$. The Gram determinant for the $k-1$ nonroot difference coordinates is $k$, giving precisely the stated Gaussian normalisation.

⟨2⟩1. Here are explicit bounds also justifying the coefficient sum. For union $k$ and fixed $b=k-1$, choose one dwell per nonroot site, on whichever branch contains it. Integrate in these $b$ variables first after eliminating one root dwell per branch, extending to the full lines in the Gaussian factors. On summing lengths at fixed $m$ the remaining simplex volumes are bounded by $(b+1)(2a)^{m-b}/(m-b)!$, by splitting the $b$ chosen variables between the two branches. Thus an upper bound on the absolute coefficient of order $m$ is $2\cdot4^m(2\pi)^{b/2}(b+1)(2a)^{m-b}/(m-b)!$. For larger supports use just $b+1$ chosen variables, giving total error at most
$2\cdot4^{b+1}(2\pi)^{(b+1)/2}(b+2)e^{8a}h^{b+1}$.
These bounds also apply after summing landings.

⟨2⟩2. For exactly $k$ sites compare the common simplex at $z$ with that at zero by scaling it to unit total. The integrand including its volume factor is a product of $m-b$ linear factors divided by the dwell factorials, times the unit simplex measure. On $\sum (z_i)_+\le a$ each factor lies in $[0,a]$ and changes by at most $2\sum |z_i|$. The resulting error after the Gaussian integral is at most
\[
 h^{b+1} G_k\, 2k(m-b)a^{m-b-1}
 \big/\left((c-1)!\prod_{p_i>0}(p_i-1)!\prod_{q_i>0}(q_i-1)!\right)
\]
per walk pair before the transport difference. This also covers the missing domain $\sum(z_i)_+>a$ since $m-b\ge1$ for every contributing pair by step 2. The Gaussian first absolute moments on the hyperplane are at most one. The factorial arguments in the denominator sum to $m-b$ and number at most $2k+1$, so their reciprocal product is at most $(2k+1)^{m-b}/(m-b)!$. Multiplying by $2(m+1)4^m$ and summing $m\ge b+1$ gives an explicit convergent bound on the $O(h)$ in the brackets, uniform for $0<a\le a_{\max}$ after using $a_{\max}$ there. This also permits integration down to zero. The order of limits in (5.11) is first $h\downarrow0$ at fixed $a$, then small $a$.


### 5G. Instantaneous nonaxial correction (PROVED)

Equation (5.3) holds also for the **instantaneous** $p_T(x)$, with $\cos$ replacing $\mathrm{sinc}$ in $H$ at $n=2,\tau=1$. The same constants convention applies. This is a second argument for the full labels. It does not improve the axial instantaneous error by a power of $h$.

⟨1⟩1. On the shortened labels use 5B–5C with cosine. For the only unsmoothed crossover the integral difference is convergent even without the ramps. In fact
\[
 |H_{\cos}(z)-z|\le 100\sqrt z\quad(z\ge0).
\]
For $z\ge1$ substitute $r\mapsto1/r$ on $|r|>1$, leaving the two half intervals of length one. There $|(r+1/r)''|\ge2$. Split at $|1-r^{-2}|=z^{-1/2}$ and integrate by parts on the monotone fast part as in 5C. For $z<1$ use the trivial bound $z$. The difference of the two linear terms is bounded by $2/\max(|u|,|v|)$ as before. The two remainders are bounded by $200(|u|^{-1/2}+|v|^{-1/2})$, costing at most $10^4 N\sqrt\delta$ when removing the high ramps. This completes the shortened calculation.

⟨1⟩2. **Why the full labels can still be compared.** Use the exact congruence and the first-mark change of measure of 5D steps 2–3, *without* (5.7). All density and ramp errors there used only $|f|\le1$. Thus it suffices to compare the two remaining matrix elements at common $E$, bare potentials and sea, integrated against the **bare** conjugated first mark and common bare ramps. The endpoint ramps of 5D may be included. I show that each is within $B^{30} h^n\ell^{n-2-1/5}$ in this integral of the bare cosine matrix element. The argument retains up to one exceptional condition in the shape of the bare path. Losing one whole logarithm by discarding all such conditions would remove the desired precision.

⟨2⟩1. Use real bare coordinates $u_0=1$, $u_j=\pm\exp s_j$ for $1\le j\le n$, $r=u_n$, $s_0=0$, not normalised. The bare equations are $w_i-E=h\sum_{j\sim i}u_j/u_i$ on the chain. For fixed $E$ the Jacobian of $w_0,\dots,w_{n-1}$ in $s_1,\dots,s_n$ is $h^n|r|$ in modulus by triangularity. The first-mark density after the last-site average is therefore $h^n\mathrm{sgn}(r)\prod_{i=0}^n\rho(w_i)$ per sign sheet, in $dE\,ds_1\cdots ds_n$, times the sea law. This is also obtained by dividing `g-path` (1) by the marked product $r/\sum_i u_i^2$. The support has all $|w_i-E|\le4\delta$ and sea distances $\ge\epsilon/2$. Cut $|E|\le4h+\sqrt{200\log\ell}$ by the widened first-mark estimate in §2B. It costs $\le B^2 h^n\ell^{n-20}$.

⟨2⟩2. Keep $|s_n|\le20\log\ell$, $s_j\le20\log\ell$ for $j<n$. On failure the bare endpoint product is $\le\ell^{-20}$ by $|r|/\sum u_i^2\le\min(|r|,|r|^{-1},1/(2|u_j|))$. To see why this also suffices for first-mark rows, their **diagonal** mass is at most $\ell^{-20}$ times the absolute first-mark mass. Under the physical change it remains bounded by twice that using 5D, and the same product cutoff implies a physical cutoff twice as large. Apply 5B step 1 with the total mass bound for each of the bare and physical models. The small density replacement errors can be put back before this estimate. The resulting loss is at most $B^4 h^n\ell^{n-9}$.

⟨2⟩3. Also keep every increment $d_j=s_j-s_{j-1}$ in $[-\ell+(A/2)\log\ell,\ell-(A/2)\log\ell]$. To verify the loss, an offending ratio gives a term of magnitude $>\sqrt\delta$ in a diagonal equation. This is impossible at an endpoint and otherwise requires cancellation by the other term at that site to within $4\delta$. Pair these two increments, a negative one followed by a positive one, so different pairs are disjoint. In magnitudes $x=h e^{-d_i},y=h e^{d_{i+1}}$ the region $\max(x,y)>\sqrt\delta, |x-y|\le4\delta$ has log area at most $64\sqrt\delta$ by integrating $dx\,dy/(xy)$ first in the smaller variable. Each unpaired increment has length allowance $2\ell$. The increment Jacobian is one. Thus even in absolute first marks the loss is $\le B^4 h^n\ell^n\sqrt\delta$.

⟨1⟩3. **Geometry with at most one exceptional constraint.** In this proof set $M_0=10^9$, $L_0=\log\ell$. Treat $r$ as the last variable and set $s_n=0$ only when defining the following edge scores $c_i=s_{i-1}+s_i$ for $1\le i\le n$. Put
\[
 m_0=\min c_i,\qquad R_*=h^{-1}e^{-m_0},\quad
 I=\{i:c_i\le m_0+M_0L_0\},\quad
 J_0=\{0,n\}\cup\{0<j<n:s_j\ge-M_0L_0\}.
\]
Thus $R_*$ is a time scale independent of the last coordinate. In particular $R_*\ge h^{-1}\ell^{-20}$ using the first edge. Discard intersections of any two linearly independent strips of width $2M_0L_0$ centred on $s_j=0$ or $c_i-c_k=0$ in the $n-1$ internal variables. A nonzero integer two-row minor has modulus at least one, so each costs volume at most $(2M_0 L_0)^2(2n\ell)^{n-3}$ if $n\ge3$. There are at most $(n+1)^4$ pairs, $s_n$ has length at most $40L_0$, and energy length is at most $2(4h+\sqrt{200L_0})$. The resulting first-mark loss is $\le B^6h^n\ell^{n-3}(1+L_0)^4$. No such pair exists at $n=2$.

⟨2⟩1. At $n\ge3$ the edge vectors in the internal variables are distinct binary vectors. Three are never collinear, since comparing any coordinate where two differ fixes a binary affine combination to one endpoint. Hence $|I|\le2$, and at most one interior vertex belongs to $J_0$. If two edges and one interior vertex $j$ are retained, their difference must be parallel to the $j$ coordinate. The only possible supports are the first two edges with $j=2$ or the last two with $j=n-2$, by comparing their internal endpoint sets. In particular all edges in $I$ induce **the same bipartition of $J_0$** into a nonempty left and right part. At $n=2$ the scores coincide. The same bipartition property holds unless the middle vertex is retained. That last case will be treated separately.

⟨2⟩2. Define
\[
 C+D/r=R_*^{-1}\sum_{i\in I}(h u_{i-1}u_i)^{-1}.
\]
The signed coefficients are independent of $r$, $|C|,|D|\le2$. At least one individual term has coefficient of modulus one. Discard $|C|+|D|<\ell^{-1000}$. This requires two nonterminal terms of opposite sign with $|c_i-c_j|\le2\ell^{-1000}$, so slicing one coordinate costs at most $4\ell^{-1000}(2n\ell)^{n-2}$ per pair. This contributes at most $B^6 h^n\ell^{n-900}$ with all other integrations. At $n=2$ the terminal term is present, so there is no such exclusion.

⟨1⟩4. **Relative spectral control, including derivatives.** Let $P$ be the orthogonal projection off the bare nullvector $u$ on the path, $P_i u$ the vector truncated to indices $< i$ (here $P_i$ denotes this prefix projection). The inverse on the null complement, extended by zero, of the marked path matrix $H_{\rm path}(w)-E$ is exactly
\[
 \sum_{i=1}^n \frac{(P P_i u)(P P_i u)^*}{h u_{i-1}u_i}.                  \tag{5.12}
\]
Indeed conjugate by $\mathrm{diag}(u)$ to the path Laplacian with signed conductances $hu_{i-1}u_i$. For a source orthogonal to $u$ the transformed source sums to zero. The difference on each bond is its prefix sum divided by that conductance. Summing from the right and then projecting off the nullvector gives (5.12). For the physical matrix the corresponding extended inverse is
\[
 P' X\left[(5.12)\oplus D_{\rm sea}^{-1}\right]X^* P',                 \tag{5.13}
\]
where $P'$ projects off $X(u,0)$ and $X$ is (5.8). Multiplication by the physical matrix verifies the identity since $X^*P'$ has image orthogonal to $(u,0)$. Here $D_{\rm sea}$ is the sea block of (5.8).

⟨2⟩1. In the bipartition case write $u^0$ for the truncation to $J_0$, $u_L,u_R$ its two parts, $A_1=\|u_L\|^2$, $B_1=\|u_R\|^2=F_1+r^2$ with $F_1\ge0$, and $P^0$ for projection off $u^0$. Divide the extended inverses by $R_*$. Both are within $\ell^{-M_0+1000}$ of
\[
 (C+D/r)(P^0 u_L)(P^0 u_L)^*,\qquad
 t_0(r)=(C+D/r)\frac{A_1 B_1}{A_1+B_1}                               \tag{5.14}
\]
where $t_0$ is its one possibly nonzero eigenvalue. Indeed omitted edge coefficients are at most $\ell^{-M_0+20}$, discarded vector components at most $\ell^{-M_0}$, and $\|u\|\le(n+1)\ell^{20}$, $\|u^0\|\ge1$. The orthogonal projections change by at most twice the vector error divided by the smaller norm. The sea inverse after division costs at most $4h\ell^{32}$, and $\|X-I\|\le\ell^{-A+B}$ on the ramp support. For estimates below fixed factors depending on $n,N$ of size at most $B^{100}$ are below $\ell$ by the convention of 5A.

⟨2⟩2. The bounds also hold with exponent $-M_0+2000$ after zero, one or two real derivatives in $r$. Here are details for uniform differentiability, including near the edge of a ramp. Work locally at any retained real $r$ on disks of radius $\ell^{-200}$, using the holomorphic extension of a conjugated function $f$ given by $\overline{f(\bar z)}$. The only changing bare diagonals are the last two, through $hr/u_{n-1}$ and $hu_{n-1}/r$. The increment cutoff makes their moduli $\le\sqrt\delta$ on the real centre, with changes $\le4\ell^{20}\sqrt\delta$ on the disk. In the inverse triangular shear, the scaling of the last diagonal is independent of its own variable, and the path link at row $n-1$ can depend on $v_{n-1}$. On this disk apply the induction of 5D with path deviations $\le\ell^{-A/3}$ replacing $5\delta$. For clarity, solving successively gives deviations at most $5\delta+4\ell^{20}\sqrt\delta+\ell^{B/2}(\ell^{-2A/3}+h^2)<\ell^{-A/3}$, using the already solved prefix and the slope near one. The algebra of the adjoint operations extends by the indicated conjugate functions. The resulting $\|X-I\|\le\ell^{-A/3+B}$ is sufficient. The squared-norm denominators for the projections, analytically continued, stay away from zero since their values change by at most $10(n+1)^2\ell^{40-200}+10(n+1)^2\ell^{40-A/3+B}$. Thus the preceding rank-one comparison holds on the disks with bound $\ell^{-M_0+1200}$. Cauchy's estimate for two derivatives costs at most $2\ell^{400}$. No derivative of a discontinuous field restriction is taken.

⟨1⟩5. **Last-coordinate oscillation.** Work on $r$ of either sign with $\ell^{-20}\le |r|\le\ell^{20}$. Delete sublevels of modulus $<\ell^{-10000}$ of the two polynomials
\[
 Cr+D,\qquad -D r^4+2A_1 C r^3+D(A_1-2F_1)r^2-D F_1(A_1+F_1).
\]
The latter is $r^2(A_1+B_1)^2 t'_0/A_1$. Each polynomial has a coefficient at least $\ell^{-1000}/2$ in modulus by step 3 and $A_1\ge1$. The length lost is $\le\ell^{-1000}$. One elementary bound used here and below is that if a degree-$k$ polynomial is bounded by $\eta$ on a subset of length $l$ in $[-H,H]$, $H\ge1$, each coefficient is at most $(k+1)\eta[(2H+2)(2k+2)/l]^k$. Choose $k+1$ points spaced at least $l/(2k+2)$ by successive interval removal in increasing order and interpolate. This proves the claimed loss even after multiplication by $\ell^{20}$ for $ds_n=dr/|r|$ and integration of the other $n-1$ variables, in the sense that the total first-mark loss is at most $B^8h^n\ell^{n-900}$.

⟨2⟩1. On the remainder $|t_0|,|t'_0|\ge\ell^{-11000}$ and $|t_0|,|t'_0|,|t''_0|\le\ell^{500}$ by the formulas and $1\le A_1\le(n+1)\ell^{40}$, $\ell^{-40}\le B_1\le(n+1)\ell^{40}$. The one separated eigenvalue of each normalised extended inverse is within $\ell^{-M_0+3000}$ of $t_0$ at the real centre. On $r$ disks of radius $\ell^{-20000}$ the comparison and separation persist, with one simple eigenvalue. Indeed on a circle of radius $\ell^{-11000}/4$ about the real $t_0$ the unperturbed resolvent at the centre has norm at most $4\ell^{11000}$. The rank-one matrix changes by at most $\ell^{500-20000}$, and the error of step 4 is smaller. Neumann inversion and integration on the circle compare the two spectral projections, and taking the trace of the matrix times its projection compares the eigenvalues with error at most $\ell^{-M_0+30000}$. The rank-one matrix on the disk has its nonzero eigenvalue given by the same rational formula. Cauchy and reciprocation therefore show that the two **normalised gaps** $x(r)=R_*(E'-E)$ are each within $\ell^{-M_0+200000}$ of $1/t_0$ through two derivatives at the real centre. In particular $|x'|\ge\ell^{-13000}$, $|x''|\le\ell^{100000}$.

⟨2⟩2. The mark and this companion exhaust one endpoint to error at most $\ell^{-M_0/3}$ in projection norm. Indeed their comparison directions span $u_L,u_R$, and one side consists of just its endpoint since there is at most one large interior vertex. The mark projection comparison follows from step 4 and its companion comparison from the preceding circle. Hence by Cauchy–Schwarz the sum of absolute products for other states is at most $\ell^{-M_0/3}$. By $\sum b_k=0$ both matrix elements of the cosine in step 2 are the same bare mark $r/\sum u_i^2$ times $1-\cos(b_T x(r))$ up to $4\ell^{-M_0/3}$, where $b_T=\sigma T/R_*$. This step uses spectral exhaustion, without dividing by the possibly small mark.

⟨2⟩3. If $b_T\le\ell^{10^6}$ compare directly by the gap difference. Otherwise integrate the two cosines **separately** in $r$. At fixed other variables the domains retained are unions of at most $100(N+1)$ intervals per sign. The increment and endpoint restrictions are linear or reciprocal inequalities on each half-line. The shape and edge tests of step 3 are independent of $r$, and the two polynomial sublevels remove only finitely many intervals of bounded degree. The common ramp product has variation at most $10(N+1)$ since every changing argument is affine in $r$ or $1/r$ ($w_0$ is fixed for $n\ge2$). The changing Gaussian densities each have variation at most two, and the factor $r/(\sum u_i^2)|r|^{-1}$ is monotone per sign with modulus at most one. For a weight $a_1$ use integration by parts on each interval with bound
\[
 \frac{2\sup|a_1|+\mathrm{Var}(a_1)}{b_T\inf |x'|}
 +\frac{\mathrm{length}\,\sup|a_1|\sup |x''|}{b_T(\inf|x'|)^2}.
\]
This is below $\ell^{-1000}$ even summed over these intervals. The remaining integrations cost at most $B^6 h^n\ell^{n-1}(1+\sqrt{\log\ell})$ including signs and labels. Thus the loss fits step 2.

⟨1⟩6. **The exceptional two-step shape.** When $n=2$ and $p=u_1$ satisfies $\ell^{-M_0}\le|p|\le\ell^{20}$, keep the full bare three-dimensional path block of (5.8). This is a comparison on the square, conditional on its full sea. At energy $E$ and scale $h$ its diagonal is $p,(1+r)/p,p/r$, links $-1$. The two nonzero scaled eigenvalues $x$ satisfy
\[
 F(r,x)=r x^2-[pr+(r+r^2)/p+p]x+1+p^2+r^2=0 .
\]
They and zero have absolute size at most $\ell^{2M_0}$ and mutual distances $\ge\ell^{-3M_0}$. For the latter, at a root the product of its two spacings is the reciprocal of the absolute endpoint product by the tridiagonal cofactor of modulus one, hence at least two.

⟨2⟩1. For the two nonzero roots,
$\mathcal R(r)=r^2 F_r(r,x_1)F_r(r,x_2)$ is a polynomial in $r$ of degree at most five. In fact the resultant can be computed instead at the two roots in $x$ of the monic $F_r$, inserting there
$F-rF_r=(r^2/p-p)x+1+p^2-r^2$. It has value one at $r=p$. Delete $|\mathcal R|<\ell^{-1000M_0}$. The interpolation bound in step 5 costs length at most $\ell^{-100M_0}$ since $|p|\le\ell^{20}$. Else $|F_r|$ at either root is at least $\ell^{-1020M_0}$ by bounding the other factor, and $|F_x|\le\ell^{5M_0}$. Thus $|x'|\ge\ell^{-1030M_0}$. Differentiation twice or the simple-root circles below give $|x''|\le\ell^{100M_0}$.

⟨2⟩2. The physical spectrum near these three roots can be compared at scale $h$ by (5.8). For the rescaled bare matrix $B_{\rm sc}$ including $D_{\rm sea}/h$, use
\[
 ((\widetilde H-E)/h-z)^{-1}=X(B_{\rm sc}-z X^*X)^{-1}X^* .
\]
On circles of radius $\ell^{-4M_0}$ about the three real centres the bare resolvent has norm $\le\ell^{4M_0}$, since the sea is separated by $\epsilon/(4h)$. In $r$ disks of radius $\ell^{-20M_0}$ the path matrix varies by $\le\ell^{-15M_0}$ by its three explicit diagonals. The comparison of step 4 gives $\|X-I\|\le\ell^{-A/3+B}$ on the disks. Neumann inversion bounds the resolvent difference there by $\ell^{-A/4}$. Integrate the resolvent and also $z$ times it to compare the spectral projections and their eigenvalues, then apply Cauchy for two derivatives. All discrepancies are at most $\ell^{-A/5}$. The bare projection derivatives are bounded by $\ell^{30M_0}$ by the same circles, and the total remaining endpoint products are at most $4\ell^{-A/5}$ by completeness on the two endpoints. Thus the zero term compares directly. For the other two use direct comparison when $\sigma Th\le\ell^{10000M_0}$, and otherwise apply the integration-by-parts bound in step 5 with the bare projections as coefficients, variation bounded by $\ell^{31M_0}$ including the common densities and $1/|r|$. The physical derivatives obey the lower and upper bounds there with an extra factor two by closeness. This is again within the claimed loss, completing the proof.

The instantaneous improvement concerns full-list cancellation to a **logarithmic** precision. The much finer power precision in 5E for a unique axial geodesic was obtained only for the zero projector and ordinary window.


### 5H. The nearest axial landing at the plateau (PROVED)

For $|x|_1=1$ the first field term can be isolated. It has a contribution from **other resonances two steps from an endpoint**, as well as a local term from the two adjacent squares. Write
\[
 c=\cos\phi,\quad \delta_c=1-c,\quad p=uv,\quad
 B_0=(p-1)^2+u^2+v^2+3,\quad L_c=p^2+2\delta_c(1-p),
 \qquad f_c(u,v)=\frac{L_c}{\sqrt{B_0L_c+(u+v)^2(1-c^2)}}.
\]
Use continuous value zero at a zero of $L_c$. With $A(E)=\mathrm{PV}\int\rho(E+u)\,du/u$, set
\[
 \begin{split}
 J_c&=\lim_{R\to\infty}\int_{[-R,R]^2}(f_c-f_1)\,du\,dv,\\
 K_{\rm nn}(\phi)&=2(c-1)\int\rho^2 A^2\,dE+
                     2J_c\int\rho^4\,dE-8 I_3(\phi),\\
 \Delta\Pi_{xo}&=\pi h^3 K_{\rm nn}(\phi)+\mathcal E,\qquad
                  |\mathcal E|\le h^{3+.0001}.                       \tag{5.15}
 \end{split}
\]
Use the constants convention in 5A with $j=2$ and $a_0=0$. The box limit has integrable tails **after sign pairing**. The coefficient is strictly positive sufficiently close to zero field except at zero. This last assertion is about the coefficient and hence about fixed small nonzero flux followed by sufficiently small $h$. No all-field sign claim is needed.

⟨1⟩1. **A bounded integral.** Use the reduction of 5B to its full square patch, cut $|E|\le\ell$ by §2A and gauge the bond to one. In this subsection divide the interior matrix at $E$ by $h$, so it is $D$ with diagonal $t_i=(v_i-E)/h$, off-diagonal entries $-a_{ij}$. Denote the two attachment columns by $\beta_o,\beta_x$ (entries $a_{ij}$), $w_i=D^{-1}\beta_i$, $a_i'=\beta_i^*w_i$, $g=1+\beta_x^*w_o$, $e=g/|g|$. The two attachment sets are disjoint. By (2.1) the population is $\pi h$ times the integral in $dE$ and the remaining sea law of
\[
 F=\frac{|g|}{\pi}\int
 \frac{\rho(E+h a_o'+h|g|r)\rho(E+h a_x'+h|g|/r)}
 {Q(r)}\,dr,\qquad
 Q(r)=1+r^2+\|w_o+erw_x\|^2 .
\]
The superscript $0$ on $F$ will replace the density product by $\rho(E)^2$, **holding the scaled matrix fixed**. Write $G=I+W^*W$, $W=(w_o,w_x)$, $b=\Re(e G_{ox})$. Then
\[
 F^0=\rho(E)^2|g|/\sqrt{G_{oo}G_{xx}-b^2},\qquad 0\le F,F^0\le 4 .
\]
Indeed the determinant in the square root is at least $1+\|w_o\|^2+\|w_x\|^2$ and $|g|\le1+2\|w_o\|$. Use zero at zero coupling. Additional bounds below use $Q(r)\ge1+r^2$ and
$\int(1+|r|^{4/5}+|r|^{-4/5})\,dr/(1+r^2)<50$ by splitting at one.

⟨2⟩1. Put $\kappa=h^{.001}$, $R=1/\kappa$, $T_0=100(N+2)^2$. Call a sea site near if $|t_i|\le R$. Each costs at most $2hR$. Three or more cost at most $8N^3(hR)^3$ before multiplying by 4 and integrating in $E$. Off the near set let $\omega_i=1/t_i$, $\eta=\sum_{\rm far}|\omega_i|$. Use unnormalised independent integrals restricted to $|\omega_i|<\kappa$. Uniformly in $E$,
\[
 \int|\omega_i|\le4h(1+\ell),\qquad
 \int|\omega_i|^2\le2h\kappa,\qquad
 \int|\omega_i|^\beta\le3h^\beta/(1-\beta)\quad(0<\beta<1).
\]
These follow by splitting the unscaled detuning at one. Thus $\int\eta^2\le2N^2h\kappa$, $\int\eta^\beta\le3Nh^\beta/(1-\beta)$ and $\int\sum_{i<j}|\omega_i\omega_j|\le16N^2h^2(1+\ell)^2$. In the estimates through step 5 a bound written $\lesssim$ has multiplier at most $B$ per displayed use (products of the preceding bounds can instead be charged separately). The finite constants needed are small compared even with $B^{1/100}$, as detailed below.

⟨1⟩2. **All far.** On $|\omega_i|\le1/T_0$ all entries extend smoothly to zero by
$D^{-1}=(I-\mathrm{diag}(\omega)A_{\rm sea})^{-1}\mathrm{diag}(\omega)$. Zero variables just remove sites. In this region
\[
 \left|\Delta F-\rho(E)^2(c-1)\sum_{\square}\omega_y\omega_z\right|
 \lesssim (1+\ell)^6(\eta+h^{4/5})\sum_{i<j}|\omega_i\omega_j|,        \tag{5.16}
\]
where the two squares use the two interior sites $y,z$ of the three-hop bypass. For the proof, with just one nonzero variable the graph is a forest and the difference vanishes. The quadratic part of the difference of $F^0$ comes just from $g$, since $W^*W$ through degree two has phase-independent diagonal and zero off-diagonal. In $g$ a connecting pair is precisely such a bypass. Telescope by adding one variable at a time, subtracting its effect at zero other variables and integrating mixed second derivatives along the preceding coordinates. For the Taylor remainder of $F^0$ bound their changes by a third derivative times $\eta$. For $F-F^0$ use the mixed derivatives themselves.

⟨2⟩1. Here are derivative details also used when one site has $|t|\ge T_0$. Through three coordinate derivatives $F^0,F$ are bounded by $10^{60}(N+2)^{40}(1+\ell)^6$, and for $F-F^0$ gain a factor $h^{4/5}$. Indeed the Neumann inverse has norm $\le2$ and its first three derivatives are bounded by $j!2^{j+1}4^j$ by differentiating the inverse. The coupling has modulus between $1/2$ and $2$. Derivatives of $|g|,e$ from square root and reciprocal, and the derivatives of $Q/(1+r^2)$, are bounded by $10^{30}(N+2)^{12}$ through degree three (for example one may take $10^5(N+2)^3$ to the power $j$ for these derivatives with $j=1,2,3$). The latter normalised denominator is at least one. For a density derivative of order $j=1,2,3$ with argument $E+h a_i'+z$, use
$|z|^j|\rho^{(j)}(E+h a_i'+z)|\le 10^5(1+\ell)^3 |z|^{4/5}$ by Gaussian decay and $|h a_i'|\le1$. Each differentiation of its argument gives factors bounded by constants times $h$ or times $|z|$ where $z=h|g|r$ or $h|g|/r$. For zero derivatives of the difference use the bounded Lipschitz estimate to the power $4/5$. These inequalities with step 1 justify differentiation and the stated loose bound by the product rule. Consequently the error in (5.16) integrates to $\lesssim (1+\ell)^8 h^2\kappa$. Each linear factor integrates to $h[A(E)+O(2hR)]$ by subtracting $\rho(E)$ in the symmetric hole and $|\rho'|\le1$. The unused far probabilities differ from one by at most $2NhR$. This gives the first term of $h^2 K_{\rm nn}$ before the overall $\pi h$.

⟨1⟩3. **Two near.** Fix their scaled diagonals $u,v$ and first set the far variables to zero and the endpoint densities to their unshifted values. The difference vanishes unless the four retained vertices contain a square. In the square case the result is $\rho(E)^2(f_c-f_1)$. Indeed gauge both attachments to one. The two-by-two sea inverse has diagonals $v/(uv-1),u/(uv-1)$ and off-diagonal a phase divided by $uv-1$. Thus $|g|^2=L_c/(uv-1)^2$, $\det G=B_0/(uv-1)^2$ and $(\Im(eG_{ox}))^2=(u+v)^2(1-c^2)/((uv-1)^2 L_c)$. Adding this last square to $\det G$ proves the formula. This is a calculation of the two-near part of the full patch integral.

⟨2⟩1. The error of these replacements integrated over $[-R,R]^2$ and the remaining far law is $\lesssim h^{.01}$. First exclude $\eta>h^{1/2}$ at cost $\le 4N(1+\ell)\sqrt h$ in probability. Exclude also $|uv-a|<h^{.03}$, $a=0$ or $1$ according to absence or presence of the connecting link. This costs area $\le8R h^{.015}$ by slicing on $|u|\ge h^{.015}$ and including the thinner strip. On what remains the near inverse has norm at most $4R h^{-.03}$. The far inverse has norm at most $2\eta$. The Schur correction to the near block is at most $32\eta$, so the changes in $W,g,a_i'$ on reattachment are $\le 10^6 R^2 h^{-.06}\eta$ by the block inverse. Their sizes in both models are $\le100 R h^{-.03}$. In $F^0$ the difference in the phase $e$ can be estimated with the smaller coupling as multiplier by $\min(|g|,|g'|)|e-e'|\le2|g-g'|$. Use the explicit polynomial $G_{oo}G_{xx}-b^2\ge1$ and the $1/2$ Lipschitz constant for inverse square root above one. The error is at most $10^{20}(1+R h^{-.03})^7\eta$. For the density replacement, step 1 gives $1000 h^{4/5}(1+100R h^{-.03})^2$ by the bounded Lipschitz estimate. Even after multiplying by area $4R^2$ these fit the claimed allowance. The two near measures are $h^2\rho(E+hu)\rho(E+hv)\,du\,dv$. Replacing their density product by $\rho(E)^2$ and dropping unused far restrictions on the isolated expression costs at most $100(N+1)hR^3$ in the scaled integral. Tail removal for the resulting $J_c$ is justified in step 6.


⟨1⟩4. **One near, directly attached.** In this step and the next its measure is $h\rho(E+ht)\,dt$. On $T_0\le|t|\le R$ apply step 2 with that site's inverse set to $1/t$, expanding only in the remaining far variables. At zero far variables there is no difference. With the near site $y$ the result for the linear terms of $\Delta F^0$ is
\[
 L_y(t)=\rho(E)^2(c-1)\frac{\mathrm{sgn}(t)}{\sqrt{1+t^2}}
       \sum_{z:\ y,z\ {\rm complete\ a\ bypass}}\omega_z .             \tag{5.17}
\]
Indeed only a bypass gives a cycle in the derivative with one more site. Differentiate $f_c(t,1/\omega_z)$ at zero $\omega_z$, or use the real derivative of $|1+e^{i\phi}\omega_z/t|$ divided by $\sqrt{1+1/t^2}$. The denominator's linear variation is independent of the field. The same formula is zero if the near site has no direct attachment. The error on the outer intervals is bounded by
\[
 \lesssim (1+\ell)^6
 \left(\sum_{i<j\ {\rm far}}|\omega_i\omega_j|
          +\eta^2/|t|+h^{4/5}\eta\right).                            \tag{5.18}
\]
For the quadratic remainder in far variables first subtract the value at $1/t=0$ which obeys (5.16), including its leading term. In the rest use a third derivative with one derivative in $1/t$, giving $\eta^2/|t|$. The linear density error is covered by step 2. Thus the integrated cost before the factor $h$ is $\lesssim (1+\ell)^9h\kappa$ using step 1 and $\int_{T_0}^R dt/t\le\ell$. The odd term integrates to at most $4hR\eta$ against $\rho(E+ht)$ on any symmetric subset by $|\rho'|\le1$.

⟨2⟩1. On $|t|\le T_0$ let $L$ be the far inverse, $b_y$ the column from $y$ to the far sites, $\beta_{fi}$ the far attachment to $i=o,x$. Put
\[
 k=b_y^*L b_y,\quad U=t-k,\qquad
 d_i=\beta_{yi}+b_y^*L\beta_{fi} .
\]
Then
\[
 w_i=(0,L\beta_{fi})+(1,Lb_y)d_i/U,\quad
 g=1+\beta_{fx}^*L\beta_{fo}+\bar d_x d_o/U,\quad
 a_i'=\beta_{fi}^*L\beta_{fi}+|d_i|^2/U .
\]
Here $\|L\|\le2\eta$, $\|L-\mathrm{diag}(\omega)\|\le8\eta^2$, $|k|,|d_i-\beta_{yi}|\le8\eta$, $|\beta_{fx}^*L\beta_{fo}|\le32\eta^2$ by disjoint attachments. If $y$ is attached to $o$ then $|d_o|\ge1-8\eta$, $|d_x|\le8\eta$. The case of attachment to $x$ follows by interchanging endpoints, which leaves the integrated formula for the diagonal weight unchanged by (2.1), or by $r\mapsto1/r$ and conjugation of the coupling. Let $\zeta=(h+\eta)^{4/5}$. On $|t|\le\zeta$ the bound of step 1 improved by $\sqrt{G_{oo}}\ge |d_o/U|$ gives $F,F^0\le100(|t|+\eta)$. Including $L_y$, the integral on this strip is $\le1000\zeta^2$.

⟨2⟩2. On $\zeta<|t|\le T_0$ put $m_t=\min(1,|t|)$. Then
\[
 |\Delta F^0-L_y(t)|\lesssim\eta^2/m_t .
\]
To see this take a scalar complex variable $z$ along $\omega\mapsto z\omega/\eta$ for $\eta>0$. In the preceding formulas continue conjugated factors by conjugating the power-series coefficients. For $|z|\le10^{-6}m_t$, $|k|\le8|z|$, $|U|\ge |t|/2$, the two columns differ from their zero-far values by $\le100|z|/m_t^2$ and $\le100|z|/m_t$, respectively. The coupling differs from one by $\le100|z|/m_t$. The determinant $G_{oo}G_{xx}-b^2$ divided by $1+t^{-2}$ differs from one by $\le10^4 |z|/m_t$ by multiplication using these column bounds. Use the square roots near one for both coupling modulus and denominator. Thus the analytic extension of $F^0$ has modulus $\le4m_t$ there. Taylor's estimate at $z=\eta<10^{-6}m_t/2$ bounds the remainder by $8\cdot10^{12}\eta^2/m_t$ per field. The linear part is exactly (5.17) by the same isolated derivative. At $\eta=0$ the difference is zero.

⟨2⟩3. For the density replacement compare $F-F^0$ to its value at zero far variables, common to the two fields. The column estimates above give
$|Q-Q_{\rm bare}|\le10^4(\eta/m_t) Q_{\rm bare}$ with $Q_{\rm bare}=1+t^{-2}+r^2$, since the correction to the column combination is $\le100\eta(m_t^{-2}+|r|/m_t)$, up to doubling for $e$. The two self shifts differ from their bare values by $\le 100\eta/m_t^2$. The density products differ by at most
$1000 (h\eta/m_t^2)^{4/5}(1+|r|^{4/5}+|r|^{-4/5})$ by bounded Lipschitz continuity. For the prefactor and denominator differences use the bare deviation of the density product from $\rho(E)^2$, bounded by $10(h/m_t)^{4/5}$ times the same parenthesis. Hence the integrated error in $t$ is
\[
 \lesssim (1+T_0)h^{4/5}
        \left[\eta^{4/5}\zeta^{-3/5}+\eta\zeta^{-4/5}\right].
\]
The two powers of $\eta$ left after bounding $\zeta\ge\eta^{4/5}$ are $.32,.36$. By step 1 this costs $\lesssim(1+T_0)h^{1.12}$ in expectation. Finally $\int\zeta^2\lesssim h^{1.6}+h\kappa^{.6}$ by $\eta\le N\kappa$ and integrating $|\omega_i|^{1.6}$ between $hR$ and one in the original detuning (or use the first moment with a factor $(N\kappa)^{.6}$ and an extra $1+\ell$). The integrated quadratic remainder is bounded by $\lesssim (1+T_0+\ell) N^2 h\kappa$. This proves that a single directly attached site gives no term at order $h^2$ in the scaled integral.

⟨1⟩5. **One near, without direct attachment.** Keep $|t|\le T_0$, the rest already estimated in (5.18). Now both $|d_i|\le8\eta$. Their first-order parts are
\[
 d_i^{(1)}=b_y^*\mathrm{diag}(\omega)\beta_{fi}.
\]
At most one of these is nonzero by parity. Call its modulus $l$ (zero if neither). We show that, after subtracting the common value for the isolated bond $F_{\rm bond}$ with $W=0,g=1,a_i'=0$, one can use
\[
 F-F_{\rm bond}=\rho(E)^2
 \left[\frac{|U|}{\sqrt{U^2+l^2}}-1\right]+\text{integrable error}.      \tag{5.19}
\]
Specifically the error integrated over $|t|\le T_0$ in absolute value is at most
\[
 \lesssim (1+T_0)\big(\eta^{3/2}+h^{4/5}(\eta+\eta^{4/5})\big).
\]

⟨2⟩1. The region $|U|<\eta^{3/2}$ is covered by boundedness. Else $|g-1|\le32\eta^2+512\eta^3/|U|$, using the first-order vanishing in one column and the far inverse estimate. In $Q$ the near row can be replaced by the one first-order component divided by $U$. Its error in norm on the vector $(1,er)$ is $\le100(\eta^2/|U|)\sqrt{1+r^2}$. The other rows together have norm on this vector at most $100(\eta+\eta^2/|U|)\sqrt{1+r^2}$. Since they enter by the squared norm, the relative error in the positive quadratic form is bounded by $10^5(\eta^2+\eta^2/|U|)$, using $\eta^2/|U|\le\sqrt\eta$. Integrating the new reciprocal gives exactly the factor in (5.19), whichever column is nonzero. The integral of the errors is bounded by $10^7(1+T_0)\eta^{3/2}$ using $\sqrt\eta\,|\log\eta|\le1$. This proves the unshifted comparison.

⟨2⟩2. On $\eta^{3/2}\le |U|\le\eta$ the coupling and both shifts have modulus at most two, by the formulas of step 4, so step 1 bounds the cost of the density correction by $1000h^{4/5}$ per $t$. For $|U|>\eta$ the shifts are $\le100\eta$, the change in coupling $\le600\eta^2$, and the relative change from $1+r^2$ in $Q$ is $\le10^4(\eta+\eta/|U|)^2$. As in step 4 subtract the isolated-bond density deviation. Its change costs $\lesssim (h\eta)^{4/5}$ per $t$, and the change in its multiplier costs $\lesssim h^{4/5}(\eta+\eta/|U|)^2$ by the reciprocal form bound. Integration proves (5.19). All estimates include $\eta=0$ by direct deletion. Taking expectation uses $\int\eta^{3/2}\le 8N^2 h\sqrt\kappa$ by integrating $|v-E|^{-3/2}$ outside $hR$ and using $\eta^{3/2}\le\sqrt N\sum |\omega_i|^{3/2}$.

⟨2⟩3. In (5.19) replace $\rho(E+ht)$ by $\rho(E)$ and extend the displayed term over the full line. The error is at most $2hT_0 l+4l^2/T_0$ since $|k|\le8\eta$, the absolute integral of the bracket is $2l$ by its primitive and the tail is bounded by $l^2/U^2$. The integral of the bracket is therefore $-2l$, independent of the shift. A single two-step route makes no field difference. For two routes the change in $l$ is $h$ times exactly the difference of the moduli in $I_3$. On restoring the missing far holes, the error in its integral after division by $h$ is $\le100N hR(1+\ell)$ by the integrable $2/\max(|u|,|v|)$ bound of 5D. Take $o=(0,0),x=(1,0)$. For the root the eligible nonattached sites with two routes are $(-1,\pm1)$, and for $x$ they are $(2,\pm1)$. The other diagonal sites are directly attached to the opposite endpoint. This gives $4(-2)h^2 I_3$ after including the near measure $h\rho(E)\,dt$ and the endpoints. This term would be missed by restricting the patch to the adjacent plaquettes.


⟨1⟩6. **Integral tails and nonconstancy.** Put $D_*=(1+u^2)(1+v^2)$, so $D_*/2\le B_0\le6D_*$. The elementary bounds
\[
 0\le \frac{\sqrt{L_c}}{\sqrt{B_0}}-f_c
 \le \frac{(u+v)^2(1-c^2)}{2B_0^{3/2}\sqrt{L_c}},\qquad
 L_c=(p-\delta_c)^2+\delta_c(2-\delta_c)
\]
hold off the null lines by $1-(1+x)^{-1/2}\le x/2$. For $|p|\ge4$ this gives
\[
 \left| f_c-f_1+\frac{\delta_c\,\mathrm{sgn}(p)}{\sqrt{B_0}}\right|
 \le\frac{20\delta_c}{|p|\sqrt{D_*}} .
\]
Pair opposite signs of $v$. The sum of the subtracted terms is bounded by $10\delta_c |p|/D_*^{3/2}$ by the mean value theorem since $B_0$ changes by $4p$. This too is at most $10\delta_c/(|p|\sqrt{D_*})$. On $|p|\le4$ a crude bound for the difference is $20/\sqrt{D_*}$. Thus the sign-paired tail beyond the box of size $R\ge4$ is at most $10^5(1+\log R)/R$. Indeed for $u>R$ first integrate over $0<v<4/u$, then use $\int_{4/u}^\infty dv/(v\sqrt{1+v^2})\le1+\log u$ and integrate in $u$, counting both coordinates and signs. This proves existence with the stated symmetric convention.

⟨2⟩1. Collecting steps 1–5 and this tail estimate bounds the total error after division by $\pi h^3$ by
\[
 B^{30}(1+\ell)^{20}\big(\sqrt\kappa+h^{.01}\big).
\]
Here each placement count is at most $N^3$, the energy length $2\ell$, the largest angular or derivative multiplier needed in the estimates can be taken below $10^{100}(N+2)^{100}$ before the indicated powers of $1+\ell$ and $1+T_0$. The energy tails of the limiting coefficients fit the bound by $|A(E)|\le4$, the uniform sign-paired bound $|J_c|\le10^6$ and the double integral bound $\int 2\rho(E+u)\rho(E+v)/\max(|u|,|v|)\,du\,dv\le20$ (split at radius one). The patch error uses 5B step 1 with $j=2$. This proves the error in (5.15).

⟨2⟩2. To show nonconstancy take $0<\delta_c<10^{-8}$ and write $l_0=\log(1/\delta_c)$. In the central square $|u|,|v|\le1/10$ the difference is at least $\delta_c/[20(|p|+\sqrt{\delta_c})]$. Indeed $\sqrt{L_c}-|p|=2\delta_c(1-p)/(\sqrt{L_c}+|p|)$, whereas the correction in step 6 before division by $\sqrt{B_0}$ costs at most $.04\delta_c/(3\sqrt{L_c})$. Integrating just on $10\sqrt{\delta_c}\le u\le .1$, $\sqrt{\delta_c}/u\le v\le .1$ gives at least $\delta_c(l_0/2-\log100)^2/80$. Outside the central square with $|p|\le4$ the absolute difference is at most $100\delta_c/((|p|+\sqrt{\delta_c})\sqrt{D_*})$ since $L_c\ge p^2/2+\delta_c$. With $|u|\ge .1$ integrate in $p$ first and use $\int_{.1}^\infty du/(u\sqrt{1+u^2})<4$, also counting the exchanged region. On $|p|\ge4$ use the paired estimate, integrating first over $|u|\ge2$ or exchanging the variables. Consequently
\[
 J_c\ge \delta_c(l_0/2-\log100)^2/80-10^5\delta_c(1+l_0).
\]
Also $|I_3(\phi)|\le10^5\delta_c(1+l_0)$. For the latter use the energy-integrated Gaussian of 5D step 5 bounded by $e^{-(u^2+v^2)/4}$. The modulus difference is at most $2\delta_c/|u+v|$ by rationalisation and also at most $\sqrt{2\delta_c/|uv|}$. In polar coordinates at radius $r$ the angular set $|u+v|/r\le z\le1/2$ has length at most $8z$ and $|uv|\ge3r^2/8$ there. Use the second bound up to $z=\sqrt{\delta_c}$, the first on successive doubled intervals to $1/2$ and outside, and $\int_0^\infty e^{-r^2/4}dr<2$. Thus the central positive term dominates, for example whenever $l_0\ge10^{14}$ using $\int\rho^4>10^{-2}$. The estimate shows that the nonzero term in (5.15) is a property of the full-plane coefficient. The large onset bounds here have no intended numerical sharpness.


⟨1⟩7. **Late ordinary time.** For the neighbour one may use the very same coefficient at every fixed $\tau>2$ in the ordinary window. The absolute error is then at most
\[
 h^{3+.0001}+2W_1[1+\log(2h^{-1-\tau})]^2h^{1+\tau},
\]
by applying §4B step 2 at both fields. This is $o(h^3)$ since $W_1$ there is bounded as $h\downarrow0$. This argument does not give the full crossover for the neighbour's third-order term.


## 6. Transfer of the distance and Abel results

**6A. PROVED.** The constants and ranges in the statements of `w-window`, `w-crossing`, `w-correction`, `w-brackets`, `m-joint`, `l-sqrt` are unchanged. In particular with $U_d=h^d\ell^{d-1}k_dV_d(\infty)$,
\[
 \left|Q_d(\infty)/U_d-1\right|
 +\left|\bar Q_d(T)/U_d-V_d(\tau)/V_d(\infty)\right|\le\ell^{-1/20}
 \quad(\ell\ge e^{10000},\ 2\le d\le\ell^{.001},\ 0\le\tau\le d).
\]
Throughout $d\to\infty$, $h\downarrow0$, $d\le\ell/100$, the plateau is equivalent to
$\sqrt{3\pi/8}\,(2Mh K_0(h^2))^d/(\ell d^2)$ and the time fraction at $\log(JT)/(\ell\sqrt d)\to\xi>0$ tends to
$F(\sqrt3\,\xi/2)$, $F(z)=\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}$. The first crossing has coefficient $2F^{-1}(f)/\sqrt3$. The endpoint correction at $d=\lfloor\ell/100\rfloor$ is $\exp[(\log 2-\gamma)/200]$ relative to $U_d$. The more general gluing implication in `w-gluing` stays conditional.

⟨1⟩1. **Other fixed-distance inputs.** Here is the rest of the audit for the s and l families.

* In `s-energy` (b) the denominator tilt is already for complex $\zeta$. Multiply the row equation by its conjugate in modulus, taking the $s$-power and applying subadditivity. The contraction $4/(.96\,12^{3/4})$ uses four absolute entries. The restricted cut comparison follows from §2A on that interval (fixed ends are atomless in mean by root averaging). Orthogonality of projected atoms and variance $4h^2$ of the site spectral measure use $|a_{ji}|^2$. Thus (a)–(d), including $1.8\cdot10^{-71}$ at $1/h=2.309$, transfer. In `l-alltime` the positive triangular return kernel and the one-sided variance bound with $7.2$ in place of $12$ require no signs, giving the same $1-2.8\cdot10^{-27}$ bound for $\bar P_{10}$ there. For any succession of band cuts on a centred square the averaged cross entries are real by conjugation and spatial reflection, so the one-cut allowance of §4B applies each time. In `l-propagation` each straight cut is still a partial isometry multiplied by $J$. Integrating the successive norm bounds and using the union over four directions gives its same factorial estimates and time integral.
* In `s-cesaro` the finite-box off-diagonal sum is bounded by the Hilbert–Schmidt norm $\sqrt N$ of a projection times the norm one of the array of root products. The kernel bound there is already $2/(Tg_{\min})$. Its counting proof uses only interlacing and one scalar average as in §4B. Thus both the logarithmic-window error there and its growing-box implication transfer. For `s-cofactor` (a) begin with **independent** positive directed rates, compensating the row sum by the diagonal occupation weight. The compensated walk expansion is entire separately in each rate by the factorial bound on bounded sets, as is the cofactor expression by the coefficient extraction of (b) (each coefficient is exactly the same finite tree sum). Continue one rate at a time to the directed imaginary hopping value. One cannot start a Markov chain with Peierls phases. The cone and face bounds of `s-cone` take absolute values after this multiplication, with unchanged simplex volumes, word count $4^{m+n'}$, and Gaussian residence penalty. Its window corollary uses the corresponding phase-weighted count and the same absolute-error hypothesis.
* In `l-two` steps 1–2, the shared three-site geodesic face gauges to the original path and all other faces use absolute bounds. In steps 3–4 use (2.1), with $u=|p|/h$ and the same $h^{1/10}$ sea cutoff. Its off-axis Neumann bounds depend only on distances, giving the same $O_L(h^{1/2})$ relative error for the modulus of $g$ and the same bounds on both column norms. In steps 5–6 use the pencil in 5C step 5 on $u^{-1/100}\le|r|\le u^{1/100}$. Its perturbation has the old norm bound since $\|W^*\|=\|W\|$, and $e$ is fixed in the differentiation in $r$. The slow-side quadratic bound, integrated density error and second-derivative test thus give the same equivalent $(4/\sqrt3)h^2\log\min(JT,1/h)$ in the intermediate regime there. For `p-single-time` (a),(b) see §5. In (c) each lazy-walk coefficient gains the transport of its nonstationary steps. The norm uses a conjugate second coefficient, and Hölder on the Gaussian diagonal factors, the support radius and the scalar Taylor remainder are unchanged.
* The spline, bridge rotation and bridge limit steps of `l-volume`, `l-bridge`, `l-sqrt`, `w-volume` are deterministic volume identities or probability on a one-dimensional walk. The identification of the two charts uses only a gauged path. Neither zero-field numerical examples nor conjecture nodes become theorems for the magnetic model.

⟨1⟩2. **Uniform chart.** Use (5.8) with the unmodified cutoffs of `w-congruence`. Its truncation and exclusions use §2A,B. In its (5) take absolute values in each sea walk. In (6) use precisely the conjugations of 5D step 2. Thus $e_{i+1}=40(K+1)e_i$, $e_d\le h^{3/2}$ still suffice. The complex logarithm of each successive scaling can be chosen to be minus the conjugate of the preceding logarithm minus the near-one link logarithm. Its modulus is $\le2dh^{3/2}$, so the norm, bracketing and Jacobian calculations are unchanged with slopes $|D'_i|^2$. For the diagonal mark, divide $|b_j|^2$ by $|u_j(d)|^2$ after last-site spectral averaging. This leaves $|u_j(0)|^2$ with distortion $1/\|Xv\|^2$ as before. In particular the density interval $[1-h^{1/3},1+h^{1/3}]$ is unchanged. For the unsquared product the factor $D'_d/\|Xv\|^2$ belongs to the **complex disk** about one of radius $h^{1/3}$, by $|e^w-1|\le e^{|w|}-1$.

⟨2⟩1. `w-upper` after this map is on real bare variables. The pivot strips, sign integrals, responses, lower mass and companion of `w-retained` steps 1–5 are on the same path. For step 6 use $(H-E-\lambda)Xv=\lambda(X^{-*}-X)v$ on a bare companion, so its relative residual and the projection estimate from the spectral theorem have exactly the same norm bounds. In step 7 write $\bar b_j b_k$, or use the complex matrix element of the corresponding projection. The division is by $|b_j|^2$. The total other weight bound is Cauchy–Schwarz on the two endpoint columns, and the sum over all products is zero by orthogonality. Thus the same error estimates follow by the triangle inequality. These are all the operator inputs to the upper and lower bounds in `w-window`. The first crossing in `w-crossing` uses the uniform error and continuity, including $JT\le1$ by keeping the retained set at $\tau=0$ and using its uniform slow-side bound there. `w-correction` uses the very same shear with $K=64$, sea exclusions via absolute walk weights, and then a lower restriction of the real path integral. The four axial sites of its last assertion are equivalent by §1A.

⟨2⟩2. For `m-marks` step 1 the one-site numerator can be complex. The tilt inequality (1) is for complex $\zeta$, and (2) uses subadditivity. In step 2 the exceptional sea probability uses the sum of absolute walk bounds of `b-soft` step 1, with each inverse denominator unchanged in modulus. The widening is before endpoint integration as in §2B. Step 3 uses the same adjointed shear with $\delta_{i+1}=40(2+|E|+|v_{i+1}|)\delta_i$. Its AM–GM bound $\delta_i\le h^{1.35}$, $\|X-I\|\le h^{1/2}$, image and density intervals therefore hold, with the complex disk for the product as above. No signed-amplitude inversion on the sea-corrected path is needed in this argument. `m-soft` and `m-geometry` (a)–(d) are real bare statements. For (e) use adjoints in the congruence, the same singular-value inequalities for separation, and the residual identity of the preceding paragraph. In particular the estimates for off-pair absolute products and the lower bound $\ell^{-21}$ for the mark continue to hold. Replace minimisation of the signed ratio in `b-criteria` (b) by minimisation of its **real part**. Since $\sum b_k=0$, a companion with defect $<1/3$ uniquely minimises this and the same $2\ell^{-879}$ bound applies. On other rows break ties by index. For `m-marks` step 5 the small-product bound is a count on bare rotations. Its independent term uses the same two counts of close pairs and the exceptional intervals use the same free half-run density estimate. Step 6 uses only $\sum|b_k|\le1$, Cauchy–Schwarz on fields and landings and the trace of the segment projection. The rank bound $2(d+1)$ there uses the norm of the eliminated sea component and is unchanged. The window row is the real part of (5.5) divided by $|b_j|^2$ after ensemble symmetrisation. The error replacing it by $1-\mathrm{sinc}$ at the companion gap is bounded by the identical sum of absolute defects. This proves transfer of `m-joint`, including $10^{300}(\log\ell)^2/\ell$ in (1) for $\log\ell\ge10^{10}$ and $2\cdot10^{300}/(\log\ell)^2$ in the uniform time bound for $\log\ell\ge10^{310}$ on the stated ranges. The isolated path (3) gauges exactly.

⟨1⟩3. `w-brackets` uses the absolute tilt for its upper bound. In the lower bound the deletion odd term is $2v_j\Re(\bar G' c'')$ times an even weight and still integrates to zero. The remaining isolated straight chain gauges to the old real recurrence, including the positive-height comparison. Its polynomial cost in the patch uses Cauchy–Schwarz and §2A. Thus both bases in (2),(3) there hold, including $10^{-5}h\ell\le b_-\le b_+\le6h\ell$ for $\ell\ge6$. The dyadic joining and binary remainder estimates of `w-gluing` (a) concern positive numbers only. They do not prove their hypothesis.

**6B. PROVED.** Every $h,\eta>0$ has the fixed-width Abel rate of `a-abel-rate`, with all the same constants. At $\ell\ge10^7$, set $m=\lfloor\ell/40\rfloor$, $b_*=4Mh\ell$,
\[
 \theta=-\log b_*-\frac{41\log\ell}{40(m+2)},\qquad
 \theta_+=-\log b_*+9\log\ell/\ell .
\]
Then `js-enclosure` (1)–(3) hold, in particular
$\theta\le r_-\le r_+\le r^{\rm A}_0\le\theta_+$ with width $<50\log\ell/\ell$. This says nothing about equality of the two plateau rates at fixed $h$.

⟨1⟩1. In Landau gauge all horizontal joins are scalar. In `a-slab` the weighted row and column sums are unchanged, the two joining identities are resolvent identities in their indicated order, and the two disjoint slab norms factor in disorder. A translated slab is conjugated by site phases. Thus the squared moduli and energy mixed norms are stationary as required. In `a-abel-rate` step 1 run the transfer equation on **the opposite field**. The different vertical blocks are Hermitian with norm $\le2$, so the second moment calculation gives the same $q=h^{-1}\sqrt{1+(2h+\eta)^2+\eta^2}$ and $K=(q+\sqrt{q^2+4})/2$. Its source equation involves the row $G_{-\phi}(z)_{1,n}(0,y)=G_\phi(z)_{n,1}(y,0)$ by transpose at the same $z$. This is precisely the desired column, giving $\sqrt{\varpi_n}\ge\min(1,\sqrt{2/\pi}\eta/h)K^{-n}$. The short-time Cauchy–Schwarz estimate, Plancherel and long-time tail are unchanged. For the right lead at $d$, if $U,U'$ are old and new surface blocks and $g$ the detached lead resolvent on its surface, the new transfer is $(I+h^2 U'g)$ times the old one and the inverse multiplier is $I-h^2Ug$ by the two resolvent identities. Both norms are at most $B_0=1+(h/\eta)^2$. Left attachment acts on the other side. The identity $j(X^*)=j(X)$ uses translation of squared moduli. The detached right tail costs at most $(h/\eta)^2$ by the equation there. This gives $B_0^{-4}\varpi_{d+1}\le Q^{\rm A}_d\le B_0^5\varpi_{d+1}$ and the original submultiplicative limit. Log convexity of the unnormalised window, finite-patch domination by $N$ times the diagonal mass, and Duhamel with §3 are the inputs to `a-width`. They give the same ordering.

⟨1⟩2. For the upper estimate of `js-enclosure` steps 1–6 the switch in `r-switch` uses simple fractions in the common mean with **complex** residues of total modulus $\le1$. The upper and lower pole estimates use just the triangle and reverse triangle inequalities. The gap event uses §4B. The straight-block reduction of `jc-enclosure` and the exterior-energy reduction of `sr-window` (a) via `r-upper` sum absolute depleted paths, then use step 2 of 6A at their own cutoffs. The resolvent between the two endpoints acquires the factor $D'_m$ or its conjugate by reversing (5.8), bounded by the same link-log estimate. The real ratio coordinates, reciprocal pairing, last pole and energy-density bounds are all **after** this reduction. At either cut the two connecting hopping factors have modulus $h^2$ in product. Conditional on the difference of the two middle potentials, the real-energy Schur complement is a Hermitian matrix plus their scalar mean. Each of its two spectral projection entries has modulus at most one, giving $2(1+2\sqrt2 M/\delta)\le2.4/\delta$ for $\delta=12\ell^{-3/2}$. The remaining factors use disjoint variables. Thus the first sum $16\delta^{-1}\ell^{1/40}b_*^m$, second weighted count $4e^{\theta(m+2)}$ and contraction $4/9$ are unchanged. In (1) use $C=16Mh^{1-\delta}e^\theta(4.8/\delta)(2m+3)^2e^{\theta(m+1)}+B$ with exactly the exterior $B$ of `js-enclosure` (the cut geometry and §2A tail there are unchanged). Real-energy susceptibility in the reversed order is the same by self-adjointness. This proves the finite-distance bound also in the limit.

⟨1⟩3. **A new phase argument for the lower bound.** There is a genuine reality problem in `r-floor`. A prescribed signed real walk generally reconstructs *complex potentials*. Here are replacements for its step 2 which give even the original unrounded first bound (2) for $\ell\ge128$. Use all parameters and $c_-$ of (1) there. In particular $W=\ell^{3/2},\Delta=\ell-8\log\ell,\alpha_0=\varphi_*=\ell^{-2},\zeta=e^{-10W}$, $n=d+1$. The shell proof there uses the even numerator cancellation of 6A step 3 with $B_j^*G'B_j$, so keeps $l_0,l_1$. On the island the Schur matrix $\Psi(0)$ is Hermitian with diagonal $v_i$ plus a real correction. Its entries differ from the real straight matrix by at most
$\chi_k=32h^2\ell^2(4h\ell^2)^k$ at separation $k$ at either $0$ or $i\zeta$. The norm change is $\le2\zeta$ by the same detuned sea resolvent identity.

⟨2⟩1. Take the original signed moduli $s_i$, $s_0=1$, through the free $s_n$, with $\log|s_i|\in[-W,W]$ and successive increments in $[-\Delta,\Delta]$. Set $u_i=s_i e^{i\theta_i}$, $\theta_0=0$, $\theta_n=\theta_d$. We want $\Psi(0)u=h u_n e_d$ on indices $0,\ldots,d$. For the imaginary parts after multiplying row $i$ by $\bar u_i$, impose zero total imaginary part across each cut $[0,r]$, $0\le r<d$. The bare contribution is $-h s_r s_{r+1}\sin(\theta_{r+1}-\theta_r)$. The rest is the sum of imaginary parts of the error links crossing the cut, divided in the equation for the sine by $h s_r s_{r+1}$. Its sup norm and Lipschitz constant in the sup norm of phase increments are at most
\[
 b=\sum_{k\ge1} k^2\chi_k e^{(k-1)\Delta}/h
 =128h^2\ell^4(1+4\ell^{-6})/(1-4\ell^{-6})^3 <\ell^{-10}.
\]
Indeed there are at most $k$ covering links and at most $k$ increments in each phase difference. The ratio of moduli is bounded as in `b-walk` (6) by telescoping from the two ends of the covering link. Taking principal arcsines is a contraction of the box of radius $2b$ into itself, constant $\le2b$. Hence there is a unique small solution, smooth in the log moduli by inverting the derivative by a Neumann series. Differences of consecutive cut equations and the real total sum (Hermitian matrix, terminal phases equal) give every row equation in imaginary part. Solve the real parts for $v_i$, necessarily $|v_i|\le2\ell^{-8}+96h^2\ell^2\le3\ell^{-8}$. This determines the segment.

⟨2⟩2. **Real Jacobian.** Regard the reconstructed $v_i$ as holomorphic functions of the $n$ free complex logarithms of $u_1,\ldots,u_n$ locally, before imposing reality. At a real solution their complex determinant in modulus is $h|u_n|$ times the modulus of the endpoint cofactor of $\Psi(0)$, since
$\mathrm{diag}(u_i)\,dv=h e_d\,du_n-\Psi(0)\,du$, $du_0=0$. The input logarithmic factors telescope. For either orientation the shifted minor divided by $h$, conjugated as in `r-floor` step 2.2, differs from minus identity by row and column sums $\le3\ell^{-4}+98 h^2\ell^8\le t_*=4\ell^{-4}$. This is the bound on **absolute** entries, including the detuned sea, and applies also at $i\zeta$. Thus the complex Jacobian has modulus $\ge h^n|u_n|(1-t_*)^d$.

The block $\partial\Im v/\partial\theta$ in **site phases** has determinant in modulus at most $h^n|u_n|(1+t_*)^d$. Indeed from the differential it is the real part after diagonal rephasing by $e^{i\theta_i}$, with the same telescoping moduli and last-column expansion. On the shifted minor all error entries still have the old absolute bounds, and the bare main diagonal is now $-\cos(\theta_{i+1}-\theta_i)$, norm at most one. This block is invertible by the cut contraction and the total equation $\sin(\theta_n-\theta_d)=0$ with nonzero derivative. Equivalently a variation with zero imaginary differential has zero terminal relative phase, then zero increments by contraction. The full real determinant of the holomorphic map is the squared complex modulus by the real block representation. Dividing by the phase-block modulus (block Gaussian elimination) gives the physical Jacobian lower bound
\[
 h^n|u_n|\big[(1-t_*)^2/(1+t_*)\big]^d\ge h^n|u_n|(1-\varphi_*)^d .
\]
No integration over extra random phases occurs. The chart is injective across sign sheets since the first $d$ equations solve uniquely for $u_1,\ldots,u_d$ by the nonzero minor, the last then gives $u_n$, and the small phase increments distinguish the signs of ratios. The log-increment change has unit Jacobian. The signed volume and Gaussian lower calculation in `r-floor` thus gives the original probability $\ge e^{-W}(1-\varphi_*)^d b_1^{d+1}$, using the cosine subeigenfunction for the increment band there.

⟨2⟩3. **Complex gradient form.** Put $K=\mathrm{diag}(\bar u)\Psi(0)\mathrm{diag}(u)$. Its row and column sums vanish except for the same real terminal $h\bar u_d u_n$. With $(\Theta v)_r=v_r-v_{r+1}$, $(\Theta v)_d=v_d$, the entries of $\Theta^{-*}K\Theta^{-1}$ are rectangular prefix sums $\sum_{i\le r,j\le s} K_{ij}$. For $r\le s<d$ this equals $-\sum_{i\le r,j>s}K_{ij}$ by row sums. For $r>s$ use adjoints. Only the terminal diagonal survives on its last row and column. Divide on both sides by the square roots of $h|u_ru_{r+1}|$. The bare contribution on $r=s<d$ now has modulus one, and that on the terminal is a sign. An error link of length $k$ contributes to at most $k$ entries per covered row, each at most $\chi_k e^{(k-1)\Delta}/h$ by the geometric mean of the two covering bounds. Thus both absolute error sums are at most $b$ and the norm is $\le1+\varphi_*$. This avoids representing a magnetic form by a sum of real edge squares.

⟨2⟩4. The metric $S=\mathrm{diag}(u)\Theta^{-1}\mathrm{diag}(h|u_r u_{r+1}|)^{-1/2}$ has $|\det S|^{-2}=h^n|u_n|$ and singular values bounded by $2ne^{2W}/(j\sqrt h)$ as in `b-walk` step 7, since the phase diagonal is unitary. By restricting to the intersection of the subspaces for the two singular-value bounds, the perturbation $S^*(\Psi(i\zeta)-\Psi(0))S$ has $j$th singular value at most $g_*(n/j)^2$, $g_*=32\zeta e^{4W}/h$. Multiply the resulting bounds and use $\int_0^\infty\log(1+g_*/u^2)\,du=\pi\sqrt{g_*}$. The cofactor lower bound at **the same height** now gives the original island Green lower bound $h^{-1}e^{-W}(1-\varphi_*)^d e^{-n(\varphi_*+\pi\sqrt{g_*})}$.

⟨1⟩4. Combining step 3 with the shell factors and Cauchy–Schwarz against $\zeta e^{-\zeta u}du$ gives exactly `r-floor` (2) at $\eta=\zeta/2$, using the cofactor orientation from launch to landing. Strong resolvent convergence at fixed width and the bound $1/\zeta$ pass it to the plane. The unrounded loss in the log base is bounded by $647\ell^{-3/2}-\log(1-8\log\ell/\ell)-\log(1-1/\ell)+1/\ell$ by the scalar arithmetic of that node step 4. For $\ell\ge10^7$ this is below $9\log\ell/\ell$ as in `js-enclosure` step 7. Together with steps 1–2 this proves 6B, including $Q^{\rm A}_d(\eta)\ge c_-e^{-\theta_+d}$.


## 7. The long-time channel and a chiral observable

**7A. PROVED.** Use $\Delta$ in this section for site pinching. The atomic operation $\Psi$ of `d-structure` (1) with complex spectral vectors is the ordinary-window limit entrywise. In fact it is also the ordinary **instantaneous** limit entrywise on the plane. It is an entanglement-breaking operation, a channel exactly for almost sure pure point type. In that case both limits hold in trace norm on each input. Under the original hypotheses all the structural conclusions there hold with the changes below. The full real permutation symmetry and exact removal of bond quadratures perpendicular to the hopping fail for $\sin\phi\ne0$, even at arbitrarily strong finite disorder.

⟨1⟩1. Use §2A for the cross products of any two spectral measures. Their absolute gap measures require a mixed-site estimate. For indices $i,k,j,l$ bound the four absolute spectral factors at $E,E'$ by the geometric mean of the four positive product measures
$\mu_a(dE)\mu_b(dE')$, $a\in\{i,k\}, b\in\{j,l\}$, using any dominating scalar spectral measure for Radon–Nikodym derivatives. These mixed products are not return products. To justify the instantaneous assertion it therefore suffices to extend §4A to them.

⟨2⟩1. For fixed $a,b$, on a finite increasing square replace the weight $m_l(b)$ by at most $C m_l(a)$ outside a set of arbitrarily small *integrated* $m_l(b)$ mass uniformly for sufficiently large squares. Indeed use §4A step 3 substeps 1–2 at the single mark rooted at $b$, enlarging the fixed rectangle to contain a shortest path to $a$ and its one-layer buffer. To see the quantifiers, choose $n>\max(2^{55},4h,1/h)$ also larger than the fixed enlarged size $m$ and the path length. Cut energy and the $m$ potentials to $n$ (cost $(1+4h^2)/n^2+2m e^{-n^2/2}$), exterior self-energy at $n^{10}$ (cost $\le32M m^4 h^2 n^{-10}$), and the ratio modulus below $n^{-100m}$ (cost $\le2nM20^m n^{-44m}$ by the same cofactor proof). Thus take $C=n^{200m}$. Summing the other mark at cost one proves the replacement. For each fixed cutoff use §4A with the return at $a$ on open covers of null sets away from zero, sending its separate gap parameter to infinity after taking the volume limit. Then let the ratio cutoff tend to zero. This proves absolute continuity off zero of each mixed product after averaging. The positive products converge weakly by §2A. There is no assumption of pure point type in this argument.

⟨2⟩2. The arithmetic mean of those four product measures dominates the absolute cross measure. Thus its Fourier transform tends to its atom at zero by Riemann–Lebesgue. Density of matrix units and trace-norm contraction extend both limits. At any site the rank-one resolvent identity leaves its cyclic space invariant under changing its potential. The orthocomplement has a fixed countable point spectrum, invisible almost surely by the conditional density bound $M$ in §2A (Poisson approximation). Each visible eigenvalue has multiplicity one on the cyclic space. Intersect over sites. Each term in $\Psi(\rho)=\mathbb E\sum_\lambda P_\lambda\rho P_\lambda$ on a positive system-reference input is therefore a product of the rank-one system projection and the corresponding reference block, with trace sum bounded by the input trace. Integration gives the closed separable cone and a normal completely positive operation. Its trace is $\mathrm{Tr}(\rho\,\mathbb E P_{\rm pp})$, hence the criterion by positivity on countably many sites. With full trace, entry convergence implies trace norm convergence on positive inputs by cutting to finite output sets of small complementary trace (the off-block trace norm is bounded by the square root of the product of the two traces by factorisation through the positive square root). Extend by linearity.

⟨1⟩2. The Choi operator equals the Hilbert–Schmidt operator $\mathbb E\sum_\lambda |P_\lambda\rangle\!\rangle\langle\!\langle P_\lambda|$ by rank one. Thus it is a positive contraction, with kernel
\[
 \langle i|\Psi(E_{kl})|j\rangle=
 \mathbb E\sum_\lambda u_i\bar u_k\,\bar u_j u_l .                   \tag{7.1}
\]
It is symmetric within each of the two unbarred and barred pairs, conjugated by swapping the pairs, covariant under magnetic conjugation and zero at odd total checkerboard parity by §1A. Its partial trace is the expected atomic mass as before. In absolute value place the farthest pair together, then use Cauchy–Schwarz over probabilities and levels, giving $\sqrt{\Pi_{ij}\Pi_{kl}}$ for that pairing. Thus (2) there follows from §3, with either certified choice of constants.

⟨1⟩3. In the pure point regime $J,\sigma>0$ the vectors $H^m\delta_o$ are independent by the unique horizontal extremal path. The pinched launch has infinite rank samplewise, hence also in expectation by positivity on its kernel. The Choi square root commutes with the real structure $V\mapsto V^*$ on Hilbert–Schmidt space. Take its columns in a Hermitian orthonormal basis (diagonal units, normalised symmetric sums and imaginary differences). Their unvectorisations are Hermitian Hilbert–Schmidt Kraus operators, by the Gram identity on matrix units. The sum of their squares is $I$ strongly by trace preservation. Countably many are necessary by the output rank. A fixed Hilbert–Schmidt operator is fixed almost surely by each sample pinching because these are orthogonal projections and the mean of the squared defects is zero. It commutes with $H$ on its domain by the spectral theorem. In entries the independent Gaussian difference multiplying an off-diagonal entry forces that entry to vanish, then every link forces equality of diagonal entries. The only scalar Hilbert–Schmidt operator on the plane is zero.

⟨2⟩1. For bounded fixed observables at $\sigma/J\ge11.249903$ the proof in `d-structure` step 9 uses only the population kernel and positive pinching. Indeed $m_2=\sum_z |z|_1^2\Pi_{zo}\le4U_h r(1+r)/(1-r)^2$ for $r=\sqrt\nu$ by (3.1). On a real diagonal cutoff the Dirichlet form is $\frac12\sum_{x,z}\Pi_{zo}|f(x+z)-f(x)|^2$, bounded by $m_2/2$ times the sum over unit positive-coordinate edges by path telescoping. For $f=[1-\log(1+|x|_\infty)/\log(m+1)]_+$ that edge sum is $\le8(1+\log m)/\log^2(m+1)$. Cauchy–Schwarz with $I-s\Psi$, then $s\uparrow1,m\to\infty$, gives $\sum_{k\ge0}\mathrm{Tr}(A\Psi^k(A))=\infty$ for every nonzero positive rank-one $A$ by testing with these cutoffs. The nonnegative Schwarz defect of a fixed $B$ has bounded telescoping partial sums under $\Psi$, hence cannot dominate any such $A$ and is zero. It equals $\mathbb E\sum [B,P_\lambda]^*[B,P_\lambda]$. The same commutation calculation proves scalarity.

⟨1⟩4. The isometry $f\mapsto(P_k(v)f)_{v,k}$ with environment $L^2(d\mathbb P\times\#)$ gives antidegradability by reading this label and preparing the corresponding rank-one projection. A measurable enumeration can be taken from the jumps of a positive summable mixture of the site spectral distributions, ordering by decreasing jump then location. Unused labels can prepare any fixed state. The old nondegradability argument via antisymmetric matrices no longer applies. Instead let
$X=[H,\mathcal P_i]=[-JA_\phi,\mathcal P_i]$, deterministic and finite support. Its diagonal in every sample energy basis is zero, so $\Psi(X)=0$. Degradability would force the complementary channel also to vanish on $X$ (a larger dilation just embeds the minimal environment). In this representation its kernel is $\mathrm{Tr}(P_k(v) X P_l(w))$ for two independent samples. This is a Hilbert–Schmidt kernel by the isometry applied to the finite-rank expansion of $X$. It would vanish almost everywhere. Multiply by the respective two eigenvalues and sum. For the trace of a summand of $X$ of the form $|a\rangle\langle b|$ use $\langle P_l(w)b,P_k(v)a\rangle$. Rectangular partial sums converge by norm convergence of each eigenvalue-weighted vector series, because the two site vectors are in their operator domains. Thus $\mathrm{Tr}(H(v)XH(w))=0$ almost surely. Yet its coefficient of $v_i$ is $\sigma\langle i|XH(w)|i\rangle=-\sigma J^2\deg(i)$, a contradiction. At $J=0$ the copy-isometry statement of that node is unchanged.

⟨1⟩5. For a horizontal bond from $o$ to $j=e_1$, set $z_\lambda=\bar a_{jo}u_j\bar u_o$. If the perpendicular Hermitian quadrature $Y=i(a_{jo}E_{jo}-\bar a_{jo}E_{oj})$ were killed then $\mathrm{Tr}(Y\Psi(Y))=4\mathbb E\sum(\Im z_\lambda)^2=0$. In the pure point regime this forces $\Im(\bar a_{jo}(H^4)_{jo})=0$ almost surely by spectral expansion on site vectors in the domain of every power. In the polynomial for this matrix element the coefficient of $v_{e_2}$ in its imaginary part comes solely from the three-hop upper bypass and a dwell there (a retracing walk has real transport relative to the direct edge). It has modulus $\sigma J^3|\sin\phi|$, impossible for a Gaussian field if nonzero. This also disproves full permutation symmetry in a gauge with this bond real. For $0,\pi$ a real gauge exists and the real symmetry and removal hold in it.

**7B. PROVED.** For $h\le2^{-64}$ on every finite induced patch or the plane set
\[
 \begin{split}
 p&=\sqrt\pi\,h/2,\quad K_*=4h+\sqrt{8\ell},\quad B_*=200\cdot3^{51},\\
 \beta_*&=10^8(1+K_*)h^{5/4}+4 B_* h^4,\\
 D(h)&=4\cdot81^6\beta_*+4\sqrt{B_*}\sum_{n\ge40}(2n+1)^6 h^{n/8}.
 \end{split}
\]
For $e=\{i,j\}$ take $X_e=a_{ji}E_{ji}+\bar a_{ji}E_{ij}$, $Z_e=\mathcal P_i-\mathcal P_j$. Then
\[
 \left\|\Psi-\Delta-p\sum_e (X_e\,\cdot\, X_e-Z_e\,\cdot\, Z_e)\right\|_\diamond
 \le D(h),\qquad D(h)\le h/100\quad(h\le2^{-512}).                      \tag{7.2}
\]
Thus `d-plateau` (a)–(e) hold with these changes, except for the exact removal just refuted. In particular the leading coherence test is $\Psi(E_{ij})=p(E_{ij}+a_{ji}^2 E_{ji})+$ trace-norm error $\le D(h)$ on neighbours. The lattice distance to site pinching is within $D(h)$ of $4\sqrt\pi h$.

⟨1⟩1. `d-four-site` (a) follows from 7A and §3 with $s=6/7$ since $\nu\le h^{1/2}$ and $U_h\le B_*$. In steps 2–3 there Hölder and the maximal-modulus centre argument use absolute values. In detail the large-energy and far-centre costs are $2h^4,B_*h^{10}$. Near a centre $r$ the ratio is bounded by $\min(1,4h/|v_i-E|)$. For at least three displayed sites keep two such factors at different noncentres, using $s=3/4,c_s<5$ after scalar averaging at $r$. For just two nonadjacent sites with one the centre use the other equation and one more hop to two distinct noncentres, at cost $\le4M4^s c_s^2 h^{2s}$ per energy. Thus $10^7 K_* h^{3/2}$ bounds the near-centre part over at most $4\cdot81^2$ centres. Three-one on a bond vanishes by parity. For the population, steps 4–6 there use the radius-40 comparison of §2A costing $4h^4+1000K_*h^{10}$, then (2.1). On a bad sea at distance $<h^{1/4}$ from the energy the conditional cost of comparison after averaging is $\le4\cdot81^2h^{5/4}+160h^{3/2}$ per energy using $\mathbb E|g-ha_{ji}|^{3/4}\le160h^{3/2}$. Else $\|G_c\|\le2h^{-1/4}$, so $\big||g|-h\big|\le8h^{7/4}$ and both response norms are $\le4h^{3/4}$. The same truncated $r$ integral as there costs $12h^{5/4}+\pi(48h^{7/4}+64h^{5/2})$ per energy. Include $2h^4+2\pi h^5$ tails. The reference $\pi h\int\rho^2=p$ is unchanged.

⟨1⟩2. One two-pair moment is new. With $z_\lambda$ as in 7A for the indicated bond,
\[
 |z_\lambda^2-|z_\lambda|^2|=2|z_\lambda||\Im z_\lambda|
 \le2\sum_{k\sim i,\ k\ne j}|u_i|^2 |u_j| |u_k|.
\]
This follows from the imaginary part of the site equation times $\bar u_i$ (current conservation). Six times the three-site bound of step 1 plus the population comparison there is $\le\beta_*$, by $h^{1/4}\le2^{-16}$ and $h^6\le2^{-384}$. Hence the replacement $p a_{ji}^2$ costs at most the original error. Trace preservation supplies the all-equal coefficient. For offset triples of diameter below 40 the count is $\le81^6$, beyond it $\le(2n+1)^6$ with cost per triple $\sqrt{B_*}h^{n/8}$. Each offset acts by a shift, diagonal extraction, bounded multiplication and two partial shifts, so its diamond norm is at most its coefficient supremum even with complex entries. The all-equal error is bounded by the sum of the population errors. This proves (7.2), with the geometric tail ratio $\le(83/81)^6h^{1/8}<1/2$ and the same arithmetic for $D/h$ as `d-plateau` step 2. The state reduction in `d-structure` (e) uses the Hermitian doubled block, positive and negative parts, purification and site truncation, all valid without reality.

⟨1⟩3. Both positive sums in (7.2) have norm $\max\deg$ by their squared Stinespring columns $\sum_e(\mathcal P_i+\mathcal P_j)$. Their difference attains $2\max\deg$ on a site of maximal degree, by disjoint supports. On each of the four coordinate parity matchings pinch in $(|i\rangle\pm a_{ji}|j\rangle)/\sqrt2$ and unmatched singletons. This is $(I_e\,\cdot\, I_e+X_e\,\cdot\, X_e)/2$ on the pair, $I_e=\mathcal P_i+\mathcal P_j$. Subtracting site pinching there gives half the summand in (7.2). Thus the weights are $1-8p$ on site pinching and $2p$ on each matching.

**7C. PROVED.** The first operational field dependence for coherent tests is the doubled holonomy at order $h$. The first-order map alone is blind to $\phi$ modulo $\pi$. For a site launch an independent chiral signal is already present at order $h^2$. For $a=e_1,b=e_2,c=e_1+e_2$, let $t_{ab}=a_{ac}a_{cb}$ denote transport from $b$ through $c$ to $a$. Then
\[
 \bar t_{ab}\,\Psi(\mathcal P_o)_{ab}
   = e^{i\phi}\frac{\pi}{6\sqrt3}\,h^2+\varepsilon,\quad
 |\varepsilon|\le 10^{30}(1+\ell)^4 h^{2.1}\qquad(h\le2^{-64}).          \tag{7.3}
\]
In particular the imaginary part is odd in field, positive to this order for $0<\phi<\pi$ with this orientation. It is an interferometric observable. It is **not** a circulating nearest-neighbour current.

⟨1⟩1. To see the order-$h$ signal fix a tree reference on three sides of a plaquette and express states and tests using its transports (equivalently gauge those links to one). On the closing edge orient so the relative link is $e^{i\phi}$. Prepare $(|i\rangle+|j\rangle)/\sqrt2$ in this reference. The $ji$ element of the output is $p(1+e^{2i\phi})/2$ to the accuracy of (7.2). For any pair of sites a binary test with effect $(I+e^{-i\vartheta}E_{ij}+e^{i\vartheta}E_{ji})/2$ measures $1/2+\Re(e^{-i\vartheta}B_{ji})$ in that reference. Choose $\vartheta$ along the complex difference. The probability separation for fields $\phi,\phi'$ is $p|\sin(\phi-\phi')|$ within $D(h)$ since each traceless output error costs at most $D(h)/2$. For equal priors the excess success probability over $1/2$ is half this separation. In particular use $|\sin2\phi|$ or $|\sin\phi|$ for the two comparisons asked for. The reference is part of the protocol, transformed along with the links. A doubled link is not separately a gauge invariant. On a tree (7.2) has no field parameter, and changing the field by $\pi$ in Landau gauge changes only signs of links so gives exactly the same leading channel.

⟨1⟩2. To prove (7.3) take the radius-40 box using §2A on normalised superpositions of $a,b$, costing at most $4(4h^4+1000K_*h^{10})$ by polarisation. Gauge the two launch bonds to one. Cut energies at $K_*$ with cost $2h^4$ by Hölder. Remove any mark with some site outside $\{o,a,b\}$ within $h^{1/4}$ of $E$. Use the centre argument of 7B on the product $|u_o|^2|u_a||u_b|$ with $s=.95,c_s\le21$. For a centre in the triple keep the other two factors and pay the extra site probability $2M h^{1/4}$ independently, summing over at most $81^2$ sites. For a centre outside it keep all three factors and drop the event. Including the energy interval and all centres, this costs at most $10^{16}(1+K_*)h^{2.15}$. This estimate is on the full two-dimensional patch.

⟨1⟩3. At fixed marked $E$ average the root potential. Put $u=v_a-E,v=v_b-E$, $D_2=\mathrm{diag}(u,v)$. For the vector with root coordinate one write $r$ for the coordinates on $a,b$ and $q$ for all remaining coordinates. The two other launch neighbours also couple to the root. Thus the exact formulas to use are
\[
 r=(D_2-h^2 K)^{-1}\big[h(1,1)^t+h^2 k\big],\quad \|k\|\le32h^{-1/4},\quad
 \|q\|\le8h^{3/4}(1+\|r\|).
\]
The averaged integrand is $\rho(E+\zeta)r_a\bar r_b/(1+\|r\|^2+\|q\|^2)$, $|\zeta|\le4h(\|r\|+\|q\|)$ by the root equation. If either detuning has modulus $\le h^{1.1}$ the normalised product is bounded by $\min(1,4h/|\text{other detuning}|)$ by the site equation on a unit vector. Integrating gives at most $40h^{2.1}(1+\ell)$ per energy for either the exact or the bare expression.

⟨2⟩1. Otherwise $\|r\|\le4h^{-.1}$ by inversion and each coordinate equals $h/u$ or $h/v$ with relative error $\le200h^{.65}$ by its equation. The denominator then differs relatively from $1+h^2/u^2+h^2/v^2$ by at most $2000h^{.65}$ and $|\zeta|\le32h^{.9}$. Replacing by the bare expression therefore costs $\le10^6 h^{2.65}(1+\ell)^2$ per energy by integrating the two reciprocal absolute values with these cutoffs. Removing the sea restriction in the bare integral costs at most $10^7h^{2.25}(1+\ell)^2$ off the tiny intervals, by the independent site bound. The bare tails in $E$ are bounded by $2h^4$ using the density at the root and a normalised product at most one. These errors fit (7.3).

⟨1⟩4. The bare integral divided by $h^2$ is
\[
 \int\rho(E)\rho(E+u)\rho(E+v)
 \frac{uv}{u^2v^2+h^2(u^2+v^2)}\,dE\,du\,dv .
\]
On the positive quadrant replace each shifted density by its odd difference using the two sign sums. Its quotient by the variable has absolute integral at most four, bounded by two below one. Removing the regularisation now costs $\le 16\sqrt h+32h$ by splitting either variable at $\sqrt h$. The limit is $\int\rho(E) A(E)^2\,dE$ with $A=\mathrm{PV}\int\rho(E+u)\,du/u$. For $m(z)=\int\rho(v)/(v-z)\,dv$, $\int_\mathbb R m(E+i\eta)^3\,dE=0$ for $\eta>0$ by closing above (on the arc use the Gaussian tail for $|v|>|z|/2$ and $1/\eta$ there). The boundary value is $A+i\pi\rho$, by subtracting $\rho(E)$ on $|u|<1$ and the Poisson formula. Passage under the integral follows from boundedness on compact intervals and $|m(E+i\eta)|\le 100/(1+|E|)$ for $0<\eta\le1$ by the same subtraction, splitting also at $|u|=|E|/2$ and using Gaussian decay. The imaginary part gives $\int\rho A^2=(\pi^2/3)\int\rho^3=\pi/(6\sqrt3)$. Restore the two launch links and divide by $t_{ab}$, leaving the positive plaquette phase in (7.3).

⟨1⟩5. With the binary quadrature above on $a,b$ in the alternate-path reference, the probability separations are
\[
 \frac{\pi}{3\sqrt3}h^2|\sin\phi| \quad(\phi,-\phi),\qquad
 \frac{\pi}{3\sqrt3}h^2|\sin(\phi/2)| \quad(\phi,0),
\]
within twice the error of (7.3). The first uses the imaginary quadrature. The second uses the direction of $e^{i\phi}-1$. These cover the blind spots of the coherent first-order test, except where the fields themselves agree. This is an achievable bias, with no second-order optimality assertion. A test of population alone can also see $\pi$ versus zero at order $h^2$ by (5.3).


## 8. Finite times and Fourier modes

### 8A. Finite-time certificates (PROVED changes, no new magnetic trial data)

⟨1⟩1. In `ft-certificate` (a) the direct integral, multiplication domain, Hermite ladder, finite list of neighbours and parity transform are valid as written with $A_\phi$ since only $\|A_\phi\|\le4$ was needed. After parity removal the generator is skew-**Hermitian**. Its hopping entries are the old entries times $a_{ji}$. It need not be real or preserve the two linear reflection constraints. A complex bond appears already on the second hop from zero. A unitary reflection with site phases would have to equate every plaquette to its conjugate, impossible for $\sin\phi\ne0$. At $\pi$ use signed hopping, real in the Landau gauge, also invariant under the two axial reflections there.

⟨1⟩2. A replacement for (b)–(d) is to keep individual configurations, with real and imaginary parts as two real coordinates. Use the block
$\left(\begin{smallmatrix}\Re c&-\Im c\\\Im c&\Re c\end{smallmatrix}\right)$ for each complex coefficient $c$, the negative transpose for the reverse generator edge. This preserves skew-adjointness, Euclidean norm and every scalar shell weight. With $n$ complex sites use $2n$ real coordinates, unit orbit weights, and in (2) replace $\lceil\sqrt{8n}\rceil_+$ by $\lfloor\sqrt{2n}\rfloor+1$. If approximate links have modulus error in the **complex difference** at most $\epsilon_A$ (use conjugate reverse approximations), replace $2/\mathsf C$ by $2/\mathsf C+4\epsilon_A$ and take $K=4(1+\epsilon_A)+5(1+\lfloor\sqrt{m_*}\rfloor)$ for maximum retained occupation degree $m_*$. Indeed the row and column sums of absolute block norm errors are bounded by these constants for the rounding and total operator respectively on inputs in the finite list. Truncation toward zero in the recurrence costs $\sqrt{2n}$ per coefficient in integer units, multiplied by $k/h_{\rm c}$ on differentiation. Include the entire one-step exterior of the approximated matrix. Its polynomial norm can be integrated by the real Gram formula (9) there on both coordinates or bounded by the sum of coefficient norms. Thus (2) bounds the remaining error, including error on exterior edges. Use $\delta=(\lfloor\sqrt{2n}\rfloor+4)/\mathsf S$ for (4).

⟨2⟩1. The error equation in a diagonal metric uses the real part of the inner product. Horizontal hopping across adjacent coordinate shells has block norm $\le1$ except for the first folded pair of norm $\sqrt2$, by disjoint edges on each side. All within-shell terms commute with scalar weights. Thus the same positive tridiagonal barrier test bounds the derivative of the weighted error norm by the weighted residual norm. Cauchy–Schwarz in the cell gives (3). Differentiating the real inner product of backward trial and forward error cancels the exact generator. The exterior forward polynomial is orthogonal to the backward list, the remaining term costs $4\epsilon_i$, and the weighted dual norm times the forward bound in (3) gives the factor $1/\sqrt2<.708$ from the cell mean square of elapsed time's square root. This gives (5) with real part on the left, sufficient in (6),(7). Expanding the quadratic form, subtracting $cI$, and completing squares in each shell gives exactly their same upper bounds. The two directions still give equal probabilities after averaging.

⟨1⟩3. In (e) and `fc-budget` the continuation inequality itself uses the preceding derivative bound and a bound on the mean coordinate moment. The frozen Gram data must be rechecked with magnetic hopping. One universally valid replacement is $\mathsf f(m)=2m$. In hopping units $X_1 U_z-U_z X_1$ is the Duhamel integral with $[X_1,H/J]$ inserted. In the covariant Hilbert space of step 8B below its norm is at most $|z|\sqrt2$, since the two horizontal current entries have modulus one. Squaring gives $\mathfrak M_2(z)\le2z^2$, hence the claimed mean including pauses. This proves validity of (8) with that replacement. Alternatively the Gram proof works with real parts of complex inner products and recomputed data. For example $[A_{\rm vert},[X_1,A_{\rm horiz}]]$ now has nonzero diagonal-step entries proportional to $1-e^{i\phi}$.

⟨1⟩4. **Transfer of the printed curve near zero.** Let $\delta_\phi$ be circular distance to zero in radians. A direct, uniform version of `fc-curve` is
\[
 P_{10}(t;\phi)\le
 \min\{1,\,(\sqrt{U(T)}+\sqrt2\,\delta_\phi T^2)^2\},
 \qquad |Jt|\le T,\quad \sigma/J=2.309 .
\]
Indeed the vertical hopping difference in Landau gauge on $f$ has norm $\le2\delta_\phi\|X_1 f\|$. Apply Duhamel to the launch in mean squared norm, using the preceding moment estimate inside the integral. The amplitude discrepancy is at most $\sqrt2\,\delta_\phi z^2$, proving the result by projection. In particular at $T=4.700$, $U=.009961368$, the width is still below $.01$ for $\delta_\phi\le6\cdot10^{-6}$ by squaring. For the `df-grid` intervals add $\sqrt2\,\delta_\phi z^2$ on either side for a mask and twice that for a signed mode or collision (total variation between position laws is bounded by the norm difference of unit vectors, and product total variation by the sum). This does not certify the old unmodified tables at arbitrary flux.

### 8B. What replaces the Fourier fibres (PROVED)

⟨1⟩1. The magnetic translations in this gauge are
$T_z|x\rangle=e^{i\phi z_1 x_2}|x+z\rangle$.
Their commutator is scalar, their conjugations commute, and translating the iid field gives channel covariance. In any other gauge conjugate the $T_z$ as well. On Hilbert–Schmidt kernels use
\[
 (\mathcal W_\phi B)(q,r)=\sum_y e^{-iq\cdot y-i\phi y_1r_2}B_{y+r,y}.
\]
It is unitary onto $L^2(dq/(2\pi)^2;\ell^2_r)$ by Parseval. The magnetic conjugations become $e^{-iq\cdot z}$. In particular the channel has fibres $B_t^\phi(q)$ given on matrix indices by
\[
 (B_t^\phi(q))_{rs}=
 \sum_y e^{-iq\cdot y-i\phi y_1r_2}\,
       \langle y+r|\Phi_t(E_{s0})|y\rangle .                         \tag{8.1}
\]
To see this, translate $E_{s0}$ to $E_{x+s,x}$ and cancel the two phases in $\mathcal W_\phi$. Absolute row and column sums for each walk order are bounded by $(8z)^m/m!$ with $z=J|t|$, using the two independent paths starting from the two fixed endpoints, or reversing both paths. Each summand displaces the anchor by at most $m$. Thus every fibre is norm continuous in $q$, contractive on $\ell^2$ by the global Hilbert–Schmidt contraction and this continuity, with adjoint $B_{-t}^\phi(q)$. The $00$ entry is exactly $F(q,t)=\widehat p_t(q)$. The norm comparison by essential supremum in `fb-fibres` (f)(i) is unchanged. For the obstruction `fb-diamond` use random conjugations by $T_{(m,0)}$. The same signs have disjoint output supports on the site input and the fibres are the same scalar polynomials, giving diamond distance two and fibre norm $\le2\sqrt{2/N}$.

⟨1⟩2. At zero transfer the deterministic covariant operators are generated by
$R_s|y\rangle=e^{i\phi y_1s_2}|y+s\rangle$. They commute with the $T_z$ and obey $R_rR_s=e^{i\phi s_1r_2}R_{r+s}$. They are orthonormal in trace per site and span its Hilbert space by the column at zero. Thus their product is a twisted convolution. The mean wave is $M_t=\sum_s m_s R_s$, $m_s=\mathbb E(U_t)_{s0}$, absolutely convergent by the walk bound. The split into $M_t\,\cdot\,M_t^*$ and the covariance of $U_t-M_t$ is still completely positive. Coefficients of the centred covariance use transport back to the origin at each anchor. Their absolute sum over endpoints and anchor difference is $\le2(1+4z)^2e^{8z}$ by the proof of `fb-fibres` (b): two walks of lengths $n,m$ with disjoint sites have zero covariance by independence and at most $(n+1)(m+1)$ relative translations can intersect. The covariance Fourier matrix is positive by taking finite squared sums against plane-wave weights on growing boxes and dividing by volume. Inserting transports in that expansion, or directly using (8.1), is necessary.

⟨2⟩1. For $\phi\ne0$ the ordinary Fourier multiplier assertion fails even in first derivative since $M'_0=iJA_\phi$ on finite support and its vertical entry depends on $x_1$. Likewise the channel derivative on matrix units is $iJ[A_\phi,\cdot]$ and is not ordinarily translation covariant. Thus the scalar forward atom plus density and the scalar momentum $L^p$ assertions of `fb-fibres`, `fb-coherent` do not transfer in those coordinates. A rational flux with denominator $q_0$ admits partial recovery by grouping $x_1=q_0m+r$. Ordinary cell Fourier transform then makes $M_t$ a $q_0$ by $q_0$ contraction matrix since the two cell translations commute with it. An input vector in a fibre of this cell transform must include its internal component. The $J=0$ dephasing formula is unchanged. Clean evolution is conjugation by the magnetic clean unitary with this same twisted product. Conjugation of the field and the square symmetries act as in §1A, with time reversal under antiunitary conjugation.

⟨2⟩2. There is also a bounded-operator version of (8.1). Write $D_q|x\rangle=e^{iq\cdot x}|x\rangle$. The space of bounded eigenoperators at $q$ is $B D_q$ with $B$ commuting with every $T_z$, by conjugating by translations and cancelling the character. It has the operator norm of $B$. The channel is contractive there by averaging unitaries, as is the reverse channel. Pairing these spaces using trace per site gives the dual trace-norm contraction (use the adjoint formula on finite sums of $R_s$ and extend, or pair directly in the covariant algebra). For clarity about this trace, for covariant random kernels with $\|B\|_2^2=\mathbb E\sum_x |B_{x0}|^2$ the same sum over the zero row has the same value by translation. Reindexing $\mathbb E\sum_x B_{0x}C_{x0}$ gives cyclicity by Cauchy–Schwarz. Left and right multiplication by covariant unitaries are isometries, by the column and row versions respectively. For character spaces the same cyclicity holds for a product of opposite characters. Taking the supremum over contractions gives trace norm by polar decomposition within these spaces (the absolute value has zero character). This proves the claimed contraction without interpreting a twisted Fourier series as an ordinary positive density.

⟨1⟩3. For the zero-transfer plateau of `fb-plateau`, work in the preceding Hilbert completion of covariant random operators. Conjugation by $U_t$ is a strongly continuous unitary group there. Strong continuity on the left follows by dominated convergence on the random column, on the right by adjoints. Projection onto deterministic columns is expectation. Thus the zero fibre is a compression of this group. Its ordinary-window limit is strongly the compression of the fixed-space projection by bounded convergence of the scalar spectral multiplier. It preserves the identity, the trace and positivity on bounded positive inputs, the latter by convergence of entries and uniform operator bounds. The fixed space contains $I,H$ with norms $1,\sqrt{4J^2+\sigma^2}$ and zero inner product (truncate $H$ spectrally in mean square). Hence
\[
 \langle B,B^\phi_\infty(0) B\rangle\ge
 |\mathcal T B|^2+|\mathcal T(-JA_\phi B)|^2/(4J^2+\sigma^2).
\]
Use any nonzero projection in this algebra for a bin, dividing by its trace. Under (3.1), the kernel at the plateau is (8.1) with (7.1) in place of its time entries. Indeed Cauchy–Schwarz for the two time amplitudes bounds the summand by the geometric mean of the two displacement tail bounds, summable in $y$ for fixed $r,s$. The plateau sum over all three offsets is absolutely convergent by the diameter bound in 7A and polynomial counting. On a finite compatible torus (total flux an integer multiple of $2\pi$) the rank-one formula in any chosen orthonormal basis still gives the product of two squared moduli in `fb-plateau` (2). The ordinary reversed-momentum equality in (3) fails as a gauge-independent statement. Take a side-four torus with $\phi=\pi/2$, $k=(\pi/2,0)$ and ordinary normalised plane waves. Put $I_j(k)=|\langle k|u_j\rangle|^2$. If the forward/reversed equalities held at both signs of $k$, the two equalities $\mathbb E\sum_j I_j(\pm k)^2=\mathbb E\sum_j I_j(k)I_j(-k)$ would imply $\mathbb E\sum_j(I_j(k)-I_j(-k))^2=0$. Now integrate this nonnegative quantity also over site rephasings, keeping the plane waves fixed. For horizontally adjacent $i,l$ the Fourier coefficient of the intensity difference in the phase difference $\theta_i-\theta_l$ is $u_j(i)\bar u_j(l)(e^{-ik\cdot(i-l)}-e^{ik\cdot(i-l)})/16$, almost surely nonzero by §2A. Parseval and Fubini give a strictly positive integral. Some fixed gauge therefore violates the claimed pair of equalities. Ordinary plane-wave bins held fixed under a gauge change are not invariant tests.

⟨1⟩4. **Coherent estimates.** The bridge Gaussian expectation and the compensator in `fb-bridge` give exactly the same residence factor at every order, multiplying each walk by its transport, with $R_s$ for its displacement. Absolute convergence and the interpolation tail use $|a(P)|=1$. The east/north subseries of the **absolute** majorant of `fb-majorant` remains an obstruction. The estimate of `fb-strong` (1) holds for $\|M_t\|$ with $w=\sigma/J>4\sqrt{\pi/2}$ and $\varpi_{\rm b}=\min(1/4,(w/4-\sqrt{\pi/2})/6)$. Indeed each dwell's squared length enters the residence penalty, summed lengths at the same site only increase its square. Bound by the product of the single-dwell Gaussians, multiply by $e^{\varpi_{\rm b}\sigma |t|}$ and use one sup norm $e^{\varpi_{\rm b}^2/2}$ and the remaining $L^1$ norms $\le(\sqrt{\pi/2}+3\varpi_{\rm b})/\sigma$ as there. This bounds the absolute kernel sums in both directions. The radial contour shift of `fb-beam` steps 1–3 acts only on diagonal variables. Its norm cost is unchanged, and the propagation estimate uses absolute hopping across the four directed boundaries and the dissipative sign of the shifted diagonal. Thus $\|M_t\delta_o\|\le\min(1,C(1+z)^{-\eta})$ with $\gamma=wb/3\le1,\eta=\gamma-4b^2>0,C=e^{b^2/18}4^{4b^2}2^\gamma(1+3\gamma e^{-3/2})$, in particular $C\le1.164816,\eta=w^2/144$ at $w=2.309,b=w/24$. Its squared norm is the trace per site of $M_t^*M_t$, so aperture bounds hold with a bounded positive density in that trace.

⟨2⟩1. In `fb-enclosure` (a) replace the scalar characteristic function by $\langle f,M_t f\rangle$ for an arbitrary unit vector. The averaged spectral measure is positive. For the hopping-coupling interpolation, first work on a finite open patch. A Trotter product with each hopping separately exponentiated has frequencies in $[-4z,4z]$ for a common coefficient or $[-2z,2z]^2$ for the two directional coefficients. Indeed each directional exponential is a spectral sum, and each occurs for total time $z$ with norm of generator at most two. This needs no commutation of directions. The products are bounded by one on real parameters. Thus the integrable-kernel multiplier proof there gives the same Bessel reconstruction bounds termwise and in the limits, by dominated convergence and the summable uniform tail. Mixed derivatives at zero are the direction-counted walk integrals by the convergent expansion. The checked scalar grid and sorted walk counts cannot be used for the magnetic coherent output without sorting by transport or enclosing it. Already the four-step return has oriented plaquette contributions proportional to $\cos\phi$.

⟨2⟩2. In `fb-temporal` periodically repeat **only the random potential** of side $L$ on the plane, keeping the exact magnetic hopping. Every walk of length $<L$ has the same disorder expectation as on the plane. For $L=\lceil16s\rceil$ the bounded hopping Duhamel remainder is $\le2(4s)^L/L!\le2(3/4)^{16s}$ for the difference through time $s$. The common Gaussian mean still has variance $w^2/L^2$ in hopping units. Hence the scalar convolution argument there applies to every vector spectral probability, uniformly. In particular for $w=2.309,s\ge1$ the mean of $|\langle f,M_{u/J} f\rangle|^2$ over $[0,s]$ is bounded by $4[1-(8/340)(w/(68\pi))^4]^{\lfloor\log_2(2s)\rfloor}$ and the vector measures are atomless. For the instantaneous ceiling use the two-direction interpolation of the preceding paragraph, now for arbitrary matrix elements between two unit vectors. Below degree $L$ in each variable no site aliases along the walk. The high-mode estimate by $\mathfrak A_L,b_L$ of (2) applies with the same constants. Taking a supremum gives (2) for the operator norm and $\limsup_{z\to\infty}\|M_t\|\le e^{-w^2/8}$. The root marginal statement is ordinary spectral averaging at $o$. These estimates distinguish the supremum of time averages from an average of suprema.


### 8C. Density Fourier modes (PROVED changes)

⟨1⟩1. `df-transfer`, `df-gap`, `df-existence` transfer with the same statements. Translation of a site input cancels the magnetic phases on the diagonal. Thus $P_t(x,y)=p_t(x-y)$ and the diagonal readout of an input $D_q$ is $F(q,t)D_q$. By §1A the laws are square symmetric. The orbit convex bounds, $\sin^2(nx)\le n^2\sin^2 x$ moment bound, triangular frequency average and Parseval in `df-transfer` are now literally arguments for these same probability laws. The counterexamples of `df-existence` are statements about sequences of laws.

⟨2⟩1. In an open square $\Lambda$ take the energy differences weighted by $|\langle u_i,D_q u_j\rangle|^2/|\Lambda|$, averaged and symmetrised. This is a probability measure. Its cosine transform converges to $F(q,t)$ since the inner-site trace is the plane population sum up to the absolute walk tail in §1B beyond the distance to the boundary, and any fixed boundary layer is negligible. The second moment is the normalised Hilbert–Schmidt commutator square $\le4J^2\beta(q)$ where $\beta(q)=2-\cos q_1-\cos q_2$. Thus tightness and Fourier uniqueness give the same symmetric positive gap law $\mu_q$. Symmetrisation costs nothing in the limit by §1A. Consequently the zero atom $K(q)$ is the decreasing-clock limit by $\lambda^2/(\lambda^2+\omega^2)$ and the ordinary-window limit by sinc. As in that node step 3 the clock is continuous in $q$, hence $K$ upper semicontinuous. Its Fourier coefficients are the atomic populations by §4A and dominated convergence, giving $K=\widehat\Pi$ almost everywhere and $K\ge\widehat\Pi$ everywhere. The missing mass bounds, tightness equivalences and collision arguments need only §4A, square symmetry, positivity and Parseval. In particular every nonzero spatial orbit has size at least four, which gives the same $m_0^2/4$ bound on excess instantaneous collision when the missing mass is $m_0$. Convergence of collisions of the averaged laws follows by dominated convergence of the squared Fourier transforms. The mean of instantaneous collisions uses the zero difference atom of $\mu_q\otimes\mu_q$.

⟨1⟩2. In `df-strong` (a)–(d) the same constants apply. A two-site edge subseries is gauged by $X_e$ of 7B, so in the operator formula of `d-hopping` and `fb-coherent` use this $X_e$ everywhere, including the current term $i\mathfrak g(a)(X_e\,\cdot\,I_e-I_e\,\cdot\,X_e)$. The absolute error count in hopping order uses products of phases of modulus one and the same diagonal offset maps of 7B. The diagonal Fourier readout therefore keeps $\mathfrak p(a)=\sqrt\pi\int_0^a\mathcal J_0(2s)ds$ with multiplier $2\beta(q)$ and the error $r(a,h)$ of that node. Integrating gives (2) there and (7.2) gives (3). For (4) every connected union of at most three sites is a tree, so walks from the same origin to the same landing have equal transport there. Higher unions are bounded in modulus in (5),(6), proving transfer also at second order for fixed $a$. This is consistent with the later time scale of (5.3).

⟨1⟩3. `df-floors` requires changes. Its return and all-mode majority floors $>7\cdot10^{-16}$ at $w=2.309$ persist. The scalar tested ratio $(6.1,11/12,3.759)$ from `z-retention` (f) is already valid for complex shifts by the positive mixture in `h-bands` step 2. Thus the absolute killed-walk iteration with $\mathcal Q<.4942$ and the five-term closed-walk denominator gives $\mathbb E\|\mathbf q_E\|^{11/12}<.846$ on $[6.1,6.25]$. On $\|\mathbf q_E\|\le.88$ the root shift location has modulus $\le6.25+2h\cdot.88<7.02$. Root averaging gives majority probability at least $.15(7.9\cdot10^{-12})(1-.846/.88)$. The reverse triangle inequality on the root spectral masses and on the diagonal-mode expectation of each distinct majority state gives in both tests this probability times $[(1-.88^2)/(1+.88^2)]^2$. The open-square limit in step 1 and continuity of $\widehat\Pi$ give the same lower bounds on return, $F^\lambda,K,\widehat\Pi$. In particular $C_t,C_\Pi>(7\cdot10^{-16})^2$. I do **not** import the sharper collision numbers of (a),(d). Their retention and return data use fitted polynomial Gram bounds with field-dependent moments (`z-retention` step 4, `fm-return` (c)). Even when the positive monomial moments decrease, a polynomial square with signed cross coefficients needs a new check.

⟨2⟩1. Here is an actual failure of the zero-field upper fourth moment in (c). Set $\beta_i=1-\cos q_i$. The exact fourth moment is
\[
 m_4^\phi=24J^4(\beta_1^2+\beta_2^2)+96J^4\beta_1\beta_2+
 2\sigma^2 m_2+16J^4(1-\cos\phi)(\beta_1+\beta_2-3\beta_1\beta_2),
 \qquad m_2=4J^2(\beta_1+\beta_2).                                    \tag{8.2}
\]
Indeed the second commutator square gives the fourth moment, with centred field variance term $2\sigma^2m_2$ as there. To see equality in the volume limit, the sixth moments are uniformly bounded by the squared norm per site of the third commutator. Each column has at most $8\cdot5^3$ weighted path terms, each with squared mean norm $\le15\max(J,\sigma)^6$ by the Gaussian sixth moment and Hölder. This proves uniform integrability. Only the four diagonal two-step displacements have interference in the clean double commutator (backtracks have phase one). Put $A=e^{\pm iq_1}$, $B=e^{\pm iq_2}$. The amplitudes divided by $J^2$ and a common phase are $1+AB-2A$ and $1+AB-2B$, with a relative factor $e^{\pm i\phi}$ set by orientation. The real part of their product with one conjugated is $4\beta_1\beta_2-|B-A|^2$, by taking sum and difference. Imaginary cross terms cancel between opposite displacements, which reverse both step signs and preserve the area sign. Summing the change gives the last term of (8.2), the zero-field value coming from averaging the fourth power of the sum of the two clean sine differences. It is larger than the old bound when $q_2=0,q_1\ne0$ and the field is nonzero. Use (8.2) in the Cauchy–Schwarz clock and cosine inequalities (2) there. The old cosine upper bound itself fails near zero time in this example by Taylor expansion through fourth order.

⟨1⟩4. In `df-clock` (i) the exact positive-time sampling construction uses only unitarity, the bounded hopping Duhamel tail and exact finite patch amplitudes. Incorporate the phases, with certified phase evaluation for an actual implementation. Conditional age and independent-draw identities, orbit reduction and Jensen are unchanged. In (ii) use the Hermitian matrix with the same modulus accretivity of the shifted solve, the unitary spectral calculation of the stack and cut norm $\le\sqrt2$ (exterior sites of a square have one inward edge, corners two outward edges). Thus the same a posteriori bound $\min(1,\mathfrak E+2\mathfrak G/\lambda)$ applies to true residual enclosures. The old arithmetic inputs of (iii) and the sampled nodes are not such enclosures at a new field.

⟨1⟩5. `df-queries` (a) fails as a symmetry statement at $\sin\phi\ne0$. At the horizontal launch bond the coefficient of $V_{e_2}t^5$ in the probability difference for opposite directions is $\pm J^4\sin\phi/6$ in magnitude with orientation sign. Indeed the direct amplitude $iJt$ pairs with the fourth-order upper bypass with one dwell, giving $2J^4\sin\phi/24$ one way. The reverse flips its sign. The second-order amplitude uses only endpoint potentials and has no such coefficient with the third-order term, and all retracings have real relative phase. Take a bounded field supported on that single upper site to obtain a nonzero short-time difference. The Laplace transform for large clock rate preserves the first nonzero coefficient multiplied by the corresponding factorial by integrating the Taylor remainder and bounding the tail. However the contraction and collision bound survive. Let $I$ embed a site vector as a diagonal Hilbert–Schmidt operator and let $\mathcal L=[H,\cdot]$ denote the conjugation generator. With $Q=\lambda(\lambda+i\mathcal L)^{-1}$ and $P=I^*QI$,
\[
 P^*P\le I^*Q^*QI=I^*(\Re Q)I=\Re P .
\]
Thus $\sum_x P_{xo}^2\le P_{oo}$ (and $P_{xo}\le\sqrt{P_{oo}}$), without reciprocity. The symmetric positive contraction is $\Re P$, giving $P_{xo}\le2\sqrt{P_{xx}P_{oo}}$ since $P_{ox}\ge0$. Both row and column sums are one by unitarity. The old factor one here can fail on the plane, as shown below. As $\lambda\downarrow0$, $Q$ converges strongly to the zero projection of the generator, giving exactly (b).

⟨2⟩1. For the finite-query obstruction (c) avoid assuming periodicity of an irrational field. Given any finite reveal and the origin, enclose them in a horizontal strip of finite width, infinite length. Gauge horizontal hopping to depend only on height, vertical hopping to one. Periodically extend the finite reveal **along** the strip, completing the other sites of one period arbitrarily. This bounded strip operator has no eigenvalues by the horizontal Laurent determinant argument of `cp-plateau` step 2. The highest coefficient is a nonzero product of horizontal phases times the determinant of a permutation times a power of $-J$. Thus the root spectral measure is atomless.

⟨2⟩2. Give the exterior constant potential $n$ and send $n\to\infty$. At fixed nonreal energy its exterior inverse has norm $\le(n-4J-|z|)^{-1}$ for large $n$, hence the Schur correction vanishes and the root measure converges weakly to the strip measure. Tightness follows from its fixed root second moment. Weak convergence to an atomless probability implies the largest atom tends to zero by tightness and the closed-interval bound on convergent subsequences of possible atom locations. On the whole product space the largest root atom is upper semicontinuous under coordinatewise convergence, by the same argument with the finite-support core and a possibly atomic limit. Consequently a sufficiently small upper bound achieved by one finite-$n$ completion holds strictly on an open cylinder about it. Every such compatible cylinder has positive conditional Gaussian probability. The limiting collision is bounded by the root return plateau, itself bounded by the largest root atom. Thus the conditional essential infimum is zero. Truncate an adaptive decision at the first query outside $B_L$. Its success probability is measurable in the revealed box and dominated by that limiting collision, hence zero. Increasing $L$ proves the finite-query obstruction. This repairs the irrational-flux gap without constructing an atomless periodic plane Hamiltonian.

⟨1⟩6. **Failure of the two-diagonal clock inequality on the plane.** Work in hopping units, take $\phi=\pi/12$, the rectangle $[0,2]\times[0,3]$ and its ten boundary sites $z_0=o,\ldots,z_9$ in positive cyclic order. Set the physical diagonal energies to zero on the even-indexed boundary sites, $n$ on the odd-indexed ones and $n^3$ on **all** other sites, including the two interior sites. These are bounded deterministic completions for each $n$. On the five even sites the scaled generator $nH$ converges in compressed resolvents to
\[
 B=-2I-A_{\rm cyc},
\]
where the length-five cycle has link phases given by the ordered pairs of boundary links, total flux $\Phi=6\phi=\pi/2$. Indeed the low block is zero, the off-block is $-n$ times an attachment matrix of norm at most four, and the complementary block divided by $n^2$ has diagonals $1,n^2$ and hopping norm at most $4/n$. Its inverse after subtracting $z/n^2$ for fixed nonreal $z$ tends in norm to projection onto the odd boundary sites (Neumann series with error $\le2(4/n+|z|/n^2)+n^{-2}$ when $4/n+|z|/n^2\le1/2$). Schur inversion gives the asserted matrix, two returns and one through route per adjacent pair. Resolvent convergence on each low vector gives weak convergence of the scalar spectral probabilities since the limiting measure has full mass. Explicitly the imaginary parts give Poisson convolutions, hence convergence on compactly supported continuous tests by uniform Poisson approximation, then tightness by full mass. Polarise to obtain fixed-time amplitudes. The bounded clock integral at rate $\lambda/n$ for $H$ therefore tends to that at rate $\lambda$ for $B$.

⟨2⟩1. Gauge the effective cycle uniformly. Its energies are $E_k=-2-2\cos(q_k-\Phi/5)$, $q_k=2\pi k/5$, all distinct. Its clock kernel from zero at displacement $d$ is
\[
 p_d(\lambda)=\frac{1}{25}\sum_{k,l=0}^4 e^{i(q_k-q_l)d}
           \frac{\lambda}{\lambda+i(E_k-E_l)} .
\]
It has limit $1/5$ and real odd derivative in $d$ at $\lambda=0$ by pairing terms. This derivative is nonzero as a vector. Its unnormalised Fourier coefficient at $2\pi/5$ is
\[
 -\frac i5\sum_k\frac1{E_k-E_{k-1}}
 =\frac{-i}{4\sin(\pi/5)\sin\Phi}.
\]
Indeed $E_k-E_{k-1}=4\sin(\pi/5)\sin((2k-1)\pi/5-\Phi/5)$ and $\sum_{k=0}^4\csc(x+2\pi k/5)=5\csc(5x)$. For the identity subtract the cotangent sums for $x/2$ and $x$, obtained by logarithmic differentiation of the sine product (the residues $2k$ permute the classes modulo five). Choose a positive derivative. Then $p_d(\lambda)>p_0(\lambda)$ for all sufficiently small positive $\lambda$, while the two diagonal probabilities both equal $p_0(\lambda)$ by translation.

⟨2⟩2. Fix such a rate and take $n$ large. Strict failure of $P_{z_{2d},o}\le\sqrt{P_{oo}P_{z_{2d},z_{2d}}}$ persists by convergence of the three entries. At this fixed finite $n$ and positive rate, entrywise continuity under coordinatewise convergence of the disorder follows by §2A's core argument, unitarity and bounded clock integration. An open cylinder of strictly positive Gaussian probability at **every** $\sigma>0$ thus violates the old bound. This counterexample uses an induced rectangle in the full plane and its exterior. It also shows why the equality of a collision with $(P^2)_{oo}$ cannot be kept in general. For the limiting cycle kernel their difference is $\tfrac12\sum_d(p_d-p_{-d})^2>0$. To pass this last assertion back, for either a row or column the five retained probabilities already tend to a vector with sum one, so the remaining mass tends to zero. At fixed $n$ the same finite-truncation argument gives continuity of both sums.


## 9. Rung 2, one-page assessment

**9A. PROVED in the supplement below.** At $\alpha=1/3$ or $-1/3$ and
$0<\lambda=\sigma/J\le10^{-700}$ on the Gaussian plane,
\[
 \sum_{R\ge0}(2R+1)P_R(\infty)=\infty,\qquad
 \lim_{t\to\infty}\sum_x |x|_\infty^2 p_t(x)=+\infty .                   \tag{9.1}
\]
In particular exponential confinement fails even for the limiting escape. More precisely either the atomic plateau has a mass defect, or its second moment is infinite. The second assertion holds also in ordinary and Abel mean. The threshold is chosen for elementary absolute estimates. The argument works whenever a Fermi projection has exponential decay in expectation and nonzero bulk Chern marker. It supplies neither a transport exponent nor a spectral-type assertion.

**What is known and what this implies about energies.** In this model the extreme bands localise (§6A), and at strong disorder the whole spectrum does (§3). At the small positive disorders of 9A the spectrum cannot be covered by intervals of complete localisation with an exponential bound on the averaged eigenfunction correlator and pure point type. Indeed extract a finite cover of the compact part between the extreme bands and partition it into disjoint Borel pieces. On each, the diagonal ensemble is bounded by the correlator, and the two tails have summable second-moment bounds (one can integrate the energy-dependent contraction of §6A, taking at least four steps before using a uniform geometric bound). Such a cover would contradict (9.1). Equivalently there is an energy in the compact part at which this neighbourhood property fails. This conclusion allows a null critical set, including in an almost surely pure point model. It does not specify which energy is critical.

* [Aizenman and Graf, §5, Theorem 5](https://arxiv.org/pdf/cond-mat/9603116) (full-text sections read). This lattice result gives Hall constancy on intervals under the stated localisation-length hypothesis with an exponent $q>2$. Gaussian density and magnetic hopping are admissible. Failure of an assumed sufficient localisation bound by itself does not identify a spectral type or a growth law for a site launch.
* [Becker and Han, Theorem 2 and its hypotheses](https://arxiv.org/pdf/2004.06189) (full-text excerpts read) give a lattice Hall transition result including the square lattice, in their small-field, weak **bounded** disorder regime. Their compact support assumption matters for a gap argument. [Germinet, Klein and Mandy](https://arxiv.org/abs/0902.4300) (abstract read) treat unbounded variables for a continuum Landau operator. Neither citation is used to infer (9.1). I know of no proof in these sources of the expected critical exponents for the Gaussian lattice. The literature notes supplied with this task are orientation only.
* [Nandkishore and Potter, equations (2)–(3) and §II C](https://arxiv.org/pdf/1406.0847) (full-text excerpts read) discuss the marginal-localisation scaling argument. If the localisation length diverges as $|E-E_c|^{-\nu_{\rm loc}}$, a smooth positive density samples a fraction of order $R^{-1/\nu_{\rm loc}}$ of lengths above $R$. With diffusive exploration to $\sqrt t$ this suggests a site-averaged second moment of order $t^{1-1/(2\nu_{\rm loc})}$. These are physical hypotheses. No such law, critical energy location, or uniform statement over all nonzero fluxes follows here. At $\phi=\pi$ the hopping even has a real gauge.

### Supplement to 9A. A direct argument with unbounded disorder

Use $J=1$, positive flux $2\pi/3$ (the other sign follows by §1A), $H_\lambda=-A_\phi+\lambda V$, $V=\mathrm{diag}(v)$, $P_\lambda=\mathbf1_{(-\infty,\gamma)}(H_\lambda)$, $\gamma=-7/5$. Let $X,Y$ be lattice coordinates and $\mathcal T(B)=\mathbb E B_{00}$ the trace per site on magnetically covariant families. The only invariant needed is the scalar
\[
 \mathfrak c(P)=2\pi i\,\mathcal T\big(P[[X,P],[Y,P]]\big).              \tag{9.2}
\]
For exponentially decaying mean matrix elements of a projection the series is absolutely integrable. Indeed entries have modulus at most one, so a triple product in absolute mean is bounded by the geometric mean of its three individual first moments by Hölder. The same argument for any fixed length gives cyclicity by translating the intermediate origin, since the phases cancel on each closed product. We will not invoke quantisation for the disordered projection.

⟨1⟩1. **Nonzero clean value.** Write $x=3m+r$, $r=0,1,2$ for the horizontal coordinate. Fourier transform in $m,y$ with phases $e^{-i(km+ly)}$. The clean matrix is
\[
 -S(k)-S(k)^*-\mathrm{diag}_r(2\cos(l-2\pi r/3)),
\]
where $S$ shifts the three sites forward, with $e^{-ik}$ on wrap. Expanding its characteristic determinant gives $E^3-6E+2\cos k+2\cos3l$. The first band ends at $-2$ and the second begins at $1-\sqrt3$, by solving the cubic at the two extrema of the cosine sum. Thus the cut has distance $>1/2$ from the spectrum and the fibre projection $P$ has rank one. It is smooth by contour integration. In (9.2) the trace per site becomes one third of the Haar-averaged matrix trace by magnetic covariance, $X=3i\partial_k+\mathrm{diag}(r)$, $Y=i\partial_l$. The extra diagonal term integrates to zero since $\mathrm{tr}\,P[[r,P],\partial_lP]=-\partial_l\mathrm{tr}(rP)$ by $P(\partial_lP)P=0$. Hence (9.2) equals $(2\pi i)^{-1}\int\mathrm{tr}\,P[\partial_kP,\partial_lP]\,dk\,dl$ on the ordinary $2\pi$ torus.

⟨2⟩1. On the first strip $0\le l\le2\pi/3$ take a smooth unit section $u$ periodic in $k$. Construct on the bottom by solving $u'=[P',P]u$ and cancelling its constant end phase by a linear phase in $k$, then solve the same equation vertically. The equation preserves norm and range by differentiation. Since $P(k,l+2\pi/3)=S P(k,l)S^*$, at the top $u_{\rm top}=f(k) S(k) u_{\rm bottom}$ for a periodic smooth unit phase $f$. Extend to consecutive strips by $f S$ successively. These sections match continuously along the seams with matching tangential derivatives. At the final top the mismatch from the bottom is $f^3e^{-ik}$ of winding $3\,\mathrm{wind}(f)-1$. In each strip the integrand is $\partial_k\langle u,\partial_lu\rangle-\partial_l\langle u,\partial_ku\rangle$ by differentiating $P=uu^*$. Integrating and cancelling seams gives minus the winding, in particular $|\mathfrak c(P_0)|\ge1$. This uses the spectral gap of the clean problem only.

⟨1⟩2. **Uniform decay at the cut.** For $z=\gamma+it$, $t\ne0$, let $G_\lambda=(H_\lambda-z)^{-1}$. Write $r=|x-y|_1$. Conjugate by a truncated distance exponential of exponent $1/64$. The hopping-norm change is at most $4(e^{1/64}-1)<1/4$ by row and column sums. The inverse Neumann series and removal of truncation give
\[
 |G_0(x,y)|\le4e^{-r/64},\qquad
 |G_\lambda(x,y)|,|G_0(x,y)|\le(4/|t|)e^{-r/64}\quad(|t|\ge1).
\]
The clean bound also holds on a rectangle enclosing its first band with vertical sides $-6,\gamma$ and imaginary parts $\pm1$ on the other sides, giving $|P_0(x,y)|\le20e^{-r/64}$.

⟨2⟩1. For a standard Gaussian $v$ and every complex $z'$,
\[
 \mathbb E |v|^{1/2}|v-z'|^{-1/2}\le100\,\mathbb E |v-z'|^{-1/2}.
\]
Indeed the denominator is at least $.6(1+|z'|)^{-1/2}$ by $|v|\le1$. For $|z'|\le4$ use $|v|^{1/2}\le|v-z'|^{1/2}+|z'|^{1/2}$ and $c_{1/2}<2$. For $R=|z'|>4$ on $|v|\le R/2$ use $\sqrt{2/R}\mathbb E\sqrt{|v|}\le\sqrt{2/R}$ for the numerator contribution. On the complement widen to variance two and use the same subadditivity to get $\sqrt2 e^{-R^2/16}(1+2\sqrt R)$. These give the displayed inequality. A matrix element in row $x$ is $b/(v_x-z')$ conditional on the other variables by rank-one Schur inversion, so this applies to that row even at infinite volume.

⟨2⟩2. Set $K_{xy}=|G_0(x,y)|^{1/2}$ and $F_{xy}=\mathbb E|G_\lambda(x,y)|^{1/2}$. The resolvent identity $G_\lambda=G_0-\lambda G_0VG_\lambda$ holds on every column since $G_\lambda$ takes values in the multiplication domain for $\lambda>0$. Hence $F\le K+100\sqrt\lambda K F$ entrywise, with the second term alone bounding the half moment of the difference. The weighted row sum of $K$ with weight $e^{r/256}$ is below $10^7$ by $2(1+4\sum_{n\ge1}n e^{-n/256})$. For $\lambda\le10^{-24}$ the weighted iteration contracts by at most $.001$. The remainder vanishes entrywise since $F\le |t|^{-1/2}$ in unweighted sup norm for fixed $t$. Consequently
\[
 \mathbb E |(G_\lambda-G_0)(x,y)|^{1/2}\le 10^{17}\sqrt\lambda\,e^{-r/256}.
\]
For $|t|\le1$ multiply by $\sqrt{2/|t|}$ to bound the first moment. For $|t|\ge1$ use the two deterministic weighted bounds and the same resolvent identity with $\mathbb E|v|\le1$ to get $10^8\lambda |t|^{-2} e^{-r/128}$ (sum $16\sum_x e^{-|x|_1/128}$).

⟨2⟩3. Integrate along the vertical line. The scalar symmetric integral of $(a-it)^{-1}$ from $-T$ to $T$ tends to $\pi\,\mathrm{sgn}(a)$ with modulus bounded by $\pi$. The cut carries no atom by single-site averaging for $\lambda>0$, and none in the clean gap. The spectral theorem and the integrable difference bounds give
\[
 \mathbb E |(P_\lambda-P_0)_{xy}|\le10^{20}\sqrt\lambda\,e^{-r/256}.
\]
Thus both individual mean envelopes are at most $10^{21}e^{-r/256}$. Telescope the three projection factors of (9.2), using the geometric mean bound with an extra factor two for the difference. With $a=|x|_1,b=|y|_1$ the coordinate products are at most $(a+b)^2$. Dropping the middle exponential gives
\[
 |\mathfrak c(P_\lambda)-\mathfrak c(P_0)|
 \le10^{24}\lambda^{1/6}\sum_{a,b\ge0}(4a+1)(4b+1)(a+b)^2 e^{-(a+b)/768}
 \le10^{100}\lambda^{1/6}.
\]
For instance group by $k=a+b$ and use $25(k+1)^5\le3000\binom{k+5}{5}$ and $1-e^{-1/768}>1/1536$. This proves nonvanishing at the stated threshold.

⟨1⟩3. **Why a finite second plateau moment with full mass forces zero.** Suppose the first sum of (9.1) finite. Then $P_R(\infty)\to0$, hence pure point type by §4A, and $\sum_x |x|_\infty^2\Pi_{xo}<\infty$ by tail summation. The eigenvectors are simple by 7A. Attach to each its translation-covariant centre given by the lexicographically first maximal-modulus site (there are finitely many maxima). All formulas use moduli or projection products and so have no dependence on vector phases. For any nonnegative translation-covariant transport from a site to another, expected total sent from zero equals expected total received at zero, by translating each summand and summing. Send from each $x$ to each eigenvector's centre the weight $\sum_y |x-y|_\infty^2 |u(x)|^2 |u(y)|^2$. Thus
\[
 \mathbb E\sum_{u:\,c(u)=0}\sum_{x,y}|x-y|_\infty^2|u(x)|^2|u(y)|^2<\infty .    \tag{9.3}
\]
Every eigenvector consequently has finite coordinate second moments almost surely, by translation and countability, and the mean of the sum of its two coordinate variances over centres at zero is finite by the two-copy formula for variance.

⟨2⟩1. Write $P=P_\lambda$, $C=[X,P],D=[Y,P]$. Both have square summable rows and columns almost surely, with finite mean square at zero by step 2. In (9.2),
$\mathcal T(PCD)=-\mathcal T((CP)^*DP)$ by cyclicity, $P^2=P$ and skew adjoints. To evaluate the latter scalar one can first sum the inner products of **rows** at zero instead of columns, by translation. Parseval in the eigenbasis and then transport from that row site to the eigenvector centres give
\[
 \mathcal T((CP)^*DP)
 =\mathbb E\sum_{u:\,c(u)=0,\ E_u<\gamma}
       \langle (1-P)Xu,(1-P)Yu\rangle .                              \tag{9.4}
\]
For precision, each row of $CP$ is a square summable row of $C$ times a bounded projection, so evaluation on the eigenbasis is legitimate and kills unoccupied vectors. On an occupied vector $Cu=Xu-PXu$ entrywise by square summability and its finite moment. The product in the row Parseval sum is absolutely summable in expectation by Cauchy–Schwarz on the two row norms. The vectors transform covariantly up to phase since $(1-P)$ kills the added constant times $u$ under translation. This justifies transport and (9.4) without assuming a bounded position commutator.

⟨2⟩2. The imaginary part of (9.4) vanishes. The full $\langle Xu,Yu\rangle$ is real. For the subtracted occupied sum discard the real same-vector term before taking the expectation. For distinct occupied $u,v$ the terms $\langle Xu,v\rangle\langle v,Yu\rangle$ and their reversed versions are conjugates. Their absolute sum over $v\ne u$ is bounded by the geometric mean of the two variances of $u$ by subtracting its own coordinate means and using Bessel. This is integrable over centred $u$ by (9.3). Transport from the centre of $u$ to the centre of $v$ now pairs the mean with its complex conjugate. No finiteness of the mean absolute position of the centres was needed. Thus the commutator difference in (9.2) is zero, contradicting step 2.

⟨1⟩4. Finally $P_R(t)\to P_R(\infty)$ at each fixed $R$ by §4A. Apply this to arbitrary finite partial sums in the tail formula for the second moment and increase the partial sums. This gives divergence to infinity, also for the two windows. For the energy-cover assertion in the assessment, for $|E|\ge5+12h$ in $\sigma$ units the integrated upper bound on the tail at distance $d\ge4$ is at most
$2M\int_{5+12h}^{\infty} q(E)^4\,dE\, q(5+12h)^{d-4}/(1-q(5+12h))$
where $q(E)=4h^{3/4}/(.96(E-5)^{3/4})$, by §6A and monotone exhaustion of the energy intervals. This completes the stated obstruction.


## 10. Checks and reproducibility

⟨1⟩1. **Computer-assisted, no sampling.** The new calculation is only the complex scalar test in §3. From the project root run

```bash
bash theory/large_t/scratch57/run.sh
```

The script uses Python 3 (here 3.12.3), NumPy (1.26.4), mpmath interval arithmetic (1.2.1), one process at a time, one numerical thread, niceness 10 and a 1,800,000 KiB virtual memory limit. It regenerates the nine text files and `endpoint.log` in the same directory. The latter encloses the unrounded endpoint multipliers of the last three rows including any extra walk tilt, with the same Gamma routine. Check each final line for `loss_lower >= required_upper` and `q_upper < 1000000000`. The first three rows correspond to `seven_c`, `seven_b`, `seven` in the order of §3. The next three use the a,b pairs `thirteen`, `published`, `twelve`. The suffix a is small coupling. The outputs also give mesh and leaf counts. Running times are incidental. This is a new scalar sufficient-condition calculation. The walk bounds and zero-field results cited by node id, apart from this direct replay of the endpoint rounding, are inputs from the record. I did not fit or sample any magnetic population or reuse a sampled number as a bound.

⟨1⟩2. **Analytic checks.** At $n=2$ the two full paths give $2h^2\ell/\sqrt3$ for the diagonal landing. There is only one shortened turn, and the difference has exactly the factor $\pi h^2$. The return difference is the negative of four such terms by (5.4) at $d=1$. At equal hopping time the four-site signs of (5.11) instead satisfy the return sum rule already in degree four. In fact for three unmatched positive signs their joint probability in the projected four-coordinate Gaussian is $1/8-3\arcsin(1/3)/(4\pi)$ by expanding the three sign indicators (odd products have zero expectation). Its multiple by 16 for four plaquettes, two orientations and exchange of branches is the negative of $2[4p_+(4)-8p_-(4)]$. These are checks of counting and order of limits only. On a real bond (7.2) recovers the zero-field pinching, and after differentiation of the fixed-$a$ one-hop probability the launch flux in §1B agrees with the current term $2Jh\mathfrak g(a)$. At $\phi=0$ the additional term in (8.2) vanishes. At $\phi=\pi$ the antisymmetric removal in a real gauge returns, while the two-path population correction $I_n(\pi)$ is strictly negative.

## 11. Obstructions and next steps

* Taking a coherent area sum of all geodesics before the disorder integration misses the independent singular denominators. Absolute path counting alone also fails one logarithm below leading order. Keeping the two routes through **one** missing corner together yields (5.3), with a sign change as a function of field. No next nonzero difference is proved at the accidental zero of $I_n$. I would give 65% odds to extracting the next coefficient there for $n=2$ in a further campaign.
* The axial cancellation uses the scale-uniform divided difference (5.7). Its diagonal limit for a cosine is unbounded as the scale grows. The replacement in 5G gains logarithms, insufficient for an instantaneous square correction. I give 50% odds to the same coefficient for $d\ge2$ away from $\tau=1$ in a further campaign. The neighbour has a possible additional complication. A stationary phase contribution from the avoided crossing could have relative size $h^{\tau/2}$ at hopping time $h^{-\tau}$ and be sensitive to relative gap changes of order $h^2$ at $\tau=2$. This is a heuristic warning only. At fixed hopping time (5.10) gives an alternative expansion. The axial neighbour calculation in 5H uses bounded integration on **both** endpoints, including remote two-step resonances. For a longer axis one must also integrate the internal pivot singularities. The uniform bound of 5H step 1 then costs order $h$ even for a longer separation, losing the factor $(h\ell)^{n-1}$. I give 40% odds to obtaining the axial $n=2$ plateau coefficient in a further campaign and 45% to a full ordinary-window crossover for the neighbour at third order.
* The all-field confinement check maximises over complex couplings and throws away geometry. I give 70% odds to a strictly better **certificate** from keeping a plaquette and averaging over its detuning at a nonzero fixed field. I have no monotonicity theorem for the true length. A different question, equality of $r_-,r_+$ at fixed disorder, still needs a gluing or equivalent estimate.
* For the benchmark times the integer residual method can be rerun on real and imaginary coordinates. A numerical equality or inequality in a frozen zero-field table needs its own magnetic validation unless covered by the comparison in §8A. I give 85% odds to width $.01$ through some $Jt>4$ at $\alpha=1/3$ by this method. The fourth gap moment (8.2) is a low-cost sign check for a new implementation. For the sample clock, §8C proves a factor two in the product inequality and disproves factor one. I give 25% odds to sharpness of two.
* For rung 2 I give 90% odds to extending the qualitative obstruction (9.1) to a much larger explicit weak-disorder interval at $1/3$, using a better cut-resolvent estimate. If the limiting escape has a power exponent at the disorders of (9.1), that exponent cannot exceed two. The divergent sum permits a mass defect or very irregular tails. I give 15% odds to two nontrivial bounds on a positive exponent in one further campaign. The spectral type at the putative critical energies, the exponent itself and the physical scaling hypotheses of §9 remain open here.

The magnetic literature sweep and the late review of the previous draft were read for orientation where relevant. No assertion from the unrefereed localisation draft was used. In particular there is no assumption of reciprocity of transmission at fixed field or of a globally real eigenbasis.

