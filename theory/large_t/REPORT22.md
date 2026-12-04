# A fractional-moment comparison on exceptional boxes and the plateau spatial-rate bracket

## 1. Summary

1. **PROVED (target B).** On the Gaussian square lattice take \(0<h\le e^{-10^7}\), \(x=\log\ell,\ m=\lfloor\ell/1024\rfloor,\ b_*=4Mh\ell\). At the single Abel width \(\eta=\tfrac12 e^{-10\ell^{3/2}}\), for every
   \[
        \varepsilon>E_{22}(h)=\frac{20x}{m+2}+\frac{12x}{\ell}
                         <\frac{20492\log\ell}{\ell}
   \]
   one has \(Q_d(\infty)\le e^{\varepsilon d}Q_d^{\rm A}(\eta)\) at every \(d\ge d_0\) in (7). In particular
   \[
   -\log b_*-\frac{20x}{m+2}\le r_-\le r_+\le r^A_0
                       \le -\log b_*+\frac{12x}{\ell}.                         \tag{1}
   \]
   The box length for central energies is proportional to \(\ell\). One can pay for an exceptional box at moment \(1-1/\ell\), even though the contraction uses \(1-1/\ell^2\). The cost of this change is exponential in the box length with a constant exponent, paid only on the exception. At higher energies two adjacent interior log-ratios give a strict Gaussian density saving.
2. **REFUTED (uniform conditional seam planting).** For every \(h>0\), two \(n\times n\) square slabs can have detached endpoint plateaux at least \((n+1)^{-12}\) each, while for *every* choice of the intervening column the through-plateau is at most \((2n^2+n)^2(4/15)^{2n-2}\). These slab configurations include positive Gaussian probability open sets. Thus a polynomial-cost lower bound conditional on arbitrary slab environments cannot follow from resampling one seam potential. The annealed inequality concerns a different quantifier.
3. **REFUTED (bare sublinear joining error as a convergence criterion).** Even a decreasing positive tail with a linear exponential floor can obey the proposed joining inequality with \(-\log c(i,j)=o(i+j)\) uniformly and have unequal inverse-rate envelopes. **PROVED MODULO** the annealed bound \(Q_{i+j}(\infty)\ge(2+i+j)^{-C(h)}Q_i(\infty)Q_j(\infty)\) for all \(i,j\), existence follows at each certified \(h\). This estimate and the marked estimate (17) of REPORT19 remain open.
4. **PROVED (target C, variational characterization).** Equations (9)–(10) express the upper plateau rate, zero-width Abel rate and their difference by finite Gaussian entropy minimizations and ordered limits throughout \(0<h\le20/237\). **PROVED MODULO** the paired-residue estimate (11), the difference is at least \(\min(2a,k)>0\). This is a candidate mechanism for strict inequality with an explicit exceptional-probability requirement. No strict gap or plateau-rate existence at fixed lattice disorder is established here.

All PROVED labels in this report denote proofs submitted for independent review.

## 2. Notation

We use the dictionary, dimensionless Hamiltonian \(\widetilde H\), dimensionless energy \(E\), \(G=(\widetilde H-E)^{-1}\), \(d=R+1\), and Gaussian density \(\rho(v)=M e^{-v^2/2}\).

| Local symbol | Meaning or departure |
|---|---|
| \(P_d,A_d\) | In this report only, the half-plane plateau and Abel mass, respectively. \(A_d\) carries its width argument. The dictionary square escape is written out when needed. |
| \(s,t\) in §§3–4 | Two moment exponents, \(s=1-\ell^{-2},\ t=1-\ell^{-1}\). Neither denotes time here. |
| \(m,k_1\) | Central and outer energy box radii, \(m=\lfloor\ell/1024\rfloor,\ k_1=\lfloor\ell/(100x)\rfloor\). |
| \(F^+\) | A measurable enlargement of a box event under common translations of its potentials, specified in §3. |
| \(p_\omega,a_\omega\) | Realized box masses (unaveraged), for the same half-plane projection. |

## 3. Switching the exponent on a finite-box exception

