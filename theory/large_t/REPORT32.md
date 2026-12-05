# Finite-distance Abel profiles on the Gaussian chain

## 1. Summary

1. **PROVED.** At each fixed \(h>0\), the width comparisons of ch-shear locate a transition band in the real radial range. In units of twice the range the lower edge is \(\log(1/\eta)-200\log(n+2)-O_{h,K,\varepsilon}(1)\) and the upper edge is \(\log(1/\eta)+(237/2)\log n+\log\log n+O_{h,K,\varepsilon}(1)\) after scaling the site density by \((n-1)^{3/2}/\lambda_E^{n-1}\). The explicit constants and errors are below. The edges yield neither a leading correction nor a distance for an error of \(0.05\).
2. **PROVED.** The coupled lead error needed in the shallow comparison can be priced at every deterministic \(|E|\le1\). A lead of length \(N=1+\lceil 2\log(1/\eta)/|\log q|\rceil\), using \(q\) from ch-leads, gives (4). At the test widths this error decays exponentially in \(\sqrt d\), up to a polynomial.
3. **PROVED.** In logarithmic Riccati coordinates the upper boundary limit is a weighted real Möbius action on the upper half-plane. The positive harmonic function (9) has a linear asymptote with explicit angular finite part. **CONJECTURE** (subjective odds \(70\%\)). Matching the upper and lower boundary functions gives an \(O(d^{-1/2})\) first profile correction by a constant shift in \(\log(JT)\). This requires a quantitative local limit for the boundary-weighted transfer.
4. **NUMERICS (deterministic floating point without certificate).** At \(d=1000\), the refined grid gives \((.06550,.61528)\) at \(\xi=.8\) and the bridge median for \(h=1000/2309\), and \((.05294,.59346)\) for \(h=1/16\). The respective limits are .02165 and .5. Central ordinates are consistent with a positive log-time shift of about 3.40 and 7.04, respectively.
5. **NUMERICS (deterministic floating point without certificate).** The benchmark plateau constant is \(\mathfrak c_{1000/2309}=11.81\pm0.10\), estimated from two independent meshes and fit-window changes in the boundary pairings. At strong disorder the corresponding estimate is \(\mathfrak c_{1/16}=.323\pm.003\).

## 2. Notation

The graph is the Gaussian nearest-neighbor chain on the integer line. The proof labels describe this report's arguments pending independent review. The launch site is zero and \(Q_d\) counts sites \(n\ge d\). All energies and widths are in \(\sigma\)-units. The plateau and the mean Abel time \(1/(2\sigma\eta)\) have the dictionary conventions.

| Symbol | Use here |
|---|---|
| \(\xi\) | Fixed-disorder argument \(\log(JT)/(s_h\sqrt d)\), as in REPORT27. The dictionary uses \(\ell\) in place of \(s_h\) in the strong-disorder window. |
| \(s_h,v_h,\kappa_h,\beta\) | \(s_h=2\sqrt{v_h}\). Radial variance \(v_h\), energy curvature \(\kappa_h=-(\log\lambda_E)''_{E=0}\), and \(\beta=\lambda_0\) are the quantities in ch-plateau and ch-local. I use REPORT27’s \(\lambda_E,\beta\) for the dictionary’s \(\mu_E,\mathsf b\). |
| \(D_m,p_n^*,p_n^{\rm A}\) | The angular log-stretch range, dictionary \(\operatorname{rg}_m\), over \(m=n-1\) steps, the site plateau density, and the Abel site density of ch-shear. |
| \(x,y\) | Riccati coordinates \(x=a/h\), \(y=\tfrac12\log(1+w)\), where \(a=h^2\Re m_z\) and \(w=h^2\Im m_z/\eta\) for the diagonal half-line resolvent \(m_z\). These differ from the translated log radius in REPORT27 §5. |
| \(L_\eta,L\) | \(L_\eta=\log(1/\eta)\), \(L=\log(h/\eta)\). |
| \(r\) | Log absolute slope. The signed integration variable in the numerical transfer is \(v-E-a=\pm h e^{-r}\). |
| \(I_m(X)\) | The open angular integral with \(W_m1_X\) after taking out \(\lambda_E^m\) and retaining the undoing factor \(g_E(\theta_0)/g_E(\theta_m)\) against \(\mu(d\theta_0)P_E^m\). |
| \(g_{\mathbb R},\omega\) | The slope-space critical right eigenfunction and the numerical weighting \(\omega(x,y)=e^y/\sqrt{1+x^2}\). |

Below the width multiplier is \(u=1\) for all numerics and \(M=(2\pi)^{-1/2}\).

## 3. Proofs

### 3.1. What the shallow and deep comparisons imply

**Statement.** Fix \(h>0\), \(|E|\le1\), \(n\ge19\) and \(0<\varepsilon<1/10\). Use \(K,\gamma,G_r,C_5,u_h\) from REPORT27 §§3, 4 and 7. Let
\[
 A_-=1000(2+h+1/h+K)^{10},\qquad
 A_+=2M^2G_r\,48\pi hG_r(hM)^3(2\gamma)^{-3}\,2^6\,13 .
\]
Sufficient thresholds for the comparison are
\[
\begin{split}
 2H_-&=L_\eta-200\log(n+2)-\log(A_-/\varepsilon^2),\\
 2H_+&=L_\eta+(237/2)\log n+\log\log n+\log(A_+/\varepsilon).
\end{split}                                                    \tag{1}
\]
Assume the thresholds are ordered and \(H_+>0\) when using both. The shallow set is empty if \(H_-<0\).

