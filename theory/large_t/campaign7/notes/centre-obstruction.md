# What a plateau annulus forces at its centre

29 December 2026. Working proof, unrefereed. This pursues the question in [N2](../../campaign6/proofs/N2.md) at the plateau. Compare [FACTORISATION Theorem 16](../../campaign6/synthesis/FACTORISATION.md) for a positive signal at an individual time, and [CHANNEL Lemma 2 and Theorem 4](../proofs/CHANNEL.md) for the annulus estimate. The key distinction is between typical spectral measures and their means. Expected inverse moments diverge even deep in a localised interval.

Use the plane, deletion, Gaussian law, spectral notation and domain of [Pointwise escape](pointwise-escape.md). The only recorded input is [REVIEW58 A1, me-spectral](../../REVIEW58.md) with its [audit qualification](../../../../consolidation/audit/PENDING5.md). Below we use the elementary Schur and zero-one arguments in that note, with details of the additional zero-one step here. Write
$$
 \mu_v(J)=\langle v,\mathbf1_J(K)v\rangle,\qquad
 \sigma(J)=\langle h,\mathbf1_J(K^{(o)})h\rangle,\qquad
 B_\delta^e=[e-\delta,e+\delta] .
$$
Here $h=A_\phi(\cdot,o)$ on the deletion. The ball with superscript $e$ is in energy. A ball with no superscript is the spatial square. All energies in the pointwise statements are deterministic.

## Results and limitations

**Conditional.** Suppose some fixed $e\in\mathbb R$, $0<a<2$, $B>0$, $C\ge0$, integer $m\ge2$ and $0<d\le W$ satisfy the following condition along an unbounded sequence of positive integer radii. Write $b=B R^{-a}$. There is an interval $I_R\subset B_{Cb}^e$ of length at most $b$ with
$$
       D_R(I_R)-D_{mR}(I_R)\ \ge\ d b.                                \tag{1}
$$
This is a plateau condition. The energy window can move within the stated bound. Put $p=1+2/a>2$. Then for $\nu=\sigma$ and for $\nu=\mu_v$ at **each fixed nonzero finite-support deterministic vector** $v$,
$$
 \limsup_{\delta\downarrow0}\frac{\nu(B_\delta^e)}{\delta^p}>0,
 \qquad
 \int |x-e|^{-p}\,d\nu(x)=\infty\qquad\text{almost surely}.             \tag{2}
$$
If (1) holds at every sufficiently large dyadic radius, then even
$$
 \int_{0<|x-e|\le1/2}
 \frac{|x-e|^{-p}}{1+\log_2(1/|x-e|)}\,d\nu(x)=\infty
                    \qquad\text{almost surely}.                       \tag{3}
$$
All these assertions also apply at each centre with positive subsequential weight under energy tightness, as specified in §3.

**Derived here.** Independently of (1), the small-mass and integrability tests used below have a common zero-one answer for all these sources at each fixed $e$ and $p>2$, allowing sample exceptions to depend on the probe. No assumption on spectral type is needed.

**Open.** At $a=1/3$ the forced inverse power is seven, and at $a=1/2$ it is five. The required local divergence for the channel is at power **two**. The implication proved here leaves a genuine gap. Neither (1) nor the desired branch has been proved at the actual transitions.

## 1. Energy separated from the centre on the deleted graph

**Lemma 1.** If (1) holds and $L_0(e)=1+\int |x-e|^{-2}d\sigma(x)<\infty$ almost surely, define
$$
 \rho=\frac{d}{32\pi W},\quad H=2(C+1),\quad
 \gamma=\frac{d}{108\pi^2 W^2m^2},\quad \eta=\gamma R^{-2},\quad
 J_R=\{x:\rho b\le |x-e|\le Hb\}.
$$
At all sufficiently large radii of (1),
$$
 \widehat{\Pr}\left\{\sigma(J_R)\ge \frac{d}{64\pi^2 W} b\eta\right\}
             \ge \frac{d}{96\pi W}.                                 \tag{4}
