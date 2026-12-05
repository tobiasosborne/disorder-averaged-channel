# Report 40. The inner channel, the bond-walk tail, the plateau inverse and bridge compensation

## 1. Summary

1. **PROVED (a).** For every finite graph and on the already infinite square lattice, independent Gaussian site fields of common variance, all \(J,\sigma>0\) and fixed \(0\le\nu<\infty\), the ordinary inner limit on Hilbert–Schmidt kernels, in the weak operator topology of maps, is
   \[
   \mathbb E\big[\mathcal D_V e^{-\nu\mathcal D_V\mathcal Q\mathcal D_V}\mathcal D_V\big].
   \tag{1}
   \]
   Its population compression is \(\mathbb E[\Pi_V e^{-\nu(I-\Pi_V)}]\). The lattice population formula is already `o-inner`. The extension to coherence tests uses an off-zero gap density for two *different* site spectral probabilities. On arbitrary countable graphs of bounded degree the gap-density result holds, (1) holds at \(\nu=0\), and at positive \(\nu\) it holds under the rotating-pinching mean hypothesis (6) below. Without (6), each averaged matrix element still converges in temporal mean square to (1). Hypothesis (6) holds under almost-sure pure point type, or a free group action by graph automorphisms with finite vertex quotient. Under pure point type convergence is in trace norm on each fixed trace-class input, including on the square lattice for \(\sigma/J\ge11.249903\). Only the variance replacement has a volume-free time error here, given in (7).
2. **PROVED (b).** For the two-hop bond walk at *any* fixed gap parameter \(\mathsf q\ge0\), the coefficient quadratic in centred conductance contrast has finite static magnitude \([A_c/2+2B_c(1/2-2/\pi)]/m_c\), with mean and covariances defined in §4. In walk time its memory density has leading term \((A_c+2B_c)/(8\pi m_c^2 s^2)\), with the explicit error (12). This gives a positive-Laplace-frequency \(z\log(1/z)\) term and, to second order in \(\mathsf q\), recovers the coefficient \(3/(2\pi)\) of `x-pl-ko`. The static weak-contrast expansion in \(\mathsf q\) has an explicit remainder at every finite order by `o-walk`. Identifying a microscopic weak-localisation logarithm still requires an independent microscopic limit.
3. **REFUTED (c), PROVED replacement.** A bounded whole-space inverse limit fails almost surely on the Gaussian square lattice at every \(J,\sigma>0\). Zero lies in the essential spectrum of the sample plateau, with the explicit lower bound (15) on the mean local spectral weight near zero. In finite Gaussian volume the inverse limit exists in norm almost surely. On every bounded-degree graph and every real sample the resolvents converge strongly to the extended resolvent on \((\ker\Pi_V)^\perp\). This is an ordinary whole-space resolvent precisely for an injective plateau.
4. **REFUTED (d), PROVED replacement.** The exact residual Gaussian average is the correlated path factor (16). Two inverse hops separated by \(N^{-2}\) refute uniform per-hop rescaling. On every matrix unit, *after time integration*, (19) bounds the trace error of using \(J e^{-b/(\pi^2N)}\) by \(4b(1+\log N)(2L+4L^2)e^{2L}/(\pi^2N^2)\), \(L=DJt\). This also covers joint \(b=O(N)\) at bounded \(L\). The `o-truncation` induced-norm cutoff for approximation of the original channel remains available. A universal necessity of \(N\asymp b\) fails even in induced trace norm: at fixed \(L>0\), (20) gives vanishing error with zero compensated modes as \(b\to\infty\).

These are author proof states. A referee of a different model is to check the proofs, especially the mixed-site estimate, the general-graph extension and the two different comparison channels in §6. The record status of earlier nodes is unchanged.

## 2. Notation and source

The graph is simple, undirected and finite or countable, with maximum degree at most the finite integer \(D\). The adjacency is \(A\), the hopping is \(-JA\), and \(V=\sigma\operatorname{diag}(v_x)\) with independent standard normals. Use \(\mathsf m_{xy}=|x\rangle\langle y|\), \(\mathsf m_x=\mathsf m_{xx}\), site pinching \(\mathcal P\), and \(\mathcal Q=I-\mathcal P\). On Hilbert–Schmidt operators write \(U(s)X=e^{-isH}Xe^{isH}\), \(S=-i\operatorname{ad}H\), and \(\mathcal D_V=\mathbf1_{\{0\}}(\operatorname{ad}H)\). In particular, on the inner curve \(r=\sqrt\mu\) the family in question is \(\mathcal F(\mu,t)=\mathbb E\exp[t\mathcal S_{-JA+rV}-\nu\mathcal Q]\), with \(\mathcal S_K=-i\operatorname{ad}K\). All averaged maps act on deterministic inputs. \(\operatorname{diag}(v)\) is self-adjoint on its multiplication domain and bounded hopping preserves self-adjointness there.

| Local notation | Relation to the dictionary |
|---|---|
| \(\Pi_V\) | Sample population compression of \(\mathcal D_V\). The dictionary plateau entry \(\Pi_{xy}\) is its expectation. |
| \(\kappa,\nu\) | Dephasing rate of `x-pl-ko` and \(\nu=\kappa t=(1-\mu)\sigma^2t^2\), independent of the dictionary function \(\kappa(\tau)\). |
| \(a,b,L\) | \(Jt,\sigma^2t^2,Da\), respectively. |
| \(\mathsf q,w,z\) | \(\mu\sigma^2/\kappa^2,2J^2/\kappa,p/w\) in the bond model. \(z>0\) is real Laplace frequency in walk units. |
| \(m_c,A_c,B_c\) | Mean, variance and adjacent parallel-bond covariance of the normalized conductance. |
| \(q(s)\) | Site-vector occupation difference on a doubled path, unrelated to \(\mathsf q\). |