**PROVED.** Let \(\ell\ge10^7,\ 1\le j\le\ell/1024,\ N\le\ell^2\), and use a finite induced graph of \(N\) independent standard Gaussian sites. Fix any two entries (source and landing), real energy, and an event \(F\) of the diagonals. Write \(G_{ab}\) for the corresponding real resolvent entry. Put \(K=e^{-4\ell(j+1)},\ u=K^4\). Suppose \(F^+\) contains every translate by \(z\mathbf 1,\ |z|\le3u\), of every configuration in \(F\), including \(F\) itself. Then
\[
 \mathbb E[|G_{ab}|^s;F]\le100\ell^2 e^{16(j+1)}
             \mathbb E[|G_{ab}|^t;F^+]+\ell^{14} e^{-2\ell(j+1)}.                  \tag{2}
\]
Here and below graph restrictions have open boundary.

⟨1⟩1. Separate the sample mean \(q\) from the centered diagonals. It is an independent \(N(0,1/N)\) scalar. Conditional on the centered diagonals the entry, up to sign, is \(f(q)=\sum_\alpha b_\alpha/(q-q_\alpha)\). The residues satisfy \(\sum |b_\alpha|\le1\) by Cauchy–Schwarz for the endpoint spectral projections. The \(q_\alpha\) are the translates of the reflected full spectrum, including levels with zero residue if necessary. Its gaps are independent of \(q\). Integrating \(|f|^s\) conditionally costs at most \(N(1+2M\sqrt N\,\ell^2)\), by subadditivity, splitting each pole integral at distance one. On \(|q|>\ell\) the same bound times \(\sqrt2 e^{-N\ell^2/4}\) holds by widening the variance of \(q\) by two.

⟨1⟩2. The probability of a gap smaller than \(K\) is at most \(10(\ell+1)N^2 K+2N e^{-\ell^2/2}\). Indeed \(\max |v_i|\le\ell\) puts the spectrum in \([-2\ell,2\ell]\). On a mesh of step \(K\) at most \(4\ell/K+3\) intervals of length \(2K\) cover all candidate pairs. The factorial-moment bound \((2MNK)^2\) is the independent-diagonal interlacing and spectral averaging estimate in the remark of `s-cesaro`, valid for every finite induced graph. The displayed probability bound follows using \(4M^2<1\). On this gap event use the *conditional* upper bound of step 1 times its probability. This uses gap invariance, and does not divide the matrix element by the gap.

⟨1⟩3. On the remaining configurations outside all pole intervals \(|q-q_\alpha|<u\) we have \(|f|\le u^{-1}\). Consequently \(|f|^s\le e^{16(j+1)}|f|^t\) there. Inside a pole interval all the other terms together have modulus at most \(2/K\). The contribution of intervals with \(|b_\alpha|<K\) is bounded by
\[
       M\sqrt N\,N[2\ell^2 K^s+2u(2/K)^s],
\]
integrating the singularity by subadditivity. This includes zero residues.

⟨1⟩4. For \(|b_\alpha|\ge K\), inside the interval use \(|f(q)|\le2|b_\alpha|/|q-q_\alpha|\). Throughout \(J_\alpha=[q_\alpha+u,q_\alpha+2u]\) use \(|f(q)|\ge |b_\alpha|/(4u)\), since \(2/K\le K/(4u)\). If the near interval meets \(F\) with \(|q|\le\ell\), all of \(J_\alpha\) belongs to \(F^+\) on this scalar fiber. The sup density on the retained near interval is at most twice the inf density on \(J_\alpha\), since \(3Nu(\ell+3u)<\log 2\). Integrating the two power bounds, the former integral is at most \(32\ell^2 |b_\alpha|^{s-t}u^{t-s}\) times the latter. The \(J_\alpha\) are disjoint and \(u^{t-s}\le e^{16(j+1)}\). This argument compares *integrals* across the same isolated pole of the box.

⟨1⟩5. Add steps 1–4. In the additive errors use \(s\ge3/4,\ N\le\ell^2,\ 4\ell(j+1)\le\ell^2/4\). The gap event costs at most \(N(1+2M\sqrt N\ell^2)[10(\ell+1)N^2K+2Ne^{-\ell^2/2}]\). Together with the mean tail and the small-residue contribution it is below \(\ell^{14}e^{-2\ell(j+1)}\), since \(K^{3/4}=e^{-3\ell(j+1)}\). This proves (2). The isolation scale here decreases exponentially in \(\ell j\); it is used only in an unmarked, fixed-energy *local moment*. It places no fixed-width isolation condition on lattice plateau marks.

