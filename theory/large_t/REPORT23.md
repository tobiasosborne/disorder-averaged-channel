# Information transmission by the disorder-averaged channel on a finite site alphabet

## 1. Summary

All rates are **nats per independent use**. The field is static during one use and drawn afresh for the next. The receiver has the whole ambient lattice or open box. The following are author labels for referee review.

1. **PROVED (A).** For zero hopping let $q=e^{-b}$, $b=\sigma^2t^2$, and let $L_n(q)$ be the relative entropy to uniform of the vector with entries $(1+(n-1)q)/n,(1-q)/n,\ldots,(1-q)/n$. Then $Q=P_{\rm priv}=L_n(q), C=\log n, C_E=\log n+L_n(q)$. The same formulas hold for an ordinary window with $q=\sqrt\pi\operatorname{erf}(s)/(2s)$, $s=\sigma T$. For $n>1$ every finite instant and window has positive quantum capacity. Its late-time equivalents are $(n-1)e^{-2b}/2$ and $(n-1)\pi/(8s^2)$.
2. **PROVED (B).** At fixed $b<\infty$, (B1)–(B4) give finite-matrix first variations of coherent information for every fixed input and of Holevo information for every fixed finite ensemble. Both linear corrections vanish for the uniform site code. A physical degrading channel has diamond error at most $1000(Jt)^2 e^{2b}$ for $|Jt|\le e^{-b}/8$. Equation (B5) gives a two-site coding lower bound. Equation (B6) encloses regularized capacity to $o(|Jt|)$ by a single finite optimization.
3. **PROVED (C).** For $0<h\le1/11.85$, any fixed finite $S$ on the plane, the instantaneous and ordinary-window quantum capacities go to zero. Explicit bounds (C1)–(C4) give respectively $O_{h,S}(s^{-\delta/2})$ and $O_{h,S}((1+\log(2s))^{11}/s)$, where $s=\sigma |t|$ or $\sigma T$, $\delta=1/[16(100\cdot32^7+10)]$. The atomic plateau channel has zero capacity wherever it preserves trace, in particular throughout that range. **REFUTED.** Both a positive fixed-$h$ capacity floor and a nonzero inverse-logarithmic leading term contradict these bounds.
4. **PROVED (finite-time death on a box).** For every fixed finite connected open square box, every $J,\sigma>0$, and every subcode, both channels are antidegradable beyond the explicit time (C6). The estimate depends on the box. On the plane at every positive hopping and disorder, (C7) proves that no finite instant or window is EB for $n>1$. Finite-time antidegradability and finite-time death of unassisted capacity there remain unresolved.
5. **PROVED (D).** Put $p=\sqrt\pi h/2$, $0<h\le2^{-64}$, $m=2|E(S)|/n$, and $k_y=|\{i\in S:i\sim y\}|$. On the plane and induced patches, through order $h$,
   $$
   C=\log n-pm(1-\log p)-\frac p n\sum_{y\notin S}k_y\log k_y+o(h),
   \qquad C_E=C+pm\log2+o(h).
   $$
   The uniform site ensemble attains $C$ to $o(h)$. The maximally mixed input attains $C_E$ to $o(h)$. Equations (D1)–(D4) bound the errors, including when there are no internal edges.
6. **PROVED (E).** For equal priors the optimal plateau discrimination error is within $D(h)/2$ of half the overlap of the two one-hop population columns in (E1). The coefficient of $p$ in the error is 1 on a bond, $1/2$ at axial graph distance two, 1 at diagonal graph distance two, and zero beyond two on the plane. Equation (E2) gives an all-distance test using the measured populations and an escape-probability bound. The exact Helstrom formula involves four-point coefficients.

## 2. Notation and information-theoretic inputs

| Local symbol | Convention |
|---|---|
| $S,n,S^+$ | Input sites, their number, and their closed one-step neighbourhood in the ambient graph. |
| $s,a,b$ | Disorder time $\sigma\lvert t\rvert$, hopping time $J\lvert t\rvert$, and $s^2$. Use $T$ for windows. In B, signed $a$ varies at fixed $s$. |
| $\omega,H_{\rm vN},H_{\rm cl}$ | Density matrix, von Neumann entropy, Shannon entropy. The dictionary's $H,\rho,A,d,R$ retain their meanings. |
| $P_i,E_{ij},\Delta$ | Site state, matrix unit, site pinching. $N$ below denotes a channel or, in C, a box dimension, as indicated. |
| $g(z), f_k(z), u_k(z)$ | $g(z)=(1+z)\log(1+z)-z\log z$, $f_k(z)=2z\log k+g(z)$, $u_k(z)=2z\log(2k)+2g(z)$. $0\log0=0$. |

