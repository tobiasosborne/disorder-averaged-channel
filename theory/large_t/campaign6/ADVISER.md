# Campaign 6 scientific memory

27 December 2026 · opening assessment · unrefereed. This note guides selection and further work. It changes no status. No first-round attempt has been assessed here yet.

## What would change the picture

Keep the infinite Gaussian plane at \((\alpha,\lambda)=(1/3,1/5)\) in view. The [bet](PLAN.md) is four isolated unit Hall jumps, four independent ordinary spectral fingerprints in the actual far channel, a common space–time profile and the moment laws. The [magnetic north star](../../../NORTH_STAR.md) already needs a two-sided plateau power. Prioritise a fixed-model estimate that removes a missing step over any number of conditional equivalences.

* With \(P=P_{\rm pp}\), \(P_R(\infty)=1-\mathcal T(P)+K_{R,\infty}(P_o,P_o)\). Any decaying upper bound on the **left** proves full mass. A decaying upper bound on the last term alone leaves the hardest alternative open.
* [REVIEW58 §§6–7](../REVIEW58.md) A1, A9–A10, A13–A16 give the baseline. Three disjoint windows carry markers \(c,-2c,c\), \(|c|\ge1\), and each pays \(1/(35000R^2)\) in escape including defect for \(R\ge55000\). This allows a single central jump. Band projections, markers and density of states even together allow both a defect and inverse-square saturation in auxiliary models. Fixed-radius relaxation has no automatic uniformity in \(R\).
* Follow [PENDING5](../../../consolidation/audit/PENDING5.md) and [the proof contract](briefs/COMMON.md). Use referee lists alongside recorded nodes. REVIEW59 and REPORT60 supply leads only. Preserve infinite volume first, then distinguish plateau, instantaneous \(u=sR^2\), mean and subsequential claims.

## For the lead's transfer proof

These are derivations to test, with no referee standing. Put \(M=1/\sqrt{2\pi}\), \(\delta=R^{-a}\), \(I_j=[e_j-L\delta,e_j+L\delta]\) for fixed \(L\), \(I=\bigcup I_j\). Write \(\widehat A=\sum_x A_x\) for the bounded covariant finite-range sum of a fixed probe, \(U=e^{-iuK}\), and use the trace-per-site \(L^2\) norm.

1. **One concentration hypothesis suffices for both clocks.** Ask for \(\lim_{L\to\infty}\limsup_R \delta^{-1}D_{cR}(I^c)=0\) at each fixed \(c>0\). Combined with A1 this already forces full mass and the scalar upper power, since \(\mathcal T(P_I)\le8ML\delta/\lambda\). This assumption is a major part of the conjecture. For any \(|h|\le1\) supported in \(J\), the exterior column of \(h(K)\) at \(3r\) has expected squared norm \(\le16D_r(J)\) under full mass. This is a filtered variant of mw-short, A18, REPORT58 §10B step 2.

   * Average the launch over a tile \(Q\) of side \(r\). Split each normalised eigenvector coefficient \(h(E_f)\) by the two factors \(m_f=\|\chi_{Q^{+r}}f\|^2\) and \(1-m_f\), where \(Q^{+r}\) is the sup-norm enlargement. For the latter piece sum over all landings and apply orthogonality. Since \((1-m_f)^2\le1-m_f\), the cost per launch is at most \(D_r(J)\).
   * For the first piece every retained landing is outside \(Q^{+2r}\). Sum over all launches and use \(m_f^2\le m_f\). Translation gives at most \(|Q^{+r}|D_r(J)/|Q|=9D_r(J)\). Minkowski gives \(16\). Even without full mass, writing \(D_r(J)=b+d\) for the atomic tail and continuous mass in \(J\), the same proof plus the continuous column costs \((4\sqrt b+\sqrt d)^2\le17D_r(J)\).

