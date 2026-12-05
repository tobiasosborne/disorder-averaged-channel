# Joining at a Gaussian column and a narrower spatial-rate enclosure

## 1. Summary

1. **PROVED.** At every fixed \(\ell\ge10^7\), set \(m=\lfloor\ell/40\rfloor\), \(b_*=4Mh\ell\) and \(\theta=-\log b_*-(11/2)\log\ell/(m+2)\). Then
   \[
   \theta\le r_-\le r_+\le r^{\mathrm A}_0\le-\log b_*+12\log\ell/\ell .
   \]
   The width is **less than \(232\log\ell/\ell\)**. The change to the real-energy block estimate is to allow a sea-product prefactor \(e^{24\ell/25}\), use a shear error \(h^{1/2}\), and count the four straight exits separately. Section 3 gives the uniform finite-distance prefactor. Consequently the requested integrated ratio has a lower bound with explicit *linear* log loss and a polynomial prefactor, (3.4). For the explicit distance threshold in §3.1, restricting both integrals to \(J_h=[-100\sqrt{\log\ell/\ell},100\sqrt{\log\ell/\ell}]\) costs at most a factor of two.
2. **PROVED.** On any finite induced square-lattice graph with adjacent ports, \(0<h\le1, |E|\le2\), the effective coupling of `sr-resampling` obeys \(\mathbb P(|g|\le h t)\le100t^{1/16}\) for every \(t>0\), uniformly in the size and port positions. Only three fresh Gaussian variables enter the monic polynomial estimate. This probability uses the original law. For the marked law, (4.2) isolates a three-site conditional entropy, and the lattice rate follows modulo the truncated overlap and entropy estimates (4.3).
3. **REFUTED.** A positive lower probability for even one row to have \(|g|>\epsilon\), uniform conditional on the slabs after resampling two entire seam columns, fails on two-row rectangles of every length \(2n\), \(n\ge2\). For every \(h>0,E\in\mathbb R,\epsilon,p>0\) there are positive-probability open sets of exterior potentials on which this probability is less than \(p\), also under either row's product tilt by the two **detached distant endpoint marks at that same energy**. Section 5 gives the size of the open sets. Both rows cancel simultaneously for all seam potentials at the central exterior configuration. This tests a conditional mechanism only.
4. **PROVED.** For a genuine separating Gaussian column of height \(k\) in any finite open rectangle, (6.1) integrates its mean exactly, leaving \(k\) nonnegative terms and independent deleted left and right environments before evaluation. For a single shared vertex on two bipartite pieces, at \(E=0\) the annealed joined mark is at least \(M^{-1}\) times the product of the two detached marks. For a diagonal chain of congruent open squares sharing successive corners, this gives an exactly supermultiplicative energy-zero squared mark after division by \(M\), with the rate and bounds in §6 step 4.
5. **PROVED MODULO the summable integrated joining estimate (7.1).** The lattice spatial rate exists if the loss on doubling and tripling is summable along geometric scales as in §7, on either \(I\) or \(J_h\) (allow an additive \(\log2\) in the cost for the latter). A cost \(C n^\alpha\), \(0\le\alpha<1\), suffices with the explicit error (7.2). For the group-minorant proof on strips, already its word length is at least \(2W+1\), and its displayed joining constant costs at least \(4W\log2+\log(4W)\) in the logarithm.
6. **CONJECTURE (60%, subjective).** The original estimate (8) of REPORT28 holds on the Gaussian plane for each fixed \(\ell\ge10^7\). The enclosure and the column identities do not decide it. No numerical sampling or external literature inputs.

## 2. Notation

Energies are in \(\sigma\)-units. The operator is \(\widetilde H=\operatorname{diag}(v)-hA\), with iid standard Gaussian entries of density \(\rho\) and supremum \(M\). The dictionary's half-plane plateau is abbreviated \(Q_n=Q_n(\infty)\). We use \(q_n\) for the continuous squared-mark density in the original open square of radius \(n^2\), launch at the origin and detector \(x_1\ge n\), and \(I=[-2,2]\). All logarithms are natural. Bounds for finite graphs keep all original internal bonds unless the geometry is explicitly specified.

| Local notation | Relation to the dictionary |
|---|---|
| \(b_*\), \(L_n=-\log Q_n\) | The dictionary's strong-disorder base and the log plateau of `sr-criterion` |
| \(m,s=1-\ell^{-2},s'=1-\ell^{-1}, C_s=4\ell^2\) | Block parameters in §3. Here \(s'\) is the auxiliary exponent, distinct from the quarter exponent of `sr-quarter`. |
| \(B_i=hA_{D,u_i},g=h+B_1^TG_DB_2\) | The adjacent-port data of `sr-resampling` at fixed energy, \(D=\Gamma\setminus\{u_1,u_2\}\) |
| \(q^\Gamma_{a\to S}\) | Density of the expectation of \(\sum_j|\psi_j(a)|^2\|1_S\psi_j\|^2\delta_{E_j}\) for normalized eigenvectors |

New statements have proofs here and await independent review. The node references below use the accepted/checked results and, where parameters change, explicitly identified steps of their proofs.

## 3. Wider contracting blocks

**Statement.** Use the parameters of item 1, set \(j_1=\lfloor\ell/(100\log\ell)\rfloor\),
\[
 H_* =4C_s(2m+3)^2e^{\theta(m+1)},\quad
 C_* =2+8Mh^s H_* e^\theta(4h+\sqrt{2\theta}).
\]
For every \(d\ge1\), \(Q_d\le C_*(1+\sqrt d)e^{-\theta d}\) in finite open squares and on the plane. In particular item 1 holds.

