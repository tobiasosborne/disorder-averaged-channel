# Single-time dephasing and local level pairs

## 1. Summary

1. **PROVED.** For every \(J,\sigma>0\) on the Gaussian square lattice and every fixed finite \(R\),
   \(P_R(t)\to 1-\sum_{x\in B_R}\Pi_{xo}\). Each single-site population converges to its own plateau. The averaged signed gap measure of a landing is an atom at zero plus an \(L^1(\mathbb R)\) density. The proof passes a *volume-independent* absolute-continuity estimate off zero to the lattice. The critical estimate conditions on the exterior of two adjacent closed neighbourhoods. No spectral-type assumption enters. Equation (3) gives its constants.
2. **PROVED.** For \(0<h\le1/11.85\), (10) gives an explicit pointwise error tending to zero, uniformly on open boxes and on the lattice. The bound implies decay at least as fast as \((\sigma t)^{-1/[64(A_*+10)]}\) at fixed \(h,R\), where \(A_*=100\cdot32^7\). In particular at fixed \(h,R\) a nonzero leading correction proportional to any fixed negative power of \(\log t\) is **REFUTED** in this regime. At weaker disorder result 1 gives qualitative convergence.
3. **PROVED.** For the same strong-disorder range put \(s=\sigma T\), \(m=(2R+1)^2\). The window error is at most \(H_m[1+\log(2s)]^2/s\) for \(s\ge1\), with \(H_m\) in (5), uniformly in the surrounding volume. The absolute local pair weight in \(0<|e_i-e_j|\le r\), in **scaled** energies, is at most \(mD_0 r[1+\log(2/r)]^2\) for \(0<r\le1\). This proves the literal absolute-weight version of the strong-disorder analogue of `f-target`. It bounds the *integral* of the density near zero. The density also lies globally in \(L^p\), with explicit \(p>1\) and norm bound in §4 step 5. A pointwise bound on that density and a benchmark rate at \(2.309J\) remain open.
4. **PROVED (existing result).** At \(Jt=h^{-\tau}\), fixed \(d\ge2\) and fixed finite \(\tau\), the instantaneous escape divided by \(4h^d\ell^{d-1}\) equals \(k_d V_d(\tau)+O_{d,\tau}(\ell^{-1/8})\). In particular the distance-two coefficient in unnormalized units is \(4h^2\ell\max(0,\min(1,\tau))/\sqrt3\). The accepted `l-axial` and `l-two` explicitly cover a single observation time. Their asymptotic error constant is unspecified. Equation (12) also gives an evaluable additive error for each input using only finite Gaussian moments, with all constants specified.
5. **PROVED MODULO a one-dimensional density estimate**, for the late-time equivalent in (13). A logarithmic singularity of the **gap density**, with coefficient \(c\) and an integrable-derivative remainder specified there, gives a single-time correction \(\pi c/(\sigma t)+o(1/t)\) and a window correction \(\pi c\log(\sigma T)/(\sigma T)+o(\log T/T)\). For \(c\ne0\) these give the leading equivalents. I have not established that singularity, its coefficient, or a sharp late-time equivalent for the lattice.

“PROVED” here denotes a proof in this report or the indicated accepted node. New results await independent review.

## 2. Notation

The dictionary applies, including the distinction between \(P_R(t)\) and \(\bar P_R(T)\).