$$
In particular this bound concerns spectral mass away from the single energy, with $b\eta=\gamma B^{-2/a} b^p$.

⟨1⟩1. We recall the determinant proof to specify the constants. At $z=E+i\eta$ let $G=(K-z)^{-1}$, $Y=(G-G^*)/(2i)=\eta G^*G$ and $T_R=(\eta/\pi)\mathbb E\|\chi_{B_R^c}G\delta_o\|^2$. Then $T_R\le W$ by site averaging. For $x\ne o$, the minimum of the $Y$-form on $\delta_o+t\delta_x$ over complex $t$ is $\det(Y|_{\{o,x\}})/Y_{xx}$. The trial $t=-G_{xo}/G_{xx}$ kills the output at $x$. The remaining coordinates solve precisely the deleted equation at $x$ with root source. Thus the trial value is $\Im G^{(x)}_{oo}$. Integrate first at $x$ and then at $o$ on the deletion to obtain $\mathbb E\det(Y|_{\{o,x\}})\le\pi^2 W^2$. This uses the real-site Schur integral of a Poisson kernel at each step.

⟨2⟩1. Over the symmetric annulus $B_{mR}\setminus B_R$ the sum of $\mathbb E|G_{xo}|^2$ dominates that of $\mathbb E|Y_{xo}|^2$ by convexity and translation with reversal of the displacement. In $Y_{xx}Y_{oo}$ keep only common spectral atoms $t\in I_R$. Their products of projection diagonals dominate $|\mathsf P_{\{t\}}(x,o)|^2$ by positivity. On $[t-\eta,t+\eta]$ the scalar imaginary resolvent kernel at $t$ is at least $1/(2\eta)$. Integrate over $I_R^\eta=I_R+[-\eta,\eta]$, include the prefactor $\eta/\pi$, sum and use Tonelli. The continuous terms cancel in the annular difference. Since $\eta\le b$ eventually,
$$
 \int_{I_R^\eta}T_R(E,\eta)\,dE
 \ge\frac{db}{2\pi}-\pi W^2(2mR+1)^2\eta\,3b
 \ge\frac{db}{4\pi}.
$$
The last inequality uses $(2mR+1)^2\le9m^2R^2$. Remove $|E-e|<2\rho b$, at cost at most $4\rho b W$. The remaining set $V_R$ has length at most $3b$, lies in $B_{(C+1)b}^e$, and contributes at least $db/(8\pi)$.

⟨1⟩2. Write $v_z=(K^{(o)}-z)^{-1}h$. The Schur integral at $o$ gives
$$
 T_R(E,\eta)=\widehat{\mathbb E}
   \left[(p_{\rm G}*\mathcal P_{\eta(1+\|v_z\|^2)})(\Re(z+h^*v_z))
   \frac{\|\chi_{B_R^c}v_z\|^2}{1+\|v_z\|^2}\right],
$$
where $p_{\rm G}$ denotes the original Gaussian density, $\mathcal P_y$ the probability Poisson kernel, and the convolution is at most $W$. Decompose $v_z$ on $J_R$ and its complement in the spectral representation of the deletion.

⟨2⟩1. On the complement, uniformly for $E\in V_R$, $|x-z|\ge |x-e|/2$. This holds on the inner part by removal of $|E-e|<2\rho b$, and on the outer part by the choice of $H$. For fixed $x\ne e$ the truncated inverse multiplier tends uniformly in these $E$ to $(x-e)^{-1}$. The squared difference is bounded by $9|x-e|^{-2}$. By the assumed integrability, the complementary vectors converge in norm uniformly to $(K^{(o)}-e)^{-1}h$, for almost every deleted sample. Their exterior norms therefore tend uniformly to zero as $R$ grows. One can take the supremum over the closed bounding energy ranges at distance between $2\rho b$ and $(C+1)b$ from $e$, using continuity for measurability.

