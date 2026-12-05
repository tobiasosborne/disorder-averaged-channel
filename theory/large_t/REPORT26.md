# Finite-time transmission on the plane: distant-row coherence and the antidegradability test

## 1. Summary

All results below concern a finite site alphabet on the infinite square lattice, with fresh disorder at each use. Rates are in nats. The sign of the late finite-time **unassisted** quantum capacity remains open, including for a single bond. The following are author claims submitted for review.

1. **PROVED.** At every finite positive terminal time, put $a=J|t|$, $s=\sigma|t|$ (use $T$ for windows). On a row $L$ steps above the higher of two launches, the off-diagonal output block is a specified rank-one operator times $c_1\bar c_2\eta$, up to full trace-norm error $|c_1 c_2|\eta(2m_L+e_L^2)$ in (3). Here $c_i=(\mathrm ia)^{D_i}/D_i!$, $D_i$ is the vertical distance, and $\eta=1$ or $1/(2L+1)$. At fixed time and launch pair the relative error is $O(1/L)$. The row coherence saturates the geometric-mean population bound in the limit. Individual site coefficients and the qualification at horizontal amplitude zeros are in §3.
2. **PROVED.** For $J,\sigma>0$ the Choi state has a Schmidt-rank-two negative partial-transpose witness and is distillable at every finite instant and ordinary window when $|S|\ge2$. Formula (6) bounds $Q_{\leftrightarrow}$ from below by the explicit success probability times a hashing yield. Row distance $L=\lceil65536(1+a^2+s^2+l_0+2a)\rceil$ suffices; $l_0$ is the difference of launch heights. For a horizontal bond the normalized row channel itself has positive one-use coherent information. Its erasure completion admits an explicit broadcast when the row probability is at most $1/2$.
3. **PROVED.** Instantaneously, any antidegrading map must send the constant field vector to a state supported outside the entire input set. In particular (7) compares the squared mean propagator to the escape effect for every input superposition. This tests the full channel and uses exact input–output transpose symmetry in addition to the remote-row limit.
4. **PROVED (reduction, both time laws).** Eventual antidegradability at fixed certified $h$ is equivalent to (9) for some integer scaled time $s_0$. This is a scalar inequality between the finite-time four-point correction and the available plateau margin. The margin is computed from the plateau four-point entries and a finite largest eigenvalue, with no unknown extension or antidegrading map. The tests use rational matrices, finite output compressions and rational scaled times. Uniform validity of the inequality remains unproved.
5. **PROVED.** For $0<h\le1/11.85$, (12) simultaneously bounds $Q,P_{\rm priv},Q_{\leftrightarrow}$. For $A_*=100\cdot32^7$ and $b(s)=1+\log(2s)$ the respective time laws are bounded by $O_{h,S}(b(s)^{19}s^{-1/(4A_*+10)})$ at instants and $O_{h,S}(b(s)^{11/2}/s)$ for windows. The exponent $\delta/2$ of REPORT23 is therefore improvable. The two-way capacity is positive throughout these decays. Both private and two-way quantum capacities vanish at a trace-preserving EB plateau. Whether the unassisted private capacity vanishes at large finite times on the plane remains open. Antidegradability, if established, would imply its vanishing.

6. **PROVED (one-use obstruction).** If $0<h\le2^{-512}$, every fixed mixed input on a bond has strictly negative coherent information for all sufficiently late instants and windows. Equation (14) gives the finite-time test and the quantitative bound on the smaller input eigenvalue of any surviving positive one-use code. This excludes the uniform two-site test even with arbitrary deterministic decoding of all rows.

## 2. Notation and scope

| Symbol local to this report | Meaning or change of convention |
|---|---|
| $N_s$, $\Gamma_s$ | Restricted instantaneous or ordinary-window channel, and its **normalized, reference-first** Choi state. Thus a reference block is $N_s(E_{ij})/n$, where $n=|S|$. This reverses the order in d-structure. |
| $a,s,z$ | Terminal hopping time, terminal disorder time, time fraction. Use $z=1$ or $z$ uniform on $[0,1]$; in both cases $a=hs$. |
| $B,B',\mathsf R$ | Whole receiver, its copy, and a finite reference. $P_S$ is the projection onto the input sites in the receiver. |
| $b_i,c_i,D_i,L,l_0,\eta$ | Clean horizontal output mode, scalar propagation coefficient, individual vertical distances, minimum distance, height spread, and time-averaged $z^{2L}$. |
| $Q_{\leftrightarrow},P_{\rm priv}$ | Entanglement transmission with unlimited public two-way classical assistance; private classical communication without assistance, with the full complementary output available to Eve. |
| $N$, $b(s)$ in §7 | Auxiliary finite box dimension and a logarithmic factor; $N_s$ still denotes a channel. |

Use the Gaussian model and reserved physical quantities of the dictionary. A zero-duration window denotes the identity. It suffices to treat positive times: complex conjugation of the propagators conjugates all codes, tests, and extensions. The repaired separable-output convention of REVIEW23 §1 defines coherent information by finite-reference conditional entropy. Ids j-row, j-late and j-box below refer to the refereed REPORT23/REVIEW23 statements.

## 3. Coherence of a distant row

**Statement.** Exchange axes so two different launches have different horizontal coordinates $x_i$. Let $P$ project to the row in Summary 1, identify it with $\ell^2(\mathbb Z)$ and put $b_i=e^{\mathrm ia A_x}|x_i\rangle$ for horizontal adjacency $A_x$. The formulas also apply to launches at the same horizontal coordinate, without orthogonality of their modes. Write
$$
 d_L^*=e^{a^2/(L+1)}-1,\qquad
 e_L=d_L^*+s\sqrt{2/(L+2)}+(l_0+2a)u_L,\qquad
 m_L=d_L^*+s^2/(L+2)+(l_0+2a)v_L,                 \tag{1}
$$
where $u_L=v_L=0$ at an instant and
$u_L=\sqrt{2/[(2L+2)(2L+3)]}$, $v_L=1/(2L+2)$ for a window.

⟨1⟩1. On a single horizontal layer write $U_y(w)$ for its sample propagator at physical time $w$ and $U_0(w)=e^{\mathrm iJw A_x}$ for the clean propagator. Then
$$
 \|\mathbb E U_y(w)-U_0(w)\|\le \sigma^2 w^2/2 .                 \tag{2}