⟨1⟩1. **Shallow region.** REPORT27 (15), or ch-shear (c), has \(\Delta=A_-\eta(n+2)^{200}e^{2D_m}\). On \(D_m\le H_-\), \(\sqrt\Delta\le\varepsilon\) so (15) applies with \(\epsilon'=\varepsilon\) when the lead restrictions also hold. Divide the site densities by \(\pi h\lambda_E^m\). The absolute difference on the good set is at most \(200M^2\varepsilon I_m(1)\). Conditional on the leads, \(|B_z-B_0|\le4M^2W_m\) costs at most \(4M^2I_m(1)\) times the probability of a bad lead pair. The angles and coefficients discarded by ch-shear (b) cost at most \(4M^2G_r C_5n^{-11}\) using \(W_m\le1\).

⟨1⟩2. **Deep region.** With the same division by \(\pi h\lambda_E^m\), discard \(3M^2G_rn^{-5}+2M^2G_r C_5n^{-11}\) by ch-shear (b), (d). For \(n\ge2\), \((2+n^{12})^6\le 2^6 n^{72}\) and \(\log(2+n^{12})\le13\log n\). Multiply the remaining bound by \(m^{3/2}\le n^{3/2}\). This leaves \(A_+n^{237/2}\log n\, e^{L_\eta-2H_+}\), which is at most \(\varepsilon\).

⟨1⟩3. **Intervening mass.** Let \(p_n^*(E;X)\) denote the static density restricted to \(X\). Then \(m^{3/2}(p_n^{\rm A}(E,\eta)-p_n^*(E;D_m\le L_\eta/2))/(\pi h\lambda_E^m)\) is bounded in absolute value by the sum of the shallow and deep errors above in the same units, together with
\[
                 4M^2m^{3/2} I_m(H_-<D_m\le H_+).               \tag{2}
\]
For \(m\ge2D\), REPORT20 (5) in v-bridge gives \(I_m(1)\le Dm^{-3/2}\). Both multipliers are bounded by \(2M^2W_m\) on the intervening band, and the reference static indicator vanishes above \(H_+\).

⟨1⟩4. **Consequence for rates.** At fixed \(E\sqrt m\), ch-local gives the limiting CDF for the normalized measure in (2), and ch-marks gives the limiting static range CDF. They give convergence at each fixed barrier and hence \(o(1)\) mass of any shrinking band about a strictly positive scaled range. Trap the band in a fixed \([a-\delta,a+\delta]\), take the limit superior, and send \(\delta\downarrow0\) using continuity of \(F\). A bound at the actual band width would require control on the error between the finite-distance and limiting CDFs at its moving edges. A qualitative CDF convergence gives no \(O(\log n/\sqrt n)\) bound. REPORT27 §6 also removes boundary arcs in an iterated limit in their relative length and gives no quantitative error for the corner expansion. Integration in energy and summation in the landing index in §7 step ⟨1⟩4 use dominated convergence. The analytic, even \(\lambda_E\) in REPORT27 (7) would give a relative \(O(m^{-1})\) error in its own Gaussian approximation on fixed compact sets of \(E\sqrt m\), by the fourth-order Taylor remainder. It supplies no such rate for the boundary-weighted transfer. Thus neither the coefficient of \(\log d\) nor the coefficient of a constant shift is selected by (1). Even replacing each exact range CDF by \(F\) without error would leave opposite signed shifts of order \(\log d/\sqrt d\). The proof gives no onset for an error of \(0.05\) at either \(\xi=.8\) or the median.

### 3.2. Quantitative lead comparison for this use

**Statement.** Use \(q,L_c,u_h\) of REPORT27 (1)–(3) and \(\mathcal C_{\rm col}=h^{1/2}\sqrt{L_{\rm fm} L_c}\), with \(L_{\rm fm}\) the \(L\) of REPORT27 (3). For \(0<\eta<1\), \(|E|\le1\), set \(N=1+\lceil 2L_\eta/|\log q|\rceil\). For one lead, \(w=h^2\|G\delta\|^2\) obeys
\[
 \Pr\bigl(|w(E+i\eta)-w(E)|>(4+2h^2)\eta^{1/8}\bigr)
 \le 4u_h\eta^{1/16}
     +2\mathcal C_{\rm col}\eta^{15/16}
     +2MN\eta^{1/4}.                                          \tag{4}
\]

⟨1⟩1. Apply ch-leads (e) to each width to bound the \(1/4\)-moment of the norm difference of the length-\(N\) and infinite columns \(hG\delta\) by \(\mathcal C_{\rm col}q^{(N-1)/2}\le\mathcal C_{\rm col}\eta\). With probability loss at most \(2\mathcal C_{\rm col}\eta^{15/16}\), the two differences are each at most \(\eta^{1/4}\). Discard the event that any of the four column norms exceed \(\eta^{-1/8}\). The \(1/2\)-moment is at most \(u_h\) per column by ch-leads, so this costs \(4u_h\eta^{1/16}\). The squared norms at each width then differ between the finite and infinite columns by at most \(2\eta^{1/8}\).

⟨1⟩2. The finite lead has \(\Pr(\operatorname{dist}(E,\operatorname{spec}H_N)<a)\le2MNa\). For each \(j\), condition on all potentials except \(v_j\) in \(\Im G_{jj}\). Its conditional expectation is the integral of a Poisson kernel of total mass \(\pi\) against a density bounded by \(M\), by the Schur formula. Integrate in energy over the interval, divide by \(\pi\), and take the nonnegative limit inferior as the Poisson width tends to zero to bound the expected open-interval spectral measure. Summing over \(j\) bounds the probability. Off the event with \(a=\eta^{1/4}\), the spectral theorem gives finite column difference at most \(h\eta/a^2\) and each column norm at most \(h/a\). Their squared norms differ by at most \(2h^2\eta/a^3\le 2h^2\eta^{1/8}\). Adding the costs proves (4). For the polynomial cutoff of ch-shear, also charge \(u_hn^{-4}\) per lead by its \(w^{1/4}\)-moment.

### 3.3. Exact Riccati transfer and its upper boundary

**Statement.** The continuum computation uses the half-line formula of v-riccati (a), (b), with the zero-width substitution justified by ch-leads (e). In the \(x,y\) coordinates define \(z_v=(v-E)/h-x\), \(c=e^{2y-L}\). The state update and survival factor are
\[
 x'=\frac{z_v}{z_v^2+c^2},\qquad
 y'=\frac12\log\!\left(1+\frac{e^{2y}}{z_v^2+c^2}\right),
 \qquad S(y)=1-e^{-2y}.                                       \tag{5}
\]
At \(\eta=0\) take \(c=0\). The critical angular variance in the interior is \(v_h\). The upper boundary problem is obtained by translating \(y\) by \(L/2\).

⟨1⟩1. The Schur recursion in v-riccati gives \(w'=h^2(1+w)/[(v-E-a)^2+\eta^2(1+w)^2]\), which yields (5). The transfer starts with the right lead distribution \(\nu\), takes \(d-1\) steps with source survival \(S\), and contracts with the terminal
\[
 T_\eta(x,y)=
 \mathbb E_{\nu}\left[\frac{e^{2y}-1}{e^{2y}+w_l}
  \operatorname{Voigt}\!\left(E+h x+a_l,\eta(e^{2y}+w_l)\right)\right].       \tag{6}
\]
The Voigt density here has unit Gaussian standard deviation and the given Cauchy half-width. It is bounded by \(M\), including width zero. At fixed energy the joint lead convergence of ch-leads and the fresh continuous Gaussian at each step justify applying (5) at zero width by bounded convergence at any fixed distance. To pass to the energy-integrated zero-width formula, use \(\eta\sum_{n\ge d}|G_{n0}|^2/\pi\le\Im G_{00}/\pi\). For \(0<\eta\le1\), the expected root Poisson spectral density outside \([-K,K]\) integrates to at most \(4(1+2h^2)/K^2+4/(\pi K)\). Split true spectral energy at \(K/2\), use the root second moment \(1+2h^2\), and use the Cauchy tail on the inner spectral part. Compact energy integrands are bounded by \(M\) after root averaging. This proves equality of the zero-width integral to \(Q_d(\infty)\) by v-riccati (b).

⟨1⟩2. In the interior, \(y' \simeq y+\log|x'|\) for \(y\) large and \(2y-L\) far negative. The reweighting by \(e^y\) leaves the slope kernel
\[
 K_{\mathbb R} f(x)=\int_{\mathbb R} h\rho(E+h\alpha)
             |\alpha-x|^{-1}f\bigl((\alpha-x)^{-1}\bigr)\,d\alpha .              \tag{7}
\]
The real matrix \(A(\alpha)\) of REPORT27 sends \((1,x)^t\) to \((\alpha-x,1)^t\). Its log unit-vector stretch is \(-\log|x'|+\tfrac12\log(1+x'^2)-\tfrac12\log(1+x^2)\). The last two terms telescope, so the two twisted angular kernels describe opposite increments up to an endpoint term. The pressure convention and invariance under this tilt conjugation are used in v-curvature and REVIEW27 §3. In particular the bulk variance is \(v_h\) at zero energy. The right eigenfunction \(g_{\mathbb R}(x)=g_E(\theta(x))/\sqrt{1+x^2}\) in (7) is positive and of order \((1+|x|)^{-1}\), by the two-sided bounds of v-bridge.

⟨1⟩3. Put \(c_0=y-L/2\) and \(z_*=x+i e^{2c_0}\). Let \(L\to\infty\) with \(x,c_0\) fixed. For fixed fresh \(v\), (5) gives \(x'+i e^{2(y'-L/2)}\to(\alpha-z_*)^{-1}\), while \(S(y)\to1\) and \(e^{y'-y}\to |\alpha-z_*|^{-1}\), where \(\alpha=(v-E)/h\). This proves the limiting step, and convergence on bounded continuous tests of \(z_*\) after weighting follows from \(e^{y'-y}\le e^{-y}+e^{-2c_0}\). The limit operator is
\[
 K_+f(z)=\int_{\mathbb R} h\rho(E+h\alpha)|\alpha-z|^{-1}f\bigl((\alpha-z)^{-1}\bigr)\,d\alpha .
                                                                    \tag{8}
\]
The lower boundary limit of (5) for fixed \(x,y\) is the same update at \(c=0\) with its \(S(y)\) retained.

