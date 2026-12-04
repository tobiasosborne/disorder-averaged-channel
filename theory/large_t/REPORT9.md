# One page for the owner

**Derived here.** The first window in L1 can be taken to be a power of the logarithm of the disorder. Write \(\ell=\log(1/h)\), \(h=J/\sigma\), and set \(h_* = \exp[-\exp(10000)]\). On the infinite Gaussian square lattice, uniformly for \(0<h\le h_*\), \(2\le d\le\ell^{1/1000}\), and \(0\le \tau=\log(JT)/\ell\le d\), put
\[
 U_d=h^d\ell^{d-1} k_d V_d(\infty),\qquad
 k_d=\frac{2^{d-1}\pi}{(2\pi)^{d/2}\sqrt{d+1}}.
\]
Here \(V_d(t)\) is the volume in the \(d-1\) heights of a nonnegative excursion pinned to zero at both ends, with steps of modulus at most one and adjacent height sums at most \(t\). Then
\[
 \left|\frac{Q_d(\infty)}{U_d}-1\right|
 +\left|\frac{Q_d(T)}{U_d}-\frac{V_d(\tau)}{V_d(\infty)}\right|
 \le \ell^{-1/20}.                                                    \tag{1}
\]
In particular, for \(d\to\infty\) in this window and \(\log(JT)/(\ell\sqrt d)\to\xi>0\),
\[
 f_d(T)\to F(\sqrt3\,\xi/2),\qquad
 Q_d(\infty)\sim\frac{\sqrt{3\pi/8}}{\ell d^2}
                   (\sqrt{8/\pi}\,h\ell)^d .
\]
The square has four times this asymptotic plateau and the same limiting fraction. These constants include the missing endpoint logarithm and the integration over the common energy. The small exponent and extremely conservative onset in (1) make the error bookkeeping explicit.

**Derived here.** The proposed second extension of the *same* plateau equivalent to \(d\le h^{-c}\) is false for every \(c>0\). Already at \(d=\lfloor\ell/100\rfloor\), the infinite-lattice half-plane satisfies
\[
 \liminf_{h\downarrow0}\frac{Q_d(\infty)}{U_d}
 \ \ge\ \exp\!\left(\frac{\log2-\gamma-E_1(8)}{200}\right)
 \ >\ 1.0004,\qquad E_1(8)=\int_8^\infty e^{-t}\frac{dt}{t}.           \tag{11}
\]
Here \(\gamma\) is Euler's constant. The strict excess is a lower bound from the axial landing alone. A finite-disorder correction to the bulk normalization is necessary in any broader joint theorem containing these distances. The time fraction divides by the actual plateau and could still have the same limit there.

**Derived here.** At fixed \(0<h\le e^{-6}\), write \(r_-\) and \(r_+\) for the liminf and limsup of \(-d^{-1}\log Q_d(\infty)\). There are explicit bases \(b_-(h), b_+(h)\) in §6 with
\[
 -\log b_+(h)\le r_-\le r_+\le-\log b_-(h),\qquad
 b_-(h)\sim M h\ell,\quad b_+(h)\sim 2e M h\ell,\quad M=(2\pi)^{-1/2}.
                                                                        \tag{2}
\]
In particular, at arbitrarily large distance, **both inverse rates equal \(\ell-\log\ell+O(1)\)**, with additive errors between \(-\log 6\) and \(\log 10^5\) throughout this disorder range. The lower plateau bound includes the cost of the sites adjoining the path in a full two-dimensional patch. The remaining factor between the exponential bases tends to \(2e\). This is partial progress on L3. Existence of the rate, the sharp base and the power prefactor at fixed disorder remain open.

**Derived here.** Sections 1–5 prove the first rung of L1. The proof uses a triangular congruence at the marked energy and spectral averaging at the last site. It transfers both the normalization and the test for an unresolved splitting with relative control. Section 6 proves (2) by a different argument that works at arbitrary distances. Section 7 proves (11). The fixed-disorder time law, L2, and the renormalized law beyond the first window remain open.

## 1. Normalization and reduction to a finite patch

1. **Proved input.** Use energy units \(\sigma\), put the source at zero, and let \(M=(2\pi)^{-1/2}\). On a finite patch write \(b_j=u_j(0)u_j(x)\) for real normalized eigenvectors. Mark state \(j\) with unnormalized weight \(b_j^2\,d\mathbb P\). Its ordinary-average row is \(1+\sum_{k\ne j}(b_k/b_j)\operatorname{sinc}(\sigma T(E_k-E_j))\). A set of marks of mass \(B\) makes an absolute contribution at most \(N\sqrt{B\Pi_x}\) on an \(N\)-site patch. The pointwise-in-time squared amplitude is at most \(N\sum b_j^2\). These formulas hold for every \(h>0\). See REPORT7 §1 and REVIEW7 §2. The bounds below apply under the hypotheses of (1) through §5.

2. **Proved input.** The two bare-path coordinate charts give the same deterministic volume. In pivot coordinates \(n=d-1,\ S_i=i-\sum_{j\le i}t_j,\ S_0=0,\ q=S_n\), and \(B_{ki}=q+S_i-S_k-S_{k-1}\). The polytope is \(0<t_i<2,\ S_i>0,\ B_{ki}>0\) for \(1\le k\le i\le n\). Its intersection with \(q<\tau\) has volume \(V_d(\tau)\). This identity is in each integer dimension. Also \(V_d(\infty)=2^d f^{\rm step}_d(0)/d\) for the sum density of iid uniforms on \([-1,1]\). These geometric identities have no restriction on \(h\). The coefficient asymptotic and range limit follow from REPORT2 (13)–(14), REPORT5 §§2,4, REPORT7 §3.8, and their reviews.

3. **Derived here.** Unimodality of the sum density (convolution with an interval preserves symmetric unimodality) and Chebyshev on \([-\sqrt d,\sqrt d]\) give \(V_d(\infty)\ge 2^d/(3d^{3/2})\). In particular \(U_d\ge h^d\ell^n/[100(d+1)^2]\). This polynomial comparison to the full cube, including its **exact** exponential volume factor, will be used for errors with only an inverse power of \(\ell\) to spare.

