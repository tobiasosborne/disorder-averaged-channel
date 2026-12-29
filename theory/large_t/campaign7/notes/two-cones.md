# How small can the central test square be?

29 December 2026. Working calculation after [HALL §1](../proofs/HALL.md), unrefereed. This strengthens the exclusion range for one particular sufficient condition. It gives no upper bound on the number of transition energies.

Use the plane, $K=-A_\phi+q$, $\phi=2\pi/3$, independent $q_x$ of law $N(0,1/25)$ and $B_r=[-r,r]^2\cap\mathbb Z^2$. For integers $n\ge4$ let $p_n(E)$ be the probability that some nonzero vector on $B_{4n}$ solves $(K-E)y=0$ on $B_{4n-1}$ with
$$
  \|\chi_{B_n}y\|>\|y\|/(1024n).
$$
The kernel projection is the pointwise limit of $(1+jC^*C)^{-1}$ for constraint matrix $C$, so this is a Borel event.

**Claim (derived here, unrefereed).** One has
$$
 \begin{array}{c|c|c}
 n & p_n(0) & \text{interval on which }p_n(E)>10^{-7}\\ \hline
 4\le n\le29 & >5\cdot10^{-4} & |E|\le 1/(7n)\\
 n=30 & >5\cdot10^{-7} & |E|\le 1/(16n).
 \end{array}
$$
In particular any $10^{-8}$ pass at zero would require $n\ge31$. For smaller $n$ the original [HALL Theorem 1](../proofs/HALL.md) sometimes gives much larger lower bounds at zero.

⟨1⟩1. **Place the zero slice at the centre.** With first coordinate $j$ and second coordinate $k$, set $y_0=0$, $y_1=\delta_0$, $y_{-1}=-\delta_0$ as vectors in $k$. The equation on $j=0$ holds. Continue to both sides by
$$
 y_{j+1}+y_{j-1}=(a_j+q_j-E)y_j,\qquad
 (a_j f)(k)=-e^{-ij\phi}f(k+1)-e^{ij\phi}f(k-1).
$$
The two signs of $j$ give independent branches. On either branch the slice at distance $l$ from its start has support $|k|\le l$ by induction. After restriction to $B_{4n}$ every required equation is retained and the entire slice at each $|j|\le4n$ fits. The two branches use only the independent field on
$$
 \mathcal D=\{(j,k):1\le |j|\le4n-1,\ |k|<|j|\},
 \qquad |\mathcal D|=2(4n-1)^2 .
$$
All coordinates are finite polynomials, of degree at most one in each site variable because every update uses a fresh slice.

⟨1⟩2. **Compute the slice means at zero.** For variance $v$ put
$$
 c_l=(l+1)(1+\mathbf1_{l\equiv2\bmod3}),\qquad
 m_l(v)=c_l+v\sum_{b<l}c_{l-1-b}m_b(v),\qquad
 S_k(v)=\sum_{l=0}^{k-1}m_l(v)
$$
with nonnegative indices. Each branch has expected squared mass $S_k(v)$ on its first $k$ slices at $E=0$.

⟨2⟩1. To see the clean impulse norm, Fourier transform in $k$ with negative exponent. The three successive multipliers $a,b,c$ are $-2\cos(\theta-j\phi)$ in either traversal order. Their sum vanishes and $D=abc-a-b-c=-2\cos(3\theta)$. The product of the three matrices $\left(\begin{smallmatrix}a&-1\\1&0\end{smallmatrix}\right)$ with their respective multipliers has determinant one and trace $D$. The clean impulse multipliers $P_l$ therefore obey $P_{l+6}=DP_{l+3}-P_l$. Direct iteration gives $1,a,ab-1,D+b,aD+1,(ab-1)D$ at $l=0,\ldots,5$. With $U_{-1}=0$ and $U_h=(-1)^h\sum_{i=0}^h e^{3i(h-2i)\theta}$ one has $U_{h+1}=DU_h-U_{h-1}$. Hence
$$
 P_{3h}=U_h+bU_{h-1},\quad P_{3h+1}=aU_h+U_{h-1},
 \quad P_{3h+2}=(ab-1)U_h.
$$
The frequencies within each $U_h$ are six apart. In the first two formulas the separate summands have disjoint residues modulo three. In the last formula $ab-1$ has coefficients of moduli $1,2,1$ at $-2,0,2$. Parseval gives the squared norms $3h+1,3h+2,6h+6$, unchanged by translating the impulse.

⟨2⟩2. In the clean recurrence regard $q_j y_j$ as an impulse inserted on the next slice. Superpose these responses and the clean initial solution. Cross terms vanish after conditioning on the past of the later insertion, since its diagonal is fresh and centred. Given the past, distinct sites of that diagonal are uncorrelated. The insertion at distance $b$ therefore contributes $v c_{l-1-b}m_b(v)$ in expectation at distance $l>b$. This proves the recursion and the prefix formula.

