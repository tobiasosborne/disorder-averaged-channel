# The spatial rate on the Gaussian plane: a sharper enclosure and a conditional coupling scale

## 1. Summary

1. **PROVED.** Fix any \(\ell\ge10^7\). Write \(L=\log\ell\), \(m=\lfloor\ell/40\rfloor\), \(b_*=4Mh\ell\), and set
   \[
   \theta=-\log b_*-\frac{41L}{40(m+2)},\qquad
   \theta_+=-\log b_*+9L/\ell.
   \]
   Then \(\theta\le r_-\le r_+\le r^{\rm A}_0\le\theta_+\). The width is **strictly less than \(50\log\ell/\ell\)**, compared with 232 in `jc-enclosure`. All distances are taken to infinity at the chosen fixed disorder. The finite-distance upper bound is \(Q_d\le C(1+\sqrt d)e^{-\theta d}\), with \(C\) in (3.5).
2. **PROVED.** For the original squares, \(n\ge n_1\) of `sr-window` (d), and \(b=2,3\), the joining ratio is bounded below by (4.1), with exponential factor \(e^{-bn(\theta_+-\theta)}\) and an explicit polynomial prefactor. The extensive cost in this proof is the difference of two one-length exponents. The improved upper bound uses a cut having only three forward exits at the maximal displacement, and a chain estimate retaining the last potential even on the terminal logarithmic tail.
3. **PROVED.** For every exterior in the almost-sure Schur chart of `jc-coupling`, the conditional scale of \(|g|/h\) under resampling its at most three fresh Gaussians is \(A_{\rm rat}\), the ratio of the maximum absolute coefficients of two explicit multiaffine polynomials. Both multiplicative tails about this scale satisfy \(12t^{1/16}\) for \(0<t<1\). This gives a replacement for the matrix-norm term of the entropy estimate and the weighted lower bound (5.4).
4. **PROVED MODULO (5.5).** A single exterior integral involving the conditional scale and the conditional mean and essential supremum of the capped mark suffices for summable joining. It can discard exteriors with poor local control. The required mass bound for this integral is open, including at \(b=2\).
5. **REFUTED.** A density cap exponential in \(n\), even with zero three-site conditional entropy, cannot force a sublinear logarithmic moment of \(K\). On the actual two-dimensional squares and port geometry there are exterior-only tilts with density at most \(64e^n/[h^2\rho(4)]\) and \(\mathbb E\log(1+\|K\|)\ge n\). This tests the proposed inference about tilted Wegner bounds. These constructed tilts are different from the distant-mark tilt.
6. **REFUTED.** Even for the actual capped two-port mark on a full two-row rectangle, a bounded Schur norm permits unbounded conditional fresh-site entropy (§7.1).
7. **REFUTED.** The reverse comparison \(r_+\le\min_I\gamma\) for the *specified* worst quarter moment of `sr-quarter` fails. In fact \(\sup_I\gamma\le\ell/4+19<\theta\le r_-\). A two-row rectangle proves the first inequality.
8. **CONJECTURE (55%, subjective).** The integrated joining estimate with \(U(n)=C(h)\sqrt n\) holds on both scales at each fixed \(\ell\ge10^7\). This report neither proves it nor constructs an event carrying the original plateau that refutes it. Independent review of the new statements is due from a referee of the other model.

## 2. Notation

We use the dictionary in \(\sigma\)-units, \(\widetilde H=\operatorname{diag}(v)-hA\). The potentials are independent standard Gaussians with density \(\rho\) and maximum \(M\). The abbreviation \(Q_d=Q_d(\infty)\) denotes the half-plane plateau, and \(q_n\) is the continuous squared-mark density on the original radius-\(n^2\) open square, from \(o\) to \(x_1\ge n\). Write \(I=[-2,2]\), \(R_I(n,b)=\int_Iq_{bn}/\int_Iq_n^b\). All integrals in energy use Lebesgue measure.

| Local notation | Meaning |
|---|---|
| \(s_0=1-\ell^{-2}\), \(\delta=12\ell^{-3/2}\), \(s=1-\delta\) | Old block exponent, new deficit and new central-energy exponent |
| \(C,B,\vartheta\) | Finite-distance constant here, and the exterior-energy prefactor and exponent of `sr-window` (a) |
| \(A_{\rm rat}, c(P)\) | Conditional coupling scale and coefficient norm in §5. The adjacency is still \(A\). |
| \(W,m_e,H_e\) | Capped mark, its conditional mean and conditional essential supremum at fixed exterior (including energy and row) |
| \(F_n,\gamma\) | Domain supremum and fixed-energy quarter-moment rate, precisely `sr-quarter` (1), (c) |

## 3. A finite-distance upper bound

**Statement.** For \(\ell\ge10^7\) and every integer \(d\ge1\), the finite-square and plane plateaux satisfy (3.5).

