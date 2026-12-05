# Joining at a real energy and the spatial rate of the Gaussian square-lattice plateau

## 1. Summary

1. **PROVED.** At every \(h>0\), two finite square-lattice rectangles joined across a single retained bond have through-mark density at real energy \(E\) at least \(c(h)q_L(E)q_R(E)\), with \(c(h)=(2h/5)e^{-17h^2/8}\). The detached densities are measured from the two bond endpoints to the respective distant marks. Only the two endpoint Gaussians need averaging. On the *uncut* rectangle there is still a lower bound (4) after exactly these two resamplings, with constant \(1/(40\cdot16^4)\). Its right side is a joint expectation on the twice-deleted graph.
2. **REFUTED.** A positive sample-uniform floor on the effective coupling of two adjacent seam sites at the *same* prescribed energy fails. On \(2\times 2n\) rectangles, \(n\ge2\), the effective coupling can vanish, with positive Gaussian probability of each neighborhood of zero. The conditional density between the seam sites is at most \(\pi M^2|g|\). This concerns the mechanism of (4), not the fully annealed estimate (J).
3. **PROVED.** At \(\ell\ge10^7\) the fixed interval \(I=[-2,2]\) carries all but \(B(1+\sqrt d)e^{-td}\) of the real-energy plateau both in the radius-\(d^2\) square and on the lattice, where \(t=-\log b_*+20\varsigma/\ell\) and \(B\) is in (5). This is exponentially smaller than the lattice plateau. At each of the multiplicities \(b=2,3\) the common-energy integral of \(b\) independent equal-length marked densities on \(I\) is at least \(4^{1-b}(Q_d(\infty)/4)^b\) beyond (6).
4. **PROVED MODULO the equal-length annealed comparison (8).** For \(\ell\ge10^7\), a single estimate comparing the joined density to independent copies at a common energy would give \(r_-=r_+\). It is only an *integrated* comparison at lengths \(2n,3n\), with loss \(e^{-C\sqrt n}\). It is strictly weaker as a joining criterion than (J). Its implication has error at most \(2(C+\log2048)/\sqrt k\) above the finite-distance lattice inverse exponent at length \(k\). The single stronger pointwise version for the lattice density would also give a fixed-energy marked rate and its infimum formula (§5 steps 6–7).
5. **PROVED.** At \(0<h<1/64\) and every real \(E\), the worst finite-induced-graph quarter moment of a Green entry with horizontal separation \(n\) has a spatial rate \(\gamma(E)\), with compact-interval minimum formula (13). At \(\ell\ge10^7\), \(r_-\ge\min_I\gamma\). For the squared marks themselves both envelopes have the compact variational formulas (14) with energies allowed to move. The pointwise marked rate and its identification with the lattice rate are open.
6. **PROVED.** For every finite open strip width \(W\ge1\) and \(\ell\ge1024\), \(r_W(h)\) lies in the same interval of width \(20\varsigma/(m+2)+12\varsigma/\ell\) as the lattice envelopes and \(r^A_0\). **REFUTED** as an abstract implication: even constant strip rates in a narrow enclosure, exponentially accurate fixed-distance exhaustion, and decreasing spatial tails need not give a lattice rate. A sufficient uniformity condition is given in §7. Neither the ordered width limit nor equality to \(r^A_0\) is settled here.

PROVED labels refer to the arguments submitted here for independent review. The established project inputs are cited at the steps where they enter.

## 2. Notation

We use the dictionary in \(\sigma\)-units, in particular \(h=J/\sigma\), \(\rho(v)=M e^{-v^2/2}\), \(M=1/\sqrt{2\pi}\), \(\ell=\log(1/h)\), \(\varsigma=\log\ell\), \(b_*=4Mh\ell\), \(m=\lfloor\ell/1024\rfloor\), and \(G=(\widetilde H-E)^{-1}\). All original on-site laws are independent standard Gaussians. Finite restrictions have open boundary.

| Local notation | Meaning |
|---|---|
| \(Q_n,P_n,q_n(E)\) | Lattice \(Q_n(\infty)\), plateau in \(B_{n^2}\), and its annealed density in energy for the same half-plane \(x_1\ge n\). No square escape is denoted by \(P_n\) here. |
| \(q_{A\to S}\) | Density of the expected sum over levels of \(\|1_A\psi_j\|^2\|1_S\psi_j\|^2\delta_{E_j}\); a singleton is written as a site. |
| \(p,z\) | Unnormalised real solutions with seam values \((1,0),(0,1)\). |
| \(F_n(E)\) | A supremum over finite induced graphs of a quarter moment, defined in §6. It is not a plateau or an infinite-volume resolvent. |
| \(b\) | Copy count, either 2 or 3 in the reduction. \(W\) is a transverse strip width. |

Finite-dimensional spectral densities can be interpreted almost everywhere; for the fully averaged \(q_n\) we use the continuous version (7). No infinite-volume real resolvent inverse at a point of the spectrum is assumed.

## 3. What resampling two seam potentials buys

**PROVED (single bond and full interface).** Mark a site \(a\) to the left and a set \(S\) on the right. Let \(u,v\) be adjacent sites across a cut. On the graph with just their bond across the cut,
\[
 q_{a\to S}^{\rm bond}(E)\ \ge\ (2h/5)e^{-17h^2/8}\ q^L_{u\to a}(E)q^R_{v\to S}(E).                 \tag{1}
\]
The remaining edges within the rectangles are all retained. The bound holds also conditional on the nonport variables with the conditional detached densities on the right. On the fully connected rectangle (4) below holds instead. The formulas for densities below apply for almost every energy, and define the resampling bounds at each fixed deterministic regular energy using the displayed integrands.

