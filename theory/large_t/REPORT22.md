# A fractional-moment comparison on exceptional boxes and the plateau spatial-rate bracket

## 1. Summary

1. **PROVED (target B).** On the Gaussian square lattice take \(0<h\le e^{-1024}\), \(x=\log\ell,\ m=\lfloor\ell/1024\rfloor,\ b_*=4Mh\ell\). At the single Abel width \(\eta=\tfrac12 e^{-10\ell^{3/2}}\), for every
   \[
        \varepsilon>E_{22}(h)=\frac{20x}{m+2}+\frac{12x}{\ell}
                         <\frac{20492\log\ell}{\ell}
   \]
   one has \(Q_d(\infty)\le e^{\varepsilon d}Q_d^{\rm A}(\eta)\) at every \(d\ge d_0\) in (7). In particular
   \[
   -\log b_*-\frac{20x}{m+2}\le r_-\le r_+\le r^A_0
                       \le -\log b_*+\frac{12x}{\ell}.                         \tag{1}
   \]
   The simpler sufficient tolerance \(\varepsilon>20492\log\ell/\ell\) extends to every \(0<h\le20/237\) at the same width, with the piecewise constants in §5. The box length for central energies is proportional to \(\ell\). One can pay for an exceptional box at moment \(1-1/\ell\), even though the contraction uses \(1-1/\ell^2\). The cost of this change is exponential in the box length with a constant exponent, paid only on the exception. At higher energies two adjacent interior log-ratios give a strict Gaussian density saving.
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

**PROVED.** For \(\ell\ge1024\) put \(C=4\ell^2,\ \theta=-\log b_*-20x/(m+2),\ H_*=4C(2m+3)^2e^{\theta(m+1)}\). For all \(d\ge1\),
\[
 P_d\le C_+(1+\sqrt d)e^{-\theta d},\qquad
 C_+=2+8Mh^s H_* e^\theta(4h+\sqrt{2\theta}).                                      \tag{3}
\]

⟨1⟩1. **The central box and its events.** In steps 1–7 assume \(\ell\ge10^7\). For \(|E|\le2\) intersect the radius-\(m\) square about the source with any finite deterministic induced graph. Fix a geometric boundary landing. If there exists a length-\(m\) path it is a unique straight segment. Denote by “sea” the off-segment sites in the box. On the good event require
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

⟨1⟩8. **Extension of (3) down to \(\ell=1024\).** For \(1024\le\ell<10^7\), the same \(m,\theta,C_+\) work using just the older exponent \(s\) at every energy and radius \(m\). Use the three exceptional bounds of step 5 with \(k=m\). Here \(6x\le .041\ell\) by decrease of \(x/\ell\), \(m\log(20\ell)<.020\ell\) by \(x<17\), \(N\le\ell^2/100\), and \(\log(2CN)\le6x\). Each relative error is at most one, including the bad sea since \(.041+.020<1/16\). The good cube for \(|E|>\ell\) costs at most \(b_*^m\) by the same Neumann estimate. For \(|E|\le\ell\) the amplification test is
\[
 \log2+(m+2)\log8192+m\log[40(\ell+1)]<3\ell/8.
\]
Indeed \(m+2\le3\ell/1024,\ \log8192<10,\ \log[40(\ell+1)]<20\). Thus the shear and coordinate-change bounds used in step 5 hold. The chain integral of step 4, with up to four additional units in the relative bound, is still at most \(\ell^6 b_*^m\) after restoring the base: \(4+2C(1+\ell^2)e^{(5x+1)/1024}<\ell^6\). Step 7 at radius \(m\) applies throughout, since \(\theta>0\) already follows from \(20x/(m+2)\le(20/3)x\) and \(\ell\ge1024\).

## 5. Abel floor, distance threshold and range of comparison

**PROVED.** Formula (1) and the Summary 1 comparison with \(E_{22}\) hold for all \(\ell\ge1024\). The slightly weaker closed-form sufficient tolerance \(\varepsilon>20492\log\ell/\ell\) holds throughout the certified range \(0<h\le20/237\), at the same width.