⟨2⟩2. For the part on $J_R$ the integral of the squared norm over the entire real line of $E$ is $\pi\sigma(J_R)/\eta$ by Tonelli. Put $X_R=\sigma(J_R)/(b\eta)$. Use $\min(1,\|v+w\|^2)\le2\min(1,\|v\|^2)+2\min(1,\|w\|^2)$ and apply ⟨2⟩1 with bounded convergence to the exterior part off $J_R$. The other part costs at most the smaller of the norm integral and $|V_R|$, per field. Hence
$$
 \frac d{8\pi}\le b^{-1}\int_{V_R}T_R
 \le o(1)+2W\widehat{\mathbb E}\min(3,\pi X_R).
$$
For large radii the first term is at most $d/(32\pi)$. Below the threshold $d/(64\pi^2 W)$ the expectation including its prefactor costs at most $d/(32\pi)$. The remaining $d/(16\pi)$ costs at most $6W$ times the probability in (4).

⟨1⟩3. **QED** by ⟨1⟩1–2 and $b^{2/a}=B^{2/a}R^{-2}$. The finite inverse-square assumption is used only in the complementary spectral part.

## 2. A zero-one test for higher inverse powers

**Theorem 2.** Fix $p>2$ and real $e$. For each of the following three properties separately the probability is zero or one and is the same for $\nu=\sigma$ and for every fixed $\nu=\mu_v$ with $v\ne0$ deterministic of finite support.
$$
 \begin{array}{ll}
 {\rm (i)} & \nu(B_\delta^e)=o(\delta^p),\\
 {\rm (ii)}& \displaystyle\int |x-e|^{-p}d\nu(x)<\infty,\\
 {\rm (iii)} & \displaystyle\int_{0<|x-e|\le 1/2}
      \frac{|x-e|^{-p}}{1+\log_2(1/|x-e|)}\,d\nu(x)<\infty .
 \end{array}                                                         \tag{5}
$$
In (iii) we require no atom at $e$, automatic almost surely for the operators considered. The same conclusion holds with big $O$ in (i). The common answer can depend on the test and on $p,e$.

⟨1⟩1. A deterministic source $v$ for a self-adjoint operator $T$ in this argument has an inverse-square integrable spectral measure at $e$ precisely when $(T-e)z=v$ has a solution, on the full-probability event of injectivity. This follows by the spectral theorem, with the solution in the domain since $x/(x-e)=1+e/(x-e)$. On the plane the existence event itself is Borel by spectral inversion, using the value $+\infty$ at the pole in the inverse-square integral. Its probability is zero or one by the affine argument of [Pointwise escape Theorem 2](pointwise-escape.md). Explicitly, with the equation at site $y$ removed, the possible pairs consisting of $z_y$ and the residual at $y$ with potential zero form an affine subset of $\mathbb C^2$, possibly empty. The missing equation intersects this set with the line of slope $-q_y$ through the origin. A singleton away from zero intersects at most one such line, and an affine line away from zero intersects all except possibly one. A set containing zero always intersects. Thus sections are null or conull. Refreshing a finite set one site at a time leaves the indicator unchanged almost surely, by Fubini. The refreshed indicator is independent of the old variables on that set. Independence of all cylinders gives probability zero or one. The argument applies also to the deletion. At fixed $e$ injectivity follows from conditional site averaging and the countable set of basis vectors.

⟨2⟩1. If any fixed nonzero $v$ has positive probability of an inverse-square integrable plane measure, it has probability one. The limiting inverse vector $z$ is nonzero. Some fixed $y$ satisfies $\Pr(z_y\ne0)>0$. Resample that site independently, giving the new operator $K'=K+tP_y$ with $t\ne0$ almost surely and $P_y=|\delta_y\rangle\langle\delta_y|$. Both solutions $z,z'$ exist almost surely and $(K'-e)(z-z')=t z_y\delta_y$. Thus the inverse-square event at $\delta_y$ has positive probability, hence probability one. Covariance and countability give it simultaneously at all sites. By linearity this includes all finite-support vectors. The Schur identity for $(K-e)z=\delta_o$ gives $z|_{o^c}=z_o D_e^{-1}h$ with $z_o\ne0$, since the deletion is injective. Conversely, if $D_e^{-1}h$ exists, the rooted solution is $w_\infty/(q_o-e-h^*D_e^{-1}h)$ and has nonzero root entry almost surely by conditioning. Hence the common inverse-square property agrees with $L_0(e)<\infty$.

