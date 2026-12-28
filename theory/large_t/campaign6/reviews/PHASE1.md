# Internal challenge to the fixed-energy phase argument

Scope is [PHASE](../proofs/PHASE.md) at `b4f3c4f`, with line references to that revision. This is an internal, unrefereed derivation. No status change.

## Findings so far

* **Derived here, unrefereed.** The two coefficients in Lemma 1 really detect the two real components of a complex bond product in the dictionary gauge. The seed cost, even for seeds chosen after looking at the entire field, is linear. The diamond propagation in Lemma 2 works under (G). The proof is at the one-third-flux Gaussian benchmark.
* **Scope.** The use of (G) concerns pinned solution laws. Lemma 1 alone does not give uniqueness for arbitrary tuning and arbitrary formal solutions. The singular part in Theorem 8 concerns the law on fields. A pure point spectral assertion for the plane does not follow from the word “singular” there.
* **Open.** At the proposed centres the lead does not establish (I), singularity, (12) or (13).

Use the [magnetic dictionary](../../../../dictionary-body.tex) with row index first, $\theta_x=v_x/5$, $\phi=2\pi/3$. For the recorded inputs use **me-spectral**, [REVIEW58 §6 A1](../../REVIEW58.md) and, for the full-mass channel limit, **mt-channel**, [A15](../../REVIEW58.md), in the scope of [PENDING5](../../../../consolidation/audit/PENDING5.md).

## A. Adversarial reconstruction of Lemmas 1–2 (lines 7–72)

**Claim.** For real energies, the stated edge bound and the implication using (G) hold with the exceptional site and seed budget in PHASE. The following details can be inserted in §1.

⟨1⟩1. With $b_i=e^{-i\phi i}$ the coefficient at $(j,k+1)$ in the row of $A_\phi$ at $(j,k)$ is $b_j$ and at $(j,k-1)$ it is $\bar b_j$. Moving both to the right in $(\theta-e)u=A_\phi u$ gives (1). In the swapped coordinates, put $u(k,j)=e^{i\phi jk}\widetilde u(j,k)$. The coefficient of $\widetilde u(j+1,k)$ in the transformed adjacency becomes $e^{-i\phi k}e^{i\phi k}=1$, and that of $\widetilde u(j,k+1)$ becomes $e^{i\phi j}$. Thus the second count uses flux $-\phi$, with the ratio unchanged.

⟨1⟩2. Hold the two solution columns at $j-1,j$ fixed. For one of the solutions write $U_l=u_{j,l}$ and let $C_l$ denote the part of $u_{j+1,l}$ independent of the three fresh columns. Then
$$
 V_l=z_l U_l+C_l,\quad
 W_l=(w_l-e)V_l-U_l-\bar b_{j+1} V_{l-1}-b_{j+1}V_{l+1},
$$
$$
 X_k=(t_k-e)W_k-V_k-\bar b_{j+2}W_{k-1}-b_{j+2}W_{k+1}.
$$
These are columns $j+1,j+2,j+3$. All fresh variables in $W_k,X_k$ fit the fifteen-site rectangle. The coefficient field is closed under conjugation by construction from real seeds, real diagonals and algebraic constants.

⟨2⟩1. Only $(w_k-e)z_kU_k$ contains $z_k$ in $W_k$. The $w_kz_k^2$ coefficient of $|W_k|^2$ is $-2e|U_k|^2$. Pairing the $w_kz_k$ term with the $z_{k+1}$ term gives $-2\Re(b_{j+1}U_{k+1}\bar U_k)$ at $w_kz_k z_{k+1}$.

⟨2⟩2. In $X_k$ only $-b_{j+2}w_{k+1}V_{k+1}$ contains $w_{k+1}$. Its partner must contain $t_kw_k z_k$, which occurs only with coefficient $U_k$ and contains no $z_{k+1}$. The coefficient at $t_kw_kw_{k+1}z_kz_{k+1}$ in $|X_k|^2$ is therefore $-2\Re(b_{j+2}U_{k+1}\bar U_k)$. In coordinates $\Re Z,\Im Z$, the determinant of $Z\mapsto(\Re(b_{j+1}Z),\Re(b_{j+2}Z))$ is $\sin\phi$. For equal positive site moduli the product changes exactly when the endpoint ratios differ. For different energies the first test alone detects the difference.