$$
First clip each $v_x$ symmetrically at a finite level. Expand around $U_0$ to first order in the diagonal $V=\sigma\operatorname{diag}(v_x^{\rm clip})$ using Duhamel twice, with the exact propagator between the two insertions in the remainder. The linear term averages to zero. On unit test vectors the absolute mean integrand in the remainder is bounded by the product of the rms norms of $V$ applied to two deterministic clean unit vectors (the middle propagator is unitary). Each rms norm is at most $\sigma$ by the second moments. The time triangle has area $w^2/2$. Removing clipping gives strong convergence of the unitaries: the diagonal groups converge strongly by dominated convergence of the squared site components, and the bounded-horizontal-hopping Dyson expansion around them has norm-summable bound $(2Jw)^k/k!$. Termwise strong convergence follows by repeated multiplication of uniformly bounded strongly convergent operators and dominated integration. Taking weak matrix elements and bounded expectations proves (2).

⟨1⟩2. Expand around the direct sum of the independent horizontal layer Hamiltonians, using only the bounded vertical hopping as perturbation. For displacement $D$ the terms with $k$ down steps have $D+k$ up steps. All interposed horizontal evolutions are unitary and vertical shifts identify the layers. The sum of their norm majorants after dividing by $|(\mathrm iaz)^D/D!|$ is
$$
 (az)^{2k}\,D!/[(D+k)!k!]\le [a^2/(D+1)]^k/k!.
$$
This follows by ordering $D+2k$ hops and choosing the $k$ down steps. Hence removing all $k>0$ costs at most $d_L^*$ in sample norm. Absolute norm summability also justifies the expansion for the unbounded diagonal Hamiltonian.

⟨1⟩3. The normalized monotone term is a simplex average of a product of $D+1$ unitaries on distinct layers, with nonnegative dwell times $w_j$ summing to $z|t|$ (or $zT$). For fixed $w_j$, independence factors its weak mean into the ordered product of mean unitaries: integrate one layer at a time against deterministic test vectors, using contraction and Fubini. Telescoping contractions and (2) compare this mean to $U_0(z|t|)$ with operator error $\sigma^2\sum w_j^2/2$. For a deterministic unit input the expected squared norm of the difference from the clean vector is twice one minus the real overlap, hence at most $\sigma^2\sum w_j^2$. The uniform simplex average of $\sum w_j^2$ is $2(z|t|)^2/(D+2)$: each of the $D+1$ normalized spacings has second moment $2/[(D+1)(D+2)]$ by integration of its beta density (for a single spacing it is one). Jensen for the squared norm and the bound of step 2 give an rms error at most $d_L^*+s\sqrt{2/(L+2)}$ and mean-vector error at most $d_L^*+s^2/(L+2)$.

⟨1⟩4. Divide the projected column from launch $i$ by $c_i z^L$ and denote the resulting random horizontal vector by $b_i+g_i$; omit the null endpoint $z=0$. Its additional factor $z^{D_i-L}$ lies in $[0,1]$. The change from $z^{D_i-L}U_0(z|t|)|x_i\rangle$ to $b_i$ costs at most $(l_0+2a)(1-z)$ by $1-z^k\le k(1-z)$ and $\|A_x\|\le2$. Under the tilted probability $z^{2L}d\mathbb P(z)/\eta$, the first and rms moments of $1-z$ are precisely $v_L,u_L$. Thus $\|\mathbb E g_i\|\le m_L$ and $(\mathbb E\|g_i\|^2)^{1/2}\le e_L$ under the tilted time and original field law. This sharpening of j-row exploits independence of an entire new layer at each monotone step.

⟨1⟩5. Put $k_L=2m_L+e_L^2$. For either time law,
$$
 \left\|\frac{P N_s(E_{ij})P}{c_i\bar c_j\eta}
          -|b_i\rangle\langle b_j|\right\|_1\le k_L.             \tag{3}
$$
Expand the outer product in step 4. Each linear term has trace norm at most $m_L$; Cauchy–Schwarz bounds the averaged quadratic term by $e_L^2$. For the row population $r_i=\operatorname{Tr}P N_s(E_{ii})$, this gives $|r_i/(|c_i|^2\eta)-1|\le k_L$. The full trace norm of the cross block is at most $\sqrt{r_i r_j}$ by Cauchy–Schwarz on the original sample outer products. At $k_L<1$ its ratio to this bound is at least $(1-k_L)/(1+k_L)$. At horizontal output sites $x,y$ the corresponding normalized entry differs from $b_i(x)\overline{b_j(y)}$ by at most $k_L$. This gives relative convergence for fixed sites with nonzero limiting mode amplitudes, including saturation against the two individual populations there. At zeros the estimate is absolute. The normalized Choi coefficients include the further common factor $1/n$.

## 4. Partial transpose, distillation and the conditioned channel

**Statement.** Let $J,\sigma>0$, $n\ge2$, and use the explicit $L$ in Summary 2. Define
$$
 p_* =\frac{2\eta}{|c_1|^{-2}+|c_2|^{-2}},\qquad
 y_* =\log 2-H_2(1/32)-(\log3)/32,                         \tag{4}
$$
where $H_2(x)=-x\log x-(1-x)\log(1-x)$. Both are strictly positive.

⟨1⟩1. Prepare the normalized pure input proportional to $\sum_{i=1,2}c_i^{-1}|i\rangle_{\mathsf R}|i\rangle_S$. Project the receiver to $\operatorname{span}(b_1,b_2)$ on the row, identify these orthonormal modes with qubit labels, and keep the outcome flag. The success vector before tracing field/time, divided by $\sqrt{p_*}$, differs from a Bell vector tensored with a unit flag by at most $e_L$. Indeed the ideal flag is $z^L/\sqrt\eta$, the two reference labels are orthogonal, and projection contracts the rms error in §3 step 4. The success probability is at least $p_*(1-e_L)^2$. Renormalizing adds at most $e_L$ in vector norm. The conditional two-qubit state $\omega$ thus has Bell overlap $f\ge1-2e_L$ by the pure-state trace half-distance bound and contraction. The same assertion holds with just the row projection if Bob decodes the orthogonal complement of the two modes to a fixed qubit state. The displayed choice of $L$ gives $d_L^*\le2/65536$, $s\sqrt{2/(L+2)}\le\sqrt{2/65536}$ and $(l_0+2a)u_L\le1/65536$; hence $e_L<1/64$.

⟨1⟩2. Here is the partial transpose directly on the selected block. In the ordering $11,12,21,22$, write $\omega=\left(\begin{smallmatrix}D&C\\C^*&E\end{smallmatrix}\right)$ with two-by-two output blocks. Reference transpose gives $\left(\begin{smallmatrix}D&C^*\\C&E\end{smallmatrix}\right)$. For the antisymmetric unit vector $w=(|12\rangle-|21\rangle)/\sqrt2$,
$$
 \langle w,\omega^{T_{\mathsf R}}w\rangle=
 (\omega_{12,12}+\omega_{21,21}-2\Re\omega_{11,22})/2
 =1/2-f\le-15/32 .                                            \tag{5}