⟨1⟩1. **The exponent switch at the longer radius.** The proof of `r-switch` (1) gives at \(j=m\) the same multiplier \(100\ell^2 e^{16(m+1)}\) and additive error \(\ell^{14}e^{-2\ell(m+1)}\). We use its proof because the stated radius stops at \(\ell/1024\). In its notation \(D_*=\ell(m+1)\le\ell^2/16\), \(N\le(2m+1)^2\le\ell^2\), \(K=e^{-4D_*}\), \(u=K^4\). The mean-disintegration and gap bound (steps 1–2) require only \(N\le\ell^2\) and \(4h<\ell\). In steps 3–4 the separated intervals use \(8K^2<1\) and \(3Nu(\ell+3u)<\log2\), both following from \(D_*\ge\ell\). The pole comparison costs \(u^{s'-s}\le e^{16(m+1)}\). In step 5 the two Gaussian tail errors have exponents at most \(-\ell^2/4\le-2D_*\), and the other errors have exponents \(-4D_*,-3D_*\). Their polynomial prefactors sum to at most \(\ell^{14}\) as in that step. This exhausts the length conditions of the switch.

⟨1⟩2. **Exceptions at \(|E|\le2\).** In a clipped square about the source, a geometric boundary landing has at most one path of length \(m\), along an axis. All other paths have length at least \(m+1\). For a straight path, keep the good event of `r-upper` step 1 with the sea prefactor changed from \(e^{\ell/8}\) to \(e^{24\ell/25}\). Thus the segment square sum is at most \(1024(m+1)\) and each nonempty simple sea path of \(t\) sites has inverse-detuning product at most \(e^{24\ell/25}2048^t\). Enlarge the exception using 512 and 1024 in place of 1024 and 2048. Every translate by at most \(3u\) of the exception lies in the enlarged exception: the stronger product bound forces individual detunings at least \(e^{-24\ell/25}/1024>6u\), and \(\sqrt{512}+3u<32\). In the absence of a straight path take both exceptions to be the full space.

The enlarged sea failure probability is at most \(N e^{-12\ell/25}\): the half moment of one inverse detuning is at most 2 (a Gaussian places maximal mass in a fixed-length interval when centred there, then integrate the tails and use `b-inputs` (c)). Sum Markov's bound over at most \(N4^{t-1}\) paths, using \(2/\sqrt{1024}=1/16\). On the segment-square failure widen the segment Gaussian variances to two; the likelihood ratio is at most \(2^{(m+1)/2}e^{-128(m+1)}\le e^{-120(m+1)}\). For the short path, `b-inputs` (a) conditions off that path at exponent \(s'\), at cost \(2\ell(2\ell e h)^m\) times the sum of those two failure bounds. All longer paths together, with the indicator dropped, cost at most \(4\ell(8e\ell h)^{m+1}\), by geometric summation. With no straight path only the latter term occurs.

Apply step 1. Using \(8e\ell h/b_*<14\), \(8e\ell h<e^{-\ell+2\log\ell}\), \(16+\log14<19\), and \(b_*>h\), the exceptional \(s\)-moment divided by \(b_*^m\) is at most
\[
 \ell^{10}e^{19(m+1)}
 (e^{-\ell+2\log\ell}+e^{-12\ell/25}+e^{-120(m+1)})
 +\ell^{14}e^{-\ell(m+1)} <e^{-\ell/300}.                  \tag{3.1}
\]
Indeed \(12/25-19/40=1/200\), \(12\log\ell+19<\ell/1000\) at and above \(10^7\) (divide by \(\ell\) and differentiate), and \(m+1>\ell/40\). Each summand is at most \(e^{-\ell/250}\), and \(4e^{-\ell/250}<e^{-\ell/300}\).

⟨1⟩3. **The good-event straight-chain comparison survives.** The one-site sea bound gives \(4h\|D_{\rm sea}^{-1}\|\le8192he^{24\ell/25}<1/2\) for the bare diagonal matrix. On every depleted sea, the inverse diagonal at site \(i\) is therefore bounded by \(2/|v_i-E|\) by the Neumann expansion. Each bypass of length \(t\) from segment index \(i\) to \(j\) takes at least \(|i-j|+2\) hops. The depleted simple-path expansion bounds its sea-site product by \(e^{24\ell/25}4096^{t-1}\); there are at most \(4^t\) choices. Summing these bounds gives normalized Schur error at most \(e_0=2e^{24\ell/25}h^2 16384^{m+2}\), with the normalization \(h^{|i-j|}\) for each entry. The row shear of `r-upper` step 3.2 amplifies by at most \(40(2+|v_{i+1}-E|)\) while the error coefficient is below one half. The product of these multipliers is at most \(1440^{m+1}\) by the segment square sum and arithmetic–geometric mean. The bound closes inductively with final coefficient \(h^{1/2}\): indeed
\[
 \log2+10(m+2)+8(m+1)<.54\ell,\qquad 24/25+.54=3/2 .
\]
This is the sup-norm budget that permits the larger sea prefactor.

For clarity, the congruence comparison uses `b-upper` step 5.4–7, as quantified in `r-upper` step 3.4. With uniform normalized error \(e=h^{1/2}\), the successive restoring scales satisfy \(|\log\Delta_i|\le2me\) (the recursion adds at most \(2e\) at each step), the diagonal displacement is at most \(20(m+1)(\ell+1)e\) by multiplying the corrected diagonal by \(\Delta_i^2\), and the endpoint factor is \(\Delta_m\). The change is triangular with positive slopes \(\Delta_i^2\), hence injective by forward substitution on the retained set. Its image lies in \(|w_i|\le\ell\), since initially \(|v_i|\le32\sqrt{m+1}<\ell/2\). The log cost for Jacobian, endpoint and Gaussian density comparison is at most \([4m(m+1)+2m+20(m+1)^2\ell(\ell+1)]e<100\ell^4h^{1/2}<\log2\). These estimates are the error-dependent inequalities in those steps; the original numerical target \(h^{3/2}\) is unnecessary.

⟨1⟩4. **Only four first exits pay the chain cost.** The chain integral `r-upper` step 4, display (4), uses the image cutoff \(\ell\) and \(s=1-\ell^{-2}\). Its bound relative to \(b_*^m\), including the density comparison, is \(2C_s(1+\ell^2)\exp[(5\log\ell+1)m/\ell]\). Indeed the free-log factor relative to \(2\ell\) has logarithm at most \(5\log\ell/\ell\), and the reciprocal-excursion factor has logarithm at most \(4/\ell^2\). Those one-coordinate estimates have no length restriction. Adding (3.1) gives at most \(18\ell^{4+1/8}\) for a straight landing. Every other landing costs at most \(e^{-\ell/300}\) relative to \(b_*^m\), by (3.1). The four axial sites have just one outward edge each. Summing over the first cut therefore costs at most \(80\ell^{4+1/8}b_*^m\), since it has at most \(8m+4\) edges altogether.

⟨1⟩5. **Contraction and the lattice bound.** Apply the two-cut identity of `b-upper` (b) as in `r-upper` step 7. After averaging the middle sites the middle factor costs \(2C_s\); the first and last factors then live on disjoint volumes. For a radius \(j\) the horizontal displacement across both cuts is at most \(j+2\). Here \(\theta>0\) since \(\ell-\log(4M\ell)>(11/2)\log\ell\). At central energy take \(j=m\), charge the first cut by step 4 and the second by \(8m+12\le\ell/4\). Since \(2C_sh^{2s}/b_*^2=\pi e^{2/\ell}<4\), the multiplier for the weighted susceptibility is at most
\[
 80\ell^{5+1/8}(b_*e^\theta)^{m+2}=80\ell^{-3/8}<1/2.       \tag{3.2}
\]
At exterior energies use `r-upper` (a) at its unchanged radius \(j_1\le m\): both cuts have at most \(12\ell\) edges, each inner moment costs \(\ell^{-25}b_*^{j_1}\), and \(b_* e^\theta<1\). The multiplier is at most \(576\ell^{-23}<1/2\). The local terms have weighted sum at most \(2C_s(2m+3)^2e^{\theta(m+1)}\), from the same unconditional one- or two-site spectral averaging. Induction on volume for \(\sum_y e^{\theta|y_1-a_1|}\mathbb E|G_{ay}|^s\) thus bounds it by \(H_*\). By `b-inputs` (b), the four neighbours of the deleted root cost \(4Mh^se^\theta\) after weighting. Integrating over \(|E|\le4h+\sqrt{2\theta d}\) and adding the root tail \(2e^{-\theta d}\) gives the claimed finite-distance bound. The static error in `b-inputs` (c) tends to zero at fixed \(d\) as the patch radius \(L\to\infty\) with cutoff \(4h+\sqrt L\). This gives the bound on the plane.

⟨1⟩6. **Enclosure and integrated consequence.** Take normalized logs in step 5 and use the accepted ordering and right endpoint of `r-enclosure` (d). Since \(m+2>\ell/40\), the width
\[
 \Delta_h=\frac{11\log\ell}{2(m+2)}+\frac{12\log\ell}{\ell}
     <232\frac{\log\ell}{\ell}.                                \tag{3.3}
\]
For \(n\ge n_1\) of `sr-window` (d), \(v_n=1+2M(2n^2+1)\), \(b=2,3\), this gives the explicit joining bound
\[
 \frac{\int_I q_{bn}}{\int_I q_n^b}\ge
 \frac{c_-e^{-bn\Delta_h}}{1024(bn)^2 v_n^{b-1} C_*^b(1+\sqrt n)^b}.       \tag{3.4}
\]
Indeed `sr-window` (d,e) gives the lower ratio \(Q_{bn}/(8v_n^{b-1}Q_n^b)\); `r-floor` (2) and `y-certified` (c,d) give \(Q_{bn}\ge c_-b_*^{bn}e^{-12bn\log\ell/\ell}/[128(bn)^2]\), with \(c_-\) exactly as in `r-floor` (1). Insert the upper bound of step 5 at length \(n\). The loss at fixed disorder has a positive linear coefficient.

### 3.1. Concentration of the energy integral at fixed disorder

**Statement.** Under the same hypotheses let
\[
 e_h=100\sqrt{\log\ell/\ell},\quad J_h=[-e_h,e_h],\quad
 \theta_0=-\log b_*+12\log\ell/\ell,\quad
 \Theta=-\log b_*+20\log\ell/\ell,\quad \delta_h=\Theta-\theta_0 .
\]
Thus \(J_h\subset[-0.13,0.13]\subset I\). Write \(C^\dagger\) for \(C_*\) with every \(\theta\) in its formula and in \(H_*\) replaced by \(\Theta\). Set
\[
 D_{\rm tail}=\frac{256\cdot4^5\cdot49 C^\dagger}{c_-},\qquad
 n_J=\left\lceil\max\{n_1,(13/\delta_h)^2,\,
             (2/\delta_h)\log^+(2D_{\rm tail})\}\right\rceil .
\]
For \(n\ge n_J\), \(b=2,3\), the integrated ratio over \(J_h\) lies between one half and twice the ratio over \(I\) in (3.4). In particular joining on just \(J_h\) with a geometric-summable loss suffices. This statement concerns the original squares at one fixed \(h\).

⟨1⟩1. **A loss for the chain moment when \(e_h\le |E|\le2\).** Keep the good-event reduction of §3, steps 2–3. In the chain integral use the disjoint coordinate-pair tests of \(\texttt{r-upper}\) step 6 with the following smaller energy threshold. Its free coordinate bound is \(g_{\rm f}=2D e^{D/\ell^2}\), \(D=\ell+\log(4\ell)\), and a free pair in \([-L,L]^2\), \(L=\ell-\log\ell\), reconstructs a diagonal satisfying \(|w-E|\le 2h e^L=2/\ell\). This follows from the chain pivot equation \(w-E=h(r_i+1/r_{i-1})\) up to choices of signs, with both log moduli bounded by \(L\). Since \(|E|\ge e_h\ge4/\ell\), the corresponding Gaussian density costs at most \(M e^{-E^2/8}\). The fraction of the nominal pair bound \(g_{\rm f}^2\) contained in the test square under the weight \(e^{(y_1+y_2)/\ell^2}\) is at least \([L e^{-2D/\ell^2}/D]^2>.95\). Indeed \(\log\ell/\ell\le 2\cdot10^{-6}\), \(D/\ell\le1+2\log\ell/\ell\), and \(e^{-2D/\ell^2}\ge1-3/\ell\). Thus each free tested pair costs at most \((1-E^2/16)g_{\rm f}^2\), since \(1-e^{-x}\ge(1-x/2)x\) at \(0\le x=E^2/8\le1/2\).

More explicitly, start with \(\lfloor(m-1)/2\rfloor\) disjoint tests outside the final pole. The reciprocal excursions of \(\texttt{b-upper}\) step 7 cost at most 16 per excursion pair, destroy at most two tests each, and can be overcounted by choosing their starting positions among \(m\) coordinates. Removing the constraints between the remaining free coordinates enlarges the positive integral. Since \(1-E^2/16\ge3/4\), the resulting excursion factor is at most \((1+32/g_{\rm f}^2)^m\), including the at most \((4/3)^2\) charge per excursion. This is the counting in \(\texttt{r-upper}\) (5), using the saving just proved. The terminal factor is still \(1+\ell^2\); \(\log(g_{\rm f}/(2\ell))\le5\log\ell/\ell\) and \(32/g_{\rm f}^2\le8/\ell^2\). The nominal pair saving is at most \(2e^{-mE^2/32}\), by the floor and \(|E|\le2\). As in §3 step 4, the good-event moment divided by \(b_*^m\) is consequently bounded by \(36\ell^{4+1/8}e^{-mE^2/32}\). The exception (3.1) is unchanged. For \(m\ge\ell/41\), \(m e_h^2/32\ge(15/2)\log\ell\). Every boundary landing therefore costs at most \(50\ell^{-27/8}b_*^m\) in this energy band. With no straight path only (3.1) is needed.

⟨1⟩2. **Weighted contraction outside \(J_h\).** Repeat §3 step 5 at weight \(\Theta\). On the preceding band the two cut sizes are at most \(\ell/4\) each. Since \(20(m+2)/\ell\le .6\), the multiplier is at most
\[
 4(\ell/4)^2\,50\ell^{-27/8}\ell^{.6}<1/2 .
\]
At \(|E|>2\) retain \(\texttt{r-upper}\) (a) at \(j_1\) and use \((b_*e^\Theta)^{j_1+2}\le\exp(.2+40\log\ell/\ell)<2\). Its multiplier is then at most \(1152\ell^{-23}<1/2\). The local terms and the weighted susceptibility follow from the same volume induction. Integrating only \(J_h^c\) up to \(4h+\sqrt{2\Theta n}\) and including the entire root tail beyond that cutoff bounds the finite-box mass on \(J_h^c\) by \(C^\dagger(1+\sqrt n)e^{-\Theta n}\).

⟨1⟩3. **Restriction before taking powers.** For \(n\ge n_1\), \(\sup q_n\le v_n Q_n\le7n^2Q_n\) by \(\texttt{sr-window}\) (d). For \(b=1,2,3\), \(\int_I q_n^b\ge4^{1-2b} Q_n^b\) by Jensen and part (b) of that node. The lattice floor of §3 step 6 gives \(Q_n\ge c_-e^{-\theta_0 n}/(128n^2)\). Thus
\[
 \frac{\int_{I\setminus J_h}q_n^b}{\int_I q_n^b}
 \le 4^{2b-1}(7n^2)^{b-1}
       \frac{128 C^\dagger n^2(1+\sqrt n)}{c_-}e^{-\delta_h n}
 \le D_{\rm tail} n^{13/2}e^{-\delta_h n}.
\]
For \(n\ge n_J\), \((13/2)\log n\le(13/2)\sqrt n\le\delta_h n/2\), and the last bound is at most \(1/2\). Apply this at length \(bn\) with power one for the numerator and at length \(n\) with power \(b\) for the denominator. This proves the claimed two-sided factor.

## 4. Small coupling and the law seen by the distant marks

**Statement.** Item 2 holds. More precisely, for an arbitrary change of law, the small-coupling cost is controlled by relative entropy in at most three Gaussian coordinates and a logarithmic moment of a local Schur matrix, (4.2). This gives a sufficient marked estimate (4.3) on the original squares.

⟨1⟩1. **Monic numerator.** Delete the ports and put \(N_1=\{x\in D:x\sim u_1\}\), \(k=|N_1|\le3\), \(F_0=D\setminus N_1\). Given \(F_0\), eliminate it at energy \(E\). In the \(N_1\) equations the remaining matrix and right-hand side for the solution \(G_D B_2\) are
\[
 X=\operatorname{diag}(v_{N_1})-K,\quad K=EI+hA_{N_1}+C^TG_{F_0}C,\quad
 b_0=(B_2)_{N_1}-C^TG_{F_0}(B_2)_{F_0},
\]
where \(C=-h A_{F_0,N_1}\). Missing blocks are zero. Since \(B_1=h\mathbf1\) on these neighbours and zero elsewhere, the rank-one determinant identity gives
\[
 g/h=1+\mathbf1^T X^{-1}b_0=P/D_0,\qquad
 P=\det(X+b_0\mathbf1^T),\quad D_0=\det X.
\]
The coefficient of the product of all \(k\) fresh variables in \(P\) is one and \(P\) has degree at most one in each variable. The statement includes \(k=0\) by empty determinants. At fixed energy the required inverses exist almost surely by the monic determinant of each deleted graph.

⟨1⟩2. **Negative moment.** For any real \(a\), \(\mathbb E|v-a|^{-t}\le1+2M/(1-t)\) for \(0<t<1\), by splitting at distance one. Integrating a monic multiaffine polynomial \(P\) in its last variable therefore bounds \(\mathbb E|P|^{-t}\) by this constant times the negative moment of its leading coefficient in that variable. That coefficient is monic multiaffine in the other variables, nonzero almost surely by induction. Iteration at \(t=1/8\) gives \(\mathbb E_{N_1}|P|^{-1/8}<8\), independently of \(K,b_0\).

For any sites \(i,j\) of \(F_0\), \(\mathbb E|G_{F_0,ij}|^{3/8}<6\): condition on all the other sites and on the difference of the two potentials for distinct sites. Their independent mean of variance \(1/2\) shifts both eigenvalues of the two-site real symmetric Schur matrix, with spectral projection entries bounded by one. Summing the two scalar estimates with density supremum \(\sqrt2M\) gives \(2[1+2\sqrt2 M/(1-3/8)]<6\). A coincident site uses a single scalar pole. Since \(C\) has at most \(4k\le12\) nonzero entries, \(\|C^TG_{F_0}C\|\) is bounded by the sum of at most 144 terms \(h^2|G_{F_0,ij}|\) (expand in matrix units). Now \(|D_0|^{1/8}\le1+\|X\|^{3/8}\). By subadditivity at exponent \(3/8\), \(|E|\le2,h\le1\), \(\mathbb E|v_i|^{3/8}\le1\), and \(\|hA_{N_1}\|\le4h\), its expectation is less than \(1+3+6^{3/8}+144\cdot6<900\), grouping the deterministic norm contribution \(2+4\). Cauchy–Schwarz gives \(\mathbb E|h/g|^{1/16}<\sqrt{900\cdot8}<100\). Markov's inequality proves item 2.

⟨1⟩3. **Conditioning under a tilt.** With \(F_0\) fixed, \(|D_0|\le(1+\|K\|)^3(1+\sum_{N_1}|v_i|)^3\). Jensen bounds the \(3/8\) moment of the last parenthesis by 4. The same Cauchy–Schwarz estimate now gives
\[
 \mathbb E_{N_1} \max(1,|h/g|^{1/16}) \le 7(1+\|K\|)^{3/16}.       \tag{4.1}
\]
Allow any absolutely continuous changed law \(\mu\), also on mixtures over \(E\) and port choices if these are included among the conditioned variables. Let \(D_{\rm loc}\) be the \(\mu\)-average relative entropy of the conditional law on \(N_1\) with respect to the original \(k\) iid Gaussians. Then
\[
 \mathbb E_\mu\log^+(h/|g|)\le16D_{\rm loc}+16\log7+
                      3\mathbb E_\mu\log(1+\|K\|).                 \tag{4.2}
\]
Indeed for probability density \(f\) relative to a probability \(\nu\) and \(Y\ge1\), Jensen for \(\int f\log(Y/f)\,d\nu\) gives \(\int f\log Y\,d\nu\le \int f\log f\,d\nu+\log\int Y\,d\nu\), first truncating \(\log Y\) if necessary. Apply conditionally to (4.1). This separates the change in law of three fresh sites from that of the entire exterior.

⟨1⟩4. **An explicit sufficient marked estimate on the actual square.** In \(\square_{bn}\) use a pair of adjacent columns with the left one at \(x_1=\lfloor bn/2\rfloor\), and average uniformly over all their horizontal port pairs. Use \(dE\) on \(I\) times this row law times the original deleted Gaussian law as base measure. At each row use \(p,z,\varpi_i\) of \(\texttt{sr-resampling}\), source \(a=o\), detector \(S=\{x_1\ge bn\}\cap\square_{bn}\), and fix \(0\le\alpha<1\). Put
\[
 W_{\rm mark}=\rho(\varpi_1)\rho(\varpi_2)
 \frac{|p_a|^2}{\|p\|^2}\frac{\|1_S z\|^2}{\|z\|^2}
 \mathbf1_{\{|g|\le n^{\alpha/2}\}} .
\]
Let \(Z\) be its integral and \(\mu\) the corresponding normalized measure when \(Z>0\). A sufficient pair of estimates, **open**, for all \(n\ge n_*\ge n_0\) and \(b=2,3\) is
\[
 Z\ge e^{-A n^\alpha}\int_I q_n^b,\qquad
 16D_{\rm loc}+3\mathbb E_\mu\log(1+\|K\|)\le B n^\alpha           \tag{4.3}
\]
with fixed finite \(A,B\ge0\). Indeed \(\|p\|^2,\|z\|^2\ge1\), so their product divided by their sum is at least \(1/2\). Average the valid deterministic-row inequalities of \(\texttt{sr-resampling}\) (1). The cap pays \(e^{-17n^\alpha/8}\); Jensen and (4.2) give \(\mathbb E_\mu|g|\ge h\,7^{-16}e^{-Bn^\alpha}\), since \(|g|\ge h\exp[-\log^+(h/|g|)]\). Thus the ratio in (3.4) is at least
\[
 \frac{h}{80\cdot16^4\cdot7^{16}}\,e^{-(A+B+17/8)n^\alpha}.
\]
This test uses the joint response of the uncut graph, including both Schur shifts. Row selection based on an unintegrated endpoint potential would require a separate argument. The unweighted small-ball estimate alone supplies neither inequality in (4.3).

## 5. All-row cancellation after two fresh columns

**Statement.** Item 3 applies to the \(2\times2n\) open rectangle, cutting between columns \(n,n+1\), with all four variables of those columns fresh. For either chosen row the tilt is the product of the two conditional detached squared-mark densities from that row's seam ports to the corresponding far end sites in the same row. Each density first integrates the potential at its source port, holding the others fixed. Thus the product defines a bounded weight on all four seam variables.

⟨1⟩1. **Two incompatible transverse modes at the same energy.** Let \(m'=n-1\). Make the diagonals on the outer left \(2\times m'\) block equal to \(E+h[1+2\cos(\pi/n)]\); on the outer right block take \(E-h[1+2\cos(\pi/n)]\). At \(E\) the left block has a simple zero of its detuned matrix with equal transverse components, and the right has a simple zero with opposite transverse components. Indeed the adjacency eigenvalues are \(2\cos(j\pi/n)\pm1\), \(1\le j\le n-1\), from the Dirichlet sines times the two row vectors. The two selected modes are the unique extrema. Their normalized absolute amplitude at every end corner is \(\beta=\sin(\pi/n)/\sqrt n\). Every other eigenvalue of each detuned block has modulus at least \(h/n^2\): a transverse gap is \(2h\), and when \(n\ge3\) the first longitudinal gap is \(4h\sin(3\pi/(2n))\sin(\pi/(2n))\ge 12h/n^2\) by the chord inequality.

⟨1⟩2. **Cancellation for all four fresh values.** Fix either row as the distinguished pair and delete its two ports. Denote the two surviving seam sites by \(c_L,c_R\). In a homogeneous deleted equation, testing the outer-block equations against their simple null vectors first forces both \(c\)-amplitudes to vanish. Each exterior solution then is a multiple of its null vector; the two \(c\)-equations force both multiples to vanish. Thus the deletion is invertible for all seam values.

Prescribe distinguished seam amplitudes \(0,1\) from left to right and solve on the deletion (the column \(G_DB_2\)). Orthogonality to each exterior null vector forces the other seam amplitudes to be \(0,1\), respectively: the left sum is zero and the right difference is zero. The left exterior is a multiple of its equal-row mode. The equation at \(c_L\) forces the amplitude at its exterior neighbour to be \(-1\), from the horizontal bond to \(c_R\). Hence the exterior neighbour of the left distinguished port also has amplitude \(-1\), and \(g=h+h(-1+0)=0\). Interchanging the rows leaves the two equal/opposite constraints intact, proving simultaneous cancellation. The two slabs here have a common resonant energy; \(\texttt{r-seam}\) uses separated bands, and \(\texttt{sr-coupling}\) tunes two specified seam values for one row.

⟨1⟩3. **Explicit deletion stability.** Define
\[
 d_{\det}=(h^2/n^3)(h/n^2)^{2n-3},\quad
 H_b=1+b+|E|+8h,\quad
 A_b=\max(1,H_b^{4n-3}/d_{\det}^2,H_b^{2n-2}/d_{\det})\quad(b\ge1).
\]
For \(|v_c|\le b\) the inverse norms at these exterior configurations are at most \(A_b\), both for the two-port deletion and for either detached one-port deletion. For one side, diagonalize the outer block with null vector first. Expansion in that null row and column leaves determinant of modulus \(h^2\beta^2\) times the product of the \(2n-3\) nonzero absolute eigenvalues. In the two-sided deletion the two null rows select their own \(c_L,c_R\) columns, and the two null columns select the same rows, giving the product of the two single-side moduli independent of the \(c_Lc_R\) entry. By step 1 and \(\sin(\pi/n)\ge2/n\), these moduli are at least \(d_{\det}\) and \(d_{\det}^2\), respectively. The matrix norms are bounded by \(H_b\) by row sums. Bounding all but the smallest absolute eigenvalue by \(H_b\) gives the displayed powers, using dimensions \(2n-1,4n-2\).

If all exterior diagonals are changed by at most \(\delta\le1/(2A_b)\), inverse norms grow to at most \(2A_b\) and inverse changes have norm at most \(2A_b^2\delta\), by the resolvent identity and the Neumann series. Since \(\|B_i\|\le2h\), both row couplings have modulus at most \(8h^2A_b^2\delta\) whenever the four fresh variables have modulus at most \(b\).

⟨1⟩4. **The tilted denominators stay positive.** On a single detached side, prescribe the root-port amplitude 1. At the exact exterior, the other seam amplitude \(s_c\) equals \(-1\) on the left and \(+1\) on the right, by testing against the null vector. The exterior solution consists of a particular vector independent of \(v_c\) and a multiple of that null vector. The equation at \(c\) is \(h x_{\rm near}=(v_c-E)s_c-h\), where \(x_{\rm near}\) is its exterior neighbour. The amplitude at the far marked site is therefore affine in \(v_c\) with slope of modulus \(1/h\), since the ratio of the two null-vector corner amplitudes has modulus one. In \([-1,1]\) the absolute value of this amplitude is at least \(1/(2h)\) on a set of length at least one.

For perturbations \(\delta\le\min(1/(2A_1),1/(16h^2A_1^2))\), the detached response vector changes there by at most \(4h A_1^2\delta\), and the far amplitude stays at least \(1/(4h)\). Its full root-normalized vector has squared norm at most \(1+16h^2 A_1^2\); the root shift has modulus at most \(|E|+8h^2A_1\). By \(\texttt{b-inputs}\) (b) the detached conditional weight is bounded above by \(M\), and its mean over the other seam potential is at least
\[
 u_*=\frac{\rho(1)\rho(|E|+8h^2 A_1)}
                {16h^2(1+16h^2A_1^2)}>0 .
\]
This argument applies to each far corner and either row. The two detached weights live on opposite sides, so their product has conditional mean at least \(u_*^2\).

⟨1⟩5. **Positive-probability slabs.** It suffices to treat \(0<p\le1\). Use
\[
 b=\max(1,\sqrt{2\log(16\max(1,M^2/u_*^2)/p)}),\qquad
 \delta=\min\{1/(2A_b),\,1/(16h^2A_1^2),\,\epsilon/(16h^2A_b^2)\}.
\]
Keep every exterior potential in the open interval of radius \(\delta\) around its value in step 1. Product Gaussians give this open set positive probability. Conditional on it (also pointwise throughout it), a coupling larger than \(\epsilon\) in *either* row requires at least one of the four fresh variables to exceed \(b\) in modulus. The unweighted probability is at most \(8e^{-b^2/2}\). After either product tilt it is at most \(8e^{-b^2/2}M^2/u_*^2<p\), by step 4. This even permits arbitrarily small proposed thresholds \(\epsilon=\epsilon(n)>0\). It places no lower bound on the share of the annealed square-lattice mark carried by these exterior configurations.

## 6. Exact integration at a separating column

**Statement.** Delete an interior column of height \(k\) in a finite open rectangle. Write \(G_i=(\widetilde H_i-E)^{-1}\) for the two detached slab inverses, \(B_i=hA_{i,{\rm col}}\) and \(T_i=G_i B_i\), \(i=L,R\). In this section \(B_i\) is a matrix with \(k\) columns. Take \(a\) strictly left and \(S\) strictly right. Write the column potential as its centred part \(v^\circ\) plus the scalar mean \(s_c\). Diagonalize the real symmetric matrix
\[
 K_{\rm col}=EI+hA_{\rm vert}+B_L^TT_L+B_R^TT_R-\operatorname{diag}(v^\circ),
 \qquad K_{\rm col}u_j=t_j u_j,\quad \|u_j\|=1 .
\]
Then the mark density is
\[
 q^\Gamma_{a\to S}(E)=\mathbb E_{L,R,v^\circ}
 \sum_{j=1}^k M\sqrt k\,e^{-kt_j^2/2}\,
 \frac{|(T_Lu_j)_a|^2\,\|1_S T_Ru_j\|^2}
 {1+\|T_Lu_j\|^2+\|T_Ru_j\|^2}.                              \tag{6.1}
\]
It holds for the continuous finite-graph version. The formula requires only two independent slab inverses and a centred column of \(k-1\) Gaussian degrees of freedom. It applies without changing the box radii or deleting any bond of the original model.

⟨1⟩1. **Roots and derivative.** The mean is independent of \(v^\circ\), with density \(\rho_k(s)=M\sqrt k e^{-ks^2/2}\), by the orthogonal Gaussian decomposition. Schur elimination gives the column equation \((s_c I-K_{\rm col})u=0\) and the reconstructed vector \((T_Lu,u,T_Ru)\). At fixed \(E\) the inverses exist almost surely; for \(k>1\) the discriminant of \(K_{\rm col}\) as a polynomial of \(v^\circ\) on the zero-sum subspace is nonzero. Indeed diagonal values increasingly separated with zero sum give disjoint eigenvalue intervals by the norm bound on the fixed off-diagonal matrix. Its zero set has centred Gaussian measure zero. For \(k=1\) simplicity is automatic. On intervals of simple roots with no deleted poles, differentiating the eigenvalue equation and multiplying by \(u_j^T\) gives
\[
 dt_j/dE=1+\|T_Lu_j\|^2+\|T_Ru_j\|^2.
\]
Here \(dG_i/dE=G_i^2\). The derivative is the squared norm of the reconstructed vector. Changing from \(s_c\) to \(E\) on each increasing branch cancels one of the two squared-norm factors of the normalized mark. This gives (6.1) almost everywhere. In detail the potentially missing levels with zero column vector would require simultaneous spectra on both sides to carry a nonzero through mark; independent finite Gaussian slabs have no common eigenvalue almost surely by their independent scalar means. Branch endpoints at deleted poles or degeneracies cause no through atom: for almost every fixed exterior and centred column the exceptional energies form a finite set (determinants and discriminants are rational in \(E\), nonidentically zero by the fixed-energy result and Fubini). For each such energy, the full characteristic polynomial in \(s_c\) has finitely many roots unless identically zero. At a deleted pole of just one slab, a persistent eigenvalue could contribute via an eigenbranch constant in \(s_c\); its column amplitude vanishes by the eigenvalue derivative for a scalar shift on the column, and the other slab has invertible detuning and thus zero amplitude. Equivalently for a simple eigenvalue its derivative in \(s_c\) is its column intensity. Full degeneracies occur with joint probability zero, since the full discriminant is nonzero for separated diagonals. These observations justify the change of variables for the disorder-averaged through mark.

⟨1⟩2. **Every deterministic energy.** In (6.1) change the integration variables for the slabs to \(x_i=v_i-E\). Now all inverses, eigenvectors and the numbers \(t_j-E\) are independent of \(E\) at each integration point. All exceptional sets may be chosen at zero detuning. For each summand its nonnegative integrand, times \(e^{|\Gamma|E^2/2}\), is a fixed nonnegative function times an exponential linear in \(E\): each slab Gaussian contributes its shift and the mean density contributes \(k\) to the quadratic coefficient. The centred-column law is unchanged. For \(E\) between two energies where the integral is finite this reweighted integrand is bounded by the sum of its values at the two endpoints. Almost-everywhere equality supplies finite enclosing endpoints for each compact interval. Dominated convergence gives continuity, hence equality everywhere with the continuous version (global Gaussian-mean smoothing, \(\texttt{sr-window}\) (3)). This argument also applies if the vertical column is replaced by one separating vertex in arbitrary finite pieces.

⟨1⟩3. **A shared vertex.** More generally let the two finite pieces meet in exactly one vertex, with disjoint independent deleted environments and no edges between them. The detached graphs both include that vertex with their own Gaussian when computing detached densities. Put \(s_i=B_i^TG_iB_i,\ U_i=1+\|T_i\|^2,\ X_L=|(T_L)_a|^2,\ X_R=\|1_ST_R\|^2\), for the single common column coordinate. Formula (6.1) reads \(\mathbb E[\rho(E+s_L+s_R)X_L X_R/(U_L+U_R-1)]\). The two detached root weights are \(\rho(E+s_i)X_i/U_i\), by \(\texttt{b-inputs}\) (b), or the same scalar change of variables. Pointwise \(U_L+U_R-1\le U_LU_R\) and
\[
 \frac{\rho(E+s_L+s_R)}{\rho(E+s_L)\rho(E+s_R)}
           = M^{-1}e^{E^2/2-s_Ls_R}.                            \tag{6.2}
\]
If both pieces are bipartite and \(E=0\), changing signs of every right potential preserves its law. Conjugation by the diagonal parity signs (root sign \(+1\)) takes the sign-reversed Hamiltonian to minus the original Hamiltonian. Since all neighbours have parity \(-1\), this changes \(s_R\) to \(-s_R\) and multiplies the response coordinates by parity signs, leaving \(U_R,X_R\) unchanged. Pair the two signs after using (6.2); \(\cosh(s_Ls_R)\ge1\). Independence now gives
\[
 q^{\rm join}_{a\to S}(0)\ge M^{-1}q^L_{u\to a}(0)q^R_{u\to S}(0).
\]
Here \(u\) is the common vertex. In \(\texttt{sr-bond}\) the pieces retain two distinct port potentials and a bond. For a full column, the reconstructed directions in (6.1) depend on the sum of the two slab Schur matrices. Completeness of the \(u_j\)'s gives no product lower bound for two intensities in the *same* direction.

⟨1⟩4. **An exactly supermultiplicative squared mark on a chain of squares.** For integers \(l\ge1\) take the induced graph consisting of \(j\) open squares of side \(l\) bonds, their lower left corners at \((il,il)\) for \(0\le i<j\). Consecutive squares have precisely one common vertex and no other cross-edges, by their coordinate ranges. Denote the energy-zero density between the two extreme corners by \(a_j\). Then \(a_{i+j}/M\ge(a_i/M)(a_j/M)\) by step 3 and translation, since interchanging source and detector for a pair of sites preserves the squared mark. In particular at fixed \(l,h\) the limit
\[
 \lim_{j\to\infty}-j^{-1}\log(a_j/M)=\inf_{j\ge1}-j^{-1}\log(a_j/M)
 \ \in[0,\log(M/\xi_l)],\quad
 \xi_l=\frac{\rho(4h)}5\,6^{-4l}[h\rho(6h)]^{(l+1)^2-1}
\]
exists. Indeed \(a_j\le M\) by one-root averaging. For \(a_1\), put all diagonals except the source in \([5h,6h]\). This costs at least the Gaussian power displayed. The source-deleted matrix at zero has inverse norm at most \(1/h\) by its quadratic form, so \(\|w\|\le2\) and its Gaussian shift has modulus at most \(4h\). The positive Neumann series in \(hA D^{-1}\), with \(D\) the bare diagonal, retains a shortest path term \(w_{\rm far}\ge6^{-2l}\). This proves \(a_1\ge\xi_l\). The nonnegative logs are subadditive by the product bound and at most \(j\log(M/\xi_l)\). Writing \(j=pk+r\), \(0\le r<k\), bounds their upper normalized limit by the normalized log at each \(k\), proving the infimum formula.

For \(h<1/64\) the rate per square is at least \(2l\log(1/(8\sqrt h))>0\). To see this, write \(z=8\sqrt h\). Each first neighbour of the source is at distance at least \(2lj-1\) from the far corner. Sum the depleted paths in \(\texttt{b-inputs}\) (a) at half power, with single-site cost at most 2 by centred Gaussian unimodality as in §3 step 2. Thus each source-deleted Green entry in the root response costs at most \(2z^{2lj-1}/(1-z)\). By \(\texttt{b-inputs}\) (b), \(a_j/M\le8\sqrt h\,z^{2lj-1}/(1-z)\), and normalized logs give the claim. This is a fixed-energy squared-mark rate on the specified induced graphs; the geometry has an articulation vertex at every join.

## 7. The loss required for a spatial rate

**Statement (conditional).** At fixed \(\ell\ge10^7\), suppose \(n_*\ge n_0\) from \(\texttt{sr-window}\) (1), and for both \(b=2,3\) and every \(n\ge n_*\)
\[
 \int_I q_{bn}\ge e^{-U(n)}\int_I q_n^b,\qquad
 \mathcal D(k)=\frac12\sum_{j=0}^\infty\sup_{v\in\mathbb N,\ v\ge2^jk}
          \frac{U(v)+\log2048}{v}\longrightarrow0\quad(k\to\infty) .      \tag{7.1}
\]
Here \(U(n)\ge0\). Then \(r_-=r_+\) and \(r_+\le L_k/k+\mathcal D(k)\) for \(k\ge n_*\) with finite \(\mathcal D(k)\). In particular with \(U(n)=C n^\alpha\), \(0\le\alpha<1\), one has
\[
 r_+\le\frac{L_k}{k}
    +\frac{Ck^{\alpha-1}}{2(1-2^{\alpha-1})}+\frac{\log2048}{k}.
                                                                    \tag{7.2}
\]

⟨1⟩1. **Iteration.** Part (b) and Jensen in part (e) of \(\texttt{sr-window}\) imply \(Q_{bn}\ge \frac12e^{-U(n)}4^{1-b}(Q_n/4)^b\). Thus a multiplication by \(b\) increases normalized log by at most \([U(n)+\log2048]/(bn)\). Successive starting lengths after \(j\) steps from \(k\) are at least \(2^jk\). Summing gives the upper bound \(L_k/k+\mathcal D(k)\) for all lengths \(k2^i3^j\), with arbitrary nonnegative \(i,j\). The two geometric sums for \(C n^\alpha\) give (7.2).

⟨1⟩2. **Interpolation.** The covering argument of \(\texttt{sr-criterion}\) step 3 applies unchanged: for any integer \(H\ge2\) take \(1\le j_0\le H\) with \(0<\delta=\|j_0\log_23\|_{\mathbb R/\mathbb Z}\le1/H\) by pigeonholing. The residues \(i j_0\log_23\), \(0\le i\le\lfloor1/\delta\rfloor\), have circular gaps at most \(\delta\). For lengths \(n\ge k3^{j_0\lfloor1/\delta\rfloor}\) choose the next such residue above \(\log_2(n/k)\) modulo one and fill in the nonnegative power of two by rounding upwards. The resulting length lies in \([n,2^{1/H}n]\). Nesting of the half-plane marks makes \(L_n\) nondecreasing. Taking the upper distance limit, then \(H\to\infty\), proves the claimed finite-\(k\) bound. Finally send \(k\to\infty\) along a subsequence realizing \(r_-\). This extends the *implication* of \(\texttt{sr-criterion}\); (3.4) fails its summability test at fixed \(h\).

## 8. Checks

The exact script in `theory/large_t/scratch35/check.py` reproduces the two-port Schur calculations for \(2\times4\) and \(2\times6\) rectangles, both row choices, at nonzero energy and with unequal seam values. It checks both detached far-amplitude slopes and the two-sided bordered determinant on these patches. It verifies the moving-column determinant on a separate three-row patch and exact rational inequalities used in §3. These are identity and constant checks only. Run from the project root:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch35/check.py

The length budget uses \(19/40<12/25\) on the exception and \(24/25+18/40<3/2\) on the good event. The contraction power is \(5+1/8-11/2=-3/8\); \(160^8<(10^7)^3\) checks (3.2) at the worst endpoint. The factor \(232\) is \((11/2)40+12\). In §3.1 the energy penalty uses \(10000/(41\cdot32)>15/2\), and the weighted contraction exponent is \(2-27/8+3/5=-31/40\). No asymptotic conclusion uses a numerical value from a patch.

## 9. What failed and what is there instead

- The small-ball inequality in §4 is uniform before conditioning. Section 5 shows exactly why a lower probability uniform over exterior slabs cannot be inserted into a proof using a maximum over seam rows, even with both nearby columns fresh. Its example controls two-row rectangles, and its exterior probability can be extremely small. The annealed original-square estimate has different quantifiers.
- Taking many ports requires comparing response **weights**. The elementary operation available from \(\texttt{sr-resampling}\) is to average independently valid lower bounds for the same density. Formula (4.3) isolates a bounded truncated overlap and a three-variable conditional entropy. Energy matching is already handled by \(\texttt{sr-window}\); it does not estimate either of these two quantities.
- The strip proof has an identifiable obstruction at growing width. In the notation of \(\texttt{q-rate}\) (b)–(d), a word of \(k\) columns must have \(kW\ge D_{\rm g}=W(2W+1)\) for its derivative to map onto the tangent space of the group: the derivative rank cannot exceed the number of real controls. Hence \(k\ge2W+1\), \(l=6+4kD_{\rm g}\), and \(k_s=kl\ge4(2W+1)^2D_{\rm g}\). The contact in (10) both inserts \(k\) columns and pays \(c_J=c\,p_\epsilon/(4W2^{4W})\le1/(4W2^{4W})\). The latter printed log loss alone is at least linear in \(W\). At \(W\) of order \(n^2\) even the required insert exceeds the target length. At the sufficient linear widths of \(\texttt{sr-width}\) (b1) the log cost is already of order at least \(n\).
- More specifically, at fixed \(h\) the printed \(D_0=4+W/h\) is linear, \(K_0=6+12h+[8h^{3/4}D_0/.96]^{4/3}\) and \(D_{\rm c}=4+(K_0+W)/h\) grow polynomially. The moment of \(V^3\) in \(\texttt{q-rate}\) (c) grows at most polynomially since \(\mathbb E\max|v_i|^3\le W\mathbb E|v_1|^3\). But \(\mathsf A_1\ge4^{k_s}\) from \(R_s\ge1,D_{\rm c}\ge4,V\ge1\), and \(C_2\ge\exp(2\mathsf A_1)\). These are lower bounds on the displayed proof constants. The chart search for \(k,R_{\rm cap}\), its Jacobian and chart volumes in (5), and the weighted \(L^p\) density norm in (6) have no upper growth class in \(W\) supplied by that proof. Formulas for \(B_s,L_s,R_s,G_1,C_1,C_2\) propagate those unknowns, so polynomial, exponential, or tower *upper* classifications for all these constants would require new chart and norm estimates. This accounts for a failure of the printed proof at increasing width; it gives no lower bound on the intrinsic mixing time of the strip or on the cost of a different proof.

## 10. What to do next

1. **60% subjective** for the integrated equal-length estimate at the stated fixed disorders, **75%** for existence of the lattice rate. Test (4.3) first for \(b=2\). The local conditional entropy is relative to only three Gaussians; the distant mark enters through its dependence on those three directions and through the distribution of \(K\). A bound on the unconditional distribution of \(K\) cannot be substituted there.
2. **35% subjective** that (4.3) itself holds with some \(\alpha<1\) at every fixed \(\ell\ge10^7\). The cap, separate overlap estimate and entropy bound make it stronger than a lower bound for the final integral. Failure on a class of exteriors must be compared with its *marked mass*.
3. **50% subjective** for equality of a lattice plateau rate and \(r^{\rm A}_0\) in this range. Even joining at both lengths gives only existence; the remaining width comparison is the independent open question in \(\texttt{r-enclosure}\) and \(\texttt{a-obstruction}\).

All source inputs are internal. In particular the box argument uses the repaired inequalities in REVIEW22 and the step-level transcription in \(\texttt{r-upper}\); the equal-length definition and finite-volume comparisons use REVIEW28 and the audited \(\texttt{sr}\) nodes.