⟨1⟩1. Recheck the Abel floor at its new threshold. For \(\ell\ge128\) set
\[
 p=\sqrt\ell,\quad W=\ell p,\quad a=\ell^{-2},\quad k_0=\lceil100p\rceil,\quad
 \Delta=\ell-8x,\quad \zeta=e^{-10W},\quad g_*=32e^{-6W+\ell},\quad v_*=a.
\]
Use \(l_0=1-2Ma,\ t_*=\zeta+16h^2/a,\ l_1=(1+t_*/a)^{-1}\),
\(b_1=4Mh\Delta e^{-5\ell^{-16}}(1-1/\ell)\), and
\[
 c_-=\zeta^2h^{-2} e^{-3W}l_0^{8k_0^2+4k_0}l_1^{8k_0}
          b_1 e^{-2(v_*+\pi\sqrt{g_*})}.
\]
The following are the hypotheses on sizes in the proof of REPORT19 §4 steps 1–4 (\(\texttt{y-abel-lower}\), REVIEW19 §2), as distinct from the range in its theorem. For shell deletion in \(\texttt{b-shell}\), \(\log(a/(4h))=\ell-2x-\log4\ge .9\ell,\ k_0-3\ge90p,\ \log(4h/\zeta)\le10W\), so the return error \((8h/(a\zeta))(4h/a)^{k_0-3}\le2/a\). For the signed walk and the endpoint minor in \(\texttt{b-walk}\), \(h e^\Delta=\ell^{-8},\ 4he^\Delta/a=4\ell^{-6},\ 96h^2\ell^2\le\ell^{-8}\), and at \(q=e^\ell\ell^{-4}\) the shifted-cofactor error \(3\ell^{-4}+98h^2\ell^8\le v_*\). The gradient-form error is at most \(128h^2\ell^4(1+4\ell^{-6})/(1-4\ell^{-6})^3\le v_*\), and \(1+64h^2\ell^4\le2\) bounds the norm change divided by \(\zeta\). These inequalities follow from \(x/\ell\le\log(128)/128<.038\) and \(\ell\ge128\) (in particular \(\ell^{10}e^{-2\ell}\le e^{-1.62\ell}\)). The increment band has \(0<\Delta/W\le1/p\), giving the cosine survival factor \(1-1/\ell\) per step. Thus the chart Jacobian, cofactor and determinant bounds (6) of REPORT19 apply with these parameters, uniformly in the surrounding buffered sea. Multiplying the probability and the squared Green lower bound, including shell probability and deletion costs, gives
\[
 A_d(\zeta/2)\ \ge\ c_-\,[l_0^{4k_0} l_1^4 b_1(1-v_*)^3
                                        e^{-2(v_*+\pi\sqrt{g_*})}]^d .               \tag{6}
\]
Here the finite-to-infinite step is strong resolvent convergence on the finitely supported core at fixed \(d,h,\zeta\); the conversion factor \(\zeta^2\) is Cauchy–Schwarz against \(\zeta e^{-\zeta\sigma t}d(\sigma t)\). These steps do not require a growing-volume isolation hypothesis.

⟨1⟩2. The loss of the base in brackets relative to \(b_*\) is bounded by
\[
  647\ell^{-3/2} -\log(1-8x/\ell)-\log(1-1/\ell)
       +4t_*/a+5\ell^{-16}+8\ell^{-2}+2\pi\sqrt{g_*}.
\]
Indeed \(k_0\le101p,\ 16M\cdot101<647\), and \(-\log(1-z)\le2z\) for the shell and minor factors with \(z\le1/2\). The last four positive terms together are at most \(1/\ell\): \(4t_*/a\le4\ell^2 e^{-10\ell}+64\ell^4e^{-2\ell}\), \(2\pi\sqrt{g_*}\le36e^{-5\ell/2}\), and \(8/\ell+5/\ell^{15}\le.064\) for \(\ell\ge128\). For \(\ell\ge1024\), \(8x/\ell<.055\), so the increment log costs at most \(8.5x/\ell\), the next log at most \(1.01/\ell\), and \(647/\sqrt\ell+2.01<3.5x\). Hence (6) gives \(A_d(\zeta/2)\ge c_-b_*^d e^{-12xd/\ell}\). For \(128\le\ell<1024\) the same total loss is below one, since \(647/128^{3/2}<.45,\ 8x/\ell<.304,\ -\log(1-.304)<.37,\ -\log(1-1/128)+1/128<.016\).

