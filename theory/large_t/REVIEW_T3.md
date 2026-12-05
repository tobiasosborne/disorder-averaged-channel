# Supplemental referee report on the chain, strip and hypercubic nodes

I used the dictionary's units and the notation of each node. In particular, `ch` uses $\mathsf b$ for the exact chain base and $\mathsf b_\sharp$ for its explicit upper bound. The comparisons are against REPORT27 and REVIEW27/27b, REPORT28 and REVIEW28, and REPORT25 and REVIEW25, respectively. The theorem statements listed as unchanged below retain their original hypotheses and constants.

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| A1 | `ch-leads` | FALSE as written | Yes, qualify range atomlessness in (f) |
| A2 | `ch-leads` | CORRECT | No |
| A3 | `ch-leads` | CORRECT | No |
| A4 | `ch-crossing` | CORRECT AFTER REPAIR | No |
| A5 | `ch-local` | CORRECT AFTER REPAIR | No |
| A6 | `ch-profile` | CORRECT | No |
| A7 | `ch-profile` | CORRECT AFTER REPAIR | No |
| A8 | `ch-shear` | CORRECT AFTER REPAIR | Yes, specify the weighted discard cost in (d) |
| A9 | `ch-marks` | CORRECT | No |
| A10 | `ch-profile` | CORRECT AFTER REPAIR | No, uses A7 and A8 |
| B1 | `sr-quarter` | CORRECT AFTER REPAIR | No |
| B2 | `sr-bond`, `sr-resampling` | CORRECT | No |
| B3 | `sr-criterion` | CORRECT | No |
| B4 | `sr-window`, `sr-strips` | CORRECT | No |
| C1 | `cu-rate` | CORRECT | No |
| C2 | `cu-confinement` | CORRECT | No |
| C3 | `cu-pointwise`, `cu-fixed-distance` | CORRECT | No |

## A1. Atoms of the finite marked range

The antecedent in `v-marks` step 1.7.4 is $m=n-1\ge1$. The assertion in `ch-leads` $f$ omits it. At $n=1$, (S_0=0) is the entire radial sequence. Its range equals zero on every sample, also after weighting by the nonzero squared-mark measure for landing 1. The source §3 step 5 and REVIEW27 §1 establish the physical identification for this landing as well.

For $n\ge2$ and a deterministic threshold $H\ge0$, condition on the leads and on the interior variables through (v_{j-1}), for $0\le i<j\le m$. The earlier (R_{i+1}) and both $\check D$ entries up to index $j$ are then fixed. The zero-pivot induction in `v-marks` step 1.7.2 gives $\check D_j\ne0$ almost surely. Therefore (R_{j+1}^2) is a quadratic in (v_j) with leading coefficient $\check D_j^2/h^2>0$. The equality $R_{j+1}^2=R_{i+1}^2e^{\pm2H}$ has conditional probability zero. The finite union over pairs includes the event $\operatorname{rg}_m=H$, even for $H=0$. The density in `v-marks` (2) preserves those null events. The argument is for each fixed threshold and energy.

**Replacement.** In $f$, replace the phrase “zero probability of range equalities” with

```tex
zero mass at every deterministic range threshold for $n\ge2$
```

Replace the range-equality clause of step 1.5.4 with

```tex
For $m=n-1\ge1$ and any fixed $\mathcal H\ge0$, condition on both
leads and on the disorder through $v_{j-1}$ for each $0\le i<j\le m$.
The pivot $\check D_j$ is almost surely nonzero. Thus $R_{j+1}^2$
is a nonconstant quadratic in $v_j$, while $R_{i+1}^2$ is fixed.
Consequently $\abs{S_j-S_i}=\mathcal H$ is null, and taking the union
over pairs proves the assertion for the range, also under the
weight of \nref{v-marks} (2). For $n=1$ the range is identically zero,
and a radial event is evaluated directly on $S_0=0$.
```

**Downstream.** The null-event argument can justify passing fixed radial cuts through a finite-lead approximation for $n\ge2$. The joint spectral identification by continuous tests already identifies the measure and its Borel restrictions, and the angular bounds can also be applied directly with the real limiting leads. The one-bond atom affects neither `ch-crossing`'s radial estimates at $m\ge 2\mathsf D$, `ch-plateau`'s uncut coefficient, nor `ch-marks` and `ch-profile`'s large-distance CDF arguments. No constant or other statement changes.

## A2. Strong resolvent limit on the lead

`u-riccati` (a) explicitly includes strong convergence of the finite half-line resolvents at nonreal energy. Its step 1.1 uses decoupled exterior extensions, the same coupling needed in `ch-leads` step 1.5.2. Concretely, the real diagonal multiplication operator is self-adjoint on its maximal domain and has the finitely supported vectors as a core. The hopping is a bounded self-adjoint perturbation. If (H_N) drops the bond at $N$ on the same half-line, then for any core vector $f$, (H_N f=Hf) for all sufficiently large $N$. Thus ((H_N-z)^{-1}(H-z)f=f) eventually. The vectors ((H-z)f) form a dense set by the core property, and $\|(H_N-z)^{-1}\|\le1/\eta$. This proves the claimed strong limit. The decoupled exterior extension contributes zero to the resolvent column from site 1. This verifies REPORT27 §3 step 5 and the citation in the node.

**Downstream.** This identifies the positive-width column in the coupled limit used by `ch-shear` and in the passage to real physical marks. It changes no constants.

## A3. The negative moment at real energy

For any finite interval or any principal depletion at deterministic $E$, the determinant of $\widetilde H-E$ is a nonzero polynomial in its Gaussian variables. The product of its diagonal variables has coefficient one. There are finitely many principal depletions, so all of their resolvents have real boundary values almost surely. At $s=1/2$, `s-remainder` (a) bounds the positive-width moment on the unique path of length $r$ by
$$
 c_{1/2}(h^{1/2}c_{1/2})^r,qquad
 c_{1/2}=2^{-1/4}\Gamma(1/4)/\sqrt\pi .
$$
Fatou along $\eta\downarrow0$ gives the same bound at zero width. The real Schur proof in B1 also gives this constant even conditional on the off-path potentials for the path term. Since $c_s(h^s c_s)^r\le c_s(1+h^sc_s)^{14}$ for $0\le r\le13$, it fits (3) after multiplying by $q^{r-14}\ge1$. Long paths in `ch-leads` use the separate angular estimate, or its real limit by Fatou.

There is also an almost-sure **norm** boundary value for the infinite lead column at a fixed deterministic $E$ in the band. First pass the positive-width column bound to the half-line by A2 and Fatou. The squared column norm is the spectral integral of $((\lambda-E)^2+\eta^2)^{-1}$ against the boundary-site measure. As $\eta\downarrow0$ it increases, and the uniform $1/2$-moment bound implies that the limiting integral is finite almost surely. Spectral dominated convergence on the boundary vector now gives the norm limit. The real column so obtained agrees with (e) by uniqueness of the limit in probability. This argument concerns one fixed energy, in agreement with the scope of the node.

**Downstream.** The real short-path estimate is needed for the real column and coupled estimates and hence for the lead inputs valid at every $h$ to `ch-crossing`, `ch-plateau`, `ch-marks` and `ch-shear`. The bound and every downstream constant survive.

## A4. All-disorder crossing comparisons and plateau constants

REPORT27 §4 steps 1–3 use `v-marks` steps 1.1–1.8 and `v-crossing`'s three proof steps, including the volume passage.