⟨1⟩3. Adjoin the $8(8n+13)$ real seed coordinates and both energies to $\overline{\mathbb Q}$. From column $-n$ to $n+3$ we lose at most $2n+3$ rows at either end, leaving radius $2n+3\ge n$. For one residue class modulo $(3,5)$ adjoin all $N$ diagonals of the rectangle in PHASE in increasing triples of tested columns with the gaps filled before the next triple. Within a triple each tested box has coefficients from strictly earlier columns, including the seeds. It may be processed after any disjoint box in that triple. A nonzero relation at the actual values permits at most fourteen new transcendence generators from fifteen entries, even if some entries were already in the field. Thus for $m$ losses,
$$
 N-1\le {\rm trdeg}_{\overline{\mathbb Q}}\big(\text{seeds, energies, diagonals}\big)
 \le 64n+106+N-m.
$$
The lower bound discards just the possibly tuned root. Summing over the fifteen classes rules out differing energies by quadratic growth and bounds the vertical disagreements. Step 1 doubles the latter bound for both directions together. No conditioning on solution values or independence of the seeds is required.

⟨1⟩4. One may take $n=30000$, since $\lfloor60001/7\rfloor^2>30(64\cdot30000+107)$. Disjoint seven-by-seven squares have disjoint internal edges. On one such square the ratio is constant. Divide by it and start with the enclosed radius-three diamond.

⟨2⟩1. In a quadrant with signed coordinate unit vectors $s,t$, two consecutive open-side sites can be written $x=y-s,\ x'=y-t$ with $y$ on the next shell. Their other outward neighbours are $z=y-s+t,\ z'=y+s-t$. Along a side of radius $m$ the $m-1$ open-side sites connect, in order, the $m$ non-axis sites of the next side. There are at least two such equations when $m\ge3$.

⟨2⟩2. Put $h=1+r$. The difference equation and unit ratios imply $|\omega_y-h|=|1-h|$. On multiplying the squared identity by $\omega_y$ one gets $(\omega_y-1)(\bar h\omega_y-h)=0$. Condition (G) gives $h,h'\ne0$ and $h/\bar h\ne h'/\bar h'$. Hence the shared ratio is one. Nonzero $r$ forces equality down the entire chain. Each old axis vertex now has exactly one still unknown neighbour, fixed by its equation. Induction proves equality on the plane up to the initial phase.

⟨1⟩5. QED by steps 1–4. In particular no positive-density ergodic assertion about disagreeing edges is needed.


## B. Two distinct root operations, the auxiliary probability and (G) (lines 74–143)

**Minor precision repairs.** At line 108, translation covariance for a corrected diamond means translating the domain and conjugating the correction too. An arbitrary fixed boundary matrix has no shift symmetry. The mass argument requires the root and its four neighbours to be interior. At lines 124–128, for the auxiliary exterior array pad unrepresented coordinates by deterministic zeros, or use eventual fixed-cylinder statements. A periodic extension of the *whole* field restricted to the plane complement of $F$ can contain copies of the interior at finite $N$. The literal independence of that infinite array from the interior would be false. The following construction avoids the issue.

**Claim.** Lemmas 3–4 hold for the required tori and every subsequential limit. In (4) independence holds between the joint exterior draw and the free interior diagonals **before weighting**. No independence of the limiting inverse from the exterior field is needed.

⟨1⟩1. A fixed finite deletion has determinant with full diagonal monomial of coefficient one. This remains true with any fixed Hermitian correction. For a nonzero polynomial in real variables, induction on the number of variables and Fubini applied off the common zero set of the coefficients in the last variable give a null zero set. Complex polynomials can be replaced by squared moduli. Thus all needed deletions are invertible almost surely for each prescribed real energy. The block column at the root of $K-e$ is $(\theta_a-e,-b)^t$. This gives exactly (2), a real $\zeta$, and a simple kernel, since a kernel vector zero at the root is zero everywhere.

⟨2⟩1. Keep a shortest path from $a$ to $y$ and take all other free diagonals to $M\to+\infty$. Their block inverse is $O(M^{-1})$ for each fixed off-diagonal matrix by a geometric series. Both the correction to the retained deleted path and the correction to its source vanish. Choose the retained diagonals to make that path invertible by strict diagonal dominance. The shortest path is chordless, with source only at the first retained site. The last component has nonzero numerator given, up to sign, by the product of path entries. This includes a single-edge path with the empty inverse cofactor equal to one. Hence the rational component is nonzero almost surely. For the use in (4), choose a diamond large enough to keep the whole path strictly inside. If a target is on a corrected boundary one may instead take a shortest path in the graph of nonzero corrected hoppings, which is connected since all inward edges survive.