⟨1⟩1. **The block and its long paths.** Translate the starting site to zero. Use the sets
\[
 T_j=\{z:\ |z|_\infty\le j,\ |z|_1\le j+1\},\qquad j=m,m+1.
\]
Intersect them with the current finite induced graph. Every neighbour of \(T_m\) belongs to \(T_{m+1}\). An exiting edge starts either at distance at least \(m+1\) in the 1-norm or at one of the four axial tips at distance \(m\). Each tip has only one outgoing edge. At a tip the only possible length-\(m\) path is straight. Deletions can remove this path.

Fix \(E\in I\). For a straight landing use precisely the good event of `jc-enclosure`, step 2.1, on the present graph, and otherwise take the bad event to be everything. Write \(G\) for the resolvent of the inner block. At exponent \(s_0\) we have
\[
 \mathbb E[|G_{0u}|^{s_0};{\rm bad}]\le b_*^m e^{-\ell/300}.
 \tag{3.1}
\]
For an axial tip this is `jc-enclosure` (4) applied to a deterministic clipped square (the ambient graph can be intersected with \(T_m\) first). For the new diagonal parts of the boundary, every path has length at least \(m+1\). For clarity, the estimate before switching exponents there is at most \(4\ell(8e\ell h)^{m+1}\), by the geometric depleted-path sum in step 2.2 of that node at \(1-1/\ell\). Take both exception sets to be the whole probability space. The switch in its step 1 applies to any two sites of this block since \(N\le(2m+1)^2\) and its proof has no endpoint condition. Inserting the displayed long-path sum gives exactly the long-path and additive terms of its (4). This verifies (3.1) also at exits interior to the old square.

Set \(p=s/s_0\). Jensen gives \(\mathbb E[|G_{0u}|^s;{\rm bad}]\le (b_*^m e^{-\ell/300})^p\). Here \(p\ge0.99\), \(1-p\le13\ell^{-3/2}\), and \(0<-\log b_*<\ell\). Consequently the new relative bound is
\[
 b_*^{-m}\mathbb E[|G_{0u}|^s;{\rm bad}]
 \le \exp(13\sqrt\ell/40-0.99\ell/300)\le e^{-\ell/400}.
 \tag{3.2}
\]
The last comparison follows from \(\sqrt\ell\ge3000\).

⟨1⟩2. **The terminal pole on the straight segment.** At a good axial landing use the triangular tridiagonal change of variables of `jc-enclosure`, step 3. Its bounds are on the Jacobian, Gaussian density ratios and \(|\log\Delta_m|\) itself, so the same factor 2 bounds their product with \(|\Delta_m|^s\) for \(0<s<1\). Its image has all \(|w_i|\le\ell\). We keep this cutoff for the last diagonal as well. In the chain chart of `b-upper`, step 6, set \(r_i=\pm e^{y_i}\), \(1\le i\le m\), and \(D=\log(4\ell/h)\). After bounding the first \(m\) Gaussian densities by \(M\), the weight on each sign sheet is \(e^{\delta\sum y_i}\) times
\[
 H(y_m)=\int_{|w|\le\ell}\rho(w)|w-E-h/r_m|^{-s}\,dw .
\]
The prefactor after summing signs by a maximum is \(2(2Mh)^m\), including the triangular comparison. This uses the Jacobian \(h^m|\prod r_i|\) and the endpoint cofactor \(|\prod r_i|^{-1}|w-E-h/r_m|^{-1}\). Splitting the scalar integral at distance one gives \(H\le1+2M/\delta\le\delta^{-1}\). For \(y_m<-D\) we have \(|h/r_m|>4\ell\), hence \(|w-E-h/r_m|\ge |h/r_m|/2\). In particular
\[
 \int_{-\infty}^{-D}e^{\delta y}H(y)\,dy
 \le(2/h)^s e^{-D}\le1.
\]
The cancellation \(s+\delta=1\) is the reason to keep the last diagonal in this calculation.

