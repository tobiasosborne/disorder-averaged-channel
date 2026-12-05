# Third supplemental referee report, part b

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| F1 | `cf-band` | CORRECT | No. The three normalizations agree. |
| F2 | `cf-boundary` | CORRECT | No. The eigenvalue, second moment and finite part are as printed. |
| F3 | `cf-shift` | CORRECT AFTER REPAIR | Yes, correct the description of the suppositions in the statement. The conjectured formula is faithful and remains unproved. |
| F4 | `cf-coefficient` (e) | CORRECT | No. The finite-distance branch uses REPORT27 (10). |
| F5 | `cf-profile` (c) | CORRECT | Clarification only. The two numbers stand, and their difference at the displayed precision can be attributed to energy integration. |

## F1. The bare open integral

**Angular path law.** REPORT32's notation table defines the observable in words. In `v-bridge` (b) the stochastic step on the *labelled* path is
\[
 d\mathcal S_E=\frac{g_E(\theta')}{\mu_E g_E(\theta)}\mathsf L^{-1}\,dP_v .
\]
Here the coefficient has the Gaussian-induced law under the original innovation measure $P_v$. Multiplying along the path and undoing the endpoint tilt gives exactly
\[
 \int d\mathfrak m(\theta_0)\,\mathbb E_{\mathcal S_E,\theta_0}
 \left[\frac{g_E(\theta_0)}{g_E(\theta_m)}W_m1_X\right]
 =\mu_E^{-m}\int \frac{d\theta_0}{\pi}\,
 \mathbb E_{v_1,\ldots,v_m}\left[\prod_{i=1}^m\mathsf L_i^{-1}\,W_m1_X\right].
\]
The right side is the open integral in the statement and Reading (i) of `v-bridge`. The start measure has mass one on angles modulo $\pi$. There is no final angular constraint.

**Cylinder normalization.** Use $g=g_E$, $C=\mathcal C_{\rm s}$, and the definitions of $\Upsilon_E,\varkappa,\mathfrak t,\mathcal Q_E$ in `ch-local` (1). In the bilinear form of `ch-profile` step ⟨1⟩1, ⟨2⟩3, multiplication by $\mathfrak Z_E$ cancels the normalizer of $d\Upsilon_E$. The initial density $g(\theta_0)g(C\theta_0)$ and the two test denominators $g(C\theta_0),g(\theta_m)$ leave exactly $g(\theta_0)/g(\theta_m)$. Write $y_j=y+S_j$, $S_0=0$ and $A=\sum_{j=0}^m e^{2S_j}$. Each endpoint gets one killing factor from its test and one from the adjoining step. Each interior vertex gets two from the steps. Thus the product of height factors integrates to
\[
 \int_{\mathbb R} e^{2y+S_m}\exp(-Ae^{2y})\,dy
 =\frac{e^{S_m}}2\int_0^\infty e^{-Au}\,du=\frac{W_m}{2}.
\]
The same calculation at $m=0$ gives $1/2$. For a general event on the stated heights, insert $1_X$ evaluated on $(y_j-y_0)_{j=0}^m$. For a range band the translation cancels even before subtraction. This proves precisely $\mathcal O_m(X)=2\mathfrak Z_E\langle\mathfrak t/(g\circ C),(\mathcal Q_E^m;X)\mathfrak t/g\rangle_{\Upsilon_E}$, including the factor two in REVIEW_T3 A7 and REVIEW34 §1 step ⟨1⟩2.

**The leads and (2).** In `ch-shear` (a), changing the first potential to the common angle places the lead-dependent Gaussian in the physical multiplier. The product reference law of the uniform angle and interior stochastic transitions is then independent of the exterior leads. The bare integrand involves only this angular path. Averaging it again over the lead pair multiplies by one. Inserting a bad-lead indicator instead multiplies its integral by exactly $p$.

For $h>0$, $|E|\le1\le\mathsf K$, $m=n-1\ge18$ and the ordered thresholds and $\varepsilon$ of `cf-band`, use the static marked density defined in `v-marks` (c), with the all-disorder physical identification of `ch-leads` (f) at these landings. Divide the two densities by $\pi h\mu_E^m$. On the shallow good set $\Delta\le\varepsilon^2$ in `ch-shear` (c), so (5) there costs $200M^2\varepsilon\mathcal O_m(1)$. The bad leads cost at most $4M^2 p\mathcal O_m(1)$ and the bad angles and coefficients cost at most $4M^2\mathfrak G_{\rm r} C_5n^{-11}$. On the deep side the weighted discard and angular exception in `ch-shear` (b),(d) cost $3M^2\mathfrak G_{\rm r}n^{-5}+2M^2\mathfrak G_{\rm r}C_5n^{-11}$. For the retained paths multiply (6) there by $2M^2\mathfrak G_{\rm r}m^{3/2}$. The powers are $45+72+3/2=237/2$, and $\log(2+n^{12})\le13\log n$. The result is at most $A_+n^{237/2}\log n\exp(L_\eta-2\mathcal H_+)=\varepsilon$. The static cutoff is between the thresholds. Indeed $A_->1$ and $2\gamma_\flat\le hM$ gives $A_+\ge39936h\mathfrak G_{\rm r}^2$. By `v-bridge` (1), $\mathfrak G_{\rm r}=\mathsf U/(2a_\ast)\ge 5\cdot10^{19}\min(1,hM)^{-6}$, so $h\mathfrak G_{\rm r}^2>1$ both for $h\ge1$ and for $0<h<1$. The middle cost before scaling is at most $4M^2\mathcal O_m(X)$. Adding and scaling gives the absolute bound (2) with the printed $6$, $3$, and additive $\varepsilon$. Finally `v-bridge` **(f), (5)** bounds precisely this $\mathcal O_m(1)$ by $\mathsf Dm^{-3/2}$ at $m\ge2\mathsf D$. REVIEW32 item 1 refers to (e) in its introduction, which concerns loops. The node cites (f) correctly.

Reading (i) may end with “The bare expectation is over the angular path and its coefficients. Inserting an independent exterior-lead average gives the same value.” No change to either estimate.

## F2. The real eigenfunction, the launch site and the finite part

**Real-line conjugation.** Fix deterministic $E\in\mathbb R$. Apply `v-bridge` (b) on the compact band $\mathsf K=\max(1,|E|)$ to obtain the angular eigenpair and two-sided bounds. This supplies the eigenfunction even for $|E|>1$, beyond the band used in `ch-local`. Put $q(x)=(1+x^2)^{-1/2}$, $t=\alpha-x$, $x'=1/t$. The stretch of the normalized direction $(1,x)$ is $\mathsf L=|t|q(x)/q(x')$. Thus $|t|^{-1}q(x')=q(x)\mathsf L^{-1}$ and
\[
 K_{\mathbb R}g_{\mathbb R}(x)
 = q(x)(K_Eg_E)(\theta(x))=\mu_Eg_{\mathbb R}(x).
\]
The pole has zero innovation probability. One may use the continuous representative on the real chart, since in (3) the substitution $\alpha=x+t$ leaves a translated Gaussian against $g_{\mathbb R}(1/t)/|t|$, bounded at zero and $O(1/|t|)$ at infinity. This also justifies local differentiation. Under $T_\alpha z=(\alpha-z)^{-1}$ the real Jacobian is $|\alpha-t|^{-2}$ and $|T_\alpha z-T_\alpha t|=|z-t|/(|\alpha-z||\alpha-t|)$. Changing variables on the two intervals at the pole gives the pointwise intertwiner in the node. Positivity permits Tonelli, hence $K_+\mathcal P g_{\mathbb R}=\mathcal P K_{\mathbb R}g_{\mathbb R}=\mu_E\mathcal P g_{\mathbb R}$. For $\Im z>0$, the integral is finite by $g_{\mathbb R}(t)=O((1+|t|)^{-1})$. This verifies the equation implicit in REPORT32 (7)–(9) and REVIEW32 item 3.

**Spectral measure.** The Green function in `v-riccati` (a) is applied to $\delta_0$. The full Ward sum at this vector is $\Im G_{00}/\eta$. Thus the dominating Poisson-smoothed spectral measure is that of $\delta_0$. In the chain's $\sigma$-units, $\widetilde H\delta_0=v_0\delta_0-h\delta_{-1}-h\delta_1$. Its squared norm averages to $1+2h^2$. The expected spectral mass outside $|\lambda|\le E_{\rm c}/2$ is at most $4(1+2h^2)/E_{\rm c}^2$. On the inner part, $|E|>E_{\rm c}$ implies $|E-\lambda|>E_{\rm c}/2$, with Cauchy tail bounded by $2\int_{E_{\rm c}/2}^\infty\eta/(\pi t^2)\,dt=4\eta/(\pi E_{\rm c})$. Together with compact domination by $M$, this is the tightness needed at fixed $d$ for the coupled zero-width limit from `ch-leads` (e) and `v-riccati` (b).

**Subtraction at fixed $x$.** Write $b=e^{2c_0}$. On $[-1,1]$ the subtracted constant integrates to $2g_{\mathbb R}(x)\operatorname{arsinh}(1/b)$. Since $\operatorname{arsinh}(1/b)=\log(1+\sqrt{1+b^2})-\log b$, division by $4g_{\mathbb R}(x)$ gives $-c_0+(\log2)/2+O(e^{4c_0})$ as $c_0\to-\infty$. Local Lipschitz continuity bounds the remaining subtracted integrand near zero, and its tail is $O_x(|t|^{-2})$. Dominated convergence gives the integral in `cf-boundary` (6), exactly REPORT32 (10). All three passages stand.

## F3. What is conjectured in (11)

The model formula and its status are faithful. At the $u=1$ width of `ch-profile` (b), $L=\xi s_h\sqrt d+\log2$ with $s_h=2\sqrt{v_h}$ as in `v-curvature`. Doubling the supposed effective length $L/2+\delta_h$ and dividing by $s_h\sqrt d$ gives exactly $\xi+(\log2+2\delta_h)/(s_h\sqrt d)$. Using $d-1$ in the denominator multiplies the argument by $(1-1/d)^{-1/2}=1+1/(2d)+O(d^{-2})$, giving only an $O(d^{-1})$ change at fixed $\xi$. REPORT32 summary item 3 conjectures an $O(d^{-1/2})$ first correction, and its (11) gives the model. It specifies neither a nonzero value of $b_h$ nor a remainder for the difference between the physical Abel fraction and the model. The qualitative limit in `ch-profile` (b) and the one-boundary finite part in `cf-boundary` (6) are proved. The matching, the endpoint approximation and the uniform control needed for the physical coefficient are suppositions. REVIEW32 item 3 step ⟨1⟩5 gives no proof or probability for (11). The two percentages are attributed correctly to the author.

There is a literal error in the **statement**, after (1). Its word “only” assigns $o(d^{-1/2})$ solely to (iii). REPORT32 §3.3 step ⟨1⟩5 uses this order twice, once also for the endpoint-factor ratio in (ii). The node's own Heuristic remark transcribes both. The Scope remark's “no rate beyond $o(d^{-1/2})$” can also be read as granting that physical remainder. Replace the sentence after the effective-length supposition by the following.

> REPORT32 states no remainder estimate for $A_d(\xi)-\mathcal A_d^{\rm model}(\xi)$. In the heuristic it supposes that the ratio of the leading endpoint factors to their static counterparts is $1+o(d^{-1/2})$ and that the remaining relative transfer error on compact positive $\xi$-bands is $o(d^{-1/2})$.

For the order in REPORT32's summary, the precise wording is “an $O(d^{-1/2})$ first correction in the form of the model (1).” Replace the first sentence of Scope by the following.

> The conjecture is for $d\to\infty$ at fixed $h>0$. It leaves $\delta_h$ undetermined, gives $b_h=\log 2+2\delta_h$, and specifies neither a remainder for the physical profile against (1) nor uniformity in $h$.

In the first remark replace “nothing else in the record depends on it” by “The numerical comparison in `cf-profile` (e),(g) uses (1) to define the fitted model.” That dependency is recorded in `dag.md`. These wording repairs leave the conjecture and its status intact.

## F4. The finite-distance propagation in the coefficient check

REPORT27 §5 (10) is exactly `ch-plateau` (b), (4),
\[
 p_n^*(E)=4\pi h\mathfrak Z_E\mu_E^{n-1}
  \langle\mathcal C_{\rm s}\mathfrak a_E,\mathcal Q_E^{n-1}\mathfrak a_E\rangle_{\Upsilon_E}.
\]
The finite-$d$ branch in `scratch32/boundary.py` discretizes this physical two-test coefficient. In slope $x=\tan\theta=\pm e^r$ the new slope is $\alpha-1/x$ and the logarithm of the absolute second coordinate increases by $r$. Adding $\tfrac12\log(1+x^2)$ to that height gives the log radius called `radial` in the script. Thus `k` kills at radial height and `advance` places one killing factor on each side of the transferred function. In the flat $dr\,dy$ coordinates the square root of the angular density is $e^{r/2}/\sqrt{\pi(1+x^2)}$. With this conjugation the inverse-stretch factor in the transition becomes $e^{-(r+r')/2}$ multiplying the conditional Gaussian bin mass, exactly the two `row_exp` factors before the reflection–transpose symmetrization. The physical left test has prefactor $e^{r/2+y}k/\sqrt\pi$, a Gaussian density and a Laplace transform in the exterior column norm. The right test is its swapped version, obtained by reciprocal slope and the height shift. These are the endpoint factors of `ch-plateau` (2),(4) after undoing the stochastic transform in (4).

More explicitly, let $D_E$ denote one unnormalized discretized killed step, $L_E,R_E$ the two arrays and $\beta$ the zero-energy mesh root. For $m=d-1$, `Q=advance(K/beta,R,m)` starts at $(D_E/\beta)^mR_E$. At iteration $j$ the term `beta**j * sum(L*Q)*step**2` is $\beta^{-m}\langle L_E,D_E^{m+j}R_E\rangle_{\rm grid}$, including the cell area. Hence $j=0,\ldots,47$ selects $n=d,\ldots,d+47$. The final multiplier is $4\pi h d^2/\sqrt m$ with reflection already in the energy weights for $E\sqrt m$. At $d=1000$ the energy window $|E|\le13/\sqrt{999}$ is inside the band of (4). The other branch, iterating the corrected positive part and squaring its boundary pairing, estimates the asymptotic coefficient in REPORT27 (13). REPORT32 (10) is a pointwise upper-boundary asymptote and supplies no input to the finite-distance loop.

This settles the citation in `cf-coefficient` (e) and Reading (iv). The corresponding sentence may say “A separate propagation of the right endpoint test evaluates the finite-distance static density by REPORT27 (10), that is, `ch-plateau` (4).” The discretization, finite energy window and truncated landing sum give **deterministic floating point without certificate**. I reran the finite-distance branch on both benchmark grids and reproduced the archived normalized amplitudes of $11.6124248$ and $11.5957776$ at $d=1000$.

## F5. The cutoff baseline and the table entry

All numbers in this section are **deterministic floating point without certificate**. REPORT32 §4 gives the diagnostic at $E=0$. REVIEW32 item 4 gives the two integrated coarse logarithms. The scripts determine how much of the displayed difference comes from the observable, even though the two solver configurations also differ.

* `scratch32/cutoff32.py` evaluates both widths at the same single $E$ and exponentiates the difference of the two log densities. At $E=0$ the baseline has spacing $.25$, radius $10$, $64$ lead steps, depth multiplier $3.8$, and per-atom threshold $10^{-10}$. It calls `density(...,True,True,True)` for the fast kernel, SVD compression, and grouped terminal. Its second run changes the last four cutoff parameters to $12,128,4.4,10^{-12}$. The log plateau density increases by $.0162068493$ and the fractions are $.0693295143$ and $.069338980$. Both archived cutoff logs and my rerun agree at that precision.
* `scratch32/riccati32.py` and `analyze.py` compute the coarse table entry by summing each density before taking the ratio. The production rerun uses the fast Gaussian factorization, with compression and terminal interpolation both off, as confirmed by `review32_scratch/rerun1000.txt`. For the same $E=0$ cutoff parameters I retained the production per-energy logs. The production single-energy ratio is **$.0693295143$** too. At the eight strictly positive quadrature nodes every ratio is smaller, down to $.0409576246$ at $E=.465752732$.
* For plateau and positive-width log densities $P_i,N_i$ and reflected trapezoid weights $w_i$, the table fraction is $\sum_iw_ie^{N_i}/\sum_iw_ie^{P_i}$. It averages the single-energy fractions with weights proportional to $w_ie^{P_i}$. The log sums over nine nodes are $-227.545488106874$ and $-230.224640089372$ in plateau, positive-width order, reproducing the archive. The fraction is **$.068621321569$**. With the production switches held fixed, integration changes the fraction by $-.000708192729$. The switch change at $E=0$ is invisible at the quoted precision.

Replace the two sentences beginning “The baseline” and “Neither source” in (c) with the following clarification.

> At $d=1000$ and $\xi=.8$ the production coarse transfer also gives $.0693295143$ when evaluated at $E=0$. Table 1 instead divides the positive-width energy sum by the plateau energy sum on the reflected eight-panel rule, giving $.06862132$. Energy integration accounts for the difference at the precision shown. The cutoff diagnostic uses SVD compression and the grouped terminal on the coarse spacing, while the production coarse run uses the Gaussian factorization and the ungrouped terminal. The enlarged cutoff run also tightens the per-lead-atom threshold from $10^{-10}$ to $10^{-12}$. These are deterministic floating-point diagnostics without certificate.

The published values and the cutoff check's status as a pointwise diagnostic stand.

**Reproduction.** From the repository root, run `bash theory/large_t/reviewT5b_scratch/reproduce.sh`. The scratch directory contains the symbolic checks, the per-energy production trace, and the cutoff and static-cylinder reruns. The boundary command selects the finite-distance branch with the report's physical parameters, skipping the unrelated boundary-iterate fits. The analytic rulings in F1 and F2 follow from the identities above.