I consulted the local full text of I. Kurečić and T. J. Osborne, *Stochastic Integral Representation for the Dynamics of Disordered Systems*, arXiv:1809.04341v1, specifically pp. 1–3, including (19)–(31). Their (20)–(26) give the time-ordered Brownian-bridge representation of the Gaussian average and its multiparameter form. Their (27)–(29) expand the stochastic term, and (30)–(31) give the leading density-operator approximation of Lindblad form. Here the exact family with the scaled bridge coupling and fixed drift is the project's `x-pl-ko` (1). The inner asymptotics, per-mode compensation error and random-conductance expansion are project results. No convergence assertion about the source's series is used as a premise. The diagram, dilation and two-frequency constructions in `x-ch-series`, `x-ch-dilation`, `x-ch-laplace` and `x-ch-anylaw` use other expansions. [Source paper](https://arxiv.org/abs/1809.04341)

## 3. The full ordinary inner limit

### 3.1 A gap-density lemma for matrix units

**Statement.** In units of \(\sigma\), let \(\mu_x\) be the spectral probability of the site \(x\) and let \(R_{xy}\) be the gap pushforward of \(\mathbb E[\mu_x\otimes\mu_y]\) under \(g=E'-E\). This is the positive Liouvillian spectral measure of the matrix unit (up to reversing the frequency convention). On every graph above it is absolutely continuous away from zero. In particular this covers a coherence detector. \(R_{xy}\) for \(x\ne y\) is different from the signed landing measure in `p-pointwise`.

⟨1⟩1. **Obtain the mixed-site estimate from a two-variable Jacobian.** On finite induced subgraphs the discriminant of the characteristic polynomial is nonzero at any diagonal with successive gaps greater than \(2Dh\), by the ordered eigenvalue perturbation bound. Its zero set is null for the joint density (successive one-variable polynomial zero sets and Fubini). Thus ordered eigenvalues are simple almost surely. Write \(m_j(x)=|u_j(x)|^2\). For fixed distinct sites \(x,y\), put \(P_{jk}=m_j(x)m_k(y)\), \(Q_{jk}=m_j(y)m_k(x)\). Then
\[
 P_{jk}\le |P_{jk}-Q_{jk}|+
 \tfrac12[m_j(x)m_k(x)+m_j(y)m_k(y)] .                       \tag{2}
\]
Indeed \(P\le |P-Q|+\sqrt{PQ}\) and the last two products have geometric mean \(\sqrt{PQ}\). For distinct energies the determinant term is the absolute Jacobian for varying \(v_x,v_y\) (differentiate the normalized eigenvalue equation). Conditional on the exterior, the regular multiplicity is at most two, by the multiaffine determinant argument in `p-gap-measure`, proof step 7: at two prescribed energies eliminate one site potential between two bilinear equations, giving a polynomial of degree at most two in the other. A regular intersection fixes the eliminated variable by a nonzero coefficient. An identically zero resultant at such a point gives a common local curve and zero Jacobian. Thus on \(|E|<n, g\in I\subset\mathbb R\setminus\{0\}\) the integral of the determinant, summed over pairs, is at most \(4M^2 n |I|\) by change of variables, including both site densities. The complementary first-energy tail costs at most \((1+Dh^2)/n^2\) by the second moment at \(x\). Consequently
\[
 R_{xy}(I)\le (R_{xx}(I)+R_{yy}(I))/2+4M^2 n|I|+(1+Dh^2)/n^2 . \tag{3}
\]
This step is independent of the graph geometry. On the square lattice the uniform same-site estimate is already `p-gap-measure` (3). The following details supply it for other graphs.

⟨1⟩2. **Uniform return estimate on arbitrary bounded-degree graphs.** Isolated sites have return gap zero. For \(D\ge1\) set
\[
 B_*=1+D^2,\quad m_*=2D+2,\quad n\ge\max(4,D,Dh,1/h),\quad
 z_0=n^{-10m_*},\quad z_{j+1}=z_j^{4m_*+4}\quad(0\le j\le m_*),
 \quad k_*=[h z_{m_*+1}/(4n+2Dh)]^2 .
\]
One choice of constants for every finite induced subgraph and all \(I\subset\{|g|\ge1/n\}\) is
\[
 R_{xx}(I)\le C_*/n+4B_* M^2 n |I|/k_* ,                    \tag{4}
\]
where
\[
 C_*=4(1+Dh^2)+4B_*+
 D\,2^{2m_*}(m_*+1)
 [2M(Dh)^2m_*^3+4\sqrt{2(D+1)}\,8^{m_*}].
\]
Here are the changes and estimates in the marked-site proof of `p-gap-measure`, including the case of graph triangles.

⟨2⟩1. Under the ordered-pair weights \(m_j(x)m_k(x)\), discard either energy of modulus above \(n\), any ratio \(r_i=u_j(i)/u_j(x)\) or partner \(r'_i\) of modulus above \(n\) on the radius-two ball, or any potential there of modulus above \(n\) (scaled units). Zero launch marks carry zero weight. The cost is at most \(2(1+Dh^2)/n^2+2B_*/n^2+2B_*e^{-n^2/2}\). For the ratios use completeness, \(\sum_j m_j(x)|r_i|^2\le1\), and the partner marks sum to one. The ball contains at most \(B_*\) vertices.

⟨2⟩2. On the set where some squared ratio differs from its partner by more than \(k_*\), the Jacobian for \(v_x,v_i\) exceeds \(k_*m_j(x)m_k(x)\). The preceding regular multiplicity and energy cutoff give \(4B_* M^2n|I|/k_*\). Otherwise choose signs \(s_x=1\), \(s_i=\pm1\), with \(|s_ir_i'-r_i|\le\sqrt{k_*}\). Write \(L_i=\sum_{l\sim i:s_l\ne s_i}r_l\). Subtracting the signed eigenvalue equations at the root and its neighbors gives \(|g r_i-2hL_i|\le(2n+Dh)\sqrt{k_*}=h z_{m_*+1}/2\) (one may reverse the gap sign in both equations). Hence \(|L_x|\ge1/(4hn)\) since \(h z_{m_*+1}\le1/n\). Some crossed neighbor \(u\) has \(|r_u|\ge1/(4Dhn)>z_0\). Eliminating \(g\) gives \(|r_u L_x-L_u|\le(n+1)z_{m_*+1}/4\). The polynomial in \(r_u\) is monic quadratic because the edge \(xu\) occurs once and there is no loop at \(u\). Common neighbors of \(u,x\) can occur in its coefficients.

⟨2⟩3. The union of the two closed stars has at most \(m_*\) vertices. Among the \(m_*+1\) intervals \([z_{j+1},z_j)\) at least one contains no modulus in the union. Retain the vertices of modulus at least \(z_j\), including \(x,u\), and replace the remaining ratios by zero in both sums. The monic quadratic then has modulus at most \((D+1)(n+1)z_{j+1}\) since each sum loses at most \(D z_{j+1}\). At fixed remaining retained ratios this confines \(r_u\) to total length at most \(4\sqrt{(D+1)(n+1)}z_j^{2m_*+2}\), by the two complex roots and the product formula.

⟨2⟩4. On a given retained set of size \(l\le m_*\), use the single-eigenvector marked change of variables in `p-gap-measure`, proof step 4, after dropping the partner by its unit total mark. Its proof applies to any principal submatrix: first vary \(v_x\) with weight \(m_j(x)\), so \(m_j(x)\,dv_x=dE\) on the visible branches. Eliminate the exterior at fixed \(E\), then reconstruct each of the other \(l-1\) retained potentials from the eigenvalue equation divided by its nonzero ratio. The absolute Jacobian is the deleted-root principal determinant of the Schur matrix divided by the product of those moduli. The reconstruction is one-to-one on the regular part, since the deleted-root matrix fixes the ratios uniquely. Its determinant as a polynomial of the other retained potentials has leading multiaffine coefficient one. Exceptional exterior energies and poles cost zero in the energy integral, as in that node. If the exterior resolvent compressed by the hopping across the cut has norm at most \(n\), the Schur matrix has norm at most \(3n+Dh\le4n\), so the density is at most \(M^l(4n/z_j)^{l-1}\). The excluded energy length is at most \(2(Dh)^2m_*^3/n\): use the coordinate and normalized signed-pair quadratic tests (at most \(m_*^2\)), threshold \(n/m_*\), cut hopping norm at most \(Dh\), and the scalar positive-residue pole-length bound in `p-gap-measure`, proof step 5. The single-mark energy density is at most \(M\), conditionally on the other potentials.

⟨2⟩5. For the regular part multiply the density by the energy and \(l-2\) free ratio lengths \(2n\) and the restricted length from step 3. This is at most \(4\sqrt{2(D+1)}8^{m_*} n^{2m_*+1} z_j^{m_*+2}\le4\sqrt{2(D+1)}8^{m_*}/n\). There are at most \(D2^{2m_*}(m_*+1)\) choices for the neighbor, signs on the stars, retained set and interval. The cutoffs of step 1 and this sum give (4). In particular all eliminations took place on a uniformly finite set even when the ambient graph is nonperiodic.

⟨1⟩3. **Pass to infinite graphs.** Exhaust by finite induced subgraphs, retain the exterior diagonal and cut all exterior edges. These operators agree eventually with the full operator on each finite-support vector along an exhaustion containing its neighbors. That core and the resolvent bound \(1/|\Im z|\) give strong resolvent convergence. Site probabilities converge weakly (bounded continuous spectral tests, mass one), as do their twofold products and their gap pushforwards, also after expectation by bounded convergence. On an open gap set separated from zero, Portmanteau gives the bounds (3)–(4) with the right sides replaced by their volume-uniform bounds. For a null set lying in \(|g|>2/n\), cover by open sets in \(|g|>1/n\) of arbitrarily small measure. Equations (3)–(4) bound its mass by \(C_*/n+(1+Dh^2)/n^2\). Sending \(n\to\infty\) first for sets a fixed distance from zero, and taking their increasing union, proves the lemma. This argument uses no claim of a bounded density down to zero.

### 3.2 Averaging the dynamics

⟨1⟩1. **The zero-gap operator.** On Hilbert–Schmidt space the projection onto zero gap is
\[
 \mathcal D_V X=\sum_E P_E X P_E,\qquad
 \Pi_V(x,y)=\sum_E |\langle x,P_E y\rangle|^2 .                 \tag{5}
\]
For rank-one tensors the mass of equality in the product spectral measure is the sum of the common atomic masses by Fubini. Approximation by finite rank gives the projection formula. It groups degenerate levels before squaring, independent of eigenbasis. The single-eigenvector formula in the question follows at simple spectrum. The column deficit is \(c_y=\|P_{\rm cont}\delta_y\|^2\), by summing (5) over \(x\).

⟨1⟩2. **Remove the outer free oscillation against every detector.** Work on the joint space \(\mathcal H=L^2(\Omega;\mathfrak S_2)\). The scalar spectral measure of every deterministic matrix unit for the joint generator \(iS\) has an \(L^1\) density off zero by §3.1, with physical gaps obtained by multiplication by \(\sigma\) and possibly reflection. Every Lebesgue-null set off zero therefore has spectral projection annihilating the matrix unit. It also annihilates each bounded random scalar multiple, since joint spectral projections act fiberwise. These multiples span a dense subspace. Thus **every** mixed spectral measure on \(\mathcal H\) has an \(L^1\) density off zero (its total variation is bounded by the product of the two vector norms). Fourier decay of an \(L^1\) function gives \(U(t)\rightharpoonup\mathcal D_V\) on the joint space. This is the part of `p-pointwise` that avoids any assumption of pure point spectrum, now with arbitrary detectors.

⟨1⟩3. **Hypothesis for positive \(\nu\).** On an arbitrary graph an explicit sufficient additional hypothesis is the strong limit on \(\mathcal H\)
\[
 C_T=T^{-1}\int_0^T U(-s)\mathcal P U(s)\,ds\longrightarrow C.       \tag{6}
\]
It holds in each of the following settings.

* At almost-sure pure point type the sample Hilbert–Schmidt space has a complete basis of gap eigenvectors. On a vector in one gap sector \(U(-s)\mathcal P U(s)\) has mean converging strongly by the spectral theorem applied to \(\mathcal P\) of that vector with the matching frequency shift. Linear combinations and the contraction bound give the result samplewise on all vectors. Bounded convergence of squared norms yields (6). This covers every finite graph regardless of degeneracies.
* Suppose a countable group acts freely by graph automorphisms with finite vertex fundamental set \(K\), and the field law is invariant. For a covariant bounded field of operators \(B\) on doubled sites use the squared norm \(\mathbb E\sum_{x\in K,y}\|B\mathsf m_{xy}\|_2^2\). Pinching has squared norm \(|K|\). This norm is unchanged by taking adjoints: in the sum of squared matrix entries contributing to each anchored column, translate the first site of the row to its unique representative in \(K\), transporting all four indices and the field. The translated column now ranges freely, the row is anchored, and the inverse translation is fixed uniquely by the translated column's first site and its representative. Invariance of expectation proves equality. Thus left and right multiplications by \(U(s)\) are isometries, strongly continuous on the completion by dominated convergence on columns and the adjoint equality. The mean ergodic theorem for the conjugation group gives convergence of the means of pinching in this norm. For any one doubled-site column times a bounded scalar the joint Cauchy difference is bounded by this norm times the scalar supremum, by translation. Density and contraction give (6). This extends the trace-per-cell argument of `o-inner`, proof steps 2–3. In particular it applies on the square lattice without a spectral-type assumption.

⟨1⟩4. **Couple the varying variance.** Set \(r=\sqrt{1-\nu/(\sigma t)^2}\), \(t\ge\sqrt\nu/\sigma, t>0\). On input \(\mathsf m_{xy}\) the joint norm error for replacing \(rV\) by \(V\) in the damped evolution is at most
\[
 (1-r)\,[2DJt+\nu+t(2DJ+\sqrt2\,\sigma)+\nu] .                \tag{7}
\]
Indeed \(t(-JA+rV)=rtH+(1-r)t(-JA)\), so removing the bounded extra commutator costs \(2DJt(1-r)\) by contraction and Duhamel. Change damping to \(-r\nu\mathcal Q\) for cost \(\nu(1-r)\). Compare the times \(rt,t\) for \(S-(\nu/t)\mathcal Q\) by integrating its action on the input. That generator's joint norm there is at most \(2DJ+\sqrt2\sigma+\nu/t\) since the field difference has second moment at most \(2\sigma^2\). Finite-support units are in the joint domain. For a population the sharper samplewise bound in `o-inner` (3) is \((1-r)[(2D+\sqrt{2D})Jt+\nu]\), its proof using only the degree. Both vanish since \(1-r=\nu/[(1+r)\sigma^2t^2]\). No comparison of infinite product densities is involved.

⟨1⟩5. **Average the bounded damping.** Under (6), \(C\) commutes with the free group, since translating the integration interval costs \(2|s|/T\), and \(\mathcal D_V C\mathcal D_V=\mathcal D_V\mathcal P\mathcal D_V\) by compression before taking the limit. In the interaction picture on the fractional time interval, the generator is \(B_t(u)=-\nu[I-U(-tu)\mathcal P U(tu)]\), with mean \(B_\infty=-\nu(I-C)\). Its primitive difference on a vector is \(\nu u(C_{tu}-C)f\), zero at \(u=0\), and tends uniformly to zero by the Lipschitz bound \(2\nu\|f\|\). Uniform boundedness extends this to compact vector sets by finite nets. In Duhamel's formula for the difference between the interaction-picture propagator and \(e^{B_\infty}\), integrate the primitive by parts. The backward contraction's derivative costs at most \(\nu\), and both \(e^{uB_\infty}f\) and \(B_\infty e^{uB_\infty}f\) range over compact sets. The boundary and both integral terms thus tend to zero in norm. This is `o-inner`, proof step 4, with (6) as its sole graph-dependent input. Applying step 2 to the remaining \(U(t)e^{B_\infty}f\) proves (1), first on matrix units using (7), then on all deterministic Hilbert–Schmidt inputs and tests by contraction and density. At \(\nu=0\) step 2 alone proves it. Finite dimension upgrades the averaged map limit to norm convergence.

⟨1⟩6. **Interpret the result and its topology.** Expanding the exponential on the zero sector yields the population compression \(e^{-\nu}\sum_{j\ge0}\nu^j\Pi_V^{j+1}/j!\) before averaging. Its missing column mass is the mean killing probability for \(1+\mathrm{Pois}(\nu)\) steps of \(\Pi_V\) with killing \(c_y\) from \(y\), as in `o-inner` (4). This precludes trace-norm convergence on a site input whenever the corresponding deficit is positive, since every prelimit output has trace one. Under pure point type \(\mathcal D_V\) preserves the trace on positive trace-class inputs, by the sum of the eigenprojections. On its range the Poisson series for the full limit inserts \(\mathcal D_V\mathcal P\mathcal D_V\) at each step, a trace-preserving positive map there. Hence the limit preserves trace. For a positive unit-trace input take a finite-rank projection carrying all but \(\epsilon\) of the limit mass. The compressed outputs converge in trace norm by finite dimension and weak matrix-element convergence. For any positive output \(Y\) of trace one and projection \(P\), \(\|Y-PYP\|_1\le2\sqrt{\operatorname{Tr}[(I-P)Y]}\) by factoring through \(Y^{1/2}\) and Hilbert–Schmidt Cauchy–Schwarz. This proves trace-norm convergence by letting \(\epsilon\downarrow0\), and the four positive parts of a general trace-class input give the claim there. `z-threshold` supplies pure point type at the stated lattice threshold. Finally the population formula, as a map preceded by site pinching, would annihilate \(X=\mathsf m_{xy}+\mathsf m_{yx}\) on any finite edge. In fact \(\operatorname{Tr}(HX)=-2J\) forces \(\mathcal D_V X\ne0\) since \(H\) is block diagonal in energy, and its quadratic form in (1) is at least \(e^{-\nu}\mathbb E\|\mathcal D_V X\|_2^2>0\). The distinction already holds on a finite square patch.


### 3.3 An unconditional mean-square limit on every bounded-degree graph

**PROVED.** For deterministic Hilbert–Schmidt input and detector let \(m(t)\) be the matrix element of the averaged inner family and \(m_\infty\) the matrix element of (1). For independent Gaussian disorder on *every* graph of §2,
\[
 \lim_{T\to\infty}\frac1T\int_T^{2T}|m(t)-m_\infty|^2\,dt=0 .
 \tag{7a}
\]
The same holds for the mean over \([0,T]\) if the family is extended boundedly on the initial interval where the inner curve is undefined. Thus at positive \(\nu\) any possible failure of the ordinary limit on a general graph consists of exceptional times of vanishing relative measure, for any fixed detector, input and positive error tolerance.

⟨1⟩1. **Average over flight lengths without averaging the rotating pinching.** For any strongly continuous unitary group \(U\) with invariant projection \(D_0\), bounded insertion operator \(P\), and scalar \(\gamma\), the mean over \([T,2T]\) of \(e^{tS+\gamma P}\), with \(S\) the group generator, converges strongly to \(D_0 e^{\gamma D_0P D_0}D_0\). At order \(n\), Duhamel expands into \(n+1\) free flights with \(n\) insertions. Integrate the ordered jump times in *physical* units, obtaining weight \(\gamma^n/t^n\). Change from the \(n\) ordered times and the total duration \(t\) to \(n+1\) nonnegative flight lengths divided by \(T\), say \(s_0,\ldots,s_n\). The Jacobian of the unscaled difference coordinates is one. Including \(dt/T\), the normalized weight becomes \(\gamma^n(\sum s_i)^{-n}\) on \(1\le\sum s_i\le2\). This bounded integrable scalar weight, with the region indicator, can be approximated in \(L^1([0,2]^{n+1})\) by finite sums of rectangle indicators. The operator error costs at most the scalar \(L^1\) error times \(\|P\|^n\). On a rectangle each flight average \(\int_l^u U(Ts)\,ds\) converges strongly to \((u-l)D_0\) by the unitary mean ergodic theorem. Products converge strongly by their uniform bounds. The weight without \(\gamma^n\) integrates to \(1/n!\), as is also seen before the change of variables by integrating the ordered times. The terms are dominated by \(|\gamma|^n\|P\|^n/n!\). Summation proves the assertion. Taking \(P=\mathcal P,\gamma=\nu\) and restoring \(e^{-\nu}\) gives the mean of \(m(t)\) at fixed variance. The same proof gives a samplewise strong time mean before expectation.

⟨1⟩2. **Eliminate nonzero matching frequencies in the squared annealed element.** Represent \(|m(t)|^2\) at fixed variance on the tensor product of the joint Hilbert space with its conjugate, with *independent copies* of the Gaussian field. Matrix elements on simple tensors are products of the two independent joint matrix elements. The free group there is \(U(t)\otimes\overline{U(t)}\). Its invariant projection is exactly \(\mathcal D\otimes\overline{\mathcal D}\), where \(\mathcal D\) is the joint fiberwise \(\mathcal D_V\): on an elementary tensor the squared spectral mass at equality of the two frequencies is the product-measure mass on their diagonal, and §3.2 step 2 proves there are no point atoms except possibly zero. Fubini gives just the product of the zero masses, and density identifies the projection (its range already contains the tensor of the zero sectors). Apply step 1 with insertion \(\mathcal P\otimes I+I\otimes\overline{\mathcal P}\), scalar \(\nu\), and prefactor \(e^{-2\nu}\). On the invariant subspace the compressed generator is the sum of two commuting copies of the one-copy compression. Its exponential there factorizes. Consequently the mean of \(|m(t)|^2\) tends to \(|m_\infty|^2\). Together with step 1 this gives (7a). Removal of the variance replacement follows from (7), density and uniform contraction, since both the scalar and its squared modulus change by \(o(1)\). For windows \([0,T]\), decompose dyadically into intervals of the proved type, truncating after \(k\) intervals at relative cost at most \(2^{-k}\sup|m-m_\infty|^2\). Chebyshev gives the exceptional-time statement.

## 4. The second-order self-energy and its long-time density

**Statement.** Use walk units and fix \(\mathsf q\ge0\). On a horizontal bond from \(u\) write \(c_u=[1+\mathsf q(v_{u+e_1}-v_u)^2]^{-1}\), and use the rotated definition vertically. Define
\[
 m_c=\mathbb E c_0,\quad A_c=\operatorname{Var}c_0,\quad
 B_c=\operatorname{Cov}(c_0,c_{e_1}),\quad C_c=A_c+2B_c .
 \tag{8}
\]
These are explicit one- and two-gap Gaussian integrals: for independent standard normals \(X,Y,Z\) use \(c_0=(1+\mathsf q(X-Y)^2)^{-1}\), \(c_{e_1}=(1+\mathsf q(Y-Z)^2)^{-1}\). Insert the contrast parameter \(\epsilon\) in the rates \(m_c+\epsilon(c-m_c)\). The actual rates have \(\epsilon=1\). In the axis-1 component at zero external momentum of the diffusivity form in the inverse annealed symbol, the quadratic term is \(-\epsilon^2 I_c(z)\), where
\[
 I_c(z)=\int_{[-\pi,\pi]^2}\frac{(A_c+2B_c\cos k_1)\lambda_1(k)}
 {z+m_c\lambda(k)}\,\frac{d^2k}{(2\pi)^2},\qquad
 \lambda_i=2-2\cos k_i,\quad\lambda=\lambda_1+\lambda_2 .
 \tag{9}
\]
In particular the coefficient concerns the hydrodynamic gradient term. The inverse symbol itself equals \(z\) at zero external momentum by conservation.

⟨1⟩1. **Identify the contrast expansion.** The rate before normalization is twice \(J^2\) times the real part of \(\int_0^\infty e^{-s(\kappa+i\sqrt\mu(V_x-V_y))}\,ds\), as in `o-walk` (a). In the environment representation of `o-walk` (c) let \(Y\) denote the two shift differences on mean-zero functions at external momentum zero, \(e=(1,0)\), and let \(d_c\) denote componentwise multiplication by \(c-m_c\). Write \(G=z+m_cY^*Y\). The Schur complement for the diffusivity form on \(e\) is
\[
 m_c-\epsilon^2
 \langle G^{-1/2}Y^*d_c e,\,
 (I+\epsilon G^{-1/2}Y^*d_c YG^{-1/2})^{-1}G^{-1/2}Y^*d_c e\rangle .
\]
This follows by solving the centred block, since \(Y^* e=0\) and \(\mathbb E d_c=0\). At \(z>0\) the form is continuous at external momentum zero since the shifts are norm continuous in their scalar phases and the inverse is bounded for positive rates. As \(\|YG^{-1/2}\|\le m_c^{-1/2}\), \(\|d_c\|_\infty\le1\), replacing the inverse factor by \(I\) costs at most \(|\epsilon|^3/[m_c^2(1-|\epsilon|/m_c)]\) in the form for \(|\epsilon|<m_c\), uniformly for \(z>0\). Here \(m_c\ge1/(1+2\mathsf q)\) by Jensen. The rate parameter \(\epsilon\) defines an actual second derivative at zero without assuming small samplewise fluctuations at \(\epsilon=1\).

⟨1⟩2. **Compute its coefficient.** The horizontal centred bond field has covariance \(A_c\) at zero, \(B_c\) at both nearest horizontal displacements and zero at all others, by independence on disjoint bonds. Conditional independence given the shared site shows \(B_c=\operatorname{Var}(\mathbb E[c_0\mid v_{e_1}])\ge0\). Its shift spectral density is thus \(A_c+2B_c\cos k_1\) (the Fourier coefficients determine the finite measure). The squared Fourier multiplier of \(Y^*\) on that component is \(\lambda_1\); \(G^{-1}\) has multiplier \((z+m_c\lambda)^{-1}\). This gives (9), including its sign in the form. Evaluating at zero frequency gives
\[
 I_c(0)=m_c^{-1}\,[A_c/2+2B_c(1/2-2/\pi)] .                  \tag{10}
\]
Indeed \(\int\lambda_1/\lambda=1/2\) by symmetry. For the other average, integration in \(k_2\) gives \(\sqrt{\lambda_1/(\lambda_1+4)}\) (substitute \(\tan(k_2/2)\)). Substitution \(u=\cos(k_1/2)\) gives \((2/\pi)\int_0^1(2u^2-1)/\sqrt{2-u^2}\,du=1/2-2/\pi\), by \(u=\sqrt2\sin v\). The numerator in (9) vanishes quadratically at the origin.

⟨1⟩3. **Bound the long-time remainder directly.** With normalized torus integration put
\[
 F_c(s)=\int (C_c-B_c\lambda_1)\lambda_1 e^{-m_c s\lambda}\,\frac{d^2k}{(2\pi)^2},
 \qquad I_c(z)=\int_0^\infty e^{-zs}F_c(s)\,ds .                    \tag{11}
\]
Positivity of the covariance spectral density justifies Tonelli; the bounded integrand also justifies the calculation for \(z>0\). Put \(c_*=4/\pi^2\) and
\[
 K_c=\frac{2(C_c/12+B_c)c_*^{-3}+(C_c/2)c_*^{-4}+2C_c/\pi^2}{4\pi}.
 \qquad
 \left|F_c(s)-\frac{C_c}{8\pi(m_c s)^2}\right|
 \le\frac{K_c}{(m_c s)^3}\quad(s>0).                               \tag{12}
\]
For \(r=|k|\), \(c_*r^2\le\lambda\le r^2\), \(0\le r^2-\lambda\le r^4/12\), by the sine chord bound and the cosine Taylor bound. For \(u=m_c s\), replace the numerator by \(C_c k_1^2\) at cost at most \((C_c/12+B_c)r^4e^{-c_*ur^2}\). Replacing its exponential by \(e^{-ur^2}\) costs at most \(C_c u r^6e^{-c_*ur^2}/12\). Outside the square, the added plane integral is bounded by the integral of \(C_c r^4e^{-ur^2}/\pi^2\). The normalized plane integral of \(r^{2j}e^{-vr^2}\) is \(j!/(4\pi v^{j+1})\); that of \(k_1^2e^{-ur^2}\) is \(1/(8\pi u^2)\). These three errors give (12).

⟨1⟩4. **Locate the logarithm with a frequency-domain error.** Put \(p_*=z/m_c\in(0,1]\), \(a_c=C_c/(8\pi)\). Then
\[
 \left|m_c[I_c(0)-I_c(z)]-a_c p_*\log(1/p_*)\right|
 \le (2C_c+K_c+3a_c/2)p_* .                                        \tag{13}
\]
Integrate \(1-e^{-p_*u}\) against \(F_c(u/m_c)\). On \(0<u<1\) use \(F_c\le4C_c\) and \(1-e^{-p_*u}\le p_*u\). On \(u\ge1\) the remainder in (12) costs at most \(K_c p_*\). Integrating the leading \(a_c/u^2\) on \([1,1/p_*]\) and replacing \(1-e^{-p_*u}\) by \(p_*u\) costs at most \(a_c p_*/2\) by the quadratic Taylor bound. The remaining tail costs at most \(a_c p_*\). This proves the claimed Laplace singularity with a specified scale and sign. For \(\mathsf q>0\) even the on-bond variance is positive, so this tail is present at quadratic contrast order.

⟨1⟩5. **Recover the large-\(\kappa\) coefficient and its scope.** The first centred term in \(c\) is \(-\mathsf q(g^2-2)\) for \(g=v_{u+e_1}-v_u\). The derivative follows in \(L^2\) by domination by \(g^2\). Wick contraction gives \(8\) on the same bond and \(2\) on either adjacent parallel bond (twice the square of the gap covariance). Thus the earlier \(\mathsf q^2\) coefficient uses (9)–(13) with \(m_c=1,A_c=8,B_c=2\). In particular \(\mathcal I(0)=6-8/\pi\), the memory amplitude is \(12/(8\pi)=3/(2\pi)\), and the walk diffusivity in units \(w\) has static expansion \(1-2\mathsf q+(6+8/\pi)\mathsf q^2\). The mean rate contributes \(12\mathsf q^2\). The identification of these coefficients for the actual rates and the remainder bounded by \(2\cdot8^j\sqrt{(2j+1)!}\,\mathsf q^{j+1}\) at every order \(j\ge0\) are `o-walk` (d),(f), independent of convergence of the centred-contrast series at \(\epsilon=1\). Equation (12) describes a coefficient of a memory density; it does not give a time-domain remainder for the full microscopic evolution. In fact `x-pl-ko` (e), (6), exhibits frequency and fourth-gradient terms from the microscopic Schur complement already at relative order \(\kappa^{-2}\). This proves the obstruction to identifying the two symbols and leaves a microscopic weak-scattering matching problem (§8).

## 5. The plateau inverse and spectral weight near zero

⟨1⟩1. **Compress before taking the inverse.** For the real Hamiltonian the Abel flight on populations is
\[
 T_{a_0}=\mathcal P\,a_0^2[a_0^2+(\operatorname{ad}H)^2]^{-1}\mathcal P,
 \qquad K_{a_0}=T_{a_0}^{-1}-I=\mathcal M_V(a_0)/a_0 .
\]
Here \(T_{a_0}\) denotes \(\mathcal T_{a_0}\) of `x-pl-ko` (d),(f). The even multiplier follows from the real time-reversal symmetry of each flight. The spectral theorem gives \(T_{a_0}\downarrow\Pi_V\) strongly. For a unit diagonal vector the commutator second moment is at most \((2DJ)^2\) since the field commutator vanishes there; finite-support diagonal truncations converge in the commutator graph norm. Jensen gives \(T_{a_0}\ge a_0^2/[a_0^2+(2DJ)^2]I\), allowing inversion for each \(a_0>0\).

⟨1⟩2. **Identify exactly what converges.** Put \(\mathsf S_V=(\ker\Pi_V)^\perp\) and \(K=(\Pi_V|_{\mathsf S_V})^{-1}-I_{\mathsf S_V}\) with domain \(\operatorname{Ran}\Pi_V\). For all \(\lambda>0\),
\[
 (\lambda+K_{a_0})^{-1}\ \xrightarrow{\rm strong}\
 \Pi_V[I+(\lambda-1)\Pi_V]^{-1}
 =(\lambda+K)^{-1}\operatorname{proj}_{\mathsf S_V}.                \tag{14}
\]
The continuous function \(s/[1+(\lambda-1)s]\) on \([0,1]\) gives both sides by functional calculus and uniform polynomial approximation. The limit at \(\lambda=1\) is the plateau. It has kernel \(\ker\Pi_V\), whereas an ordinary whole-space resolvent is injective. For a bounded whole-space inverse the necessary and sufficient condition is \(\Pi_V\ge cI\) for some \(c>0\). Then the inverse difference identity and \(T_{a_0}\ge cI\) give strong convergence of the operators \(K_{a_0}\) themselves. In general their forms increase, with limit finite precisely on \(\operatorname{Ran}\Pi_V^{1/2}\): completing a square gives the limiting inverse form as \(\sup_g(2\Re\langle f,g\rangle-\|\Pi_V^{1/2}g\|^2)\). This is finite iff \(g\mapsto\langle f,g\rangle\) is bounded in the seminorm \(\|\Pi_V^{1/2}g\|\), i.e. iff \(f=\Pi_V^{1/2}u\) for \(u\in\mathsf S_V\); the limiting \(K\)-form then equals \(\|u\|^2-\|f\|^2\). This is the proof of `o-inverse` (a)–(d), for any bounded degree.

⟨1⟩3. **Finite Gaussian graphs.** With \(n\) vertices form the matrix of diagonal powers \((H^j)_{xx}\), \(0\le j<n\). The highest total degree of its determinant has the site Vandermonde as coefficient polynomial of that degree, since column \(j\) has leading part \(V_x^j\). It is invertible almost surely. By the simple spectrum proved in §3.1 the matrix factors as the site intensities times the energy Vandermonde. Hence the intensity matrix is invertible and so is its Gram matrix \(\Pi_V\). Strong convergence in finite dimension is norm convergence. The sample lower bound need not be uniform in the disorder. For instance on the clean even \(4\times4\) torus, the population Fourier mode at \((\pi/2,0)\) mixes free momenta whose energy differences are all \(\pm2J\). Its Abel multiplier is \(a_0^2/(a_0^2+4J^2)\), tending to zero. This explicit exceptional sample also refutes an unconditional full-space resolvent identity for deterministic samples.

⟨1⟩4. **Quantify the almost-sure lattice obstruction.** For \(0<s\le1\), set \(\eta=s/2,\ r_*=J(\eta/16)^2,\ a_*=r_*\sqrt{\eta/8}\), \(T_*=\log(8/\eta)/a_*\), \(m_0=\lceil\max(8eJT_*,\log_2(64/\eta),1)\rceil,\ \alpha=\eta/(16T_*)\). On the cylinder \(|V_x|\le\alpha\) throughout the radius-\(m_0\) square, \(\langle\delta_o,\Pi_V\delta_o\rangle<\eta\) by `o-inverse`, proof step 3: its finite-time path cutoff compares the sample Abel return with the clean one and bounds the exterior uniformly. The spectral measure at \(\delta_o\) therefore gives mass at most \(1/2\) to \((s,1]\), by Markov's inequality. In particular
\[
 \mathbb E\langle\delta_o,\mathbf1_{[0,s]}(\Pi_V)\delta_o\rangle
 \ge \tfrac12\operatorname{erf}(\alpha/(\sqrt2\sigma))^{(2m_0+1)^2}>0 .
 \tag{15}
\]
For each \(\eta=1/(2j)\) infinitely many disjoint translates realize the cylinder almost surely by independence and positive probability. Intersect the countably many probability-one events and choose distinct sites \(x_j\) on those translates. The orthonormal \(\delta_{x_j}\) converge weakly to zero and \(\|\Pi_V\delta_{x_j}\|^2\le\langle\delta_{x_j},\Pi_V\delta_{x_j}\rangle<1/(2j)\) since \(0\le\Pi_V\le I\). This singular sequence proves essential spectrum at zero. In particular a bounded strong limit of \(K_{a_0}\) is impossible by uniform boundedness and (14). The distinction between a spectral endpoint and an eigenvalue matters: \(\ker\Pi_V\) consists exactly of the site diagonals \(X\in\mathfrak S_2\) for which \(P_E X P_E=0\) for every eigenvalue, since \(\langle X,\Pi_V X\rangle=\|\mathcal D_V X\|_2^2\). Pure point type alone does not force injectivity, by the separated lattice potential and the two reflection-related sites of `o-counterexamples` (a). Almost-sure injectivity under localized Gaussian disorder remains the specific question of `o-open` (a).

## 6. What remains after compensating bridge modes

⟨1⟩1. **Compute the entire Gaussian factor.** In the unitary representation of whole-mode compensation, the dimensionless integrated field on a site is the static phase plus independent residual phases \(\sqrt{2b}\sum_{n>N}\xi_{x,n}\sin(n\pi s)/(n\pi)\), with independent standard normals. First take a finite residual sum. On a doubled path let \(q(s)=\delta_{x(s)}-\delta_{y(s)}\). Its field coupling is linear in those normals. Gaussian characteristic functions and integration by parts on the constant intervals give the exact multiplier relative to the static word,
\[
 W_N=\exp[-b S_N/2],\qquad S_N=\sum_{n>N}\|\mathsf c_n\|^2,\qquad
 \mathsf c_n=-\frac{\sqrt2}{n\pi}\sum_{j=1}^m\zeta_j\sin(n\pi s_j),
 \quad \zeta_j=q(s_j+)-q(s_j-).                                     \tag{16}
\]
The static multiplier is \(\exp[-b\|\int_0^1q(s)\,ds\|^2/2]\). These formulas include \(N=0\). The coefficients are square summable by Parseval. The time-ordered words for each matrix unit have total absolute trace norm at order \(m\) at most \((2L)^m/m!\) since at each jump one chooses a branch and at most \(D\) neighbors. Thus the finite residual cutoff goes to infinity in trace norm on every matrix unit and then on every trace-class input by density and the contraction bound. This is the compensation prescription of `x-pl-ko` (g)(iii) and `o-truncation`, distinct from truncating the Taylor series in \(\mu\).

⟨1⟩2. **A separated path has the claimed leading factor.** Put \(H_N(u)=\sum_{n>N}\cos(n\pi u)/n^2\). For \(N\ge1\),
\[
 |H_N(u)|\le \min\{1/N,\ 1/[(N+1)^2|\sin(\pi u/2)|]\},\quad
 0\le 1/N-H_N(0)\le 1/[N(N+1)] .                                    \tag{17}
\]
Use the integral test for the nonoscillating sum and partial summation with the finite geometric-series bound \(1/|\sin(\pi u/2)|\) otherwise. A zero denominator uses the first bound. The exact quadratic form is
\[
 \pi^2 S_N=\sum_{j,l}\langle\zeta_j,\zeta_l\rangle
 [H_N(s_j-s_l)-H_N(s_j+s_l)].                                       \tag{18}
\]
For \(m\) separate hops, \(\|\zeta_j\|^2=2\). At distinct interior times put \(\delta_*\) equal to the minimum of \(|\sin(\pi u/2)|\) over all sums and all off-diagonal differences in (18). Then \(\delta_*>0\) for \(m\ge1\). Equations (17)–(18) give
\[
 |\pi^2 S_N-2m/N|\le 2m/[N(N+1)]+(4m^2-2m)/[(N+1)^2\delta_*].
\]
The change in multiplier from \(e^{-bm/(\pi^2N)}\) costs at most \(b/(2\pi^2)\) times this right side. The error for \(m=0\) is zero.

⟨1⟩3. **Two close jumps disprove uniformity.** With identical ket and bra outside a ket excursion and immediate reverse, separated by \(N^{-2}\), Parseval gives \(S_N\le2/N^2\). The separate-hop rule gives \(4/(\pi^2N)\). At \(N\ge10\) the former is at most half the latter. With \(b=N\) the actual factor tends to one while the proposed factor is \(e^{-2/\pi^2}\). The counterexample works on any graph containing an edge, at every graph size.

⟨1⟩4. **Integrate the discrepancy, including collisions.** Let \(K_N=(1+\log N)/N^2\). For a uniform \(U\) in \([0,1]\), (17) gives \(\mathbb E|H_N(2U)|\le K_N\): use \(|\sin(\pi U)|\ge 2\min(U,1-U)\) and integrate the minimum with \(1/N\). For independent uniform \(U,U'\), each sum or difference has density at most one on an interval of length two. Since \(|\sin(\pi u/2)|\ge\operatorname{dist}(u,2\mathbb Z)\), the integral of the bound there is at most \(2K_N\). Conditional on total order \(m\) use the ordered time simplex normalized to probability. After bounding each inner product by 2, the sum of absolute kernel errors is permutation symmetric; the order statistics can therefore be replaced by unordered independent times. The expected bound on \(|\pi^2 S_N-2m/N|\) is at most \(2m(N^{-2}+K_N)+8m(m-1)K_N\le8m^2 K_N\). No independence of the actual consecutive jump vectors has been asserted. Both exponents being nonpositive, the absolute weight error is bounded by the absolute difference of their exponents. Write \(\Phi_t^{(J')}\) for the exact static channel with hopping \(J'\), unchanged \(\sigma,t\). Summing errors, including the static multiplier of modulus at most one, gives
\[
 \left\|(\mathcal F_N-\Phi_t^{(J e^{-b/(\pi^2N)})})\mathsf m_{xy}\right\|_1
 \le \frac{4b}{\pi^2}\frac{1+\log N}{N^2}\,(2L+4L^2)e^{2L}.           \tag{19}
\]
Indeed the difference in a word is measured against \(m\) powers of the reduced hopping, and \(\sum_m m^2(2L)^m/m!=(2L+4L^2)e^{2L}\). This controls in particular an entire output from a site launch, without an output-volume factor. For general inputs with absolutely summable matrix entries multiply the bound by their entrywise sum of moduli. It is not asserted here in induced trace norm.

⟨1⟩5. **How many modes for the original channel?** On the lattice and its patches, `o-truncation` (a)–(c) bounds \(\|\mathcal F_N-\Phi_t\|_{1\to1}\) by \(\min(2,4b(L+2L^2)/(\pi^2 N))\) for \(N\ge1\), and gives a site-input lower bound \(ab/(10\pi^2N)\) on graphs there with an incident launch edge when \(0<a\le10^{-5},0<b\le1\). Thus \(\max(1,\lceil4b(L+2L^2)/(\pi^2\varepsilon)\rceil)\) suffices for error \(\varepsilon>0\). There is also the following estimate, using the static Gaussian average as well as the residual average: on every graph above, for \(b>0,\ N\ge0\),
\[
 \|\mathcal F_N-\Phi_t\|_{1\to1}
 \le\min\{2,\ 4(2L e^L)^{1/2}(\pi/b)^{1/4}\}.                       \tag{20}
\]
In particular at *fixed* \(L\) even \(N=0\) suffices when \(b\ge\pi[4\sqrt{2Le^L}/\varepsilon]^4\). This is a joint-parameter counterexample to a universal necessary cutoff; at fixed \(J,\sigma\) increasing \(t\) also increases \(L\).

⟨2⟩1. For finite residual cutoff let \(U_r\) be the unitary with hopping, \(U_d=e^{-itV}\) the endpoint unitary without hopping (residual sine phases vanish there). To bound \(\mathbb E[U_d^*U_r-I]\), expand in hopping after removing the diagonal evolution. In a one-branch path ending at \(x\) the static imbalance is \(v_*=\int_0^1(\delta_{x(s)}-\delta_x)\,ds\), whose phase average is \(e^{-b\|v_*\|^2/2}\). Independent residual factors have modulus at most one after their average. Holding all other times fixed, \(v_*\) is affine in the first jump time with slope of norm \(\sqrt2\); extending that time integral to the line bounds it by \(\sqrt{\pi/b}\), by orthogonal projection onto the slope. The remaining ordered times have volume \(1/(m-1)!\). For every start there are at most \(D^m\) paths and the same count holds backwards for each end. Thus both the maximum absolute row sum and column sum of the mean difference are bounded by \(L e^L\sqrt{\pi/b}\). The Schur norm bound gives the same operator-norm estimate. All interchanges are dominated by the single-branch hopping exponential.

⟨2⟩2. For \(Y=U_r-U_d\), unitarity gives \(\|\mathbb E[Y^*Y]\|\le2L e^L\sqrt{\pi/b}\). On \(|f\rangle\langle g|\) expand the channel difference with the no-hopping channel into \(Y|f\rangle\langle g|U_r^*+U_d|f\rangle\langle g|Y^*\). Expectation and Cauchy–Schwarz bound its trace norm by \(2\|\mathbb E[Y^*Y]\|^{1/2}\|f\|\|g\|\). Sum a singular-value decomposition. The bound also holds when residual phases are absent, since the argument still applies, and the same no-hopping channel is used. Comparing the two with the triangle inequality and passing to the residual limit by step 1 yields (20).

## 7. Checks

The deterministic check script is `theory/large_t/scratch40/check.py`. From the project root run

~~~sh
nice -n 10 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 theory/large_t/scratch40/check.py
~~~

It reproduces the parallel-bond Wick coefficients, the lattice integral and tail amplitude, the even-torus Abel multiplier, the simplex moment in (19), and the ordered time-volume factor in (20). It also checks the Jacobian on a triangle, where the general-graph argument permits a common neighbor. These are exact checks of identities. The small finite graphs check algebra only. The time tail (12) is calculated on the infinite square lattice itself.

## 8. What failed, what remains, and what to do next

* **(a)** The claimed population matrix has no coherence columns, while the actual limit transmits some finite-graph coherences (§3.2 step 6). The new mixed-site comparison (2) supplies the full weak lattice limit. On general bounded-degree graphs with continuous spectrum and without the symmetry or mean hypothesis (6), the positive-\(\nu\) ordinary limit is **PROVED MODULO** (6). One precise target is that \(C_T\) be strongly Cauchy on each deterministic matrix unit in joint norm; its contraction bound and commutation with bounded random scalars make this equivalent to (6). An infinite pinching has infinite ordinary Hilbert–Schmidt norm as an operator on kernels, since each site column contributes one. Moreover a unitary group on a Hilbert space alone does not ensure a strong mean for conjugation of an arbitrary projection: on \(L^2(\mathbb R)\) translate a multiplication projection given by the indicator of the union of alternating intervals \([2^{2^j},2^{2^{j+1}})\) for even \(j\ge0\). For a test function supported in \([0,1]\) the forward shift averages at these right endpoints tend alternately to one and zero as multipliers there (the last interval dominates, and translating its endpoints by at most one costs at most \(2/T\) in the average). This proves the obstruction to an abstract mean-ergodic inference. Equation (7a) proves convergence outside a set of times of vanishing relative measure for each prescribed tolerance, without (6). It is not a counterexample for site pinching. **CONJECTURE**, 55% subjective odds, that the positive-\(\nu\) population formula holds on every deterministic bounded-degree simple graph with this Gaussian field. A rate uniform in exhaustion volume is a separate issue even when ordinary limits exist.
* **(b)** The gradient vertices remove the static infrared divergence; the Fourier and time coefficients (9)–(13) locate the surviving singularity. For the microscopic model a precise separate target is existence of a diffusion tensor in the hydrodynamic scaling of the annealed population resolvent and an expansion of its zero-frequency value at fixed static variance as \(\kappa\to\infty\), with a bound uniform in the Laplace frequency before taking it to zero. The explicit omitted terms in `x-pl-ko` (e) obstruct identifying the whole symbol with that of the walk. **CONJECTURE**, 40% subjective odds for an all-order microscopic inverse-rate expansion. A weak-localisation logarithm at small \(\kappa\), including a matching cutoff or a window at \(\sigma=2.309J\), is not established by this large-rate expansion.
* **(c)** The unqualified inverse is refuted in bounded-operator topology almost surely, and even as an ordinary resolvent for some deterministic samples. Formula (14) covers arbitrary samples. **CONJECTURE**, 55% subjective odds for almost-sure injectivity on the localized Gaussian lattice. An approach must separate square-summable diagonals by their eigenstate blocks while allowing arbitrarily small spectral values as in (15).
* **(d)** The close-hop counterexample and (19) distinguish uniform schedule accuracy from integrated accuracy. For a joint limit with growing \(L,b,N\), (19) is useful when its explicit right side is small; (20) and the existing cutoff compare to the unmodified channel in different parameter ranges. **CONJECTURE**, 60% subjective odds that a bound for the reduced-hopping comparison on site launches can replace \(e^{2L}\) in (19) by a polynomial in \(L\) through a unitary Duhamel expansion retaining the phase covariance. No sharp mode count at fixed \(h=J/\sigma\) and \(t\to\infty\) follows from the one-hop characteristic function.