$$
The ideal block has partial transpose equal to half the swap, spectrum $1/2,1/2,1/2,-1/2$. The filtered input is obtained from the full normalized Choi test by a diagonal reference filter supported on the pair, scaled to a contraction. Reference filtering acts by conjugated filters after partial transpose and output projection commutes with reference transpose. Pulling $w$ back supplies a Schmidt-rank-at-most-two negative direction of the original Choi state. A product vector has nonnegative expectation on its partial transpose, so the rank is two. The reference filter on the Choi state has positive probability since both $c_i$ are nonzero.

⟨1⟩3. Bob tells Alice which independent trials succeeded. Bilateral Pauli twirling gives a Bell-diagonal distribution with first weight $f$; its entropy is at most $H_2(1-f)+(1-f)\log3$ by the chain rule. The one-way hashing protocol for Bell-diagonal qubit pairs yields $\log2$ minus this entropy per successful pair. The law of large numbers allows any retained fraction below the success probability and the supremum gives
$$
              Q_{\leftrightarrow}(N_s)\ \ge\ p_*(1-e_L)^2 y_* .       \tag{6}
$$
Here $y_*>0$: use $H_2(x)\le x(1+\log(1/x))$ and $1+\log96<  16\log2$. Teleportation converts distilled entanglement to quantum transmission with the allowed discussion. This protocol applied to copies of the Choi state includes the extra positive reference-filter probability of step 2, proving distillability there too. At zero time a Bell pair transmits directly. The hashing theorem used is Bennett, DiVincenzo, Smolin and Wootters, *Mixed State Entanglement and Quantum Error Correction*, §3.2.3, protocol and rate consulted in the [full text](https://arxiv.org/pdf/quant-ph/9604024).

⟨1⟩4. For a horizontal nearest-neighbour pair the row success effect is exactly a scalar on the input. Reflection in the vertical bond bisector commutes with the row projection and preserves the field law, so the two diagonal entries agree and its off-diagonal is real. For checkerboard sign $Z$, $H(-v)=-ZH(v)Z$. Reality of $H(v)$ gives $U(-v)=Z\overline{U(v)}Z$. Field symmetry therefore makes the effect's off-diagonal equal to minus its conjugate on this bond; it vanishes. The argument integrates over a window. With $D_1=D_2$ the test input is maximally entangled, up to a common phase. The normalized row operation is consequently a channel. After deterministic qubit decoding as in step 1 its coherent information at the uniform input is at least $y_*$: conditional entropy is concave, is invariant under the local unitaries in the bilateral twirl, and the twirled state has conditional entropy equal to its Bell entropy minus $\log2$. Data processing gives the same lower bound before decoding; the one-use coding lower bound follows from j-definitions (REVIEW23 §1). This shows non-antidegradability of the normalized successful channel.

⟨1⟩5. Write $\mathcal E$ for the **unnormalized** row-success operation and $F_b$ for a fixed orthogonal erasure flag state. If $2\mathcal E^*(I)\le I$, its channel with erasure on failure broadcasts by
$$
 X\longmapsto \mathcal E(X)\otimes F_b+F_b\otimes\mathcal E(X)
       +\operatorname{Tr}[(I-2\mathcal E^*(I))X]\ F_b\otimes F_b .
$$
Each term is CP, traces sum to $\operatorname{Tr}X$, and either marginal gives the desired erasure completion. On the horizontal pair the row probability is bounded by $|c_1|^2\eta(1+e_L)^2$, by step 1's rms argument before projection onto the two modes. This is below $1/2$ at the stated $L$: $L!\ge(L/e)^L$ by integration of $\log x$, and $ea/L\le e/(2\cdot65536)$ since $1+a^2\ge2a$. Discarding all other rows in this way therefore always costs the unassisted capacity for this test. The actual unmeasured channel retains those rows and their cross terms.

⟨1⟩6. The same bond conclusion holds for conditioning on the whole upper half-plane starting at that row. The half-plane has the two symmetries of step 4, so its effect is again a scalar. Its additional success mass divided by the first-row mass is at most
$$
 \left(\frac{1+e_L}{1-e_L}\right)^2\frac{q^2}{1-q^2},
 \qquad q=\frac{a}{L+1}.
$$
Indeed $|c_{L+k}/c_L|\le q^k$, the rms bound decreases with row distance, and the window factor $1/(2L+2k+1)$ decreases too. Positivity gives the same row population bounds on the uniform input. After projecting on the first row and deterministically replacing the other rows by a fixed qubit state, the Bell overlap is at least $(1-2e_L)/(1+[(1+e_L)/(1-e_L)]^2 q^2/(1-q^2))$. For the stated $L$, $q\le1/131072$, $e_L<1/64$, so it exceeds $15/16$. The entropy argument with $1/16$ in place of $1/32$ again gives strictly positive coherent information. The erased-complement broadcast also works since the total half-plane probability is at most $|c_L|^2\eta(1+e_L)^2/(1-q^2)<1/2$. This gives both operations explicitly for the half-plane escape named in the brief.

## 5. A necessary inequality from symmetry and the field vacuum

**Statement.** At any instant with $a,s>0$, set $K=\mathbb E[e^{-\mathrm itH}]|_S$ (the mean amplitude, a contraction from the input to the whole plane). If the restricted channel is antidegradable, then, as operators on $\ell^2(S)$,
$$
                       K^*K\ \le\ N_s^*(I-P_S).                     \tag{7}
$$
In the field dilation of d-memory (a) every antidegrading channel sends $|1\rangle\langle1|$ to a state supported outside $S$. This conclusion concerns an instant; the window flags in §3 concentrate at the endpoint without converging to a unit vector in the uniform time space.

⟨1⟩1. Write $f_{xi}(v)=\langle x|e^{-\mathrm itH(v)}|i\rangle\in L^2(\mathbb P)$. The d-memory field isometry maps $|i\rangle$ to $\sum_x |x\rangle f_{xi}$. If antidegradable, take a Stinespring isometry $W$ from the field space to $B'\otimes\mathcal K$ for its antidegrading map. A map initially defined on the minimal environment extends to its orthogonal complement by first pinching onto that subspace and its complement and replacing the latter by a fixed state. Write $W_k=(\langle k|\otimes I)W$. The $\mathsf R B'$ marginal of the broadcast Choi purification equals $\Gamma_s$. For $i,k\in S$, the antisymmetric vector $|i,k\rangle-|k,i\rangle$ is in the kernel of $\Gamma_s$, since $f_{ki}=f_{ik}$ samplewise by symmetry of the real Hamiltonian (complex conjugation interchanges the group and its adjoint). Contraction of the purification with this vector must therefore vanish. On its remaining receiver coordinate $x$ this reads
$$
                        W_k f_{xi}=W_i f_{xk}\quad\text{for all }x .       \tag{8}
$$

⟨1⟩2. Pick any pair and use the orientation in §3. Apply (8) to the array along successive distant rows. For equal launch heights divide both arrays by the common $c_i=c_k$. By §3 step 3 and $\|W_j\|\le1$ the left array approaches $b_i\otimes W_k1$ in row Hilbert norm and the right approaches $b_k\otimes W_i1$. Orthogonality of $b_i,b_k$ forces both $W_k1$ and $W_i1$ to vanish. For unequal heights choose a row above, with $i$ the closer launch. Divide (8) by $c_i$. The right array has norm at most $|c_k/c_i|(1+e_L)$, which tends to zero since $|c_k/c_i|\le[a/(L+1)]^{D_k-D_i}$. This forces $W_k1=0$. Repeating below the pair exchanges the closer and farther launch; the vertical expansion holds there by reflection. Thus $W_i1=0$ as well. Each site belongs to a pair, so the assertion holds for all of $S$.

⟨1⟩3. It follows that $0\le W^*(P_S\otimes I)W\le I-|1\rangle\langle1|$, since this positive contraction annihilates $1$. For any unit input $\psi$, the complement's vacuum mass is exactly $\|K\psi\|^2$ by its field-isometry formula. Testing the displayed order on its complementary state yields (7). For example, on a launch site the left side is a sum of squared mean amplitudes, the right side is the escape probability from $S$. The strict reverse inequality in any input direction rules out antidegradability. This is only a necessary test; it compares quantities for the unmeasured plane.

## 6. Exact reduction for the full receiver

**Statement.** Fix $0<h\le1/11.85$. Let $B_m$ be the sites in the smallest axis-aligned rectangle containing $S$, enlarged by $m$ layers, together with a single flag orthogonal to the sites. Allow $m=0,1,\ldots$. Denote by $\Gamma_{u,m}$ the Choi state with this output compression, at scaled time $u$ (instant or ordinary window). Define $\Gamma_{\infty,m}$ from the infinite-plane plateau. In $\mathsf R\otimes B_m\otimes B_m$ let $\mathcal V_m$ be the common kernel of the antisymmetric projectors on $\mathsf R$ and the $S$-subspace of each receiver. These projectors act as zero on receiver vectors outside $S$. For Hermitian $D$ on $\mathsf R\otimes B_m$ put
$$
 \Lambda_m(D)=\lambda_{\max}\left(\left. P_{\mathcal V_m}
     (D_{\mathsf R B}+D_{\mathsf R B'}) P_{\mathcal V_m}/2\right|_{\mathcal V_m}\right).
$$
Here each term acts identically on the absent receiver. Use the site and flag basis for rational real and imaginary entries. For either channel family the missing inequality is
$$
 \boxed{\ 
 \sup_{\substack{u\in\mathbb Q,\ u\ge s_0;\ m\ge0\\
       D=D^*,\ D\text{ rational},\ \|D\|\le1}}
 \left\{\operatorname{Tr}D(\Gamma_{u,m}-\Gamma_{\infty,m})
    -\big[\Lambda_m(D)-\operatorname{Tr}D\Gamma_{\infty,m}\big]\right\}\le0 .\ }  \tag{9}
$$
Existence of an integer $s_0\ge1$ satisfying (9) is equivalent to eventual antidegradability. For an individual time omit the time supremum and evaluate at that time. The plateau subtraction displays a nonnegative margin and is algebraically optional, so the single-time test itself applies at all strengths.

⟨1⟩1. All channel-dependent numbers in (9) are named four-point coefficients. Inside the rectangle the $(i,x;j,y)$ entry is $\mathbb E f_{xi}\overline{f_{yj}}/n$ with the applicable time mean. At the plateau replace the numerator by the d-structure (c) four-point moment. The flag block is $\delta_{ij}/n$ minus the sum of the same-site entries over the rectangle, and cross terms with the flag vanish. The kernel compression in $\Lambda_m$ uses only coordinate equalities, independent of disorder and time. The finite-time entries can alternatively be calculated by the paired ordered paths in d-hopping, proof step 1: length-$k$ single-column tails beyond order $k$ cost at most $\sum_{j>k}(4hu)^j/j!$ in norm. The diagonal phases average at fixed dwell vectors to $\exp[-\sigma^2\sum_x(l_x-l'_x)^2/2]$. Thus each individual test uses finite matrix algebra and absolutely convergent integrals with a factorial truncation bound; the time supremum is a uniformity problem.

⟨1⟩2. For a finite receiver, the convex compact set of possible averaged marginals of states supported in $\mathcal V_m$ has support function $\Lambda_m(D)$: maximizing the expectation over such states is taking the largest eigenvalue of the displayed compression. Averaging a state with its receiver swap leaves its averaged marginal unchanged and makes both marginals equal; $\mathcal V_m$ is invariant under that swap. An equal-marginal extension of the specified $\Gamma_{u,m}$ must be supported in $\mathcal V_m$ by the antisymmetric kernel in §5 step 1, preserved by truncation containing $S$ and time integration. Positivity turns zero expectation of each kernel projector into support in its kernel. Finite-dimensional separation now proves equivalence to $\operatorname{Tr}D\Gamma_{u,m}\le\Lambda_m(D)$ for every Hermitian contraction. Rational contractions are dense (shrink slightly before rounding). Both functionals change by at most the operator-norm change of $D$. This eliminates extension variables and includes **both** swap sectors of the triple space. The EB plateau has such an extension by preparing two copies of the output conditional on its measure-and-prepare outcome, so the square bracket of (9) is nonnegative.

⟨1⟩3. Necessity for the full lattice follows by applying the same truncation to both receivers of a broadcast extension. For sufficiency, suppose the test holds at every $m$ for one time. Embed all finite extensions in a common space with an extra fixed flag. Their two equal marginals converge in full trace norm to $\Gamma_u$, embedded with zero flag mass: if $q_m$ is the output mass outside the rectangle, the error is at most $2\sqrt{q_m}+q_m$. To see this, project a purification, subtract the two outer products using the vector difference $\sqrt{q_m}$ and then add the flag block of trace $q_m$. Here $q_m\to0$ by trace one; a deterministic upper bound is $\min(1,[\sum_{j>m}(4hu)^j/j!]^2)$ since all shorter paths stay in the rectangle for every launch. The extension states are relatively compact in trace norm. Indeed for any tolerance a finite output projection captures all but that tolerance of each marginal, uniformly for the sequence (first handle its tail by marginal convergence, then the finitely many early terms). Simultaneous compression to this projection on both receivers loses at most twice that mass by the projection union bound. The same purification estimate gives uniform finite-rank approximation in trace norm, hence total boundedness. A convergent subsequence has positive trace-one limit with both marginals $\Gamma_u$. The zero flag mass removes the extra flag from its support. Since the reference marginal is $I/n$, the limit is the normalized Choi state of a broadcast channel by finite-input Choi reconstruction. Dilating that channel gives a complement for the first receiver from which one can extract the second receiver by partial trace; Stinespring uniqueness gives an antidegrader on the original environment. Conversely an antidegrader applied to the environment gives a broadcast channel, whose receiver swap average is also a broadcast channel.

⟨1⟩4. Strong continuity of sample unitaries and bounded convergence give continuity of the finitely many compressed coefficients, also for time averages. Thus (9) for rational times implies every real time above the same threshold, by step 2 for each fixed test followed by step 3. Rounding a possible finite threshold upwards gives an integer threshold. No finite-box evolution appears in this equivalence; its finite objects are marginals of the true plane evolution.

## 7. A capacity upper bound from an entanglement-breaking majorant

**Statement.** For $s\ge2$ and $0<h\le1/11.85$, let $w$ be the side in sites of an enclosing square for $S$. Use the following explicit quantities (units and constants of p-window (1) and j-late):
$$
\begin{split}
 c&=2^{-3/7}\Gamma(1/14)/\sqrt\pi,\quad a_h=ch^{6/7}[1-(1-.5464)(11.85h)^{2/7}],\quad
 \nu=2.693851a_h,\quad \theta=-\log\nu,\\
 U_h&=16M(ch^{6/7}/a_h)3^{51}(4h+1)/(1-\nu)+4,\quad
 L_s=\lceil(8/\theta)\log(2s)\rceil,\quad N=(w+2L_s)^2,\\
 b_S&=4hs\sqrt{nU_h}\, e^{-\theta L_s/4},\quad
 K_s=4h+\sqrt{6\log(2s)},\quad
 G_N=2Ns^{-3}+2/s+64(K_s+1)N^2(1+\log s)/s .                 \tag{10}
\end{split}
$$
With $A_*=100\cdot32^7$, $C_*=2^{60}(1+h^2)$ put $\alpha=1/(4A_*+10)$, $v=s^\alpha$, $v_0=\max(4,4h,1/h)$. For $v\ge v_0$ let
$$
 \epsilon=\frac{(hv^{-A_*}/(4v+8h))^2}{8(vN)^2},\quad
 Y=2N(2s)^{-3}+32M^2(K_s+2)N^2/v+(C_*+2)/v+
                      2N^2\epsilon+1000N^4v/(s\epsilon^2).       \tag{11}
$$
For $v<v_0$ take $Y=2$. Then for either family,
$$
 \max(Q,P_{\rm priv},Q_{\leftrightarrow})\le\log(1+n^2 d_s/2),\qquad
 d_s=\min\!\left(2,\ 2b_S+
 \begin{cases}\sqrt n\,N^{3/2}Y &\text{instant},\\ 2G_N &\text{ordinary window}.\end{cases}\right) .       \tag{12}
$$
For $s<2$ one may simply take $d_s=2$. In fact the estimate controls adaptive distillation of private states as well.

⟨1⟩1. A finite-input channel $\mathcal N$ whose normalized Choi state $\Gamma$ is within full trace distance $d$ of that of an EB channel $\mathcal M$ has a CP upper bound $(1+n^2d/2)\mathcal M'$ for an EB channel $\mathcal M'$ (the prefactor can be smaller). Indeed take $D_+=(\Gamma-\Gamma_{\mathcal M})_+$ of trace at most $d/2$, and $Z=\operatorname{Tr}_{\mathsf R}D_+$. For a positive reference block matrix $D_+$ one has $D_+\le n I_{\mathsf R}\otimes Z$. To see this, on $\sum_i|i\rangle x_i$ write the quadratic form as the squared norm of $\sum_i D_+^{1/2}(|i\rangle x_i)$ and bound it by $n\sum_i\langle x_i,(D_+)_{ii}x_i\rangle$. Each diagonal block is bounded by $Z$. Thus $\Gamma\le\Gamma_{\mathcal M}+n I\otimes Z$, an unnormalized EB Choi matrix of a channel times $1+n^2\operatorname{Tr}Z$. The added map is a constant preparation multiplied by its trace weight. Positivity of the Choi difference implies CP order for arbitrary separable receiver since the input dimension is finite (decompose the positive trace-class difference into rank-one Choi vectors). This controls order on entangled inputs, even when the EB comparator has a finite-dimensional output support and the true channel has tails.

⟨1⟩2. Write $c_*=1+n^2\operatorname{Tr}Z$. In any protocol starting without shared entanglement and using $k$ independent channel calls interleaved by local operations and classical communication, the final state is bounded in operator order by $c_*^k$ times the state obtained with $\mathcal M'$ throughout. Induction uses complete positivity of each interleaving and of the channel difference in step 1 on arbitrary memories. The comparison state is separable across the parties: a use of an EB channel is a local measurement followed by conditional preparation on Bob's side. A Bell test of rank-$K$ maximally entangled target passes a separable state with probability at most $1/K$ by Cauchy–Schwarz on product vectors. Vanishing error thus gives $Q_{\leftrightarrow}\le\log c_*$, also bounding $Q$.

⟨1⟩3. The same test argument bounds private capacity, with local shield systems retained. For completeness take a private classical code with $K$ equiprobable messages. Purify its preparations at Alice and implement Bob's decoder isometrically, giving pure vectors $\psi_j$ with a coherent decoded register at Bob, local shields, and Eve. Start instead with their coherent sum controlled by a uniform superposition of labels retained at Alice. Its realization is a local encoder followed by the same channel calls. Let $p_j$ be the probability of correct decoding, $\xi_j$ Eve's unconditioned state, and $\beta_j$ her normalized state after correct projection. The mean $1-p_j$ vanishes and the mean trace distance of $\xi_j$ to a common $\xi$ vanishes by operational secrecy. For $p_j>0$, $\|\beta_j-\xi_j\|_1\le2(1-p_j)$ because tracing out the decoded register gives a mixture; choose anything at $p_j=0$. Hence the mean $\|\beta_j-\xi\|_1$ vanishes. Choose a purification of $\xi$ on the joint shield and Eve, padding shields if necessary. Uhlmann's purification characterization and the trace-distance fidelity bound give shield unitaries $V_j$ for which the correctly projected normalized vector is within squared norm $\|\beta_j-\xi\|_1$ of $|j\rangle$ times the corresponding twisted purification (arbitrarily small extra error suffices). Projecting and normalizing had squared vector cost $2(1-\sqrt{p_j})\le2(1-p_j)$ with a free phase choice. Orthogonality of Alice's labels and the squared triangle inequality therefore put the coherent global state at vanishing vector distance from the ideal twisted Bell pair times its purifying systems. The argument only uses trace-class states and finite key registers. One can pad the shield with a countably infinite idle space to extend purification isometries to unitaries.

The privacy test projects onto the Bell subspace twisted by $V_j$ on the diagonal key labels. It accepts the ideal with certainty. On a product vector with local expansions $\sum_j |j\rangle a_j$ and $\sum_j |j\rangle b_j$ its expectation is $K^{-1}\|\sum_j V_j^*(a_j\otimes b_j)\|^2\le1/K$ by the scalar Cauchy–Schwarz inequality and normalization. Convexity and trace-norm closure extend this to separable states. The operational protocol's acceptance tends to one, so $1-o(1)\le c_*^k/K$. This proves $P_{\rm priv}\le\log c_*$; the same calculation directly bounds any LOCC protocol targeting a private state. This use of the privacy test follows Wilde, Tomamichel and Berta, *Converse bounds for private communication over quantum channels*, §§3–4, private-state formulation and test consulted in the [full text](https://arxiv.org/pdf/1602.08898). Independently, if $\mathcal N$ is antidegradable, Eve can simulate Bob's entire classical decoder on a block. Reliability would allow her to recover the message with probability tending to one, whereas secrecy bounds her success by $1/K+o(1)$. Thus antidegradability forces $P_{\rm priv}=0$.

⟨1⟩4. Use the embedded finite-box plateau on the square of side $w+2L_s$ as $\mathcal M$. It is EB by simple spectrum and pinching (d-structure (a), j-late step C.1). On a common field and time flag the actual and cut-box Stinespring isometries differ by at most $b_S$ on the code: the boundary Duhamel term from each launch has rms norm at most $4hs\sqrt{U_h}e^{-\theta L_s/4}$, by h-spatial (c) applied on the cut side and the $4h$ crossing norm. Summing squared column errors bounds the operator norm squared; this is j-late step C.4. The resulting normalized Choi **full** trace difference is at most $2b_S$ by testing on a unit maximally entangled vector. This step compares two finite-time evolutions and requires no uniform plateau interior radius.

⟨1⟩5. For the instant use j-late, REPORT23 C steps 2–3, before fixing its free spacing parameter. Specifically for every $v\ge v_0$ the Gaussian high-energy and small-spacing exceptions cost $2N(2s)^{-3}+32M^2(K_s+2)N^2/v$ (p-rate step 1 with spacing $2/v$). For gradient of an ordered gap below $2\epsilon$ the return-weight bound of p-gap-measure (a) is $(C_*+2)/v$ after the two small marks have been cut at $1/(vN)$. The arithmetic-geometric mean of the four squared intensity marks bounds the absolute four-factor mark as in j-late C.2: explicitly use the fourth powers of the four eigenvector components divided in sum by four. Each corresponding squared intensity differs from the same-site product of intensities of the two levels by at most $2\epsilon$, since all their intensity differences are bounded by the gap-gradient norm. This adds $2N^2\epsilon$ after summing. The two Lipschitz cutoffs and integration by parts of j-late C.3 cost at most $1000N^4v/(s\epsilon^2)$ for any four sites. These ingredients require the displayed definition of $\epsilon$, $v\ge v_0$, and $s\ge2$; the later choice $v=s^\delta$ in j-late only evaluates their sum. Thus (11) applies entrywise to the **unnormalized** finite-box Choi difference. Below the threshold the trivial entry bound 2 suffices. For normalized Choi on dimension $nN$, the Hilbert–Schmidt norm costs at most $(nN)Y/n$ and the trace norm at most $\sqrt{nN}$ times that. This gives the instantaneous part of (12).

⟨1⟩6. For a window one can avoid multiplying the spacing estimate by the number of Choi entries. For fixed disorder in the box let $e_j$ be its ordered scaled levels and $g$ the minimum adjacent spacing. Form columns $z_j=(I\otimes P_j)|\mathrm{Bell}_S\rangle$ with $P_j$ its rank-one eigenprojections. They are orthogonal and $\sum_j\|z_j\|^2=1$. For column operator $Z_0$ their sample window Choi difference from the sample plateau is $Z_0 G Z_0^*$ where $G_{jj}=0$ and $G_{jk}=\int_0^1e^{\mathrm isz(e_k-e_j)}dz$ off diagonal. In any column $k$ the squared $\ell^2$ norm is at most $(2/(sg))^2 2\sum_{j\ge1}j^{-2}\le(4/(sg))^2$, using $|e_k-e_j|\ge g|k-j|$ and the integral bound $\sum j^{-2}\le2$. Orthogonality gives $\|G Z_0^*\|_2^2=\sum_k\|z_k\|^2\|G_{\cdot k}\|^2$. The Schatten product inequality with $\|Z_0\|_2=1$ now bounds the full trace norm by $4/(sg)$, also at most 2 by unit trace of both states. The expectation of $\min(1,2/(sg))$ is at most $G_N$, by d-windows proof of (6) (REPORT17 §5 steps 3–4): outside probability $2Ns^{-3}$, energy covering and the two-level estimate give $\Pr(0<g<b,\ \mathrm{energy\ good})\le16(K_s+1)N^2 b$ for $0<b\le1$. Integrate the layer cake with $b=2/(sy)$ for $2/s\le y\le1$, bounding the lower part by $2/s$. Simple spectrum holds almost surely. Therefore the averaged Choi full norm costs at most $2G_N$. Together with steps 1–4 this proves (12).

⟨1⟩7. To check the orders, $b_S\le h\sqrt{nU_h}/s$, $N\le[w+2+(16/\theta)\log(2s)]^2$. When $s\ge v_0^{4A_*+10}$ we have $4v+8h\le6v$ and
$$
 \epsilon^{-2}\le64\cdot6^4 h^{-4}N^4v^{4A_*+8},\qquad
 v^{4A_*+9}/s=1/v .
$$
Also $2N^2\epsilon\le1/v$ directly from (11). The last summand of $Y$ thus costs at most $64000\cdot6^4 h^{-4}N^8/v$. Multiplication by $N^{3/2}$ gives at most order $b(s)^{19}/v$; the spacing term has fewer log powers even with $K_s$. In the window term $G_N$ the log powers come from $N^2$, $K_s+1$ and $1+\log s$, giving $4+1/2+1=11/2$. Apply $\log(1+x)\le x$. Equations (10)–(12) give the constants and thresholds without asymptotic notation. At a trace-preserving EB plateau take $d=0$ in step 1. These estimates do not determine an equivalent, and the positive lower bound (6) applies to $Q_{\leftrightarrow}$ only.

## 8. A sufficient gluing inequality that keeps the cross terms

**PROVED (conditional construction).** There is also a one-sided test using the explicit j-box interior radius. It gives a broadcast map, if it passes, without measuring the actual output. Take any finite connected open square $B_0\supset S$ of dimension $N_0$ with at least one site $b\notin S$ in that square. In this section only use **unnormalized** Choi matrices. Split the true plane Choi matrix according to whether the output is inside or outside $B_0$:
$$
 C=\begin{pmatrix}U&V\\V^*&W_0\end{pmatrix},\qquad
 D_0=\lim_{\varepsilon\downarrow0}V(W_0+\varepsilon I)^{-1}V^*,\quad
 D_t=\begin{pmatrix}D_0&V\\V^*&W_0\end{pmatrix},\quad Z_t=\operatorname{Tr}_B D_t .
$$
Here $D_t$ is a tail **Choi operator** at the chosen instant or window. Let $U_0$ be the restriction of the **finite square's own plateau Choi matrix** to the inputs $S$. A sufficient inequality for antidegradability of the full plane output is
$$
          2\big\|U-D_0-Z_t\otimes|b\rangle\langle b|-U_0\big\|_2
                   \le \mu_{N_0} c_{N_0}.                          \tag{13}
$$
The norm here is Hilbert–Schmidt. $\mu_{N_0},c_{N_0}$ are exactly the finite grid and partial-trace singular-value constants of j-box (REPORT23 C, finite-square steps 2–3), including their dependence on $h$ and the box graph.

⟨1⟩1. Adding $\varepsilon I$ in the tail corner preserves positivity. Testing on $(x,-(W_0+\varepsilon I)^{-1}V^*x)$ gives $0\le V(W_0+\varepsilon I)^{-1}V^*\le U$. The increasing limit exists in norm on the finite core. The block with this prelimit in place of $U$ and $W_0+\varepsilon I$ in place of $W_0$ is positive by completing the square. Taking its operator-norm limit gives $D_t\ge0$, with $C-D_t=(U-D_0)\oplus0\ge0$. In particular $D_t$ is trace class. Both $D_t$ and $C-D_t$ inherit the antisymmetric input–output kernel on $S$ from $C$. The added blank term $Z_t\otimes|b\rangle\langle b|$ has that kernel too.

⟨1⟩2. Write $E=U-D_0-Z_t\otimes|b\rangle\langle b|-U_0$. This Hermitian operator is supported in the space of two-index arrays on $S\times B_0$ symmetric whenever both indices belong to $S$. The restriction $T_2=(P_S\otimes I)|_{\mathrm{Sym}^2 B_0}$ onto this space has a right inverse of norm at most $\sqrt2$: retain the entries with both indices in $S$, copy entries with exactly one index in $S$ into the reflected positions, and set entries with neither index in $S$ to zero. This doubles at most the squared vector norm. With that right inverse $L_2$, lift $E$ to $L_2 E L_2^*$ on $\mathrm{Sym}^2 B_0$ at Hilbert–Schmidt cost at most $2\|E\|_2$.

⟨1⟩3. Use j-box's finite-dimensional extension construction, which needs only a Hermitian perturbation of Hilbert–Schmidt norm at most $\mu_{N_0}c_{N_0}$ for **positivity**. Specifically its plateau extension on $\mathrm{Sym}^3 B_0$ is at least $\mu_{N_0}I$ there, and its partial trace right inverse has Hilbert–Schmidt operator norm $1/c_{N_0}$. Lift the correction of step 2 by this inverse and add it to the plateau extension. Inequality (13) gives positivity and permutation symmetry. Compressing the input to $S$ gives two identical marginals $U_0+E$. No trace-preserving requirement was made on this intermediate operation.

⟨1⟩4. To the resulting positive operator add $D_t$ on reference and first receiver tensored with the blank on the second, and its receiver swap. Their marginal sum is $D_t+Z_t\otimes|b\rangle\langle b|$, with the reference first in both terms. The final marginal is exactly $C$, including its cross entries $V$, so its input trace condition is exact. This gives a trace-preserving broadcast by Choi reconstruction. The potentially large term is $D_0$, involving an inverse on the tail. For instance even a positive scalar block $\left(\begin{smallmatrix}1&\sqrt q\\\sqrt q&q\end{smallmatrix}\right)$ has $D_0=1$ for every $q>0$. Small tail population and the Cauchy–Schwarz bound alone do not control this subtraction. Condition (13) is sufficient; the necessary-and-sufficient criterion is (9).

### One-use obstruction for the mixed bond input

**PROVED.** Suppose $S$ contains a nearest-neighbour pair $i,j$, $0<h\le2^{-512}$ and $s\ge2$. For any input state $\omega$ and $0\le r\le1$ with $\omega\ge(r/2)(E_{ii}+E_{jj})$,
$$
 I_c(N_s,\omega)\le -r h\ell/4+
 f_n\big(\min(1,nd_s/2)\big),\quad
 f_n(z)=2z\log n+(1+z)\log(1+z)-z\log z .                    \tag{14}
$$
In particular on a two-site bond a positive one-use rate requires $\lambda_{\min}(\omega)<2 f_2(\min(1,d_s))/(h\ell)$. For any specified $r>0$, replacing the final term of (14) by a quantity strictly below $rh\ell/4$ is an explicit sufficient late-time test. One can obtain a single terminal threshold without searching over an infinite tail, as detailed in step 4.

⟨1⟩1. On the auxiliary square from (10) the two sites have all four incident edges. Evaluate d-plateau's first-order channel at the uniform bond input with its standard purification. Write $p=\sqrt\pi h/2$ as in d-plateau. The receiver is diagonal. Measuring both reference and receiver sites gives conditional entropy of the reference equal to $(1-3p)H_2(p/(1-3p))$: the two launch-site outcomes have total mass $1-3p$ and posterior error $p/(1-3p)$, while each of the six exterior outcomes identifies its launch. Restoring coherences reduces the joint entropy in two blocks. The wrong internal pair has diagonal $(p/2,p/2)$ and off-diagonal $p/2$, saving $p\log2$. The correct pair has diagonal $((1-4p)/2,(1-4p)/2)$ and off-diagonal $p/2$. These entries follow from the action $E_{ij}\mapsto p(E_{ij}+E_{ji})$ on the bond and the diagonal one-hop columns (j-plateau, REPORT23 D.2). The correct block saves $(1-4p)L_2(p/(1-4p))$, where $L_2(q)$ is the relative entropy of $((1+q)/2,(1-q)/2)$ to uniform. Hence for this channel
$$
 I_c=-(1-3p)H_2\big(p/(1-3p)\big)+p\log2+(1-4p)L_2\big(p/(1-4p)\big).
$$
The inequality $L_2(q)\le q^2$ follows by bounding each logarithm of the likelihood ratio by that ratio minus one. For $p\le1/100$ the preceding display gives $I_c\le-p[\log(1/p)-2]$, since the entropy term costs at least $p\log((1-3p)/p)$ and $-\log(1-3p)+\log2+p/(1-4p)<2$.

⟨1⟩2. The true cut-box plateau differs from this channel by full diamond norm at most $h/100$ by d-plateau, including its uniform-on-patches threshold. The continuity estimate in j-definitions (Winter with the finite reference) costs at most $f_2(h/200)$. For $z\le1$, $(1+z)\log(1+z)\le2z$, so $f_2(h/200)\le h(\ell+9)/200$. Since $h/2\le p\le h$ and $\ell\ge512\log2$, the true plateau coherent information on the uniform bond is at most $-h(\ell-2)/2+h(\ell+9)/200\le-h\ell/4$.

⟨1⟩3. On the finite box the EB comparator is antidegradable. Its coherent information is convex in the input: the difference of the value at a mixture and the mean of the values is $\chi(B)-\chi(E)\le0$ by data processing from the environment to the receiver. Its value on any pure input is zero and hence all values are nonpositive. Splitting off the uniform bond state with weight $r$ proves the first term of (14) for the comparator. On a purification of any input the full trace difference between the true output and comparator output is at most $nd_s$: any such purification is obtained from the uniform Choi test by a reference operator of norm at most $\sqrt n$, up to a reference isometry. Use the same finite-reference conditional-entropy inequality to prove (14). Coherent information cannot increase on deterministic receiver processing, including measuring rows with outcomes retained. For the bond take $r=2\lambda_{\min}(\omega)$. This constrains a one-use proof of positivity and allows block codes.

⟨1⟩4. Here is one explicit threshold prescription for $r>0$. With $b=1+\log(2s)$, $D=[w+2+16/\theta]^2$, $B=h\sqrt{nU_h}$, and $K'=4h+2+\sqrt6$, (10)–(11) imply $N\le Db^2$, $K_s+2\le K'b$. For $s\ge s_* = \max(2,v_0^{1/\alpha})$ both time laws obey $d_s\le C b^{19}s^{-\alpha}$ with
$$
 C=2B+\sqrt n\,D^{3/2}
 [2D+32M^2 K'D^2+C_*+3+64000\cdot6^4h^{-4}D^8]
 + 4D+4+128 K'D^2 .
$$
Indeed $b_S\le B/s$ and in (11) use §7 step 7, bounding each term before the $N^{3/2}$ factor by its coefficient times $b^{16}s^{-\alpha}$. In (10) the window contributions have powers at most six. For $s\ge2$, $b\le4\log s$, hence $b^{19}s^{-\alpha/2}\le[152/(e\alpha)]^{19}$ by the maximum of $x^{19}e^{-\alpha x/2}$. Put $C'=C[152/(e\alpha)]^{19}$ and $z_* =\min(1/2,[rh\ell/(8(2\log n+3))]^2)$. For $z\le1$, $-z\log z\le\sqrt z$ by maximizing $-\sqrt z\log z$, and therefore $f_n(z)\le(2\log n+3)\sqrt z$. For every
$$
 s\ge \max\{s_*,[nC'/(2z_*)]^{2/\alpha}\}
$$
the entropy term in (14) is at most $rh\ell/8$. Thus every fixed mixed state on a bond fails as a positive-coherent-information code on this whole terminal interval, with the smaller eigenvalue setting its threshold.

## 9. Checks

1. **Closed form, row branching.** With $s=0$ interpreted as setting the diagonal coefficient to zero at fixed hopping time in the row expansion, each monotone horizontal product is exactly $U_0$. The entire clean projected column divided by $c_i$ for an instant is $b_i$ times $\sum_{k\ge0}(-a^2)^kD_i!/[(D_i+k)!k!]$. The first omitted term has modulus $a^2/(D_i+1)$, consistent with (1). These are infinite-plane identities and use no sampling.
2. **Closed form, scale of the assisted lower bound.** Let $D_{\max}=L+l_0$. Since $a\le D_{\max}$ at the selected $L$, $D_i!\le D_{\max}^{D_i}$ gives $|c_i|\ge(a/D_{\max})^{D_{\max}}$. Formula (4) gives $p_*\ge\eta\min_i|c_i|^2$. Thus both time laws obey $Q_{\leftrightarrow}\ge y_*(63/64)^2(a/D_{\max})^{2D_{\max}}/(2L+1)$. In particular the certified lower bound at fixed $h,S$ and $s\ge1$ has log loss at most of order $s^2\log(2+s)$, with the preceding formula specifying every constant. The large gap to (12) is unresolved.
3. **Exact algebra.** From the project root run

       nice -n 10 python3 theory/large_t/scratch26/check.py

   The script checks the reference-transpose witness identity on every matrix unit of the two-qubit block. It checks the factorial counts against independent up/down recursion, the window moment identities by polynomial integration, the erasure extension on every logical matrix unit at success probabilities $1/7$ and $1/2$, and the mixed-bond entropy blocks of (14) from the signed edge action on an open $5\times5$ square at rational weight $p=1/100$. These are checks of identities, not evidence about asymptotic lattice behavior.
4. **Endpoints.** A trace-preserving EB channel has $d=0$ against itself and (12)'s order argument gives zero even with two-way assistance. The erasure example of §4 has a distillable successful branch and zero unassisted private and quantum rates. These facts are consistent with (5). For $J=0$ the coefficients $c_i$ at distance $D_i>0$ vanish and the filtering argument does not apply; the exact finite-time positive unassisted answer in that case is j-zero.

## 10. What failed and what is there instead

Even keeping every row, (14) excludes a fixed mixed bond input at sufficiently strong disorder and late times. The two-receiver extension of the *erasure completion* is explicit, and the successful half-plane channel for a bond has positive coherent information. Together these statements rule out inferring a positive one-use rate by multiplying the row coherent information by its probability without feedback. Equation (8) exhibits a constraint that is lost on replacing the plane by a finite box. The scalar test (7) only excludes antidegradability when its order fails. Non-antidegradability by itself would still leave open the sign of regularized $Q$. For sufficiency, (13) identifies the core cost of retaining the tail–core coherences. Neither the finite-square threshold (C6) nor small normalized Choi distance controls that cost. Equation (9) is exact even when this particular gluing fails.

## 11. What to do next

1. **CONJECTURE (45%, subjective).** At sufficiently small fixed positive $h$ the instantaneous channel on a bond eventually satisfies (9). For the ordinary window my odds are 50%. The concrete estimate to seek is dominance of the finite-time four-point correction by the bracket of (9), uniformly over receiver rectangles. A more restrictive route is to bound the regularized inverse in (13) from the Gram vectors of the sampled propagator (integrated against the Gaussian law), and compare the resulting core with a positive bulk extension. I assign 15% odds to (13) itself sufficing at all large times for some choice of core on the bond.
2. **CONJECTURE (80%, subjective).** The assisted lower bound (6) is quantitatively improvable at fixed certified $h$ for large times. A proof would require a controlled block with useful partial transpose and larger success mass than the nearly clean, monotone-row construction. The square-root and mean-vector estimates (1) specify which errors must be improved if that geometry is retained.

No sampling was used. All statements labelled PROVED are report-level claims for independent review.