## 4. The plateau upper bound

**PROVED.** Put \(C=4\ell^2,\ \theta=-\log b_*-20x/(m+2),\ H_*=4C(2m+3)^2e^{\theta(m+1)}\). For all \(d\ge1\),
\[
 P_d\le C_+(1+\sqrt d)e^{-\theta d},\qquad
 C_+=2+8Mh^s H_* e^\theta(4h+\sqrt{2\theta}).                                      \tag{3}
\]

⟨1⟩1. **The central box and its events.** For \(|E|\le2\) intersect the radius-\(m\) square about the source with any finite deterministic induced graph. Fix a geometric boundary landing. If there exists a length-\(m\) path it is a unique straight segment. Denote by “sea” the off-segment sites in the box. On the good event require
\[
  \sum_{\rm segment}v_i^2\le1024(m+1),\qquad
  \prod_{i\in\gamma}|v_i-E|^{-1}\le e^{\ell/8}2048^{|\gamma|_{\rm sites}}
   \quad\text{for every nonempty simple sea sequence }\gamma.                        \tag{4}
\]
Use its complement as \(F\). Use as \(F^+\) the union of failure of the product bound with 1024 replacing 2048 and segment square sum exceeding \(512(m+1)\) (boundaries may be included). Indeed the stronger product bound implies each detuning is at least \(e^{-\ell/8}/1024>6u\), so a shift back by \(3u\) at most doubles each inverse. The square-sum assertion follows from the Euclidean triangle inequality on the segment. When there is no straight path use \(F=F^+\) equal to the full space.

⟨1⟩2. **The exceptional moment.** At exponent \(t\), `b-inputs` (a) gives \(C_t=2\ell\) per path site, also with variance two. The sum of terms of length at least \(m+1\), with any indicator removed, costs at most \(2 C_t(4 C_t h^t)^{m+1}\) by geometric summation. The single possible length-\(m\) term on \(F^+\) costs at most
\[
 C_t(C_t h^t)^m[Ne^{-\ell/16}+ e^{-120(m+1)}].
\]
For the first summand, condition off the segment and then integrate it. At a fixed energy the half moment of one detuning is at most 2 by the centered half moment in `b-inputs` (c) and Gaussian unimodality. Markov's inequality and at most \(N4^{n-1}\) sequences of \(n\) sea sites give \(Ne^{-\ell/16}\sum_{n\ge1}4^{n-1}(2/32)^n\le Ne^{-\ell/16}\). For the second summand widen the segment Gaussian variances to two; the likelihood ratio is at most \(2^{(m+1)/2}e^{-128(m+1)}\). Successive integration of the depleted pivots is valid under this product law. In the absence of a straight segment only the long terms occur.

In (2) take \(j=m\). Since \(h^t=eh,\ 4C_t h^t/b_*<14,\ 4C_t h^t<e^{-\ell+2x}\), the exceptional \(s\)-moment divided by \(b_*^m\) is at most
\[
 \ell^{10}e^{20(m+1)}(e^{-\ell+2x}+e^{-\ell/16}+e^{-120(m+1)})
                    +\ell^{14}e^{-\ell(m+1)}<1.                                    \tag{5}
\]
Here \(m+1>\ell/1024,\ m+1\le\ell/1024+1\), and \(20x+100<\ell/1000\) on this range. Using the near-one exponent directly at the \(m\) independent exceptional pivots would cost a further factor of order \(\ell^m\).

⟨1⟩3. **Congruence on (4).** In every depleted sea, the inverse diagonal at site \(i\) has modulus at most \(2/|v_i-E|\), by the Neumann series and \(8192h e^{\ell/8}<1/2\). As in REPORT19 §3 step 2 (`y-upper`), a simple bypass of \(k\) bonds has \(k-1\) sea sites and \(k\ge |i-j|+2\) for segment endpoints \(i,j\). The absolute sum over at most \(4^k\) paths and over \(k\) thus bounds the Schur error by \(e_0h^{|i-j|}\) with \(e_0=2 e^{\ell/8}h^2\,16384^{m+2}\). This includes diagonal returns.