⟨2⟩2. Every property in (5) or its big-$O$ variant implies the inverse-square property. For (i) use dyadic annuli and $p>2$. For (ii) and (iii) the weights dominate a positive multiple of the inverse square near the origin. Thus if $L_0(e)=\infty$ almost surely all tests fail almost surely for each indicated source. In the rest of the proof work in the finite alternative. In particular every diagonal resolvent of the plane has a finite limit, since every site column converges in norm by the spectral theorem.

⟨1⟩2. We give an equivalent test at the countable heights $s_j=2^{-j}$, $j\ge1$. Set
$$
 k=\lfloor p/2\rfloor+1,\quad r=k-p/2>0,\quad
 F(z)=(T-e-z)^{-1}v,\qquad
 A_j=s_j^r\|F^{(k-1)}(i s_j)\|/(k-1)! .
$$
Here $T=K$ or $K^{(o)}$, $v$ is its source, and $\nu$ its scalar source measure. The derivative identity from the nonreal inverse gives
$$
 A_j^2=s_j^{2k-p}\int ((x-e)^2+s_j^2)^{-k}\,d\nu(x).                \tag{6}
$$
Then the equivalent tests are respectively $A_j\to0$, $\sum_j A_j^2<\infty$, and $\sum_j A_j^2/j<\infty$, with bounded $A_j$ for big $O$.

⟨2⟩1. For (i) use $A_j^2\ge 2^{-k}s_j^{-p}\nu(B_{s_j}^e)$ and dyadic monotonicity between consecutive radii. Conversely set $u_l=s_l^{-p}\nu(B_{s_l}^e)$. On $s_{l+1}<|x-e|\le s_l$ with $l<j$ the contribution is at most $2^{2k}2^{-(2k-p)(j-l)}u_l$. Inside $B_{s_j}^e$ use $u_j$ and outside $B_{1/2}^e$ use $2^{2k}s_j^{2k-p}\|v\|^2$. A geometrically weighted convolution preserves convergence to zero and boundedness, by first separating finitely many initial terms.

⟨2⟩2. For (ii) and (iii) write the summation weight as $\omega_j=1$ or $1/j$ respectively. For $s_{l+1}<|x-e|\le s_l$, the $j=l$ term in the sum of kernels in (6) is at least $2^{-k}\omega_l 2^{lp}$. For $j\le l$ the upper bound per term is $\omega_j 2^{jp}$, and $\omega_j/\omega_l\le1+l-j$. For $j>l$ use $2^{2k}\omega_l 2^{lp}2^{-(2k-p)(j-l)}$. Summing gives comparability to $\omega_l 2^{lp}$ with constants bounded above by
$$
 (1-2^{-p})^{-2}+2^{2k}/(2^{2k-p}-1).
$$
This is comparable to the indicated weight of (5), since $l\le\log_2(1/|x-e|)<l+1$. Off $B_{1/2}^e$ the kernel sum is bounded by the geometric series, and a pole makes it infinite. Tonelli proves the equivalences.

⟨1⟩3. Each test is stable under the following operations on the functions $F$. One may take bounded linear maps, products of scalar and vector functions, sums and reciprocals of scalar functions with a nonzero limiting value at the heights, where reciprocals need only be defined near each sufficiently late height. In this statement require also that the functions have a finite norm limit at the heights and that each derivative of positive order less than $k-1$ have at most polynomial growth in $j$. For any resolvent vector passing the indicated test these extra properties follow automatically.