⟨1⟩1. Delete \(u,v\), put \(B_i=hA_{Di}\), \(w_i=G_D B_i\), \(t_i=E+B_i^Tw_i\), \(g=h+B_u^Tw_v\). In the coordinate order \(u,v,D\), put \(p=(1,0,w_u)\), \(z=(0,1,w_v)\). For real \(r\ne0\) the reconstructed potentials are \(t_u+gr,t_v+g/r\), and the state is \((p+rz)/\|p+rz\|\). The conditional density contribution with these two nonzero port amplitudes to the \(a,x\) mark is
\[
 |g|\int_{\mathbb R}
 \rho(t_u+gr)\rho(t_v+g/r)
 \frac{|p_a+r z_a|^2|p_x+r z_x|^2}{r^2\|p+rz\|^2}\,dr.                    \tag{2}
\]
Indeed, divide the \(a,x\) squared mark by the \(u,v\) squared mark of the same state and multiply by the exact unnormalized measure in `g-marked` (b). Root averaging counts each such state once. States omitted by a zero port weight can only add to the \(a,x\) mark. For fixed energy all deleted poles form a null set by the nonzero determinant polynomial. When all deleted potentials tend together to \(+\infty\), \(g\to h>0\). Its numerator polynomial is therefore nonzero, and \(g=0\) has zero probability at that energy. These facts suffice for the annealed inequalities. The one-root detached formula is `b-inputs` (b). The node `f-measure` is a time-domain residence-measure identity; it is not the root-averaging step.

⟨1⟩2. On the one-bond graph \(g=h\), and \(p,z\) have disjoint supports. Write \(U=\|p\|^2,V=\|z\|^2,X=|p_a|^2,Y=\|1_S z\|^2\). Both \(U,V\ge1\). Summing (2) over \(S\) leaves \(hXY/(U+r^2V)\) times the two densities. Pair \(r\) and \(-r\) for \(1\le r\le2\). The sum of the density products is
\[
 2\rho(t_u)\rho(t_v)e^{-h^2(r^2+r^{-2})/2}
 \cosh\big(h(t_u r+t_v/r)\big).                                                  \tag{3}
\]
Since \(r^2+r^{-2}\le17/4\) and \(U+4V\le5UV\), integrating this interval gives \(c(h)\rho(t_u)X/U\cdot\rho(t_v)Y/V\). The factors are the two detached conditional marks. Averaging uses the independence of the rectangles and proves (1).

⟨1⟩3. With all transverse bypasses present, one still has
\[
 q_{a\to S}(E)\ \ge\
 \frac1{40\cdot16^4}\,\mathbb E_D\!\left[
 |g|e^{-17g^2/8}\rho(t_u)\rho(t_v)
 \frac{|p_a|^2\|1_S z\|^2}{\|p\|^2+\|z\|^2}\right].                             \tag{4}
\]
Fix a landing \(x\) with \(p_a z_x\ne0\). Remove from \([1,2]\) those radii where *either* choice of sign gives \(|p_a\pm r z_a|<|p_a|/16\). Cancellation is possible for at most one sign, requires \(|z_a|\ge15|p_a|/32\), and the bad interval has length at most \(4/15\). Remove also the radii where either sign gives \(|p_x\pm r z_x|<|z_x|/16\). These lie within \(1/16\) of \(|p_x/z_x|\), of total length at most \(1/8\). At least half the unit interval remains. At each surviving radius one of the two density products in (3), with \(g\) replacing \(h\), is at least \(\rho(t_u)\rho(t_v)e^{-17g^2/8}\). For that sign the numerator in (2) is at least \(|p_a z_x|^2/16^4\), while \(r^2\|p\pm rz\|^2\le20(\|p\|^2+\|z\|^2)\) by Cauchy–Schwarz. This proves the claimed constant per landing. Zero right sides are automatic. Sum the nonnegative estimates. The common remaining disorder in (4) is essential. For the fully averaged densities, (1) and (4) hold at each deterministic \(E\) with the continuous versions of (7), whose mean-shift proof works on either rectangle and the joined graph. For (1) both sides are continuous. For (4), along any sequence approaching \(E\), the nonnegative deleted integrand converges almost surely since the deleted inverse exists almost surely at \(E\) and inversion is continuous there. Fatou makes its expectation lower semicontinuous. A continuous majorant holding a.e. therefore holds everywhere.

**REFUTED (a deterministic effective-coupling floor at a prescribed energy).** It suffices to take \(E=0\), or translate all prescribed passive potentials by \(E\).