4. **Derived here using proved inputs.** Set \(L=32(d+1)\), take the centered open square of radius \(L\), let \(N=(2L+1)^2\le10^4d^2\), and set \(K=\ell^{1/100}\), \(u=\exp(-\ell^{1/4})\). The static and ordinary-average errors for the half-plane from this truncation are each below \(h^{d+1}\). For detail, in REPORT2 (5)–(7) use \(s=1/2,c_s<2,X<2,D_L\le 4(6\sqrt h)^L\), energy cutoff \(4h+\sqrt{2L\ell}\), and \(C_h<3\). The static error is bounded by (6) there. For dynamics, the square root of (7) there bounds the expected boundary norm on the patch, and Duhamel multiplies it by at most \(8JT\le8h^{-d}\). The resulting powers start at \(h^{L/4-d}\) with prefactor at most \(100(1+L\ell)^2 6^L\). The estimates for a half-plane follow by taking finite subsets in the uniform static comparison and exhausting the half-plane, as in REVIEW7 §1.

5. **Derived here.** In this square the diagonal mass of farther half-plane landings, and the axial mass excluded by any of the following restrictions, are together below \(U_d\ell^{-2}\):
\[
 |E|\le K,\quad |v_i|\le K\quad(i\text{ on the axial segment}),\qquad
 |v_j-E|>u\quad(j\text{ off the segment}).                             \tag{3}
\]
Here and below the axial segment includes both endpoints. To check this use REPORT2 (10)–(11). Conditionally on the internal sites the endpoint integral is at most \(\min(1,|g_{\rm eff}|)\) for either the standard or the variance-two Gaussian. At \(s=1-1/\ell\), each walk of length \(m\) costs at most \((eh)^m(2\ell)^{m-1}\) after successive integrations. Sum with at most \(4^m\) choices. Starting at \(d\) costs at most \(100^d h^d\ell^n\), starting at \(d+1\) costs at most this times \(8eh\ell\). For a violation of the first two bounds of (3) widen all Gaussians before the walk estimate. The density ratio is at most \(2^{N/2}e^{-K^2/16}e^{-(|E|-4h)_+^2/8}\), since \(\max|v_i|\ge(|E|-4h)_+\) at a mark. On \(|E|\le K\) the off-axis restriction costs at most \(2MNu\) on the unique length-\(d\) term, since its fractional-moment bound holds conditionally on all off-segment variables. All other terms have at least one extra hop. Thus, even allowing a factor \(N\) for the farther landings, the error divided by \(h^d\ell^n\) is at most
\[
 100^d N\,[10\,2^{N/2}e^{-K^2/16}+2K(8eh\ell+2Nu)] .
\]
Use \(\ell\ge e^{10000}\), \(d\le\ell^{.001}\), and step 3. Bad marks at the axial landing are converted to a time error only after the estimate on the total axial mass. Farther landings cost at most \(N\) times their diagonal mass.

## 2. Tridiagonalization at the marked energy

1. **Derived here.** Order the segment from 0 to \(d\) and eliminate the remaining sites at the real energy \(E\) by a block unit triangular congruence. Their block \(D=H_{\rm sea}-E\) has inverse norm at most \(2/u\) on (3). The congruence changes vectors by at most \(8h/u\) in operator norm. On the segment its Schur matrix \(K^{(0)}\) equals the bare tridiagonal matrix with diagonal \(v_i-E\) and links \(-h\), up to entry errors bounded by
\[
 e_0 h^{|i-j|},\qquad e_0=2h^2(8/u)^{d+3}.
\]
Indeed every walk through the sea from \(i\) to \(j\) uses at least \(|i-j|+2\) edges, including when it goes around an end. The Neumann sum of the absolute walk weights is bounded by \(\sum_{m\ge |i-j|+2}4^m h^m u^{1-m}\). This uses the straight horizontal segment in two dimensions.

2. **Derived here.** For rows \(i=0,\ldots,d-2\), subtract \(c_j=K_{ij}/K_{i,i+1}\) times column \(i+1\) from each column \(j>i+1\), and perform the transposed row operations. Entries in earlier rows already have tridiagonal form and stay so. If the surviving error bound has coefficient \(e_i<1/2\), then \(|c_j|\le2e_i h^{j-i-1}\). The new trailing block obeys the same bound with \(e_{i+1}=40(K+1)e_i\). In fact its correction at \(a,b\ge i+1\) is
\[
 -c_b K_{a,i+1}-c_a K_{i+1,b}+c_a c_b K_{i+1,i+1},\qquad c_{i+1}=0 .
\]
Use \(|K_{a,i+1}|\le(2K+2)h^{a-i-1}\) and \(a+b-2i-2\ge|a-b|\). In our range \(e_0[40(K+1)]^d\le h^{3/2}\) by taking logs. In particular these eliminations divide only by links of modulus at least \(h(1-h^{3/2})\), regardless of the sizes of intermediate diagonal pivots.