⟨2⟩1. Indeed $A_j^2=O(1+j)$ in every case, so $\nu(B_{s_j}^e)=O((1+j)s_j^p)$ by ⟨1⟩2. The norm limit follows by the inverse-square integral. For $1\le l\le k-1$, the squared norm of the $l$th inverse power at $i s_j$ is bounded by a constant times
$$
 1+(1+j)s_j^{p-2l}+\sum_{i=1}^{j-1}(1+i)2^{-(p-2l)i}=O((1+j)^2),
$$
by the same annular split since $2l\le p$. This controls derivatives through order $k-2$.

⟨2⟩2. In the Leibniz rule at order $k-1$ a derivative of top order is multiplied only by bounded zeroth-order factors. Other terms grow polynomially, so multiplication by $s_j^r$ makes them square summable and tending to zero. At lower orders only polynomial bounds are needed. For a reciprocal use the derivative rules for $F\cdot(1/F)=1$, inducting on order and using boundedness of the reciprocal for large $j$. This proves the claimed stability for all tests. The function $z\mapsto e+z$ also passes each test.

⟨1⟩4. Fix a deterministic plane source $v$ and a site $y$. For almost every field outside $y$ choose a base value of $q_y$ for which the diagonal resolvent has a finite limit, possible by ⟨1⟩1. Write $R=(K-e-i s_j)^{-1}$ at this value, and $R_t$ for the inverse with the real increment $t$ at $y$. Then
$$
 (1+tR_{yy})^k R_t^k v=
 \left((1+tR_{yy})R-tR P_y R\right)^k v .                           \tag{7}
$$
This follows by the rank-one identity and holds for each height. The right side is a vector polynomial in $t$ of degree at most $k$. For every $t$ except at most one, the scalar $(1+tR_{yy})^k$ has a finite nonzero limit. If the test holds at $k+1$ distinct such values, Lagrange interpolation of the right side, followed by multiplication by $s_j^r$, gives the required decay, boundedness or weighted square summability at every other such $t$. All interpolation coefficients are independent of $j$. The reverse division in (7) is bounded at late heights for each regular $t$. Otherwise at most $k$ regular values pass. Thus the sections are null or conull, and the same refreshing argument as ⟨1⟩1 proves zero-one. All tests are Borel by (6) and measurability of the nonreal entries.

⟨1⟩5. If the test holds for $v$ almost surely, put $R(z)=(K-e-z)^{-1}$, $R'(z)=(K'-e-z)^{-1}$ for an independent resampling at the site $y$ chosen in ⟨1⟩1, substep 1. With positive probability $\langle\delta_y,R(z)v\rangle$ tends to a nonzero limit at the heights. On this event
$$
 R'(z)\delta_y=\frac{R(z)v-R'(z)v}{t\langle\delta_y,R(z)v\rangle}
$$
near the late heights. Both numerator terms pass the test almost surely. By ⟨1⟩3 the left side passes with positive probability and therefore almost surely by ⟨1⟩4 and equality of the resampled law. Covariance and linearity then give the test for every fixed finite-support source. In particular it passes for $\delta_o$.

⟨2⟩1. For the deletion use the Schur identities with $F_o(z)=R(z)\delta_o$ and $U(z)=(K^{(o)}-e-z)^{-1}h$,
$$
 U(z)=\frac{F_o(z)|_{o^c}}{F_o(z)_o},\qquad
 F_o(z)=\frac{\delta_o+U(z)}{q_o-e-z-h^*U(z)} .
$$
Both scalar denominators tend to nonzero limits almost surely by ⟨1⟩1. The operations in ⟨1⟩3 apply in both directions. Thus the root test and the deleted-source test agree almost surely on the product field.

⟨1⟩6. **QED** by ⟨1⟩1–5. In particular, if the common answer for a property is zero, every fixed nonzero local probe vector fails it almost surely. This does not claim simultaneous failure on a sample-dependent choice of vector.

## 3. Application to the plateau and to the sector weights

