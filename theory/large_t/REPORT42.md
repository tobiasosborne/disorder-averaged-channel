# Confinement with Gaussian collar blocks and a sharper signed certificate

## 1. Summary

1. **PROVED (with the stated literature input).** For \(\sigma/J\ge 11.110\), the Gaussian square lattice satisfies
   \[
   \sup_{t\in\mathbb R}P_R(t)\le (4+e^{80027})\,0.999975^{(R+1)/2}
   \qquad(R=0,1,\ldots).
   \]
   \(H\) is almost surely pure point. The proof combines a fresh interval certificate for the signed pivot with Tomar's exact walk bound. With Couronné's published walk bound the same statement holds already for \(\sigma/J\ge 11.135\).
2. **PROVED.** A two-cut test with a one-site-thick collar has an explicit Gaussian decoupling constant \(C_s=2^{1-s/2}c_s\). Its score \(b\) is a boundary count times a maximum of finite-volume fractional moments over depletions. If \(b\le q<1\) uniformly in real energy, it gives infinite-lattice all-time square confinement with base \(\nu=q^{1/(r+2)}\) for template radius \(r\); the prefactor is given in §3.2. One cut gives an identity with a coupled exterior resolvent.
3. **PROVED.** At the thresholds in item 1, all centered squares of radius \(r\ge10^{10}\) pass the buffered criterion with \(q=1/2\) by an analytic majorant of their finite-block integrals. At \(w=12,16,21\), the same score is bounded by \(1/2\) by radii \(3000,600,300\), respectively. There is also a deterministic integration algorithm with explicit pole, tail and grid errors. Its evaluation cost grows exponentially in block area, before counting the possible depletions.
4. **PROVED.** At \(\sigma/J=2.309\), the same buffered test fails at \(E=0\) for every \(0<s<1\) and centered square of radius \(0\) through \(19\). At \(10.1\) it fails through radius \(2\). At \(11.13\) it fails through radius \(1\). A \(2\times2\) template with corner entry fails at all three disorders. These obstructions apply to the stated test with its depletion supremum and collar constant.
5. **REFUTED.** Composing a universal scalar shift test into two-pivot steps, or into steps of any fixed number of pivots, does not remove its centered-channel obstruction. The necessary factor per lattice step is at least \(1.032330\) at \(10.1\) and \(1.001896\) at \(10.60\) after multiplication by the rigorous lower walk growth bound. A two-pivot reduction retaining the conditioned link and source data is given in §3.4. A contracting lattice transfer using those data remains **CONJECTURE** (subjective odds \(20\%\) at \(10.1\)).
6. **PROVED.** The buffered test can be used energy by energy. On a bounded band its real-energy scores have an explicit modulus, and sufficiently large \(|E|\) are automatically easy. Integration of the positive geometric estimate alone cannot turn rates whose essential infimum is zero into a positive spatial rate. No lower threshold is certified by changing the energy partition.
7. **NUMERICS.** Gaussian open-square samples at the benchmark measure only the full-square term of the score. Central-energy scores remain far above one through the largest sampled size. An exponential fit to that term suggests radius about \(450\) to \(520\) for the faster sampled exponents, conditional on persistence of the fitted slope.

A referee of a different model should check the report, including the use of the walk bounds and the interval replay. The numerical threshold for the buffered test in item 3 is inherited from the signed certificate. A strictly lower threshold obtained by integrating finite-block coefficients directly remains open.

## 2. Notation

The dictionary is used throughout. Energies and resolvents are in \(\sigma\)-units. The time \(t\) in \(P_R(t)\) is physical time.