2. **Bypass a possible restriction \(a<1\).** Let \(V_j=M_R(UP_{I_j})\), where \(M_R\) multiplies the kernel by \(m((x-y)/R)\) and \(m\) is a constant plus a smooth compactly supported function. This is an integral of twists \(Z_{k/R}(\cdot)Z_{k/R}^*\), \(Z_q=e^{iq\cdot X}\), against a finite measure with finite first moment. Thus \(\|V_j\|=O_m(1)\), \(\|V_j\|_2=O_{m,L}(\sqrt\delta)\). Twisting changes \(K\) by a bounded operator of norm \(\le4|q|\) and changes \(\widehat A\) by \(O_A(|q|)\). First use a **fixed** smooth cutoff \(b_{k,\epsilon}\) equal to one near \(e_k\), supported within \(\epsilon\). Duhamel and Fourier inversion bound its change by \(O_\epsilon(|q|)\). Hence \((1-b_{j,\epsilon}(K))V_j\) costs \(O_{\epsilon,m,L}(R^{-1}\sqrt\delta)\) in \(L^2\), likewise on the right. For \(C=\widehat A-\mathbf1_{k=j}f_j(A)\mathbf1\),
   \[
    \|b_{k,\epsilon}(K)C V_j\|_2
    \le \|\widehat m\|_{\rm TV}\,\|b_{k,\epsilon}(K)C P_{I_j}\|_2
       +O_{\epsilon,m,L,A}(R^{-1}\sqrt\delta).
   \]
   This follows by moving the twist left and dropping \(U\) on the right of \(P_{I_j}\). The adjoint handles the other endpoint. A sufficient test is
   \[
    \lim_{\epsilon\downarrow0}\limsup_{\delta\downarrow0}
       \delta^{-1}\mathcal T(P_{I_j}C^*P_{[e_k-\epsilon,e_k+\epsilon]}C P_{I_j})=0.
   \]
   This **strengthens** the equal-width variance input while removing the loss \(1/(R\delta)\). A weaker test uses \(\epsilon=B(\delta+1/R)\) with \(B>2L\), sending \(B\to\infty\) after \(R\). For a dilated fixed cutoff the relative twist error is \(O((R\epsilon)^{-1})=O(B^{-1})\). For \(a<1\) even fixed \(B\) suffices. The fixed-cutoff version is useful if the normalised transition measures have a weak limit at the specified energy. It then asks only for absence of an atom at \(e_k\) after centring. An almost-everywhere disintegration cannot identify that fibre. Ordinary spectral density controls the mean alone. Positive variance can also come from a trapped component invisible to the far tail.

3. **Isolate the interference question.** A site probe on either side kills the separated \(j\ne k\) terms by the fixed cutoffs alone since \(\widehat P_o=1\). For general probes a fixed positive time average kills them too. Convolve the probabilities \((\delta_0+\delta_{\pi/g})/2\) over distinct positive gaps \(g=|e_j-e_k|\). Each fixed time shift \(v\) replaces \(V_j(u+v)\) by \(e^{-ive_j}V_j(u)\) with error \(\le |v|L\delta\,O_{m,L}(\sqrt\delta)\) in \(L^2\). Thus same-energy factorisation can yield a finite collection of time samples with the predicted limit even if the single-time claim stays open. For sharp tests, require a negligible scalar annulus including the fixed probe offsets. With scaling for all **real** radii and continuous spatial profiles, a fixed shift at \(sR^2\) is a radius change \(R\mapsto\sqrt{R^2+v/s}\) with a negligible shell. This gives a consistency check on any claimed instantaneous limit. Group repeated energy differences before drawing conclusions about individual interference terms.

## A shorter route to the diffusive lower clock

**Conditional derivation for F, C and I.** Improve the idea of [REPORT60 §12E](../REPORT60.md) by restricting the *first* energy before the Minami estimate. Assume \(P_r(\infty)\le Cr^{-a}\) for \(r\ge1\), \(0<a<2\), and at each large \(R\) just one interval \(J\), even moving, of length \(H\le L R^{-a}\) with \(D_R(J)\ge d R^{-a}\), \(d>0\). The first assumption gives full mass by mt-channel, A15. A two-sided power plus the lead's concentration implies the second by pigeonhole. These are **static** hypotheses. Then every translated time interval of length \(T\ge A R^2\) has ordinary mean \(P_{\lfloor\kappa R\rfloor}\ge(d/64)R^{-a}\) in hopping time, with fixed \(A,\kappa>0\).

⟨1⟩1. For \(Z=e^{ik X_i}\), \(\sum_x e^{ikx_i}p_{u/J}(x)=\mathcal T(U^*ZU Z^*)\) is the transform at \(u\) of the positive measure assigning expected weights \(|f(o)|^2|\langle f,Zg\rangle|^2\) to \(E_f-E_g\) over ordered eigenvectors. Indeed for covariant unitary \(Y=U^*ZU Z^*\) send \(\bar f(x)(Yf)(x)|f(y)|^2\) from \(x\) to \(y\) and sum over \(f\). Both absolute sums are bounded by one by Parseval and Cauchy–Schwarz. This gives the weighted eigenbasis trace, with phases cancelling. Use simplicity from me-moments, A3.