⟨1⟩3. Explicit comparison. For \(\ell\ge1024\) take \(B=C_+/c_-,\ E'=E_{22}\). Then \(P_d/A_d(\zeta/2)\le B(1+\sqrt d)e^{E'd}\). With \(\gamma=\varepsilon-E'>0\) take
\[
 d_0=\left\lceil\max\{1,\ 2\log^+(2B)/\gamma,\ 4/\gamma^2\}\right\rceil.             \tag{7}
\]
Indeed \(1+\sqrt d\le2e^{\sqrt d}\). Taking spatial envelopes in (3) and (6) and using \(\texttt{a-width}\) for the rate ordering gives (1). The constant in the simpler tolerance follows from \(m+2>\ell/1024\).

⟨1⟩4. For \(128\le\ell<1024\) put \(q_*=8e\ell h,\ \theta'=-\log q_*>0\). Summing the single-path bounds of \(\texttt{b-inputs}\) (a) at \(t=1-1/\ell\) for the root-deleted response costs at most \(\sum_{n\ge d}q_*^n\) after summing all half-plane endpoints. Indeed the initial hop has factor \(h^t\) and there are \(n\) integrated sites on a path of \(n\) hops from the deleted source. Part (b) and cutoff \(4h+\sqrt{2\theta'd}\) therefore give
\(P_d\le C'_+(1+\sqrt d)q_*^d,\ C'_+=2+2M(4h+\sqrt{2\theta'})/(1-q_*)\); pass to the lattice by part (c). Set \(E'=1+\log(q_*/b_*), B=C'_+/c_-\) in (7). This loss is \(<1+\log14\).

For \(\log(237/20)\le\ell<128\), put \(q_v=\sqrt{1+4h^2+v^2}/h,\ K_v=(q_v+\sqrt{q_v^2+4})/2,\ c_v=v^4/[(1+4h^2+v^2)^2(1+K_v^{-2})]\). At \(v=\zeta=e^{-10\ell^{3/2}}\), REPORT19 (11), \(\texttt{y-certified}\), gives \(A_d(v/2)\ge c_v K_v^{-2d}\). With \(P_d\le1\) take \(E'=2\log K_v,\ B=c_v^{-1}\). Since \(K_v\le q_v+1\le 4/h\), this loss is \(<2\ell+4\). On the two shorter ranges these choices of \(E'\) are smaller than \(20492x/\ell\): \(x/\ell\) decreases after \(e\), and its minimum on \([\log(237/20),128]\) is \(\log(128)/128\). This establishes the sufficient tolerance on the full certified interval; the coarse estimate of REPORT19 (11) also remains available there.

## 6. What seam resampling would have to prove

**REFUTED.** The following conditional version of the planting lemma fails. For two width-\(n\), length-\(n\) open square slabs separated by one column, conditional on their diagonals, averaging one adaptively selected seam potential can always give at least a polynomial-in-\(n\) fraction of the product of the two detached left-to-right endpoint plateaux as the through-plateau. Even allowing every seam value to be chosen arbitrarily fails.

⟨1⟩1. Use columns \(1,\ldots,n\), seam \(n+1\), and \(n+2,\ldots,2n+1\), all of height \(n\ge2\). Source and terminal tests in each slab can be the two bottom corners, and the through-landing is the entire far column. Take the slab centers of onsite potential to be 0 and \(32h\), respectively. Allow each potential to deviate from its slab center by less than \(h/[100(n+1)^6]\). These are positive-probability open sets under the product Gaussian.

⟨1⟩2. Each detached plateau is at least \((n+1)^{-12}\). In a constant slab the normalized lowest mode is \(2\sin(\pi i/(n+1))\sin(\pi j/(n+1))/(n+1)\); the corner amplitudes are at least \(8/(n+1)^3\) by the chord bound for sine. The gap to the second energy is \(4h\sin(3\pi/[2(n+1)])\sin(\pi/[2(n+1)])\ge 12h/(n+1)^2\) by the same bound. These formulas follow by applying the adjacency to products of the Dirichlet sines. If \(\delta\) is the potential perturbation norm and \(g\) this gap, the lowest eigenvalue moves at most \(\delta\) by the Rayleigh quotient and remains simple (the second moves at most \(\delta\) by min–max). Projecting its normalized eigenvector equation onto the old orthogonal complement gives norm there at most \(\delta/(g-\delta)\). Choose the sign with nonnegative overlap; the distance to the old ground state is at most \(2\delta/(g-\delta)<1/(n+1)^3\). The ground-state term alone thus gives the asserted lower bound.

⟨1⟩3. For each eigenvalue \(E\) of the joined rectangle at least one slab center is at distance \(\ge16h\). On that slab \(|v_i-E|\ge15h\). The restricted inverse from its seam-adjacent column to its opposite column has norm at most
\[
 (15h)^{-1}\sum_{k\ge n-1}(4/15)^k=(11h)^{-1}(4/15)^{n-1}.
\]
Expand in the diagonal inverse times hopping; fewer than \(n-1\) hops have zero compression. Hence for *every* normalized eigenvector of this energy the norm at that outer column is at most \(z=(4/15)^{n-1}/11\), since the coupling to the seam has norm \(h\). If the detuned slab is on the left this bounds the source amplitude; on the right it bounds the terminal norm. The projected contribution of an eigenspace of dimension \(k\) to the propagated source has norm at most \(kz\) by its orthonormal expansion. Summing the squared norms costs at most \(N^2z^2,\ N=2n^2+n\), for the whole plateau. This proves Summary 2, uniformly over even a whole column of chosen diagonals. The small probability of the two prepared slabs prevents inference of a counterexample to the *annealed lattice* inequality.

**REFUTED / PROVED MODULO (the rate implication).** Merely requiring a uniform \(o(i+j)\) log cost does not suffice in the proposed abstract implication. A uniform logarithmic cost for the actual annealed masses would suffice.

⟨1⟩4. Put \(g(n)=2+\tfrac12\sin(\log\log(n+e))\), \(L_n=n g(n)\), \(p_n=e^{-L_n}\). The derivative of the continuously interpolated \(L_n\) is at least \(3/2-1/2=1\); \(e^{-5n/2}\le p_n\le e^{-3n/2}\). For \(n=i+j\ge4\), lengths \(k<\sqrt n\) in the sum \(\sum_{k=i,j} k|g(n)-g(k)|\) contribute at most \(2\sqrt n\) in total (count the two lengths with multiplicity). For \(k\ge\sqrt n\) integrate \(|g'(z)|\le1/[2z\log z]\) to bound the difference by \(\log(n/k)/\log n\). Since \(\sum_{k=i,j} (k/n)\log(n/k)\le\log2\) by concavity of binary entropy, \(L_n-L_i-L_j\le 2\sqrt n+n\log2/\log n=o(n)\). Yet the two inverse envelopes are \(3/2,5/2\): take integers nearest to \(\exp(\exp(2\pi j\pm\pi/2))-e\), whose phase errors tend to zero by the displayed derivative bound for the log-log phase (up to factor two). This is an abstract tail sequence.

⟨1⟩5. For actual \(P_n\), suppose instead the exact missing estimate is \(P_{i+j}\ge P_iP_j(2+i+j)^{-C(h)}\) for all \(i,j\). The masses are positive with finite inverse envelopes by REPORT19 (11)–(12) in the certified range. Since \(\log(2+n)\le2\sqrt n\) for \(n\ge2\), the binary doubling argument of \(\texttt{b-criteria}\) (c) gives \(r_+\le -(\log P_k)/k+6 C(h)/\sqrt k\) for all \(k\). That implication uses only the sequence inequality and finite logs, so applies at these \(h\). Take a subsequence realizing \(r_-\). This identifies the precise sufficient planting estimate. Section 6 steps 1–3 refute its sample-uniform implementation.

⟨1⟩6. **PROVED (where the chain proof stops).** In REPORT16 §3 steps 1–3 and §4 steps 2–4 (with REVIEW16's rank-one justification), removing the axial segment on the chain leaves two separate leads, coupled only to the two endpoints. The only onsite adjustments from the leads are two endpoint shifts. The interior arguments of the densities are exactly \(E+h/x_i+hx_{i+1}\) and the Jacobian in ratios is triangular. At zero energy the sign sum gives positive nearest-neighbor coshes, so deleting interblock coshes, each at least one, permits independent reversal-centered blocks. Their bounded sums control the normalization weight subexponentially; removing the truncations gives the same positive operator root as the absolute-correlator upper bound, \(2Mh\lambda_{\max}(\Gamma)\). On the square lattice deleting a segment leaves bypasses between distinct segment sites. For example, on a plaquette the two off-segment vertices of the opposite edge give a Schur cross term of magnitude \(h^3/|(v_1-E)(v_2-E)-h^2|\) between the retained endpoints. On a longer row, the adjacent row connects nonadjacent segment sites as well. The rank-one energy integration still exists, but the interior chart does not have the indicated scalar two-ratio densities. The chain's positive block deletion and matching root consequently have no justification by that calculation. The plaquette is an algebra check of the Schur term.

## 7. Variational formulas and a possible strict gap

**PROVED.** Fix \(0<h\le20/237\). In the square of radius \(d^2\) take the original product Gaussian law \(\mu_d\) and let \(p_\omega,a_\omega(\eta)\) be the through-masses from the origin to \(y_1\ge d\), on the plateau and with Abel width \(\eta>0\). Set
\[
 d\nu_d=\frac{p_\omega\,d\mu_d}{\int p_\omega d\mu_d},\quad
 U_d=-d^{-1}\log p_\omega,\quad V_{d,\eta}=-d^{-1}\log(a_\omega(\eta)/p_\omega).
                                                                                \tag{8}
\]
Thus \(\nu_d\) is the disorder marginal of the plateau-marked law in REPORT19 (16). For probability laws \(\pi,\lambda\) on this finite-dimensional diagonal space let \(H(\pi|\lambda)=\int\log(d\pi/d\lambda)d\pi\) (infinite if not absolutely continuous), and write
\[
 \mathcal I_d(\lambda,F)=\inf_{\pi\ll\lambda}
                   \{H(\pi|\lambda)/d+\mathbb E_\pi F\}.
\]
Then the exact variational expressions for the two rates are
\[
       r_+=\limsup_d\mathcal I_d(\mu_d,U_d),\qquad
       r^A_0=\inf_{\eta>0}\lim_d\mathcal I_d(\mu_d,U_d+V_{d,\eta}).                 \tag{9}
\]
In particular the gap has the plateau-marked expression
\[
       r^A_0-r_+=\inf_{\eta>0}\liminf_d\mathcal I_d(\nu_d,V_{d,\eta}).              \tag{10}
\]
Here \(a_\omega\) can be computed without a time integration by the positive quadrature in REPORT19 (16), summing \(b_j^2D_j\) over all landings and marks. The relative-entropy terms include the cost of the atypical environments selected by the spatial decay.

⟨1⟩1. On a given patch the scalar transition to \((d,0)\) has nonzero \(d\)-th hopping moment \((-h)^d\), so its spectral coefficients are not all zero and its time-dependent amplitude is a nonzero analytic function. Thus \(p_\omega,a_\omega>0\); both are at most one. For the half-plane vector spectral coefficients \(B_j=\mathbf1_{y_1\ge d}\mathsf P_{\{e_j\}}\delta_o\), \(p_\omega=\sum_j\|B_j\|^2\). Cauchy–Schwarz bounds the instantaneous mass by \(N p_\omega,\ N=(2d^2+1)^2\); hence \(V_{d,\eta}\ge-(\log N)/d\). These facts also apply to spectral eigenspaces in case of multiplicity.

⟨1⟩2. The finite-box log rates agree with the corresponding lattice envelopes at fixed \(\eta\). For explicit error constants, use the static bound of REPORT19 §7 step 3 from \(\texttt{h-spatial}\), \(W_0e^{-\theta_0 d^2/4}\), where
\[
\begin{gathered}
 s_0=6/7,\quad c=2^{-s_0/2}\Gamma((1-s_0)/2)/\sqrt\pi,\quad h_0=20/237,\quad
 \alpha=ch^{s_0}[1-.4536(h/h_0)^{2/7}],\quad \Gamma_h=ch^{s_0}/\alpha,\\
 \theta_0=-\log(2.693851\alpha),\quad S_0=4\cdot3^{51}/(1-e^{-\theta_0}),\quad
 C_h=3M+2hMe^{-1/2},\\
 W_0=4+2(4h+2) C_h h^{s_0/2}S_0\sqrt{2\Gamma_h c}\,(2+\sqrt{32/\theta_0}).
\end{gathered}
\]
For the Abel error use \(\texttt{a-width}\) (10), \(32(h/\eta)e^{-\log(1+\eta/(8h))d^2}\). REPORT19 (11) gives the lattice Abel floor \(c_{2\eta}K_{2\eta}^{-2d}\), and (11)–(12) give the lattice plateau floor \(c_1 K_1^{-2d}/(128d^2)\). The constants \(c_v,K_v\) are in §5 step 4. In either case the error divided by its own floor tends to zero. Explicitly put \(f=\min(c_1/128,c_{2\eta}),\ b=2+2\max(\log K_1,\log K_{2\eta}),\ w=W_0+32h/\eta,\ \beta=\min(\theta_0/4,\log(1+\eta/(8h)))\). For \(d\ge\lceil\max(1,2b/\beta,\sqrt{2\log^+(2w/f)/\beta})\rceil\) each error is at most half the corresponding lattice mass. Thus all the log rates transfer, including when the Abel and plateau masses differ exponentially.

⟨1⟩3. For each of the three bounded-below observables in (9)–(10), \(Z=\mathbb E_\lambda e^{-dF}\) is positive and finite. Writing \(d\lambda_F=e^{-dF}d\lambda/Z\) gives \(H(\pi|\lambda)+d\mathbb E_\pi F=H(\pi|\lambda_F)-\log Z\). For the minimizing law the expectations are finite since \(F\) is bounded below and \(F e^{-dF}\) is bounded above. Nonnegativity of entropy follows from \(t\log t-t+1\ge0\), with equality for \(\pi=\lambda_F\). This proves the claimed finite-\(d\) infima exactly. At fixed width the Abel log rate converges by \(\texttt{a-abel-rate}\). Subtracting the plateau limsup gives the liminf of the difference since the first sequence converges. Finally \(\texttt{a-width}\) identifies \(r^A_0\) with the infimum over positive widths. This proves (9)–(10) without assuming a large-deviation principle or a plateau limit.

**PROVED MODULO a specific marked-law mechanism.** Suppose constants \(a,k>0\) and integer \(d_*\) have the following property at a fixed certified \(h\). For all \(d\ge d_*\), with \(\nu_d\)-probability at least \(1-e^{-kd}\), the projected spectral vectors admit a partition into pairs and singletons such that
\[
 |e_i-e_j|\le e^{-ad}\quad\text{for each pair},\qquad
 \sum_{\{i,j\}}\|B_i+B_j\|^2+\sum_{\{i\}}\|B_i\|^2\le e^{-2ad}p_\omega .            \tag{11}
\]
Then \(r^A_0-r_+\ge\min(2a,k)\). The missing input is precisely this estimate on the disorder **weighted by the plateau**. No assertion about typical unweighted level spacings supplies it.

⟨1⟩4. At dimensionless time \(u'\) the contribution of a pair has norm at most \(\|B_i+B_j\|+u'e^{-ad}\|B_j\|\), by \(|1-e^{iz}|\le |z|\) on the real axis. Group the singleton and paired errors, use Cauchy–Schwarz with at most \(N\) groups and \((u+v)^2\le2u^2+2v^2\). Since the sum of the \(\|B_j\|^2\) over chosen partners is at most \(p_\omega\), (11) gives \(a_\omega/p_\omega\le2N e^{-2ad}(1+1/(2\eta^2))\) after Abel averaging. The second moment of dimensionless time under its density is \(1/(2\eta^2)\). On the exception use \(a_\omega/p_\omega\le N\) from step 1. Thus
\(\mathbb E_{\nu_d}e^{-dV_{d,\eta}}\le 2N(1+1/(2\eta^2))e^{-2ad}+N e^{-kd}\).
At each fixed width \(d^{-1}\log N\to0\); (10) gives the stated gap. A family of nearly degenerate opposite projected residues could carry the plateau but contribute only at exponentially long times. For that family to force a gap, every competing visible family must also be sufficiently expensive under the marked law, as enforced by the exceptional exponent in (11).

**PROVED (probability form of the gap test).** In the same range let \(g=r^A_0-r_+\). If \(g>0\) then for every fixed \(\eta>0\) and \(0<b<g\),
\[
 \limsup_{d\to\infty} d^{-1}\log\nu_d\{V_{d,\eta}\le b\}\le -(g-b).
\]
Conversely, if for some \(b,k>0\) this limsup is at most \(-k\) at every fixed \(\eta\) in a sequence decreasing to zero, then \(g\ge\min(b,k)\).

⟨1⟩5. For the first assertion multiply the event probability by \(e^{-bd}\) and upper-bound the result by \(\mathbb E_{\nu_d}e^{-dV_{d,\eta}}\); its negative log liminf per step is \(r^A(h,\eta)-r_+\) by step 3. For the converse split that expectation on the event and its complement. It is at most \(N\nu_d\{V_{d,\eta}\le b\}+e^{-bd}\) by step 1. Take the liminf of minus the log divided by \(d\) and then decrease \(\eta\) along the sequence. This test isolates the required deviation of the *marked* law without prescribing the spectral structure of a mark.

## 8. Checks

1. **PROVED (closed form).** In the near-pole comparison the singular-power integral is \(2|b|^s u^{1-s}/(1-s)\), whereas the length-\(u\) comparison interval gives at least \(u(|b|/(4u))^t\) before the near-interval factor \(2^s\) and the density ratio. The resulting exponent is \(u^{t-s}\), whose log is \(16(j+1)(1-1/\ell)\). Charging this cost on *every* box configuration would lose a nonvanishing rate.
2. **PROVED (closed form).** For two opposite vector residues \(B,-B\) at gap \(\delta\), direct Abel integration yields \(a/p=\delta^2/(\delta^2+4\eta^2)\). A splitting \(e^{-ad}\) thus reproduces the \(2a\) exponent of (11). This is a check of the spectral kernel only.
3. **PROVED (exact arithmetic check).** The scratch script checks conservative integer or rational inequalities behind the two box lengths, the central shear budget, the density saving, and the extension at \(\ell=1024\). It uses the exponential Taylor series with rational lower and upper bounds. The endpoint checks complement the monotonicity arguments above. No disorder sampling was used. From the project root run

       nice -n 10 python3 theory/large_t/scratch22/check.py

## 9. What failed and what is there instead

**REFUTED** in §6 is a conditional seam estimate. Independent slabs can place their endpoint weight in incompatible energy bands, and a seam site cannot transmit through the length of the detuned slab at that energy. An annealed estimate could still exploit the probabilities of *compatible* bands. The pole averaging in (2) also has limited scope: it uses the small volume of a single contracting block and a spacing threshold tied to its bare hopping power. It controls discarded configurations in (5). It does not prove (17) of REPORT19 in the \(d^2\)-radius marked square. The **PROVED** outcome (1) leaves a positive comparison error at each fixed \(h\).

## 10. What to do next

1. **CONJECTURE (65% subjective at each fixed \(0<h\le e^{-6}\)).** The Gaussian lattice plateau has a spatial rate. A next test is a common-energy overlap estimate for annealed slab endpoint marks, followed by the cost of attaching the common column conditional on that overlap. Both ingredients are missing from the polynomial joining bound of §6.
2. **CONJECTURE (55% subjective in the same range).** \(r_-=r_+=r^A_0\). One test of (10) is to bound the entropy cost, relative to \(\nu_d\), of extracting marks with unsuppressed fixed-width response. The competing mechanism (11) would instead force a positive gap. I assign under 10% subjective odds to (11) at any specified \(h\) in this range; it requires exponential rarity of all configurations outside the pairing condition. Formula (1) bounds any such gap even without deciding between these possibilities.

All references used for estimates are project reports, referee reports and the node proofs cited in the text. No external literature input or sampled certificate is used.