| Local notation | Meaning |
|---|---|
| \(S,S^+\) | A finite block template containing its entry, and its enlargement by all nearest neighbours. For a centered square \(S=B_r\) the letter \(r\) is the block radius. |
| \(D,D'\) | The restrictions \(\Omega\cap S\) and \(\Omega\setminus S^+\) of a finite induced graph \(\Omega\). |
| \(\partial_{\rm e}S\) | Directed outward nearest-neighbour bonds from \(S\). |
| \(w=\sigma/J\) | Disorder-to-hopping ratio. |
| \(N_n,\mu_{\rm SAW}\) | Number of length-\(n\) vertex-self-avoiding walks from \(o\) and its exponential growth constant. |
| \(C_s,b_s(S,E),q\) | Gaussian resolvent bound, buffered score, and uniform upper bound for that score. |
| \(\mathfrak d_s,\varphi_0,\mathcal T_s\) | The normalized shifted negative moment, \(e^{-b^2/2}\) as a function of shift \(b\), and the centered pivot operator. |
| \(s\) inside \(c_s\) or as a fractional exponent | Fractional exponent as in the dictionary's resolvent entries. |

## 3. Proofs

### 3.1. Signed pivot and explicit all-time bound

**Statement.** The thresholds and observable are those of summary item 1.

⟨1⟩1. **The interval certificate bounds the signed integral of \(\texttt{h-criterion}\) at the reference hopping \(h_0\).** At \(w_0=11.110\), use \(s=11/12\), \(\Lambda=.354854\) and \(U=.11\); at \(w_0=11.135\) use the same \(s,U\) and \(\Lambda=.355084\). Use \(m=12\), \(D_0=2Mm U^{2-s}/[(m+1)c_s(1-\Lambda)]\), and
\[
 f(b)=\min\left(1,\frac{\mathfrak d_s(b)-(1-\Lambda)e^{-b^2/2-D_0|b|}}{\Lambda}\right).
\]
Here \(\mathfrak d_s(b)=\mathbb E|v-b|^{-s}/c_s\). The two numerical inequalities are the bound on required loss and the lower bound on attained loss in §4. The proof uses the paired allocation, slope minimization, first-moment Jensen bound, positive Kummer bounds and rectangular cover in \(\texttt{z-threshold}\), proof steps ⟨1⟩2–6. In particular \(\mathfrak d_s(b)\ge e^{-b^2/2}\) by Gaussian pairing, so this is an admissible weight. The code checks the integral over \(u\in(0,U)\) for both signs of \(u\) at the centered Gaussian \(\rho(u)\). The total loss \(\mathcal L\) is at least \(1-\Lambda\), and its unnormalized first moment is at most \((1-\Lambda)D_0\). The actual density in the two signed integrals is at least \(\rho(u)e^{-b^2/2-|b|u}\). Jensen therefore puts the attained loss at least at \(\mathcal L e^{-b^2/2-D_0|b|}\) for each shift. The grid for required loss checks both branches of \(f\), taking the maximum of \(1-\Lambda\) and the upper bounds for \((\mathfrak d_s(b)-\Lambda)e^{b^2/2+D_0|b|}\). It stops only after the upper radial bound on \(\mathfrak d_s(b)\) is below \(\Lambda\). These comparisons prove the universal inequality with the tabulated \(\Lambda\).

⟨1⟩2. **Higher disorder preserves the bound.** For \(r_h=h/h_0\le 1\) use
\[
 L_h=1-(1-\Lambda) r_h^{2(1-s)},\qquad \alpha(h)=c_s h^s L_h .
\]
In the loss integral restrict to \(0<u<r_h^2U\) and set \(u=r_h^2 v\). The two shifted-pole arguments are reproduced at \(h_0\), the free slope absorbs \(r_h^2\), and the smaller shifted density is bounded below by \(\rho(v)e^{-b^2/2-|b|v}\). Thus the loss relative to \(\mathfrak d_s(b)\) is at least \(r_h^{2(1-s)}(\mathfrak d_s(b)-\Lambda f(b))\). Since \(\mathfrak d_s\le f\), the retained integral is at most \(L_h f(b)\). The derivative of \(\alpha\) has the sign of \(s-(2-s)(1-\Lambda)r_h^{2(1-s)}>0\) by the interval comparison at \(r_h=1\). Equation (2) of \(\texttt{h-criterion}\) now applies on all finite induced graphs with weight \(\alpha(h)\).

⟨1⟩3. **A connective-constant input gives an explicit finite-walk majorant.** Use either \(\mu_0=2.6586513\) from Tomar, Theorem 1.1, or \(\mu_0=2.662343\) from Couronné. Let \(\delta>0\), \(\mu_\delta=\mu_0 e^\delta\) and
\[
 C_{\rm walk}=\frac{\mu_0^2 e^{\delta+4/\delta}}{1-e^{-\delta/2}}.
\]
Then \(N_n\le C_{\rm walk}\mu_\delta^n\) for every \(n\ge0\). Here is a derivation of the finite prefactor from the asymptotic upper bound. Let \(B_n^{\rm br}\) count eastward bridges, whose initial vertex is strictly to the left of the rest and whose endpoint is in the rightmost column. Concatenation is injective at fixed component lengths, so \((B_n^{\rm br})^j\le N_{jn}\) and \(B_n^{\rm br}\le\mu_0^n\).

⟨2⟩1. A strictly east half-space walk of \(m\) steps can be unfolded into a bridge of the same length and a strictly decreasing list of positive integer spans of total at most \(m\). Start at the origin and use the last hit of the largest first coordinate as the first cut. From each cut take the last hit of the opposite extremum in the remaining suffix, alternating directions until the endpoint. After a last hit the remaining coordinates are strictly on its interior side. Strict half-space at the first cut and strict separation from both prior extrema at each subsequent cut give strictly decreasing spans. Reflect the westward pieces in their starting column and translate to concatenate. Consecutive pieces lie in successive column slabs, and after each joining point the path lies strictly to its right. The cuts can be recovered as last hits of the successive cumulative spans. Reflection and translation back recover the walk. The number of span lists is bounded by
\[
 e^{m z}\prod_{j\ge1}(1+e^{-jz})\le e^{mz+1/z}
\]
for \(z>0\), since \(\log(1+a)\le a\) and \(e^z-1\ge z\). Take \(z=1/\sqrt m\) for \(m\ge1\). Thus there are at most \(\mu_0^m e^{2\sqrt m}\) strict half-space walks of length \(m\).

⟨2⟩2. Split a walk of length \(n\) at its first minimum of the first coordinate, reverse the prefix, and regard both pieces as weak east half-space walks from that minimum. Prepending one east step to each makes them strict half-space walks of lengths \(j+1\) and \(n-j+1\). Given \(j\) and the two walks, deleting the steps and reversing and translating back recovers the original from its launch at \(o\). Consequently \(N_n\le(n+1)\mu_0^{n+2}\exp(2\sqrt{2(n+2)})\). Use \(2\sqrt{2(n+2)}\le(\delta/2)(n+2)+4/\delta\) and \(n+1\le e^{\delta n/2}/(1-e^{-\delta/2})\) to obtain the claimed majorant.

⟨1⟩4. **Convert the walk tail to a bound at every time.** Take \(\delta=.00005\); the scalar checks give \(\mu_\delta\alpha(h)\le\nu_0=.999975\) at the two reference hoppings and hence everywhere below them. Set \(S_{\rm walk}=C_{\rm walk}/(1-\nu_0)\). For the root cavity vector \(w_x=(G^{(o)}h\mathbf1_{\{\cdot\sim o\}})_x\), subadditivity at exponent \(s\) and the path bound give
\[
 \sum_{|x|_\infty\ge d}\mathbb E|w_x(E)|^s
 \le L_h^{-1}S_{\rm walk}\nu_0^d .
\]
To see the factor, prepend the root hop to each cavity walk, which is injective, and compare its factor \(h^s c_s\) with \(\alpha(h)\). The prepended walk has length at least \(d\). Use the root spectral-averaging step in \(\texttt{s-rate}\) (a): for real energies and a bounded interval \(I\), the expected squared norm of the exterior part of \(e^{-itH}\mathbf1_I(H)\delta_o\) is bounded by \(M\int_I\sum_{|x|_\infty\ge d}\mathbb E|w_x(E)|^s\,dE\), uniformly in \(t\). This follows by Hölder on the eigenfunction sum with powers \(2/(2-s)\) and \(2/s\), and the exact rank-one averaging in \(\texttt{s-remainder}\) (c). The expected high-energy squared norm is at most \(2e^{-(K-4h)^2/2}\) outside \([-K,K]\) by \(\texttt{s-remainder}\) (f). Minkowski and \(K=4h+\sqrt{2d|\log\nu_0|}\) give
\[
 \sup_t P_R(t)\le\left[4M(4h+1)L_h^{-1}S_{\rm walk}+4\right]\nu_0^{d/2}.
\]
In squaring Minkowski, use \((a+b)^2\le2a^2+2b^2\) and \(\sqrt{2y}e^{-y/2}\le1\) for \(y\ge0\). The main prefactor is at most \(e^{80027}\), by the checks at \(h_0\) with \(L_h\ge\Lambda\).

⟨1⟩5. **Infinite volume and spectral type.** The diagonal Gaussian operator is self-adjoint on its multiplication domain, with finitely supported vectors as a core. The hopping is bounded by \(4h\), so the core is also a core for \(\widetilde H\). The square restrictions can be extended by the diagonal on their complements and agree on this core for all sufficiently large squares for each vector in it. Strong resolvent convergence implies convergence of the evolution at fixed time, hence the finite-patch estimate passes to \(P_R(t)\). Apply the finite-site Cesàro identity of \(\texttt{s-series}\) and let \(R\to\infty\) in the uniform escape bound. The expected total atomic root mass is one, so it is one almost surely. By translation invariance and a countable intersection this holds for all basis vectors, proving pure point type.

### 3.2. A buffered block criterion

**Statement.** For any finite nearest-neighbour template \(S\) with \(o\in S\subseteq B_r\), define
\[
 b_s(S,E)=h^{2s} C_s |\partial_{\rm e}S^+|
 \max_{o\in D\subseteq S}\ \sum_{\substack{(u,u')\in\partial_{\rm e}S\\u\in D}}
     \mathbb E|G_D(o,u;E)|^s .                                           \tag{1}
\]
If \(0<q<1\) majorizes (1) at every real \(E\), put \(n_+=(2r+3)^2\) and \(\nu_{\rm B}=q^{1/(r+2)}\). Then
\[
 \sup_t P_R(t)\le
 \left[\,4M(4h+1)\frac{4 h^s C_s n_+}{q(1-q)}+4\,\right]\nu_{\rm B}^{d/2}. \tag{2}
\]
The conclusion includes almost-sure pure point type.

⟨1⟩1. **Two collar potentials suffice to average the middle Green function.** For one site, conditional on the rest, the Schur denominator \(v_u-a\) gives the bound \(c_s\) by Gaussian unimodality. For distinct sites \(u',v\) condition on all other sites. At real energy, the \(2\times2\) Schur complement at the two sites can be written \(m_0 I+D_0'\), where \(m_0=(v_{u'}+v_v)/2\sim N(0,1/2)\) is independent of \(v_{u'}-v_v\) and \(D_0'\) is real symmetric conditional on that difference. For each of its two orthogonal rank-one eigenprojections the magnitude of the off-diagonal entry is at most \(1/2\). Taking the \(s\)-power of the spectral decomposition and using subadditivity gives \(2(1/2)^s\,2^{s/2}c_s=C_s\), uniformly in the two eigenvalues. Schur complements at any fixed real \(E\) exist almost surely, since the finite determinants are polynomials with the monomial that is the product of all diagonal variables occurring with coefficient one.

⟨1⟩2. **The two cuts decouple the left and right factors after collar averaging.** Translate the template so its entry is \(x\), in the current graph \(\Omega\). Let \(D=\Omega\cap(x+S)\), \(D'=\Omega\setminus(x+S^+)\). If \(y\in D'\), cut the bonds between \(D\) and \(\Omega\setminus D\), and expand \(G_\Omega(x,y)\) against \(G_D\) from the left. Next expand \(G_\Omega(u',y)\) against \(G_{D'}\) from the right, since \(u'\in x+S^+\). The resulting identity has terms
\[
 h^2 G_D(x,u)\,G_\Omega(u',v)\,G_{D'}(v',y),
\]
with \((u,u')\) on the first cut and \((v,v')\) on the second. Both \(u',v\) are in the collar \((x+S^+)\setminus(x+S)\), even if they coincide. Subadditivity at exponent \(s\) followed by ⟨1⟩1 leaves a product of functions of the disjoint sets \(D,D'\). The resulting outgoing coefficients are indexed by outer bonds and equal \(h^{2s} C_s\sum_{(u,u')}\mathbb E|G_D(x,u;E)|^s\) for each allowed outer bond, with the sum confined to the actual inner cut. Their total is at most (1).

⟨1⟩3. **Iterate on the depleted graph.** A nonterminal step removes the current template and collar and moves the entry by at most \(r+2\) in max norm. Terminate for \(y\in x+S^+\) using the unconditional bound \(C_s\) from ⟨1⟩1. The total mass of transfer chains of length \(j\) is at most \(q^j\), since their weights do not depend on the target. For each terminal chain at most \(n_+\) sites can be its target, and their distances from the original entry are at most \(j(r+2)+r+1\). Thus, for any starting site \(x\) of any induced graph,
\[
 \sum_{|y-x|_\infty\ge D_1} \mathbb E|G_\Omega(x,y;E)|^s
 \le \frac{C_s n_+}{1-q}\,
    q^{\max(0,\lceil(D_1-r-1)/(r+2)\rceil)}.
\]
The graph strictly loses sites at every nonterminal step, so the expansion is finite before the geometric upper bound is applied. For the root cavity sum use the at most four source neighbours, symmetry of the real resolvent, \(D_1=d-1\), and subadditivity. The displayed exponent is at least \(d/(r+2)-1\), giving the bound \(4h^s C_s n_+\nu_{\rm B}^{d}/[q(1-q)]\). The spectral-averaging and tail proof of §3.1 ⟨1⟩4–5 with this bound gives (2).

⟨1⟩4. **Evaluation from the signed majorant.** For \(S=B_r\), \(r\ge1\), a site in its inner boundary has at most two exits, lies at distance \(r\), and \(|\partial_{\rm e}S^+|=8r+12\). The latter count is \(4(2r+1)\) outer edges normal to the four strips and eight transverse edges at their ends. The signed walk estimate in §3.1 bounds the finite moments in (1), simultaneously on all depletions, by
\[
 b_s(B_r,E)\le 2(8r+12) h^{2s} C_s c_s S_{\rm walk}\nu_0^r .             \tag{3}
\]
This test, including its prefactor, is elementary in \(r\). At \(r=10^{10}\) the interval script bounds the logarithm of the right side at the reference hoppings by a number strictly below \(-\log 2\). For all greater \(r\) it decreases because the successive ratio of the \(r\)-dependent factors is \(\nu_0(1+8/(8r+12))<1\). For all smaller \(h\) the only \(h\)-dependent factor on the right, \(h^{2s}\), decreases. This proves the claimed finite-block upper size, with a square of side \(2r+1\); the estimate is intentionally coarse near the signed threshold.

⟨1⟩5. **Explicit thresholds at further sizes.** For \(w\ge11.26\), use the weight \(\alpha(h)\) from \(\texttt{z-threshold}\) (a) and the upper count \(4\cdot3^{54}(2.683139)^n\) of \(\texttt{z-walk}\). In (3) use \(s=12/13\), \(\nu_0=2.683139\alpha(h)\), \(S_{\rm walk}=4\cdot3^{54}/(1-\nu_0)\). The right side at fixed \(r\) increases with \(h\) because \(h^{2s}\), \(\alpha(h)\) and \(\nu_0^r/(1-\nu_0)\) do. The certified sizes below are sufficient throughout the respective half-lines. Together with (4) they give bounds on the required radius as a function of disorder for this specified criterion.

| \(w\) at least | Sufficient centered block radius for \(q=1/2\) | Input |
|---:|---:|---|
| 11.110 | \(10^{10}\) | Tomar walk bound and the new interval pivot |
| 11.135 | \(10^{10}\) | Couronné walk bound and the new interval pivot |
| 11.26 | 200,000 | \(\texttt{z-walk}\) and \(\texttt{z-threshold}\) |
| 12 | 3,000 | \(\texttt{z-walk}\) and \(\texttt{z-threshold}\) |
| 16 | 600 | \(\texttt{z-walk}\) and \(\texttt{z-threshold}\) |
| 21 | 300 | \(\texttt{z-walk}\) and \(\texttt{z-threshold}\) |

### 3.3. Effective block integration and size obstruction

**Statement.** Gaussian finite-block moments in (1) admit an effective uniform-in-energy enclosure. For the same criterion, the score has the explicit lower bounds below.

⟨1⟩1. **Remove tails and poles with explicit error.** Let \(D\) have \(n\) sites. Fix \(s<p<1\) and write \(\chi=1-s/p\). By ⟨1⟩1 of §3.2 and Hölder, deleting an event of probability \(a\) costs at most \(C_p^{s/p}a^\chi\) per resolvent moment. The probability of a potential outside \([-L,L]\) is at most \(2n e^{-L^2/2}\). For every real \(E\), \(\mathbb P(\operatorname{dist}(E,\operatorname{spec}\widetilde H_D)\le u)\le 2Mnu\). Indeed the indicator is bounded by the trace of the spectral projection onto \([E-u,E+u]\), and rank-one spectral averaging, as in the dictionary, integrates each diagonal projection with upper bound \(2Mu\).

⟨1⟩2. **A midpoint grid away from poles.** Divide each truncated coordinate into cells of mesh at most \(2a\), and the energy window into cells of mesh at most \(2a\). Take \(2a\le\varepsilon\), with rational \(a,\varepsilon,L\), and use rational midpoint data and hopping. Declare a midpoint good when all eigenvalues of \((\widetilde H_D-E_{\rm mid})^2-4\varepsilon^2 I\) are positive. Exact rational determinants of the leading principal minors make this a test, including borderline cells, by the symmetric positive-definiteness criterion. For bad cells the actual point has distance at most \(3\varepsilon\) from the spectrum, since moving the midpoint operator by at most \(2a\) changes each eigenvalue by at most \(2a\) by the min–max principle. Discarding all bad cells costs at most \(C_p^{s/p}(6Mn\varepsilon)^\chi\) uniformly over the energy cell. On good cells both inverse norms are at most \(1/\varepsilon\). The resolvent identity bounds the difference of the two matrix elements by \(2a/\varepsilon^2\). The difference of their absolute \(s\)-powers is at most \((2a/\varepsilon^2)^s\). Thus exact midpoint inverses weighted by interval bounds on the independent Gaussian cell masses give an enclosure with absolute error per side at most
\[
 C_p^{s/p}\!\left[(2ne^{-L^2/2})^\chi+(6Mn\varepsilon)^\chi\right]
 + (2a/\varepsilon^2)^s+\epsilon_{\rm arithmetic}.
\]
The Gaussian cell integrals and rational powers of rational midpoint entries admit one-sided interval sums. For instance, Gaussian cell integrals are bounded by lower and upper Darboux sums using the extrema of \(\rho\) on each cell, and rational powers can be bounded by exact comparison of integer powers. First choose \(L,\varepsilon\) to make the two discarded terms small, then \(a\) to bound the continuity term, then the scalar rounding errors. These choices terminate for each prescribed precision. The determinant test can be carried out by elimination, with \(O(n^3)\) arithmetic operations per cell, and \(O((1+L/a)^n)\) cells per energy. A maximal square has \(n=(2r+1)^2\). The depletion enumeration contains \(2^{n-1}\) subsets before using possible shape reductions. This is a sufficient cost bound for direct certification, including the \(n=4\) case, with no numerical sampling in the enclosure.

⟨1⟩3. **A centered kernel gives a necessary lower bound for each square radius.** Define
\[
 (\mathcal T_s g)(b)=h^s\int_{\mathbb R}\rho(b+u)|u|^{-s}g(h^2/u)\,du .
\]
For \(S=B_r\), \(r\ge1\), retain as \(D\) just the straight segment of \(r+1\) sites from \(o\) to \((r,0)\), and attach all external sites of a finite patch large enough for both cuts. The endpoint of that segment has an outward bond. At \(E=0\) the expected Green moment between its endpoints equals \(c_s(\mathcal T_s^r\mathfrak d_s)(0)\). In fact eliminating a chain from the far endpoint toward the root gives the product of reciprocal pivots multiplied by \(h^r\), by recursive Schur complementation of the endpoint. The starting shift is zero; each next shift is \(h^2/u\) after integrating the just-exposed pivot \(u\); root averaging gives the last factor \(c_s\mathfrak d_s\). This single depleted restriction is a witness in the maximum in (1).

⟨1⟩4. **A finite compression gives a uniform lower bound over exponents.** In the nonnegative basis \(\varphi_i(b)=b^{2i}e^{-b^2/2}/\sqrt{(2i)!}\), the centered operator dominates its compression to \(0\le i,j\le N\) by the even power series of \(\cosh(bu)\). Its matrix entries, with the coefficient of \(\varphi_i\) in \(\mathcal T_s\varphi_j\), are
\[
 (A_\eta)_{ij}
 =\frac{2Mh\,h^{2i+2j}K_{i-j+\eta}(h^2)}{\sqrt{(2i)!(2j)!}},
 \qquad \eta=(1-s)/2 .
\]
Here \(K_\gamma(z)=\int_0^\infty e^{-z\cosh v}\cosh(\gamma v)\,dv\). This is the compression of \(\texttt{z-obstruction}\), obtained by \(u=h e^{v/2}\) on \(u>0\); it applies also to the finite powers used here. Since \(\mathfrak d_s\ge\varphi_0\), evaluation at zero gives \((\mathcal T_s^r\mathfrak d_s)(0)\ge (A_\eta^r)_{00}\). For each pair of opposite tilts the geometric mean of the corresponding entries bounds \(A_0\) from above by integral Cauchy–Schwarz. Multiply along each closed index sequence from \(0\) to \(0\), and apply Cauchy–Schwarz to their sum. The two opposite-tilt sums coincide by transposition; thus \((A_\eta^r)_{00}\ge (A_0^r)_{00}\), including odd \(r\).

⟨1⟩5. **Explicit lower recurrence.** Retain in \(A_0\) only the first row and first column. Call the central diagonal \(D_{\rm c}=2MhK_0(h^2)\). The squared norm of its entries off that diagonal is bounded below by
\[
 B_{\rm c}^2=(2Mh\,h^2 K_1(h^2))^2 \sum_{j=1}^N \frac{4^{j-1}((j-1)!)^2}{(2j)!}.
\]
This uses \(K_{j+1}=K_{j-1}+(2j/h^2)K_j\) from integration by parts as in \(\texttt{z-obstruction}\). Closed walks in the retained matrix are concatenations of central self-edges and out-and-back pairs. Hence with \(a_0=1,\ a_1=D_{\rm c},\ a_j=D_{\rm c}a_{j-1}+B_{\rm c}^2 a_{j-2}\), the real score obeys
\[
 b_s(B_r,0)\ge (8r+12)(h^s c_s)^2 a_r,\qquad r\ge1.                        \tag{4}
\]
Here \(C_s\ge c_s\) has been used. At \(r=0\) the sharper lower bound \(48(h^s c_s)^2\) uses the four inner exits of the singleton. For a \(2\times2\) block entered at a corner use \(D=\{o\}\), two inner exits and sixteen outer exits, giving at least \(32(h^s c_s)^2\). These dimer- and short-chain calculations enter only as exact witnesses inside the depleted-volume criterion. They give no inference about the lattice dynamics of a small patch.

⟨1⟩6. **Numerical evaluation of (4).** The quantity \(c_s\) is log-convex by Hölder and \(c_s\ge1=c_0\) by Jensen applied to \(v^2\) of mean one. Convexity of \(\log c_s\) with the minimum at zero implies that \(c_s\) increases. For \(h<1\) the product of the left-end \(c_s\) and the right-end \(h^s\) gives a lower bound on every interval of an exponent grid. Use 500 intervals, \(N=256\), a right-endpoint lower sum for \(K_0\) on \([0,10]\) of mesh \(1/2000\), and
\[
 h^2K_1(h^2)\ge e^{-h^2}(1-e^{-h})+e^{-h-h^3/2}.
\]
The latter follows by writing the integral as \(\int_0^\infty e^{-\sqrt{y^2+h^4}}dy\) by \(y=h^2\sinh v\), and upper bounding the square root by \(y+h^2\) below \(h\) and by \(y+h^3/2\) above it. The table in §4 gives the resulting bounds for all \(s\) at each of its listed disorders. It brackets the block size from below at those ratios. Equation (3) brackets it from above wherever the signed certificate applies.

⟨1⟩7. **An undepleted plaquette also fails around the new threshold.** At \(E=0\) on the full \(2\times2\) plaquette with corner entry, condition on the other three sites. On the event \(\min_{i\ne o}|v_i|\ge a\), \(a=2/5>2h\), a Neumann expansion about the diagonal bounds the norm of the three-site cavity inverse by \((a-2h)^{-1}\), since its adjacency has degree at most two. The root shift has magnitude at most \(2h^2/(a-2h)\) because the root has two neighbours. Its conditional diagonal moment is at least \(c_s\exp[-(2h^2/(a-2h))^2/2]\) by \(\mathfrak d_s\ge\varphi_0\). The event has probability at least \((1-2Ma)^3\) by independence and the uniform density cap. Retaining just the two corner exits at the root and all sixteen outer exits yields the lower bound
\[
 32(h^s c_s)^2 (1-2Ma)^3\exp[-(2h^2/(a-2h))^2/2]
\]
on the full-plaquette term of (1). The script rounds it down to \(2.748199,\ 2.445471,\ 2.413608\) at \(10.1,\ 11.13,\ 11.249903\), respectively, for all \(s\). Hence taking the undepleted plaquette alone would still leave this particular test above one at those ratios.

### 3.4. Two pivots and what a state needs to retain

**Statement.** An \(m\)-pivot universal shift-only test whose allowed centered words include \(\mathcal T_s^m\) has necessary per-step multiplier at least \(\lambda_{\rm c}=(D_{\rm c}+\sqrt{D_{\rm c}^2+4B_{\rm c}^2})/2\), for each \(N\) in §3.3. The next displayed two-pivot integral is the local problem before taking such a universal bound.

⟨1⟩1. **Condition on the sea and keep the two source ratios.** For consecutive sites \(x,j,l\) of an ordered self-avoiding walk, eliminate all other sites \(\mathscr D\) in the current graph as in \(\texttt{h-criterion}\), step ⟨1⟩3, using the same real Schur complement also as in \(\texttt{c-endpoint}\). The three-site matrix and source are
\[
 \begin{pmatrix}v_x-a&-K&-L_0\\-K&v_j-b&-N_0\\-L_0&-N_0&v_l-c\end{pmatrix},
 \qquad (r_x,r_j,r_l).
\]
The six matrix parameters and the source vector are measurable in the sea only. On the singly or doubly depleted graphs write
\[
 u=v_l-c,\quad p=v_j-b-N_0^2/u,\quad
 g_l=r_l/u,\quad n_j=r_j+N_0g_l,\quad g_j=n_j/p .
\]
Then the root numerator and shift are \(n_x=r_x+L_0g_l+(K+L_0N_0/u)g_j\) and
\(\xi_x=a+L_0^2/u+(K+L_0N_0/u)^2/p\). These identities follow by solving the third row first and substituting in the first two, then solving the second row in the graph without \(x\). In the signed allocation of \(\texttt{h-criterion}\) use \(R_1=n_x/(h g_j)\) and \(R_2=n_j/(h g_l)\); summands with zero denominator are omitted, as in that node. With \(\omega(r)=\mathbf1_{\{r>0\}}\min(r^s,r^{s-1})\), the integrand for this two-hop choice, after dividing out \(|r_l|^s\), is
\[
 h^{2s}\int_{\mathbb R^2}\rho(c+u)\rho(b+N_0^2/u+p)\,
       |pu|^{-s} f(\xi_x)\,\omega(R_1)\omega(R_2)\,dp\,du .              \tag{5}
\]
Indeed each allocation costs \(|h g_j|^s\omega(R_1)\) or \(|h g_l|^s\omega(R_2)\), respectively, with \(|g_j|^s=|p|^{-s}|n_j|^s\). The variables \((u,p)\) have triangular Jacobian one, with their displayed conditional density. Paths hitting \(y\) on the first hop term use the one-pivot terminal estimate of \(\texttt{h-criterion}\) and have no second allocation. Formula (5) is distinct from multiplying weak-tail envelopes of the kind in \(\texttt{k-weak-tail}\).

⟨1⟩2. **The centered test survives arbitrary grouping.** In (5) put \(a=b=L_0=r_x=r_j=0,\ K=N_0=h,\ r_l=1\), and hold \(c\) fixed. Both allocation ratios are one, and (5) is \((\mathcal T_s^2 f)(c)\). These parameters describe a straight consecutive pair with no bypass, at \(E=0\). As a check on the conditioned parameter range, if the sole additional vertex continues the path beyond \(l\), a leaf potential there produces the shift \(c=h^2/v_{\rm leaf}\), and choosing the source at \(l\) gives the displayed \(r_l\); omitting the leaf realizes \(c=0\). This check can also be interpreted purely algebraically as the centered subtest with arbitrary scalar shift. Thus any proposed homogeneous scalar supersolution with \(\mathfrak d_s\le f\le1\) and coefficient \(A_m\) for which the centered \(m\)-word must be majorized has
\[
 \mathcal T_s^m f\le A_m f,\qquad A_m^j\ge (\mathcal T_s^{mj}f)(0)
       \ge (A_0^{mj})_{00}.
\]
The last comparison is the same finite lower compression as in §3.3. The retained row-column matrix has positive eigenvalue at least \(\lambda_{\rm c}\), with its normalized eigenvector nonzero at coordinate zero. To see the eigenvalue, restrict to the span of the coordinate vector at zero and the normalized off-diagonal row vector, where the matrix is \(\left(\begin{smallmatrix}D_{\rm c}&\|{\rm row}\|\\\|{\rm row}\|&0\end{smallmatrix}\right)\). For even \(j\) the spectral expansion of \((A_{\rm retained}^{mj})_{00}\) is nonnegative term by term and at least the squared coordinate times \(\lambda_{\rm c}^{mj}\). Taking \(mj\)-th roots gives \(A_m^{1/m}\ge\lambda_{\rm c}\). A constant weight per \(m\)-edge group still has walk growth \(\mu_{\rm SAW}^m\) in the group length, since its counts along the subsequence \(n=mj\) have that growth. With Jensen's bound \(\mu_{\rm SAW}>2.625622\), the interval evaluation in §4 makes the contraction impossible at both \(10.1\) and \(10.60\).

⟨1⟩3. **What is required of a genuine two-pivot improvement.** If the same centered transition remains an allowed scalar self-transition in a proposed enlarged state, changing the weights away from that transition leaves the preceding obstruction. To go further with (5), one needs a transfer on the set of actually reachable conditioned data that couples the weights of distinct outgoing paths or imposes additional restrictions on centered words depending on spatial history. Specifically at \(10.1\) a two-hop proof by weighted iteration would need a positive bounded supersolution with terminal domination, such that the sum of the weighted two-hop integrals divided by the input weight is at most \(q<1\) on every reachable nonterminal state. The integral is (5) with \(f(\xi_x)\) replaced by the corresponding input-state weight and the propagated quantity checked on the actual depleted state, before forgetting the sea. The one-hop remainders must have a finite bound and the transfer must account for walks stopped at the source. Neither such a supersolution nor the \(\texttt{k-two-pivot}\) joint tail gain with lattice iteration is established here.

### 3.5. Energy-dependent certificates

**Statement.** The block test gives local energy certificates and permits an explicit integration over energy. A noncontracting central band cannot be covered by integrating the same positive walk or block envelope.

⟨1⟩1. **Uniform tails and local stability.** At \(E\) with \(|E|/2>4h\), a finite restriction of size \(n\) has \(\|G_D(E)\|\le (|E|/2-4h)^{-1}\) on the event \(\max_{x\in D}|v_x|\le |E|/2\), by spectral distance. The complement costs at most \(C_p^{s/p}(2ne^{-E^2/8})^\chi\) per entry by Hölder. Multiplying the sum of these two moment bounds by \(h^{2s} C_s|\partial_{\rm e}S^+|\,|\partial_{\rm e}S|\) bounds (1) and tends to zero. On a bounded energy interval the explicit grid error of §3.3 ⟨1⟩2 is uniform. More directly, for \(|E-E'|\le\varepsilon\) use the bad event of distance at most \(2\varepsilon\) from \(E\); on its complement the difference in the two \(s\)-powers is at most \((|E-E'|/\varepsilon^2)^s\). The exceptional event for both expectations costs at most \(2C_p^{s/p}(4Mn\varepsilon)^\chi\). Optimizing by letting \(\varepsilon=|E-E'|^{1/3}\) for nonzero differences gives a modulus tending to zero. The same modulus, multiplied by the number and constants of (1), bounds the maximum over all finite depletions. This permits certification with a finite cover whenever every energy of a compact interval has a strictly contracting block of possibly varying size. Near each energy retain its own block because strict contraction is an open condition. Outside the compact interval use the preceding tail bound or \(\texttt{h-bands}\), which gives a separate single-site tilted estimate. The latter is not needed for this proof.

⟨1⟩2. **Root integration shows exactly what an energy test provides.** For fixed \(s\) and a bounded energy set \(I\) partitioned into finitely many certified bands, use the cavity bound of §3.2 at each energy. In the spectral-averaging step,
\[
 \mathbb E\sum_{|x|_\infty\ge d}
 \big|\langle x,e^{-itH}\mathbf1_I(H)o\rangle\big|^2
 \le M\int_I \frac{4 h^s C_s (2r(E)+3)^2}{q(E)(1-q(E))}
              \,q(E)^{d/(r(E)+2)}\,dE .                                \tag{6}
\]
This is first proved on finite restrictions. It gives the same uniform infinite-volume escape argument after splitting off the tail as in §3.1. If \(s\) changes between finitely many bands, apply the same bound separately and add the square roots by Minkowski, which retains the slowest positive rate. If a band is left untreated, its mean root spectral mass is at most \(M\) times its Lebesgue measure, by rank-one spectral averaging, with no decay in \(d\) from that bound.

⟨1⟩3. **Integration of a positive envelope keeps its essential slow rate.** On any finite energy band where the nonnegative prefactor weight \(g\) is integrable, for \(\int g(E)e^{-d\,a(E)}\,dE\) with \(g>0\) almost everywhere, the lower bound \(e^{-d\,b}\int_{\{a\le b\}}g(E)\,dE\) holds for each \(b\) for which the latter set has positive measure. An upper bound is \(e^{-d\,a_*}\int g\) for \(a_*=\operatorname{ess\,inf} a\). Thus the logarithmic decay rate of this expression is exactly \(a_*\) where it is finite. A rate tending to zero near a central energy cannot be made positive by this integration. Replacing the prefactor in (6) by a positive integrable one and using only this kind of geometric estimate would have the same limitation. New central-band contraction or a different argument for that band is necessary for a new exponential certificate.

## 4. Checks and reproduction

All commands are relative to the project root. The arithmetic certificates use outward interval scalar arithmetic and integer comparisons. Timing fields are diagnostic. The pivot checker is adapted from the \(\texttt{z-threshold}\) verifier with selectable radial mesh, an explicit upward interval endpoint in the paired-loss cap formula and an independent scalar Gamma enclosure. In \(\texttt{gaussian.py}\) the degree-256 Taylor polynomial for \(e^{-u}\) is integrated on \([0,48]\) against \(u^{z-1}\), \(z=1/(2m)\). The polynomial overestimates \(e^{-u}\) there by at most \(u^{257}/257!\) by Taylor's theorem. Its termwise integral is \(48^z\) times a sum of exact rationals. The positive tail above 48 is at most \(48^{z-1}e^{-48}\). Thus the Gamma input for the main certificate does not depend on evaluating a special-function library's Gamma routine. The radial grid takes step \(.00025\) with argument \(25\), and the cap grid takes step \(.00012\). It checks all children of every accepted cover and covers the terminal unbounded cells with one-sided reciprocal bounds. Failure to close one cover gives no obstruction to the underlying scalar inequality.

\[
\begin{array}{c|c|c|c|r|c}
 w_0&\Lambda&\text{required loss upper}&\text{loss lower}
 &\text{cover leaves}&\mu_0\alpha(h_0)\text{ upper}\\\hline
 11.110&.354854&.645238967&.645240382&2170&.999923799\\
 11.135&.355084&.645018109&.645018196&3775&.999898954
\end{array}
\]

The block lower scores and centered transfer obstructions are certifiable at individual ratios by the same directed script. The column labeled least score is the least lower endpoint over the stated range of \(r\), after minimizing the lower bound over exponents. The final column is the lower bound on \(\mu_{\rm SAW}\lambda_{\rm c}\) using Jensen's lower \(\mu_{\rm SAW}\).

| \(w\) | Radii excluded, centered squares | Least score lower | \(2\times2\) score lower | Centered transfer factor lower |
|---:|---:|---:|---:|---:|
| 2.309 | 0–19 | 1.125043 | 30.945787 | 2.042574 |
| 4 | 0–9 | 1.060906 | 22.661041 | 1.697732 |
| 6 | 0–4 | 1.593634 | 15.664681 | 1.393725 |
| 8 | 0–3 | 1.130836 | 11.495014 | 1.187157 |
| 10.1 | 0–2 | 1.129915 | 8.748776 | 1.032330 |
| 10.50 | 0–2 | 1.028626 | 8.345768 | 1.007819 |
| 10.60 | 0–2 | 1.005183 | 8.249726 | 1.001896 |
| 11.13 | 0–1 | 1.717908 | 7.769302 | 0.971774 |
| 11.249903 | 0–1 | 1.684472 | 7.666869 | 0.965241 |

The certificate outputs are [pivot-11.110.out](scratch42/pivot-11.110.out), [pivot-11.135.out](scratch42/pivot-11.135.out) and [constants.out](scratch42/constants.out). The sampling and extrapolation logs are [benchmark.out](scratch42/benchmark.out), [benchmark-large.out](scratch42/benchmark-large.out) and [fit_benchmark.out](scratch42/fit_benchmark.out). Reproduce them with the following commands.

```sh
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch42/pivot42.py 11110 354854 11 12 32768 2.6586513 mean 25
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch42/pivot42.py 11135 355084 11 12 32768 2.662343 mean 100
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch42/constants.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch42/benchmark.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch42/benchmark.py 96 128
OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch42/fit_benchmark.py
```

The benchmark script samples the full-square term of (1), using 128 independent Gaussian draws per \((r,E)\) and a real sparse cavity solve. It integrates the launch site's Gaussian analytically using the shifted negative moment \(c_s\,{}_1F_1(s/2;1/2;-\xi_x^2/2)\). Corners enter twice because they have two exit bonds. The seed, sample-half means and largest single-draw share are recorded in the output. The solves and extrapolation use floating arithmetic and the reported spread is descriptive. The central value of the smallest sampled score at radii \(32,48,64,96,128\) is about \(18{,}473,\ 27{,}868,\ 26{,}315,\ 20{,}779,\ 13{,}705\), respectively. The comparison with a threshold of one concerns a necessary term of (1). Write its fit as \(\log[b_{\rm full}(r)/((8r+12)(8r+4))]=c-r/\xi_s\); the removed factor counts both cuts. Fitting the last three, four and five radii at \(E=0\) predicts a full-term crossing at \(r=446\)–\(464\) for \(s=.80\) and \(r=501\)–\(518\) for \(s=.65\), or sides \(893\)–\(1037\) across those two exponents. At \(s=.80\) a single sample accounts for about \(21\%\) of the \(r=96,E=0\) mean. The fit is an estimate based on sampled widths and one energy, sensitive to the slope and rare resonances. The depletion maximum can contract later than this full-term estimate, or the fitted decay may fail to persist.

### Literature inputs

- Aizenman, Schenker, Friedrich and Hundertmark, *Finite-Volume Fractional-Moment Criteria for Anderson Localization*, Comm. Math. Phys. 224 (2001), 219–253. Read in the full-text source, particularly Theorem 1.1 and §2.b, equations (2.17)–(2.18), for the two-cut structure. The report proves the Gaussian constant and the required square-observable implication directly. [Full text](https://arxiv.org/pdf/math-ph/9910022)
- Couronné, *New Upper Bound for the Connective Constant for Square-Lattice Self-Avoiding Walks*, J. Stat. Phys. 192 (2025), 153. Read the theorem and computational sections of the full-text preprint. The report imports the bound rounded upward to \(2.662343\); the automaton calculation is not rerun here. [Full-text preprint](https://arxiv.org/pdf/2211.16146)
- Tomar, *An Upper Bound for the Connective Constant of the Square Lattice*, version 2. Read the theorem and verification sections of the full-text preprint. The proof uses the imported bound \(105432502045487/39656386815908 <2.6586513\), reported as checked in exact integers and formalized in Lean. The large published certificate was not rerun here. [Version 2](https://hexagonmath.org/pdf/2611.00474v2)
- Jensen, *Improved Lower Bounds on the Connective Constants for Two-Dimensional Self-Avoiding Walks*, J. Phys. A 37 (2004), 11521–11529. Read the derivation of the bound and table in the full-text preprint. The report imports \(\mu_{\rm SAW}>2.625622\). [Full-text preprint](https://arxiv.org/pdf/cond-mat/0409381)

## 5. What failed and what is there instead

- The replacement of the full resolvent factor after one cut by an independent outside Dirichlet factor is not an identity. For example, on a plaquette at \(E=0\) with all \(v_i=1+4h\), the strictly positive Neumann hop expansion of the full cross term counts paths that cross the cut, return and cross again. A product of the two Dirichlet factors with one intervening hop only counts paths that cross exactly once. The second cut permits an explicit conditional bound on the returning factor.
- The \(2\times2\) integration is effective even near poles, but for the two-cut criterion its depletion supremum already contains a failing explicit term. Refining the integration alone in that block cannot give contraction at the tested ratios. For larger blocks the score is accessible by rigorous integration, but the explicit dimension and depletion costs differ greatly from those of the scalar pivot program.
- Compressing the centered scalar words into longer steps leaves their exponential rate in the coefficient. A test with new lattice information in the transfer state remains the mechanism by which two pivots could improve on that limit. The record's \(\texttt{z-obstruction}\) is extended here to a centered subtest for all group lengths and, with the imported lower walk count, to \(10.60\). The scope is the uniform centered subtest with constant grouped weight.
- The proved lower-threshold half-line uses tighter pivot parameters and an imported walk bound. The huge blocks certified by (3) quantify a consequence of that half-line and give an explicit size upper bound. An interval-certified smaller threshold from finite-volume block integration, or from the state-dependent energy test, is missing.

## 6. What to do next

- **35% subjective odds** of an independently sharper threshold below \(11.11\) from changing the one-pivot weight and the paired quadrature, perhaps combined with a better explicit finite-walk majorant.
- **20%** of a transfer using actual conditioned links and spatial histories at \(10.1\). Begin with the exact two-variable expression (5), without taking a separate worst case for every possible outgoing branch before evaluating the weighted sum.
- **10%** of a feasible deterministic buffered-box certificate at \(10.1\) using a strong geometric reduction of depletions and conditional integration. The full-box and depletion scores need to be compared on the same Gaussian model.
- **Below 5%** of a direct tensor-grid certificate at \(2.309\). A method with lower cost in area and a finite-volume criterion that avoids the depletion maximum would be needed for sampled size estimates to guide a practical certificate.