In the shear of `b-upper` step 5 the amplification can be taken row by row to be \(40(2+|v_{i+1}-E|)\) in row \(i\). To see this, if the current normalized errors are at most \(e_i<1/2\), the multiplier subtracting column \(i+1\) from column \(j>i+1\) has modulus at most \(2 e_i h^{j-i-1}\). In the trailing block \(|K_{k,i+1}|\le(2+|v_{i+1}-E|)h^{|k-i-1|}\): the bare nearest-neighbor and all distant entries obey this bound independently of *their* diagonals. In the two linear corrections to \(K_{kj}\) only this column and its transpose occur, and the quadratic one uses \(K_{i+1,i+1}\). Since \(k+j-2i-2\ge|k-j|\) for \(k,j\ge i+1\), their normalized sum is at most \((4e_i+4e_i^2)(2+|v_{i+1}-E|)\). The printed amplification bounds this plus the old error. Previously cleared rows stay tridiagonal by the shear identities in that node.

By (4), Cauchy–Schwarz and AM–GM the product of all amplification bounds is at most \([40(4+32)]^{m+1}\) (include the unused site factors, each at least one). Thus the error throughout is at most \(h^{3/2}\), since \(\log2+(m+2)\log16384+(m+1)\log1440<3\ell/8\). This also verifies \(e_i<1/2\) inductively. On the segment \(\max |v_i|\le32\sqrt{m+1}<\ell/2\). The triangular rescaling of `b-upper` step 5 then has \(|\log\Delta_i|\le2m h^{3/2}\), diagonal displacement \(\le20(m+1)(\ell+1)h^{3/2}\), and image in \(|w_i|\le\ell\). Its inverse Jacobian, endpoint factor and Gaussian comparisons together cost at most 2: their total log is bounded by \(100\ell^4 h^{3/2}<\log2\), as in REPORT19 §3 step 4. These identities apply at each fixed sea on the retained set by triangular injectivity.

⟨1⟩4. **The central box bound.** With \(D=\ell+\log(4\ell)\), \(g=2D e^{D/\ell^2}\), `b-upper` steps 6–7 bound the straight-chain moment after the change by \(C(2Mh)^m(1+\ell^2)g^m(1+16/g^2)^m\), before its factor 2. Here the last pole is integrated, the remaining log ratios with \(|y_i|\le D\) have weight \(e^{y_i/\ell^2}\), disjoint reciprocal excursions have integral at most 16 per pair, and an unpaired terminal negative tail is allowed. Since \(\log(g/(2\ell))\le5x/\ell\) and \(16/g^2\le4/\ell^2\), the extensive correction is at most \(e^{(5x+1)m/\ell}\). Adding (5) gives \(\mathbb E |G_{ab}|^s\le\ell^6 b_*^m\). Indeed \(1+2C(1+\ell^2)e^{(5x+1)/1024}<\ell^6\). This holds for every boundary landing, including missing segments.

⟨1⟩5. **The outer-energy boxes.** For \(|E|>2\) use the shorter radius \(k=k_1\). We show \(\mathbb E|G_{ab}|^s\le \ell^{-25}b_*^k\). The following details recheck the length and disorder requirements of REPORT19 §3 steps 1–4. The three exceptional bounds, divided by \(b_*^k\), are at most
\[
   2C(4Ch^s)(20\ell)^k,\quad
   2^{N/2}e^{-\ell^2/16}2C(20\ell)^k,\quad
   Ne^{-\ell/16} C(20\ell)^k .
\]
They arise respectively from paths with an extra hop, widening all variances on \(\max |v_i|>\ell/2\), and failure of the 1024 sea-product bound on the straight path conditional on its sea. The first estimate suffices alone for a missing segment. Here \(4Ch^s/b_*<20\ell,\ k\log(20\ell)<\ell/80,\ N\le(2k+1)^2\le\ell^2/100,\ \log(2CN)\le6x,\ 4Ch^s\le e^{-\ell+3x}\). Each relative error is at most \(e^{-\ell/30}\). If \(|E|>\ell\) on the good cube the Neumann bound \((4/\ell)(8h/\ell)^k\) has \(s\)-power at most \(2^{-k} b_*^k\). Otherwise the initial error coefficient from step 3 with 8192 in place of 16384, amplified by \([40(\ell+1)]^k\) as in `b-upper`, is at most \(h^{3/2}\): \(\log8192<x,\ \log[40(\ell+1)]<2x,\ (k+2)x\le .011\ell\). The same triangular changes cost at most 2 and yield a chain in \(|w_i|\le\ell\).