3. **Derived here.** Scale the remaining tridiagonal coordinates by \(D_0'=1,\ D_i'=h/[(-K_{i-1,i})D_{i-1}']\). The resulting links are exactly \(-h\), and \(|\log D_i'|\le 2d h^{3/2}\). Denote its diagonal by \(w_i-E\) and the total change of basis by \(L_E\), with the original segment coordinates ordered first. Thus
\[
 L_E^t(H-E)L_E=(H_{\rm path}(w)-E)\oplus D,qquad
 \|L_E-I\|\le h^{1/2}.                                                 \tag{4}
\]
Indeed each column operation stage differs from the identity by at most \(2d h^{3/2}\), and multiplying the norm bounds with the block congruence from step 1 and the diagonal scaling gives (4). The rows at sites 0 and \(d\) on segment vectors give precisely the old coordinate 0 and \(D_d'\) times coordinate \(d\), respectively. The shear operations only add earlier internal columns to later ones.

4. **Derived here.** At fixed \(E\) and fixed sea the map from the physical potentials to the \(w_i\) is triangular. More precisely \(w_i\) is affine in \(v_i\) with slope \((D_i')^2\), and all other coefficients depend only on earlier \(v_j\). To see this, each accumulated column before scaling has its last nonzero segment coordinate at its own index, with coefficient one. Eliminating row \(j\) only reads entries in that row, which can use physical diagonal variables up to \(j\). Column \(i\) has its final form after eliminating row \(i-2\), and its scaling uses the link in row \(i-1\). On the cube of (3), \(|w_i-v_i|\le 20(d+1)(K+1)h^{3/2}\le h\). Conversely, any \(|w_i|\le K/2\) has a unique preimage in the cube. Solve in increasing index order, using the images of \(v_i=\pm K\) at each step. The Jacobian for all variables before the last lies between \(\exp(\pm4d^2h^{3/2})\), in the sense of lower and upper endpoints.

5. **Derived here.** Integrate the last physical potential \(v_d\) by spectral averaging, with the marked energy fixed. Its derivative in the eigenvalue is \(dv_d/dE=1/|u_j(d)|^2\), so the surviving observable is \(|u_j(0)|^2\). Equivalently solve the last diagonal from the zero determinant. Outside null minors this is a unique solution at each energy. The bare path admits the same last-site integration. Its normalized nullvector \(v\), extended by zero to the sea, gives the physical eigenvector \(L_Ev/\|L_Ev\|\). In particular the ratio of the two remaining observables is \(1/\|L_Ev\|^2\). The full mark measure restricted to (3), in coordinates \(E,w_0,\ldots,w_{d-1}\) and the sea, is the bare-path mark measure times the original sea density times a factor in
\[
 [1- h^{1/3},1+h^{1/3}]                                                \tag{5}
\]
on its image. The factor is the inverse triangular Jacobian, the norm ratio, and \(\prod_{i=0}^d\rho(v_i)/\rho(w_i)\), including the solved last potential. For the latter the log modulus of the ratio is at most \((d+1)(K+1)h\). The image lies in \(|w_i|\le 2K\) and contains the \(K/2\) cube subject to the last-site eigenvalue equation. Spectral averaging here is done *before* changing the remaining variables at fixed energy. Differentiating an energy-dependent effective Hamiltonian as though it were a fixed operator would miss the norm factor. States with zero endpoint weight do not contribute.

6. **Derived here (algebra check).** A separate exact rational calculation on a five-by-three open square-lattice patch verifies the congruence, all five triangular slopes, both endpoint rows, and the reconstructed marked nullvector at \(h=1/16,E=0\). The preceding bounds follow from the inequalities in steps 1–5. [Exact calculation](scratch9/check_congruence.py)

## 3. Upper bound on the positive path mass

1. **Proved input.** For the isolated tridiagonal matrix, at every \(h>0\), set \(r_i=\epsilon_i e^{y_i}\), \(s_i=\sum_{k\le i}y_k\), \(s_0=0\), \(A=e^{s_d}/\sum_{i=0}^d e^{2s_i}\). For each sign vector the exact density is
\[
 h^d A\prod_{i=0}^d \rho(E+h q_i)\,dE\,d^dy,\quad
 q=(r_1,1/r_1+r_2,\ldots,1/r_{d-1}+r_d,1/r_d).
\]
Here \(w_i=E+hq_i\). This is REPORT7 (4), verified in REVIEW7 §2. For every \(q\), integrating the Gaussian product over all \(E\) costs at most \(m_d=(2\pi)^{-d/2}/\sqrt{d+1}\) by completing the square.

2. **Derived here.** On the image used for the upper bound in (5), \(\max |q_i|\le B=3K/h\). Keep this necessary condition while integrating out \(E\) as in step 1. Put \(D_0=\log(2B)\) in this section only. A reciprocal magnitude \(a=1/|r_i|>2B\) forces \(b=|r_{i+1}|\in[a-B,a+B]\), and the reverse implication with \(a,b\) exchanged holds for \(b>2B\). The ends cannot give an unpaired extreme. Such adjacent pairs are disjoint since their two ratios have opposite log signs, the first negative and the next positive, both of modulus in log coordinates greater than \(\log B\). For a specified pair its two log coordinates have area at most \(8\), by integrating \(2\int_{2B}^\infty (da/a)\log[(a+B)/(a-B)]\le8\). With \(A\le1\), the total log integral with an extreme is bounded per sign vector by
\[
 (2D_0)^d\{(1+8/(2D_0)^2)^d-1\}
 \le 16d(2D_0)^{d-2}.
\]
This counts pair choices by subsets of the \(d-1\) adjacent positions. Unpaired coordinates have length at most \(2D_0\). This estimate retains the same factor of two per unrestricted log coordinate as the central slice.

3. **Derived here.** In the remaining cube \(|y_i|\le D_0\), set \(v=s_d\), \(b=8\log\ell\). The part \(|v|>b/2\) costs at most \(2e^{-b/2}(2D_0)^n\) since \(A\le 1/(2\cosh v)\); use \(v\) as last coordinate. At \(|v|\le b/2\), any internal \(s_i>b\) costs at most \(b e^{-3b/2}(2D_0)^n\). On what remains, take the internal heights \(b-s_i\) and pin their two endpoints to zero. At fixed \(v\) this map has unit absolute Jacobian, and all their steps have size at most \(D_0+2b\), including the last. Their volume is therefore bounded above by \((D_0+2b)^n V_d(\infty)\). Integrating the endpoint weight bound gives \(\int dv/(2\cosh v)=\pi/2\).

4. **Derived here.** Multiply by \(2^d h^d m_d\). The leading upper bound becomes \(U_d[(D_0+2b)/\ell]^n\). In particular \(U_d=2^d h^d m_d(\pi/2)\ell^n V_d(\infty)\). Using §1.3, the error divided by \(U_d\) from the forced pairs and tails is at most
\[
 100d^{5/2}(D_0/\ell)^d\,[\ell^{-1}+(1+b)e^{-b/2}].
\]
Also \(D_0+2b\le \ell+18\log\ell\). The ordinary power bound \((1+x)^n\le e^{nx}\) now shows that the path mass with \(|E|\le K,\ |w_i|\le2K\) is at most \((1+\ell^{-1/2})U_d\) throughout (1). Bounds from the whole simplex of unconstrained pivot sums would have an exponentially larger volume here. Combining with §§1–2 gives an axial patch plateau at most \((1+2\ell^{-1/2})U_d\).

## 4. Lower mass and the time test on the retained marks

1. **Derived here.** Work in the *bare path* appearing on the right of (4). In its pivot polytope from §1.2 retain \(\delta<t_i<2-\delta,\ S_i>\delta,\ B_{ki}>\delta,\ |q-\tau|>\delta\), where \(\delta=\ell^{-1/4}\). Each discarded affine strip which is not an identity costs at most \(2\delta\,2^{n-1}\), by fixing all but a coordinate with nonzero integer coefficient. The forms requiring positive margins are nonconstant (in particular \(B_{ki}\) has a nonzero coefficient at \(t_k\) or a later variable, as is also seen from its injection formula below). There are at most \(4(d+1)^2\) strips. After division by \(V_d(\infty)\) the cost is at most \(12(d+1)^{7/2}\delta\), on either side of the time cut as well as overall. We only need a lower mass estimate in this chart. No tie exclusions between different injection exponents are required.

2. **Derived here using proved inputs.** Write \(p_i=\pm h^{t_i}\) for the right-to-left interior pivots and \(r\) for the signed endpoint amplitude ratio. Require \(\ell^{-1}\le|r|\le\ell\) and \(|E|\le K/4\). For clarity the bare-path estimates needed from REPORT5 §1 have the following dimension dependence. The exact coupling has modulus \(|g_0|=h^{1+q}\). The response to a unit left source has entries of modulus \(h^{S_i}\). For the right source the \(i\)th entry is a signed sum over \(k\le i\) with magnitudes \(h^{B_{ki}}\): propagate the link \(h^{d-k}/\prod_{j>k}p_j\) through pivot \(k\), then through the links to \(i\) with factors \(h/p_{k+1},\ldots,h/p_i\). Thus the two-column response \(W\) has norm at most \(2d^2 h^\delta\). In the triangular inverse factorization of the interior cavity \(G\), its lower triangular factor has entries of modulus \(h^{S_i-S_k}\) for \(k\le i\). Each term of \(|g_0|G_{ij}\) has exponent \(1+q+S_i+S_j-2S_k-t_k=B_{ki}+S_j\ge2\delta\). Hence \(|g_0|\|G\|\le d^2h^{2\delta}\).

3. **Derived here.** Internal reconstructed detunings \(w_i-E\) have modulus at most \(2h^\delta\), from \(p_i+h^2/p_{i+1}\) (omit the second term at the final pivot). Endpoint self energies have modulus at most \(h\|W\|\) before the extra terms \(g_0r,g_0/r\). Consequently all \(|w_i|\le K/2\). In REPORT2 (10) the density relative to the flat pivot density
\[
 h^d\ell^n\rho(E)^{d+1}\, dE\,d^nt\,\frac{dr}{1+r^2}
\]
for each of the \(2^n\) pivot signs lies in \(1\pm e^{-\sqrt\ell}\). Indeed the triangular pivot Jacobian cancels every denominator of \(|g_0|\), the Gaussian log ratio has modulus at most \(10(d+1)^3(K+1)(1+\ell)h^\delta\), and the denominator correction from \(W\) is relatively at most \(\|W\|^2\). The omitted ratio tail is at most \(4/\ell\) out of \(\pi\); the omitted energy mass relative to \(m_d\) is at most \(2e^{-(d+1)K^2/32}\). By §2.4 these marks are all in the image for each sea satisfying the detuning condition in (3). At each \(E\) the probability of such a sea is at least \(1-2MNu\). Equations (5) and §4.1 therefore show that the full axial plateau on these marks differs from \(U_d\) by at most
\[
 U_d\,[12(d+1)^{7/2}\ell^{-1/4}+10/\ell+4\ell^{-2}]
 \le \tfrac14 U_d\ell^{-1/6}.
\]
With the additional test \(q<\tau\), the identical absolute error applies around \(U_d V_d(\tau)/V_d(\infty)\). This argument proves both sides by direct integration on the retained set. Together with §3.4 it bounds the total omitted axial mass by \(U_d\ell^{-1/6}\).

4. **Derived here using proved inputs.** On the retained bare marks there are two orthonormal states within \(e^{-\sqrt\ell}\) in norm, up to signs, of the endpoint directions \(\theta=(1,r)/\sqrt{1+r^2}\) and \(\phi=(r,-1)/\sqrt{1+r^2}\), extended by zeros. The first is marked; the second has energy difference \(\Delta\) with
\[
 \tfrac12|g_0(r+1/r)|\le |\Delta|\le 2|g_0(r+1/r)|.
\]
For an explicit justification, the bare Schur pencil at \(E+g_0 z\), divided by \(g_0\), is \(M(r)-z I-zW^t(I-g_0zG)^{-1}W\) as in REPORT5 (4), with eigenvalues \(0,m=r+1/r\) for \(M(r)\). For \(|z|\le 4\ell+4\) the perturbation norm is at most \(2(4\ell+4)\|W\|^2\), by step 2. At \(z=m\pm 4(4\ell+4)\|W\|^2\) the eigenvalue branch from \(m-z\) has opposite signs, giving a real zero in between. Its endpoint component along \(\theta\) is bounded by the perturbation norm divided by \(|z|\), and its interior norm relative to the endpoint norm is at most \(2\|W\|\). The marked vector obeys the same norm bound directly. All these errors fit within \(e^{-\sqrt\ell}\).

5. **Derived here.** Transfer the time test back to the full patch. Let \(v'\) be the bare companion in step 4, extended by zero to the sea. Equation (4) gives
\[
 \|(H-E-\Delta)L_Ev'\|
  =|\Delta|\,\|(L_E^{-t}-L_E)v'\|\le4h^{1/2}|\Delta|.
\]
This is a residual *relative to the splitting*, even for exponentially close levels. For the spectral projection \(P\) of \(H-E\) on \([\Delta-|\Delta|/2,\Delta+|\Delta|/2]\), the spectral theorem gives \(\|(1-P)L_Ev'\|\le8h^{1/2}\). The actual normalized mark \(u\) lies within \(2e^{-\sqrt\ell}\) of \(\theta\) and \(\|(1-P)\phi\|\le2e^{-\sqrt\ell}\). In particular for \(R=I-uu^t-P\), both endpoint vectors have \(R\)-projection of norm at most \(4e^{-\sqrt\ell}\), by expanding them in \(\theta,\phi\). The total absolute endpoint products on \(R\) are bounded by the product of those two norms. Also \(|b_j|\ge1/(3\ell)\) at the actual mark. Possible degeneracies of random physical eigenvalues have probability zero.

6. **Derived here.** On \(q<\tau-\delta\), every gap in \(P\) has \(\sigma T\) times its modulus at least \(e^{\ell\delta}/2\). On \(q>\tau+\delta\) the corresponding upper bound is \(6(\ell+1)e^{-\ell\delta}\). On the fast side use \(|\operatorname{sinc}v|\le1/|v|\) and \(\sum|b_k|\le1\); on the slow side use \(|1-\operatorname{sinc}v|\le v^2/6\) and \(\sum b_k=0\). Step 5 then bounds the error of the normalized actual row from \(\mathbf1_{q<\tau}\) by \(e^{-\ell^{1/3}}\). This argument permits several physical eigenvalues in the companion interval and never approximates a large oscillatory phase by an additive phase estimate.

## 5. Conclusion in the joint limit

1. **Derived here.** Sections 3.4 and 4.3 sandwich the axial mass with relative error at most \(\ell^{-1/6}\). Sections 4.3–6 evaluate the retained time rows with additive error at most \(U_d\ell^{-1/6}\). For the remainder use §1.1 with \(B\le U_d\ell^{-1/6}\) and \(\Pi_x\le2U_d\), which costs at most \(2N U_d\ell^{-1/12}\). Adding the far-site and truncation estimates proves (1), since \(N\le10^4 d^2\), \(d\le\ell^{.001}\), and \(\log\ell\ge10000\). For the square sum four axial terms. All remaining exterior sites have graph distance at least \(d+1\) and obey §1.5. This proves the claimed square fraction separately from the half-plane comparison inequalities.

2. **Derived here using proved inputs.** In the auxiliary uniform-step bridge, rotate at the minimum to obtain the excursion; its largest adjacent sum is within one of twice the bridge range. The bridge range in units \(\sqrt{d/3}\) converges to the Brownian-bridge range, with continuous distribution \(F(z)=\sum_{j\in\mathbb Z}(1-4j^2z^2)e^{-2j^2z^2}\) for \(z>0\) (REPORT5 §4 and REVIEW7 §1). Using (1) at varying \(d\) now gives the fraction on the first page. The coefficient from REPORT2 (14) gives the displayed plateau. The bulk factor \(4Mh\ell=\sqrt{8/\pi}\,h\ell\) comes from two signs, the step width \(2\ell\), the hopping and the Gaussian height \(M\). The Gaussian common-energy integral, the endpoint log integral and the pinned excursion volume have been retained with their exact normalizations. In this window all soft-boundary errors in §3 accumulate as \((1+18\log\ell/\ell)^{d-1}\) or as polynomial dimension factors times a vanishing error. No fixed-disorder eigenvalue identification is implicit in this bulk factor.

3. **Derived here.** In the same joint window the first crossing of any fixed \(0<f<1\) satisfies
\[
 \frac{\log(JT_f(d))}{\ell\sqrt d}\longrightarrow
 \frac{2}{\sqrt3}F^{-1}(f).
\]
For \(JT\le1\) use the retained set at \(\tau=0\); all its rows satisfy the slow-side bound uniformly for these earlier times and the discarded-row estimate is uniform as well. For \(JT\ge1\), (1) compares the ordinary fraction uniformly with the nondecreasing excursion-volume fraction. Evaluate at two scaled times bracketing the quantile. The continuity and strict increase of the bridge-range distribution on \((0,\infty)\), together with the uniform comparison for all earlier times, squeeze the first crossing. Strict increase also follows by taking a uniform neighbourhood of a piecewise linear pinned path with range strictly between the two prescribed values; the Brownian bridge gives this neighbourhood positive probability. Continuity of the ordinary population gives existence. This argument allows the actual time fraction to oscillate.

## 6. Spatial inverse rates at fixed disorder

1. **Derived here.** In this section \(0<h\le e^{-6}\), \(d\ge2\), and \(M=1/\sqrt{2\pi}\). For the upper plateau bound take \(s=1-1/\ell\) and \(a=eh(1+2M\ell)\); thus \(c_s h^s\le a<0.04\). Weight all walks by \(e^{\theta x_1}\). The unrestricted sum over length \(m\) is \([a(2+2\cosh\theta)]^m\). On an axial half-plane the unweighted tail therefore has the additional bound \(e^{-\theta d}/[1-a(2+2\cosh\theta)]\) at every positive \(\theta\) with denominator positive. Use REPORT2 §4.1 with the half-plane site projection, choosing the energy cutoff \(4h+\sqrt{2\theta d}\). Letting \(\theta\) increase to its endpoint gives \(r_-\ge-\log b_+\), with
\[
 b_+=\frac{2a}{1-2a+\sqrt{1-4a}}.                                    \tag{6}
\]
In particular \(b_+\le6h\ell\) and \(b_+/(h\ell)\to2eM\). This is the scalar-walk side of the estimate. REPORT8 F3 and REVIEW8 F3 explain its constant loss.

2. **Derived here.** There is a reverse inequality for deleting buffer sites in a *squared resolvent lower bound*. It holds on every finite induced patch, for any \(h>0,\eta>0\), at \(z=i\eta\). If \(j\) is distinct from both endpoints and \(G'\) denotes the resolvent with \(j\) deleted, then, conditional on all other potentials,
\[
 \mathbb E_j |G_{0x}|^2\ge A_h(\eta)|G'_{0x}|^2,\qquad
 A_h(\eta)=\mathbb E\frac{g^2}{(|g|+\eta+4h^2/\eta)^2},\quad g\sim N(0,1).
                                                                        \tag{7}
\]
Indeed \(G_{0x}=G'_{0x}+c/(v_j-\zeta)\) with \(|\zeta|\le\eta+4h^2/\eta\), by Schur complementation, \(\|G'\|\le1/\eta\), and the squared norm of the coupling vector at most \(4h^2\). Replace the squared denominator by its upper bound. The numerator is \(|G'_{0x}v_j+c-\zeta G'_{0x}|^2\); its linear term integrates to zero against the remaining even weight. This argument also covers \(G'_{0x}=0\). Delete the two rows immediately above and below the segment and its two end neighbours in the axial direction, a total of \(2d+4\) sites (only the \(d+1\) sites directly above or below are needed in each row). Iterating (7) lower bounds the expected squared resolvent by \(A_h(\eta)^{2d+4}\) times that of the isolated path. No restriction is placed on other disorder variables.

3. **Derived here.** On the isolated path choose
\[
 c=\tfrac12-1/\sqrt\ell,\quad
 \eta=h^2e^{\sqrt\ell},\quad \epsilon=e^{-\sqrt\ell/2}.
\]
Parametrize a set of its physical potentials by a real solution at energy zero with \(u_{-1}=0,u_0=1\) and
\[
 u_i=\pm e^{s_i},\quad 0\le s_i\le c\ell\ (1\le i\le d+1),\qquad
 v_i=h(u_{i+1}+u_{i-1})/u_i\ (0\le i\le d).
\]
The final value \(u_{d+1}\) is free. There is no imposed eigenvalue. Forward recurrence uniquely reconstructs every \(u_i\), so all sign sheets are disjoint up to boundaries. The absolute Jacobian from the \(s_i\)'s to the potentials is triangular with product \(h^{d+1}|u_{d+1}|\ge h^{d+1}\). Since \(|v_i|\le2h^{1-c}\), the Gaussian probability of this set is at least
\[
 [\,2cM h\ell\, e^{-2h^{2-2c}}\,]^{d+1}.                             \tag{8}
\]
Integration over a full interval of log amplitudes at every site provides the \(\ell\) in this bound.

4. **Derived here.** On every one of these paths let \(U_{-1}=0,U_0=1\) be the forward solution at \(i\eta\) at the same physical potentials, and write \(z_i=U_i/u_i\) for \(i\ge0\). Put \(I_{-1}=0\) and \(I_i=u_i u_{i+1}(z_{i+1}-z_i)\). Subtraction of the two recurrences gives
\[
 I_i=I_{i-1}-i_{\rm im}(\eta/h)u_i^2 z_i,
 \qquad z_{i+1}=z_i+ I_i/(u_i u_{i+1}),
\]
where \(i_{\rm im}=\sqrt{-1}\). The coefficients obey \((\eta/h)u_i^2\le\epsilon^2\) and \(|1/(u_i u_{i+1})|\le1\). Thus the maximum norm of \((z_{i+1},I_i/\epsilon)\) grows by at most \(1+\epsilon+\epsilon^2\le e^{2\epsilon}\) per step, starting at norm one. The determinant recurrence gives \(|\det(H_{\rm path}-i\eta)|=h^{d+1}|U_{d+1}|\), while the absolute endpoint cofactor is \(h^d\). Consequently
\[
 |G^{\rm path}_{0d}(i\eta)|^2\ge h^{2c-2} e^{-4\epsilon(d+1)}
\]
throughout (8). This deterministic inequality at *positive* resolution continues to hold as \(d\to\infty\) with \(h\) fixed.

5. **Derived here.** On an \(N\)-site patch the spectral expansion and Cauchy–Schwarz give \(\sum_j b_j^2\ge (\eta^2/N)|G_{0x}(i\eta)|^2\) sample by sample. Combining steps 2–4 gives the full-patch plateau floor
\[
 \Pi^{\rm patch}_{(d,0),0}
 \ \ge\ \frac{\eta^2h^{2c-2}A_h(\eta)^2}{N}\,b_-^{d+1},\qquad
 b_-= A_h(\eta)^2\,2cM h\ell\,
           \exp[-2h^{2-2c}-4\epsilon].                                \tag{9}
\]
In the full range here \(c>.09,\ \epsilon<.30,\ \eta+4h^2/\eta<.35\), and \(A_h(\eta)\ge2\rho(2)/(1+.35)^2>1/20\) by restricting to \(1\le|g|\le2\). These bounds give \(b_-\ge10^{-5}h\ell\). As \(h\downarrow0\), dominated convergence in (7) gives \(A_h(\eta)\to1\) and hence \(b_-/(h\ell)\to M\). For an explicit estimate, putting \(t=\eta+4h^2/\eta\), one has \(A_h(\eta)\ge(1-2M\sqrt t)/(1+\sqrt t)^2\) by cutting at \(|g|=\sqrt t\).

6. **Derived here.** For the lattice choose \(L=100(d+1)\) and use (9) in the centered open square. In REPORT2 (6) take \(s=1/2\), \(D_L\le 4(6\sqrt h)^L/(1-6\sqrt h)\), \(X\le1+4(2\sqrt h)/(1-6\sqrt h)\), and the energy cutoff \(4h+\sqrt{2L\ell}\). For fixed \(h\) the two errors have inverse rates at least \(100\ell\) and \(50(\ell/2-\log6)\) per unit \(d\). Both strictly exceed \(\ell-\log\ell+\log10^5\) for \(\ell\ge6\). The dimension factor in (9) is polynomial in \(d\). Hence subtraction of the volume error preserves its exponential rate in the lattice axial plateau, and the half-plane contains that site. This proves (2). In particular
\[
 \frac{r_+}{r_-}\le 1+
 \frac{\log(6\cdot10^5)}{\ell-\log\ell-\log6},\qquad
 \limsup_{h\downarrow0}(r_+-r_-)\le\log(2e).
\]
Neither inequality exchanges the order of the spatial and disorder limits. At fixed \(0<h\le e^{-6}\), division of the absolute Cesàro error from REPORT7 §5.2 by (9) with this volume comparison also gives \(\limsup_d d^{-1}\log(JT_f(d))\le-\log b_-\) for each \(0<f<1\). The same absolute error applies to the half-plane by finite-box truncation and the finite-patch eigenvalue-spacing estimate uniform over site projections in REPORT2 §6. This last improvement concerns the constant of a linear upper bound.

## 7. A strict lattice correction at distance proportional to the logarithm of disorder

1. **Derived here.** In this section take \(0<h\le h_*\) and \(d=\lfloor\ell/100\rfloor\), tending to infinity. To get a lattice *lower* bound only, keep \(|E|\le16\) and rerun §2 on the larger segment with the physical cube \(|v_i|\le64\), using \(K=64\) as the common bound for energies and potentials in the elimination. There is a set of seas of probability at least \(1-10^5 N^2 h^{1/4}\), uniformly at each such \(E\), on which
\[
 \|D^{-1}\|\le 2h^{-1/4},\qquad
 |(K^{(0)}-K_{\rm bare})_{ij}|\le h^{|i-j|+3/2}256^{|i-j|}.
                                                                        \tag{12}
\]
Here \(N\) is the same square dimension with \(L=32(d+1)\). For the first estimate exclude an off-segment bare potential within \(2h^{1/4}\) of \(E\) and use the Neumann bound. For the second estimate, expand the off-segment Schur correction in depleted-resolvent walks at fractional exponent \(1/2\), *before* excluding any sea. Each length \(m\) term contributes at most \(h^{m/2}2^{m-1}\), by successive Gaussian integrations at its \(m-1\) internal sites. For a diagonal correction the walk starts and ends at the same segment vertex, with its internal sea sites distinct; this follows by starting the expansion at a sea neighbour in the matrix element of \(D^{-1}\). For off-diagonal entries the same expansion applies between the two neighbour sets. With \(k=|i-j|\), all lengths satisfy \(m\ge k+2\), and there are at most \(4^m\) choices at each length. Markov's inequality at the threshold in (12) gives failure probability at most \(128 h^{1/4}(8/16)^k\). Union over the segment entries and combine the two exclusions. This use of a fractional moment costs only a probability on the *independent sea* of a lower-bound construction.

2. **Derived here.** On (12), the initial coefficient envelope of §2.2 is now \(h^{3/2}256^d\). The bound through the last elimination is \(h^{3/2}[256\cdot40(65)]^d\le h^{4/3}\), since \(\log[256\cdot40(65)]/100<1/6\). The shear and diagonal factors differ from the identity by at most \(10(d+1)^2 h^{4/3}\) in norm for their accumulated product, and the sea congruence costs at most \(8h^{3/4}\). Thus (4) and (5) with their same final tolerances still hold. In §2.4 the maximum diagonal change is now at most \(20(d+1)65h^{4/3}\le h\). The image contains \(|w_i|\le32\). At fixed \(E\) first integrate over these seas and then over the image. This proves that the axial patch plateau is at least \((1-h^{1/3})(1-10^5N^2h^{1/4})\) times the bare plateau restricted to \(|E|\le16, |w_i|\le 24\). The volume error from the patch to the lattice is below \(h^{d+1}\) here by the same direct boundary calculation as §1.4 (its estimate is exponential in \(L\ell\)). This is the step needed to infer a strict correction on the *square lattice*.

3. **Derived here using proved inputs.** In the path formula §3.1 restrict \(|y_i|\le D=\ell+\log4\). Then \(|h q_i|\le8\), and \(|E|\le16\) implies \(|w_i|\le24\). The Gaussian common energy conditional on the \(q_i\) has mean \(-h\sum q_i/(d+1)\) of modulus at most 8 and variance \(1/(d+1)\). Truncation costs at most a fraction \(2e^{-32(d+1)}\). Completing the square gives an energy integral bounded below by
\[
 (1-2e^{-32(d+1)}) m_d\exp[-h^2\sum q_i^2/2].
\]
Sum over signs. The independent adjacent sign products give exactly the product of coshes in REPORT7 §2.2; dropping these factors gives a lower bound. Consequently the restricted bare plateau is at least
\[
 (1-2e^{-32(d+1)})m_d(2hZ_h)^d\mathbb E A,qquad
 Z_h=\int_{-D}^{D}e^{-h^2\cosh(2y)}dy ,
\]
where the \(d\) steps in \(A\) are independent with this normalized truncated density. The Bessel integral and small-argument expansion in REPORT7 §2.2–3 give
\[
 Z_h=2\ell+\log2-\gamma-E_1(8)+o(1).
\]
Indeed the two omitted tails together are \(\int_8^\infty e^{-t-h^4/(4t)}dt/t\) by \(t=h^2e^{2y}/2\) on the positive tail. The truncation leaves a strictly positive constant correction to the log-step width.

4. **Derived here.** A cyclic inequality keeps the endpoint weight \(A\) with its sharp lower constant. For arbitrary real increments of sum \(v\), write \(\pi_k=e^{2s_k}/\sum_{j=0}^{d-1}e^{2s_j}\). For rotation beginning just after partial sum \(s_k\), its weight is
\[
 A_k=\frac{e^v\pi_k}
 {(1+e^{2v})\pi_k+\sum_{j>k}^{d-1}\pi_j+e^{2v}\sum_{j<k}\pi_j}
 \ \ge\ \frac{\pi_k}{2\cosh v}.
\]
All indices in the sums lie between 0 and \(d-1\). This follows by writing out the wrapped partial sums and counting both endpoints. Since the product law is rotation invariant, \(\mathbb E A\ge d^{-1}\mathbb E[1/(2\cosh s_d)]\). This avoids a maximal-inequality loss at the very small relative scale of (11).

5. **Derived here.** If \(p_{h,d}\) denotes the density of \(s_d\) for these truncated steps, then \(\ell\sqrt d\,p_{h,d}(v)\to\sqrt{3/(2\pi)}\) uniformly on bounded \(v\)-intervals. Here are details of the triangular-array local limit. The density of \(y/\ell\) tends in \(L^1\) to that of a uniform on \([-1,1]\), by dominated convergence (bounded support inside \([-2,2]\), and \(Z_h/\ell\to2\)). The \(L^1\) error is at most \(8/\ell\): before normalization the missing area on \([-\ell,\ell]\) is at most \(h^2\sinh(2\ell)\le1/2\), and the two added intervals have total length \(2\log4\). Thus its variance is within \(32/\ell\) of \(1/3\), and the fourth moment is at most 16. The symmetric decreasing density including the cutoff has total variation at most \(2\ell/Z_h\le2\). Its characteristic function \(\varphi_h(t)\) therefore has modulus at most \(2/|t|\). On \(|t|\le1/8\) the cosine expansion gives \(0\le\varphi_h(t)\le e^{-t^2/12}\) for sufficiently small \(h\) (variance at least \(1/4\) suffices). On \(1/8\le|t|\le4\) the modulus is bounded by \(\sin(1/8)/(1/8)+8/\ell<.999\), and on \(|t|>4\) the integrated \(d\)th power of \(2/|t|\) is at most \(8\cdot 2^{-d}/(d-1)\). In Fourier inversion substitute \(t=u/\sqrt d\) near zero and use the fourth-moment Taylor bound; the limiting integral is that of \(e^{-u^2/6}\) divided by \(2\pi\). The phase for bounded \(v\) tends uniformly to one. In particular integration on \([-B,B]\) followed by \(B\to\infty\) gives
\[
 \liminf\frac{\ell\,\mathbb E[1/(2\cosh s_d)]}{(\pi/2)f_d^{\rm step}(0)}\ge1
\]
using the uniform-step central density asymptotic in REPORT2 §5.1.7.

6. **Derived here.** Divide the lower bound of steps 2–5 by \(U_d=2^d h^d m_d(\pi/2)\ell^{d-1}2^d f_d^{\rm step}(0)/d\). The surviving factor is \([Z_h/(2\ell)]^d\), with liminf multiplier at least one. This proves (11). The strict numerical inequality follows already from \(\log 2>.69\), \(\gamma<.59\) (use \(H_{50}-\log 50\)), and \(E_1(8)<e^{-8}/8<.001\). For every fixed \(c_0>0\) these distances lie below \(h^{-c_0}\) for sufficiently small \(h\). Taking \(JT=\exp(\xi\ell\sqrt{d+1/2})\) realizes exactly the floor convention in REPORT7 (1) for any fixed \(\xi>0\). The square also has the strict excess relative to \(4U_d\) by summing its four distinct axial landings. This refutes the unmodified plateau part of REPORT7 (1) on the proposed second window. The actual correction could be larger, since the argument used a truncated log density and a one-sided sign sum.

## 8. A sufficient gluing estimate at fixed disorder

1. **Derived here.** For any fixed \(0<h\le e^{-6}\), a concrete remaining estimate sufficient for the *existence* part of L3 is
\[
 \left|\log\frac{Q_{m+n}(\infty)}{Q_m(\infty)Q_n(\infty)}\right|
    \le C(h)\sqrt{m+n}\qquad(m,n\ge1).                                \tag{10}
\]
It suffices to establish this for the actual positive half-plane marks with some effective finite \(C(h)\). To verify the implication put \(l_d=-\log Q_d(\infty)\). Repeated doubling from length \(m\) gives \(|l_{2^j m}-2^j l_m|\le3 C(h)2^j\sqrt m\) by a geometric sum. For arbitrary \(k\), write \(k\) in binary, apply those bounds to its blocks and join them in order of increasing size. The latter joins cost in total at most \(5 C(h)\sqrt{2km}\), since each accumulated length is less than twice its last block length. Finally append the remainder less than \(m\). At fixed \(m\) it has bounded log mass and the last joining cost is \(O_h(\sqrt{km+m})\). Consequently the limsup and liminf of \(l_d/d\) are both within \(3C(h)/\sqrt m\) of \(l_m/m\) for each \(m\), and coincide. This proves an implication only. Equation (9) pays a constant per buffer site. Joining independent copies of that bound cannot give the sublinear error of (10).

2. **Derived here.** For \(0<h\le h_*\) the deterministic matrix bound in §2.2 uses a loss \((8/u)^{d+3}[40(K+1)]^d\) against a gain \(h^2\). At fixed \(h\) that bound eventually grows without limit. Also the compact-path estimate in §3.4 accumulates a factor \([1+18\log\ell/\ell]^{d-1}\). Thus simply applying (1) at fixed \(h\) cannot identify the exponentially tilted measure on long marks. Equations (7)–(9) work around the dimensional restriction for a *lower bound*, but compare a positive-width resolvent to the plateau in one direction. They do not measure the weight of the companion spectral interval in the normalized plateau measure.

3. **Proved input.** For every fixed \(0<h\le1/17.40\), the marked spectral row and the first-crossing estimates are in REPORT7 §§1,5; REVIEW7 §4 gives the walk-tail repair through \(1/11.85\). At each fixed distance in the limit \(h\downarrow0\), shortest paths at one landing contribute through disjoint marked tubes (REPORT7 §4; REVIEW7 §3). The first two-extra-edge detours to the axial site already have multiplicity \(d(d+1)\), and the half-plane also admits one-extra-edge landings. The fixed-distance statement gives no uniform renewal weights through the scale \(d h\ell\asymp1\). The signed connected-set series of REPORT2 has absolute control over shell sums in its certified range. A positive joint law on successive irreducible pieces has yet to be constructed.

## Next theorem and odds

1. **Conjecture (65% subjective odds).** At every fixed \(0<h\le e^{-6}\) the spatial rate exists. My next target is (10), or a one-sided gluing estimate with summable errors along dyadic scales. A viable proof would have to control the shared boundary disorder after weighting both sides by their endpoint amplitudes. The rank-one integration in (7) supplies a computable comparison when a buffer is deleted, but gives up the correlations that could make the cost of joining two already weighted segments sublinear.

2. **Conjecture (40% subjective odds).** For every fixed \(0<h\le h_*\) the ordinary time fraction tends to the proposed bridge-range law after a disorder-dependent rescaling of \(\sqrt d\). I assign lower confidence to this than to existence of the spatial rate because even a spatial gluing theorem leaves the full spectral row in the time average. Section 4.5 suggests a less restrictive test than isolating a single second eigenvalue: control the endpoint projection outside a relative interval of gaps, wide enough to allow several levels. The width, time law and joint weight of such intervals at fixed disorder are open.