⟨1⟩2. The weight with \(E_f\in J,\ 0<|E_f-E_g|\le s\) is at most
\[
 6P_{r-1}(\infty)+2916\, b_\lambda r^2(Hs+s^2),\qquad b_\lambda=\pi/(2\lambda^2).
\]
⟨2⟩1. Average the launch over a tile of side \(r\). Put \(S\) equal to its nine-tile enlargement, \(m_f=\|\chi_S f\|^2\). For fixed \(f\) the sum of the indicated squared overlaps is \(\le6(1-m_f)+4\sum_g a_{fg}\), where \(a_{fg}=m_fm_g-|\langle\chi_S f,\chi_S g\rangle|^2\). For \(m_f<1/2\) use Bessel. Otherwise split \(Z^*f\) at \(S\), bounding by \(2(1-m_f)+2\sum_g m_g\). Orthogonality lets one replace the inner products defining \(a_{fg}\) by their negatives outside \(S\), with summed squares \(\le1-m_f\). This gives the claim.

⟨2⟩2. The weighted mean loss \(1-m_f\) is at most \(P_{r-1}(\infty)\). For the minors, bound summed tile launch weights by one per \(f\), retaining \(r^{-2}\). Cover \(J\) by \(\le H/s+1\) cells of length \(s\) enlarged to \(3s\). On each enlarged cell the sum of \(a_{fg}\) over all ordered pairs equals the ordered sum of two-site minors of its spectral projection on \(S\), by expanding squared trace minus trace of square in both bases. Positivity and finite local trace justify the sums. mk-escape, A9(i), gives \(4r^{-2}(H/s+1)(9r^2)^2 b_\lambda(3s)^2\).

⟨1⟩3. Average over both coordinates and \(k\) uniform on \([0,2/R]\). The resulting loss test is \(h_R(x)=1-\frac12\sum_i\operatorname{sinc}(2x_i/R)\), between zero and \(\min(2,|x|_\infty^2/R^2)\) and at least \(1/4\) outside \(B_R\). The averaged nonzero-gap weight with \(E_f\in J\) is \(\sum_x h_R(x)\Pi_J(x,o)\ge dR^{-a}/4\), by expanding the diagonal \(f=g\) term and using full mass.

⟨1⟩4. Take \(r=mR+1\), \(m\ge1\) integer with \(6Cm^{-a}\le d/16\). Take \(s=8/T\), \(A\ge8\) so large that \(2916 b_\lambda(m+1)^2\,8(L+1)/A\le d/16\). Step 2 costs \(\le dR^{-a}/8\) because \(a<2\). The normalised triangular time density on the interval has transform of modulus \(\operatorname{sinc}^2(T\omega/4)\le1/4\) for \(|\omega|\ge s\). Every other contribution to the real loss is nonnegative. The ordinary mean of the test is therefore at least \(3dR^{-a}/64\), since the triangular density is at most twice uniform.

⟨1⟩5. The tile estimate above gives \(P_l(u/J)\le C_0 l^{-a}\) for all \(l\ge1\), \(C_0=16\cdot6^a\max(1,C)\). The test inside \(\kappa R\) costs at most \(2^{a+1}C_0(1+(2-a)^{-1})\kappa^{2-a}R^{-a}\) by summing \(2nP_{n-1}(u/J)/R^2\) through \(\lfloor\kappa R\rfloor\). Choose \(0<\kappa<1\) to make the coefficient \(\le d/64\). The exterior test is at most two, giving the asserted window bound by step 4. ∎

Dyadic radii up to \(\sqrt{T/A}\) give the predicted **lower** moment orders on windows, including the critical logarithm. Faster transport is still possible. Neither the upper clock, instantaneous lower law nor the Euclidean prefactor follows. Sup-norm tails alone leave angular information missing.

## A static test for fast mass

**Unconditional bridge to try for F, H and I.** Let \(F_{0,E}=\mathbf1_{(-\infty,E]}(K)\), \(F_{n,E}=(E-K)_+^n/n!\) for integers \(n\ge1\). For integers \(r\ge\max(1,n)\), set
\[
 I_{r,n}=\int_{\mathbb R}\sum_{x\notin B_r}\mathbb E|F_{n,E}(x,o)|^2\,dE
 =\frac1\pi\int_0^\infty P_r(v/J)\frac{dv}{v^{2n+2}}.
 \qquad P_{3r}(u/J)\le16\pi u^{2n+1} I_{r,n}\quad(u>0).
\]
⟨1⟩1. By finite range \(\langle x|K^j|o\rangle=0\) for \(0\le j\le n\). All site moments exist samplewise by finite support of iterates. For \(E>0\) use the vanishing polynomial moments to integrate the primitive over the complementary energy ray with a minus sign. For \(E<0\) use the original ray. Absolute spectral moments of orders \(n,n+1\) thus give a bounded, integrable entry. Its distributional derivative of order \(n+1\) is \(\omega_{xo}\). Plancherel, Tonelli and evenness of the mean exterior probability give the identity. Near zero at least \(r+1\) hops are necessary, so the integral converges by the absolute path sum \(\sum_{j\ge r+1}(4v)^j/j!\). At infinity use one.