⟨2⟩2. Delete $a,y$ and eliminate the remaining block. In the two-site matrix on line 104 the off-diagonal $-c$ in row $y$ implies $\psi_y=c/(t-B')$ and $\theta_a=f(t)=A+|c|^2/(t-B')$. If $c=0$ on a positive-probability set, step 1.1 fails on integrating over the independent $t=\theta_y$. Thus $c\ne0$ almost surely here. The map $f$ sends the two components of $\mathbb R\setminus\{B'\}$ bijectively onto those of $\mathbb R\setminus\{A\}$ with $f'=-|\psi_y|^2$. The measure $\rho_\lambda(t)\rho_\lambda(f(t))|f'(t)|dt$ changes into the tuned measure based at $y$. Its solution is $\psi/\psi_y$ by the simple kernel. This is (3) for all nonnegative Borel tests and uses no magnetic translation.

⟨2⟩3. For $k$ retained iid Gaussians the common mean is independent of the deviations by zero cross-covariance and has density bounded by $\sqrt{k}W$. After eliminating all other free sites at real $e$, the retained inverse is $(tI-Z)^{-1}$ for Hermitian $Z$ independent of $t$. Conditional probability of norm exceeding $A_0$ is bounded by $2k^{3/2}W/A_0$. With $k=4$ on the neighbours after root removal and $A_0=16/\lambda$, the bound is $\lambda W=1/\sqrt{2\pi}$. Since $\|b\|^2=4$, one obtains $|\zeta|\le B+64/\lambda$ on the complementary event and exactly $w_B$ as a mass lower bound. No uniform bound on the boundary matrix was used.

⟨1⟩2. For each fixed finite set excluding the root the field projection of $\mu_N^o$ is eventually dominated by $W$ times the product law. By (3), $\int|\psi_v|^2d\mu_N^o\le W$ at each site. The root equation gives $\int|\theta_o-e|^2d\mu_N^o\le16W$. These give coordinate tightness, including finitely many exceptional tori for each coordinate. Compact products with summable coordinate tail bounds and the mass bounds yield subsequential weak convergence on the countable product. Fixed-coordinate equations are closed and eventually valid. The field domination passes first on nonnegative bounded continuous cylinder tests, then on Borel cylinders by regularity and on the whole off-root space by the monotone class theorem. Since $\overline{\mathbb Q}$ and the family of finite coordinate lists are countable, algebraic independence off the root follows. No assertion about a determinant at a random sample eigenvalue is involved.

⟨1⟩3. Fix a diamond $F$. Under the **original** law take exterior variables and inverse entries in the centred fundamental square, padding outside that square by zero. Once $F$ embeds, this array is independent of the iid variables $t$ in $F\setminus\{o\}$. By step 1.3 with $k=1,2$ its coordinates are tight. On a further subsequence its law converges to $\pi_F(dw,dG)$ with $w$ of the original exterior product law and $G$ Hermitian by closed coordinate equalities. Its joint limit with $t$ is $\pi_F\otimes\mathbb P_{F\setminus\{o\}}$, as is seen on product tests. The torus field and solution used for the pinned law may still be periodically extended. Every fixed test involves only true representatives for large $N$.

⟨2⟩1. With $L=K_{F^c,F}$ the eliminated column is $-G L\psi_F$ and the correction on $F$ is $-L^*GL$. Each requested entry uses finitely many coordinates. The interior deleted determinant $\Delta$ has the full diagonal monomial for every fixed $G$, so $\Delta\ne0$ almost surely under the product limit. The pinning map is continuous off this null set on each fixed cylinder. For a bounded continuous test $h$, cut its weighted pullback off continuously between $|\Delta|=\varepsilon$ and $2\varepsilon$. The limiting upper error is at most $W\|h\|_\infty\Pr(|\Delta|\le2\varepsilon)$ by the closed-set inequality, which tends to zero. This identifies the already selected $\mu$ with the weighted image in (4). In particular
$$
 d\widetilde\mu=\rho_\lambda(\zeta(t,G))\,d\mathbb P_{F\setminus\{o\}}(t)\,d\pi_F(w,G)
$$
before mapping to $(\theta,\psi)$. The conditional finite integral uses this density. A conditional probability would divide by its interior mass and change the exterior marginal by that same mass. Positivity gives equivalence to the displayed product base. In particular even the full off-root field marginal is equivalent to its original product, by projection. This says nothing about absolute continuity after adjoining the tuned root.

⟨2⟩2. Multiplying $\psi$ by $\Delta$ gives $\Delta$ at the root, adjugate times the fixed source in the rest of $F$, and fixed finite linear combinations of those polynomials at each exterior coordinate. All have degree at most $|F|-1$. By step 1.1 applied in a separate sufficiently large $F$ for each site, $\mu$ gives zero mass to any zero coordinate. The same holds for any other fixed root. This argument precedes all uses of uniform integrability in the limit.

⟨1⟩4. Translation and re-rooting must be distinguished. Write $(\tau_y\theta)_v=\theta_{v+y}$. With fixed root $o$ the continuous map
$$
  (\theta,\psi)\longmapsto(\tau_{-y}\theta,T_y\psi),\qquad
  (T_y\psi)_v=e^{i\phi y_1(v_2-y_2)}\psi_{v-y}
$$
sends $\mu_N^o$ to $\mu_N^y$ by covariance, uniqueness of the tuned solution and invariance of the unweighted product. The new value at $y$ is one. Periodicity is exact since $3\mid N$. Consequently along the very same subsequence $\mu_N^y\Rightarrow\mu^y$ given by this map. In contrast, (3) changes the normalisation at fixed field **with** a weight.

⟨2⟩1. For $T>1$, using $\varphi$ for the solution at root $y$,
$$
 \limsup_N\int_{\{|\psi_y|>T\}}|\psi_y|^2\,d\mu_N^o
 =\limsup_N\mu_N^y\{|\varphi_o|<T^{-1}\}
 \le\mu^y\{|\varphi_o|\le T^{-1}\}.
$$
The last bound tends to zero by step 3.2. For a prescribed error choose $T$ first, then an eventual tail in $N$, then enlarge $T$ for the finite initial segment. This proves uniform integrability. For $a,b\ge0$, $ab\,\mathbf1_{ab>T^2}\le a^2\mathbf1_{a>T}+b^2\mathbf1_{b>T}$, proving it for products. Bounded second moments alone would have been insufficient.

⟨2⟩2. For bounded continuous $h$, the test $(|\psi_y|^2\wedge T^2)h(\theta,\psi/\psi_y)$ with value zero at $\psi_y=0$ is bounded continuous. Pass to the weak limit, remove the truncation by step 4.1 and monotone convergence for nonnegative tests, and identify finite Borel measures. This proves (3) in the limit. Field marginals are equivalent since the weight is strictly positive and finite almost surely. A null event invariant under common nonzero solution rescaling also transfers between roots by this identity, even when it depends on the solution.

⟨1⟩5. Apply step 4.2 to (G) and use (4) centred at $y$ with $\psi_y=1$. In the notation of A.4.1 the alternative intermediate vertices are $v=y+t$ and $v'=y+s$. For $s=e_1,t=e_2$ and $y=(h,k)$ the phase through $v$ is
$$
 a_{xz}a_{zv}a_{vy}/a_{xy}=e^{-i\phi(h-1)}e^{i\phi h}=e^{i\phi}.
$$
For the primed path the phase is $e^{-i\phi(h+1)}e^{i\phi h}=e^{-i\phi}$. Reversing either coordinate direction reverses the corresponding plaquette orientations. Both phases have nonzero imaginary part of modulus $\sqrt3/2$. The paths through $x,x'$ contribute one each.

⟨2⟩1. For fixed exterior data let the interior nonroot matrix be $M D+C$ with $D$ diagonal, all entries one except $D_{z'z'}=2$. For $M>2\|C\|$, the geometric series after the first two terms $M^{-1}D^{-1}-M^{-2}D^{-1}CD^{-1}$ costs at most $2\|C\|^2/M^3$ in norm. The source norm is two. At $z,z'$ the first term vanishes, and at order $M^{-2}$ the minus sign cancels the sign of the hopping in $C$. All paths of length two stay off the corrected boundary. The leading imaginary parts of $r,r'$ have moduli $|\sin\phi|,|\sin\phi|/2$ in these coefficients. The $r\bar r'$ term has order $M^{-4}$. The leading coefficient of (G) thus has absolute value at least $|\sin\phi|/2$. This works separately for each fixed finite boundary matrix, with no uniform choice of $M$.

⟨2⟩2. Clear the common denominators and use step 1 on the resulting nonzero real polynomial for each fixed exterior. Integrate with the density in step 3.1 and intersect countably many patterns. The tuned site is never treated as a free Gaussian in this calculation.

⟨1⟩6. QED by steps 1–5. The proof uses no convergence in probability of unweighted inverse entries.