- **Operator tail (1) and compact lower base.** For the two Gaussian cutoffs the inner omitted norm is at most $2\sqrt{2u_\ast hM}\le\gamma_\flat^2/64$, using $h/(1+h)\le1$ and $M<1/2$. Each outer term is at most $\sqrt{2h/u_\ast}\exp[-h^2(R_\ast-u_\ast^{-1})^2/2]\le\gamma_\flat^2/128$ by the definition of $R_\ast$. Put $P=\mathbf1_{[-R_\ast,R_\ast]}$. Then $P\mathcal R_E P=0$ for $|E|>\mathsf K$. Inserting the projections in $\mathcal B\mathcal R_E\mathcal B$ costs at most $2\gamma_\flat^2/16$ since $\|\mathcal B\|\le1$. Pairing the $m-1$ middle factors of $K_E^m$ gives $(\gamma_\flat^2/8)^{\lfloor (m-1)/2\rfloor}\le(\gamma_\flat/2)^{m-2}$, including $m=2$. The strict inequality at each $h>0$ is in `u-transfer` (a); `ch-leads` (a) supplies the explicit geometric replacement. For $|E|\le1$, the Gaussian mass of $|v-E|\le h$ is at least $2h\rho(1+h)$, and $\|A((v-E)/h)\|\le2$ there (the Frobenius norm is at most $\sqrt3$). Thus $K_E1\ge h\rho(1+h)$, and iteration gives $\mu_E\ge h\rho(1+h)\ge2\gamma_\flat$. Both arguments are valid for all $h>0$.
- **Static (4), Abel (6), and the all-width upper bound.** The six-step and open angular estimates in `v-bridge` (b),(e), including its (5), are stated at every fixed $h>0$ on the entire band $|E|\le\mathsf K$. The two substitutions of `v-marks` step 1.2 and the absorption comparison of step 1.4 work for every $h>0$ (see A8). Given the leads, the unrestricted upper comparison is $2\pi hM^2\mu_E^m\mathcal O_m$ with the appropriate event. The static lower comparison retains both endpoint angles in $\mathfrak I$ and both lead norms at most $\beta_0$. Markov gives an excluded probability at most $2\upsilon_h/(1+4\upsilon_h)<1/2$ and on the retained leads $|a_\bullet|\le h\sqrt{\beta_0}$. Both endpoint Gaussian factors are then at least $\rho(\mathsf K+2h+h\sqrt{\beta_0})$, and the denominator is at most $(1+2\beta_0)\sum R_i^2$. The factor from these restrictions and from $m=n-1\ge n/2$ is covered by the printed $V$, for the lower bound and all three angular upper tests. For (6) the early comparison uses the suffix-minor absorption bound and the cutoffs $\beta_l(z)\le n^{16},\ |v_0|\le n$. They give $R_1\le k_0(n+1)^9$ at every $h>0$ because $R_1\le1+(n+\mathsf K)/h+n^8$. The deep normalized multiplier costs at most $n^{-5}$ using the stated height cutoff, and the low-$W_m$ multiplier at most $2n^{-5}$. The unweighted critical mass is bounded by the eigenfunction ratio, at most $\mathsf B$. The left lead exception costs $\upsilon_h n^{-4}$ times the unrestricted bound. The first Gaussian for $|v_0|>n$ supplies $e^{-n^2/2}$. These costs and the small-range angular bound fit $V_1$ and the two terms in (6). None needs a geometric lead estimate with ratio $a_s<1$.
- **Late recovery.** In `v-marks` step 1.5 the two endpoint equations and the good real lead bounds give the same $k_0(n+1)^9$ tests for the endpoint ratios. The determinant-one frame expansion, the bounds $|a(z)-a(E)|\le\eta\beta(E)$ and $\beta(z)\le\beta(E)$, and the ordered perturbation estimate are uniform in $h$ with the printed $k_0$, which includes $1/h,h,\mathsf K/h$. The width condition makes the solution and center errors no larger than in that step. The denominator is bounded by $(1+\epsilon)^2$ times the static denominator, and the Poisson estimate retains at least $(1-4(n+1)\eta\mathsf Z_n/(\pi\epsilon))e^{-2\epsilon}$ of the real Gaussian on $|c_0|\le n$. Their ratio is at least $1-8\epsilon$ under the stated test. Each bad lead costs $\upsilon_h n^{-4}$ times the conditional upper bound. The stated width test supplies the smallness of the perturbation.
- **Floor (7), far landings, and tails.** The static lower estimate at landing $d$ on $[-1,1]$ gives $2V^{-1}(2\gamma_\flat)^{d-1}d^{-3/2}\ge V^{-1}\gamma_\flat^dd^{-3/2}$. The compact far-landing ratio follows from charging each $n>2d$ to the lower density at $d$ at the same energy, and summing $V^2\mathsf b_\sharp^{n-d}$. Outside the band the angular $L^2$ test uses the constant unit functions and $W_m\le1$; summing the paired bound and integrating over a set of length at most $2d$ gives the printed intermediate-energy tail. The root spectral Chernoff bound in `s-remainder` (f) costs only the degree bound $\le4$ and $d>4h$, independent of the hypotheses on its animal remainder. The large-potential events are paid in physical disorder after the energy integral and include the reconstructed terminal potential for the static estimate. The positive-width high-energy bound follows from projecting the finite resolvent expansion and the three-letter moment estimate (A7). At fixed width and time the passage to the line uses A2's core argument on both sides. For the finite plateau totals use `u-rate` (e), and for the radial version use `ch-leads` (f) with A1. The small-$h$ geometric summations in `v-marks` steps 1.6.5 and 1.7.1 themselves would be invalid at large $h$. The node replaces those steps by the bounds valid at every $h$.
- **Energy bounds (8), (9).** Write $B'=\mathcal B/\mathsf b$, $P_\perp=1-|\varphi\rangle\langle\varphi|$, and $D_E=(1-m_\ast^2)\|P_\perp\mathcal R_E\varphi\|^2$. For unit $u$ the squared-norm loss of $B'\mathcal R_E B'u$ is at least
  $$
  (1-m_\ast^2)(\|P_\perp u\|^2+\|P_\perp\mathcal R_E B'u\|^2).
  $$
  The first term suffices if $\|P_\perp u\|\ge\mathsf s_E/4$. Otherwise the second norm is at least $\mathsf s_E\sqrt{1-\mathsf s_E^2/16}-m_\ast\mathsf s_E/4\ge\mathsf s_E/2$. Thus the squared norm is at most $1-D_E/16$, and taking one square root for the norm and another for the paired spectral radius gives $\mu_E\le\mathsf b$1-D_E/16$^{1/4}\le\mathsf b e^{-D_E/64}$. By evenness, the reflection overlap is the translate overlap $a_E=\int\cos(Ek/h)|\widehat\varphi(k)|^2\,dk\in[0,1]$. Then $\mathsf s_E^2=1-a_E^2\ge1-a_E$, giving the stated band integral by $1-\cos t\ge t^2/4$ for $|t|\le1$. Its positivity follows by pairing the positive eigenfunction with the nonnegative squared-sinc test in `v-marks` step 1.8.3. The lower bound is the sign-paired Gaussian factor $e^{-mE^2/2}\cosh(E\sum_i ha_i)$ and the $m$-th root. The spectral facts about $\varphi,m_\ast,\mu_0$ are in `u-transfer` and `v-marks` step 1.8.1 and use the strictly positive compact kernel at each $h$. Integrating the Gaussian upper bound gives (9), with the original $\mathsf b$ or the weaker geometric sum using $\mathsf b_\sharp$. Its lower bound uses the energy interval of length $2d^{-1/2}$ at landing $d$.
- **Crossing tests and (3).** The noncompact and large-potential cost uses the second line of (2) and $1/\eta\le 2e^d/h$ for all early times, since $c<1$. The absolute estimates divided by the explicit floor are the four comparisons in `v-crossing` step 1.1. In particular $d\ge e^4C_\ast^2/\gamma_\flat$ gives $(C_\ast^2/(\gamma_\flat d))^d\le e^{-4d}$, and $d\ge16(1+4h+|\log\gamma_\flat|)$ pays the Gaussian exponents. The resulting sum is bounded by $\mathcal J_0e^{-d/4}$. In the late estimate these charges use the discarded static energies and potentials. The early height bracket and $n^{-2}$ are covered by the first fourth-power test, distant landings by the $\mathsf b_\sharp$ logarithmic test, and the exterior costs by $4\log(\mathcal J_0/\epsilon)$. The late range cost is bounded by $V^2(L_0^{-2}+100/(nL_0^2))\le2\epsilon$ using $e^{-x/8}\le100/x^2$ and $d\ge1000$. The two lead costs total at most $2V^2\upsilon_hn^{-4}\le\epsilon$. The second fourth-power test pays the $62\log(2d+1)$ width error using $62\log(2d+1)\le248d^{1/4}$ and $C-10\sqrt2L_0>1$. The last test pays the integrated $xe^{-x}$ tail beyond $e^{\sqrt d}$. The original `v-crossing` proof uses no other restriction on $h$.

For (3) the lower integral on $|E|\le d^{-1/2}$ is at least $2e^{-1/2}V^{-1}\mathsf b^{d-1}d^{-2}$ directly. The upper compact integral is at most $V\sqrt{\pi/c_E}\,\mathsf b^{d-1}d^{-3/2}(d-1)^{-1/2}/(1-\mathsf b_\sharp)$. Converting units costs at most (2). The noncompact estimate divided by the floor is at most $\mathcal J_0e^{-d/4}$, which is at most $\epsilon$ at the stated onset. The floor in units $\mathsf b^{d-1}d^{-2}$ is at most $\mathsf b V^{-1}\sqrt d\,2^{-d}$ since $2\gamma_\flat\le\mathsf b$. This fits the extra (1), and proves the asserted $\Theta_h$ at fixed $h>0$.

**Replacement.** In step 1.2.1 replace the sentence starting “The three compact terms” and its bookkeeping parenthesis by

```tex
The following are the tests in \nref{v-crossing}, step
$\langle1\rangle1$ and step $\langle2\rangle1$ of $\langle1\rangle2$,
with $\mathsf b_\sharp$ and $\upsilon_h$ substituted.
For $d\le n\le2d$ the relative contribution is at most
$VV_1[(\mathcal H_0+1)/\sqrt n+n^{-2}]$.
The height term is at most
$c+[\log(4k_0)+40\log(2d+1)+1]/\sqrt d$.
The first fourth-power test in (2), using
$\log(2d+1)\le4d^{1/4}$, bounds the bracket divided by $\sqrt d$
and $n^{-2}$ each by $\epsilon/\mathcal A_0$.
Together with $c=\epsilon/\mathcal A_0$ this gives $3\epsilon$.
The test $d\abs{\log\mathsf b_\sharp}\ge\log(\mathcal A_0/\epsilon)$
makes the far compact landings cost at most $\epsilon$.
The second entry of (2) and $1/\eta=2JT/h\le2\ee^d/h$
give the exterior budget $\mathcal J_0\ee^{-d/4}$, at most
$\epsilon$ by $d\ge4\log(\mathcal J_0/\epsilon)$.
```

In Reading (vi) use “The early bound uses $3\epsilon$ from the through-$2d$ compact comparison, $\epsilon$ from the farther compact landings, and $\epsilon$ from the noncompact error budget, as in step 1.2.1.” In step 1.3.2 remove “using $d^{1/2}/\sqrt{d-1}\le2$” from the lower-bound sentence and attach it to the upper-bound sentence, where the factor occurs.

**Downstream.** The estimates support the sharp plateau and energy majorants and the effective confinement of first times used in `ch-plateau`, `ch-marks` and `ch-profile`. The repaired bookkeeping keeps every threshold, estimate and constant of (1)–(3).

## A5. The boundary series and its constants

In the notation of REPORT27 §5 step 3, put (W=W_c), (L=2+2W), (C=C_p), and let (t(y)=e^y e^{-e^{2y}/2}). The required Doob factor in the moment bound is the **ratio** $g_E(\theta')/g_E(\theta)$, bounded by $G_r=U/(2a_\ast)$. Indeed the positive eigen-equation for (K_E^6) and its density bounds imply $2a_\ast\le\mu_E^6g_E(\theta)\le U$ with $\int g_E=1$. In the integral for the eighth exponential moment, $e^{8|u|}e^{-u}\le$2+|a|$^9$, since both the step norm and its inverse are at most $2+|a|$. This checks $C_p$ at zero and the hatted $C_p$ on $|E|\le1$. In both cases the sixth-step contraction gives the corrector bound $2C_p\sum_{i\ge0}(1-1/B)^{\lfloor i/6\rfloor}=12BC_p$, with hats as appropriate.

The defect divided by $t$, using the three inequalities of REPORT27 §5 step 3, is bounded as follows.

1. For $y<-L$, the clipping loss divided by $t$ is at most $e^{1/2}Ce^{y+2W}\le e^{1/2}C$. The killing loss divided by $t$ is at most $2e^{1/2}Ce^y(1+|y|+W)\le4e^{1/2}C$, since $W\le |y|/2$ there and $t'e^{-t'}\le1/e$ for $t'\ge0$. To see the killing estimate itself, bound $F_0(y+u)\le |y|+W+|u|$, $1-k(y)k(y+u)\le e^{2y}(1+e^{2u})/2$, and use the eighth exponential moment. Harmonicity accounts for the affine part and $z_+\le e^{2z}$ for the final clipping.
2. On $|y|\le L$, the ratio is at most $[2(L+W)+C]\exp(L+e^{2L}/2)$.
3. For $y>L$, it is at most $(y+W+C)e^{-y}\le1+W+C$.

Each is bounded by $100(1+C+W+L)\exp(4L+e^{2L})$ for $L\ge2$. Monotonicity of $x^{-3/2}$ bounds the tail by the integral.
$$
 \sum_{j>N}j^{-3/2}\le\int_N^\infty x^{-3/2}\,dx=2/\sqrt N.
$$
Multiplication by $C_{\rm tr}G_r^2D/2$ gives precisely the node's tail constant. The moment decay after undoing the tilt uses the stationary angular factor $g_E(C_s\theta_0)g_E(\theta_j)/Z_E\le G_r^2$, with $Z_E\ge(\inf g_E)^2$. The contraction bound $1/2$ follows from stationarity and $\int t^2dy=1/2$.

The comparison $\widehat C_p\ge C_p$ follows from $\mathsf b=\mu_0\ge 2\gamma_\flat>0$ by A4, and $h\rho((h|a|-\mathsf K)_+)\ge h\rho(h a)$ by evenness and radial monotonicity. The Gaussian envelope also dominates $h\rho(E+ha)$ whenever $|E|\le\mathsf K$. Multiplying by $12B>0$ and applying the increasing maps $W\mapsto2+2W$ and $(C,W,L)\mapsto100(1+C+W+L)e^{4L+e^{2L}}$ proves every remaining hatted inequality. The Gaussian integrals are finite for every $h>0$. The proof of the compact lower base has no restriction on $h$. The uniform hatted boundary construction here uses its $|E|\le1$ form.

**Replacement.** Replace “and $g$ is bounded by $\mathfrak G_{\mathrm r}$” in step 1.1.3 by

```tex
and the Doob ratio $g(\theta')/g(\theta)$ is at most
$\sup g/\inf g\le\mathfrak G_{\mathrm r}$ by the positive
six-step eigen-equation of \nref{v-bridge}\,(b)
```

The same inequality applies at $E\ne0$ in the uniform construction. Append to step 1.1.4 the explicit comparison

```tex
On $y<-\mathfrak L_\ast$ the ratio is at most
$5\ee^{1/2}C_p$, since $y+2\mathsf W_{\mathrm c}\le-2$
and $\ee^y(1+\abs y+\mathsf W_{\mathrm c})\le2$.
On $\abs y\le\mathfrak L_\ast$ the ratio is at most
$[2(\mathfrak L_\ast+\mathsf W_{\mathrm c})+C_p]
 \exp(\mathfrak L_\ast+\ee^{2\mathfrak L_\ast}/2)$.
On $y>\mathfrak L_\ast$ it is at most
$1+\mathsf W_{\mathrm c}+C_p$.
All are bounded by $\mathsf C_{\mathrm{tr}}$ of (2),
and the same calculation with hatted constants is uniform on $\abs E\le1$.
```

**Downstream.** `ch-plateau` repeats the constant in its truncation bound. `ch-marks` uses it for the decorated tests and `ch-profile` uses the associated boundary limit. The repair preserves their statements and constants.

## A6. Passage from Abel to ordinary averages

`u-riccati` (c) expressly permits any diverging scale, and steps 1.4–1.5 prove the implication for any positive reference times with the indicated relation between width and time. `v-riccati` (c) states the fixed-$\xi$ instance. Its proof has the same generality. For $\xi_d\to\xi>0$, take $T_d=e^{\xi_ds_h\sqrt d}/J$, $\mu_d(dx)=Q_d(T_dx)dx/Q_d(\infty)$, and $\eta_u=u/(2\sigma T_d)$. This is the width in `ch-profile` (b) with $u_d=u$. For each $u>0$, its Abel fraction is $u\int e^{-ux}d\mu_d(x)$. Hence $\int e^{-ux}d\mu_d\to F(\xi)/u$, using the same $T_d$ for all $u$. Push $e^{-x}d\mu_d$ to $[0,1]$ by $y=e^{-x}$. Its $k$-th moment tends to $F(\xi)/(k+1)$, including the total mass for $k=0$. Positivity and bounded total masses permit uniform polynomial approximation, so these measures converge weakly to $F(\xi)dy$. The bounded test $\mathbf1_{[e^{-1},1]}(y)/y$, defined as zero at $y=0$, has a single jump of limiting measure zero. Its integral tends to $F(\xi)$ and is exactly $\mu_d([0,1])=f_d(T_d)$. This is the argument of REPORT27 §7 step 5 and the two referee reports.

The needed conditions on the time observable are measurability, nonnegativity, local integrability and finiteness of the transforms (all hold since $0\le Q_d\le1$ and $Q_d(\infty)>0$). The argument needs no monotonicity of $\bar Q_d$ or bound uniform in $d$ on its normalized value. Continuity in time is used separately for exact first hits. Strong continuity of $e^{-itH}$, boundedness of the half-line projection and dominated convergence give continuity of $Q_d(t)$ with $Q_d(0)=0$, then continuity of the ordinary mean extended to $T=0$. This is the continuity used in `v-crossing` step 1.3 and `ch-crossing` step 1.2.3. Finally, a hypothetical failure of compact uniform convergence at positive $\xi$ produces an offending subsequence of scales. Compactness gives a convergent subsubsequence, to which the sequential limit just proved applies, while $F$ converges at the same arguments by continuity. This proves the claimed local uniformity.

**Downstream.** This implication carries `ch-profile` (b) to (c) and (d), and survives the repairs below to the energy integration. Neither window is presumed monotone. No statement or constant changes.

## A7. Compact energies, high energies, and the intervening range band

**Compact energies.** The exact identity and multiplier bound of `ch-shear` (a) hold algebraically on the entire band $|E|\le\mathsf K$. For this identity use the positive eigenfunction of `v-bridge` (b) there, with $\sup g_E/\inf g_E\le\mathfrak G_{\mathrm r}$. The proof of (2) in step 1.1 uses no small-band lower bound on $\mu_E$. Both the broad-band identity and upper bound are also proved by `v-marks` step 1.4.4 with the replacements in `ch-crossing` (c). Specifically, $2\pi hM^2\mathcal O_m(\mathrm{all})\le2\pi hM^2\mathsf Dm^{-3/2}\le Vn^{-3/2}$ for $m\ge2\mathsf D$. This covers $1<|E|\le\mathsf K$ with the existing $V$. The shallow and deep estimates of `ch-shear` (b)–(d), which use $\mu_E\ge2\gamma_\flat$, are needed only at $E=x/\sqrt m$ eventually in $[-1,1]$. The per-landing coefficient from the energy integral is $(1-\mathsf b)\mathfrak c_h F(\xi)$ in units $\mathsf b^m m^{-2}$, as in REPORT27 §5 step 5 and REVIEW27 §2. The total landing sum contributes $1/(1-\mathsf b)$.

**High energies.** With $P=\mathbf1_{[d,\infty)}$, the first $d$ terms of the expansion of $G(z)\delta_0$ in inverse powers of $z$ drop out after $P$ by support. The exact remainder is $z^{-d}G(z)\widetilde H^d\delta_0$. Expand $\widetilde H^d$ as at most $3^d$ words in the potential and the two hopping shifts. Hölder, with $\mathbb E|v|^{2d}=(2d-1)!!\le(2d)^d$, bounds each word's $L^2$ norm by $[\sqrt{2d}\max(1,h)]^d$, also for repeated sites. Therefore the high-energy Abel cost is bounded by
$$
 \frac{(C_\ast\sqrt d)^{2d}}{\pi\eta_d}
 \int_{|E|>d}|E|^{-2d}dE
 =\frac{2d}{\pi\eta_d(2d-1)}(C_\ast/\sqrt d)^{2d}.
$$
This is at most the printed bound. It holds in infinite volume since $\delta_0$ is in the domain of every power and the $1/\eta_d$ resolvent bound is exact. The logarithm of the relative cost is $-d\log d+O_h(d)+O(\sqrt d)$. On the intermediate band $\gamma_\flat/2\le\mathsf b/4$ by A4 at $E=0$, so its relative cost is exponentially small. Both facts hold for the moving sequences of widths in (b).

**Intervening band.** Let $t=\mathfrak t$, $g_0=g$, and put $b_h=\langle t/(g\circ\mathcal C_{\mathrm s}),\mathfrak H\rangle_{\Upsilon_0}$. This local name denotes the bare boundary pairing in this paragraph only. REPORT27 §6 step 6 and REVIEW27b (c),(d) identify the cutoff open integral with
$$
 \mathcal O_m(X)=2\mathfrak Z_E\langle
 t/(g_E\circ\mathcal C_{\mathrm s}),(\mathcal Q_E^m;X)t/g_E
 \rangle_{\Upsilon_E}.
$$
The identity follows by integrating the common height before the angular path, giving $W_m/2$ and cancelling the two eigenfunction factors in the stationary measure. The tests converge in the weighted sup norm. By `ch-local` (d),(e) the limit of $m^{3/2}\mathcal O_m(\operatorname{rg}_m\le b\sqrt m)$ for $b>0$ is $2\mathfrak Z_0c_\infty b_h^2F(b/\sqrt{v_h})$. The right pairing equals the left by the swap. Subtract the CDF values at the two edges. Including or excluding an endpoint has the same limit by surrounding it with thresholds approaching it and continuity of $F$. Multiplying by $2\pi hM^2$ gives the limit of the upper comparison for the band. Its coefficient uses the bare tests. The coefficient in (1) uses the physical lead tests. In fact $0<\mathfrak P_h<M b_h$: the physical Gaussian factor is at most $M$, the norm exponential is strictly less than one away from the zero of the relevant trigonometric factor, and the pairing has positive mass by $\mathfrak P_h>0$. Thus the physical coefficient cannot be inserted for the upper comparison just by suppressing that distinction. The difference of the two bare CDF limits vanishes as $\delta'\downarrow0$, which is precisely what the squeeze needs.

**Replacement.** Replace step 1.1.3's proof by

```tex
Let $\mathsf X_m$ be the intervening band. Its Abel contribution is
at most $2\pi hM^2\mu_E^m\mathcal O_m(\mathsf X_m)$ by the
common multiplier bound. Writing $f_E=\mathfrak t/(g_E\circ\mathcal C_{\rm s})$
and $\widetilde f_E=\mathfrak t/g_E$, integration over the common height
gives
$\mathcal O_m(X)=2\mathfrak Z_E
\langle f_E,(\mathcal Q_E^m;X)\widetilde f_E\rangle_{\Upsilon_E}$.
Apply \nref{ch-local}\,(d), (e) to these uniformly $\mathfrak t$-dominated
tests at $E=x/\sqrt m$. Their ratios to $\mathfrak t$ converge uniformly.
The scaled upper comparison has limit
\[
 4\pi h M^2\mathfrak Z_0c_\infty
 \langle f_0,\mathfrak H\rangle_{\Upsilon_0}^{\,2}
 \left[F\!\left(\frac{a+\delta'}{\sqrt{v_h}}\right)
       -F\!\left(\frac{a-\delta'}{\sqrt{v_h}}\right)\right].
\]
Here reversal identifies the two pairings, and continuity of $F$
allows either choice of endpoint inclusion. The displayed quantity
tends to zero as $\delta'\downarrow0$.
```

Replace step 1.2.2's proof by

```tex
Use the all-width angular upper bound of \nref{ch-crossing}\,(c)
on the entire band $\abs E\le\mathsf K$:
$p_n^{\rm A}(E,\eta)\le V\mu_E^m n^{-3/2}$.
Only the pointwise calculation (1) requires $\abs E\le1$ eventually.
At $E=x/\sqrt m$,
$m^{3/2}p_n^{\rm A}(x/\sqrt m,\eta_d)/\mathsf b^m\le V\ee^{-c_Ex^2}$;
extend the compact-band integrand by zero outside its $x$-interval.
At each fixed $j=n-d$, use (1), the energy saddle of
\nref{ch-plateau}\,(a), and $\dd E=\dd x/\sqrt m$.
In units $\mathsf b^m m^{-2}$ the energy integral tends to
$(1-\mathsf b)\mathfrak c_h F(\xi)$.
In units $\mathsf b^{d-1}d^{-2}$ the compact integral for every
$j\ge0$ is bounded by $4V\sqrt{\pi/c_E}\,\mathsf b^j$ for $d\ge2$
and $m\ge2\mathsf D$. Dominated convergence in $x$ and then in $j$
therefore gives the total compact coefficient $\mathfrak c_h F(\xi)$.
```

In step 1.2.3 retain the printed tail bounds. Replace their final comparison sentence by

```tex
By \nref{ch-crossing}\,(c) at $E=0$,
$\gamma_\flat/2\le\mathsf b/4$. The intermediate band is therefore
$o(\mathsf b^{d-1}d^{-2})$. The same holds for the high-energy Abel term:
its logarithm in those units is $-d\log d+O_h(d)+O(\sqrt d)$
when $\log(1/\eta_d)=O(\sqrt d)$.
```

**Downstream.** The repair gives the same pointwise and energy-integrated limits (1) and (2) of `ch-profile`. The bare coefficient only multiplies an error sent to zero. The geometric landing factor is essential to the normalization in (2). The ordinary profile and quantiles retain the same scale, CDF and constants.

## A8. The endpoint multipliers and the meaning of the discard cost

The factors in REPORT20 (7),(8) and `v-marks` step 1.2 are exact. At the two widths write $v_0^z=E+\Re a_l(z)+h\tan\theta_0$ and $v_0^0=E+a_l(E)+h\tan\theta_0$. The Jacobian at each width is $\pi hR_1^2d\mathfrak m$. The cofactor $G_{0n}=1/[D_n(z)(v_n-c_z)]$ and the imaginary-part resolvent identity give $\Im c_z=\eta\mathfrak N_z/|D_n(z)|^2>0$. Conditional $v_n$-integration of $(\eta/\pi)|G_{0n}|^2$ is therefore the normalized Poisson convolution divided by $\mathfrak N_z$. The real analogue is the last-site spectral substitution in (7). Undoing the interior tilt gives $e^{S_m}$ and the eigenfunction ratio outside $\mathfrak B_\bullet$. In the real formula the two Gaussian density factors are each $\le M$. In the positive-width formula the first factor is $\le M$, and the terminal factor is a probability average of $\rho$, also $\le M$. The prefix absorption inequality gives $\mathfrak N_z\ge\sum_i\check D_i^2\ge R_1^2\sum_j e^{2S_j}/2$ with the same $\theta_0$, exactly as in REPORT20 §4.4. This verifies the dominator $2M^2W_m$ at both widths. These determinant identities are algebraic for $h>0$, including the full-lead version by `ch-leads`.

The shallow estimate uses this common parameterization and the lead norm estimates. The initial solution has the same real first coordinate at both widths, with imaginary error bounded by $\eta(1+\beta_l(E))/h$. The left Gaussian changes by at most $M\eta n^{16}$ because $\|\rho'\|_\infty\le M$. With the range error $\mathsf e_\ast$ of step 1.4, the terminal center displacement and its Poisson width are at most $\Delta$. Splitting the Poisson law at $\sqrt\Delta$ costs at most $2\sqrt\Delta/\pi$ in probability, giving the asserted $4M\sqrt\Delta$ density bound after the center displacement. The relative denominator error is at most $\epsilon'+4\mathsf P_\ast\mathsf e_\ast+4\mathsf P_\ast^2\mathsf e_\ast^2$, and $\mathfrak N_z/\mathfrak N_0\ge1-\epsilon'$. With $\mathsf P_\ast\mathsf e_\ast\le12\Delta/(1000\mathsf P_\ast^4)$ this gives (5) with room in the coefficient $100$. The deep estimate uses only the positive multiplier bound after restricting to the norm ball and enlarging to the fixed boundary-height tests. In the Haar chart the joint stochastic density is bounded by $\mathfrak G_{\mathrm r}(hM)^3n^{12}/(2\gamma_\flat)^3$. Integrating it over the shear diameter, log-stretch length, angular length $2\pi$, and $n$ possible triples gives (6) as in REVIEW27b (d).

There is one statement-level discrepancy in this same multiplier argument. In (d), $3M^2\mathfrak G_{\mathrm r}n^{-5}$ bounds the **integral with the Abel multiplier**, as in REPORT27 §7 step 3. It need not bound the probability of the two discarded events. For a counterexample to the literal probability assertion, fix $h,E$, and a sufficiently large $n$ that the claimed cost is $<1/2$. At each finite $\tan\theta_0$ and each fixed interior coefficient sequence the real numerator $R_1^2e^{S_m}$ stays fixed as $\eta\to\infty$, while $|D_1(z)|\ge\eta/h$. The second discard event then has probability tending to one under the stochastic path law. Its integrand is small because the denominator is large. For the weighted cost, on the first event use $2M^2W_m$, and on the second use $M^2R_1^2e^{S_m}/\mathfrak D$, and multiply each by at most $\mathfrak G_{\mathrm r}$. This proves the sum of the two stated costs.

**Replacement.** For the definition of the multipliers use

```tex
Let $v_0^z=E+\re a_l(z)+h\tan\theta_0$ and
$v_0^0=E+a_l(E)+h\tan\theta_0$. With
$c_z=z+a_r(z)+hD_{n-1}(z)/D_n(z)$ and
$c_0=E+a_r(E)+h\check D_{n-1}/\check D_n$, put
\[
 \mathfrak B_z=\frac{R_1^2\ee^{S_m}}{\mathfrak N_z}
 \rho(v_0^z)(\mathrm{Pois}_{\im c_z}*\rho)(\re c_z),
 \qquad
 \mathfrak B_0=\frac{R_1^2\ee^{S_m}}{\mathfrak N_0}
 \rho(v_0^0)\rho(c_0).
\]
```

Keep the following definitions of $\mathsf P_\ast,\Delta$. In step 1.1 replace the sentence about the Gaussian bounds by “At zero width each Gaussian factor is at most $M$. At positive width $\rho(v_0^z)\le M$, and the convolution is at most $M$ because the Poisson kernel has mass one.” In (d), replace the “probability cost” parenthesis by

```tex
(their total contribution to the integral in (2), before the
factor $\pi h\mu_E^m$, is at most $3M^2\mathfrak G_{\mathrm r}n^{-5}$)
```

In step 1.5 use “Their discarded **weighted** integral is at most $3M^2\mathfrak G_{\mathrm r}n^{-5}$ by the two pointwise dominators.” The stochastic probability bound (6) applies to the remaining deep paths.

**Downstream.** `ch-profile` step 1.1.2 uses the weighted error and is valid with the clarified statement. The deep exponent, numerical prefactor and all profile conclusions are preserved.

## A9. The physical law's mass and range tightness

For every landing $n$, `ch-leads` (f) identifies the squared-mark measure with the energy-resolved diagonal spectral weight. Its total is $\Pi_{n0}$. The site mixture in `g-marked` (a), steps 1.1–1.2, applies to the line using pure point type and simple eigenvalues from `u-rate` (a). More explicitly, $\sum_{n\ge d}\Pi_{n0}=Q_d(\infty)$ by the half-line plateau identification in `u-rate` (e) and nonnegative summation. The denominator is positive by `v-riccati` (b). This justifies “total mass 1” with the full-line input explicit. It is also the normalization specified in REVIEW27 §7 item 3.

Taking $\psi=\chi_L=\chi_R=1$ in (1) gives the convergence of the range CDF at each $z>0$ once the uncut normalization from `ch-plateau` (d) is used. Because $F(z)\uparrow1$, this gives range tightness: for any positive tolerance choose a finite $z$ with limit upper-tail mass below half that tolerance and then take $d$ large. A finite initial collection of probability laws is tight as well. Energy tightness follows from A4 or directly from the normalized Gaussian saddle with no range test. For the decorated laws one can take only one end test at a time in the uncut limit. The positive pairing with the actual lead kernel defines a probability measure (its mass at test 1 is one). Thus the end marginals converge weakly, and joint tightness in the stated finite products follows by the union bound on compact marginal sets. Product tests identify the limit. This agrees with REVIEW27b's comparison item 4, including $\ell^2$-valued lead columns. This tightness argument does not assume finite-distance atomlessness at every landing.

**Downstream.** This gives the probability interpretation and joint weak convergence within `ch-marks`. `ch-profile` uses the site-level range limit and its own angular majorant, without requiring the separate assertion on the decorated law.

## A10. Scope of the profile and first-crossing quantiles

Part (a) is REPORT27 (16) with the arbitrary log-width sequence used in its proof. The moving multiplier in (b) contributes only $\log(2/(u_dh))=O(1)$ to the log width, and REVIEW27 §4 step 4 gives exactly the simultaneous sequential formulation. A7 verifies the energy integral and the landing sum; A8 corrects the interpretation of the discarded mass. Part (c) follows along every sequence $\xi_d\to\xi>0$ by A6, and the compactness argument there gives the precise locally uniform conclusion of REVIEW27 §4 step 5 and §7 item 4, independently checked in REVIEW27b (e).

For part (d), let $I$ be a nonempty compact subset of $(0,1)$. Use $\epsilon=\min(\min I,1-\max I)/(100e)$ in the estimates proved in `ch-crossing` step 1.2. The early inequality is then strictly below $\min I$ throughout its time range and the late argument forces a hit of $\max I$ by the common upper cutoff. Continuity gives a first equality for every $f\in I$ in this interval. In scaled units the interval lies in $[c/s_h,(C+1)/s_h]\subset(0,\infty)$ with its endpoints independent of $f$. If uniform convergence failed, take a subsequence of offending $f_d\in I$ and pass to limits $f_\ast\in I$ and $\xi_\ast$ in that compact scale interval. The fraction at the first time is exactly $f_d$, so (c) gives $F(\xi_\ast)=f_\ast$. The Brownian bridge has positive probability in a positive-width tube about any fixed piecewise-linear bridge, by the Gaussian partition density and positive interval-confinement probabilities for its conditional bridge pieces. Such tubes give positive mass to every open positive range interval; $F$ is continuous by the range formula, $F(0+)=0$, and $F(\infty)=1$. Thus $\xi_\ast=F^{-1}(f_\ast)$ and $F^{-1}(f_d)\to F^{-1}(f_\ast)$, contradicting the chosen subsequence. The confinement of early times prevents an earlier crossing from being lost when passing to compact positive scales. Continuity, rather than monotonicity of $f_d$, is enough for the equality at first hitting.

Part (e) expresses the actual order of limits. There is no excess claim in (a)–(e) after A7–A8. The curvature comparison with the strong-disorder window is between the stated ordered limits. The finite-distance computations in the remarks are diagnostics and not needed here. This confirms the theorem at fixed $h>0$ with the profile scale $s_h$ and no finite-distance error rate.

**Downstream.** The headline profile and compact quantile limit survive. `ch-open` can retain its discussion of quantitative rates and wider geometries in their current status.

## B1. Real depleted paths with the centered Gaussian cost

REPORT28 §6 step 1 and REVIEW28 §4 use the sharp one-site cost at half power. `b-inputs` (a) gives the finite real expansion and the rough bound. Part (c) uses $c_{1/2}<2$ in its walk estimate. `s-remainder` step 1.1.1 gives the centered maximal-shift argument, which applies directly at real shifts. For real $b$,
$$
 \mathbb E|v-b|^{-s}
   =\int_0^\infty\mathbb P(|v-b|<t^{-1/s})\,dt
   \le \mathbb E|v|^{-s}.
$$
An interval of fixed length has maximal Gaussian mass when centered at zero. At $s=1/2$ a convenient exact comparison is $c_{1/2}\le1+2M\int_0^1(t^{-1/2}-1)dt=1+2M<2$. The value is $2^{-1/4}\Gamma(1/4)/\sqrt\pi$ by integrating the centered Gaussian. For the conditional path estimate, for each fixed path the successive Schur diagonal factors depend only on potentials at unpeeled sites. In the conditioning on the off-path potentials, all on-path potentials remain independent standard Gaussians. The finite family of depleted inverses exists almost surely by the polynomial argument of A3, also conditionally for almost every off-path realization by Fubini. Integrating the path factors starting at the first path vertex bounds each factor by the centered moment without changing the later factors. This proves the claimed conditional bound on each finite deterministic induced graph.

**Replacement.** Use the following in step 1.1.1 and add `s-remainder` to the formal dependencies. The owner note can refer to this proof of the real cost.

```tex
\pf By the real depleted expansion of \nref{b-inputs}\,(a),
a path $\gamma=(x_0,\dots,x_k)$ contributes the product of $h^k$
and the $k+1$ diagonal resolvent factors after deleting earlier
vertices, up to sign. Condition on all potentials off $\gamma$.
The depleted inverses exist for almost every such conditioning
and almost surely in the remaining Gaussians, since the finite
principal determinants are nonzero polynomials. Integrate in the
order $x_0,\ldots,x_k$: the factor at $x_i$ is
$(v_{x_i}-b_i)^{-1}$ with a real shift fixed by the other remaining
potentials, and all later factors are independent of $v_{x_i}$.
The layer-cake argument of \nref{s-remainder}, step
$\langle2\rangle1$ of step $\langle1\rangle1$, gives
$\E\abs{v-b_i}^{-s}\le c_s=\E\abs v^{-s}$ because every centered
interval maximises Gaussian mass among intervals of its length.
Thus the conditional expected $s$-power of this path term is at
most $h^{sk}c_s^{k+1}$. In particular
$c_{1/2}=2^{-1/4}\operatorname{Gam}(1/4)/\sqrt{\pi}
\le1+2M\int_0^1(t^{-1/2}-1)\dd t=1+2M<2$.
Subadditivity and at most $4^k$ paths of length $k$ give
\[
 \E\abs{G^\Omega_{ab}(E)}^{1/2}
 \le2\sum_{k\ge\abs{a-b}_1}(8\sqrt h)^k
 = C_1^2 z_0^{\abs{a-b}_1}.
\]
Jensen gives $\E\abs{G^\Omega_{ab}(E)}^{1/4}
\le C_1 z_1^{\abs{a-b}_1}\le C_1 z_1^n$.
```

**Downstream.** The factor $8\sqrt h$ is used for summability and hence for the constants in the column bound, the quarter-moment rate and its comparisons in `sr-quarter`. Retaining the centered cost proves the full stated interval $0<h<1/64$; substituting the rough bound of `b-inputs` (a) alone would narrow that interval. No downstream constant needs changing.

## B2. Gaussian smoothing on the finite graphs used for joining

The following is exactly the finite-volume lemma of REPORT28 §4 and REVIEW28 §2, independent of $h$ and of the shape or edge set. For fixed self-adjoint $K$ on a finite $N$-site space, let $H=K+\operatorname{diag}(v)$, with $v$ independent standard real Gaussians, fixed projection $P$, and fixed launch $\delta_a$. The expected measure
$$
 \mu=\mathbb E\sum_\lambda\|P\,\operatorname{Sp}_{\{\lambda\}}(H)\delta_a\|^2\,\delta_\lambda
$$
is the convolution of the analogous expected measure $\mu^{\mathrm{cent}}$ for $K+\operatorname{diag}(v-\bar v)$ with the $N(0,1/N)$ density. The mean is independent of the centered field by orthogonal Gaussian projection, and adding $\bar v I$ shifts energies and preserves the full eigenspace projectors. Therefore
$$
 q(E)=M\sqrt N\int e^{-N(E-u)^2/2}\,d\mu^{\mathrm{cent}}(u),
 \qquad 0\le q(E)\le M\sqrt N\,\mu(\mathbb R).
$$
Dominated convergence gives continuity, and positivity holds everywhere when the total mass is positive. For the connected hopping graphs and nonempty landing sets in question, choose a reachable site $y$ in the set. At its graph distance $k$ from $a$, $(H^k)_{ya}=(-h)^k$ times the number of shortest paths, and is nonzero for $h>0$. At least one corresponding spectral projection therefore contributes positive mass. With distinct eigenvalues almost surely, this is the usual squared-mark measure, but simplicity is unnecessary for the smoothing.

In `sr-bond` the detached factors and the joined density each have this version, extending the a.e. inequality by continuity. In `sr-resampling` the nonnegative conditional lower bound on the twice-deleted graph is continuous in the real energy along each deterministic sequence outside the fixed-energy pole null set. The expression is continuous also at $g=0$ when the exterior inverse exists because of its $|g|$ factor and the positive divisor $\|p\|^2+\|z\|^2$. Fatou makes the expected lower bound lower semicontinuous. Approaching any deterministic energy by energies in the full-measure set proves the inequality there for the continuous left side. These arguments use the smoothing paragraph of `sr-window` step 1.4 and REVIEW28 §2, independently of part (c)'s separate infinite-volume estimates.

**Downstream.** This is used to get everywhere inequalities in `sr-bond` and `sr-resampling`. The finite-graph lemma establishes their present scope and no change is needed.

## B3. The two normalized rates in the abstract example

The example in REPORT28 §5 and REVIEW28 §3 uses $L_n/n=2+\tfrac1{10}\sin(2\pi\log_2 n)$. Let $n_j^\pm$ be nearest integers to $2^{j\pm1/4}$. Then $n_j^\pm/2^{j\pm1/4}\to1$, so $\sin(2\pi\log_2 n_j^\pm)\to\pm1$, and the sine is bounded in absolute value by 1. Thus the limits inferior and superior are exactly $19/10$ and $21/10$. The period gives $L_{2n}=2L_n$. The derivative of the positive-real extension is bounded below by $2-\tfrac1{10}-\tfrac{2\pi}{10\log2}>0$, for example using $\pi<22/7$ and $\log2>2/3$, the latter from the first term of the series for $2\operatorname{arctanh}(1/3)$.

**Downstream.** The values illustrate failure of a doubling-only criterion. The joining implication uses both 2 and 3 and does not use either rate value.

## B4. The reduced disorder thresholds in the energy and strip bounds

**Two cuts and box inputs.** `b-upper` (b) and steps 1.8–1.11 use only consecutive inner and outer square radii $j,j+1$ for the double resolvent identity. The two middle variables are outside the restricted inner and exterior graphs, even after arbitrary deterministic site deletions. The factors living in separate volumes are independent. If the middle sites coincide, condition on all other sites and use the scalar negative moment. If distinct, condition also on their Gaussian difference. Their independent common mean is $N(0,1/2)$ and shifts both eigenvalues of the two-site real symmetric Schur matrix by the same amount. Bounding the matrix entries of the spectral projectors by one and integrating the two poles gives $2(1+2\sqrt2 M\ell^2)\le2C_0$ at $s=1-\ell^{-2},\ C_0=4\ell^2$. These arguments have no lower bound on $\ell$ apart from the one stated for the elementary scalar estimate. The number of oriented crossing edges at either cut is at most $8(j+2)+4$, and the shift of the exterior anchor is at most $j+2$ horizontally. Restricting to an induced graph can only delete cut edges. These are precisely the inputs used by `r-upper` step 1.7.

In `sr-window` step 1, use `r-upper` (a) at $|E|>2$, with $j=\lfloor\ell/(100\varsigma)\rfloor$ and $\ell\ge10^7$. There is no import of the old `b-upper` box estimate at a new radius. Inserting the exterior box moment $\ell^{-25}b_*^j$ and $h^{2s}/b_*^2=e^{2/\ell}/(16M^2\ell^2)\le1$ into the two-cut product gives $1152\ell^{-21}e^{20\varsigma(j+2)/\ell}\le1152e\ell^{-21}<1/2$, since the cut count is $\le12\ell$ and the exponential exponent is $\le 1/5+40\varsigma/\ell<1$. The remaining local mass is bounded by $2C_0(2j+3)^2e^{\vartheta(j+1)}$; induction over the exterior volume gives twice this. The same proof applies with the root removed.

In `sr-strips` step 1.1.1 use `r-upper` (a) at $\ell\ge10^7$ with radius $m$ at central energies and $j\le m$ outside; `r-upper` (b) covers all energies with $m$ for $1024\le\ell<10^7$. Both statements include arbitrary induced intersections and the case where a shortest straight path is missing. In the proof behind these inputs the two-cut identity is separate from the good-box congruence and paired-ratio integral. The latter are rechecked with the bounds of `r-upper` steps 1.3–1.6 and 1.8. In particular at the smaller threshold the log-amplification bound is $\log2+10(m+2)+20m<3\ell/8$, and the exceptional exponent $(.041+.020)\ell$ is below $\ell/16$. The good chain cost plus exceptional terms is bounded by $4+2C_0(1+\ell^2)e^{(5\varsigma+1)/1024}<\ell^6$. At the larger threshold the free-pair density saving and $\lfloor \ell/(100\varsigma)\rfloor\ge350\varsigma$ give the smaller outside coefficient $\ell^{-25}$ (steps 1.5–1.6), used only in its stated range. For the strip susceptibility $(b_*e^\theta)^{m+2}=\ell^{-20}$. With the central prefactor $\ell^6$ the multiplier is at most $1152\ell^{-10}$, and outside at large $\ell$ it is at most $1152\ell^{-21}$. Both are $<1/2$. The local terms have the same bound as with radius $m$ in the full square. Also $\theta\ge\ell-(23/3)\log\ell-\log(4M)>0$ from $1024$ on, by evaluation at the endpoint and a positive derivative.

**Shell deletion and walk estimates.** In `sr-strips` step 1.3, `b-shell` (b) is used via its Schur identity and the Neumann and reconnection estimates, and the even-law comparison is step 1.4 of its proof. The detuned ball about a shell site remains inside the detuning buffer, with distance from a neighbour to the inner boundary at least $R_0-3$ in lattice distance. Missing sites cannot shorten a walk between them. The Dirichlet inverse norm is $\le2/\alpha_0$ because $4h/\alpha_0<1/2$. The neighbour-to-boundary norm is $\le(2/\alpha_0)(4h/\alpha_0)^{R_0-3}$. Reconnection costs a factor $4h/\zeta$. At $\ell\ge1024$ we have $\ell-2\varsigma-\log4\ge .9\ell$, $R_0-3\ge90\sqrt\ell$ and $\log(4h/\zeta)\le10\ell^{3/2}$, so the compression is $\le4/\alpha_0$ with the original factor $16h^2/\alpha_0$ in the port shift. Integrating the odd term to zero against the even conditioned law leaves at least $l_1^2$ per deletion. A clipped shell at radius $k$ has at most $2d+4k$ sites, giving at most $2d+4R_0$ deletions and at most $4R_0d+8R_0^2+4R_0$ independent detunings. The resulting lower factors are exactly those of `r-floor` even though fewer sites may be present.

For the reused steps of `b-walk`, the intact axial segment has all its variables. An excursion into the sea from one segment site to another at distance $k$ needs at least $k+2$ hops. The degree bound gives $\chi_k=(32h^2/\alpha_0)(4h/\alpha_0)^k$. The two sea resolvents and the resolvent identity give the imaginary perturbation at most $(1+64h^2/\alpha_0^2)\zeta\le2\zeta$. Thus the hypotheses for the individual computations are as follows.

| Reused proof | Test at the `r-floor` parameters |
|---|---|
| `b-walk` (b), reconstructed site potentials | $h e^\Delta=\ell^{-8}$, $4h e^\Delta/\alpha_0=4\ell^{-6}$, $96h^2\ell^2\le\ell^{-8}$. These give the density floor $M e^{-5\ell^{-16}}$. |
| (c), shifted cofactor | $q=e^\ell\ell^{-4}$, $hq=\ell^{-4}$, $4hq/\alpha_0=4\ell^{-2}$, $\zeta<h^2$. The normalized row and column error is at most $3\ell^{-4}+98h^2\ell^8\le\ell^{-2}$, so each cofactor is at least $h^d(1-\varphi_\ast)^d$. |
| (d), chart | The zero-energy cofactor gives a unique solution for the interior amplitudes, followed by the terminal free amplitude. Differentiating the segment equations and expanding along the terminal variable gives the logarithmic-coordinate Jacobian $h|u_{d+1}|$ times that same cofactor. This identity has no disorder threshold. |
| (e), increment confinement | $0<\Delta/W_b\le1/\sqrt\ell$. The killed uniform-increment walk admits the cosine subeigenfunction with factor $\operatorname{sinc}(\pi\Delta/(2W_b))\ge1-1/\ell$, from $\sin x/x\ge1-x^2/6$ and $\pi^2/24<1$. Both signs and the increment length give $b_1$ as printed. |
| (f), metric and determinant | The gradient error uses the row-sum identity and $\sum_{k\ge1} k^2\chi_k e^{(k-1)\Delta}/h=128h^2\ell^4(1+4\ell^{-6})/(1-4\ell^{-6})^3\le\ell^{-2}$. The anchored difference inverse gives $2(d+1)e^{2W_b}/(j\sqrt h)$ as the metric bound at index $j$. Using the index $\lceil j/2\rceil$ in the product inequality and perturbation norm $2\zeta$ gives the coefficient $32\zeta e^{4W_b}/h=g_\ast$. The decreasing Riemann sum costs $(d+1)\int_0^\infty\log(1+g_\ast/u^2)\,du=\pi(d+1)\sqrt{g_\ast}$, and the metric determinant telescopes to $h^{d+1}|u_{d+1}|$ in inverse squared modulus. |

All smallness comparisons in this table follow already at the weaker threshold of `r-floor` ($\ell\ge128$), using $(\log\ell)/\ell\le .038$ there, and in particular hold at the strip threshold. For example, $h^2\ell^{10}\le e^{-1.62\ell}$ controls the largest exponential correction in the cofactor test. The gradient ratio has only smaller inverse-power factors. If the strip has width one the Schur corrections from transverse sea walks disappear. The same bounds apply with the segment intact. The proof uses a lower estimate after conditioning and deleting, with no monotonicity of the modulus of a signed Green entry with graph inclusion. The per-step loss in `r-floor` is bounded by $647\ell^{-3/2}+(8.5\varsigma+1.01+1)/\ell\le12\varsigma/\ell$; after multiplying by $\ell$, $647/\sqrt\ell+2.01<3.5\varsigma$ follows at $1024$ and improves. The deterministic checks in REVIEW22 substantiate the endpoint arithmetic and REVIEW28 §5 verifies clipping. The original $\ell\ge e^{10000}$ statement thresholds of `b-upper`, `b-shell` and `b-walk` do not enter these particular steps.

**Downstream.** `sr-window`'s compact mass and matching statements and the uses in `sr-criterion`, `sr-pointwise` and `sr-quarter` have their advertised parameters. The strip endpoint comparison used in `sr-width` retains $C_+,c_-,\mathcal B_-$ and the same range of $\ell$. No statement or constant changes.

## C1. The half-space time prefactor

Use the notation of `cu-rate` (c) and write $x_j=2^j u$. For $u\ge u_0$ the $j$-th summand of $Z(u)$ is at most $A_Z W(x_j)^{8D}x_j^{-2\gamma}$ by REVIEW25 §2 and the proof of (c). Since $W$ is nondecreasing and $N=N(u)\le\mathsf w_\theta W(u)^D$,
$$
 N Z(u)\le\mathsf w_\theta A_Z
      \sum_{j\ge0}W(x_j)^{9D}x_j^{-2\gamma}.
$$
For $x\ge1$ and $p=9D>0$, set $t=\log x$. Then
$$
  W(x)x^{-\gamma/p}
  =(1+\log2+t)e^{-\gamma t/p}
  \le 1+\log2+\frac{p}{e\gamma}\le1+\log2+\frac p\gamma .
$$
Raising to $p$ and summing $x_j^{-\gamma}$ gives the fraction in the printed expression. The two tails are bounded by $2Ue^{-\theta L/2}\le2U(2u)^{-4}\le2Uu^{-\gamma}$, since $0<\gamma<4$. For $1\le u<u_0$ the error is at most $1\le u_0^\gamma u^{-\gamma}$. Hence the maximum in (c), with the sum of the large-time prefactor and $2U$ in its second entry, is valid. There is one extra factor $\mathsf w_\theta$ from $N(u)$ in addition to the factors already in $A_Z$.

**Downstream.** The formula gives the half-space estimate in (c), with the same exponent and onset. The later use of the Duhamel step in `cu-fixed-distance` does not use this prefactor.

## C2. Cubic confinement at and below the closed hopping endpoint

Write $r=h/h_0$ and $p=2(1-s)$. The factor in brackets in the definition of $\alpha$ is $1-(1-\Lambda)r^p$. Hence $\alpha(h_0)=c_s h_0^s\Lambda$, and the endpoint contraction is $\mu c_s h_0^s\Lambda=(X_{\rm row}/26.644219)^{8/9}$ by REPORT25 §9 and REVIEW25 §2. The independent interval enclosure in the earlier referee calculation, reproduced in the scratch output, verifies the strict bound $0.999999978$. Also
$$
 \alpha'(h)=c_s h^{s-1}
       [s-(2-s)(1-\Lambda)r^{2(1-s)}]
 \ \ge\ c_s h^{s-1}\,\frac{19}{50}>0
$$
on $0<h\le h_0$, using $s=8/9,\ 1-\Lambda=229/500$. This verifies, in the variables used in the node, the monotonicity stated in REVIEW25 §2. Consequently $\mu\alpha(h)\le\mu\alpha(h_0)<1$, $\mu z=\sqrt{\mu\alpha(h)}<1$, and $\theta=-\frac12\log(\mu\alpha(h))>0$. Since $z>0$, $S=z^{-1}e^{2\mu z/(1-\mu z)}$ is finite at each such $h$ and $U$ is finite as well. This uses the certificate of step 1.4 and the published connective-constant input recorded in `in-saw3`. The finite walk counts play no role in that bound.

**Downstream.** This is the contraction used in the cubic range of `cu-confinement`, and the confinement hypotheses used by `cu-rate`, `cu-diamond`, `cu-rates` and subsequent cubic comparisons. The endpoint stays closed, with all constants unchanged.

## C3. Pointwise limits and additivity over shortest paths

**`cu-pointwise`.** The input $\psi_{xo}\in L^1$ and identification of the atom are `cu-gap` (c). The equality in (a) is its cosine transform after removing that atom. Translating the integration variable by $\pi/s$ changes the sign, giving the half-$L^1$ translation modulus exactly as in `p-pointwise` steps 2 and 3. Translations are continuous in $L^1$ by approximating the density in $L^1$ by compactly supported continuous functions. The modulus thus tends to zero as $s\to\infty$. For finite $S$, unitarity gives $p_t(V\setminus S)=1-\sum_{x\in S}p_t(x)$, so termwise convergence applies. Finally apply Tonelli to the nonnegative site and eigenvalue weights and use Parseval in the site basis for each spectral projection. The atomic subspaces are orthogonal, so the resulting sample sum is exactly $\|\operatorname{Sp}_{\rm pp}\delta_o\|^2$. These arguments are graph-independent after `cu-gap` (c), and are the ones audited in REVIEW25 §1.

**`cu-fixed-distance`.** The approximation from `cu-diamond` (e), display (4), controls the absolute change for any fixed site, by testing the single-site projection. Choose a fixed cube containing every shortest path to $x$, using $m\ge a=|x|_1$ in step 1.1. The approximation error is $o(\Theta_a)$, because its energy term is $O(h^{m+2})$ and its spatial term is $O_{D,m}(h^{s/2+L/4}(1+\sqrt\ell))$ for $L=8(m+3)$. Thus the finite-cube computation suffices for part (a). Each geodesic uses $|x_i|$ steps in coordinate $i$, with direction prescribed by the sign of $x_i$, and every permutation works. This proves $n_x=a!/\prod_{i=1}^D|x_i|!$.

The additivity argument in REPORT25 §7 steps 2–6, verified in REVIEW25 §4, bounds the full marked measure with its actual effective coupling $g$. It accounts for interference by estimating that coupling and the entire positive mark on each sector.

1. For a finite patch use the two-endpoint formula and its two $r$-integrated caps $\min(M,\pi M^2|g|)$. The cavity entry is the exact signed sum, with each path using the same domain but its own depleted pivots. A length-$j>a$ term has fractional moment at $s'=1-1/\ell$ at most $(eh)^j(1+2M\ell)^{j-1}$ by Schur peeling. Summing finitely many such paths costs $o(h^a\ell^{a-1})$ in the truncated marked integral. This conclusion also holds over all energies by widening the Gaussian on all physical potentials at a reconstructed eigenpair, as in `s-distance` step 3. Its gain is the integrable factor $2^{N_L/2}e^{-(|E|-2Dh)_+^2/4}$ and it preserves the log power. In the region dominated by longer paths, $|g|\le(n_x+1)|g_{\rm long}|$ suffices to discard the whole region. On each remaining sector of maximal shortest term $g_\gamma$ use $|g|\le(n_x+1)|g_\gamma|$. A pivot $|p_i|>1$ removes one factor of order $\ell$ from the conditional fractional moment and costs $o(\Theta_a)$. After the change $p_i=\pm h^{t_i}$, $t_i>0$, $|g_\gamma|$ times the internal Jacobian equals $\Theta_a$. The $r$-integrated cap yields the integrable envelope $\min(1,e^{-\ell(\sum t_i-a)})$. For fixed pivots the pointwise $r$-integrand has a majorant proportional to $(1+r^2)^{-1}$. This is the sector mechanism of `g-additivity` step 1.2 with the new path count.
2. On the chart of one shortest path, keep $E$ and the off-path potentials fixed with nonzero detunings, which is a full-measure choice. Its path indices give exact Manhattan distances. Eliminating the off-path graph by a convergent diagonal Neumann series gives $O(h^{k-i})$ links for $k>i+1$, and $h(1+o(1))$ links to the next site. Eliminating the internal path sites from right to left with the endpoints retained uses exactly the pivots of the depleted expansion: by Schur associativity the sites eliminated before a pivot are the off-path sites and the later path indices, the complement of the retained earlier indices and endpoints. For $i<k<j$ a link correction via $j$ gains $h^{2(j-k)-t_j}$ over its order $h^{k-i}$. For $t_j<2$ it cannot alter the leading nearest link. The analogous diagonal gains are positive powers $2(j-i)-t_j$. As one eliminates, the link from $i$ to $x$ is led by the next-neighbour term, because every jump skipping an internal index loses its factor $1/|p_j|$ with $t_j>0$. This gives $g/g_\gamma\to1$, including its sign, when all these exponents are below 2. This estimates the full coupling even if geometrically shortest paths through the patch are multiple.
3. The cap excludes $\sum t_i>a$ in the limit. In the surviving region the rightmost $t_j>2$, if present, makes the immediately preceding reconstructed diagonal divergent by its nonzero nearest-link correction. If that preceding site is the launch, the additional $gr$ tends to zero at fixed $r$ on its sector. Its Gaussian thus vanishes in the limit. When all $0<t_j<2$, forward reconstruction has the left exponent $S_i$ and right first-injection exponents $B_{ki}$ in step 1.5. Jumps skip positive amplifications, so the displayed leading terms apply. If any exponent is negative, a component diverges away from the affine ties in the pivots and at most a cancelling value of $r$. The reciprocal squared norm suppresses the mark there. The zero and tie hyperplanes have measure zero. On the good open polytope every interior component tends to zero, as does the off-path part by its bounded inverse. The physical internal detunings tend to zero by positive powers, and both endpoint shifts vanish. The density tends to the one-path expression and the $r$-integral is $\pi\rho(E)^{a+1}$ for each pivot sign.
4. The maximal-sector partition gives a limsup at most one copy of this coefficient per shortest path. For a matching liminf, require the internal physical detunings of the chosen path to be $<1/\ell$ and all off-path detunings other than the two endpoints to be $>1/\ell$. Each good generic point in its pivot chart is eventually inside this tube. Two shortest paths have different internal vertex sets, since distance from the launch orders the vertices, so the tubes are disjoint. Fatou on each tube gives one full copy of the same coefficient. The matching bounds on the actual positive marks leave no same-order interference term. There are $2^{a-1}$ pivot signs, the polytope volume is $V_a(\infty)$ by `s-coefficient` steps 4–7, and $\int\rho(E)^{a+1}dE=(2\pi)^{-a/2}/\sqrt{a+1}$. Hence the constant per path is $C_a(\infty)$. For $a=1$ the path is unique and the leading neighbour term is also the one established in `cu-diamond`. The time-dependent companion analysis is unnecessary for this per-site plateau conclusion.

Thus the per-site formula follows in the original order of limits (fixed $D,x$, then $h\downarrow0$). It covers the multiple shortest paths used by `cu-layer` and all other fixed landings. REVIEW25 accepted statement 7 explicitly includes this path coefficient.

**Downstream.** The ordinary-time limit supplies the identification in `cu-confinement` and `cu-rate` and the plateau conventions of `cu-fixed-distance`. The landing law supplies the multiple-path contribution to `cu-layer` and the fixed-distance coefficient used in the later hypercubic window comparisons. No statement, order of limits or constant changes.

## Deterministic checks and disposition

I reran the author identity checks in `scratch27/check.py` and `scratch28/check.py`, the independent rational shell check in `review28_scratch/check_exact.py`, the threshold scripts in `scratch22/check.py` and `review22_scratch/check_exact.py`, and the cubic rectangle certificate in `scratch25/cubic_cert.py 9 26650 5420 6144 54` with its independent interval postprocessing in `review25_scratch/constants.py`. The shell checks use deterministic geometries and are checks of counting and elimination. The cubic rerun verified the 922 rectangles and the required and verified loss bounds $0.458734769$ and $0.458734815$. The interval postprocessing enclosed the closed contraction strictly below $0.999999978$. The recorded commands and additional arithmetic checks are in [scratch checks](review_t3_scratch/README.md). The verdicts use the analytic proofs and certified arithmetic.

The statements requiring edits are `ch-leads` (f) in A1 and `ch-shear` (d) in A8. A4, A5, A7 and B1 also give proof repairs, with A10 relying on A7 and A8. With these replacements the headline profile, sharp plateau and all other reviewed conclusions are eligible to retain their accepted status. In the current wording, the unrestricted range clause and the literal probability estimate have the counterexamples above. The only change in formal proof dependencies proposed here is the addition of `s-remainder` to `sr-quarter`. The other replacements work with the existing accepted inputs and the direct arguments given here.