⟨1⟩3. **Bound the fourth moments with the same recursion.** For a scalar complex polynomial $F(g)=\sum_T a_T\prod_{x\in T}g_x$ in finitely many independent standard real Gaussians, with each variable appearing at most once per monomial,
$$
 \|F(g)\|_4^2\le \sum_T3^{|T|}|a_T|^2
     =\mathbb E|F(\sqrt3\,g)|^2 .
$$
Indeed, for complex constants $u,w$ and a single standard Gaussian $g_1$,
$$
 \mathbb E |u+g_1w|^4
 = |u|^4+2|u|^2|w|^2+4(\Re\bar u w)^2+3|w|^4
 \le (|u|^2+3|w|^2)^2.
$$
Allow $u,w$ to depend on the other variables and apply the triangle inequality in $L^2$ after conditioning. The resulting bound is $\|u\|_4^2+3\|w\|_4^2$. Induct in the variables. Orthogonality of distinct monomials gives the equality. Apply this inequality to each site of a branch with $q=g/5$ and sum using the triangle inequality in $L^2$. The squared mass $Y_\pm$ in its first $n$ slices satisfies
$$
 \mathbb E Y_\pm=S_n(1/25),\qquad
 \|Y_\pm\|_2\le S_n(3/25).
$$
The auxiliary larger variance evaluates a polynomial norm. The probability in the claim is always at variance $1/25$.

⟨1⟩4. **Retain the actual core mass.** Write $Y=Y_++Y_-$ and $Z=\|y\|^2$ on the whole square, both at zero energy. Put $s_k=S_k(1/25)$, $t_k=S_k(3/25)$ and $d_n=s_n-s_{4n}/(1024n)^2$. By independence,
$$
 \mathbb E Y^2\le 2(t_n^2+s_n^2),\qquad
 \mathbb E Z=2s_{4n}.
$$
On the complement of the trial success event $\mathcal A=\{Y>Z/(1024n)^2\}$ one has $Y\le Z/(1024n)^2$. Thus
$$
 2d_n\le \mathbb E[Y\mathbf1_{\mathcal A}]
 \le (\mathbb E Y^2)^{1/2}\Pr(\mathcal A)^{1/2},
 \qquad
 \Pr(\mathcal A)\ge b_n=\frac{2[d_n]_+^2}{t_n^2+s_n^2}.
$$
No independence between the core and its continuation is used.

⟨1⟩5. **Use only the active variables for the change of energy.** The event $\mathcal A$ is invariant under $q\mapsto-q$ on $\mathcal D$. Indeed multiplication of $y_{j,k}$ by $(-1)^{j+k+1}$ preserves the initial slices and gives the unique continuation at reversed field and energy zero. At general $E$ the trial is the zero-energy trial on $q-E$ on $\mathcal D$. The Gaussian density ratio, averaged over reversal, gives its success probability
$$
 \mathbb E\!\left[\mathbf1_{\mathcal A}\cosh\!\left(25 E\sum_{x\in\mathcal D}q_x\right)\right]
 e^{-25|\mathcal D|E^2/2}\ \ge\ b_n h,\qquad
 h=e^{-25(4n-1)^2 E^2}.
$$

⟨1⟩6. **Use a second independent orientation.** Run the same construction $w$ with the transposed diagonal $q'_{j,k}=q_{k,j}$. Then $z_{j,k}=e^{ij k\phi}\overline{w_{k,j}}$ solves the original equation. On dividing out the phase, the horizontal coefficients become $-e^{\pm ik\phi}$ and the vertical coefficients become $-1$, exactly the conjugated transposed equation. The trial uses only $|j|<|k|$, disjoint from $\mathcal D$. Both trials have the same success probability. Either success suffices, so
$$
 p_n(E)\ge1-(1-b_n h)^2\ge h b_n(2-b_n).
$$

⟨1⟩7. **Check the finite comparisons.** The [exact check](../checks/cone_moments.py) first computes the clean slices directly in $\mathbb Z[e^{2\pi i/3}]$ through distance $123$ for all three starting residues and both directions, independently checking the Fourier norm formula. It then forms $s_k$ for $k\le124$ and $t_k$ for $k\le30$ from ⟨1⟩2 in increasing order. For $n=4,\ldots,30$ it checks $d_n>0$ and compares $2d_n^2$ to $(t_n^2+s_n^2)$ times $27/100000$ through $29$ and $257/10^9$ at $30$. All comparisons are strict lower bounds. Substitution in ⟨1⟩6 gives the table at zero. For the two indicated intervals, $1/h$ is bounded above by $e^{400/49}$ and $e^{25/16}$ respectively. These are less than $5000$ and $5$ since
$$
 e^{400/49}\le(11/4)^8/(1-8/49),\qquad
 e^{25/16}\le(11/4)^2/(1+7/16+(7/16)^2/2).
$$
Here $e<11/4$ follows by bounding the factorial series from degree four by $(1/24)/(1-1/5)$, and the other bounds follow by geometric or exponential series. This proves both interval assertions.

⟨1⟩8. **QED** by ⟨1⟩1–7. The same calculation gives $d_{31}<0$. This particular moment lower bound then vanishes. Whether a passing square exists at any larger size remains open.