⟨1⟩2. Average launches over the tile \(Q\) above. Split \(U(u)=U(u-v)U(v)\) at intermediate sites outside and inside \(Q^{+r}\). For the former drop the landing restriction and use unitarity, costing \(P_r(v/J)\) in mean square per launch. For the latter every retained landing lies outside \(Q^{+2r}\). Sum over all launches and use unitarity, costing \(\le9P_r((u-v)/J)\). Minkowski after averaging \(v\in[0,u]\) gives \(P_{3r}(u/J)\le16u^{-1}\int_0^u P_r(v/J)\,dv\), hence the inequality. ∎

* **Benchmark check without full mass.** mt-windows, A12, at centre zero gives \(I_{r,0}\ge3c\eta_r/(16r^2)\) for \(r\ge55000\), since \(k_\eta(v)\le2/(\pi\eta v^2)\), with \(c,\eta_r\) as in A12. This gives order \(r^{-6}\) from below. A plateau upper power \(a\) would give \(I_{r,0}=O(r^{-1-a})\) by the first tile bound for \(v\ge r/(8e)\) and the path sum below. Thus \(a>1\) forces the energy integral of the Fermi second moment to be finite. Divergence at a single cut does not disprove it.
* **Independent missing bound.** Target \(I_{r,n}=O(r^{-a-4n-2})\). The preceding conditional window lower forces the matching lower order by integrating to \(T\asymp r^2\). Given the plateau upper power, the target would bound instantaneous tails by \(O(\min(r^{-a},u^{2n+1}r^{-a-4n-2}))\) at large \(r\). Summing inside and outside \(\sqrt u\) gives the predicted upper orders for \(0<q<a+4n+2\) and controls the fast tail for \(a<q<a+4n+2\). Already \(n=0\) handles second-moment uniform integrability on that scale. Conversely an instantaneous moment upper law at any \(q>a+4n+2\), with the plateau upper power, suffices for this test. Use the path sum below one, Markov through \(r^2\), then the plateau bound. The integrated spectral test is a way to attack high-speed leakage without postulating the full scaling function.

## What to look for in the pairs

* **A, B, C.** Prioritise a vanishing upper bound on total escape, especially a power, or an unbounded gain over \(R^{-2}\) on the lower side. Require a bridge to actual escape from any failed localisation test. For a route to four distinct bad regions, it would suffice to find \(h>0\) with \(\liminf_R R^2 D_R([-h,h])<1/35000\). By additivity, the central window in A10 and checkerboard symmetry, each side away from zero then pays a positive inverse-square cost along a common subsequence. Finite covers by local exponential correlator bounds would contradict this. Without \(h\) fixed, two equal central halves are consistent with one jump at zero. Even the fixed-\(h\) test would establish neither signed jumps nor isolation. Proving an open localised neighbourhood of zero would give the stronger zero Hall plateau by symmetry.
* **D, E, G.** First test one mixed site/coherence response. Then test the centred transition atom, then independence of the *actual* surviving functionals. An energy-averaged frame cannot certify four prescribed points. With checkerboard \(S\), disorder reversal and cyclicity give \(K_{R,u}(SBS,SAS)=K_{R,u}(A,B)\). A leading nonzero even–odd skew response refutes the instantaneous symmetric ansatz. With independent ordinary fingerprints \(f_{-e}=f_e\circ{\rm Ad}_S\), the plateau forces equal opposite weights, and the time law forces equal opposite \(D\)'s if \(F\) is nonconstant (iterate the scale ratio towards infinity). Rank alone cannot identify Hall signs or unique positive factors.
* **F, H, I.** Look for a lower bound on \(\sup_E D_R([E-LR^{-a},E+LR^{-a}])\) even if no critical energy can yet be named. Separate this from control of rare fast mass. Insist that clock removal address oscillating gap contributions and that an asserted common profile survive the symmetry test. A power saving over ballistic growth is valuable independently of full mass. A bound on current weight directly at gap zero offers no rate.

For each named return retain the strongest genuinely new fixed-model statement, its exact dependency and the first missing estimate. Keep conditional proofs only where they weaken a hard input, join separate observables, or produce a falsifiable obstruction. Keep auxiliary counterexamples scoped to the hypotheses they preserve. No campaign draft can confer referee status.