⟨1⟩4. A positive eigenfunction of (8) at eigenvalue \(\lambda_E\) is
\[
                (\mathcal P g_{\mathbb R})(z)
                   = \int_{\mathbb R}\frac{g_{\mathbb R}(t)}{|z-t|}\,dt .
                                                                    \tag{9}
\]
For \(T_{\alpha}z=(\alpha-z)^{-1}\), the modulus of \(T_{\alpha}z-T_{\alpha}t\) is \(|z-t|/(|\alpha-z||\alpha-t|)\) and the real substitution has Jacobian \(|\alpha-t|^{-2}\) on both sides of the pole. Thus \(|\alpha-z|^{-1}\mathcal P f(T_{\alpha}z)=\mathcal P(|\alpha-\cdot|^{-1}f\circ T_\alpha)(z)\). Integrate by positivity. The decay of \(g_{\mathbb R}\) makes (9) finite, so this gives the eigenpair. For fixed \(x\) split at \(|t-x|=1\) and subtract \(g_{\mathbb R}(x)\) inside. Then
\[
 \frac{\mathcal P g_{\mathbb R}(x+i e^{2 c_0})}{4g_{\mathbb R}(x)}
   =-c_0+\frac{\log 2}{2}
    +\frac{1}{4g_{\mathbb R}(x)}
       \int_{\mathbb R}
        \frac{g_{\mathbb R}(x+t)-1_{|t|\le1}g_{\mathbb R}(x)}{|t|}\,dt
    +o(1),\qquad c_0\to-\infty.                                  \tag{10}
\]
The subtracted constant integrates to \(2g_{\mathbb R}(x)\operatorname{arsinh}(e^{-2c_0})\). Local differentiability follows by writing (7) at the eigenfunction with \(\alpha=x+s\) and differentiating the Gaussian under the integral. The factor \(g_{\mathbb R}(1/s)/|s|\) is bounded near zero and decays at infinity, so this differentiation and domination in the subtracted integral both hold.