⟨1⟩3. **Integration of all the ratios.** Put \(g_f=\int_{-D}^D e^{\delta y}dy=2D\sinh(\delta D)/(\delta D)\). The constraints \(|r_i+1/r_{i-1}|\le2\ell/h\) (no reciprocal for \(i=1\)) yield the disjoint reciprocal pairs of `b-upper`, step 7. Specifically, a nonterminal escape below \(-D\) must pair with the next positive log, and an escape above \(D\) with the preceding negative log. The two magnitudes in inverse/direct order differ by at most \(2\ell/h\), both exceed \(2\ell/h\), and their ratio is in \([1/2,2]\). For either escape the integral in the two logarithms is at most 16: the log-area estimate in that step is independent of the exponent, and the weight is at most \(2^\delta\le2\). The signs of the paired logs enforce disjointness. If the last log is paired, use \(H\le\delta^{-1}\). If it is free, its central part plus tail costs at most \(\delta^{-1}g_f+1\) by step 2. Dropping all other constraints on free coordinates and summing over at most \(\binom{m}{j}\) choices for \(j\) pair starts gives the following good-axial bound relative to \(b_*^m\):
\[
 2\delta^{-1}(1+\delta/g_f)
 \left[\frac{g_f}{2\ell}(1+16/g_f^2)\right]^m
 <3.9\,\delta^{-1}\ell^{1/40}.
 \tag{3.3}
\]
Indeed \((2k+1)!\ge6^k k!\) by induction, so \(\sinh x/x\le e^{x^2/6}\). Here \(D/\ell\le1.000002\) since \(\log(4\ell)/\ell\) decreases, and \(g_f\ge2\ell\). The log of the bracket is at most
\[
 [L+\log4+24(1.000002)^2+4/\ell]/\ell\le(L+26)/\ell .
\]
Now \(m\le\ell/40\), \(1+\delta/g_f<1.001\) and \(2.002e^{26/40}<3.9\). In particular the sum of the inner-block moments over **all first exit edges** is at most \(16\delta^{-1}\ell^{1/40}b_*^m\). Four good contributions cost at most 15.6 in those units. The bad contributions cost at most \(4(2m+1)^2e^{-\ell/400}<0.4\) even before division by \(\delta^{-1}\ell^{1/40}\). The last inequality follows from \(2\log\ell+1<\ell/400\) on this range.

⟨1⟩4. **Counting exits at their actual horizontal displacement.** Use the signed weight \(e^{\theta(y_1-x_1)}\) from a source \(x\), multiplying exactly across a cut. We have \(\theta>\ell/2\), since \(\log(4M\ell)\le L+1\), \(41L/[40(m+2)]<41L/\ell\), and \((L+1+41L/\ell)/\ell<1/2\) for \(\ell\ge10^7\). On the second exit cut, the maximal displacement from the source is \(m+2\). Only the three rightward edges from \((m+1,y)\), \(|y|\le1\), can attain it. There are at most \(4(2m+3)^2\) other edges, each losing a factor at least \(e^{-\theta}\). Thus the weighted second-edge count is at most \(4e^{\theta(m+2)}\), since \(4(2m+3)^2e^{-\ell/2}<1\). This bound is uniform under clipping. The signed weight suffices for a half-plane.