**PROVED (tools used below, including their dimensional scope).** Winter's Lemma 2 gives the variation of $H(A|B)$ at trace half-distance $z\le1$ as at most $f_{\dim A}(z)$, with arbitrary conditioning system. Shirokov's Proposition 5, (34), gives the variation of regularized $Q$ at input dimension $n$ as at most $u_n(\beta)$, with channel Bures distance $\beta$ bounded by the norm difference of common-environment Stinespring isometries or by the square root of the **full** diamond distance. The estimates below use common isometries to bound the Bures distance. I consulted the theorem statements and adjoining proofs in the full texts. [Winter](https://arxiv.org/pdf/1507.07775), [Shirokov](https://arxiv.org/pdf/1604.00568).

We use the HSW, entanglement-assisted and quantum coding formulas in Shirokov (73)–(76), which give regularized maximum Holevo information, single-use maximum $I(R:B)$, and regularized maximum $I_c=-H(R|B)$, respectively. Here $R$ in information formulas denotes a purifying reference, local departure from spatial radius. Concavity of channel mutual information follows by purifying a mixture with a reference flag and applying data processing after measuring that flag, giving at least the mean constituent mutual information. For finite-dimensional degradable channels we use the private and quantum coding formulas in Winter–Yang, (6),(7), Lemmas 2–3. For finite-dimensional entanglement-breaking (EB) channels we use Shor's Theorem 2, additivity of maximum Holevo information with any channel. I consulted these statements in the full texts. [Coding formulas](https://arxiv.org/pdf/1610.08870), [Winter–Yang](https://arxiv.org/pdf/1505.00907), [Shor](https://arxiv.org/pdf/quant-ph/0201149).

**PROVED (finite-output approximation).** Shirokov notes an infinite-output coding assumption in footnote 5 of Proposition 5. For the finite-input operational comparisons here one can instead truncate both outputs with the same postprocessing (project onto an increasing finite subspace and replace discarded mass by a flag). For any fixed operational finite-block code its error converges to the original error by trace-norm convergence on its finite block, including references. More precisely for any fixed truncation the rate cannot increase, and any fixed block with high entanglement fidelity can be reused as a finite-output logical channel. Its coherent information on the uniform code is at least the log code size minus $f_k(\sqrt{1-F_e})$ for code dimension $k$, by purification, trace-distance contraction and Winter's bound. The analogous classical block gives a classical rate by decoding to a $k$-symbol alphabet, for which error $\varepsilon$ gives conditional entropy at most $H_{\rm cl}(\varepsilon,1-\varepsilon)+\varepsilon\log k$ by adjoining the error indicator. This proves convergence of operational $Q,C$ as truncations grow (take a good block first). The direct part of the one-shot lower bound $Q\ge I_c$ also follows by truncation, by Winter with the original finite reference. For $C_E$, apply the finite-output coding formula and Winter on the finite reference, uniformly over inputs because convergence on finitely many input matrix units implies diamond convergence. For the operational upper bound one can use the mutual-information converse on a fixed code, or truncate a good assisted block and reuse its finite classical logical channel with fresh entanglement. Thus output truncation followed by the finite-dimensional inequalities suffices. For Bures comparisons a common output postprocessing preserves the isometry norm bound by composing its isometry. The analogous finite approximation preserves EB. We use the finite-block flag argument also to pass $C=\chi^*$ for EB to arbitrary separable output since each truncation has this equality and postprocessing never increases $\chi^*$.

## 3. Proofs

### A. Zero hopping

**PROVED.** For $J=0$, Summary 1 holds on every ambient graph.

⟨1⟩1. The characteristic function of $v_i-v_j\sim N(0,2)$ multiplies $E_{ij}$, $i\ne j$, by $q=e^{-b}$. Diagonals stay fixed. Time integration replaces $q$ by the displayed window mean, with value 1 at zero. Write $V|i\rangle=|i\rangle e_i$ for unit vectors of Gram matrix $(1-q)I+q\mathbf1\mathbf1^*$. Measuring the output site and preparing $e_i$ gives the complementary channel, proving degradability.

⟨1⟩2. $I_c=H_{\rm vN}(B)-H_{\rm vN}(E)$ is concave because the difference between its mixture value and the mean is the Holevo information loss under degrading. On two uses its excess above the sum of its marginal values is $-I(B_1:B_2)+I(E_1:E_2)\le0$. Product optima give equality of maxima. For private information the difference of the receiver's and environment's Holevo informations is $I_c(\omega)-\sum p_i I_c(\omega_i)$. Concavity and vanishing coherent information on pure inputs give $I_c(\omega_i)\ge0$, and a pure ensemble attains the upper bound at its mean. These arguments apply to tensor powers. The coding formulas give $Q=P_{\rm priv}=\max I_c$.

⟨1⟩3. Twirling input phases and permutations preserves the objective under each conjugation and gives $I/n$. Concavity proves optimality for both $I_c$ and $I(R:B)=H_{\rm vN}(\omega)+I_c$. At $I/n$ the environment spectrum is that of the Gram matrix divided by $n$ (the two products of a column matrix with its adjoint). Orthogonal sites convey $\log n$ exactly and input Holevo information bounds any block rate by $\log n$ per use.

⟨1⟩4. Relative entropy vanishes exactly at uniformity. Expanding $(1+x)\log(1+x)$ gives $L_n(q)=(n-1)q^2/2$ with absolute error at most $\frac{2}{3n}[(n-1)^3+n-1]q^3$ for $(n-1)q\le1/2$, since the third derivative has magnitude at most 4. This yields the equivalents. For $n=1$ all rates are zero.

### B. Fixed disorder time and small hopping

**PROVED.** The following formulas apply on the infinite plane and any induced patch. Take $t\ge0$. Conjugation gives the negative-time case. At fixed $b$ use the one-hop expansion of REPORT17 §6 step 1 and §8 step 4. The fixed-positive-$a$ Bessel limit of §6 has $b\to\infty$.

⟨1⟩1. In the field Hilbert space put $e_i(v)=e^{-isv_i}$, $w_{ij}=\int_0^1e^{-is[zv_i+(1-z)v_j]}dz=w_{ji}$,
$c=\langle e_j,w_{ij}\rangle=\int_0^1e^{-bz^2}dz$ for neighbours. For the direct-integral isometry write
$$
 V_0|i\rangle=|i\rangle e_i,\qquad V_1|i\rangle=\mathrm i\!\sum_{j\sim i}|j\rangle w_{ij}. \tag{B1}
$$
The ordered hopping expansion gives $\|V(a)-V_0-aV_1\|\le 8a^2$ by twice iterating Duhamel with unitary remainder and $\|A\|\le4$. Also $\|V_1\|\le4$, $V_0^*V_1+V_1^*V_0=0$ by differentiating isometry. The isometry
$$
 W=(V_0+aV_1)(I+a^2 V_1^*V_1)^{-1/2} \tag{B2}
$$
is within $16a^2$ of $V(a)$ since the polar normalization costs at most $\sqrt{1+16a^2}-1\le8a^2$. Restrict columns to $S$ before taking the polar factor. The output factors for $W$ lie in $S^+$ and the span of the displayed vectors. Every environment inner product is an integral over at most two unit intervals of $\exp[-b\|l-l'\|^2/2]$ for the corresponding dwell fractions. This gives explicit finite matrices even at singular input states.

⟨1⟩2. Compute $I_c$ or any Holevo quantity with $m_0$ fixed ensemble labels using $W$ instead of $V(a)$. The absolute errors are respectively
$$
 f_n(z),\quad f_{m_0}(z),\qquad z=\min(1,16a^2), \tag{B3}
$$
by Winter on the reference or classical label. In particular these are first-order formulas with explicit sublinear-in-$|a|$ errors. To extract the coefficient, for a state $Z$ at $a=0$ and its derivative $Z'$ put $D_S(Z,Z')=-\operatorname{Tr}_{\mathrm{supp}Z}(Z'\log Z)$ (compress both factors). For any direct or purified output use $Z'=\operatorname{Tr}_{\rm env}(V_1\omega V_0^*+V_0\omega V_1^*)$, tensoring identities when needed. Denote the direct and purified output entropy derivatives by $d_B(\omega),d_{RB}(\omega)$. The linear coefficients are
$$
 I_c'=d_B(\omega)-d_{RB}(\omega),\qquad
 \chi'=d_B(\omega_{\rm av})-\sum_j r_j d_B(\omega_j). \tag{B4}
$$
Indeed $W$ is real-analytic in real $a$ near zero. In the kernel of $Z$ the compressed derivative vanishes by positivity for both signs. The small eigenvalues are $O(a^2)$ by the min-max principle on that kernel, so their entropies have zero derivative. On the isolated positive spectrum differentiation of the trace of $-z\log z$ gives the support trace formula (integrate the resolvent around this spectrum and use cyclicity). Its extra $-\operatorname{Tr}Z'$ term vanishes. For site inputs and uniform site mixture the checkerboard conjugation takes $a$ to $-a$, also for a purification by conjugating its reference. All these entropy functions are even, giving zero in (B4). Bounds (B2),(B3), with unexpanded finite matrices, avoid input-dependent lower spectral cutoffs.

⟨1⟩3. There is a first-order degrading map. On the *whole output* start with $T_0|i\rangle=e_i\otimes|i\rangle$ (environment then site flag). Define
$$
 T_1|i\rangle=\frac{\mathrm i}{q}\sum_{j\sim i}(w_{ij}-ce_j)\otimes|j\rangle .
$$
Then $T_0^*T_1=0$ because $\langle e_j,w_{ij}\rangle=c$. $\|T_1\|\le8/q=:K_1$ by the degree bound and Cauchy–Schwarz. Normalize $T_0+aT_1$ as in (B2) and trace its site flag to get a channel $\mathcal D_a$. On $E_{ij}$ its derivative vanishes for nonedges and diagonal inputs. On a bond it is
$$
 \frac{\mathrm i}{q}[(w_{ij}-ce_j)e_j^*-e_i(w_{ij}-ce_i)^*].
$$
Here vector juxtaposition denotes an outer product. The derivative of the true complement on that bond is $\mathrm i(w_{ij}e_j^*-e_iw_{ij}^*)$ by (B1). It is zero on all other matrix units. The site diagonal of the direct derivative is $\mathrm i c(P_j-P_i)$ on that bond and zero otherwise. Thus $\mathcal D'_0 N_0+\mathcal D_0 N'_0=(N^c)'_0$ entry by entry. Both sides define bounded maps by their isometry formulas, giving equality on the whole trace class.

For clarity, the direct and complementary Taylor remainders in diamond norm are at most $32a^2$ each by differentiating unitary evolution twice with respect to the bounded hopping coefficient ($\|V'\|\le4,\|V''\|\le16$ by the one- and two-insertion formulas). For $|a|K_1\le1$ the degrading channel remainder is at most $3K_1^2 a^2$, since the unnormalized quadratic term costs $K_1^2a^2$, polar normalization costs at most $(1+\sqrt2)K_1^2a^2/2$. Use $\|N_a-N_0\|_\diamond\le8|a|$, $\|\mathcal D'_0\|_\diamond\le2K_1$ in the product expansion. The total is at most $(64+16K_1+3K_1^2)a^2\le1000a^2/q^2$. This certifies approximate degradability in an actual complement without asserting exact degradability.

⟨1⟩4. An explicit two-sided bound, valid without a smallness threshold, is
$$
 \max\{0,L_n(q)-f_n(z_1),\ I_c(W,I/n)-f_n(z)\}
 \ \le Q(\Phi_t|_S)\le \min\{\log n,L_n(q)+u_n(4|a|)\},\quad
 z_1=\min(1,4|a|). \tag{B5}
$$
Duhamel gives common-isometry distance $4|a|$ and half diamond distance at most $z_1$. Apply Shirokov on the upper side and Winter on the chosen purification on the lower. One may substitute any two sites belonging to $S$ and $n=2$ on the lower side, using the maximally mixed two-site input. Positive lower bounds certify an achievable memoryless quantum coding rate on that alphabet. For a window the same first comparison holds with $q=\sqrt\pi\operatorname{erf}(s)/(2s)$, Bures bound $4JT/\sqrt3$ by integrating squared isometry errors in a common uniform time flag, and half-diamond bound $\min(1,2JT)$ by integrating direct differences. In particular both channels have positive capacity in an explicit neighbourhood of zero when $n>1$ (the strict inequality in this test). Identity at time zero has $Q=\log n$.


⟨1⟩5. There is also a two-sided bound with error $o(|a|)$ and a finite single-use optimization. Put $m_1=5n+1$, $z_2=\min(1,(64+1000/q^2)a^2/2)$ and $J_W=\max_\omega I_c(W,\omega)$ using (B2) and the finite $n$-dimensional input state space. For $|a|\le q/8$,
$$
 J_W-u_n(16a^2)\ \le Q(\Phi_t|_S)
 \le J_W+u_n(16a^2)+2f_{m_1}(z_2). \tag{B6}
$$
In particular this compares regularized capacity to a finite-matrix quantity with error at most a constant times $a^2(1+|\log|a||)$ at each fixed $b,n$, with the explicit error in (B6). To verify it, the two complementary outputs of the true isometry and (B2) are within $32a^2$ in full diamond norm, as are their direct outputs. Postprocess $\mathcal D_a$ by projection onto the span of the at most $5n$ field vectors of (B1), flagging all discarded mass. This leaves the complement of (B2) intact and gives an approximate complement of (B2) with half-diamond error at most $z_2$, by step 3 and two triangle inequalities.

For a block input let $B_j,E_j$ denote the actual one-use marginals of (B2) and $F_j$ the simulated environmental marginal. The total correlation $\sum H_{\rm vN}(B_j)-H_{\rm vN}(B^k)$ cannot increase under local degrading maps because it is the relative entropy to the tensor product of its marginals. Compare it on $F^k$ and $E^k$. Each one-site entropy costs at most $f_{m_1}(z_2)$, and each replacement in the joint entropy costs the same by conditioning on the unchanged rest. Consequently the excess of block coherent information over its sum of one-site values is at most $2k f_{m_1}(z_2)$. The quantum coding formula on this finite model gives $J_W\le Q(W)\le J_W+2f_{m_1}(z_2)$. Shirokov with the actual isometry distance (B2) gives (B6). To evaluate the maximum on a finite grid, approximate a unit purification in $\mathbb C^{n^2}$ in vector norm $\zeta$, costing at most $f_n(\min(1,\zeta))$ on the conditional entropy, and optimize the finite grid of normalized vectors. Rounding real and imaginary coordinates to multiples of $\zeta/(4n)$ and normalizing costs at most $\zeta$ for $0<\zeta<1$ by the Euclidean norm bound.

### C. Late times and finite-time death

**PROVED (effective bounds on the plane).** The constants from p-window (1) are $c_0=2^{-3/7}\Gamma(1/14)/\sqrt\pi$, $a_h=c_0 h^{6/7}[1-(1-.5464)(11.85h)^{2/7}]$, $\nu=2.693851a_h$, $\theta=-\log\nu$, $U_h=16M(c_0h^{6/7}/a_h)3^{51}(4h+1)/(1-\nu)+4$. Suppose $0<h\le1/11.85$, $s\ge2$. Enclose $S$ in a square of side $w$ sites, enlarge by $L=\lceil(8/\theta)\log(2s)\rceil$ layers on each side and put $N=(w+2L)^2$. Intersect with the ambient open box if finite. Define
$$
 A_*=100\cdot32^7,\quad C_*=2^{60}(1+h^2),\quad v=s^\delta,\quad
 K_s=4h+\sqrt{6\log(2s)},\quad
 \epsilon=\frac{(hv^{-A_*}/(4v+8h))^2}{8(vN)^2}.
 \tag{C1}
$$
For $v\ge v_0=\max(4,4h,1/h)$ use
$$
 Y_N=2N(2s)^{-3}+32M^2(K_s+2)N^2/v+
 (C_*+2)/v+2N^2\epsilon+
 1000N^4v/(s\epsilon^2).
 \tag{C2}
$$
At earlier times one may use $Y_N=2$. For the window put
$$
 G_N=2Ns^{-3}+2/s+64(K_s+1)N^2(1+\log s)/s,\qquad
 b_S=4hs\sqrt{nU_h}\,e^{-\theta L/4}.
 \tag{C3}
$$
Then the instantaneous and window bounds respectively are
$$
 Q\ \le\ \min\{\log n,\ u_n(b_S)+2f_N(\min(1,n^2N^2 Z/2))\},
 \qquad Z=Y_N\ \text{or}\ G_N .
 \tag{C4}
$$
For $s<2$ use $\log n$. These rates concern a memoryless channel with unbounded output and fixed finite input. They rule out a nonzero inverse-logarithmic equivalent in time for quantum capacity.

⟨1⟩1. On the enlarged box, the coefficient of an off-level ordered pair $(j,k)$ for the matrix element $(x,y;i,l)$ is
$q_{jk}=u_j(x)u_j(i)u_k(y)u_k(l)$ times $\exp[is(e_k-e_j)]$. The sum of the absolute marks over all pairs is at most one by applying Cauchy–Schwarz separately to each eigenvector index. Dropping the oscillating part gives the finite-box plateau, an EB channel. REPORT17 §3 and REVIEW17 §8 item 1 justify the simple atomic formula and the EB property. A restriction to the input code preserves this property. Antidegradability gives $Q=0$ because on tensor powers the coherent information to the receiver is at most that to the purifying environment by data processing, and the two are opposites. Equivalently EB output on a maximally entangled test is separable, giving entanglement fidelity at most $1/k$ for a code of size $k$ under local decoding. On the plane the trace-preserving criterion, including the certified range, is REPORT17 §3.3 and h-spatial (c).

⟨1⟩2. The finite-box instantaneous off-level coefficient has magnitude at most $Y_N$ for **four arbitrary sites**. We give the extension of p-rate rather than substitute a population estimate for a channel estimate. For the minimum spacing below $2/v$, p-rate proof step 1 (the two-level count, valid at every $h$ in finite volume) costs the first two terms of (C2). On the remaining set remove pairs with $\mathcal G=\|\nabla(e_k-e_j)\|_2<2\epsilon$. For each site $r$, their return weight $\mathbb E\sum m_j(r)m_k(r)$, $m_j(r)=u_j(r)^2$, is at most $(C_*+2)/v$. Indeed if either mark is below $1/(vN)$ the dropped weight costs at most $2/v$ by completeness. Otherwise squared intensity ratios to $r$ differ at every site by at most $2\epsilon[vN+(vN)^2]$, by Hellmann–Feynman. The critical-event estimate of p-gap-measure (a) applies at $r$ with its exact $k(v)=(hv^{-A_*}/(4v+8h))^2$. The new ingredient is
$$
 |q_{jk}|\le\tfrac14[m_j(x)^2+m_j(i)^2+m_k(y)^2+m_k(l)^2].
$$
On this event either squared single-level mark is bounded by the return product at the same site plus $2\epsilon$, since $|m_j(r)-m_k(r)|<2\epsilon$. Summing gives the third and fourth terms of (C2), even for disjoint input and output pairs.

⟨1⟩3. Multiply the retained integrand by the two Lipschitz cutoffs of p-rate proof step 3 (zero up to $1/v,\epsilon$, one beyond $2/v,2\epsilon$). Their omitted parts are covered by step 2. On their support of variation the reduced inverse norm is at most $v$, so each coordinate derivative of any eigenvector in a real local normalized chart has norm at most $v$. The four-factor product is sign independent per eigenvector and has coordinate derivative at most $4v$. These are exactly the only mark estimates in the integration by parts of p-rate step 3. More explicitly, $|\partial_i\partial_l(e_k-e_j)|\le4v$, $|\partial_i\mathcal G|\le4v\sqrt N$, $|\partial_i g_{\min}|\le2$. Integrating along $\nabla g/\mathcal G^2$ costs at most $(11+12\sqrt N)v/\epsilon^2$ per coordinate and pair, including the mean absolute Gaussian derivative. The field extends by zero across the cut, as in that node. Sum over $N^3$ terms and divide by $s$ to get the last term of (C2). No localized-spectrum assumption enters steps 1–3 on a finite box. The ordinary-window factor is bounded by $\min(1,2/(s|e_k-e_j|))$. REPORT17 §5 step 4, (6), derives $G_N$ by integrating the minimum-spacing probability with this bound and total absolute mark at most one. Our energy cutoff is slightly larger, which only enlarges the stated upper bound.

⟨1⟩4. Couple the ambient channel to this one small box with the same field. On each launch column Duhamel and Minkowski in field $L^2$ bound the isometry norm difference at times $z\le s$ by $4hz\sqrt{U_h}e^{-\theta L/4}$. Indeed the cut bonds act only on the boundary of the small-box wavefunction, whose expected squared norm there is bounded by h-spatial (c) at distance at least $L$. The crossing hopping has norm at most $4h$. Summing squared column norms bounds the squared operator norm and gives $b_S$, also with a time flag for the window. Thus the cost to compare the two operational capacities is at most $u_n(b_S)$, independently of the size of the ambient output. In the small box the near-plateau diamond error is at most $n^2N^2Z$ by decomposing into input entry extractions and output matrix units, each of completely bounded trace norm one. For a finite output of dimension at most $N$, replacing a channel on one use in a tensor power changes $I(R:B^k)$ by at most $2f_N(z)$ at half diamond distance $z$. To verify this, write it as the difference of two conditional entropies of the replaced output given the other outputs, with and without $R$, plus the unchanged $I(R:B_{\rm rest})$. Telescope, subtract the fixed $H_{\rm vN}(R)$, optimize and divide by blocklength. This proves (C4) with finite-dimensional Winter continuity. It avoids an output-dimension factor for the ambient channel.

⟨1⟩5. For the exponents in Summary 3, $b_S\le h\sqrt{nU_h}/s$, $N\le[w+2+(16/\theta)\log(2s)]^2$. For $v\ge v_0$, $\epsilon^{-2}\le64\cdot6^4h^{-4}N^4v^{4A_*+8}$ and $v^{4A_*+9}\le s^{1/4}$. Hence (C2) is bounded by a polynomial in $1+\log(2s)$ times $s^{-\delta}$. Each coefficient is specified in (C1)–(C3). In (C4) use $g(z)\le z[1+\log(1+1/z)]$. The instantaneous log factors are absorbed by $s^{\delta/2}$. For example, $(\log s)^j s^{-\delta/2}\le(2j/(e\delta))^j$ for $j>0$. For windows $n^2N^2G_N=O_{h,S}((1+\log(2s))^{9.5}/s)$ and the entropy cost adds at most one log power. These are upper rates, with the displayed (C4) providing the all-time constants.

### C continued. A finite square has an antidegradable neighbourhood along this evolution

**PROVED.** Here $N\ge2$ is the fixed full box dimension, $J,\sigma>0$ arbitrary. All matrices in this proof use the **unnormalized** Choi convention. The following threshold is deliberately conservative.

⟨1⟩1. In $\mathcal H=\mathbb C^N$ put $V_j=\operatorname{Sym}^j\mathcal H$. Every instantaneous Choi matrix $C_s=\mathbb E|U\rangle\!\rangle\langle\!\langle U|$ is supported on $V_2$, since the sample propagator is transpose symmetric. So is every time average. The plateau has a positive extension
$$ X_\infty=\mathbb E\sum_j|u_j^{\otimes3}\rangle\langle u_j^{\otimes3}|,\qquad
 \operatorname{Tr}_3 X_\infty=C_\infty . $$
Reality of the normalized eigenvectors identifies the conjugate input factor with the same vectors. We bound the interior radius on this support.

⟨1⟩2. An explicit lower eigenvalue bound on $V_3$ follows from the connected graph. Form $\mathcal F=\{x/\|x\|_2:x\in\{1,2,3,4\}^N\}$, counting repetitions from the grid with multiplicity, and put
$$
 \gamma^2=\lambda_{\min,V_3}\left(4^{-N}\sum_{f\in\mathcal F}
 |f^{\otimes3}\rangle\langle f^{\otimes3}|\right).
$$
It is positive because a complex homogeneous cubic vanishing on the grid vanishes identically by interpolation, coordinate after coordinate. Thus for each unit $z\in V_3$ there exists $f$ with $|\langle z,f^{\otimes3}\rangle|\ge\gamma$. At $v_i^*=h(Af)_i/f_i$ the scaled Hamiltonian has null vector $f$ and spectral gap at least $b_*=h/(16N^2)$. In fact its form on a vector $f_i y_i$ is $h\sum_{i\sim j,\ i<j} f_i f_j |y_i-y_j|^2$. For weighted mean-zero $y$, $\sum f_i^2|y_i|^2=\frac12\sum f_i^2 f_j^2|y_i-y_j|^2\le N\sum_{\rm edges}|y_i-y_j|^2$ by coordinate paths of length at most $N-1$. Each $f_i\ge1/(4\sqrt N)$. This proves the claimed gap and simplicity of the ground state.

Set $r=\min(1,b_*\gamma/32)$ and $\mu=(\gamma^2/4)[2rM\exp(-(16h+r)^2/2)]^N$. In the cube $\max_i|v_i-v_i^*|\le r$ the lowest eigenvalue has magnitude at most $r$ and the eigenvector has perpendicular component at most $r/(b_*-r)$ by projection of its equation. Choose its sign toward $f$. The vector distance is at most $\sqrt2 r/(b_*-r)$ and the tensor cube distance at most three times this, below $\gamma/2$. Since $0\le v_i^*\le16h$, the probability of this cube is at least the displayed probability factor in $\mu$. The choice of cube may depend on $z$, but the lower bound is uniform. Testing each $z$ proves $X_\infty\ge\mu I_{V_3}$.

⟨1⟩3. The partial trace $T_*:\operatorname{Herm}(V_3)\longrightarrow\operatorname{Herm}(V_2)$ is onto. Its Hilbert–Schmidt adjoint compresses $B\otimes I$ to $V_3$. Vanishing of this compression implies $\|z\|^2\langle z^{\otimes2},B z^{\otimes2}\rangle=0$ for every complex $z$. Monomials $z^\alpha\bar z^\beta$ are linearly independent as polynomials in real and imaginary parts (invertible complex linear change of formal variables). All matrix entries in the occupation basis vanish. Set $c_N=\sqrt{\lambda_{\min}(T_*T_*^*)}>0$ on $\operatorname{Herm}(V_2)$ in orthonormal Hilbert–Schmidt coordinates. For an explicit computation, in the normalized symmetric occupation basis the trace matrix on units indexed by multi-indices $\alpha,\beta$ of sum three sends them to $\sum_j\sqrt{\alpha_j\beta_j}\,|\alpha-e_j\rangle\langle\beta-e_j|/3$, dropping zero terms. Both $c_N$ and $\gamma$ may equivalently be bounded below by the square root of $\det B/(\operatorname{Tr}B)^{k-1}$ for their respective positive Gram matrices $B$ of order $k$.

⟨1⟩4. If a Choi matrix on $V_2$ differs from $C_\infty$ in Hilbert–Schmidt norm by at most $\mu c_N$, then $X_\infty+T_*^*(T_*T_*^*)^{-1}(C-C_\infty)$ is positive since the correction has operator norm at most its Hilbert–Schmidt norm, bounded by $\mu$. The extension has both receiver marginals equal to $C$ by permutation symmetry. Its input marginal is the identity because $C$ is trace preserving. It is the Choi matrix of a broadcast extension. Dilating this channel gives a complement from which discarding all except the second receiver simulates the first. Minimal Stinespring uniqueness transfers this degrading operation to any complement. This proves the needed direction of Myhr–Lütkenhaus, Lemma 5, whose statement and purification proof I consulted in the full text. [Symmetric-extension criterion](https://arxiv.org/pdf/0812.3667)

⟨1⟩5. For an explicit time define $\eta=\delta/2$ and
$$
 B_N=2v_0+2N+32M^2(4h+2+\sqrt{12/\delta})N^2
       +C_*+3+64000\cdot6^4h^{-4}N^8 . \tag{C5}
$$
Each instantaneous Choi entry minus its plateau entry is bounded by $B_N s^{-\eta}$ for $s>0$. For $s<v_0^{1/\delta}$ use the trivial bound 2 and $2v_0$ in (C5). Above threshold apply (C1),(C2) with the actual fixed dimension. $\sqrt{6\log(2s)}\le\sqrt{12/\delta}\,s^{\delta/2}$, $2N^2\epsilon\le1/v$, and step C.5 controls the integration-by-parts term. The ordinary-window entry bound is $B_N s^{-\eta}/(1-\eta)$ by integration. A matrix with $N^2$ rows and columns has Hilbert–Schmidt norm at most $N^2$ times its largest entry. The instantaneous and window channels are therefore antidegradable on the entire box, and on restriction to every input code, once
$$
 \sigma |t|\ \text{or}\ \sigma T\ \ge
 \left(\frac{N^2 B_N}{(1-\eta)\mu c_N}\right)^{1/\eta}. \tag{C6}
$$
For restriction one precomposes the broadcast channel with the code embedding. For $N=1$ the result holds from zero. On the infinite lattice there is no uniform positive lower eigenvalue supplied by the grid argument.

### C continued. On the plane no finite instant or ordinary window is entanglement breaking

**PROVED.** For $J,\sigma>0$ on $\mathbb Z^2$ and every $S$ containing two distinct sites, the restricted channel and its ordinary window are non-EB at every finite time. This result holds at **all** disorder strengths. It gives a local, probabilistic entanglement witness. Step 3 explains why conditioning matters for its operational interpretation.

⟨1⟩1. Exchange coordinate axes if necessary so the two launches have distinct horizontal coordinates $x_1,x_2$. Choose a row $L\ge1$ vertical steps above the higher launch, at distances $D_1,D_2$ with minimum $L$ and maximum $L+l_0$. Fix terminal time $t_*>0$, $a=Jt_*$, $s=\sigma t_*$, and time fraction $z\in(0,1]$. Write $A_x$ for the adjacency on the horizontal line and $c_D(z)=(\mathrm i az)^D/D!$. Identify the target row with $\ell^2(\mathbb Z)$. For launch $i$, its projected sample column divided by $c_{D_i}(z)$ is within
$$
 E_L=\frac{e^{2a}[a^2e^{a^2}+s\sqrt{2a+2}]}{\sqrt{L+1}}
 \tag{C7}
$$
of the deterministic column $\exp(\mathrm i az A_x)|x_i\rangle$ in the norm of $L^2(\mathbb P;\ell^2(\mathbb Z))$.

⟨1⟩2. To see this expand in ordered hops around the random diagonal, as in REPORT17 §6.1. A path ending on the target row has $D+m$ up steps, $m$ down steps and $k$ horizontal steps. Sum the absolute simplex volumes, including both horizontal directions and all orderings, and divide by $|c_D(z)|$. The total for fixed $m,k$ is at most
$$
 \frac{[a^2/(D+1)]^m}{m!}\frac{(2a)^k}{k!}.
$$
Each random phase has modulus one, so this is also a bound in field and row Hilbert norm by triangle inequality. Dropping every $m\ge1$ costs at most $e^{2a}[\exp(a^2/(D+1))-1]$. For $m=0$ the path visits each vertical level in a single stretch. A given site occurs at most $k+1$ times among the $D+k+1$ dwell intervals. For uniform simplex dwell fractions, if $m_y$ intervals occur at $y$, their summed fraction $p_y$ satisfies $\mathbb E_{\rm simplex}\sum_y p_y^2=\sum_y m_y(m_y+1)/[(D+k+1)(D+k+2)]\le(k+2)/(D+k+2)$. This follows by integrating the squared fractions (individual second moment $2/[m(m+1)]$ and cross moment $1/[m(m+1)]$ for $m$ intervals). At fixed fractions the mean-square difference of the Gaussian phase from one is at most $s^2\sum_y p_y^2$ by $|e^{\mathrm i u}-1|\le |u|$. Minkowski and Jensen bound the cost of replacing all upward-only phases by one by
$s e^{2a}\sqrt{(2a+2)/(D+1)}$, using the concavity of the square root on the Poisson weights of mean $2a$. Without these phases the summed upward-only paths give exactly $c_D(z)e^{\mathrm i azA_x}|x_i\rangle$ because interleavings supply the binomial coefficient cancelling the ordered factorial. This proves (C7), using $e^u-1\le u e^u$.

⟨1⟩3. Prepare the normalized entangled input proportional to $\sum_{i=1}^2 c_{D_i}(1)^{-1}|i_{\rm ref}\rangle|\mathrm{launch}_i\rangle$. These two finite coefficients can be arbitrarily unequal. Condition the output on the row projection. Divide its unnormalized purification by the norm it would have if the two columns, after removal of their terminal factors and the common $z^L$, were $e^{\mathrm i a A_x}|x_i\rangle$. The ideal normalized vector factors into the maximally entangled vector on these two orthogonal outputs and the unit field/time flag proportional to $z^L$ (a point flag at $z=1$ for an instant). For the window the normalized squared flag measure is $(2L+1)z^{2L}dz$. At each time the discrepancy in each remaining column is at most $E_L+(l_0+2a)(1-z)$ because the extra factor is $z^{D_i-L}$, and $\|e^{\mathrm i az A_x}-e^{\mathrm i a A_x}\|\le2a(1-z)$. Orthogonality of reference labels makes the squared vector cost the mean of squared column errors. The resulting purification distance before its final normalization is at most
$$
 e_L= E_L+(l_0+2a)\sqrt{\frac{2}{(2L+2)(2L+3)}} .
$$
For an instant the last term can be dropped. Choose, for example,
$L=\lceil 400[1+e^{2a}(a^2e^{a^2}+s\sqrt{2a+2})+l_0+2a]^2\rceil$.
Then $e_L\le1/10$. The projected probability is strictly positive because the vector has relative norm at least $1-e_L$. Normalizing costs at most a further $e_L$ in vector norm. After discarding the flags the conditional state is within trace half-distance $2e_L$ of the ideal entangled state. Its overlap with the ideal projector is at least $1-2e_L>1/2$, whereas every product state has overlap at most $1/2$ by the two equal Schmidt coefficients. The bound extends to the closed separable states. Local projection cannot turn a separable state into an entangled state, proving the assertion. At zero time it follows from the identity. An antidegradable erasure channel illustrates the effect of conditioning. An erasure channel delivering the input with probability $r\le1/2$ broadcasts by delivering to exactly one of two receivers with probabilities $r,r$, flagging both otherwise. A heralded perfect transmission thus coexists with zero unassisted capacity.

### D. Classical and entanglement-assisted rates at the plateau

**PROVED.** Use the strong-disorder range of Summary 5. Write $d_i$ for the ambient degree of site $i$ (a subscripted local degree), $m_i=k_i$ for its degree inside $S$, and $u_i=1/n$ there. Define a stochastic matrix on $S^+\times S$ by
$$
 W_{yi}=(1-d_i p)\mathbf1_{y=i}+p\mathbf1_{y\sim i},\quad
 I(r)=H_{\rm cl}(Wr)-\sum_i r_i H_{\rm cl}(W_{\cdot i}),\quad
 b_i=D_{\rm KL}(W_{\cdot i}\|Wu). \tag{D1}
$$
In this section $W$ is a stochastic matrix. Put $z=\min(1,D(h)/2)$, where the full diamond bound in REPORT17 (4), refereed in REVIEW17 §8 item 3, is
$$
 B_*=200\cdot3^{51},\quad K_*=4h+\sqrt{8\ell},\quad
 D(h)=4\cdot81^6[10^8(1+K_*)h^{5/4}+4B_*h^4]
       +4\sqrt{B_*}\sum_{j\ge40}(2j+1)^6h^{j/8}.
$$
With $b=\max_i|b_i-\log n|$, $b'=\max_i|b_i+pm_i\log2-\log n|$ (local constants in this section only), one has
$$
 \begin{split}
 I(u)-f_n(z)\le C\le I(u)+\frac{b^2}{2(1-8p)^2}
             +\frac{16p^2}{1-4p}+f_{n^2+1}(z),\\
 I(u)+pm\log2-f_n(z)\le C_E\le I(u)+pm\log2
        +\frac{(b')^2}{2(1-8p)^2}+\frac{4p^2}{1-4p}+f_n(z).
 \end{split} \tag{D2}
$$

⟨1⟩1. Let $\Psi_0$ be the five-pinch plateau approximant of REPORT17 §4.9. Its direct output diagonal is $Wr$ for input diagonal $r$. On an internal bond $ij$ its output coherence is $2p\operatorname{Re}\omega_{ij}$, and it has no other off-diagonals. This follows on matrix units from the $p(X_e\,\cdot\,X_e-Z_e\,\cdot\,Z_e)$ correction. For a state $B$ of diagonal $D$ the entropy decrease from introducing off-diagonals obeys
$$
 0\le H_{\rm vN}(D)-H_{\rm vN}(B)=D_{\rm KL}(B\|D)
 \le\log\operatorname{Tr}(B^2D^{-1})\le\sum_{y\ne j}|B_{yj}|^2/D_{yy}. \tag{D3}
$$
Here $D_{\rm KL}$ on matrices denotes quantum relative entropy. Work on the diagonal support. Positivity removes all rows of zero diagonal. For the upper bound diagonalize both matrices separately and apply scalar Jensen to the log of the eigenvalue ratio with probabilities $\lambda_k(B)|\langle k_B,l_D\rangle|^2$. The last step is $\log(1+x)\le x$. The lower bound is nonnegativity of relative entropy. The output's cost in (D3) is at most $16p^2/(1-4p)$ by using $|\omega_{ij}|^2\le r_i r_j$, $(Wr)_i\ge(1-4p)r_i$, and at most four neighbours. The Holevo quantity exceeds its dephased version by at most this cost, since the average state's cost is subtracted. The dephased version is classical with labels feeding a random site and then $W$. Data processing bounds it by $I(r)$ at the average site distribution. Sending the sites realizes $I(r)$ for $\Psi_0$.

⟨1⟩2. The assisted optimizer for $\Psi_0$ may be taken diagonal because independent real site signs conjugate both input and output covariantly, and channel mutual information is concave. Purify the diagonal $r$ as $\sum_i\sqrt{r_i}|i,i\rangle$. Its joint output has a block on $\{|i,i\rangle\}$ of diagonal $(1-d_i p)r_i$ and off-diagonal $p\sqrt{r_i r_j}$ on internal edges. On the two incorrect outputs $|i,j\rangle,|j,i\rangle$ for an internal edge it has a rank-one block with diagonal $(pr_i,pr_j)$ and off-diagonal $p\sqrt{r_i r_j}$. A wrong external output gives a single diagonal entry. These exhaust the entries by step 1 applied to $E_{ij}$. Dephasing this joint state gives mutual information $I(r)$. The receiver marginal was already diagonal. The loss of joint entropy from the rank-one blocks is exactly
$p\sum_{\{i,j\}\in E(S)}(r_i+r_j)H_{\rm cl}(r_i/(r_i+r_j),r_j/(r_i+r_j))$, ignoring zero blocks. It is at most $p\log2\sum_i m_i r_i$, with equality at uniform. The remaining block contributes between zero and $4p^2/(1-4p)$ by (D3), applied after normalizing the block and multiplying back by its trace. This proves both uniform-input bounds for the model and explains the assisted term in (D2).

⟨1⟩3. Optimizing the prior changes these evaluations only at quadratic order in $p|\log p|$. Indeed
$I(r)=I(u)+\sum_i(r_i-u_i)b_i-D_{\rm KL}(Wr\|Wu)$. The inequality $\|Wr-Wu\|_1\ge(1-8p)\|r-u\|_1$ follows by subtracting the embedded identity matrix column by column. Classical Pinsker in nats gives $D_{\rm KL}(Wr\|Wu)\ge\|Wr-Wu\|_1^2/2$. Indeed, coarse grain to the set of positive differences by log sum, then the binary divergence as a function of its first probability has second derivative $1/x+1/(1-x)\ge4$ and zero slope at equality. Subtract the constant $\log n$ in the linear term. Maximization of $b x-(1-8p)^2 x^2/2$ gives the first quadratic term in (D2). Adding $p\log2\sum m_i r_i$ gives the second with $b'$. Formula (D1) gives $b_i=\log n+O_n(p(1+|\log p|))$ since the correct-site likelihood ratio divided by $n$ is $(1-d_i p)/(1-d_i p+k_i p)$, each wrong internal-site ratio divided by $n$ is $p/(1-d_y p+k_y p)$, and each wrong external-site ratio divided by $n$ is $1/k_y$. These also give explicit values for both maxima without an ensemble optimization.

⟨1⟩4. Transfer to the true EB plateau costs at most $f_n(z)$ for each assisted input by Winter, with the same bound for the uniform site ensemble. For the unassisted upper bound it costs at most $f_{n^2+1}(z)$. To prove it, truncate the receiver to a finite space containing $S^+$ as in §2. The resulting EB channel has additive Holevo capacity. At any finite output one can refine signals to pure ones by entropy concavity and use at most $n^2+1$ signals by preserving their mean input and their average output entropy via Carathéodory in a real affine space of dimension $n^2$. This gives the same Holevo information. Winter on that classical label compares with the model uniformly. Increasing the output space proves (D2).

⟨1⟩5. The remaining closed-form expansion is
$$
 \left|\log n-I(u)-pm(1-\log p)
          -\frac pn\sum_{y\notin S}k_y\log k_y\right|
 \le\frac{16p^2}{1-4p}. \tag{D4}
$$
Compute $H_{\rm cl}(\mathrm{input}|\mathrm{output})$. At an exterior site the posterior is uniform on $k_y$ sources of total mass $pk_y/n$. At an internal site multiply its contribution by $n$ to get $\alpha_y\log\alpha_y-(1-d_y p)\log(1-d_y p)-k_y p\log p$, with $\alpha_y=1-d_y p+k_y p$. Taylor expansion of $x\log x$ about 1 has linear coefficient one and quadratic error at most $(x-1)^2/[2(1-4p)]$ on this interval. Summing proves (D4). Since $D(h)=O(h^{5/4}(1+\sqrt\ell))$ with constants in its display, all the moduli in (D2) are $o(h)$ at fixed $n$. Uniform sites and uniform assisted input thus achieve additive accuracy $o(h)$, including geometries where the expansion has zero loss through order $h$. No exact uniform optimality at positive $h$ is asserted for an irregular alphabet.

### E. Distinguishing two launch sites

**PROVED.** Take distinct sites $i,j$ and equal priors. Write $\Omega_i=\Phi_\infty(P_i)$. For any trace-preserving atomic plateau set $p_{\rm err}=1-p_{\rm best}$ and $p_{\rm pos}=\frac12\sum_y\min(\Pi_{yi},\Pi_{yj})$. Then
$$
 p_{\rm err}=\tfrac12-\tfrac14\|\Omega_i-\Omega_j\|_1,\qquad
 \left|p_{\rm err}-\tfrac12\sum_y\min(W_{yi},W_{yj})\right|\le D(h)/2
 \quad(0<h\le2^{-64}). \tag{E1}
$$
In addition
$$
 \tfrac12\Pi_{ij}\ \le\ p_{\rm err}\ \le\ p_{\rm pos},\qquad
 p_{\rm err}\le P_R(\infty)\quad
 \text{on the plane if }\|i-j\|_\infty>2R .
 \tag{E2}
$$
At strong disorder $0\le p_{\rm pos}-p_{\rm err}\le D(h)$.

⟨1⟩1. For a binary decision effect $0\le B\le I$, success is $(1+\operatorname{Tr}B(\Omega_i-\Omega_j))/2$. The positive spectral projection maximizes this expression and the traceless difference has positive-part trace equal to half its trace norm. A site measurement followed by maximum likelihood gives the same formula on the diagonals, namely $p_{\rm pos}$ for the error. The exact output entries are $\mathbb E\sum_\lambda u_\lambda(x)u_\lambda(y)u_\lambda(i)^2$ by REPORT17 §3. The population columns supply their diagonal. Offering the receiver the actual field and pinching outcome gives the classical error $\frac12\mathbb E\sum_\lambda\min(u_\lambda(i)^2,u_\lambda(j)^2)$, since the output is a preparation depending only on those labels. This is at least $\Pi_{ij}/2$ by $\min(v,w)\ge vw$ on $[0,1]$. Disjoint radius-$R$ launch squares permit a decoder that is correct whenever the landing belongs to its own square. Translation invariance gives the last bound. A patch admits the average of its two launch-specific escape bounds. In particular with $D_\infty=\|i-j\|_\infty\ge1$ and $R=\lfloor(D_\infty-1)/2\rfloor$, h-spatial (c) gives $p_{\rm err}\le\min(1/2,U_h e^{-\theta(R+1)/2})$ in the certified range. For positive hopping and a trace-preserving pure-point plateau on a connected graph the lower bound is strictly positive at every finite distance. Indeed if all eigenprojections had zero $(i,j)$ entry in a sample, the spectral theorem would give $(H^m)_{ij}=0$ at the graph distance $m$. That entry is $(-J)^m$ times the positive number of shortest paths, as no stay is possible in $m$ steps. The spectral moment is legitimate since site vectors belong to the domains of all powers. Hence the sum of squared entries of eigenprojections is positive almost surely.

⟨1⟩2. Each true site output is within $D(h)$ in full trace norm of its diagonal $W$ column. The triangle inequality in the Helstrom formula proves (E1). Applying the same argument to the measured outputs gives the $D(h)$ comparison with $p_{\rm pos}$. On one bond the two launch coordinates each contribute $p$ to the overlap and there are no common neighbours. At graph distance two each common neighbour contributes $p$. On the plane the number is one or two according to direction. Beyond distance two the model supports are disjoint. On induced patches use the actual shared-neighbour count. Thus an order-$h$ resolution of distant pairs does not determine their first nonzero error when the columns are disjoint to this order. The optimal error and escape are different observables. Even for a neighbouring pair on the plane their leading values are $p$ and $4p$ respectively (escape from radius zero).

## 4. Checks

1. **PROVED (normalization).** The reference channel at $q=1$ has environment spectrum $(1,0,\ldots,0)$ and gives $(Q,P_{\rm priv},C,C_E)=(\log n,\log n,\log n,2\log n)$. At $q=0$ the two quantum/private rates vanish and both classical rates are $\log n$.
2. **PROVED (closed-form bond check on the plane).** For two adjacent launch sites $m=1$ and each reachable exterior location in the one-hop model has $k_y=1$. At uniform prior the two ambiguous internal outcomes together have probability $1-3p$ and conditional error $p/(1-3p)$. Their conditional entropy is $(1-3p)H_{\rm cl}(p/(1-3p),1-p/(1-3p))$, with leading $p(1-\log p)$. Their total decision error is $p$. The wrong internal block of the assisted joint state has eigenvalues $(p,0)$ instead of diagonal $(p/2,p/2)$ and saves $p\log2$. These are checks on two **inputs** with all lattice outputs retained.
3. **PROVED (deterministic arithmetic check).** The command below checks exact population columns and the ranks of the incorrect-output blocks on an open $5\times5$ box. It also checks the interleaving counts in (C7) against an independent square-lattice walk recursion for all lengths through nine. Both checks use exact arithmetic.

        nice -n 10 python3 theory/large_t/scratch23/check.py

## 5. What failed and what is there instead

- **REFUTED (implication from return to positive capacity).** The zero-hopping plateau has return one and $Q=0$. For positive hopping a finite connected square even has a terminal interval of antidegradability. On the infinite plane (C4) rules out a fixed positive asymptotic floor of order $h^2$ or a nonzero inverse-logarithmic equivalent at fixed certified disorder.
- **PROVED (scope of the obstruction).** Diamond proximity to an EB plateau alone gives no terminal zero interval. The exactly solvable finite-time dephasing family approaches complete dephasing, with $Q>0$ at every finite instant and window for $n>1$. The far-row test (C7) rules out EB on the plane at every finite time. The proof of (C6) uses positivity of a three-copy extension on a specific finite-dimensional support. It yields no positive radius uniform in box size.
- **PROVED (scope of fixed-time perturbation).** The factor $q^{-2}=e^{2b}$ in the degrading estimate makes it a fixed-$b$ result. The ordered walk and Kraus formulas x-ch-series (a), x-ch-dilation (b) apply at finite time. Their truncation controls concern channel entries or omitted Kraus weight and give no terminal positive-capacity code. The exact sharp time law on the plane, the sign of $Q$ at each large finite instant/window there, eventual EB on a finite box at positive hopping, and the first nonzero discrimination error beyond two steps are unresolved here. The plateau for uncertified disorder is an operation. A channel capacity requires trace preservation.

## 6. What to do next

1. **CONJECTURE (45%, subjective).** For a fixed interior nearest-neighbour input pair on the infinite plane at each sufficiently small positive $h$, the instantaneous channel is eventually antidegradable. A concrete missing feasibility estimate is a positive trace-class extension of the restricted normalized Choi state to two receivers, with identical receiver marginals, for every $s\ge s_0(h)$. A proof must control that extension on the output tails. Norm approximation by growing boxes with the radii (C6) does not give it. The same feasibility problem for ordinary windows remains open.
2. **CONJECTURE (70%, subjective).** For that pair the site ensemble is optimal for the unassisted plateau capacity up to an error $o(h^2)$ after optimizing its prior. The present continuity cost only controls terms through $o(h)$. A smaller error would require more than the leading pinch model and a bound on the coherence advantage of competing ensembles at the next order.