⟨1⟩5. **Heuristic matching.** The lower boundary at \(y=O_h(1)\) and the upper boundary at \(y=L/2+O_h(1)\) delimit the additive walk. Suppose the matched killed kernel has effective interval length \(L/2+\delta_h\), the leading endpoint factors are identical to the static case up to \(o(d^{-1/2})\) in their ratio, and the remaining relative transfer error on compact positive \(\xi\)-bands is \(o(d^{-1/2})\). The heat-kernel coefficients of ch-local then give the model
\[
 {\cal A}_d^{\rm model}(\xi)
   =F\left(\xi+\frac{b_h}{s_h\sqrt d}\right),\qquad b_h=\log 2+2\delta_h .  \tag{11}
\]
Here \(L=\xi s_h\sqrt d+\log 2\) and using \(d\) in place of \(d-1\) changes the CDF argument by order \(d^{-1}\). The missing estimates are an affine far-field asymptote for the lower killed boundary function, an upper matching estimate using (10), and a uniform first-order approximation for the matrix coefficient with both boundaries and both physical endpoint tests. Formula (10) supplies the angular finite part of one boundary. First-order boundary corrections for other walks motivate this calculation. I read the abstracts only and used no result from them. [Siegmund, 1979](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/corrected-diffusion-approximations-in-certain-random-walk-problems/E63DE4ADA48882DC5A16123BC178DDC4), [Corrected Diffusion Approximations for Ruin Probabilities in a Markov Random Walk](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/abs/corrected-diffusion-approximations-for-ruin-probabilities-in-a-markov-random-walk/6F34573FCAB5E73976D0193D96DACE6B)

## 4. Checks and deterministic numerics

All values, extrapolations and numerical diagnostics in this section are **deterministic floating point without certificate**. The continuum identities used by the calculation are in §3.3.

**Propagation.** I integrate the fresh variable \(v-E-a\) on two signed logarithmic sheets, with cell centers \(\pm h e^{-r}\), \(r\in[-R,R]\) and spacing \(\Delta r\). Each cell has edges at the center modulus times \(e^{\pm\Delta r/2}\). Its conditional mass is the difference of two Gaussian CDFs, evaluated in the right tail by reflection. The omitted central gap has no mass in the discrete kernel. Keeping its positive bin mass at a central representative would put probability on a pole at zero width. The omitted tails and central gap are truncation errors. The slope grid is \(\pm e^r\); the height grid has spacing \(\Delta y=\Delta r\). I use (5) at each cell representative and deposit by linear interpolation of the ordinary probability. After deposition the mass stored in a bin is multiplied by \(\omega(x,y)\) at that bin's coordinates. The reconstructed probability is exactly the ordinary deposition in real arithmetic. Interpolating a mass already multiplied by \(\omega\) creates cumulative mass error even in the lead iteration.