⟨1⟩5. **Contraction on every finite induced graph.** For an endpoint outside the outer block the two resolvent identities of `b-upper` (b) apply to these nested cuts: the summands are \(h^2G^{\rm in}_{xu}G^\Omega_{u'w}G^{\rm out}_{w'y}\), with \(u',w\) in the intermediate layer and the outer inverse on the complement of the second block. At the two middle sites condition on their difference and average the common Gaussian mean. The two real Schur eigenvalues cost at most \(2(1+2\sqrt2 M/\delta)\le2.4/\delta\) by subadditivity, since the mean density is bounded by \(\sqrt2M\). At coincident sites one pole costs less. The same unconditional bound applies to each local entry. The outer and inner factors use disjoint independent variables after this uniform integration. Subadditivity of the \(s\)-power, steps 3–4, and the exact signed weight then bound the coefficient of the outer weighted susceptibility by
\[
 16\delta^{-1}\ell^{1/40}\cdot 4\cdot
 \frac{2.4h^{2s}}{\delta b_*^2}
 (b_*e^\theta)^{m+2}
 \le \frac{64}{144}\ell^{1+1/40}(b_*e^\theta)^{m+2}=4/9 .
 \tag{3.4}
\]
Here \(2.4h^{2s}/b_*^2=(2.4\pi/8)e^{24/\sqrt\ell}\ell^{-2}<\ell^{-2}\). The local terms have sum at most \((2.4/\delta)(2m+3)^2e^{\theta(m+1)}\). Induction on the number of sites therefore bounds \(\sum_y e^{\theta(y_1-x_1)}\mathbb E|G^\Omega_{xy}|^s\) by \(H_*=(4.8/\delta)(2m+3)^2e^{\theta(m+1)}\) on \(I\).

⟨1⟩6. **Integrate the central and exterior energies.** In the deleted-source expression of `b-inputs` (b) use the susceptibility just proved from each of the at most four neighbours. The half-plane density on \(I\) is bounded by \(4Mh^se^\theta H_*e^{-\theta d}\). For \(|E|>2\) use the already integrated `sr-window` (a), whose exponent \(\vartheta=-\log b_*+20L/\ell\) exceeds \(\theta\). In particular there is no need to change the fractional exponent at exterior energies. Explicitly put \(j=\lfloor\ell/(100L)\rfloor\),
\[
 B=2+8Mh^{s_0}\,[16\ell^2(2j+3)^2 e^{\vartheta(j+1)}] e^\vartheta(4h+\sqrt{2\vartheta}),
 \quad C=16Mh^s e^\theta H_*+B .
\]
The four-unit integration interval and the exterior bound give
\[
 Q_d\le C(1+\sqrt d)e^{-\theta d}. \tag{3.5}
\]
This holds first on every finite open square. For fixed \(d\), the error in `b-inputs` (c) tends to zero as the square radius tends to infinity: use its cutoff \(4h+\sqrt{\text{radius}}\), so the first term decays exponentially and the other is a polynomial times a decaying geometric power. This proves (3.5) on the plane.

## 4. The enclosure and its joining consequence

**Statement.** Items 1–2 hold with the same \(c_-\) as in `r-floor` (1) and \(v_n=1+2M(2n^2+1)\). In particular
\[
 R_I(n,b)\ge
 \frac{c_-e^{-bn(\theta_+-\theta)}}
 {1024(bn)^2 v_n^{b-1} C^b(1+\sqrt n)^b}. \tag{4.1}
\]

⟨1⟩1. **The right endpoint from the unrounded Abel floor.** The proof of `r-floor`, step 4, bounds the loss in the logarithm of its per-step base relative to \(b_*\) by
\[
 647\ell^{-3/2}-\log(1-8L/\ell)-\log(1-1/\ell)+1/\ell.
\]
Here the final \(1/\ell\) bounds its four shell, height and minor errors together. For \(\ell\ge10^7\), \(8L/\ell<1/50000\), and \(-\log(1-z)\le z/(1-z)\). Thus the loss times \(\ell\) is at most \(8.01 L+647/3000+1.01+1<9L\) since \(L>16\). The original first inequality of `r-floor` (2) gives \(Q^{\rm A}_d(\eta)\ge c_-e^{-\theta_+d}\) at its unchanged \(\eta=e^{-10\ell^{3/2}}/2\). Apply the existence at this width in `a-abel-rate` (d), then the ordering in `a-width` and (3.5). This gives \(\theta\le r_-\le r_+\le r^{\rm A}_0\le\theta_+\). Since \(m+2>\ell/40\), the width is strictly less than \((41+9)L/\ell\).

⟨1⟩2. **Locate the linear loss.** The plateau comparison of `y-certified` (c,d) used in `jc-window`, step 2 of (a), gives \(Q_{bn}\ge c_-e^{-\theta_+bn}/[128(bn)^2]\). For \(n\ge n_1\), `sr-window` (d,e) gives \(R_I(n,b)\ge Q_{bn}/(8v_n^{b-1}Q_n^b)\). Insert this floor at \(bn\) and (3.5) at \(n\). Their ratio gives precisely (4.1). All multiplicative costs outside the exponential are polynomial in \(n\) at fixed \(h\) (constants may depend on \(h\)). There is no sum over seam rows in this calculation. Taking the logarithmic cost supplied by (4.1) in `jc-criterion` (1) makes its dyadic series diverge, even after the narrower enclosure.

## 5. The conditional scale under three-site resampling

**Statement.** Use the doubly deleted graph and the further deletion of \(k\le3\) neighbours from `jc-coupling`. Here the row, energy and the whole remaining exterior are conditioned on. Let \(X=\operatorname{diag}(v_{N_1})-K\), and let \(\beta_0\) be the reduced second-port source of that node, step 1. Put
\[
 P=\det(X+\beta_0\mathbf 1^T),\qquad D_p=\det X,\qquad
 A_{\rm rat}=c(P)/c(D_p),
\]
where \(c\) is the largest absolute monomial coefficient in the fresh variables. Both coefficient norms are positive because both polynomials are monic multiaffine. The empty case uses two unit polynomials. Write \(\mathbb P_e,\mathbb E_e\) for the conditional Gaussian law and expectation. At almost every exterior,
\[
 \mathbb P_e(|g|/h\le t A_{\rm rat})\le12t^{1/16},\qquad
 \mathbb P_e(|g|/h\ge A_{\rm rat}/t)\le12t^{1/16}\quad(0<t<1).
 \tag{5.1}
\]
In particular a large common factor in the two coefficient norms cancels. All claims in this section concern the joint uncut graph.

⟨1⟩1. **A centred comparison for affine Gaussian functions.** For \(p_0=1/8\), \(V\) standard Gaussian, and real \(a,b\) with \(\max(|a|,|b|)>0\),
\[
 \mathbb E|aV+b|^{-p_0}\le4\max(|a|,|b|)^{-p_0}.
\]
If \(|a|\ge|b|\), factor out \(a\) and split the integral at distance one from the pole, giving \(1+2M/(1-p_0)<2\). For \(0<|a|<|b|\) set \(z=|b/a|>1\) and multiply the expectation by \(|b|^{p_0}\). At distance at least \(z/2\) from the pole the integrand is at most \(2^{p_0}\). At smaller distance the density is at most \(Me^{-z^2/8}\), and integration of the power gives at most \(2M z e^{-z^2/8}/(1-p_0)\). Its maximum is less than 2 since \(ze^{-z^2/8}\le2e^{-1/2}\). Constant functions satisfy the bound directly.

⟨1⟩2. **Uniform normalised polynomial moments.** For any nonzero multiaffine \(P_1\) in \(k\le3\) independent standard Gaussians,
\[
 \mathbb E|P_1/c(P_1)|^{-1/8}\le4^k,\qquad
 \mathbb E|P_1/c(P_1)|^{1/8}\le 2 .
\]
Follow a monomial of maximum coefficient in a fixed order of the variables. At each step write the current polynomial as \(aV+b\) and integrate in \(V\). The preceding bound is at most four times the negative power of whichever coefficient polynomial (\(a\) or \(b\)) retains that monomial after removal of the variable. This polynomial is nonzero almost surely: a nonzero polynomial has a null zero set under independent Gaussians by induction and Fubini. Iteration terminates at the selected coefficient. For the positive power the square norm squared is the sum of squared coefficients because the square-free monomials are orthonormal. Jensen thus gives an upper bound \((2^k)^{1/16}<2\).

⟨1⟩3. **Two tails, and the entropy version.** The rank-one determinant identity of `jc-coupling`, step 1, says \(g/h=P/D_p\). By Cauchy–Schwarz and step 2, both conditional moments of order \(+1/16\) and \(-1/16\) of \(|g|/(h A_{\rm rat})\) are at most \(\sqrt{2\cdot64}<12\). Markov gives (5.1). In particular, with \(D_{\rm loc}\) defined exactly as in that node, any absolutely continuous changed law satisfies
\[
 \mathbb E_\mu\log^+(h/|g|)
 \le 16D_{\rm loc}+16\log13+
       \mathbb E_\mu\log^+(1/A_{\rm rat}).
 \tag{5.2}
\]
Indeed, split the positive logarithm into the two scale factors, apply conditional Jensen to the logarithm of \(\max(1,hA_{\rm rat}/|g|)^{1/16}\) divided by the conditional density of the tilt, and average. Its untilted conditional expectation is at most 13. Truncation permits an infinite right side. Formula (5.2) replaces the norm penalty by a ratio sensitive to the numerator. For example, on a bridge with no alternative route \(g=h\), the two coefficient lists coincide, even in the presence of a pole of \(K\).

⟨1⟩4. **A mark-weighted criterion without a global entropy estimate.** At \(b=2,3\), use the exact row law and the mark of `jc-coupling` (c):
\[
 W=\rho(\varpi_1)\rho(\varpi_2)
 \frac{|p_a|^2}{\|p\|^2}\frac{\|1_S z\|^2}{\|z\|^2}
 \mathbf 1_{\{|g|\le n^{\alpha/2}\}},\quad
 m_e=\mathbb E_e W,\quad H_e=\operatorname*{ess\,sup}_e W.
 \tag{5.3}
\]
The essential supremum is only over the fresh potentials. Thus \(0\le m_e\le H_e\le M^2\). If \(m_e>0\), choose \(t=(m_e/(24H_e))^{16}\) in (5.1). The small-coupling event can then carry at most \(H_e\cdot12t^{1/16}=m_e/2\) of the conditional mark. On its complement \(|g|\ge ht A_{\rm rat}\). This yields
\[
 \mathbb E_e[W|g|]\ \ge\
 \frac{h}{2\cdot24^{16}}\,m_e A_{\rm rat}(m_e/H_e)^{16}. \tag{5.4}
\]
Set the right side to zero when \(m_e=0\). Integrate its last three factors against exterior Gaussians, uniform seam row and Lebesgue energy on \(I\), writing their joint exterior measure as \(d\lambda\). Suppose for some \(0\le\alpha<1,\ A_1\ge0,\ n_*\ge n_0\) of `sr-window`, both \(b\)'s and every \(n\ge n_*\) one has
\[
 \int m_e A_{\rm rat}(m_e/H_e)^{16}\,d\lambda
      \ \ge e^{-A_1n^\alpha}\int_I q_n^b . \tag{5.5}
\]
Then the integral lower estimate of `jc-coupling`, proof step 7 (before introducing the tilt), gives
\[
 R_I(n,b)\ge
 \frac{h}{160\cdot16^4\cdot24^{16}}e^{-(A_1+17/8)n^\alpha}.
\]
The derivation uses the cap only for \(e^{-17g^2/8}\), and (5.4) for the single factor \(|g|\). This meets `jc-criterion` (a,b), since the prefactor costs a fixed additive constant in the logarithm. Conditional relative entropy can also be bounded by \(\log(H_e/m_e)\) wherever \(m_e>0\), by integrating \(\log(W/m_e)\) against \(W/m_e\). Estimate (5.4) keeps the averaging outside the loss and can use only a portion of the exterior mass. No lower bound (5.5) is assumed elsewhere in the report.

## 6. What a density cap permits on the actual squares

**Statement.** For either scale \(b=2,3\), all \(n\ge1\), every seam row of `jc-coupling` (c), and every \(E\in I\), the ordinary exterior law satisfies
\[
 \mathbb P(\log(1+\|K\|)\ge n)\ \ge\ h^2\rho(4)e^{-n}/64 .
 \tag{6.1}
\]
Consequently the density cap in summary item 5 permits linear growth, even with no change at all in the conditional fresh-site law.

⟨1⟩1. **Expose one exterior pole.** With \(e_1=(1,0)\), choose \(i=u_1-e_1\in N_1\) and \(x=i-e_1\in\mathsf F_0\). Both sites exist even at the outermost seam row and at \(bn=2\), by the radius \((bn)^2\). Let \(R=\mathsf F_0\setminus\{x\}\), \(G_R=(\widetilde H_R-E)^{-1}\), and let \(c,d'\) be the vectors of hopping entries from \(i,x\), respectively, into \(R\). In particular each has at most four entries of modulus \(h\). The Schur complement at \(x\) gives
\[
 K_{ii}=k_0+\frac{\beta^2}{v_x-\xi_x},\quad
 k_0=E+c^TG_R c,\quad \xi_x=E+{d'}^T G_R d',\quad
 \beta=-h-{d'}^TG_R c.
\]
This follows by completing the square in the inverse quadratic form of the column from \(i\), whose direct component at \(x\) is \(-h\).

⟨1⟩2. **Control the residue with probability at least one half.** Let all entries of \(G_R\) on the union of the two vector supports be at most \(1/(32h)\) in modulus. There are at most 64 entries. Each has half-moment at most 7, by the one- or two-site scalar-mean proof in §3 step 5 at exponent one half (the distinct-site bound is \(2(1+4\sqrt2M)<7\)). Markov and the union bound show the excluded probability is at most \(448\sqrt{32h}<1/2\) on our range. On the retained event each bilinear correction has modulus at most \(16h^2/(32h)=h/2\). Hence \(|k_0|,|\xi_x|\le3\) and \(|\beta|\ge h/2\), uniformly in the size of the square.

⟨1⟩3. **Conditioning costs only one power of the pole distance.** Given the variables on \(R\) in step 2, require
\[
 h^2e^{-n}/32\le v_x-\xi_x\le h^2e^{-n}/16 .
\]
The interval lies in \([-4,4]\), and has conditional Gaussian probability at least \(h^2\rho(4)e^{-n}/32\). Now \(K_{ii}\ge4e^n-3\ge e^n\). Multiplication by the retained probability proves (6.1). Condition on the event in (6.1), at each fixed exterior parameter \((E,\text{row})\), leaving the measure on these parameters unchanged (use uniform energy if a base probability is desired). The density on potentials is bounded by the reciprocal of the right side of (6.1). The event depends only on \(\mathsf F_0\), whence \(D_{\rm loc}=0\), while the tilted log moment is at least \(n\).

⟨1⟩4. **The density bound for the actual tilt must involve its own normalisation.** Relative to uniform energy, uniform row and Gaussian potentials the density of the actual capped tilt is \(4W/Z\le4M^2/Z\). The linear-loss bound (4.1) controls the *joined mass*; `sr-resampling` lower bounds that mass by a multiple of a coupling-weighted marked mass. These inequalities in this direction supply no lower bound for \(Z\). Even granting \(Z\ge e^{-An^\alpha}\int_Iq_n^b\), one obtains only an exponential-in-\(n\) uniform density control by this argument: by `sr-window` (e) and §4,
\[
 4M^2/Z\le
 4M^2\,4^{2b-1}(128n^2/c_-)^b e^{bn\theta_+ +An^\alpha}
 \quad(n\ge n_1).
\]
The construction above proves that an estimate based solely on a cap of this order and an untilted Wegner tail cannot imply the proposed sublinear bound. It gives no lower bound on the weight of the pole event under the actual marked law.

## 7. A strict separation from the quarter-moment rate

**Statement.** For \(\ell\ge10^7\), \(\sup_{E\in I}\gamma(E)\le\ell/4+19<r_-\). In particular the proposed reverse bound with \(\min_I\gamma\) is false.

⟨1⟩1. **An allowed two-dimensional test domain.** For every \(n\ge1\), use a two-row rectangle of \(n+1\) columns and its bottom endpoints. Require each potential to be in \([E+1,E+2]\). For \(E\in I\) each interval is contained in \([-4,4]\), so the probability is at least \(\rho(4)^{2(n+1)}\). On this event the bare diagonal detunings lie in \([1,2]\), and the inverse has a convergent nonnegative Neumann series since \(4h<1\). The horizontal bottom path gives an entry at least \(h^n/2^{n+1}\). Thus the supremum defining \(F_n(E)\) in `sr-quarter` satisfies
\[
 F_n(E)\ge \rho(4)^{2(n+1)}\,2^{-(n+1)/4} h^{n/4}.
\]
This floor uses detunings of order one independent of \(h\), in contrast to detunings of order \(h\) used for a different finite-band floor in that node.

⟨1⟩2. **Compare the rates.** Take normalised logarithms and use the limit in `sr-quarter` (c). Then \(\gamma(E)\le\ell/4+16+\log(2\pi)+(\log2)/4<\ell/4+19\), uniformly on \(I\). Sections 3–4 give \(r_-\ge\theta>\ell/2>\ell/4+19\) (the bound on \(r_-\) follows from (3.5)). Hence even the largest value on the band cannot give the proposed reverse inequality. This is a counterexample to identifying this particular finite-domain supremum rate with the plane rate. No comparison of the strip event's probability with the plane plateau is needed for this refutation.

## 7.1. The actual conditional mark can concentrate with bounded Schur norm

**REFUTED.** On finite open rectangles there is no locally bounded function of \(\|K\|\) alone controlling the conditional entropy of the capped two-port mark uniformly in the exterior, even for one fresh Gaussian and fixed \(0<h\le1/8\). The cap is \(|g|\le1\). This is a local counterexample with the actual two Gaussian Schur densities and both normalised intensity factors. It concerns a fixed two-dimensional rectangle and makes no large-distance assertion.

⟨1⟩1. **An exterior with bounded \(K\).** Use the six-site rectangle \(\{0,1,2\}\times\{0,1\}\), at \(E=0\), and the bottom ports in columns 0 and 1. The only fresh neighbour of the first port is the upper-left site \(x\), also our source \(a\). The detector \(S\) is the entire last column. Denote the other sites in the deleted graph by \(y=(1,1),\ t'=(2,1),\ z'=(2,0)\), in that order. On these three exterior sites take the diagonals
\[
 1+h^2/u^2,\qquad u^2+h^2 u,\qquad 1/u
\]
with \(u\ge16/h^4\). Successive elimination from \(z'\) gives pivots \(1/u,u^2,1\); the inverse \(G_0\) of this exterior has entries
\[
 (G_0)_{yy}=1,\quad G_0 e_y=(1,h/u^2,h^2/u)^T,\quad
 (G_0)_{z'z'}=u+h^2+h^4/u^2.
\]
These follow by back substitution, or by the product of the triangular inverse factors. Thus \(K=h^2\) throughout. Put \(b'=h^2(1+h^2/u)\), \(s'=h^2(e_y+e_{z'})^TG_0(e_y+e_{z'})\). Then \(h^2\le b'\le2h^2\) and \(s'\ge h^2u\). If \(v\) is the remaining Gaussian, write \(l=b'/(v-h^2)\). Eliminating the exterior shows that the port shifts are \(h^2l/b'\) and \(s'+b'l\), and \(g=h(1+l)\). Indeed the first deleted response is \((hl/b')(1,hG_0e_y)\) and the second is \((l,\ hG_0(e_y+e_{z'})+hlG_0 e_y)\), with \(x\) first. The cap therefore imposes \(l\in[l_0,l_0+2/h]\), \(l_0=-1-1/h\).

⟨1⟩2. **The mark has a one-sided concentration parameter.** Set \(d'=b'(s'+b'l_0)\ge h^4u/2\), using \(|b'l_0|\le4h\). After taking the positive constant \(\rho(s'+b'l_0)\) out of the mark, its second density contributes
\[
 \exp[-d'(l-l_0)-(b')^2(l-l_0)^2/2].
\]
On \([l_0,l_0+1/d']\) this factor is at least \(e^{-2}\), and \(1/h\le |l|\le2/h\). The first density is at least \(\rho(2/h)\). The normalised first response intensity at \(a=x\) equals \([1+(b'/(hl))^2+h^2\|G_0e_y\|^2]^{-1}\ge1/2\), since \(\|G_0e_y\|\le2\). For the second response the coordinates outside \(S\) have total squared norm at most \(1+4/h^2+9\): the nonzero ones are the second port, \(x\), and \(y\) with modulus at most \(h(1+h^2/u+|l|)\le3\). The \(z'\) coordinate is at least \(hu-2h^2/u\ge hu/2\). Its square exceeds \(1+4/h^2+9\), giving the second normalised intensity at least \(1/2\). Finally the original Gaussian mass per unit \(l\) is \(\rho(h^2+b'/l)b'/l^2\ge\rho(2)h^4/4\) there. Thus the conditional mean of the mark divided by \(\rho(s'+b'l_0)\) is at least \(a_h/d'\), where
\[
 a_h=e^{-2}\rho(2)\rho(2/h)h^4/16 .
\]

⟨1⟩3. **Divergent conditional relative entropy.** Choose
\[
 d'\ge d'_0=\max\{256,4[\log(4M/a_h)]^2\},
\]
which holds for \(u\ge\max(16/h^4,2d'_0/h^4)\). Under the normalised conditional mark the probability of \(l\ge l_0+1/\sqrt{d'}\) is at most \(Md'e^{-\sqrt{d'}}/a_h\le1/4\), by step 2 and \(\log d'\le\sqrt{d'}/2\). Thus the interval from \(l_0\) to \(l_0+1/\sqrt{d'}\) has tilted probability at least \(3/4\). In the original Gaussian law it has probability at most \(2Mh^4/\sqrt{d'}\le1/\sqrt{d'}\) by the Jacobian on that interval. Coarse graining to this event and its complement lower bounds relative entropy by \(p\log(1/q)-\log2\) when the event probabilities are \(p,q\) (apply Jensen on the two parts). In particular the conditional entropy is at least \(\tfrac14\log d'-\log2\). For a quantitative positive-probability version, take any \(u\ge\max(16/h^4,8d''_0/h^4)\) and the open exterior set
\[
 1/2<(G_0)_{yy}<2,\quad \|G_0e_y\|<2,\quad
 h^2/2<b'<2h^2,\quad |(G_0)_{zy}|<1,\quad (G_0)_{zz}>u/2
\]
(where the subscript \(z\) here denotes \(z'\) and \(b'=h^2[(G_0)_{yy}+(G_0)_{yz}]\)). It contains the explicit centre of step 1. In this set use the actual \(K=h^2(G_0)_{yy}\) and \(s'=h^2(e_y+e_{z'})^TG_0(e_y+e_{z'})\). Then \(l=b'/(v-K)\), the shift and response formulas of step 1 persist by the same block inversion, \(s'\ge h^2u/3\), and \(d'\ge h^4u/8\) because \(u\ge 48/h\). On the near interval \(|h^2l/b'|\le4/h\), \(|K+b'/l|\le2\), and the Jacobian is at least \(h^4/8\). The first intensity bound still holds. The second response at \(y\) has modulus at most \(h(3+2/h)<3\); at \(z'\) it has modulus at least \(hu/2-h-2\ge hu/3\), so the second intensity bound holds as well. Hence the lower mean bound of step 2 holds with \(a'_h=e^{-2}\rho(2)\rho(4/h)h^4/32\) in place of \(a_h\). Put \(d''_0=\max\{256,4[\log(4M/a'_h)]^2\}\). The base probability upper bound for the near interval uses only \(b'\le2h^2\) and is unchanged. The same two-part entropy calculation gives at least \(\tfrac14\log(h^4u/8)-\log2\) throughout this explicit open set, with \(h^2/2<\|K\|<2h^2\). Its total marked mass after averaging over exteriors is a separate issue. The large shift of the *second* port, inside its Gaussian density, is essential here.

## 8. Checks

The deterministic script is `theory/large_t/scratch36/check.py`. From the project root run

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch36/check.py
```

It checks the constants in (3.2)–(3.4) by rational inequalities, enumerates both clipped cuts at small radii as a geometry check, and verifies the six-site Schur formulas symbolically. The geometric and Schur arguments above apply at their stated ranges independently of these checks. No disorder sampling or external literature was used.

## 9. What failed and what is there instead

- The rank-three update makes the *resolvent entries* rational. The weight also evaluates Gaussian densities at rational Schur shifts and cuts off the coupling. Section 7.1 shows why the proposed uniform bound for its conditional logarithmic oscillation encounters an unbounded cost even when the first-port Schur matrix is constant. Section 5 measures both the relative sizes of the determinant coefficients and the concentration of the actual capped weight.
- Section 6 tests the opposite issue, the logarithmic Schur norm under an exterior tilt. A generic entropy or Hölder argument based on the density cap allows a pole costing only order \(e^{-n}\) under the original disorder. Neither this tilt nor the rectangle of §7.1 shows a linear joining loss on a set carrying the original square's plateau.
- Reducing the number of comparable forward exits per block does improve the finite-volume contraction, as (3.4) shows. The \(n\)-linear loss in (4.1) comes later, when the lower floor at \(bn\) is compared with the upper bound at \(n\). Subdivision of the seam or iteration of this *same* ratio bound supplies no comparison with a common per-step exponent.
- The one-directional eigenfunction-correlator bound cannot close the reverse quarter-moment comparison: the rates are strictly separated by §7. The transfer argument at positive Abel width (`a-abel-rate`) still needs the real-mark visibility estimate of `y-certified` (d4) to identify its zero-width rate with the plateau rate. Likewise the shared-vertex identity of `jc-column` does not apply to a separating column with several reconstructed directions.

## 10. What to do next

First test (5.5) on doubling, retaining the mass in exterior strata where the ratio of coefficient norms stays of order one. Compare the conditional mean with a high conditional quantile of the weight: (5.4) only needs a set carrying at least half the conditional mark on which a bounded envelope applies. My subjective odds are 35% that this route gives a summable loss at doubling and 55% that square-root joining itself holds on both scales. The current proof of (4.1) and the two local obstructions leave that question open.