| Local notation | Meaning or convention |
|---|---|
| \(e_j,u_j\) | Eigenvalues of \(\widetilde H=H/\sigma\), real unit eigenvectors. All gaps below are in these units. |
| \(s\) | Scaled observation time \(\sigma t\) or window \(\sigma T\), as specified. |
| \(m_j(a)=u_j(a)^2\) | Site spectral mass. For a fixed launch \(a\), \(r_i=u_j(i)/u_j(a)\) and \(r'_i=u_k(i)/u_k(a)\) are local signed ratios. Zero-weight rows can be dropped. |
| \(\mu_a\) | Sample spectral probability of \(\delta_a\) in scaled energies. \(\mathcal R_a\) is the gap pushforward of \(\mathbb E[\mu_a\otimes\mu_a]\) under \((E,E')\mapsto E'-E\). |
| \(\mathcal D_{xa}\) | Signed gap measure of the landing, using the product of the two scalar spectral matrix elements at \(x,a\). Thus \(p_t(x)=\int\cos(sg)\,d\mathcal D_{xo}(g)\). |
| Finite boxes | Estimates allow intersections with the lattice boundary. Missing neighbours are omitted in the local equations. |

## 3. Absolute continuity at arbitrary disorder

**Statement.** Let \(n\ge\max(4,4h,1/h)\) be real. Write
\[
 A_*=100\cdot32^7,\quad z_j=n^{-100\cdot32^j}\ (0\le j\le7),\quad
 k(n)=\left(\frac{h z_7}{4n+8h}\right)^2,\qquad C_*=2^{60}(1+h^2).                 \tag{1}
\]
For a finite box put \(D_a=\{i:|i-a|_1\le2\}\cap\Lambda\). Under ordered-pair weight \(\mathbb E\sum_{jk}m_j(a)m_k(a)\), the event
\[
 |e_j-e_k|\ge1/n,\qquad \max_{i\in D_a}|r_i^2-(r'_i)^2|\le k(n)                 \tag{2}
\]
has mass at most \(C_*/n\). For any Borel set \(I\subset\{|g|\ge1/n\}\) of finite Lebesgue measure,
\[
 \mathcal R_a(I)\le 2C_*/n+52M^2 n\,|I|/k(n).                                      \tag{3}
\]
The off-zero absolute-continuity conclusion holds in infinite volume.

⟨1⟩1. **Localize amplitudes in value, without a spatial localization hypothesis.** Discard pairs with either energy outside \([-n,n]\), with either ratio exceeding \(n\) in absolute value anywhere on \(D_a\), or with a potential on \(D_a\) exceeding \(n\) in absolute value. The cost is at most
\[
 2(1+4h^2)/n^2+26/n^2+26 e^{-n^2/2}.
\]
Indeed \(\mathbb E\int E^2\,d\mu_a=1+\deg(a)h^2\). For a ratio, summing \(m_j(a)r_i^2\) gives at most one by completeness. The partner weights sum to one, there are at most thirteen sites, and the final bound is the Gaussian tail union bound.

⟨1⟩2. **A sign-changing edge is forced in the critical case.** On (2) choose signs \(s_i=\pm1\), \(s_a=1\), so that \(|s_i r'_i-r_i|\le\sqrt{k(n)}\); this follows by taking square roots of the difference of squared moduli. For \(i=a\) and for each neighbour of \(a\), let \(L_i=\sum_{y\sim i:s_y\ne s_i}r_y\). Subtract the eigenvalue equations after multiplying the second one at \(i\) by \(s_i\). With \(g=e_k-e_j\) the result is
\[
 |g r_i-2hL_i|\le (2n+4h)\sqrt{k(n)}=h z_7/2 .
\]
Here \(r_a=1\). Since \(h z_7/2<1/(2n)\), some neighbour \(b\) has opposite sign and \(|r_b|\ge1/(16hn)>z_0\). The case of no neighbours cannot contribute. Eliminate \(g\) between the equations at \(a,b\) to obtain
\(|r_b L_a-L_b|\le (n+1)z_7/4\). The left side is the absolute value of a monic quadratic in \(r_b\): the bond contributes \(r_b^2-1\).

⟨1⟩3. **Small entries can be deleted from this polynomial.** The union of the two closed stars has at most eight sites, including \(a,b\). Among the seven intervals \([z_{j+1},z_j)\), \(0\le j\le6\), one contains none of the other at most six moduli. Keep the subset \(S\) of sites of modulus at least \(z_j\); it includes \(a,b\). Set the other entries in \(L_a,L_b\) to zero. The resulting monic polynomial \(p(r_b)\), with the other kept ratios fixed, satisfies
\[
 |p(r_b)|\le 5(n+1)z_{j+1}.
\]
The deletion costs at most \(4(n+1)z_{j+1}\) because each sum has at most four terms. If a complex monic quadratic has modulus at most \(v\) at a real argument, that argument is within \(\sqrt v\) of at least one root. The permitted length in \(r_b\) is thus at most \(4\sqrt{5(n+1)}z_j^{16}\).

⟨1⟩4. **Bound the marked density on the kept sites.** Fix \(S\) and all exterior potentials. Off the finite exterior spectrum the Schur matrix at \(E\) on \(S\) is
\(\operatorname{diag}(v_S)-E I+K_S(E)\), with
\(K_S=-hA_S-B^t(H_c-E)^{-1}B\), where \(H_c\) is the scaled exterior operator and \(\|B\|\le4h\). Integrating \(v_a\) against the mark \(m_j(a)\) replaces \(dv_a\,m_j(a)\) by \(dE\), with the Gaussian evaluated at its reconstructed value. To verify this, delete \(a\); between successive poles of the scalar self-energy the unique \(v_a(E)=E+w^t(H^{(a)}-E)^{-1}w\) has derivative \(1+\|(H^{(a)}-E)^{-1}w\|^2=1/m_j(a)\). Eigenvectors invisible at \(a\) have weight zero. Deleted poles and eigenvalues have zero marked energy measure, including the exterior eigenvalues when the exterior is fixed. In particular a bad energy set depending only on the exterior costs at most \(M\) times its length.

At fixed \(E\), reconstruct \(v_i=E-(K_S r)_i/r_i\) for \(i\in S\setminus\{a\}\), \(r_a=1\). Differentiating the equations shows that the absolute ratio-to-potential Jacobian is
\[
 \frac{|\det[(\operatorname{diag}(v_S)-E I+K_S)_{S\setminus\{a\}}]|}
 {\prod_{i\in S\setminus\{a\}} |r_i|}.
\]
The subscript on the numerator means a principal submatrix. It is invertible for almost all remaining potentials because its determinant is multiaffine with top coefficient one. Given those potentials the linear equations determine the ratios uniquely. On the retained set all denominators are nonzero, so ordinary change of variables applies. With \(|v_i|,|E|\le n\) and \(\|B^t(H_c-E)^{-1}B\|\le n\), the marked density relative to \(dE\prod_{i\ne a}dr_i\) is bounded by \(M^{|S|}(4n/z_j)^{|S|-1}\). The exterior distribution remains its original probability measure. The partner sum has been replaced by its upper bound one after the necessary polynomial constraint was obtained; no independence of the two eigenstates is assumed.

⟨1⟩5. **The Schur cutoff costs a volume-independent amount.** For any fixed \(w\), the Lebesgue length where \(|w^t(H_c-E)^{-1}w|>y\) is at most \(2\|w\|^2/y\). In fact write the function as \(\sum_l c_l/(a_l-E)\) over distinct poles with positive residues. It increases between poles. The positive superlevel lengths sum to the sum of the poles minus the sum of the roots of \(\sum_l c_l/(a_l-E)=y\), one root just to the left of each pole in the corresponding inter-pole interval. Comparison of the two highest coefficients after clearing denominators gives this difference as \(\sum_l c_l/y\). The negative superlevel lengths give the same answer using \(-y\). With no poles both lengths are zero. Test the compressed matrix on the coordinate vectors and the unit vectors \((e_i\pm e_l)/\sqrt2\). If its norm exceeds \(n\), an entry has modulus above \(n/8\) and at least one of these at most 64 quadratic tests exceeds \(n/8\) in modulus. Use \(w=Bv\) for each test vector \(v\). The exceptional length is at most \(2^{15}h^2/n\). This proof permits \(S\) to cut off disconnected exterior components.

⟨1⟩6. **Sum the critical mass.** For each choice of edge, signs, subset and interval the bad Schur part is at most \(M2^{15}h^2/n\). For its complement, multiply the density from step 4 by energy length \(2n\), at most six other free ratio lengths \(2n\) and the quadratic length in step 3. This gives at most
\[
 (2n)^7(4n)^7\,4\sqrt{5(n+1)}\,z_j^9
 \le 2^{26}n^{15} n^{-900}\le 1/n .
\]
There are at most \(4\cdot2^8\cdot2^8\cdot7<2^{21}\) choices. Adding step 1 gives (2) with (1). All cutoffs were applied to the original weighted events; after the polynomial restriction the integrals are upper bounds over supersets.

⟨1⟩7. **Away from criticality two free potentials suffice.** If the squared ratios differ by more than \(k(n)\) at \(i\), then \(i\ne a\) and the absolute Jacobian of \((v_a,v_i)\mapsto(e_j,e_k)\) is
\[
 |m_j(a)m_k(i)-m_j(i)m_k(a)|> k(n)m_j(a)m_k(a).
\]
Indeed the derivatives of a simple eigenvalue are its site intensities. Conditional on the remaining potentials, almost every ordered energy pair has at most two regular preimages counted over **all** ordered spectral indices. To see the count, the two characteristic equations at the prescribed energies are each affine in either site variable separately. Write them \(A_l(x)y+B_l(x)=0\), \(l=1,2\), with affine coefficients in \(x=v_a\). At an isolated regular intersection at least one \(A_l(x)\ne0\), since otherwise the column of derivatives in \(y\) is zero. Then \(y\) is unique and \(A_1 B_2-A_2 B_1\) vanishes at \(x\). If the polynomial vanishes identically all such intersections lie on common curves and have zero Jacobian. Otherwise there are at most two roots. Simple ordered indices are determined by the two energies at a preimage. Finite-box simplicity off a null set follows from the discriminant polynomial, nonzero at widely spaced diagonals. On regular charts ordinary change of variables (partition into countably many disjoint injective pieces) now bounds the mass by \(2M^2/k(n)\) times the energy-pair area per \(i\). With \(|e_j|\le n\) and \(g\in I\) that area is at most \(2n|I|\). Summing at most thirteen sites and adding (2) and the energy tail proves (3).

⟨1⟩8. **Pass to the lattice before taking long time.** Coupled open boxes exhaust the lattice in strong resolvent sense: finitely supported vectors form a core for the real diagonal multiplication operator plus bounded hopping, and the actions there eventually agree. Their scalar site spectral probabilities converge weakly (test first compactly supported continuous functions, then use total mass one). Products and gap pushforwards therefore converge weakly, also after expectation by bounded convergence. For a compact null set a positive distance from zero, surround it by an open set of arbitrarily small length with \(|g|>1/n\) for large \(n\). The open-set inequality for weak convergence and (3), first shrinking the length and then increasing \(n\), give zero mass. Inner regularity proves absolute continuity off zero.

For a signed landing, Cauchy–Schwarz bounds the integral of a continuous test in absolute value by the geometric mean of the two return measures at \(a,x\) applied to its absolute value. This follows by using their ordered-pair weights in finite volume; signed convergence follows by polarization of the site spectral measures and product convergence. Equivalently the total variation on each Borel set is dominated by the arithmetic mean of the two return measures, by continuous approximation. Thus the signed measure also has an \(L^1\) density off zero. Its atom at zero is exactly \(\Pi_{xa}\): for a scalar spectral measure of finite variation its product charges the equal-energy diagonal only through the squares of its atoms, as in `f-intensity` (2). The Fourier transform of an \(L^1\) density vanishes at infinity (approximate by finite step functions in (L^1) and integrate each exponential explicitly). Summing the finitely many landings in the retention square and using conservation proves result 1, including at the benchmark. A qualitative modulus applicable at every disorder is \(\tfrac12\|f(\cdot+\pi/s)-f\|_1\) for the corresponding off-zero density \(f\): translation by \(\pi/s\) reverses the sign of its Fourier transform at \(s\). The modulus vanishes by \(L^1\) continuity of translation. The parameter-only bound (10) in the localized range does not require the density as input.

## 4. A uniform window estimate and the absolute small-gap mass

**Statement.** Suppose \(0<h\le1/11.85\). The following constants use the last row of `h-certificate` throughout:
\[
 \begin{split}
 s_0&=6/7,\quad c=2^{-s_0/2}\Gamma((1-s_0)/2)/\sqrt\pi,\quad
 a_h=c h^{s_0}[1-(1-.5464)(11.85h)^{2(1-s_0)}],\\
 \nu&=2.693851 a_h,\quad \theta=-\log\nu,\quad S_h=4\,3^{51}/(1-\nu),\\
 U_h&=4M(c h^{s_0}/a_h)S_h(4h+1)+4.
 \end{split}\tag{4}
\]
For \(s\ge1\) set
\[
 b(s)=1+\log(2s),\quad D_h=(3+16/\theta)^2,\quad
 H_m=12[8h\sqrt{U_h}+2M m^{3/4}D_h],\quad D_0=2+4H_1.                    \tag{5}
\]
For any \(m\)-site projection, \(m\ge1\), or its complement, the absolute deviation of the ensemble ordinary average from its own plateau is bounded by \(\min(1,H_m b(s)^2/s)\). This holds for the lattice and uniformly for finite open boxes, including noncentered boxes. For scaled gap \(0<|g|\le r\le1\) the *absolute-weight sum* for the same projection is bounded by \(mD_0 r b(1/r)^2\); for the lattice this bounds the total variation on the punctured interval. At any finite volume, in the physical units of `f-target` one can take \(\alpha=1/2,\ C_B=16mD_0\sqrt h\).

⟨1⟩1. **Compare two windows on the same small patch.** The checked contraction in `h-certificate` gives \(\nu<1\). The specific input from `h-spatial` (c) is that the averaged squared norm outside radius \(L-1\) is at most \(U_h e^{-\theta L/2}\) on any finite patch, for any time and any launch. Cut the ambient volume at the boundary of the centered square of radius
\(L=\lceil(8/\theta)\log(2s)\rceil\) about the launch. The inner patch contains \(N\le D_h b(s)^2\) sites. In Duhamel's identity put the cut propagator on the launched side. The hopping across the boundary from the inner patch has norm at most \(4h\), with source in its outermost layer. Jensen's inequality for the averaged boundary norm, followed by the time integral, bounds the expected norm difference at scaled time \(v\le2s\) by \(4hv\sqrt{U_h}e^{-\theta L/4}\). The difference of any two corresponding projection probabilities is bounded by twice the norm difference for unit vectors. Thus each window comparison costs at most \(4h\sqrt{U_h}/s\). A boundary already missing in the ambient volume contributes no bond. If the projection is not wholly in the inner patch its compression there has rank at most \(m\).

⟨1⟩2. **Telescope and identify the correct plateau.** By `f-cut` (4) the small patch's window error is bounded by \(M(N-1)m^{3/4}/v\) at window \(v\); it applies also to the complementary projection by conservation. Compare the windows of sizes \(s,2s\) with the *same* patch plateau. Their difference in the ambient volume is at most \([8h\sqrt{U_h}+2M m^{3/4}D_h] b(s)^2/s\). Iterate at \(2^j s\), where \(b(2^j s)\le(j+1)b(s)\), and sum \(\sum_{j\ge0}(j+1)^2/2^j=12\). The limit is the spectral diagonal by bounded convergence of the sinc kernel on the product spectral measure, site by site. This proves the claimed window estimate in each volume; it avoids any assumption about a static boundary comparison for an unevenly cut box. The lattice-only bound `h-time` (c) has the same logarithmic power.

⟨1⟩3. **A positive Fourier kernel detects all local return pairs.** At launch and observation \(a\), time integration against \(2(1-v/s)/s\) on \(0\le v\le s\) replaces the cosine by \(\operatorname{sinc}^2(sg/2)\). The return pair measure is positive. Its diagonal mass contributes exactly the return plateau. Writing the triangular average as \(2s^{-2}\int_0^s v\,\bar p_{v/\sigma}(a)\,dv\), use the trivial bound one for \(v\le1\) and step 2 for larger \(v\). Its excess above the plateau is at most \((1+2H_1)b(s)^2/s\). On \(0<|g|\le1/s\) the kernel is at least \(1/2\), since \(\sin w/w\ge1-w^2/6\) for \(|w|\le1/2\). Thus the nonzero local return mass is at most \(D_0 b(s)^2/s\).

⟨1⟩4. **Transfer to absolute weights.** On a finite box the site-\(x\) absolute pair weight is \(\sqrt{m_j(a)m_k(a)m_j(x)m_k(x)}\). Sum over the selected pairs and disorder by Cauchy–Schwarz. Both return factors obey step 3 about their own launch, giving the same upper bound for a landing. Expand an \(m\)-site projection in sites and use the triangle inequality before averaging. Complementary projections have opposite off-diagonal weights. The infinite-volume variation bound follows from §3 step 8 and the two return bounds directly on the lattice. With \(r=\delta/\sigma=h(\delta/J)\) and \(0<\delta<J\), \(r<1\), and \(r b(1/r)^2\le16\sqrt r\). Indeed \((1+\log2+y)^2e^{-y/2}\) is maximized on \(y\ge0\) at \(y=4-1-\log2\), with value below 16. This proves the stated power estimate on the whole energy spectrum.

⟨1⟩5. **An integrability exponent for the density itself.** In this regime the off-diagonal density \(f_x\) at a single landing belongs globally to \(L^p\) for an explicit \(p>1\). Let \(n_0=\max(4,4h,1/h)\), \(\beta=1/(4A_*+8)\),
\[
 B_0=\sqrt{n_0}+16D_0+2C_*+1872M^2/h^2,\quad q=1/(1-\beta),\quad p=(1+q)/2 .
\]
Then \(\|f_x\|_p^p\le p/(p-1)+p B_0^q/(q-p)\). In fact for a set of length \(v\in(0,1]\) take \(n=v^{-1/(2A_*+4)}\). If \(n\ge n_0\), use step 3 below frequency \(1/n\), and (3) above it. For the latter bound on the lattice, first apply the open-set argument of §3 step 8 to compact subsets of \(\{|g|>1/n\}\), then use regularity; the two boundary points have zero mass. Since \(1/k(n)\le36h^{-2}n^{2A_*+2}\), the two terms in (3) together are at most \((2C_*+1872M^2/h^2)/n\). The punctured near-zero term is bounded by \(16D_0/\sqrt n\) by step 4. Domination by the mean of the two return measures transfers these bounds to the variation of the landing density. Thus \(\int_I|f_x|\le B_0 v^\beta\). When \(n<n_0\) the bound follows from total variation at most one and \(\sqrt{n_0}v^\beta\ge1\); the latter trivial bound also handles \(v>1\). Consequently \(|\{|f_x|>y\}|\le\min(1/y,(B_0/y)^q)\), by integrating \(|f_x|\) on this very set. Integrating \(p y^{p-1}\) times these two bounds below and above one gives the asserted norm. For escape, sum the \(m\) densities with a minus sign, so its \(L^p\) norm is at most \(m\) times the one-landing norm bound. This global integrability gain and the sharper mass estimate on intervals centered at zero have distinct meanings.

## 5. An explicit single-time bound

**Statement.** In the range of (4), for \(s=\sigma t\ge1\) use the radius \(L\) of §4 step 1 and set
\[
 N=(2L+1)^2,\quad n=s^{1/[16(A_*+10)]},\quad
 \eta=\frac{k(n)}{8(nN)^2},\quad K=4h+\sqrt{6\log(2s)} .                   \tag{6}
\]
Use error one whenever \(n<\max(4,4h,1/h)\) or \(s<1\). Otherwise define
\[
 \begin{split}
 V(s)&=2N e^{-(K-4h)^2/2}+32M^2 (K+2)N^2/n,\\
 Y(s)&=\sqrt{(C_*+2)/n}+V(s)+1000N^4 n/(s\eta^2),                         \end{split}\tag{7}
\]
\[
 Z(s)=Y(s)+[8h\sqrt{U_h}+MN+H_1 b(s)^2]/s.                               \tag{8}
\]
For one landing, for the square, and also for a half-plane one has respectively
\[
 |p_t(x)-\Pi_{xo}|\le\min(1,Z(s)),                                         \tag{9}
\]
\[
 \begin{split}
 |P_R(t)-P_R(\infty)|&\le\min(1,(2R+1)^2 Z(s)),\\
 |Q_d(t)-Q_d(\infty)|&\le\min(1,N Z(s)+2U_h e^{-\theta L/2}).              \end{split}\tag{10}
\]
In a finite box the plateau of each observable refers to that box. The bounds tend to zero; their purpose is an effective proof of dephasing.

⟨1⟩1. **Spacing exceptions in the patch.** Write \(N'\le N\) for its actual cardinality. The probability of a potential larger in modulus than \(K-4h\) is at most \(2N e^{-(K-4h)^2/2}\) by a union bound. Otherwise all levels lie in \([-K,K]\). For an interval \(I\) its level count \(N_I\) obeys \(\mathbb E[N_I(N_I-1)]\le M^2 N^2 |I|^2\): deleting site \(i\) gives \(N_I-1\le N_I^{(i)}\) by interlacing. Multiply by \(\langle i,\mathsf P_I i\rangle\), average \(v_i\) first at cost \(M|I|\) by the marked change in §3 step 4, then sum \(i\). One-site averaging in the deleted matrix gives \(\mathbb E N_I^{(i)}\le (N'-1)M|I|\). Endpoints at fixed energies have zero mass. Intervals of length \(4/n\) with left endpoints on the mesh \(2/n\), beginning at or just below \(-K\), cover any pair in \([-K,K]\) of distance \(<2/n\) in one interval. At most \(Kn+3\) intervals suffice. The probability of a spacing \(<2/n\) is therefore at most \(V(s)\). A box of one site has zero correction and needs no spacing cutoff.

⟨1⟩2. **Low-gradient exceptions.** For an ordered off-diagonal gap \(g=e_k-e_j\), \(G=\|\nabla_v g\|_2\). In the absence of the spacing exception and if \(G<2\eta\), all the differences \(m_j(i)-m_k(i)\) have modulus at most \(2\eta\). At the launch discard \(m_j(o)<1/(nN)\) or \(m_k(o)<1/(nN)\); under return weights these events cost at most \(2/n\) by summing \(N'\) small masses. Otherwise subtract the fractions \(m_j(i)/m_j(o)\), \(m_k(i)/m_k(o)\). Their difference in modulus is at most \(2\eta nN+2\eta(nN)^2\le k(n)\). Now (2) bounds the remaining return mass by \(C_*/n\). For any landing the absolute pair mass on this whole low-gradient event outside the spacing exception is at most \(\sqrt{(C_*+2)/n}\) by Cauchy–Schwarz, using total return weight at \(x\) at most one. The spacing exception costs at most its probability for any landing, since \((\sum_j|u_j(o)u_j(x)|)^2\le1\).

⟨1⟩3. **Integration by parts on the retained pairs.** Let \(\chi(z)=\min(1,\max(0,z-1))\), \(g_{\min}\) the minimum adjacent spacing. Multiply the integrand of each gap by \(\chi(n g_{\min})\chi(G/\eta)\). Step 2 and the spacing estimate cover the omitted absolute mass. On the support of the differentiated integrand the nonzero terms have separations at least \(1/n\) and \(G\ge\eta\). For \(q_{jk}=u_j(o)u_j(x)u_k(o)u_k(x)\), one has \(|q_{jk}|\le1\), \(|\partial_i q_{jk}|\le4n\), \(|\partial_i\partial_l g|\le4n\). In fact differentiating a normalized real eigenvector in a local sign chart puts its derivative on the orthogonal complement with norm at most \(n\|\partial_i\widetilde H\|\le n\) by the reduced inverse. Differentiate the four factors of \(q_{jk}\), or the two squared components in \(\partial_l g\), to get these bounds. Thus \(|\partial_i G|\le4n\sqrt N\) and \(|\partial_i g_{\min}|\le2\) almost everywhere.

Apply \(\nabla e^{isg}=is(\nabla g)e^{isg}\) with vector field \(\nabla g/G^2\). Each component has size at most \(1/\eta\); its same-coordinate derivative has size at most \((4+8\sqrt N)n/\eta^2\). The derivatives of the cutoff product cost at most \(2n+4n\sqrt N/\eta\) per coordinate. Gaussian integration by parts adds \(\mathbb E|v_i|/\eta\le1/\eta\) per coordinate. These estimates, summed over at most \(N\) coordinates and \(N^2\) ordered gaps, give \(1000N^4 n/(s\eta^2)\). For justification at the cut boundaries, extend the cutoff vector field by zero where a spacing or \(G\) falls below threshold. Along coordinate lines it is locally Lipschitz: eigenvalues are Lipschitz by the variational principle, projectors are smooth near simple separated levels, and the functions used for the cutoffs are Lipschitz. Near an actual degeneracy the field vanishes identically. Integration by parts with the scalar Gaussian is valid for this field by absolute continuity on compact intervals and Gaussian decay at infinity. Together the three steps bound the patch correction by \(Y(s)\).

⟨1⟩4. **Recover the ambient plateau.** Compare the ambient instantaneous site probability and its window with their patch counterparts. By §4 step 1 the two errors together are bounded by \(8h\sqrt{U_h}/s\). The difference of the instantaneous and window patch probabilities is at most \(Y(s)+MN/s\) by step 3 and `f-cut` (4). The ambient window differs from its plateau by at most \(H_1 b(s)^2/s\). This proves (9); if the landing is outside the patch its patch probability is identically zero. Sum over the retention square for (10). For a half-plane sum first only in the radius-\(L\) square, then bound the two tails by `h-spatial` (c) at time \(t\) and after time averaging. Pure point type there (or uniform spatial tightness) identifies the plateau with the sum of the site plateaus.

⟨1⟩5. **The bound decays for every fixed \(h\) under (4).** The thresholds in (6) are met for \(s\ge\max(4,4h,1/h)^{16(A_*+10)}\). Since \(4n+8h\le6n\), \(\eta^{-2}\le64\cdot6^4 h^{-4}N^4 n^{4A_*+8}\). The numerator power of \(n\) in the integration-by-parts term obeys \(n^{4A_*+9}\le s^{1/4}\). The remaining powers of \(N\) grow at most as powers of \(b(s)\) with the explicit bound \(N\le D_h b(s)^2\). The other terms in (7) are at most a polynomial in \(b(s)\) times a fixed negative power of \(s\), as are (8) and the tail in (10). Thus all the errors vanish faster than every fixed negative power of \(\log s\). More explicitly, after allowing half of the exponent in \(n^{-1/2}\) to absorb any powers of \(b(s)\), (9)–(10) decay at least as fast as \(s^{-1/[64(A_*+10)]}\). The full all-time majorant is (6)–(10). This conclusion concerns fixed \(h,d\), including the range \(Jt\gg h^{-d}\).

## 6. The single-time law on the strong-disorder time scale

**Statement.** For the infinite square lattice, \(2\le d<\infty\) fixed, \(0<h<1\), \(t=h^{-\tau}/J\), \(\tau\) fixed and real, the asymptotic law as \(h\downarrow0\) is
\[
 P_{d-1}(t)=4h^d\ell^{d-1}\big[k_dV_d(\tau)+O_{d,\tau}(\ell^{-1/8})\big],
 \qquad k_d=\frac{2^{d-1}\pi}{(2\pi)^{d/2}\sqrt{d+1}}.                        \tag{11}
\]
A computable per-input bound for the normalized remainder is (12) below.

⟨1⟩1. **Apply the instantaneous clause of the accepted theorem.** `l-axial` (a) is (11) verbatim for this choice of time, including at a knot or a zero of the coefficient. Its proof marks a level with \(b_j^2=u_j(o)^2u_j(x)^2\); the surviving companion contributes \(1-\cos(\sigma t\,g_{\rm eff}z(r))\) to its normalized row, with the *true* root \(z(r)\) near \(r+1/r\). On the slow side this factor vanishes in the limit. On the fast side the second derivative in the signed endpoint ratio has modulus bounded below on the retained intervals, and oscillatory integration in that ratio kills the cosine (`l-axial` steps 5–6). This argument cannot be replaced by substituting the approximate root into a rapidly varying exponential. The repaired square summation in `l-axial` includes all landings at Manhattan distance at least \(d+1\), including those farther along the axes.

⟨1⟩2. **Evaluate the cut.** By `l-volume` (a,b), \(V_d(\tau)\) is the Euclidean \((d-1)\)-volume with \(y_0=y_d=0,\ y_i\ge0,\ |y_i-y_{i-1}|\le1,\ y_i+y_{i-1}\le\tau\) on every edge. It reaches its full value at \(\tau=d-1\). For \(d=2\), the one free height has interval length \(\max(0,\min(1,\tau))\); \(k_2=1/\sqrt3\). On the wider regime \(Jt\to\infty,\ Jt\le h^{-\varphi}\) with \(\varphi>0\) fixed, `l-two` (c) gives \(P_1(t)\sim (4/\sqrt3)h^2\log\min(Jt,1/h)\) even when \(\log(Jt)/\ell\to0\). Its single-time error on the wider regime is relative little-oh. The arbitrary-width result in `c-log` concerns Abel and ordinary windows in the joint strong-disorder limit. The separate nearest-neighbour crossover, if \(d=1\), is `l-axial` (c): one axial site's order-\(h\) coefficient at fixed \(a=Jt\) is \(\sqrt\pi\,a\int_0^1 J_0(2a\sqrt{v(1-v)})^2\,dv\); it is \(\sqrt\pi/2\) at fixed \(\tau>0\), and zero at fixed \(\tau<0\). The four nearest sites give four times the one-site coefficient in escape from \(B_0\): the fixed-patch reduction in `l-axial` step 1 and the static higher-distance bound in `s-distance` (2) put every more distant site in the lower-order remainder. The conjecture `t-next` (b) instead lets distance grow with \(Jt=d h^{-\tau}\); (11) does not give its lower bound.

⟨1⟩3. **An effective additive error avoids guessing the implicit constant.** Here is an expensive finite arithmetic alternative when a numerical constant for a specified \(h,d,\tau\) is required. Put \(s=h^{-1-\tau}\), \(D=4h^d\ell^{d-1}\) and
\[
 k=\left\lceil 1+16e h s+32e^2s^2+(d+2)\ell/\log2\right\rceil,\qquad
 Y_k=\sum_{j=0}^{k-1}(-is)^j\widetilde H^j\delta_o/j!.
\]
Compute \(B_k=\mathbb E\sum_{x\notin B_{d-1}}|Y_k(x)|^2\) as a **finite sum**: start at \(\delta_o\), multiply each polynomial vector successively by the diagonal indeterminates \(v_i\) and add the four translated vectors times \(-h\) in each application of \(\widetilde H\). Only sites within \(k-1\) steps can occur. In the squared polynomial replace each product by the product of its one-site Gaussian moments, with the moment of degree \(2l\) equal to \((2l)!/(2^l l!)\) and the odd moments zero. Then
\[
 \left|P_{d-1}(t)/D-k_dV_d(\tau)\right|
 \le \left|B_k/D-k_dV_d(\tau)\right|+3\,2^{-k}/D .                            \tag{12}
\]
There are no unevaluated random averages on the right after the stated polynomial operations. Indeed the integral Taylor remainder on real scalar energies has modulus at most \(|sE|^k/k!\). In the \(L^2\) norm of disorder and position, \(\|\widetilde H^k\delta_o\|\le(4h+\sqrt{2k})^k\): expand into lazy walks, with \(j\) diagonal steps in \(\binom{k}{j}4^{k-j}\) words. Hölder bounds the \(L^2\) norm of the product of their \(j\) site variables by \((2k)^{j/2}\), including revisits. Since \(k!\ge(k/e)^k\), the norm error of \(Y_k\) is at most \([es(4h+\sqrt{2k})/k]^k\le2^{-k}\). The change in an averaged squared projection norm is at most \(2\cdot2^{-k}+2^{-2k}\) by Cauchy–Schwarz. This proves (12); conversely its right side exceeds the actual normalized error by at most \(6\,2^{-k}/D\le6h^{d+2}/D\). It therefore tends to zero with the order in (11). The finite-sum bound is a per-input certificate, not a closed-form prefactor for the inherited big-oh estimate.

## 7. Sharp late times and a scalar density problem

**Statement.** In scaled energies write \(f_{h,R}\) for the off-zero density of the **escape** gap measure, i.e. minus the sum of the retention-site densities (the total probability is constant). It is real, even and integrable. The following sufficient condition has an explicit leading constant:
\[
 f_{h,R}(g)=c e^{-|g|}\log(1/|g|)+w(g),\qquad w\in W^{1,1}(\mathbb R).
 \tag{13}
\]
Here \(c\) is a real signed coefficient, and \(w(0)\) is taken in its continuous representative. If (13) holds, then, with \(s=\sigma t\) or \(\sigma T\) respectively,
\[
 \begin{split}
 P_R(t)-P_R(\infty)&=\pi c/s+o(1/s),\\
 \bar P_R(T)-P_R(\infty)&=[\pi c\log s+\pi(c\gamma_{\rm E}+w(0))+o(1)]/s .
 \end{split}\tag{14}
\]
The condition includes control of the density at nonzero frequencies. A small-gap exponent alone does not determine (14).

⟨1⟩1. **Specify the one-dimensional inverse problem from lattice data.** The signed measure \(\delta_0-\sum_{x\in B_R}\mathcal D_{xo}\) has its signed moment of every integer order \(k\ge0\) given by
\[
 \mathbf1_{k=0}-
 \sum_{x\in B_R}\sum_{l=0}^k(-1)^l\binom{k}{l}
    \mathbb E[(\widetilde H^l)_{xo}(\widetilde H^{k-l})_{xo}] .
 \tag{15}
\]
The odd moments vanish by symmetry. Expand \((E'-E)^k\) in the two spectral variables to verify (15); the expectations are the same finite Gaussian operations as in §6 step 3. These moments uniquely specify the measure among finite signed measures with all exponential absolute moments. The actual measure belongs to this class: for a return measure the absolute \(k\)-th gap moment, \(k\ge1\), is at most \([2(4h+\sqrt{2k})]^k\), by \(|E'-E|^k\le2^{k-1}(|E'|^k+|E|^k)\) and the norm estimate of §6 step 3. Variation domination by the two return measures gives the same bound at one landing. Thus the factorially divided series converges after multiplication by any fixed exponential-series parameter to the corresponding Taylor series of the Fourier transform, by absolute convergence. The Fourier transform determines a finite measure: convolve with Gaussians, invert the integrable Gaussian-damped Fourier transforms and let their variance decrease to zero on compact continuous test functions. This supplies a scalar moment prescription independent of any proposed asymptotic. The sharp coefficient problem in (13) is to establish that after removing the atom of this specified scalar measure its density admits that decomposition and to determine \(c\). If it holds, the coefficient is also
\(\lim_{r\downarrow0}\int_{-r}^r f_{h,R}(g)\,dg/[2r\log(1/r)]\), since \(w\) is bounded near zero and direct integration of the logarithm gives \(r\log(1/r)+r\). Other singularities or a different zero-frequency asymptotic would require a different leading term.

⟨1⟩2. **Transform the singular term exactly.** Write \(L_s=\tfrac12\log(1+s^2)\), \(a_s=\arctan s\). For real \(u>0\), integration against \(g^{u-1}e^{-(1-is)g}\) on \(g>0\) gives \(\Gamma(u)(1-is)^{-u}\) (analytic continuation in the Laplace parameter from positive real part on the positive real axis). Negative differentiation in \(u\) at 1 and taking twice the real part gives \(2[\gamma_{\rm E}+L_s+s a_s]/(1+s^2)\). This is \(\pi/s+o(1/s)\). Integrating it in \(s\) from zero gives \(2(\gamma_{\rm E}+L_s)a_s\), as is verified by differentiation and its zero initial value. Its large-\(s\) expansion is \(\pi(\gamma_{\rm E}+\log s)+o(1)\).

⟨1⟩3. **Transform the remainder.** Integrating by parts on the line represents its Fourier transform by \(1/(is)\) times the transform of \(w'\), up to the Fourier sign convention; the boundary values of \(w\) at both infinities vanish by absolute continuity, integrability and integrable derivative. The translation bound at the end of §3 applied to \(w'\) gives the explicit remainder \(\|w'(\cdot+\pi/s)-w'\|_1/(2s)=o(1/s)\). For the integrated cosine, substitute \(w(g)=-\int_g^\infty w'(y)\,dy\) on the positive half-line. The result is \(-2\int_0^\infty w'(y)\operatorname{Si}(sy)\,dy\), where \(\operatorname{Si}(v)=\int_0^v\sin x\,dx/x\). To justify the substitution first truncate the outer \(g\)-integral; the kernel primitive is bounded by 4, by splitting at one and integrating by parts above one. Dominated convergence removes the truncation. The limit of the primitive is \(\pi/2\): exponential damping gives \(\int_0^\infty e^{-b x}\sin(x)\,dx/x=\arctan(1/b)\) by differentiating in the sine frequency, and the tails above \(v\ge1\) are bounded by \(2/v\) uniformly for \(b\ge0\) by integration by parts. The integrated remainder consequently tends to \(\pi w(0)\), with absolute error at most \(2\int_0^\infty|w'(y)|\min(6,2/(sy))\,dy\) by the same primitive and tail bounds. Dividing by \(s\) and combining with step 2 proves (14).

⟨1⟩4. **Identify the obstruction to a sharp claim.** The bound in §4 is compatible with distinct low-frequency singularities. For an explicit scalar comparison, the two even positive densities \(e^{-|g|}\) and \(e^{-|g|}\log(1+1/|g|)\) both have mass \(O(r[1+\log(1/r)])\) on \([-r,r]\): for \(r\le1\) bound the second by \(2r[\log 2+1+\log(1/r)]\) after integration. The first has cosine transform \(2/(1+s^2)\); the second satisfies (13) with \(c=1\) since \(e^{-|g|}\log(1+|g|)\in W^{1,1}\), and has transform \(\pi/s+o(1/s)\). These scalar examples test inference from a bound, not lattice dynamics. At fixed \(d,h\), (10) excludes inverse-logarithmic late relaxation in the certified range. Neither (11), whose limit varies \(h\), nor the spatial transfer eigenvalue in `t-next` fixes the singularity in (15) at one nonzero \(h\).

## 8. Checks

1. **Critical bond, exact calculation.** Denote the contributions from the other crossed neighbours of \(a\) and \(b\) by the two sums \(C_a,C_b\). The eliminated polynomial is \(r_b(r_b+C_a)-(1+C_b)\); its leading coefficient is exactly one, independent of all exterior potentials. If the bond is the sole crossing at both endpoints the only exact critical ratios there are \(r_b=\pm1\). This checks the sign and factor of two in \(g r_i=2hL_i\).
2. **Schur and counting constants.** Eight retained sites require at most \(8+2\binom82=64\) real unit-vector tests. Their total exceptional length is at most \(64\cdot2(4h)^2\cdot8/n=2^{14}h^2/n\), covered by \(2^{15}h^2/n\). The dyadic factor is obtained by differentiating \(\sum_{j\ge0}x^{j+1}=x/(1-x)\) twice after multiplication by \(x\) of the first derivative, giving \((1+x)/(1-x)^3=12\) at \(x=1/2\).
3. **Normalization.** At \(d=2\), \(2\pi\int\rho(E)^3\,dE=1/\sqrt3\), giving the factor \(4/\sqrt3\) for the square. For (15) with \(R=0\) its order-zero moment is zero. Its second moment is \(-2\mathbb E[(\widetilde H^2)_{oo}-v_o^2]=-8h^2\) on the lattice, so its cosine transform starts at \(4h^2s^2\), the leakage into four nearest neighbours. The signed escape measure can have a negative second moment.
4. **Time kernels.** At \(g=0\) the normalized triangular kernel equals one, and at \(g=1/s\) its value is \(4\sin^2(1/2)>1/2\). The logarithmic transform in §7 step 2 has value \(2\gamma_{\rm E}\) at \(s=0\), equal to \(2\int_0^\infty e^{-x}\log(1/x)\,dx\).

5. **Exact rational patch check.** On an open \(5\times5\) square with \(h=1/7,\ E=2/11\), retain four sites and set three amplitude ratios to \(2/3,-3/8,5/6\). The deterministic script reconstructs the full 25-component eigenvector, differentiates the three physical potentials in the ratio variables, compares that determinant with the principal-minor formula of §3 step 4, and recomputes \(dv_a/dE\) from the deleted resolvent. All identities passed in rational arithmetic. The same script checks the eliminated bond polynomial symbolically. Run from the project root with `OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch15/check_local.py`. These are checks of identities, independent of the asymptotic proofs. No disorder sampling was used.

## 9. What failed and what is there instead

- The growing-box use of the fixed-patch discriminant in `f-gap` loses its Fourier power as the inverse cube of the site count. At radius proportional to \(\log s\) its factor \(s^{-1/[16N(N-1)^2]}\) tends to one even before counting prefactors. Equations (1)–(3) instead exploit two neighbouring local eigenvalue equations and use a Schur cutoff independent of the exterior's dimension.
- `k-cut` bounds interference across one prescribed energy. The positive triangular return kernel and the comparison of two return launches in §4 control all local near pairs when dynamical confinement is available. At \(\sigma=2.309J\) equation (3) proves absolute continuity off zero, but its cost \(1/k(n)\) diverges as the exclusion radius \(1/n\) shrinks. It permits near-zero weight in large finite volumes that collapses onto the limiting atom. A bound on the punctured-interval mass uniform down to zero, or a replacement for the volume truncation at resolution \(1/T\), is still missing at the benchmark.
- The normalization in (11) only resolves the leading resonant volume as \(h\downarrow0\). For instance all \(\tau\ge d-1\) give the same coefficient even though \(\sigma t\) can differ by arbitrarily large powers of \(1/h\). At fixed \(h\), the strong-disorder bound allows both a correction of order \(1/t\) and much faster decay. No first nonzero lattice coefficient follows.

## 10. What to do next

1. **Conjecture (55% subjective odds).** At sufficiently small fixed \(h\), for the square-lattice return the off-diagonal mass in \(0<|g|\le r\) has a leading term proportional to \(r\log(1/r)\) with positive coefficient. A test would be to estimate that mass in coupled localization regions of diameter comparable to \(\log(1/r)\), with enough control of the signed density away from zero to justify Fourier inversion at the claimed order. I assign 20% odds to the full regularity condition (13) for fixed-radius escape.
2. **Conjecture (40% subjective odds for the stated estimate at the benchmark).** The absolute-weight bound in `f-target` holds at \(2.309J\). The local regularity proof handles each compact frequency band off zero there. Concentration of nearly identical local intensity profiles when \(g\) is small is the outstanding part.

**Literature reading.** I consulted the abstracts of J. Bellissard and P. D. Hislop, *Smoothness of Correlations in the Anderson Model at Strong Disorder*, and F. Klopp, *Decorrelation estimates for the eigenlevels of the discrete Anderson model in the localized regime*, for context. No theorem from either is used in the proof. [Bellissard–Hislop](https://arxiv.org/abs/math-ph/0605042) · [Klopp](https://arxiv.org/abs/1004.1261)