**Theorem 3.** Under (1) the conclusions (2) and, with the additional frequency hypothesis, (3) hold. They also hold at a positive sector under the following hypotheses. Take a nonempty finite set $\mathcal E$ of centres, $0<a<2$, and the tightness condition
$$
 \lim_{L\to\infty}\limsup_{R\to\infty}R^a
 D_R\big(\{E:\operatorname{dist}(E,\mathcal E)>L R^{-a}\}\big)=0 .    \tag{8}
$$
Fix $e\in\mathcal E$ and a Borel sector $V$ containing a neighbourhood of $e$ and excluding neighbourhoods of the remaining centres. If $\limsup_R R^aD_R(V)>0$, then (2) holds there. If $\liminf_{j\to\infty}2^{ja}D_{2^j}(V)>0$, then (3) also holds there. In particular these statements do not require a separate time law.

⟨1⟩1. On the infinite alternative for $L_0(e)$ the conclusions follow from Theorem 2, step 1, since $p>2$. On the finite alternative, (4) gives an event of probability at least $d/(96\pi W)$ at each sufficiently large radius of (1). On that event
$$
 (Hb)^{-p}\sigma(B_{Hb}^e)\ge
          \frac{d\gamma B^{-2/a}}{64\pi^2 W H^p}.
$$
If the little-$o$ property held almost surely, the event probabilities would tend to zero by bounded convergence. Thus Theorem 2 gives the first assertion of (2) for each stated source almost surely. Finiteness of the inverse $p$ integral would imply little-$o$ by restricting this integrable function to the shrinking balls. This proves (2).

⟨1⟩2. Suppose (1) holds at every sufficiently large dyadic radius. Set $R=2^j$, $b_j=B2^{-ja}$. Choose a positive integer $l$ with $H2^{-la}<\rho$. The sets $J_{2^j}$ of Lemma 1 are disjoint along $j=l,2l,\ldots$ and lie inside $B_{1/2}^e$ eventually. On the event in (4), the integral in (3) restricted to this set is at least
$$
 \frac{d\gamma B^{-2/a}}{64\pi^2 W H^p}
       \frac1{1+|\log_2(\rho B)|+ja}.
$$
Indeed $|x-e|\le Hb_j$ and $|x-e|\ge\rho b_j$ there. If (3)'s integral were finite almost surely, the sum of the event indicators weighted by $1/j$ along these indices would be finite almost surely. Divide its partial sums by the sum of the same weights, which diverges. The resulting variables are bounded by one and tend to zero almost surely. Their expectations have positive lower limit by (4), a contradiction. Theorem 2 now proves (3). No independence across scales has been used.

⟨1⟩3. Under (8), choose one fixed $L$ giving outside scaled cost at most one eventually. The bound $D_R(I)\le W|I|$ then gives $D_R(\mathbb R)\le C_0 R^{-a}$ eventually with $C_0=1+2WL|\mathcal E|$. Select $w>0$ with $D_R(V)\ge w R^{-a}$ on the indicated sequence, or at every sufficiently large dyadic radius for the second assertion. Choose $L'\ge L$ so that eventually the outside cost at $L'$ is at most $(w/4)R^{-a}$. Take an integer $m\ge2$ with $C_0 m^{-a}\le w/4$. For large $R$ only the interval about $e$ meets $V$ among the $L'R^{-a}$ neighbourhoods, and that interval lies in $V$. Thus
$$
 D_R(B_{L'R^{-a}}^e)-D_{mR}(B_{L'R^{-a}}^e)
 \ge (w/2)R^{-a}.
$$
This is (1) with $B=2L'$, $C=1/2$ and $d=w/(4L')$. Necessarily $d\le W$. If only a positive total upper limit is known, (8) and a finite partition into such sectors ensure that at least one of them has a positive upper limit.

⟨1⟩4. **QED** by ⟨1⟩1–3. The first local estimate still needed for the divergent-column input is to rule out the finite inverse-square alternative itself. Lemma 1 loses $R^{-2}$ in the resolvent height. At energy width $b$ the mass it forces is only of order $b R^{-2}$, so for $a<2$ this method is compatible with summable inverse-square contributions.