⟨1⟩6. **A strict density saving when \(2<|E|\le\ell\).** Keep the densities for the sites reconstructed from the disjoint coordinate pairs \((y_1,y_2),(y_3,y_4),\ldots\) among the first \(k-1\) log ratios. When both belong to \([-\ell+2,\ell-2]\), their reconstructed \(w\) satisfies \(|w-E|\le 2h e^{\ell-2}<1\) for every sign choice. Thus the relevant density is at most \(Me^{-1/2}\). Both coordinates, when free, are integrated on \([-D,D]\) with weight \(e^{y/\ell^2}\). The central-square integral relative to \(g^2\) is at least \([(\ell-2)e^{-2D/\ell^2}/D]^2\ge .95\). Hence for a free pair the upper cost \(g^2\) improves to \(3g^2/4\). Indeed its total raw integral is at most \(g^2\), and the saving is at least \((1-e^{-1/2}).95 g^2\) on the enlarged free square where the reconstructed density alone is retained.

For precision about enlarging domains, partition by the exceptional reciprocal pairs of `b-upper` step 7; each costs at most 16, and the enlarged free coordinates are independent for integration after the other constraints are dropped. A configuration with \(l\) exceptional pairs destroys at most \(2l\) of the disjoint density tests. The last coordinate was excluded in advance. Summing over choices, replacing \(16(4/3)^2\) by 32, bounds the good integral by
\[
  2C(1+\ell^2)(2Mh g)^k
       (3/4)^{\lfloor(k-1)/2\rfloor}(1+32/g^2)^k .
\]
There are at most \(\binom{k}{l}\) choices of starting sites of the \(l\) excursions; this overcount retains the upper bound. The unpaired last-coordinate tail is covered by \(1+\ell^2\). The last display divided by \(b_*^k\) is at most \(e^{6x-k/8}\), using \(\log(g/(2\ell))\le5x/\ell,\ 32/g^2\le8/\ell^2\) and \(\tfrac12\log(4/3)>0.143\). Now \(k\ge350x\), since \(\ell/x^2\) is increasing here and \(10^7>35100(\log10^7)^2\). Adding the three discarded terms of step 5 proves the outer-energy box bound, also in the Neumann case.

⟨1⟩7. **Contraction and energy integration.** Use the two-cut identity and middle-site conditional bound \(2C\) in `b-upper` (b) at the radius \(j=m\) or \(j=k_1\) selected by energy. Disjoint volumes support the remaining factors. For the weighted susceptibility with weight \(e^{\theta|y_1-a_1|}\), the multiplier is bounded by
\[
 [8(j+2)+4]^2\,2C(h^{2s}/b_*^2)
      (b_* e^\theta)^{j+2}\,
      \begin{cases}\ell^6,&j=m,\\ \ell^{-25},&j=k_1.\end{cases}
\]
Here \(\theta>0,\ h^{2s}/b_*^2\le1,\ 8(j+2)+4\le12\ell\). At \(m\) the exponential power is \(\ell^{-20}\); at \(k_1\) it is at most one. Both multipliers are below \(1/2\). The local terms cost at most \(2C(2m+3)^2e^{\theta(m+1)}\) since \(k_1\le m\). Induction in the volume therefore gives \(H_*\). Integrate the root-deleted response by `b-inputs` (b) on \([-K_d,K_d]\), \(K_d=4h+\sqrt{2\theta d}\). The four root neighbors cost \(4h^se^\theta\), the density at most \(M\), and the root spectral tail at most \(2e^{-\theta d}\). This gives (3) in every open square. Part (c) of the same node with comparison cutoff \(4h+\sqrt L\) gives vanishing absolute error at fixed \(d,h\) since \(8\sqrt h<1\), proving (3) on the lattice.