In the far interior the logarithmic height update adds \(r\) on the grid, with exponentially small corrections. When \((e^{2y-L+r})^2\le10^{-10}\) uniformly over retained cells, I use the real-width update. The positive-width height cap follows from
\[
 e^{2y'}-1=\frac{e^{2(y+r)}}{1+e^{4y-2L+2r}}\le \frac{e^{L+r}}{2}.
\]
Thus the discrete positive-width cap can be rounded up from \(\tfrac12\log(1+e^{L+R}/2)\). The additional depth cap, also used at zero width, is \(3.8\sqrt{v_h d}+R\). On a width change the angular bin integration stays identical. This matters because a bulk Perron-root error grows exponentially in \(d\) at each width. After each sixteen survival steps the largest mass is divided out and its logarithm is accumulated. I start both leads from the Dirichlet state and take 64 or 96 ordinary steps. Evaluating (6) omits lead atoms of ordinary mass at most \(10^{-10}\) or \(10^{-12}\), respectively, and uses terminal height \(y\le25\). At Cauchy half-width \(\gamma\le .02\) the code uses the fourth-order Taylor series of the Voigt density when the widths in a row require it. Its uniform absolute remainder is at most \(8\gamma^5/(120\pi)\), by integrating \(k^5e^{-k^2/2}\) in the cosine transform. The all-Gaussian branch uses \(\gamma<10^{-10}\) throughout. The code evaluates the other widths with the Voigt function.

**Grouped terminal evaluation on the fine mesh.** I group the lead weights by lead height before applying the angular terminal matrix. This leaves the finite sum unchanged in the small-width Taylor terms. For \(\gamma>.02\) I use cubic Lagrange interpolation in \(\log\gamma\) on a mesh of width \(1/8\) so each Voigt angular matrix is evaluated once per interpolation node. The extra analytic relative error for an individual broad-width Voigt factor is at most \(3.7\cdot10^{-5}\) in exact arithmetic.

⟨1⟩1. Write \(s=\log\gamma\), \(P_\gamma(t)=\gamma/(\pi(t^2+\gamma^2))\), \(u=(t^2-\gamma^2)/(t^2+\gamma^2)\). Then \(\partial_s P_\gamma=uP_\gamma\) and \(\partial_s u=u^2-1\). Iteration gives \(\partial_s^4P_\gamma=(24u^4-28u^2+5)P_\gamma\). The polynomial has modulus at most 5 on \([-1,1]\), by checking its quadratic in \(u^2\) at \(0,1,7/12\). Convolving with the positive Gaussian gives \(|\partial_s V|\le V\) and \(|\partial_s^4 V|\le 5V\) for the Voigt factor \(V\). The differentiations under the convolution are justified on any bounded \(s\)-interval by the displayed derivative formulas and bounded \(P_\gamma\).

⟨1⟩2. On the middle cell of four equally spaced nodes at step \(\delta\), the absolute product in the Lagrange remainder is at most \(9\delta^4/16\). The function at any point in the four-node interval is at most \(e^{2\delta}\) times its value at the target, by integrating the bound on \(\partial_s\log V\). The relative error is at most \(5e^{2\delta}(9/16)\delta^4/24<3.7\cdot10^{-5}\) at \(\delta=1/8\). The exact and grouped terminal implementations agree in the explicit checks in the scratch log. This analytic estimate prices interpolation of the terminal factor only. The numerical results remain without certificate.

The coarse run accelerates the central matrix block \(|a|,|v-E-a|\le5\) by the convolution of two variance-\(1/2\) Gaussians, integrated in the intermediate variable on a mesh of width \(0.4\), with range at least \(12+|E|\) on each side. The product at fixed Gaussian arguments is a multiple of a Gaussian of variance \(1/4\) in the intermediate variable. The infinite trapezoid alias is bounded relatively by \(2\sum_{j\ge1}\exp[-\pi^2 j^2/(2\cdot0.4^2)]\) by Poisson summation. The fine run factors the corresponding central block of the CDF-bin matrix by SVD, retaining singular values above \(8\cdot10^{-15}\). This threshold bounds the norm of the omitted block in exact arithmetic. The fine implementation clips negative reconstructed masses from the signed factors to zero. Both runs omit matrix entries below \(10^{-16}\) in the sparse complement. This reduces cost without changing the linear-in-\(d\) traversal for a prescribed grid and energy. The height range needed at the test widths grows as \(\sqrt d\). Accordingly, the work of the experiment with increasing height cap exceeds linear growth in \(d\).

**Grids and energy.** Coarse means \((\Delta r,\Delta y,R)=(.25,.25,10)\), fine means \((.125,.125,12)\). The two energy quadratures are nested trapezoids of 8 and 4 panels after reflection of \([-E_{\max},E_{\max}]\). They use \(E_{\max}=\min(7,7/\sqrt{\widehat\kappa_h(d-1)})\), with \(\widehat\kappa_h=.22611\) and \(.9\), respectively. The curvature for the energy mesh sets a coordinate scale only. I give the signed 8-minus-4 difference for each slope and height mesh. This comparison checks resolution on the retained energy range. It leaves absolute energy tails, discretization error in the slope bins and the finite lead bias uncertified. The shared fitted width scales were \(s_h=1.308637871050\) and \(3.3765064448847295\). A Bessel Schur-complement rerun, independent of the Riccati grids, gives \((\beta,v_h)\) near \((.804631247956,.4281332689)\) and \((.292786348981,2.8501989431)\).

**Cutoff checks.** At the benchmark, \(E=0,d=1000,\xi=.8\), increasing the coarse slope radius from 10 to 12, the lead length from 64 to 128 and the extra height cap from \(3.8\sqrt{v_h d}+R\) to \(4.4\sqrt{v_h d}+R\) changes the fraction from .06932951 to .06933898. The log plateau density increases by .01621 under the combined changes. At \(E=.465753\), the edge of the energy range at that distance, the coarse plateau density is \(e^{-24.9641}\) times its \(E=0\) value. At \(E=.532289\) the corresponding factor is \(e^{-32.7440}\). This checks the density at and past the chosen energy endpoint. The cutoff and terminal-acceleration checks are in [cutoff32.txt](scratch32/cutoff32.txt) and [check32.txt](scratch32/check32.txt).

**Plateau normalization.** For each mesh let \(\beta_{\rm grid}\) be the Perron root of its height-translation-invariant bulk matrix at \(E=0\) with tilt \(e^r\). The raw estimate of \(d^2Q_d(\infty)/\beta^{d-1}\) obtained by directly dividing a discrete integral by the continuum \(\beta^{d-1}\) retains a spurious factor \((\beta_{\rm grid}/\beta)^{d-1}\). I give the raw number and the number computed after dividing by \(\beta_{\rm grid}^{d-1}\). The latter estimates the slow prefactor with the leading mesh error in the exponential rate removed. The grids have small but nonzero drift under the critical tilt. The mesh normalization does not remove all errors in that prefactor. The table with independently discretized static cylinder coefficients measures the size of the residual error at the benchmark disorder.

**Independent constant.** For the benchmark I also computed REPORT27 (13) with the reflected-transpose symmetrization and Laplace-transformed lead weights of REVIEW27 §6. The underlying real slope update translates the cylinder height by \(r\), which is an exact grid shift. The positive soft killing in REPORT27 (8) feeds two endpoint tests. For each tested truncation \(N\) I compute \(\mathcal Q^N F_0\) with the angular Poisson corrector, pair it with the left test and put the square into (13). A separate propagation of the right endpoint test gives the finite-distance static density by (10), followed by energy integration and the sum of 48 landings. At fixed mesh I divide out the corresponding symmetric bulk Perron root and use its own \(v_h,\kappa_h\) in (13). The script prints both discrete curvatures, lead probability and the separate iterated pairings. It is an independent discretization of the zero-width physics and uses no positive-width step.

**Reproduction.** Run commands in the repository root. Each Python invocation uses one BLAS thread and nice level 10 via the wrapper. The scripts use binary64. The frozen logs preserve the raw integrated logarithms, including the 4-panel values.

~~~sh
p=theory/large_t/scratch32
nice -n 10 g++ -O3 -march=native -shared -fPIC "$p/remap.cpp" -o "$p/remap_fast.so"
bash "$p/runenv.sh" "$p/bessel32.py" > "$p/bessel32.txt"
bash "$p/runenv.sh" "$p/check32.py" > "$p/check32.txt"
bash "$p/runenv.sh" "$p/cutoff32.py" > "$p/cutoff32.txt"
bash "$p/run_profiles.sh" benchmark coarse --fast --d 1000 192 48 > "$p/benchmark-coarse.txt"
bash "$p/run_profiles.sh" benchmark fine --fast --static --d 1000 > "$p/benchmark-fine.txt"
bash "$p/run_profiles.sh" benchmark fine --fast --terminal-interp --only-width --d 1000 >> "$p/benchmark-fine.txt"
bash "$p/run_profiles.sh" benchmark fine --fast --terminal-interp --d 192 48 >> "$p/benchmark-fine.txt"
bash "$p/run_profiles.sh" strong coarse --fast --d 1000 192 48 > "$p/strong-coarse.txt"
bash "$p/run_profiles.sh" strong fine --fast --static --d 1000 > "$p/strong-fine.txt"
bash "$p/run_profiles.sh" strong fine --fast --terminal-interp --only-width --d 1000 >> "$p/strong-fine.txt"
bash "$p/run_profiles.sh" strong fine --fast --terminal-interp --d 192 48 >> "$p/strong-fine.txt"
bash "$p/runenv.sh" theory/large_t/review27_scratch/plateau.py --step .25 --radius 10 --depth 50 --lead 80 --dirichlet --hmax 0 --dist 48 --order 10 > "$p/review-static48.txt"
bash "$p/runenv.sh" "$p/boundary.py" --step .25 --radius 12 --depth 185 --lead 96 --dirichlet --delta .001 --hmax 4096 --dist 1000 --xmax 13 --order 10
bash "$p/runenv.sh" "$p/boundary.py" --step .125 --radius 12 --depth 185 --lead 104 --dirichlet --delta .001 --hmax 4096 --dist 1000 --xmax 13 --order 12
bash "$p/runenv.sh" "$p/boundary.py" --h .0625 --step .25 --radius 12 --depth 242 --lead 80 --dirichlet --delta .001 --hmax 1024 --dist
bash "$p/runenv.sh" "$p/boundary.py" --h .0625 --step .1875 --radius 12 --depth 242 --lead 96 --dirichlet --delta .001 --hmax 1024 --dist
bash "$p/runenv.sh" "$p/constant_fit.py" "$p"/boundary-{coarse,fine,strong-coarse,strong-fine}.txt > "$p/constant-fits.txt"
bash "$p/runenv.sh" "$p/analyze.py" --c-strong .323 > "$p/tables.txt"
# With Matplotlib available on PYTHONPATH:
MPLCONFIGDIR="$p/mplconfig" bash "$p/runenv.sh" "$p/analyze.py" --c-strong .323 --plot
~~~

### Fractions and plateau estimates

The high-order column uses eight energy panels. The signed energy difference is the eight-panel fraction minus the four-panel fraction on each spatial grid. The fine-minus-coarse column compares the eight-panel fractions. The plateau table uses the same conventions and divides the mesh-root-corrected fine value by the coefficient estimate. The two raw entries use the continuum root to expose the size of the bulk mesh bias. The shift model is (11) calibrated below.

#### Benchmark \(h=1000/2309\)

| d | xi | F | fine fraction | coarse fraction | fine−coarse | energy difference fine / coarse | shift model | inverse shift |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 48 | 0.4 | 1.557673e-11 | 0.004654968 | 0.004398929 | +0.00026 | -0.00013 / -0.00012 | 0.014487 | 2.883 |
| 48 | 0.8 | 0.02164893 | 0.2928593 | 0.2940048 | -0.0011 | -0.0022 / -0.0021 | 0.428312 | 2.584 |
| 48 | 1.22349 | 0.5 | 0.7929999 | 0.7937915 | -0.00079 | -0.0014 / -0.0013 | 0.8889974 | 2.194 |
| 48 | 1.6 | 0.889563 | 0.9627115 | 0.9626799 | +3.2e-05 | -0.00029 / -0.00029 | 0.9880887 | 1.789 |
| 48 | 2.4 | 0.9995623 | 0.9997753 | 0.9997686 | +6.7e-06 | -1.2e-06 / -1.2e-06 | 0.9999879 | 0.680 |
| 192 | 0.4 | 1.557673e-11 | 5.793212e-05 | 6.819092e-05 | -1e-05 | -5.2e-07 / -5.9e-07 | 7.617059e-05 | 3.292 |
| 192 | 0.8 | 0.02164893 | 0.1474489 | 0.1540665 | -0.0066 | -0.00031 / -0.00031 | 0.1632271 | 3.155 |
| 192 | 1.22349 | 0.5 | 0.7121036 | 0.7176183 | -0.0055 | -0.00039 / -0.00038 | 0.7404747 | 2.928 |
| 192 | 1.6 | 0.889563 | 0.9505268 | 0.9516893 | -0.0012 | -0.00011 / -0.00011 | 0.9605283 | 2.704 |
| 192 | 2.4 | 0.9995623 | 0.9998498 | 0.9998525 | -2.7e-06 | -5.5e-07 / -5.3e-07 | 0.9999213 | 2.157 |
| 1000 | 0.4 | 1.557673e-11 | 1.938288e-07 | 2.705635e-07 | -7.7e-08 | -3.9e-10 / -5.3e-10 | 1.345401e-07 | 3.592 |
| 1000 | 0.8 | 0.02164893 | 0.06549951 | 0.06862132 | -0.0031 | -3e-05 / -3.1e-05 | 0.06357461 | 3.518 |
| 1000 | 1.22349 | 0.5 | 0.6152822 | 0.6201804 | -0.0049 | -8.2e-05 / -8e-05 | 0.615335 | 3.403 |
| 1000 | 1.6 | 0.889563 | 0.9270663 | 0.9282992 | -0.0012 | -3.1e-05 / -3e-05 | 0.9281232 | 3.293 |
| 1000 | 2.4 | 0.9995623 | 0.9997723 | 0.9997765 | -4.1e-06 | -2.2e-07 / -2.2e-07 | 0.9997897 | 3.043 |

| d | fine corrected plateau | coarse corrected plateau | fine−coarse | energy rel. difference fine / coarse | corrected plateau / c | raw fine / coarse with continuum beta |
|--:|--:|--:|--:|--:|--:|--:|
| 48 | 8.77712 | 9.57877 | -0.802 | -0.0066 / -0.0065 | 0.74319 | 8.8603 / 9.9371 |
| 192 | 11.3401 | 12.7839 | -1.44 | -0.0039 / -0.0038 | 0.96021 | 11.783 / 14.842 |
| 1000 | 12.3244 | 14.0579 | -1.73 | -0.0033 / -0.0032 | 1.0436 | 15.06 / 30.687 |

#### Strong disorder \(h=1/16\)

| d | xi | F | fine fraction | coarse fraction | fine−coarse | energy difference fine / coarse | shift model | inverse shift |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 48 | 0.4 | 1.557673e-11 | 0.002023447 | 0.002197851 | -0.00017 | -1.7e-06 / -1.8e-06 | 0.003125583 | 6.641 |
| 48 | 0.8 | 0.02164893 | 0.2865346 | 0.2919623 | -0.0054 | -6.5e-05 / -6.5e-05 | 0.3162649 | 6.566 |
| 48 | 1.22349 | 0.5 | 0.8220543 | 0.824855 | -0.0028 | -4.5e-05 / -4.5e-05 | 0.8410522 | 6.463 |
| 48 | 1.6 | 0.889563 | 0.9768476 | 0.9773197 | -0.00047 | -9.3e-06 / -9.1e-06 | 0.9804562 | 6.423 |
| 48 | 2.4 | 0.9995623 | 0.9999692 | 0.99997 | -8.1e-07 | -1.9e-08 / -1.8e-08 | 0.999974 | 6.644 |
| 192 | 0.4 | 1.557673e-11 | 1.07205e-05 | 1.240106e-05 | -1.7e-06 | -2.7e-09 / -3e-09 | 1.256556e-05 | 6.904 |
| 192 | 0.8 | 0.02164893 | 0.1188342 | 0.1217821 | -0.0029 | -7.4e-06 / -7.6e-06 | 0.1222769 | 6.882 |
| 192 | 1.22349 | 0.5 | 0.6943356 | 0.6976733 | -0.0033 | -1.2e-05 / -1.2e-05 | 0.6996521 | 6.826 |
| 192 | 1.6 | 0.889563 | 0.949418 | 0.9502324 | -0.00081 | -3.8e-06 / -3.7e-06 | 0.9509231 | 6.795 |
| 192 | 2.4 | 0.9995623 | 0.9998842 | 0.9998872 | -2.9e-06 | -1.9e-08 / -1.8e-08 | 0.999888 | 6.875 |
| 1000 | 0.4 | 1.557673e-11 | 3.349197e-08 | 3.841415e-08 | -4.9e-09 | -2e-12 / -2.3e-12 | 3.287715e-08 | 7.063 |
| 1000 | 0.8 | 0.02164893 | 0.05294036 | 0.05395734 | -0.001 | -7.5e-07 / -7.6e-07 | 0.05282636 | 7.061 |
| 1000 | 1.22349 | 0.5 | 0.5934609 | 0.5957709 | -0.0023 | -2.5e-06 / -2.4e-06 | 0.5934986 | 7.038 |
| 1000 | 1.6 | 0.889563 | 0.9214553 | 0.922197 | -0.00074 | -9.8e-07 / -9.7e-07 | 0.9215208 | 7.025 |
| 1000 | 2.4 | 0.9995623 | 0.9997565 | 0.9997607 | -4.2e-06 | -7.5e-09 / -7.4e-09 | 0.9997562 | 7.055 |

| d | fine corrected plateau | coarse corrected plateau | fine−coarse | energy rel. difference fine / coarse | corrected plateau / c | raw fine / coarse with continuum beta |
|--:|--:|--:|--:|--:|--:|--:|
| 48 | 0.305862 | 0.31559 | -0.00973 | -0.00064 / -0.00064 | 0.94694 | 0.31215 / 0.34216 |
| 192 | 0.323168 | 0.335367 | -0.0122 | -0.00039 / -0.00039 | 1.0005 | 0.35103 / 0.46576 |
| 1000 | 0.328169 | 0.340943 | -0.0128 | -0.00034 / -0.00034 | 1.016 | 0.50579 / 1.8999 |

The full calculation reaches \(d=1000\) on both grids and at both disorders. An all-width calculation at \(10^4\) was beyond the practical cost of this grid propagation. For example, the strong-disorder plateau at \(d=1000\) already has log mass about \(-1242\), below the magnitude range of ordinary unscaled binary64.

![Abel fraction error versus inverse square root of distance](scratch32/profile-errors.png)

The plotted points are fine-grid errors at \(\xi=.8\), the median, and \(1.6\). Bars have length equal to the absolute coarse–fine difference in either direction. The lines show (11), and the dotted line is an absolute error of .05. All plotted values and the error comparisons are deterministic floating point without certificate.

### Fitted correction and the .05 criterion

For a fraction \(A_d(\xi)\) within \((0,1)\), set \(b_{d,\xi}=s_h\sqrt d\,[F^{-1}(A_d(\xi))-\xi]\). I took the unweighted mean of the three central inverse shifts at \(d=1000\), using \(\xi=.8\), the median, and \(1.6\). The individual values are \((3.518,3.403,3.293)\) and \((7.061,7.038,7.025)\) at the benchmark and strong disorder. Thus the mean shifts are \(3.404\) and \(7.041\) in \(\log(JT)\), or \(2.601\) and \(2.085\) after division by \(s_h\). In (11) they correspond to effective changes in interval length \(\delta_h\) of about \(1.36\) and \(3.17\). The model column applies these means at all distances. The central fractions at \(d=1000\) differ from it by at most .00193 and .00012, respectively. As an independent shape comparison at that distance, the ratios \(F^{-1}(A_d(\xi))/\xi\) vary over the central three ordinates from about 1.05 to 1.11 at the benchmark and 1.04 to 1.08 at strong disorder. A single finite-distance change in the variance scale gives a less accurate shape there.

The mean benchmark shifts at \(d=48,192,1000\) are \(2.189,2.929,3.404\). At strong disorder they are \(6.484,6.834,7.041\). The drift with distance is relevant to extrapolation. For a constant positive \(b_h\), the model distance for \(A_d(\xi)-F(\xi)\le .05\) is the square of \(b_h/\{s_h[F^{-1}(F(\xi)+.05)-\xi]\}\). The largest-distance fits give about **776** and **5,654** sites at the two benchmark ordinates and **498** and **3,633** sites at strong disorder. If I extrapolate the mean shift linearly in \(d^{-1/2}\) from the last two distances first, these estimates become **954** and **6,952**, and **521** and **3,802**. This spreads the predictions across two plausible empirical choices. At \(\xi=.8\), the evaluated distances bracket the .05 criterion for both disorders between 192 and 1000. At the median the criterion is still unmet at 1000.

The small-range values were evaluated using the positive transformed series for \(F\) from REPORT27 §6 step ⟨1⟩5. In particular at \(\xi=.4\), \(F\approx1.558\times10^{-11}\), and at \(d=1000\) the fine fractions are \(1.94\times10^{-7}\) and \(3.35\times10^{-8}\). The small absolute deviation at this ordinate coexists with a large relative deviation, and the coarse-to-fine relative change is appreciable there. In the opposite tail, at the benchmark \(\xi=2.4\), the absolute error is below .0003 at each distance and the three values are nonmonotone.

The raw numerical inputs are in [benchmark-coarse.txt](scratch32/benchmark-coarse.txt), [benchmark-fine.txt](scratch32/benchmark-fine.txt), [strong-coarse.txt](scratch32/strong-coarse.txt), [strong-fine.txt](scratch32/strong-fine.txt) and [tables.txt](scratch32/tables.txt).

### Plateau coefficient from the boundary pairings

All entries are deterministic floating point without certificate. These boundary grids have radius 12 and a common height cutoff within each disorder. The benchmark height cutoff is \(-185\), and the strong-disorder cutoff is \(-242\). The fits are linear in \(N^{-1/2}\) on \(256\le N\le2048\) at the benchmark and \(256\le N\le1024\) at strong disorder.

| \(h\) | Boundary grid spacing | \(N=512\) | \(N=1024\) | \(N=2048\) | \(N=4096\) | Primary extrapolation |
|--:|--:|--:|--:|--:|--:|--:|
| \(1000/2309\) | .25 | 12.59634 | 12.37259 | 12.21495 | 12.09100 | 11.83240 |
| \(1000/2309\) | .125 | 12.57967 | 12.35576 | 12.19801 | 12.07408 | 11.81517 |
| \(1/16\) | .25 | .313601 | .316413 | | | .323486 |
| \(1/16\) | .1875 | .313514 | .316325 | | | .323398 |

I quote **\(\mathfrak c_{1000/2309}=11.81\pm0.10\)** as a numerical estimate. On the two benchmark grids the principal extrapolations differ by .0172. Changing fit windows and allowing a term in \(N^{-1}\) gives extrapolations in \([11.7759,11.8354]\). I took a half-width of .10 to encompass that spread and allow for residual mesh and depth sensitivity. The \(O(N^{-1/2})\) upper bound for the boundary-series tail does not prove that the tail begins with a multiple of \(N^{-1/2}\). At \(h=1/16\) the corresponding estimate is \(.323\pm.003\); this value sets the normalization in the strong-disorder plateau table.

The independent benchmark static cylinder calculation at \(d=1000\), in mesh-rate-corrected units \(d^2Q_d(\infty)/\beta_{\rm grid}^{d-1}\), gives \(11.61242\) and \(11.59578\) on the .25 and .125 grids, giving ratios .9833 and .9819 to the central coefficient estimate. This can be compared with the direct Riccati value \(14.0579\) on the coarse grid and \(12.3244\) on the fine grid. The residual amplitude change is appreciable in the Riccati grids, even after the leading exponential rate is removed. The independent static values give the more stable estimate of the continuum prefactor at this distance. At \(d=48\) the REVIEW27 static discretization with spacing .25, radius 10, depth 50 and 80 lead updates gives \(8.44973\) on a ten-node Gauss–Legendre energy rule. I used this run as an early normalization check.

Logs and fit windows are available in [boundary-coarse.txt](scratch32/boundary-coarse.txt), [boundary-fine.txt](scratch32/boundary-fine.txt), [boundary-strong-coarse.txt](scratch32/boundary-strong-coarse.txt), [boundary-strong-fine.txt](scratch32/boundary-strong-fine.txt) and [constant-fits.txt](scratch32/constant-fits.txt).

## 5. What failed and what is there instead

**Verdict for target C.** The deterministic central-profile results move toward the Brownian-bridge range curve on the scale \(s_h\) at both tested disorders. At \(d=1000\) the two test ordinates at \(\xi=.8\) are within .05 of \(F(.8)\). The median errors are still .11528 and .09346 on the fine mesh. At these four comparisons the coarse-to-fine absolute differences are .00312, .00102, .00490 and .00231, respectively. The fitted constant shifts describe the size and sign of the central-profile deviation at the largest distance. They do not determine the asymptotic rate. A slowly varying residual shift or a small change in limiting scale with its own finite-distance correction cannot be separated from the present data. In the small-range tail at \(\xi=.4\), the absolute error is small long before the relative error becomes small. No discrepancy in these tests requires a failing step in REPORT27.

The polynomial prefactors give adequate separated comparisons on the \(\sqrt d\) scale. Their corresponding band is much too wide at the tested distances. For example, at the benchmark \(d=1000\) the terms \(200\log(d+2)\) and \((237/2)\log d\) alone move the lower and upper edges of the \(\xi\)-band by about \(33.4\) and \(19.8\). The plateau calculation also demonstrates that even a well-resolved Perron root can substantially bias a raw exponentially small population. The shared bulk transfer largely cancels that error in the fraction. Removing the grid root from the plateau leaves amplitude error, measured by both Riccati refinement and the independent static transfer. REPORT27’s qualitative bridge argument explains the trend. The quantitative estimate still needed is a first-order boundary-weighted local limit, uniform enough for the energy and landing sum.

## 6. What to do next

A first-order expansion of the two-boundary coefficient of (5) would test the constant-shift explanation independently of the profile fit. Start with the one-boundary harmonic equation at \(c=0\) with the actual factor \(S(y)\). Match its far-field affine part and the finite part in (10) against the same centered angular Poisson equation. Then quantify the two-boundary expansion with the lead and terminal weights of (6). I assign \(70\%\) odds to an expansion of the form (11) and \(55\%\) odds to extracting its coefficient from the two boundary problems alone.