⟨1⟩4. Use the two-row rectangle of \(2n\) columns, \(n\ge2\). Let \(u,v\) be the lower sites of columns \(n,n+1\), and \(c,d'\) the two sites just above them. Put all diagonals outside these four sites at \(8h\). Eliminate those outside columns first. Each of the two disconnected outside rectangles has a positive definite inverse with nonnegative entries, since its Neumann series in \(A/8\) converges in norm. The resulting four-site Schur matrix has horizontal bonds \(-h\), vertical bonds \(-t_L,-t_R\) with \(t_L,t_R\ge h\), and top diagonal entries \(v_c-s_L,v_{d'}-s_R\). Here each \(s\) is the corresponding diagonal of the outside Schur correction \(B^TG B\), so these are explicit finite-matrix choices at every \(n,h\). Taking \(v_{d'}=s_R+h\), \(v_c=s_L+(h^2-t_Lt_R)/h\) gives top determinant \(-t_Lt_R\ne0\). Eliminating the top pair yields \(g=h+t_Lt_R h/(-t_Lt_R)=0\). The deleted matrix remains invertible at these choices. Rational continuity gives open neighborhoods with \(0<|g|<\epsilon\) for every \(\epsilon>0\) by varying \(v_c\) slightly; every such neighborhood has positive Gaussian probability. The `g-marked` integrand for the \(u,v\) mark is bounded after integration by \(|g| M^2\int (1+r^2)^{-1}dr=\pi M^2|g|\). Thus a bare bond need not give a uniformly transmitting effective port even when both sides use *one energy*. This example addresses two-port resampling; the arbitrary-column, incompatible-band obstruction of `r-seam` has different quantifiers.

## 4. A compact energy window for the lattice problem

**PROVED.** Assume \(\ell\ge10^7\). Define \(j=\lfloor\ell/(100\varsigma)\rfloor,\ s=1-\ell^{-2},\ C_0=4\ell^2\),
\[
 t=-\log b_*+20\varsigma/\ell,\quad H=4C_0(2j+3)^2e^{t(j+1)},\quad
 B=2+8Mh^s H e^t(4h+\sqrt{2t}).
\]
Then for every finite induced graph with the source at the origin and the indicated half-plane projection,
\[
 \int_{|E|>2} q_{o\to S}(E)\,dE\le B(1+\sqrt n)e^{-tn},\qquad S\subset\{x_1\ge n\}.       \tag{5}
\]

⟨1⟩1. Use the high-energy box input of *r-upper* (a), \(\ell^{-25}b_*^j\), with just the horizontal weight changed in the two-cut induction of that node, proof step 7. The contraction multiplier is bounded by
\[
 [8(j+2)+4]^2\,2C_0(h^{2s}/b_*^2)\ell^{-25}(b_*e^t)^{j+2}
 \le1152\ell^{-21}\exp(20\varsigma(j+2)/\ell)<1/2.
\]
Indeed \(h^{2s}/b_*^2\le1\) and the edge count is at most \(12\ell\) as in that proof. The last exponential is at most \(e\), since \(20\varsigma(j+2)/\ell\le1/5+40\varsigma/\ell<1\). This estimate applies at every \(|E|>2\), for all depleted domains in the induction. The local part is at most \(2C_0(2j+3)^2e^{t(j+1)}\); the remaining term is at most one half of the susceptibility bound for smaller volumes. Induction therefore gives \(\sum_y e^{t|y_1-a_1|}\mathbb E|G_{ya}|^s\le H\). No enhancement of the central-energy box estimate is used.

⟨1⟩2. By *b-inputs* (b), root removal and \(|\sum u_i|^s\le\sum|u_i|^s\) bound the density by \(4Mh^sHe^{t}e^{-tn}\) in this energy range. Integrate up to \(|E|=4h+\sqrt{2tn}\); the complement is bounded by the root spectral tail \(2e^{-tn}\) of the same node. This proves (5), even when the intermediate range is empty.

⟨1⟩3. Put \(I=[-2,2]\), \(m_n=\int_I q_n(E)dE\), \(t_0=-\log b_*+12\varsigma/\ell\), \(\delta=t-t_0\). The lattice floor from *r-floor* (2) and *y-certified* (c,d) is \(Q_n\ge c_-e^{-t_0 n}/(128n^2)\), where \(c_-\) is precisely (1) of *r-floor*. Use the explicit box threshold \(d_1\) in *r-variational* (c) at \(\eta=1/2\) (the same threshold works for its static comparison). Set
\[
 n_0=\left\lceil\max\{d_1,1,(6/\delta)^2,(2/\delta)\log^+(1024 B/c_-)\}\right\rceil.     \tag{6}
\]
For \(n\ge n_0\), \(Q_n/2\le P_n\le 2Q_n\). The ratio in (5) to the lattice floor is at most \((256B/c_-)\exp(3\sqrt n-\delta n)\le1/4\), using \(\log n\le\sqrt n\). Consequently \(Q_n/4\le m_n\le 2Q_n\). This proves concentration for the finite-box density with relative control against the actual lattice observable. It avoids any exchange of infinite-volume and energy-density limits.

⟨1⟩4. There is also a polynomial bound on concentration *within* the interval. With \(N=(2n^2+1)^2\), separate the independent sample mean \(N^{-1}\sum_xv_x\sim N(0,1/N)\) from the centered diagonals by orthogonal Gaussian projection. The mean shifts the eigenvalues and preserves their eigenvectors. If \(\mu^{\rm cent}_n\) denotes the expected centered squared-mark measure, then
\[
 q_n(E)=M\sqrt N\int e^{-N(E-u)^2/2}\,d\mu^{\rm cent}_n(u),\qquad
 \sup_{\mathbb R}q_n\le M\sqrt N\,P_n.                                             \tag{7}
\]
Its total centered mass is \(P_n\). This gives a continuous version everywhere by bounded convergence, strictly positive by the nonzero minimal hopping moment to \((n,0)\), as in *r-variational* (a). The root formula agrees a.e.; its upper bounds on open energy intervals pass to the continuous version. For \(b=2,3\), Jensen for uniform measure on \(I\) gives \(\int_I q_n^b\ge4^{1-b}m_n^b\), whereas (7) gives \(\int_I q_n^b\le(M\sqrt N)^{b-1}P_n^b\). In probabilistic terms, partition \(I\) into \(K\) intervals of equal length. For \(b\) independent draws from \(q_n/P_n\), the probability all lie in the same interval of this partition is at least \(K^{1-b}(m_n/P_n)^b\), by convexity applied to the \(K\) bin masses. One may take \(K=n^2\). The polynomial price of matching energies here is unconditional and pertains to equal lengths.


⟨1⟩5. In fact (5) holds also for the **infinite-lattice squared-mark energy measure**. It has a continuous density \(q_n^\infty\), nonincreasing in \(n\) at each energy. Here is a quantitative identification avoiding a pointwise infinite-volume resolvent at real energy. At \(0<h<1/64\), set \(z_h=8\sqrt h,\ C_h=3M+2hMe^{-1/2}\). For every \(L\ge n\), the difference from the continuous density of the same mark in \(B_L\) is bounded in sup norm by
\[
 e_L=\frac{2C_h h^{1/4}\sqrt{8L+4}}{1-z_h}\, z_h^{L/2}.                         \tag{7a}
\]
Indeed *s-remainder* (c)–(e) bound the change in the expected energy integrand between \(B_L\) and any larger square by \(C_h h^{1/4}\sqrt{2D_L(8L+4)c_{1/2}X}\), uniformly in positive height and energy. Insert \(c_{1/2}<2,\ X\le1/(1-z_h),\ D_L\le z_h^L/(1-z_h)\) from *b-inputs* (c). At finite volume let the height decrease to zero; away from deleted poles the root integrand converges by (c) and is bounded by \(M\). The real-density inequality holds a.e. and hence everywhere for the continuous finite-box versions from (7). It yields a uniform Cauchy limit. Monotonicity in \(n\) follows first in each common box by nesting the projections, then in the limit.

⟨1⟩6. To identify this limit, test against any continuous compactly supported function \(f\). At each positive height the outer box resolvent column converges in norm by strong resolvent convergence on the finitely supported core, so its lattice energy integral differs from the \(B_L\) integral by at most \(e_L\|f\|_1\). On a pure point realization (*h-spatial* (c) in the range used here), the lattice measure \((\eta/\pi)\|1_S G(E+i\eta)\delta_o\|^2dE\) tends weakly against \(f\) to \(\sum_\lambda\|1_S P_\lambda\delta_o\|^2\delta_\lambda\). To see this, approximate \(\delta_o\) in norm by a finite sum of its spectral projections. The integrated error costs at most \(2\|f\|_\infty\) times the discarded vector norm, by Cauchy–Schwarz and \(\int(\eta/\pi)\|G(E+i\eta)v\|^2dE=\|v\|^2\). For the finite sum the diagonal Poisson kernels approximate point masses. For each distinct pair \(\lambda,\lambda'\), partition the energy line into the two sets closer to either pole. On each one the farther pole is at least \(|\lambda-\lambda'|/2\) away, so the integral of its normalized squared resolvent there is at most \(4\eta/(\pi|\lambda-\lambda'|)\); Cauchy–Schwarz against the other pole makes the cross term vanish. Dominated convergence applies to the averages because the entire measure has mass at most one. Taking height to zero and then \(L\to\infty\) identifies the uniform limit with the asserted marked density. Fatou on the exterior energy set transfers (5). In particular \(\int q_n^\infty=Q_n\).

⟨1⟩7. For clarity about polynomial factors, put \(a_h=-\tfrac12\log z_h,\ D_h=2\sqrt{12}C_h h^{1/4}/(1-z_h)\). At \(L=n^2\), (7a) is at most \(D_h n e^{-a_h n^2}\). Let
\[
 n_1=\left\lceil\max\{n_0,\,2(t_0+3)/a_h,\,
       \sqrt{2\log^+(128D_h/c_-)/a_h}\}\right\rceil .
\]
Then \(e_{n^2}\le Q_n\) by the lattice floor in step 3 and \(n^3\le e^{3n}\). Consequently, for \(n\ge n_1\), both \(f_n=q_n\) and \(f_n=q_n^\infty\) satisfy
\[
 Q_n/4\le\int_I f_n\le2Q_n,\qquad
 \max_{\mathbb R} f_n\le(1+2M\sqrt N)Q_n.                                         \tag{7b}
\]
For \(q_n^\infty\) the lower bound follows directly from (5) and the tail-to-floor comparison in step 3. In particular every compact minimization argument below for \(q_n\) also applies to the actual lattice density.

## 5. Two multipliers suffice

**PROVED MODULO (8).** Assume \(\ell\ge10^7\). The only unproved hypothesis for this implication is that there are finite \(C\ge0,n_*\ge n_0\) such that, for every integer \(n\ge n_*\),
\[
 \min_{b\in\{2,3\}}\;
 \frac{\displaystyle\int_I q_{bn}(E)\,dE}
      {\displaystyle\int_I q_n(E)^b\,dE}\ \ge e^{-C\sqrt n}.                          \tag{8}
\]
The marks on each side are those of the **original** Gaussian open squares of radius \((bn)^2,n^2\). In particular (8) is an annealed comparison to a product evaluated at the same real energy. It allows failure at individual energies. A stronger, single fixed-energy test is
\(\min_{b=2,3}\inf_{E\in I}q_{bn}(E)/q_n(E)^b\ge e^{-C\sqrt n}\);
only (8) is claimed to be logically weaker than (J). Both estimates are open.

⟨1⟩1. Write \(L_n=-\log Q_n\ge0\), \(D=C+\log2048\). The bounds in §4 give \(Q_{bn}\ge m_{bn}/2\ge e^{-C\sqrt n}4^{1-b}(Q_n/4)^b/2\). Thus \(L_{bn}\le bL_n+D\sqrt n\). Iterate from any \(k\ge n_*\) along any word in the multipliers \(2,3\). A step from length \(v\) costs at most \(D/(2\sqrt v)\) in normalized log. All resulting lengths \(v=k2^a3^b\) therefore obey \(L_v/v\le L_k/k+2D/\sqrt k\), because \(1/[2(1-2^{-1/2})]<2\).

⟨1⟩2. These lengths approximate every sufficiently large length from above with arbitrarily small *relative* error. Here is an effective construction. For integer \(H_1\ge2\) let \(\alpha=\log_2 3\). Among \(0,\alpha,\ldots,H_1\alpha\) modulo one two fractional parts fall in one of \(H_1\) equal bins. Their index difference \(j_1\in[1,H_1]\) has \(0<\epsilon=\|j_1\alpha\|_{\mathbb R/\mathbb Z}\le1/H_1\); strict positivity follows from unique prime factorization. Choose the smallest such index. The residues \(i j_1\alpha\), \(0\le i\le\lfloor1/\epsilon\rfloor\), have circular gaps at most \(\epsilon\), since they step by \(+\epsilon\) or \(-\epsilon\) through one turn. For \(n\ge k3^{j_1\lfloor1/\epsilon\rfloor}\) choose one of these residues at clockwise distance at most \(\epsilon\) above \(\log_2(n/k)\) modulo one. Set \(b=i j_1,\ a=\lceil\log_2(n/k)-b\alpha\rceil\ge0\). Then \(n\le v=k2^a3^b\le2^{1/H_1}n\). Monotonicity of the **lattice** tail gives \(L_n\le L_v\). Let \(n\to\infty\), then \(H_1\to\infty\), to obtain \(r_+\le L_k/k+2D/\sqrt k\). Sending \(k\) to infinity on a liminf subsequence proves equality of the envelopes. No monotonicity of densities or of the varying finite boxes was used.

⟨1⟩3. (J) implies (8). Two applications at most give \(Q_{bn}\ge (2+3n)^{-2C_J} Q_n^b\) if \(C_J\) is the exponent of (J). In §4 the numerator of (8) is at least \(Q_{bn}/4\); the denominator is at most \((3n^2)^{b-1}2^b Q_n^b\). Thus the reciprocal ratio costs at most \(288n^4(5n)^{2C_J}\). For example \(C=\log288+4+2C_J(1+\log5)\) works.

⟨1⟩4. The reverse sequence implication is false. Use the decreasing abstract tail \(p_n=e^{-2n+\sqrt n}\) and the energy profile \(p_n\rho(E)\). This is an analytic example of the logical distinction, not a lattice law. Its compact-window ratio in (8) is at least \(e^{-(b-\sqrt b)\sqrt n}\), since \(\rho\le1\); thus \(C=2\) works. But \(p_{2n}/p_n^2=e^{-(2-\sqrt2)\sqrt n}\), violating every polynomial joining bound. If only doubling were imposed, even equality at doubles could leave a periodic dependence on \(\log_2 n\): for instance \(L_n=n[2+\tfrac1{10}\sin(2\pi\log_2 n)]\) increases since its interpolated derivative is at least \(2-1/10-2\pi/(10\log2)>0\); the two subsequences nearest \(2^{j\pm1/4}\) give distinct rates. Tripling removes this ambiguity. The unsummable sublinear-error example of *r-joining* is avoided by the geometric error sum in step 1.

⟨1⟩5. A way to attack (8) using only an explicit deleted-graph observable is to fix \(u=(\lfloor bn/2\rfloor,0)\), \(v=u+(1,0)\) in each larger square, take \(a=o,\ S=\{x_1\ge bn\}\) there, and replace \(q_{bn}(E)\) in (8) by the right side of (4). A maximum over permitted rows at each \(E\) is also a valid lower bound, since each deterministic row bound holds for the same density. This stronger sufficient estimate involves no resampling at an unknown eigenvalue, no sign cancellation in its integrand and no alignment of two different distance-dependent energy bands. The remaining estimate compares the *joint* weights of the two deleted-graph solutions and their Schur coupling with the detached equal-length masses. Their independence in (1) is precisely the property that is lost on restoring the interface. No bound on their annealed loss sufficient for (8) is assumed elsewhere in the proof.


⟨1⟩6. Equation (8) is equivalent, allowing an explicit adjustment of \(C\), to the same test using only \(q^\infty\). For either density let \(R_b(n)\) denote the ratio in (8) and \(v_n=1+2M(2n^2+1)\). By (7b) and Jensen,
\[
 \frac{Q_{bn}/Q_n^b}{8 v_n^{\,b-1}}
 \le R_b(n)\le 2\cdot4^{2b-1}Q_{bn}/Q_n^b,\qquad n\ge n_1.
\]
Thus changing density can cost at most a factor \(16\cdot4^5 v_n^2\), whose log is bounded by \((\log(16\cdot4^5\cdot49)+4)\sqrt n\) since \(v_n\le7n^2\). This allows (8) to be posed solely as a comparison of actual annealed lattice marks.

**PROVED MODULO a stronger pointwise version, only for the energy-resolved conclusion.** If the estimate \(q^\infty_{bn}(E)\ge e^{-C\sqrt n}q^\infty_n(E)^b\) holds throughout \(I\) for \(b=2,3,\ n\ge n_*\) with the same \(C\), the lattice squared-mark rate \(r(E)\) exists at every \(E\in I\) in the extended sense, and \(r_-=r_+=\inf_{E\in I}r(E)\).

⟨1⟩7. Use steps 1–2 on the nonincreasing tail \(q^\infty_n(E)\le M<1\). If it ever vanishes after a positive seed \(k\ge n_*\), the doubling estimate and monotonicity give a contradiction. Energies without any such seed have rate \(+\infty\). Otherwise the proof gives \(r(E)\le-k^{-1}\log q^\infty_k(E)+2C/\sqrt k\) for each positive seed. The pointwise hypothesis implies (8) for the lattice density by integration, so the common spatial rate \(r\) exists. By (7b) it is at most each \(r(E)\). For every \(k\ge\max(n_1,n_*)\) take an energy maximizing \(q^\infty_k\) on \(I\); its density there is at least \(Q_k/16\). The bound for its rate gives \(\inf_I r(E)\le -k^{-1}\log(Q_k/16)+2C/\sqrt k\). Sending \(k\to\infty\) proves equality of the infimum, without assuming its attainment.

## 6. Which minimum over energies survives?

**PROVED (a real-energy fractional-moment rate).** For \(0<h<1/64,\ s'=1/4\), set
\[
 F_n(E)=\sup_{\Omega,a,b:\, b_1-a_1=n}
            \mathbb E |G^\Omega_{ab}(E)|^{s'},                                      \tag{9}
\]
over finite deterministic induced graphs of the square lattice and sites in them. Then \(-n^{-1}\log F_n(E)\) has a positive finite limit \(\gamma(E)\) at each real energy. The supremum over domains is part of the definition. It allows arbitrary depletion at a cut.

⟨1⟩1. Fix a band \(|E|\le K\) with \(K>0\). Put \(z_0=8\sqrt h<1,\ z_1=\sqrt{z_0},\ C_1=(2/(1-z_0))^{1/2}\). The depleted-path estimate of *b-inputs* (a),(c), at half power with single-site cost \(<2\), gives \(\mathbb E|G^\Omega_{ab}|^{1/2}\le C_1^2 z_0^{|a-b|_1}\) by summing at most \(4^k\) paths of length \(k\ge|a-b|_1\). Jensen gives the quarter-moment bound \(C_1 z_1^{|a-b|_1}\). For a floor take an open rectangle of height two and \(n+1\) columns and its bottom endpoints. Require each diagonal in \([E+5h,E+6h]\), an event of probability at least \(p_*^{2(n+1)}\), where \(p_*=hM e^{-(K+6h)^2/2}\). The inverse Neumann series in the hopping has nonnegative entries (row sum of the iteration matrix \(\le4/5\)); retain the straight path to obtain \(G_{ab}\ge (6h)^{-1}6^{-n}\). Thus
\[
 A_0 B_0^{-n}\le F_n(E)\le C_1 z_1^n,\qquad
 A_0=p_*^2(6h)^{-s'},\qquad B_0=6^{s'}p_*^{-2}.                                  \tag{10}
\]

⟨1⟩2. The sum of the expected quarter moments on a landing column at separation \(i\) is at most \(K_1(i+1)F_i(E)\), with
\[
 a_0=-\log z_1,\quad b_0=\log^+\!\frac{2C_1}{(1-z_1)A_0},\qquad
 K_1=4+2(\log B_0+b_0)/a_0.
\]
Indeed, retain vertical offsets \(|y|\le Y_i=\lceil(i\log B_0+b_0)/a_0\rceil\) using (9) on at most \(2Y_i+1\) sites. The remaining geometric tail is at most \(2C_1z_1^{Y_i}/(1-z_1)\le F_i\). Transposition permits this at the incoming column of the right-hand piece as well.

⟨1⟩3. Leave one entire unconditioned column between disjoint left and right regions. After horizontal translation set \(a_1=0,\ b_1=i+j+2\), restrict the left part to \(x_1\le i\) and the right to \(x_1\ge i+2\). The cut resolvent identities give
\[
 G^\Omega_{ab}=h^2\sum_{y,z}
 G^L_{a,(i,y)}G^\Omega_{(i+1,y),(i+1,z)}G^R_{(i+2,z),b},                          \tag{11}
\]
summing existing cut edges. Indeed expansion at the left cut gives \(hG^L G^\Omega\), with joined entry from the middle to \(b\); expansion at the right cut in that entry gives \(hG^\Omega G^R\). Condition on all but the middle sites with indices \(y,z\). For \(y=z\) the one real shifted denominator costs at most \(1+2M/(1-s')\). For \(y\ne z\), condition also on the Gaussian difference. Their independent common mean has density bounded by \(\sqrt2M\), and acts as a scalar on the two-site Schur complement. Expand in its two orthogonal spectral projectors, each entry bounded by one; the sum of the two pole bounds is at most \(2(1+2\sqrt2 M/(1-s'))\le6\). The exceptional deleted poles have probability zero. The outside factors are now bounded in expectation by their *independent* quarter moments. The power inequality for sums and step 2 give
\[
 F_{i+j+2}(E)\le 6h^{2s'}K_1^2(i+1)(j+1)F_i(E)F_j(E).                              \tag{12}
\]
This bound uses no resolvent norm at zero imaginary part.

⟨1⟩4. Put \(A_v(E)=\log F_{v-2}(E)\), \(v\ge3\), and \(D_0=2+\log^+(6h^{2s'}K_1^2)\). By (12), \(A_{v+w}\le A_v+A_w+D_0\sqrt{v+w}\) for \(v,w\ge3\), since \(\log u\le\sqrt u\). Here is a uniform finite-length consequence. For fixed \(k\ge3\) set \(c_k(E)=A_k(E)/k+3D_0/\sqrt k\). Doubling and the sum \(\sum_{j\ge1}2^{-j/2}<3\) give \(A_{2^j k}\le 2^j k c_k\). For \(v\ge2k\) reserve a last block of size \(j'=k+(v\bmod k)\) and assemble \(v-j'\) using its binary multiple-of-\(k\) blocks in ascending order. Adding a block \(2^i k\) leaves length less than \(2^{i+1}k\), so the total errors cost at most \(D_0\sqrt{2v}/(1-2^{-1/2})<5D_0\sqrt v\). The reserved block costs one further \(D_0\sqrt v\). Hence
\[
 A_v/v\le c_k+6D_0/\sqrt v+
 \big[\max_{k\le j<2k}|A_j|+2k|c_k|\big]/v .
\]
All terms in square brackets are bounded uniformly on the band by (10). Taking a subsequence of \(k\) attaining the log liminf shows existence of the log limit (finite by (10)), including the harmless index shift of two. It follows that \(\gamma(E)=\sup_{k\ge3}[-c_k(E)]\) on this band: each term is a lower bound and the terms tend to the limit. In particular \(-\log z_1\le\gamma(E)\le\log B_0\).

⟨1⟩5. For each fixed \(n\), \(F_n\) is continuous uniformly over the domains in its definition. The real resolvent identity, \(\big||x|^{s'}-|y|^{s'}\big|\le|x-y|^{s'}\) and Cauchy–Schwarz bound the change of each expected moment by
\[
 |E'-E|^{s'} C_1^2\sum_{w\in\mathbb Z^2}z_1^{|a-w|_1+|w-b|_1}
 \le |E'-E|^{s'} C_1^2[(1+z_1)/(1-z_1)]^2.
\]
This uses the half moments from step 1 at each of the two deterministic energies where the finite inverses exist a.s. Suprema preserve this modulus. Thus \(\gamma\), a supremum of continuous functions on the band, is lower semicontinuous. For every nonempty compact \(J\subset[-K,K]\),
\[
 \lim_{n\to\infty}-n^{-1}\log\max_{E\in J}F_n(E)=\min_{E\in J}\gamma(E).              \tag{13}
\]
In fact choose maximizing energies on a subsequence realizing the limsup of the normalized log maxima. Extract a further subsequence tending to \(E_*\in J\). For each fixed \(k\), the last inequality of step 4 and continuity of \(c_k\) bound that limsup by \(c_k(E_*)\). Infimizing gives at most \(-\gamma(E_*)\). Evaluation at a minimizer of \(\gamma\) on the compact set gives the opposite inequality for the liminf. In particular at fixed \(E\) the log defect of multiplicativity of \(F_n\) is \(o(i+j)\) as \(i+j\to\infty\), by subtracting the three linear asymptotes (bounded indices contribute \(O(1)\)). The constructive one-sided bound is (12); this argument gives no polynomial reverse bound.

⟨1⟩6. For \(\ell\ge10^7\), apply (13) with \(J=I\) and \(g_I=\min_I\gamma>0\). For any \(0<\epsilon<g_I\), eventually \(\max_I F_j\le e^{-(g_I-\epsilon)j}\). For \(E\in I\) in the \(N\)-site box, the root-deleted formula in *b-inputs* (b) yields \(q_n(E)\le4Mh^{s'}N\sup_{j\ge n-1}F_j(E)\): the deleted graph is induced and every landing is at horizontal separation at least \(n-1\) from a root neighbor. Since \(Q_n/4\le\int_I q_n\) past (6), the polynomial \(N\) drops from the exponent and \(r_-\ge g_I-\epsilon\). Send \(\epsilon\downarrow0\). This auxiliary moment estimate need not improve the numerical lower endpoint of *r-enclosure*.

**PROVED (real marked energies).** Let \(a_n(E)=-n^{-1}\log q_n(E)\) on \(I\) and \(m(J',n)=\inf_{u\in J'}a_n(u)\). For an infinite subsequence \(\mathcal N\subset\mathbb N\) put
\[
 l_{\mathcal N}(E)=\lim_{\epsilon\downarrow0}
       \liminf_{n\in\mathcal N,\ n\to\infty}m(I\cap(E-\epsilon,E+\epsilon),n).
\]
Then at \(\ell\ge10^7\)
\[
 r_-=\min_{E\in I}l_{\mathbb N}(E),\qquad
 r_+=\sup_{\mathcal N}\min_{E\in I}l_{\mathcal N}(E)
 \ \le\ \inf_{E\in I}\limsup_n a_n(E).                                               \tag{14}
\]

⟨1⟩7. By (6),(7), \(Q_n/16\le\max_I q_n\le2M\sqrt N Q_n\). Thus the liminf of \(\min_I a_n\) on any subsequence is the corresponding lattice liminf. Each local liminf in (14) bounds this number below in the sense \(l_{\mathcal N}(E)\ge\liminf_{\mathcal N}\min_I a_n\), since the minimization set shrinks. Follow a further subsequence attaining the latter liminf; its minimizers have a cluster point in \(I\). In each fixed neighborhood of that point, the local infimum is the global minimum along the convergent subsubsequence, giving the reverse inequality there. This proves attainment and the first formula. Taking the supremum of subsequential liminf values gives the limsup, and \(\min_I a_n\le a_n(E)\) proves the last inequality. Thus the energy neighborhood is shrunk *after* taking the subsequential envelope. Pointwise convergence or a common minimizing energy for every length has not entered (14).

⟨1⟩8. At positive height *a-abel-rate* gives the pointwise squared-Green rate \(\gamma_\eta(E)\) and \(r^A_0=\inf_{\eta>0}\min_E\gamma_\eta(E)\) by *a-width*. For comparison (14) uses the real spectral marks at fixed distance first, then takes spatial envelopes. Even if (8) holds, equality with \(r^A_0\) requires a converse exponential comparison. More precisely, writing \(A_n(\eta)=Q_n^A(\eta)\), once \(L_n/n\to r\) the limit \(n^{-1}\log(Q_n/A_n(\eta))=r^A(h,\eta)-r\) exists. Hence equality is equivalent to: for each \(\epsilon>0\) there is one \(\eta>0\) such that \(A_n(\eta)\ge e^{-\epsilon n}Q_n\) eventually (use \(\epsilon/2\) in the forward direction). The inequality \(r\le r^A_0\) is *a-width* (d). The marked entropy and paired-residue tests in *r-variational* and *r-gap* address this separate comparison; neither follows from (8).

## 7. A width-independent enclosure and the ordered width limit

**PROVED.** For every \(W\ge1\) and \(\ell\ge1024\),
\[
 -\log b_*-\frac{20\varsigma}{m+2}
 \ \le\ r_W(h)\ \le\ -\log b_*+\frac{12\varsigma}{\ell}.                            \tag{15}
\]
The same two endpoints contain \(r_-,r_+,r^A_0\) by *r-enclosure*. The bound is uniform even at an open edge.

⟨1⟩1. Apply the finite-graph part of the proof of *r-upper* (c) to a strip intersected with a square. Both box inputs of that node are on arbitrary finite induced graphs: clipping can remove a straight path, already covered by its missing-path estimate. The two-cut step is an induction over precisely these graphs. It gives the same uniform susceptibility, with \(m\) and \(\theta=-\log b_*-20\varsigma/(m+2)\), in the source-deleted graph. Root averaging and the same cutoff \(4h+\sqrt{2\theta d}\) give the unchanged bound \(C_+(1+\sqrt d)e^{-\theta d}\), with \(C_+\) in *r-upper* (c). For every fixed \(d,W\), the absolute plateau comparison of REPORT21 (12) in the certified range takes this bound to the infinite strip. This proves the left inequality.

⟨1⟩2. On the lower-mass side use the proof of *r-floor* with its parameters \(R_0=\lceil100\sqrt\ell\rceil,\ \alpha_0=\ell^{-2},\ \zeta=e^{-10\ell^{3/2}},\ \Delta=\ell-8\varsigma\). The clipping step matters. Take a rectangle containing columns \([-2R_0,d+2R_0]\) along the whole width; along the chosen row keep the complete axial segment. Distances to it inside this rectangle are Manhattan distances. The number of sites to detune in its \(2R_0\) buffer is at most \(4R_0d+8R_0^2+4R_0\); at most \(2d+4R_0\) sites need deletion in shell \(R_0\). These follow by intersecting the full shells of sizes \(2d+4k\) with the rectangle. Every path from the interior to beyond this shell meets it. Detuned neighborhoods used in shell deletion only lose sites. Their Neumann walk counts still use degree at most four, the single-site coupling norm is at most \(2h\), and the outside resolvent at \(i\zeta\) costs at most \(1/\zeta\). The size test \((4h/\zeta)(4h/\alpha_0)^{R_0-3}\le1\) is *r-floor* step 1. Conditioning on detuning keeps the independent even laws. Thus the loss from the shell probability and one-site integrations is at most the one already budgeted in that step.

⟨1⟩3. Once detached, any bypass between segment sites \(k\) columns apart still needs at least \(k+2\) hops for \(k\ge1\), and a diagonal excursion takes at least two. The absolute sea corrections remain bounded by \((32h^2/\alpha_0)(4h/\alpha_0)^k\) and the imaginary-height norm change by \(2\zeta\), from the same degree bound and detuned inverse bound \(2/\alpha_0\). The chart, cofactor and anchored determinant bounds in *r-floor* step 2 use just these bounds and the intact axial variables. This verifies the geometry for all four factors of *r-floor* (2), with exactly its \(c_-\), including launch at an edge. This follows the clipped argument of REPORT21 §7 steps 2–4 (verified in REVIEW21) with the size inequalities of *r-floor*, rather than the older parameters of REPORT12. At fixed \(d,\zeta\) the squared Green entry passes to the strip by strong convergence of the open-rectangle resolvents (eventual agreement on a finitely supported core, norm bound \(1/\zeta\)). Cauchy–Schwarz in the Laplace transform, *r-floor* step 3, gives the strip Abel floor \(c_-b_*^d e^{-12\varsigma d/\ell}\) at \(\zeta/2\). Use *q-abel* for its positive-height rate and *q-rate* for \(r_W=\inf_{\eta>0} r_W^A(h,\eta)\), to obtain the right inequality of (15).

⟨1⟩4. Here is a sufficient uniformity in \(W\) that would give both ordered limits. At fixed \(0<h\le20/237\), use \(C_s,\beta,c_h,B_h\) from REPORT21 (10)–(12), with \(C_s\) its \(C\) at \(m_0=1\). For distance \(n\), set
\[
 L(n)=\max\{1,\lceil (8/\beta)[(2\log B_h+1)n+\log^+(2C_s/c_h)]\rceil\}.
\]
Center the launch row. For every \(W\ge 2L(n)+1\), REPORT21 (16) and the floor \(c_h B_h^{-2n}\) give \(|Q_{W,n}(\infty)/Q_n-1|\le e^{-n}\). In particular the normalized logs differ by at most \(2e^{-n}/n\). A sufficient *unproved* estimate is
\[
 \sup_{W\ge2L(n)+1}\left|-n^{-1}\log Q_{W,n}(\infty)-r_W(h)\right|\longrightarrow0.      \tag{16}
\]
Indeed all \(r_W\) in the tail \(W\ge2L(n)+1\) would then lie within the left side plus \(2e^{-n}/n\) of the same lattice inverse exponent. This makes the width sequence Cauchy, and its limit differs from the lattice inverse exponent by at most that vanishing error. No width monotonicity is required for this implication.

**REFUTED (a width enclosure plus monotone strip rates suffices abstractly).** This assertion fails even if the exhaustion error is exponentially small.

⟨1⟩5. For any \(a>0,\Delta>0\), use slopes \(s_i\) alternating between \(a\) and \(a+\Delta\) on integer blocks \((N_{j-1},N_j]\), \(N_0=0,\ N_j=2^{2^j}\). Define \(p_n=\exp(-\sum_{i=1}^ns_i)\). Its inverse envelopes are \(a,a+\Delta\): at an endpoint its average slope is within \(\Delta N_{j-1}/N_j\) of that block's slope. Define \(p_{W,n}=p_n\) for \(n\le W\) and \(p_W e^{-a(n-W)}\) otherwise. Every tail decreases, all strip rates equal \(a\), all finite-distance inverse exponents lie in \([a,a+\Delta]\), and \(|p_{W,n}-p_n|\le e^{-aW}\) for all \(W,n\), by exact agreement or by both masses being in \([0,e^{-aW}]\). One can set \([a,a+\Delta]\) equal to the interval in (15). This is an abstract limit counterexample, not a counterexample to width monotonicity for Gaussian strips. The fixed positive width of (15) at each fixed \(h\) leaves the exchange unproved.

## 8. Checks

1. **PROVED (closed form).** The bridge cost uses \(U+4V\le5UV\) at \(U,V\ge1\), the maximum \(4+1/4\) of \(r^2+r^{-2}\) on \([1,2]\), and two opposite signs. The full-interface estimate retains a fraction at least \(1-4/15-1/8=73/120>1/2\) of this interval per landing. The two densities are multiplied *before* selecting the favorable sign.
2. **PROVED (exact deterministic checks).** The script below uses rational Schur complements on two-row rectangles of 4, 6, 8 and 12 columns, checks cancellation of the effective bond and its recovery under a perturbation, and checks the Jacobian of the two resampled potentials on an uncut \(3\times4\) patch by rational differentiation. It also checks the constants \(2048\) and \(73/120\). These are algebra checks on patches, not sampling or an estimate of (8).

       OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch28/check.py

## 9. What failed and what is there instead

- **PROVED.** In (1) independent sides and the two Gaussian signs give a constant price, independent even of the detached shifts. In (4) averaging two actual seam potentials still pays an explicit local price. The effective coupling and both columns of the deleted inverse depend on the same environment. §3 step 4 refutes a uniform lower bound on that coupling.
- **PROVED.** For equal-length copies, §4 removes the energy-matching cost at exponential order. For unequal lengths, a shared interval carrying a fraction of each mass alone gives no overlap lower bound: two nonnegative densities supported on its disjoint halves have zero product integral. This is a measure-theoretic point, not a construction of Gaussian lattice densities. Equal lengths plus two incommensurable logarithmic scales eliminate the need for such an inference.
- **PROVED.** The domain supremum in (9) absorbs the two exterior deletions in (11); (13) is consequently an actual minimum of fixed-energy rates. The marked density has a normalization by the entire eigenvector and lacks this upper-factorization argument. Its proved minimum statement (14) uses shrinking neighborhoods. The scalar-factor deletion behind the chain theorem *u-rate* fails on the plane for the Schur-link reason in *u-obstruction*. No lattice fixed-energy marked supermultiplicativity has been deduced from the chain or strip results.

## 10. What to do next

1. **CONJECTURE (60% subjective, at each fixed \(\ell\ge10^7\)).** The equal-length estimate (8) holds. The next calculation is the right side of (4) under weighting by the two distant endpoint intensities. A lower estimate on a range of transverse ports can be used after maximizing over the port, and only the two size ratios and a square-root log cost are required. The exact single-bond calculation and the compact energy collision bound settle two ingredients of this approach.
2. **CONJECTURE (75% subjective in that range).** The lattice spatial rate exists. **CONJECTURE (50% subjective in that range).** It equals \(r^A_0\). The second question requires control of fixed-height visibility of the real marks even after a joining proof. Formula (16) concerns another possible route to existence; it is stronger than the fixed-\(W\) strip theorem.
3. **CONJECTURE (60% subjective in that range).** The ordered limit of \(r_W\) is the lattice rate. A bound on the width dependence of the length required for a strip's inverse exponent to settle, in the linear-width regime of §7 step 4, would test this. The uniform enclosure (15) alone cannot decide it.

All inputs to the proofs are from the project, in particular the stated node proofs and the repaired strip argument in REVIEW21. No external literature theorem is added here. No disorder sampling was used.
