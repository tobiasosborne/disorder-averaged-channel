# The fixed-disorder time scale on the Gaussian chain

## 1. Summary

1. **PROVED (first crossing).** On the infinite line, for \(0<h\le1/16\) and every \(0<f<1\), the first ordinary-window crossing satisfies
   \[
   c\sqrt d\le\log(JT_f(d))\le (C+1)\sqrt d\qquad(d\ge d_0).
   \]
   Equations (14)–(16) below specify \(c,C,d_0\) in terms of \(h,f\) only. Neither bound contains a logarithm of the distance. The upper bound concerns the first crossing and does not require uniform late-time convergence of the ordinary window.
2. **PROVED (marked transfer estimate).** At a fixed energy in a compact interval the squared-mark density on the segment is bounded above and below by constant multiples of \(\lambda_E^{n-1}n^{-3/2}\), uniformly in the lengths of its two leads, for the disorders in item 1. Here \(\lambda_E\) is the critical angular transfer eigenvalue. The fraction in paths of radial range above \(x\sqrt n\) is bounded by a constant times \(x^{-2}+e^{-x\sqrt n/8}\). The upper bound below \(x\sqrt n\) is a constant times \(x+n^{-1/2}\). Equations (5) and (9) give the constants. The energy integral contributes a further \(d^{-1/2}\) at the central transfer rate, with explicit Gaussian bounds in (22)–(23). A cyclic average supplies the factor \(1/n\) in addition to the local-limit factor \(1/\sqrt n\).
3. **PROVED MODULO (profile).** For fixed \(h>0\), the ordinary fraction at \(JT=\exp(\xi s_h\sqrt d)\) tends to the Brownian-bridge range CDF \(F(\xi)\) under the single scalar moving-width estimate (17), which is REPORT16 (22) in bounded positive-kernel coordinates. This estimate remains open. Deterministic quadrature of the energy-resolved operator with both stationary leads and of the energy-integrated Abel numerator is given in §7 at all three requested disorders. These finite-distance values do not identify a limiting law.
4. **PROVED (auxiliary bridge).** At fixed \(h>0,E=0\), the angular loop pinned by the triangular density in its final log displacement converges after diffusive scaling to a Brownian bridge (§6 step 5). Its rescaled range has CDF limit \(F\).
5. **PROVED (variance of the critical transfer).** With \(\Gamma(t)\) of g-clt, \(s_h=2\sqrt{(\log\Lambda)''(0)}\), where \(\Lambda\) is its simple leading eigenvalue near zero. Equation (19) computes the curvature from one eigenvector and a reduced resolvent. For \(\ell\ge4,\ L_e=\ell+(\log2-\gamma_{\rm E})/2\), we obtain \(|v_h-L_e^2/3|\le50000\) and thus the two leading terms \(s_h=2L_e/\sqrt3+O(1/\ell)\), with the explicit error in (20). Identification of \(s_h\) as the physical range scale is conditional as in item 3.

6. **Deterministic numerical checks (uncertified).** At \(\sigma/J=2.309,6,12\), the Bessel calculation gives \(s_h=1.308638,\,2.291799,\,3.054915\), respectively. A second angular discretization checks the curvature. Section 7 also reports the physical positive-width transfer at \(d=9\).

Statuses here describe the arguments in this report, pending independent review.

## 2. Notation

|Dictionary entry|Use in this report|
|---|---|
|Geometry|The graph is the integer line, the region for \(Q_d\) is the right half-line \(n\ge d\).|
|Time and energy|Write \(S=\sigma T\), so \(JT=hS\). All resolvents and Gaussian potentials are in \(\sigma\)-units. \(Q_d^A(\eta)\) is the mean with density \(2\eta e^{-2\eta s}\) in dimensionless time \(s\).|
|Transfer|The auxiliary argument \(t\) of a matrix denotes a tilt only inside \(\Gamma(t)\) or a power of a stretch. \(\lambda_E\) is the angular eigenvalue at the critical tilt, distinct from the dictionary interval-kernel eigenvalue \(\lambda(\tau)\).|
|Paths|\(n\) is a landing, \(m=n-1\) the number of interior random matrices. \(S_j\) is a **relative radial** log amplitude, \(S_0=0\). \(W_m=e^{S_m}/\sum_{j=0}^m e^{2S_j}\), \(D_m=\max_j S_j-\min_j S_j\).|
|Probability on angles|\(e_\theta=(\sin\theta,\cos\theta)\), angles modulo \(\pi\), \(d\mu=d\theta/\pi\). All angular kernel densities are relative to \(\mu\).|

## 3. A bridge estimate with a soft endpoint weight

**Statement.** For \(K\ge1, |E|\le K\) put \(a=(v-E)/h\), \(A(a)(p,q)=(ap-q,p)\). In an angular step write \(L=\|A(a)e_\theta\|\), move to the direction of this vector and add \(\log L\) to \(S\). Let \(K_E\) be the expectation of the step weighted by \(1/L\). Use \(\lambda_E=r(K_E)\) on \(L^2(\mu)\). An open integral \(I_m(X)\) starts with \(\mu\), uses \(m\) critical steps divided by \(\lambda_E^m\), and integrates \(W_m1_X\). A superscript \(II\) requires both endpoint angles in \(I=[\pi/6,\pi/3]\). In the following constants slack is used to avoid optimizing small-set estimates.

⟨1⟩1. **Six steps have a bounded angular density and a joint uniform component in angle and height.** The following choices suffice. Set
\[
 G=6\log(202),\quad
 a_* =10^{-20}\min(1,h\rho(K+200h))^6 .
\]
The six-step kernel with all six partial heights of modulus at most \(G\) dominates \(a_*\,d\mu(\phi)\,du\) on final displacement \(-1\le u\le1\). For the proof prescribe the actual terminal vector \(e^u e_\phi\), choosing one of its two signs. In the first two coefficients use intervals of radius .01 about \(0,0\) when the starting first coordinate has modulus at least \(1/2\), and about \(0,2\) otherwise. After these two steps its first coordinate has modulus at least .4 (at the centers it is \(-p\) or \(-p-2q\)). Its norm is below 4. In the last two steps run the inverse recursion from the prescribed vector, swapping coordinates. The identical choice gives a second coordinate of modulus at least \(.4 e^u\) and a norm below \(4e^u\). From the resulting initial \((p',q')\) to final \((r',s')\), the middle two coefficients are \((s'+q')/p'\) and \((r'+p')/s'\). Both have modulus below 200. The forward planar Jacobian in these two coefficients has modulus \(|p's'|\le16e\). The last two matrices preserve area. The four free intervals contribute \(.02^4\), the coefficient densities are at least \(h\rho(K+200h)\), the radial tilt is \(e^{-u}\), and polar area is \(e^{2u}du\,d\phi\). These factors dominate the printed lower bound. Products and inverse products of the bounded matrices have norm at most \(202^6\).

For an explicit upper bound let
\[
 U=1+ 100(1+h)^6\sum_{j=1}^\infty
 (2j+2)^6(j+2)^{28}\exp[-((h(j-1)-K)_+)^2/2].
\]
The six-step angular density, even with the extra weight \(e^{2\max_{i\le6}|S_i|}\), is at most \(U\). To see this, on the coefficient shell \(j-1\le\max_i |a_i|\le j\), each product and inverse product has norm at most \((j+2)^6\). The tilt and the extra weight together cost at most \((j+2)^{18}\). Conditional on the first four coefficients, use a unit vector \((p,q)\) before the last two. The two angular derivatives in the last coefficients have moduli \(p^2/L_{12}^2\) and \((a_5p-q)^2/L_{12}^2\), where \(L_{12}\le(j+2)^2\) is their joint stretch. At least one derivative is at least \(1/[2(j+2)^6]\), since \((a_5p-q,p)\) has norm at least \(1/(j+2)\). Integrate in that variable, partitioning by which derivative is larger. With the other variables fixed, a nonconstant affine vector in this variable hits a given projective direction at most once. The Gaussian shell supremum supplies the displayed exponential. Integrate the other five variables over \([-j,j]^5\), allowing both choices of derivative and the factor \(\pi\) from \(\mu\). The same shell sum bounds the unrestricted row masses with this extra weight for each length \(0,\ldots,5\) (no angular density assertion for short lengths).

⟨1⟩2. **Centering and regeneration.** Each deterministic step at exponent \(-1\) is unitary on \(L^2(\mu)\) by the angular Jacobian \(L^{-2}\). Thus \(\lambda_E\le1\). The six-step kernel is Hilbert–Schmidt with density between \(2a_*\) and \(U\). For clarity, existence of a positive eigenfunction follows by applying the normalized kernel to the closed convex set of probability densities between \(2a_*/U\) and \(U/(2a_*)\) (normalization is by the integral, and positivity gives the same bounds for the image). Its image is relatively compact in \(L^2\), so Schauder's fixed point theorem applies. Its eigenvalue lies between \(2a_*\) and \(U\) by integrating against the positive eigenfunction at its essential extrema, or iterating row bounds. The ratio of its supremum to infimum is at most \(U/(2a_*)\). Conjugating by this function and dividing by its eigenvalue gives a stochastic kernel with a uniform minorization. Oscillations of bounded functions contract by the complementary factor, so its fixed functions are constant. Eigenvectors at nonzero eigenvalues are bounded by smoothing. This proves simplicity of the positive eigenspace and identifies the spectral radius (smoothing bounds the stochastic powers on \(L^2\)). The one-step kernel commutes with the sixth power, hence sends the eigenfunction to a positive multiple of itself. Denote the function by \(g\) and the multiplier by \(\lambda_E\).

Use the stochastic one-step law \(P=K_E g(\theta')/[\lambda_E g(\theta)]\), retaining all displacement labels. Set
\[
 B=10^6(1+e^{6G}+U+1/a_*)^{20},\qquad D=\exp(B^{100}).
 \tag{1}
\]
A six-step block of \(P\) has a component of probability \(\delta=1/B\) with independent uniform final angle and displacement uniform on \([-1,1]\), independent of the starting angle. Its angular density with the extra exponential weight in step 1 is at most \(B\). For lengths \(0,\ldots,5\) the row moment with that weight is at most \(B\). All follow by the bounds on \(g\) and \(\lambda_E^6\ge2a_*\). At successive blocks choose the component by independent Bernoulli flags. Conditional on the flags, block boundary angles and the residual (nonuniform-component) displacements, all flagged displacement variables are independent uniforms. This assertion concerns the block endpoints. It imposes no independence on the six internal steps.

The mean displacement of a stationary block is zero. Indeed the swap \(C(p,q)=(q,p)\) obeys \(CAC=A^{-1}\). In the joint measure \(d\mu(\theta)K_E(\theta,d\phi,du)\), change the input to \(C\phi\) and read the step backwards to \(C\theta\). The angular Jacobian \(e^{-2u}\) changes the reversed weight \(e^u\) back to \(e^{-u}\). Thus \(g(C\theta)\) is a left eigenfunction, the invariant density of \(P\) is proportional to \(g(\theta)g(C\theta)\), and a stationary displacement has the distribution of its negative.

⟨1⟩3. **Three estimates for stochastic paths.** For lengths \(l\ge 48\) the following bounds hold, uniformly in the initial angle.
\[
 \begin{split}
 \mathbb E\max_{j\le l}|S_j|^2&\le B^{10} l,\\
 P(S_l\in[z,z+1],\theta_l\in d\phi)&\le B^5 l^{-1/2}d\mu(\phi),\\
 P(|S_l|\le1,\theta_l\in d\phi)&\ge D^{-1/4}l^{-1/2}d\mu(\phi)
 \quad(l\ge D).
 \end{split} \tag{2}
\]
Here and below joint bounds at an angular endpoint use the change-of-variable densities from step 1, so that they can also be integrated along a closing diagonal. To prove the first bound, for blocks let \(m_1(\theta)\) be the conditional mean displacement, \(|m_1|\le B\). The centered corrector \(w=\sum_{k\ge0}P^{6k}m_1\) has norm at most \(2B^2\) by the oscillation contraction and zero invariant mean. The block displacement plus \(w(\theta')-w(\theta)\) is a martingale difference of second moment at most \(2B+32B^4\). Doob's squared maximal inequality costs a factor 4. For the internal extrema add the maximum within any block relative to its start, whose squared expectation is at most the sum of those expectations, at most \(B(l+1)\), including a short remainder. This gives the first bound, also for lengths \(1\le l<48\) by the same calculation.

For the other bounds take the short remainder first and reserve the last full block. Among \(k=\lfloor l/6\rfloor-1\ge l/12-1\) intervening blocks the probability of fewer than \(k\delta/2\) flags is at most \(4/(k\delta)\) by Chebyshev. On the complement the uniform sum has density at most \(4/\sqrt{k\delta/2}\). The final angle density costs at most \(B\), including on the exceptional flag event. Conditioning on the remaining variables as above leaves the uniform sum independent of the displacement of the last block. This proves the second bound.

For the lower bound prescribe the last block to be flagged. Drop its displacement for the moment. The sum of the unflagged displacements including the initial remainder has second moment at most \(2B^{10}l+2l\), by the first bound and the second moment of the flagged sum. Except on a set of probability at most \(1/2\), it has modulus at most \(4 B^5\sqrt l\) and there are at least \(k\delta/2\) flags (use \(l\ge D\)). Under this conditioning, including the last uniform, the convolution has \(j\ge l/(30B)\) uniform summands. Its density at every point needed to hit \([-1,1]\) is at least \(j^{-1/2}e^{-B^{15}}\). Multiplication by the final flag probability and uniform angle proves (2).

Here are details on the scalar convolution estimates. For \(j\ge2\), inversion of \((\sin u/u)^j\) gives a density of supremum at most \(4/\sqrt j\) (also true for one summand). In the variable \(z=x/\sqrt j\), its scaled density differs from \(\sqrt{3/(2\pi)}e^{-3z^2/2}\) by at most \(1000/j\). For \(|u|\le1\), the alternating sine series gives \(1-u^2/6\le\operatorname{sinc}u\le1-u^2/6+u^4/120\le e^{-u^2/7}\) and \(|\log\operatorname{sinc}u+u^2/6|\le u^4/10\). The integral of the difference of the two characteristic functions there, in \(v=u\sqrt j\), is at most \(j^{-1}\int v^4e^{-v^2/7}dv/10\). On \(1\le|u|\le2\) use \(|\operatorname{sinc}u|\le.85\) by monotonicity, and above 2 integrate \(u^{-j}\). The Gaussian comparison tail is bounded by \(6e^{-j/6}/\sqrt j\) in the scaled variable. Division by \(2\pi\) gives the printed error. The supremum estimate follows directly by integrating the same three bounds (or for small (j) by the one-summand supremum (1/2)). In the application \(|z|\le(4B^5\sqrt l+1)\sqrt{30B/l}\), \(j\ge D/(30B)\). These inequalities imply the claimed positive lower density.

⟨1⟩4. **Average over the cut.** Close a path of \(l\) steps by equating its final and initial angles, integrating the initial angle against \(\mu\). Its log displacement \(q\) is free. Call the resulting nonnegative integral \(J_l\), with normalization by \(\lambda_E^l\) but with the observable written explicitly. It can equivalently use \(P\) since the eigenfunction ratio telescopes. Cyclic invariance follows by integrating the single-step angular densities around the circle in order. At the single exceptional initial angle with first coordinate zero one step is deterministic, which does not affect the integral. The displacement on a step is a function of its coefficient and angle. Cyclic rotation preserves its sum. These trace integrals can also be defined by first grouping six steps when estimating an endpoint density. The last-two-variable angular substitution in step 1 gives the same loop integral by Fubini, using either variable where its derivative is nonzero.

Write \(p_i=e^{2S_i}/\sum_{k=0}^{l-1}e^{2S_k}\) and \(A_i=\sum_{k<i}p_k\). The cut just before step \(i+1\) has
\[
 W^{(i)}=\frac{e^q p_i}{1-A_i+e^{2q}(A_i+p_i)}.
 \tag{3}
\]
For \(q\ge0\), summing and bounding by the integral of the decreasing function \(e^q/[1+(e^{2q}-1)x]\) over \([0,1]\) gives \(\sum_i W^{(i)}\le q/\sinh q\). For \(q<0\) the function is increasing and the denominator is at least \(1+(e^{2q}-1)A_i\), giving the same upper bound by left rectangles. For \(|q|\le1\) the sum is at least \(e^{-1}/(1+e^2)\). Rotating changes the range by at most \(|q|\), because wrapping translates one of the two pieces by \(q\), followed by an irrelevant common translation (compare the two arcs including both endpoints).

For \(l\ge D\) these facts and (2) give
\[
 \begin{split}
 D^{-1/3}l^{-3/2}&\le J_l(W_l)\le B^{15}l^{-3/2},\\
 J_l(W_l1_{D_l\le H})&\le B^{20}l^{-3/2}(H+1)/\sqrt l,\\
 J_l(W_l1_{D_l\ge H})&\le B^{25}l^{-3/2}(l/H^2+e^{-H/8})\qquad(H>0).
 \end{split} \tag{4}
\]
For details, bin the positive and negative \(q\)'s separately at integer moduli \(j\ge0\). Their cut sums are bounded by \(4(1+j)e^{-j}\), and dividing by \(l\) averages over cuts. The lower bound uses the last line of (2) and (3). For a small range at one cut the first half's displacement has modulus at most \(H+j+1\) before rotation. This event has probability is bounded by \((2H+2j+5)B^5/\sqrt{\lfloor l/2\rfloor}\) by (2). The other half has to close the angle and hit a displacement bin of length one, at cost at most \(B^5/\sqrt{\lfloor l/2\rfloor}\). For a large range, the bins with \(j+1>H/2\) have weight sum at most \(100 e^{-H/8}\). Use just the local upper bound for the whole loop. Otherwise one of the halves has maximum absolute displacement from its start at least \(H/8\) (the two half-ranges sum to at least the whole range). Put that half first by cyclic invariance and apply the first bound of (2), then the bin and closure bound on the other half. The sums use \(\sum_{j\ge0}(1+j)^2e^{-j}<10\). All three estimates include unequal half lengths.

⟨1⟩5. **Opening the ring costs a constant.** For \(m\ge2D,\ H>0\) one has
\[
 \begin{split}
 D^{-1}m^{-3/2}&\le I_m^{II}(\mathrm{all})\le I_m(\mathrm{all})\le Dm^{-3/2},\\
 I_m(D_m\le H)&\le D m^{-3/2}(H+1)/\sqrt m,\\
 I_m(D_m\ge H)&\le D m^{-3/2}(m/H^2+e^{-H/8}).
 \end{split} \tag{5}
\]
To upper-bound an open integral, append the restricted closing six-step kernel from step 1. Its angular density after division by \(\lambda_E^6\) is at least \(2a_*\), the displacement has modulus at most 1, the new \(W\) is at least \(e^{-1}W/(1+6e^{2G})\), and the range increases by at most \(2G\). Thus (4) at \(m+6\) applies with the small threshold enlarged by \(2G\), or with the unchanged large threshold. To lower-bound, start with an unrestricted open path of \(m-12\) steps. Closing it with six unrestricted steps increases \(W\) by at most \(e^{\max |S_j^{\rm extra}|}\), and the closing density with this factor is at most \(U/(2a_*)\). Consequently its open integral is at least \(2a_*J_{m-6}(W)/U\). Attach instead six restricted steps at **each** end, integrating the new initial and final angles in \(I\). Each attachment minorizes \(2a_*\,d\mu\) with all added displacements bounded by \(G\). The combined mass factor is at least \([2a_*\mu(I)]^2\). The numerator in \(W\) decreases by at most \(e^{2G}\), and the denominator increases by at most \((13e^{4G})\) times the old denominator, since it includes both old endpoint heights. These factors and (1),(4) give (5). In particular no independence between the position of the maximum and a local cut weight was used.

## 4. Static and positive-width comparisons on the line

**Statement.** We prove comparisons uniform on finite intervals containing the two marked sites. For the time theorem take \(h\le1/16\). The following choice of \(K\) also handles the noncompact energy integral.

⟨1⟩1. **High energies and the uniform geometric bound.** Put \(\gamma=\min(1/4,h\rho(1+h)/2)\). In slope \(x=\tan\theta\) the isometry from angular to Lebesgue space is division by \(\sqrt{\pi(1+x^2)}\). The transformed \(K_E\) has kernel \(h\rho(E+h/x+hy)/|x|\) by changing \(v\) to \(y=a-1/x\). Let \(D_g\) be convolution with \(h e^{-h^2 x^2}/\sqrt\pi\), \(U_i f(x)=f(1/x)/|x|\), and \(V_E f(x)=f(-E/h-x)\). Then \(K_E=U_i V_E D_g^2\). Set \(B_g=D_g U_i D_g\) and use the explicit upper bound \(b=2\sqrt{2h/\sqrt{2\pi}}<1\) for \(h\le1/16\). Indeed \(\|B_g\|\le2\|D_gP_1\|_{\rm HS}=b\) by the following decomposition. To see strictness of \(\|B_g\|<1\) even at arbitrary \(h>0\), recall that \(U_i\) is unitary, \(D_g\) is a strict contraction on each nonzero vector by its Fourier multiplier, and \(B_g\) is compact by \(U_i=P_1U_i+U_iP_1\) for \(P_1=1_{|x|\le1}\), since \(D_gP_1\) is Hilbert–Schmidt. Norm attainment proves strictness. In \(K_E^m\) the middle \(m-1\) factors are \(B_g V_E\), with outer contractions (commute \(V_E\) past \(D_g\)). In particular \(\lambda_E\le b\). For a closed-form cutoff take
\[
 u_*=\min(1/4,\gamma^4/[2^{16}(1+h)]),\quad
 R_* = u_*^{-1}+h^{-1}\sqrt{2\log(128\sqrt{2(1+h)/u_*}/\gamma^2)},\quad
 K=1+2hR_* .
\]
Then \(\|1_{|x|>R_*}B_g\|_{\rm HS}\le\gamma^2/16\). In the two adjoint terms of the decomposition discard \(|v|<u_*\) in \(P_1\) at total Hilbert–Schmidt cost at most \(2\sqrt{2u_* h/\sqrt{2\pi}}\). In the rest the outer Gaussian has center with modulus at most \(1/u_*\), including the inverted variable in the adjoint term. Each tail costs at most \(\|1_{|x|>R_*}D_g1_{|v|\le1/u_*}\|_{\rm HS}\le\sqrt{2h/u_*}\exp[-h^2(R_*-1/u_*)^2/2]\), by integrating the squared Gaussian and bounding the remaining factors by contractions. The three costs sum to less than \(\gamma^2/16\). For \(|E|>K\) the interval projection and its \(V_E\)-reflection are disjoint. Inserting them in \(B_gV_E B_g\) costs at most \(2\gamma^2/16\), so pairing factors gives
\[
 \|K_E^m\|\le(\gamma/2)^{m-2}\quad(m\ge2,\ |E|>K).
 \tag{6}
\]
For \(|E|\le1\), requiring \(|v-E|\le h\) at each step costs at least \(2h\rho(1+h)\) in probability and ensures \(L\le2\). Iteration gives \(\lambda_E\ge2\gamma\). Use (1) with this \(K\) from now on.

⟨1⟩2. **The exact endpoint integral.** On a finite interval let \(a_l,a_r=h^2G_{\rm ext}(E)_{bb}\) on the respective exterior leads, \(b\) here a boundary site, and \(\beta_l,\beta_r=h^2\|G_{\rm ext}(E)\delta_b\|^2\). Empty leads give zero. A real deterministic \(E\) avoids all finite poles almost surely. Set \(p_0=1,\ hp_1=v_0-E-a_l\), \(p_{i+1}=[(v_i-E)/h]p_i-p_{i-1}\) for \(1\le i<n\). The eigenvector extends into the leads with squared norms \(\beta_l,\beta_r p_n^2\), and the reconstructed last potential is \(c_0=E+a_r+hp_{n-1}/p_n\). Integrating \(v_n\) by rank-one spectral averaging leaves the squared-mark energy density
\[
 \mathbb E_{v_{\ne n}}\frac{\rho(c_0)}{\sum_{i=0}^n p_i^2+\beta_l+\beta_r p_n^2}.
 \tag{7}
\]
Indeed the derivative of the eigenvalue in \(v_n\) is the normalized squared amplitude there, canceling that endpoint factor in the squared mark. Equivalently this follows by the rational Schur complement and its derivative between successive poles. States with zero endpoint contribute zero. Below, \(R_i=(p_i^2+p_{i-1}^2)^{1/2}\) and \(S_j=\log(R_{j+1}/R_1)\).

At \(z=E+i\eta\) use the complex \(a_l(z),a_r(z),\beta_l(z),\beta_r(z)\) defined by the same formulas (both \(\beta\)'s are real). Put \(D_i(z)\) for the corresponding complex recursion, \(D_0=1\), and \(c_z=z+a_r(z)+hD_{n-1}/D_n\). The Abel site energy density after integrating \(v_n\) is exactly
\[
 \mathbb E_{v_{\ne n}}\frac{(\rho*\mathrm{Pois}_{\Im c_z})(\Re c_z)}
 {\mathcal D+\beta_l(z)+\beta_r(z)|D_n|^2},\qquad \mathcal D=\sum_{i=0}^n|D_i|^2 .
 \tag{8}
\]
The endpoint cofactor is \(G_{0n}=1/[D_n(v_n-c_z)]\). The inverse identity \(\Im G=G^*(\eta I+\Im a_l(z)|0\rangle\langle0|)G\) on the prefix and its last-column entries \(D_i/(hD_n)\) give \(|D_n|^2\Im c_z/\eta=\mathcal D+\beta_l(z)+\beta_r(z)|D_n|^2\). This proves (8) by integrating \((\eta/\pi)|G_{0n}|^2\). Plancherel of the damped time amplitude gives the Abel average on integrating in \(E\) (g-marked (c)).

⟨1⟩3. **Comparison to the angular walk.** For a static upper bound use \(\sum p_i^2\ge\sum_{i=1}^n R_i^2/2\). The change \(dv_0=hR_1^2 d\theta\) cancels \(R_1^2\). Inserting the critical weights into the remaining \(m=n-1\) matrices costs exactly \(e^{S_m}\). Thus the static density restricted by any radial event \(X\) is at most \(2\pi hM^2\lambda_E^m I_m(X)\), even conditional on the leads.

For a lower bound take the two angles in \(I\), and require both \(\beta\)'s at most \(b_0=(1+4u_h)^4\), where \(u_h=a_s/(1-a_s)\), \(s=1/2,\ a_s=h^s\,2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi<1\) at \(h\le1/16\). The fractional-moment path estimate s-remainder (a) on a half-interval has just one path per site. Subadditivity gives \(\mathbb E\beta^{1/4}\le u_h\) at real or positive width (Fatou at real energies). The two restrictions have probability at least \(1/2\). The angle constraints give \(|p_1|\le2,\ |p_{n-1}/p_n|\le2\), and \(|a_{l,r}|\le h\sqrt{b_0}\). Both endpoint densities exceed \(\rho(K+2h+h\sqrt{b_0})\). The static denominator is at most \((1+2b_0)\sum R_i^2\). Thus (5) gives for \(|E|\le K,\ m\ge2D\)
\[
 \begin{split}
 p_n^*(E)&\ge V^{-1}\lambda_E^m n^{-3/2},\\
 p_n^*(E;X)&\le V\lambda_E^m n^{-3/2}
 \begin{cases}
 1 & X=\mathrm{all},\\
 (H+1)/\sqrt n & X=\{D_m\le H\},\\
 n/H^2+e^{-H/8} & X=\{D_m\ge H\},
 \end{cases}\\
 V&=100D(1+\pi h)(1+b_0)
       [1+1/(\pi h\rho(K+2h+h\sqrt{b_0})^2)] .
 \end{split} \tag{9}
\]
The upper bounds are conditional on arbitrary leads. In particular compact-energy bad mark estimates can be divided by the lower bound **at the same energy**.

⟨1⟩4. **An early-width comparison.** In (8) now build the *real* \(p_i\) with \(\Re a_l(z)\) in the initial condition, and use the same \(v_0,\ldots,v_{n-1}\). Then \(|D_i|\ge |p_i|\). Indeed these are normalized prefix determinants and the complex prefix adds only positive absorption to its real part. Adding absorption \(-i\delta\) to one site multiplies its determinant by \(1-i\delta G_{jj}\), of modulus at least one. An initial strictly positive regularization can be removed by continuity. There is also
\[
 \mathcal D\ \ge\ (\eta/(2h))^2 (R_n/R_i)^2,\quad 1\le i<n.
 \tag{10}
\]
The real transfer between the two frames has four entries given up to signs by normalized determinants on the four subintervals starting at \(i,i+1\) and ending at \(n-1,n-2\), by the two-step recursion (length zero gives one, length minus one zero). For any such nonzero minor on \([k,l]\), the corresponding complex determinant divided by \(h^{l-k+1}\) has modulus \(h|D_{l+1}|\,|G^{[0,l]}_{0,k-1}(z)|\) by the tridiagonal cofactor, with the complex left shift. This holds also for the empty minor. Dissipativity bounds the last resolvent by \(1/\eta\). Discarding absorption bounds the real minor by the complex one. The norm of the matrix of four entries is at most twice their maximum, proving (10).

Write \(k_0=10+K+h+1/h+K/h\). On \(\beta_l(z)\le n^{16}, |v_0|\le n\), \(R_1\le k_0(n+1)^9\). After changing the first potential and introducing the critical tilt, (8) is bounded by the unrestricted critical integral with multiplier \(\pi h M^2 R_1^2 e^{S_m}/\mathcal D\). This multiplier without \(\pi h M^2\) is at most \(2W_m\). If \(W_m>n^{-5}\), then \(|S_m|\le5\log n,\ \max_j S_j\le5\log n\). If in addition
\[
 D_m>H_0:=\log_+(2h/\eta)+40\log(n+1)+\log k_0 ,
\]
the minimum is below \(-\log_+(2h/\eta)-30\log(n+1)-\log k_0\) and occurs before the last index. By (10), \(R_1^2 e^{S_m}/\mathcal D\le R_1^2(2h/\eta)^2e^{2\min S_j-S_m}\le n^{-5}\). The unweighted normalized critical mass is at most \(\sup g/\inf g\le B\). On the lead exception use the unrestricted angular upper bound and \(\Pr(\beta_l(z)> n^{16})\le u_h n^{-4}\). On \(|v_0|>n\) the first Gaussian contributes a factor \(e^{-n^2/2}\) in that same upper bound. Using (5) gives
\[
 p_n^A(E,\eta)\le V_1\lambda_E^m n^{-3/2}
       [(H_0+1)/\sqrt n+n^{-2}],\qquad V_1=100(1+u_h+B)V.
 \tag{11}
\]
At all widths the unrestricted upper bound \(V\lambda_E^m n^{-3/2}\) applies. Outside the compact use \(W_m\le1\) and (6) to bound each of the static and Abel densities by \(2\pi hM^2(\gamma/2)^{n-3}\). This uses the angular integral with constant unit tests, so there is no energy-dependent boundary cost.

⟨1⟩5. **At late widths the positive integrand recovers almost every good static mark.** Fix \(0<\epsilon<1/100\). In (7) retain
\[
 D_m\le H,\qquad \beta_l,\beta_r\le n^{16},\qquad
 |v_i|\le n\ (0\le i<n),\quad |c_0|\le n .
\]
These restrictions are made on the real variables. Define \(Z_n=k_0^{10}(n+1)^{60}e^{10H}\). If \(\eta Z_n\le \epsilon^3/[100(n+1)^2]\), the integrand of (8) on this same set is at least \(1-8\epsilon\) times that of (7).

Indeed \(R_1\le k_0(n+1)^9\), \(R_n/|p_n|\le k_0(n+1)^9\) by the two endpoint equations. All relative radii \(R_i/R_1\) are in \([e^{-H},e^H]\). Every real transfer product between two such frames has norm at most \(P_n=2k_0(n+1)^{10}e^{4H}\). To check this take as first column the solution vector divided by \(R_1\), and as second its quarter-turn divided by its squared norm (the norm here is that of the first column). Frames and inverses cost at most \(e^H\). Between successive frames the matrix is triangular with unit diagonal by determinant one and preservation of the solution. Its shear is at most \(\|A_i\|e^{2H}\le k_0(n+1)^9e^{2H}\) by projecting the transported second column along the next first column. The shears add.

The spectral theorem gives \(|a(z)-a(E)|\le\eta\beta(E)\) and \(\beta(z)\le\beta(E)\) on either exterior, with no assumption on its volume or its smallest level spacing. The initial solution vector changes by at most \(\eta(1+n^{16})/h\), each subsequent matrix by \(\eta/h\). Iterating variation of constants, or expanding by the ordered perturbation sites with \({n\choose j}\le n^j/j!\), bounds the maximum solution error through site \(n\) by
\[
 e^{nP_n\eta/h}P_n\eta[(1+n^{16})/h+(n/h) k_0(n+1)^9e^H]
 \le \eta k_0^5(n+1)^{28} e^{5H}=:e_n .
\]
For the forcing term one inserts the real solution at the first perturbation. Subsequent ordered perturbations give the exponential. The width test implies \(nP_n\eta/h\le1\). Since \(|p_n|\ge e^{-H}/[k_0(n+1)^9]\), \(e_n/|p_n|\le\epsilon/10\). The error in the center obeys
\[
 |c_z-c_0|\le\eta(1+n^{16})+
 2h e_n(1+|p_{n-1}/p_n|)/|p_n|\le\eta Z_n .
\]
The square root of the complex denominator in (8) is at most \(1+\epsilon\) times the real square root by the triangle inequality for the segment with error \(\sqrt{n+1}\,e_n\), the real denominator at least one, \(\beta(z)\le\beta(E)\), and relative error \(e_n/|p_n|\) on the last lead. A Cauchy variable of width \(\Im c_z\le\eta Z_n\) lies within \(\epsilon/[2(n+1)]\) of zero except with probability at most \(4(n+1)\eta Z_n/(\pi\epsilon)\). Including the center shift, the Gaussian there is at least \(e^{-2\epsilon}\rho(c_0)\), using \(|c_0|\le n\). These inequalities give the asserted factor. Integrating a positive integrand on this set avoids any error proportional to the number of omitted spectral rows.

⟨1⟩6. **Energy and volume controls.** Write \(P_*\) for the finite right half-line plateau. For boxes containing \(d\), (9) on \([-1,1]\) gives
\[
 P_*\ge p_*:=V^{-1}\gamma^d d^{-3/2} . \tag{12}
\]
Here and hereafter \(d\ge 2D+2\). For \(|E|\le K\) the contribution of \(n>2d\), at either width or at the plateau, is at most \(V^2 b^d/(1-b)\) times the plateau, by dividing the sum of the unrestricted upper bounds at \(n\) by the lower bound at \(d\) at that same energy. For \(K<|E|\le d\), sum (6) as in step 4, to obtain an absolute bound \(4\pi hM^2d(\gamma/2)^{d-3}/(1-\gamma/2)\). The static contribution of \(|E|>d>4h\) is at most \(2e^{-(d-4h)^2/2}\) by the root spectral tail s-remainder (f) (its walk bound uses only degree at most four). When obtaining a lower bound from good static marks, dropping \(\max_{0\le i\le n}|v_i|>n\), now including the reconstructed last potential, costs at most \(2(n+1)e^{-n^2/2}\) **after energy integration**, because the sum of squared marks for one landing is at most one for each configuration.

For the early upper bound only, the high-energy Abel contribution \(|E|>d\) is at most \(2d(C_*/\sqrt d)^{2d}/(\pi\eta)\), \(C_*=3\sqrt2\max(1,h)\). The first \(d\) terms of the finite resolvent expansion on the root vanish under projection onto sites \(\ge d\). Its remainder norm is at most \(|z|^{-d}\|\widetilde H^d\delta_0\|/\eta\). Integrate its square times \(\eta/\pi\). For the second moment of \(\|\widetilde H^d\delta_0\|\), expand in the three letters (diagonal and the two partial shifts). Hölder bounds each word's \(L^2\) norm by \([\sqrt{2d}\max(1,h)]^d\) using \(\mathbb E|v|^{2d}\le(2d)^d\), also for repeated sites.

All estimates pass to the full line. Here are details about the static limit. Delete the launch site in a box and set \(w=hG^{(0)}(\delta_{-1}+\delta_1)\). The energy density after integrating \(v_0\) equals a Poisson convolution of \(\rho\) times the squared fraction of \((1,w)\) in the landing projection, as in s-remainder (c). The Lipschitz bound in (e) of that node is uniform in width and projection (on the line there are only two neighbors). For concentric boxes with smaller radius \(L\), the difference of these deleted vectors is the sum of at most two terms \(h w_{\rm small}(\pm L)G^{(0)}_{\rm big}\delta_{\pm(L+1)}\) by the resolvent identity. The \(s\)-moments of the first boundary values are at most \(a_s^L\), and of each column norm at most \(c_s(1+2a_s/(1-a_s))\) by the unique-path fractional moment estimate. Cauchy–Schwarz therefore bounds the expected \(s/2\) power of the difference by \(2h^{s/2}a_s^{L/2}\sqrt{c_s(1+2a_s/(1-a_s))}\). This holds uniformly at positive width and almost every real energy. On compact energy intervals it gives uniform convergence of the integrals as \(L\to\infty\). For the total mass outside \([-A,A]\) one may use the root spectral measure convolved with \(\mathrm{Pois}_\eta\), hence a bound \(2e^{-(A/2-4h)^2/2}+4\eta/(\pi A)\) for \(A>8h\). This justifies interchanging the width-zero limit and the volume limit. At fixed time, strong resolvent convergence on the finitely supported core gives convergence of time probabilities. To verify existence of the ordinary infinite-volume plateau, use the same energy-density comparison. It gives tightness of the Abel landing measures as \(\eta\downarrow0\) by comparison to a fixed finite box on a compact energy interval. Ordinary tails are at most \(e\) times the Abel tails at \(\eta=1/(2S)\), by positivity. For each fixed landing, the spectral double integral has ordinary and Abel limits equal to its mass on the energy diagonal by bounded convergence (endpoint spectral measure has variation at most one). Tightness permits summing these limits. Thus \(P_*\) converges to the physical \(Q_d(\infty)\), and a uniform finite-volume Abel estimate applies to that plateau.

## 5. Effective first crossing

**Statement.** The constants below are deliberately large. Their inputs are explicit Gaussian sums and elementary scalar bounds. No limiting modulus of a central limit theorem occurs in them.

⟨1⟩1. **Error budget.** Take
\[
 \epsilon=\min(f,1-f)/(100e),\quad
 A_0=100(1+VV_1+V^2)(1+u_h)/(1-b),\quad
 J_0=10^4 V(1+\gamma^{-4})(1+h+1/h).
 \tag{13}
\]
For \(d\ge\max(1000,K+1,16(1+4h+|\log\gamma|),e^4 C_*^2/\gamma)\), the costs in §4 step 6 outside the compact energy range, together with the cost of large site potentials for \(d\le n\le2d\), are at most \(J_0 e^{-d/4}P_*\), whenever the early estimate is used with \(1/\eta\le2e^d/h\). Indeed divide those displayed bounds by (12), sum at most \(d+1\) potential exceptions, and use \((C_*^2/(\gamma d))^d\le e^{-4d}\), \((d-4h)^2/2\ge d^2/8\), and \(d^4 e^{-d/2}\le e^{-d/4}\). In the late lower estimate only discarded *static* masses are paid, so it has no \(1/\eta\) cost.

⟨1⟩2. **Choice of the two log times.** Set
\[
 c=\epsilon/A_0,\quad L_0=\sqrt{A_0/\epsilon},\quad C=100(1+L_0),
 \qquad X_0=1000+K+16(1+4h+|\log\gamma|)+e^4 C_*^2/\gamma .
 \tag{14}
\]
For definiteness take the explicit threshold
\[
 \begin{split}
 d_0=\Big\lceil\max\{&
 2D+100,X_0,\ [A_0(200+\log(4k_0))/\epsilon]^4,\ 
 4\log(J_0/\epsilon),\ \log(A_0/\epsilon)/|\log b|,\\
 &[\,500+10\log k_0+|\log(h/2)|+\log(100/\epsilon^3)\,]^4,\ 
 [\,4+|\log\gamma|+\log(V/\epsilon)\,]^4 \}\Big\rceil .
 \end{split} \tag{15}
\]
For \(JT\le e^{c\sqrt d}\), \(\eta=1/(2S)\), divide (11) by the static lower bound at each compact energy and landing through \(2d\). There \(H_0\le c\sqrt d+\log(4k_0)+40\log(2d+1)\). Using \(\log(2d+1)\le4d^{1/4}\), (13)–(15) make this ratio at most \(3\epsilon\). The farther and noncompact contributions each cost at most \(\epsilon\) in plateau units. Thus the ordinary fraction is at most \(5e\epsilon<f\) throughout the early range.

At \(JT=e^{C\sqrt d}\), put \(H=L_0\sqrt n\) at each landing. The large-range static loss by (9) is at most \(V^2[L_0^{-2}+\exp(-L_0\sqrt n/8)]\le2\epsilon\) in relative units. Use \(e^{-x/8}\le 100/x^2\) and \(d\ge1000\). The lead restriction costs at most \(2V^2u_h n^{-4}\le\epsilon\), by the conditional upper bound and the fractional moments. For \(n\le2d\) the width condition of §4 step 5 follows from
\[
 \log(h/2)+10\log k_0+62\log(2d+1)+\log(100/\epsilon^3)
       \le (C-10\sqrt2 L_0)\sqrt d ,
\]
using (15). The two tail costs and the potential exceptions are covered by step 1 and §4 step 6. Hence \(Q_d^A\ge(1-14\epsilon)Q_d(\infty)\) at this width.

⟨1⟩3. **First crossing for the ordinary window.** Abel integration by parts gives \(Q_d^A(1/(2S))=\int_0^\infty x e^{-x}\bar Q_d(xT)\,dx\). The part \(x>e^{\sqrt d}\) is at most \((1+e^{\sqrt d})e^{-e^{\sqrt d}}\le\epsilon p_*\). For the last inequality, (15) and \(d\ge1000\) give \(e^{\sqrt d}\ge d^2\) and \(e^{\sqrt d}/2\ge d|\log\gamma|+(3/2)\log d+\log(V/\epsilon)\). If no ordinary time up to \(e^{(C+1)\sqrt d}/J\) attained \(f\), the Abel mean would be at most \((f+\epsilon)Q_d(\infty)\), contradicting step 2. Continuity and the uniform early estimate prove
\[
 c\sqrt d\le\log(JT_f(d))\le(C+1)\sqrt d . \tag{16}
\]

## 6. The profile and its scale

**Statement.** There is a bounded Gaussian transition for the exact Abel half-line observable. Its moving-width limit suffices for the ordinary profile. We compute the candidate diffusion scale and give an effective small-\(h\) expansion.

⟨1⟩1. **Conjugating the imaginary part into a survival probability.** Let \(m\) be the boundary diagonal resolvent of a half-line at \(z=E+i\eta\). The Dirichlet limit exists by strong resolvent convergence on the finitely supported core. Thus its distribution is specified by iterating from zero, adding independent sites. Put \(a=h^2\Re m,\ b'=h^2\Im m/\eta\) and denote the pair law by \(\nu\). In this step write \(b'\) as \(w\) for clarity. Set \(x=v-E-a,\ C_1=\eta(1+w)\). A new site gives the state
\[
  (a',w')=\left(\frac{h^2x}{x^2+C_1^2},\,\frac{h^2(1+w)}{x^2+C_1^2}\right).
\]
Use \(K^{\rm surv}g(a,w)=[w/(1+w)]\,\mathbb E_v g(a',w')\) and
\[
 T_z(a,w)=\int \nu(dA,dW)\,
       \frac{w}{1+w+W}
       (\mathrm{Pois}_{\eta(1+w+W)}*\rho)(E+a+A),\qquad
 I_d(\eta)=\int_{\mathbb R}dE\int\nu(da,dw)(K^{\rm surv})^{d-1}T_z(a,w).
\]
Here \(0\le T_z\le M\) and the transfer has row mass at most one. To verify \(I_d(\eta)=Q_d^A(\eta)\), cut the bond immediately before \(d\). The resolvent tail vector is \(hG_{0,d-1}G^{[d,\infty)}\delta_d\), and \(\eta\|G^{[d,\infty)}\delta_d\|^2=\Im m_d\). Successive bond cuts yield \(G_{0,d-1}=G_{00}\prod_{i=1}^{d-1}hm_i\), with \(m_i\) the right half-line variables. The root has an independent left variable and denominator \(v_0-z-h^2m_l-h^2m_1\). Root integration produces \(T_z\) when multiplied by \(h^2\Im m_1/\pi\). Conjugating one of REPORT16 (20)'s factors by the imaginary part multiplies the ordinary probability transition by \((\Im m)|hm'|^2/(\Im m')=w/(1+w)\), from \(\Im m'=|m'|^2(\eta+h^2\Im m)\). These identities prove the stated positive formula including its normalization.

⟨1⟩2. **The single missing estimate.** At each fixed \(h>0\), the estimate in question is
\[
 \boxed{\quad\frac{I_d(u h e^{-\xi s_h\sqrt d}/2)}
                       {\lim_{\eta\downarrow0} I_d(\eta)}
 \longrightarrow F(\xi)=\sum_{j\in\mathbb Z}(1-4j^2\xi^2)e^{-2j^2\xi^2}
 \quad\text{for every fixed }\xi,u>0.\quad} \tag{17}
\]
The denominator is the ordinary plateau by Abel integration. Even outside the fractional-moment range used above, reflection gives the averaged half-line probability as half the complement of the finite central interval \(|n|<d\), so its ordinary limit exists by the scalar spectral theorem. Its vanishing would force concentration on a finite interval. Indeed if it vanished, the expected limiting mass of that finite interval would be one. The diagonal spectral formula bounds that mass by the total squared norm of the pure point part of \(\delta_0\), with equality only if every nonzero point-spectral projection of \(\delta_0\) is supported on the interval. Such a finitely supported eigenvector is excluded by the equation immediately outside its support since \(h>0\).

For \(T=e^{\xi s_h\sqrt d}/J\), the positive measures \(Q_d(Tx)dx/Q_d(\infty)\) have Laplace transforms tending by (17) to \(F(\xi)/u\). Multiply them by \(e^{-x}\) and push forward by \(y=e^{-x}\). The \(k\)-th moments tend to \(F(\xi)/(k+1)\), \(k=0,1,\dots\). Their masses are bounded, so polynomial approximation gives weak convergence to \(F(\xi)\,dy\) on \([0,1]\). The test \(1_{[e^{-1},1]}(y)/y\) has a single interior jump of zero limiting mass. Its integrals converge by approximation from above and below. Those integrals are the ordinary fractions. This proves target B modulo precisely (17). No identification of a physical limiting distribution is used in the proof of (16).

⟨1⟩3. **Which variance enters the candidate.** Put \(\zeta=h^2\) and
\[
 \Gamma(t)_{ij}=\frac{\zeta^{i+j} K_{i-j+t/2}(\zeta)}{\sqrt{(2i)!(2j)!}},
 \quad \Gamma_*=\Gamma(0),\quad \Gamma_1=\Gamma'(0),\quad \Gamma_2=\Gamma''(0).
 \tag{18}
\]
Here \(\Gamma_*\) denotes the untilted matrix and \(\Gamma_1,\Gamma_2\) its first two derivatives. Node g-clt (a)–(c) proves the exact displacement MGF for the unweighted, zero-energy ratio ensemble, analyticity near zero in Hilbert–Schmidt norm, simplicity, symmetry \(\Lambda(t)=\Lambda(-t)\), and strict positivity of the variance. To identify the angular pressure, take the bare chain at \(E=0\) before the endpoint weight. In the triangular change from the first \(n\) potentials to ratios, the absolute mark leaves \(1/|p_n|\). This is also obtained by dividing the squared-mark integrand by the absolute product of normalized endpoint amplitudes. A displacement tilt changes it to \(|p_n|^{-1+t}\). Since \(|p_n|=R_1e^{S_m}|\sin\theta_n|\), the initial angular test is proportional to \(R_1^{1+t}\rho(h\tan\theta_1)\) and the final one to \(|\sin\theta_n|^{-1+t}\rho(h\cot\theta_n)\). Both are positive and in \(L^2\) for real \(t\) near zero. The intervening angular steps are weighted by \(L^{-1+t}\). The same six-step positive upper and lower density bounds (enlarging the shell exponent by 6 if needed) give a bounded strictly positive eigenfunction and mixing of its stochastic transform by minorization, hence the root limit of this integral is the angular eigenvalue. The displayed Gaussian tests are bounded and nonzero. Expanding the zero-energy sign coshes as in g-path (d) and inserting \(e^{t\log|p_n|}\) as in g-clt (a) evaluates the same integral as \(M(2Mh)^n(\Gamma(t)^n)_{00}\). Thus the angular eigenvalue is \(2Mh\Lambda(t)\) near zero, including its log curvature. The calculation of this curvature holds for every \(h>0\).

Let \(\phi\) be the positive unit top eigenvector of \(\Gamma_*\), \(\lambda=\Lambda(0)\), and \(G_\perp=(\lambda I-\Gamma_*)^{-1}\) on \(\phi^\perp\), zero on \(\phi\). Then
\[
 v_h=\frac{\langle\phi,\Gamma_2\phi\rangle-2\langle \Gamma_1\phi,G_\perp \Gamma_1\phi\rangle}{\lambda},
 \qquad s_h=2\sqrt{v_h}.
 \tag{19}
\]
Indeed \(\Gamma(t)^{\mathsf T}=\Gamma(-t)\), so \(\Gamma_1\) is skew. Differentiate the eigenvector with its pairing with \(\phi\) held fixed. The first derivative is \(G_\perp \Gamma_1\phi\), and pairing the twice-differentiated equation with \(\phi\) gives (19), since \(\Lambda'(0)=0\). The second term is nonpositive as written with the minus sign. Omitting it in a numerical curvature calculation would change the scale.

⟨1⟩4. **An effective two-term strong-disorder expansion.** With Euler's constant \(\gamma_{\rm E}\), \(L_e=\ell+(\log 2-\gamma_{\rm E})/2\), for \(\ell\ge4\),
\[
 \left|v_h-L_e^2/3\right|\le50000,\qquad
 \left|s_h-2L_e/\sqrt3\right|\le100000\sqrt3/L_e .
 \tag{20}
\]
First let \(Z=K_0(\zeta)\) and \(\vartheta\) be the variance of the probability density proportional to \(e^{-\zeta\cosh(2y)}\). On \(y\ge0\), putting \(z=y-\ell\), the absolute difference of this weight from \(1_{y\le\ell}\) is at most \(e^{-2|z|}\). Inside use \(1-e^{-x}\le x\), outside use \(e^{2z}/2\ge 2z\). Let \(m_j\) be the integrals of this signed difference times \(z^j\), \(j=0,1,2\). Then \(|m_0|\le1,\ |m_1|,|m_2|\le1/2,\ Z=2(\ell+m_0)\), and the half-axis second moment integral is \(\ell^3/3+\ell^2m_0+2\ell m_1+m_2\). Subtracting \((\ell+m_0)^3/3\) and dividing by \(\ell+m_0\) gives \(|\vartheta-(Z/2)^2/3|\le4\). With \(a=\zeta/2\), the substitution \(u=ae^{2y}\) gives \(Z=\int_a^\infty e^{-u-a^2/u}du/u\), which differs from \(E_1(a)=\int_a^\infty e^{-u}du/u\) by between \(-a\) and zero. The identity \(E_1(a)+\log a+\gamma_{\rm E}=\int_0^a(1-e^{-u})du/u\) bounds the latter correction by \(a\). Hence \(|Z-2L_e|\le a\), in particular \(Z\ge2\ell\) for \(\ell\ge4\).

For the matrix error write \(c_k=2^{k-1}(k-1)!/\sqrt{(2k)!}\) for \(k\ge1\). Node g-path (d), proof step 5, gives \(\sum c_k^2=\pi^2/8,\ \Gamma_{m+k,m}\le c_k\zeta^{2m}/(2m)!\). The diagonal has the same last factor times \(Z\). Squaring these bounds below the zeroth row and column gives lower-block norm at most \(\zeta^2(Z+2)\le Z/2\), since \(\sum_{m\ge1}[\zeta^{2m}/(2m)!]^2\le\zeta^4\). Its coupling to index 0 has norm less than \(1.12\). The eigenvector equation yields \(\|\phi_{>0}\|\le3/Z,\ 0\le\lambda-Z\le3/Z\) (substitute the inverse of \(\lambda I-\Gamma_{>0,>0}\) into the zeroth equation).

We give details also for the differentiated bound, because the order in (18) varies with the column. The \(\Gamma_2\) integral inserts \(y^2\). For \(k>0\) use \(u=ae^{2y}\), dropping \(e^{-a^2/u}\), and use reflection for negative order difference. Relative to the majorant \(c_k\zeta^{2m}/(2m)!\), this costs at most \(\mathbb E(\ell+\tfrac12\log(2U_k))^2\) with \(U_k\) of gamma density \(u^{k-1}e^{-u}/(k-1)!\). This is at most \(2\ell^2+512(1+k^{1/8})\). On \((0,1)\) the integral of \(\log^2 u\) is 2, and on \([1,\infty)\), \(\log^2 u\le256u^{1/8}\), with \(\mathbb EU_k^{1/8}\le k^{1/8}\). The central binomial bound \({2k\choose k}\ge4^k/(2\sqrt k)\) follows by induction using \((2k+1)^2\ge4k(k+1)\). Hence \(\sum c_k^2(1+k^{1/8})^2\le2\sum k^{-5/4}\le10\). The norm of the \(\Gamma_2\) coupling to zero is at most \(4000(1+\ell)^2\). The lower block has norm at most \(\zeta^2[Z\vartheta+10000(1+\ell)^2]\) by summing squared columns as above. Its zeroth entry is \(Z\vartheta\).

By (19), \(v_h\le\langle\phi,\Gamma_2\phi\rangle/\lambda\). For the reverse lower bound \(v_h\ge Z\phi_0^2\vartheta/\lambda\), condition on the cosh orders of all edges, so that the increments are independent and every \(0\to0\) transfer contributes conditional variance \(\vartheta\). Its asymptotic frequency is \(Z\phi_0^2/\lambda\) by g-clt (c) and its proof. Now \(1-Z\phi_0^2/\lambda\le12/Z^2\). The off-diagonal contribution to the upper bound is at most \(24000(1+\ell)^2/Z^2\). Its lower-block contribution is at most \(9\zeta^2[Z\vartheta+10000(1+\ell)^2]/Z^3\). Using \(2\ell\le Z\le2(\ell+1)\) and \(\vartheta\le4+(Z/2)^2/3\) gives (20), the square-root inequality following by rationalization. In the units \(\log(JT)/(\ell\sqrt d)\) this leading constant gives argument \(\sqrt3\,\xi/2\) as in g-joint. That node concerns a joint strong-disorder window. Equation (20) concerns curvature at fixed disorder followed by \(h\downarrow0\).

⟨1⟩5. **The bridge candidate is exact for an auxiliary loop.** At \(E=0\) and any fixed \(h>0\), normalize the angular loop \(J_l\) of §3 with terminal weight \(w(q)=(1-|q|)_+\) alone. Then its linearly interpolated path \(S_{\lfloor lx\rfloor}/\sqrt{v_h l}\) converges in law on \(C[0,1]\) to a standard Brownian bridge. In particular its rescaled range has CDF limit \(F\). This result concerns a precisely specified pinned ensemble. The physical observable also has the cut and finite-width weights.

⟨2⟩1. **Twisted kernels.** Use \(P_t\) for the stochastic angular step from §3 tilted by \(e^{t\log L}\). Here use (1) with \(K=1\), and \(\delta=1/B\). Every \(P_{iu}^6\) has Hilbert–Schmidt norm at most \(B\) by the density bound. By the joint uniform component,
\[
 \|P_{iu}^6\|_{\infty\to\infty}\le 1-\delta(1-|\operatorname{sinc}u|).
 \tag{21}
\]
The flagged transition integrates the uniform displacement independently of the final angle. The unflagged part has row mass \(1-\delta\). This gives decay at high frequencies as well as diffusive damping at small frequencies.

For the expansion around zero, let \(\Pi\) map a function to its stationary mean. Its \(L^2(\mu)\) norm is at most \(B\), since a stationary law is its image under six-step smoothing. For \(j\ge1\),
\(\|(P^6)^j-\Pi\|_{2\to2}\le2B(1-\delta)^{j-1}\) by six steps of \(L^2\)-to-supremum smoothing followed by oscillation contraction (for complex functions use diameter, or apply the real signed-measure total variation bound). On the circles \(|z-1|=\delta/4,\ |z|=1-\delta/2\) the resolvent of \(P^6\) therefore has norm at most \(64B^2/\delta\): use \(\Pi/(z-1)\) plus the geometric resolvent series with powers \((P^6)^j-\Pi\). The sixth-power perturbation has norm at most \(B|t|\) for complex \(|t|\le1\) by the six-step density weighted by \(e^{2\max |S_j|}\). Consequently for \(|t|\le\delta/(256B^3)\) the two contour resolvents are bounded by \(128B^2/\delta\), the component near one has rank one, and the remainder in the \(k\)-th power has norm at most \((128B^2/\delta)(1-\delta/2)^k\). This follows by the resolvent identity, continuity of the contour projections along the perturbation, and Cauchy's integral for the powers. The kernel is analytic by the same exponential majorant. For real \(t\) near zero the leading eigenvalue is \([\Lambda(t)/\Lambda(0)]^6\) by step 3. Analytic continuation and (19) give its log expansion with quadratic term \(3v_h t^2\). The principal log of that block eigenvalue has modulus at most one on the contour-perturbation disk, because the eigenvalue lies within \(\delta/4\) of 1. With \(r=\delta/(256B^3)\), the absolute Taylor remainder after the quadratic term is at most \(2|t|^3/r^3\) for \(|t|\le r/2\) by Cauchy’s bound.

⟨2⟩2. **Finite-dimensional distributions.** Split the \(l\) steps into a fixed number of consecutive blocks \(l_j\), \(l_j/l\to a_j>0,\ \sum a_j=1\). Test their displacements by \(\exp(i\sum b_j\Delta S_j/\sqrt l)\) with real \(b_j\). Fourier inversion of \(w\) writes the unnormalized integral as
\[
 \frac1{2\pi}\int_{\mathbb R}
  \operatorname{sinc}^2(u/2)\,
  \operatorname{tr}\prod_j P_{i(u+b_j/\sqrt l)}^{\,l_j}\,du .
\]
This follows by integrating the kernels around the loop. The Fourier weight is integrable and the absolute loop mass is finite by a final six-step density bound. For fixed \(t=u\sqrt l\), the trace tends to \(\exp[-(v_h/2)\sum a_j(t+b_j)^2]\). In detail take complete groups of six in each block. Their principal projections tend in norm to \(\Pi\). A remaining power of length \(0,\ldots,5\) tends to its untilted value in \(L^2\)-operator norm: conjugate back by the bounded eigenfunction, use the angular Jacobian unitarity, and dominate the factor \(|e^{iu\log L_{\rm prod}}-1|\) by \(|u|\sum_{i\le5}\log(2+|a_i|)\). On \(\Pi\) those residual untilted steps act identically. For converting the exponentially small power remainders into trace errors, reserve one sixth power on each side of a remainder in the same long block. Their Hilbert–Schmidt norms are at most \(B\), hence the trace norm costs at most \(B^2\) times the interior operator error. The limiting product of rank-one projections has trace one.

For dominated convergence on \(|u|\le1/2\), use (21) on a block of length at least \(l/k\), where \(k\) is the number of blocks, reserving six final steps for the loop density. All other absolute kernels are bounded by the stochastic kernels. Equivalently compose in supremum norm against the final bounded column, integrating the initial angle. For \(l\ge 100k+4(1+\max_j|b_j|)^2\) there are at least \(l/(20k)\) complete groups available in the longest block after the reservation. As \(1-|\operatorname{sinc}x|\ge x^2/7\) on \(|x|\le1\) (use the sine series), the trace is bounded by \(B\exp[-\delta (|t|-\max|b_j|)_+^2/(140k)]\). On \(|u|>1/2\), for \(l\ge16(1+\max|b_j|)^2+100k\), every shifted argument has modulus at least \(1/4\). The supremum of \(|\operatorname{sinc}x|\) there is at most \(\operatorname{sinc}(1/4)<1\), by monotonicity up to \(\pi/2\) and \(1/|x|\) thereafter. Its integral contribution even after multiplication by \(\sqrt l\) vanishes by (21) and the integrable Fourier weight. These bounds also justify inversion by trace-class approximation.

Divide the limit of the integral by the one with every \(b_j=0\). Completing the square gives the characteristic function \(\exp[-(v_h/2)(\sum a_j b_j^2-(\sum a_j b_j)^2)]\). This is the increment law of a bridge of Brownian variance \(v_h\).

⟨2⟩3. **Tightness.** For any unconditioned segment of \(m\ge1\) steps the proof of (2) gives the stronger bound \(\mathbb E\max_{j\le m}|S_j|^4\le B^{20}m^2\). Here are the details. A corrected block difference has conditional fourth moment \(\le B^{10}\), by \(\|w_{\rm corr}\|_\infty\le2B^2\) and the exponential moment bound \(B\). For its martingale sum \(M_j\), \(\mathbb EM_j^2\le j B^5\). Expanding the fourth power at the next step and using conditional Hölder gives the increment of \(\mathbb E M_j^4\) at most \(6j B^{10}+4\sqrt j B^{10}+B^{10}\). Sum over the blocks, use Doob's fourth-power factor \((4/3)^4\), and add the two bounded corrector endpoints and the internal block extrema, whose fourth powers have sum of expectations at most \(2B(m+1)\). These inequalities give the claimed bound with slack.

By step 2 at \(b_j=0\), \(\sqrt l\,J_l(w)\to1/\sqrt{2\pi v_h}\). One can also use the explicit lower bound \(J_l(w)\ge D^{-1/3}/\sqrt l\) for \(l\ge D\), by the proof of (2) integrated over \(|q|\le1/2\) and \(w\ge1/2\) there. For any event depending on a segment of length \(m\le l/2\), rotate it first (its relative heights are invariant under moving the cut to its start). The other segment must close the angle and hit an interval of length two. Dividing the second bound of (2) by this lower bound, the pinned probability is at most \(5B^5D^{1/3}\) times the worst initial-angle probability for the segment event. Partition \(l\) into successive intervals of at most \(\lceil l/k\rceil\) steps. For \(k\ge4,\ l\ge\max(D,2k)\), the probability that any such segment oscillates by more than \(\varepsilon\sqrt l\) is at most \(400 B^{25}D^{1/3}/(k\varepsilon^4)\) by the fourth moment and the union bound. Times within \(1/k\) can be covered by at most three such consecutive segments if all except the last have length \(\lceil l/k\rceil\). Linear interpolation cannot enlarge a segment's range. Taking \(k\to\infty\) proves tightness. The continuous range functional gives the stated CDF limit with the Brownian convention of g-joint.

⟨1⟩6. **Energy localization of the physical plateau.** For \(h\le1/16\) the marked energies relevant to (16) concentrate around the energy used in the auxiliary bridge. The following explicit Gaussian sandwich also checks the effect of performing the energy integral. Let \(\beta=\|B_g\|\), let \(\varphi\) be its positive unit eigenfunction at \(\beta\), and set \(m_*=\|B_g(I-|\varphi\rangle\langle\varphi|)\|/\beta\). With the unitary Fourier transform put
\[
 c_E=\frac{1-m_*^2}{256h^2}\int_{|k|\le h/K}k^2|\widehat\varphi(k)|^2\,dk .
\]
Then \(\beta=2Mh\Lambda(0)\), \(c_E>0\), and on \(|E|\le K\)
\[
 \beta e^{-E^2/2}\le\lambda_E\le\beta e^{-c_E E^2}. \tag{22}
\]
The constants in this *additional* energy estimate are spectral integrals of the compact Gaussian kernel specified in §4. Equation (17) corresponds to REPORT16's moving-width question.

⟨2⟩1. The compact self-adjoint \(B_g\) has strictly positive kernel by its convolution–inversion formula. Taking absolute values in its maximizing quadratic form gives a nonnegative maximizer, strictly positive by the eigen-equation. Equality in the absolute-value bound excludes a sign-changing extremal eigenvector and excludes eigenvalue \(-\beta\) (the same-sign pairs of arguments have positive mass). Simplicity follows since two orthogonal positive maximizers cannot exist. Compactness gives \(m_*<1\), and parity commutation and uniqueness make \(\varphi\) even. In the factorization \(K_0=(U_iV_0D_g)D_g\), the reversed product is \(B_g V_0\) and has eigenvalue \(\beta\) on \(\varphi\). Applying the first factor to that eigenvector gives a nonzero eigenvector of \(K_0\). The power bound with the middle \(B_gV_0\) factors gives the matching upper bound. This proves \(\lambda_0=\beta\), identified in step 3.

⟨2⟩2. In the unrestricted angular integral \(\int K_E^j 1\,d\mu\) shift each interior Gaussian from \(v\) to \(v-E\). Relative to energy zero the density acquires \(e^{-jE^2/2}\) times an exponential linear in their sum. Changing all shifted Gaussians to their negatives and reflecting the slope preserves all stretches and the initial angle measure: \((p,q)\mapsto(-p,q)\) conjugates \(A(a)\) to \(-A(-a)\). Pairing the linear exponentials gives a cosh at least one. Taking \(j\)-th roots using the bounded positive eigenfunctions proves the lower bound in (22).

⟨2⟩3. Write \(B'=B_g/\beta,\ Q=I-|\varphi\rangle\langle\varphi|\), and \(s=\|QV_E\varphi\|\). For any unit \(f\), the loss \(1-\|B'V_E B'f\|^2\) is at least \((1-m_*^2)(\|Qf\|^2+\|QV_E B'f\|^2)\), by orthogonal decomposition at each application of \(B'\). If \(\|Qf\|\ge s/4\) this gives \((1-m_*^2)s^2/16\). Otherwise the second norm is at least \(s\sqrt{1-\|Qf\|^2}-m_*\|Qf\|\ge s/2\). Pairing factors as in (6) gives \(\lambda_E\le\beta\exp[-(1-m_*^2)s^2/64]\). By evenness, \(V_E\varphi\) is a translate of \(\varphi\). Its overlap with \(\varphi\) lies in \([0,1]\), so \(s^2\) is at least one minus the overlap. In Fourier coordinates this dominates \(E^2\int_{|k|\le h/K}k^2|\widehat\varphi(k)|^2dk/(4h^2)\), by \(1-\cos z\ge z^2/4\) on \([-1,1]\). The integral is positive: the Fourier transform cannot vanish almost everywhere on this interval, since \(\varphi\) has positive pairing with the nonnegative \(L^2\) test \(\operatorname{sinc}^2(hx/(4K))\) whose Fourier transform is supported inside it. This proves (22).

⟨2⟩4. In any finite box containing \(d\), denote by \(P_*(A)\) its plateau mass at energies in \(A\) and landings \(\ge d\). For \(d\ge d_0,\ y\ge0\), (9) and (22) give
\[
 \begin{split}
 P_*([-K,K])&\ge 2e^{-1/2}V^{-1}\beta^{d-1}d^{-2},\\
 P_*(\{y/\sqrt{d-1}\le |E|\le K\})
 &\le \frac{V\beta^{d-1}d^{-3/2}}{(1-\beta)\sqrt{d-1}}
                 \int_{|x|\ge y}e^{-c_E x^2}\,dx .
 \end{split} \tag{23}
\]
For the lower bound use just landing \(d\) and \(|E|\le1/\sqrt d\). For the upper bound put \(x=E\sqrt{d-1}\), enlarge the integration domain, and sum \(\beta^{n-d}\) over all landings. Outside \([-K,K]\) the absolute costs are those of §4 step 6 with \(\gamma\le\beta/2\). In particular all these comparisons permit taking limits of the finite-box energy integrals using the uniform column estimate in that step. They explain quantitatively why the central-energy transfer is relevant to the plateau.

## 7. Checks and reproducibility

**Exact identities.** At \(q=0\) equation (3) gives \(W^{(i)}=p_i/(1+p_i)\), so the total over all cuts is between \(1/2\) and 1 for every individual path. This checks the inverse-length factor without a continuum approximation. Three rational paths reproduce all 15 cut weights in the exact-arithmetic script. It also checks the endpoint cofactor, the full two-lead denominator in (8), and the half-line Ward identity in §6 on a rational 13-site matrix. All equalities are exact in \(\mathbb Q(i)\). [exact.py](scratch20/exact.py)

**Deterministic transfer curvature.** The table shows two methods. The first uses the Bessel pressure. The second uses the angular kernel on even functions with 3,072 equal angular subintervals on \([0,\pi/2]\), linear interpolation and 192 Gauss–Legendre nodes on each panel of length \(1/2\) over \([-12,12]\) in \(v\). The root is found by normalized positive power iteration. The centered five-point log-eigenvalue second derivative uses spacing .005.

| \(\sigma/J\) | \(2Mh\Lambda(0)\), Bessel | \(v_h\), Bessel | \(s_h\), Bessel | \(s_h\), angular |
|---:|---:|---:|---:|---:|
| 2.309 | .80463125 | .42813327 | 1.308638 | 1.308638 |
| 6 | .53296066 | 1.31308524 | 2.291799 | 2.291798 |
| 12 | .35358182 | 2.33312637 | 3.054915 | 3.055182 |

In [bessel.py](scratch20/bessel.py) the first \(N\) rows and columns form a dense block \(A\). Replace the block with both indices \(\ge N\) by zero and form the product \(G\) of the upper-right and lower-left blocks. The nonzero roots then solve \(\det(\lambda^2 I-\lambda A-G)=0\). To avoid overflow, recur on \(\zeta^k K_{k+\alpha}(\zeta)/\sqrt{(2k)!}\) using the Bessel three-term recurrence. Each entry \(G_{ij}\) uses three partial sums with cutoffs \(L/4,L/2,L\), extrapolating in the powers \(L^{-1/2-i-j}\) and \(L^{-3/2-i-j}\). These powers come from the gamma-integral off-diagonal tails and the two factorial ratios. This is floating-point extrapolation, without an interval certificate. The settings \((N,L,\Delta t)=(6,2048,.005)\) and \((9,16384,.0025)\) changed \(s_h\) by less than \(4\times10^{-9}\) in each row. The angular comparison tests a different representation and its precision is lower at disorder 12.

**Deterministic positive-width calculation.** At \(E=0,\ d=9,\ u=1\), the next table is the integrand of \(I_d(\eta)\) in §6 step 1. It includes both half-line leads and eight survival steps. The columns use \(\eta=(h/2)e^{-3\xi \widehat s}\) with \(\widehat s=1.309,2.292,3.056\) in the respective rows. The small rounding difference from the Bessel values above is retained for reproducibility. All three checks lie outside the proof range \(h\le1/16\) of (16). The curvature and finite-width formulas apply at these disorders.

| \(\sigma/J\) | \(\xi=.25\), mesh 8 | \(\xi=.25\), mesh 12 | \(\xi=.50\), mesh 8 | \(\xi=.50\), mesh 12 |
|---:|---:|---:|---:|---:|
| 2.309 | \(3.87218\,10^{-4}\) | \(3.88242\,10^{-4}\) | \(1.49670\,10^{-3}\) | \(1.49877\,10^{-3}\) |
| 6 | \(4.88253\,10^{-6}\) | \(4.88395\,10^{-6}\) | \(2.35807\,10^{-5}\) | \(2.35563\,10^{-5}\) |
| 12 | \(6.06107\,10^{-8}\) | \(6.06165\,10^{-8}\) | \(3.57919\,10^{-7}\) | \(3.57500\,10^{-7}\) |

[riccati.py](scratch20/riccati.py) propagates probabilities on a rectangular grid in \(\operatorname{arsinh}(a/h^2),\log(1+w)\). At positive width its boundaries follow from \(|a|\le h^2/(2\eta),\ w\le(h/\eta)^2\). The mesh parameter counts intervals per unit of each transformed coordinate. The real variable \(x=v-E-a\) is binned in \(\operatorname{arsinh}(x/\eta)\) at three times that resolution, with cell boundaries at arithmetic midpoints in \(x\). The probability of each bin is an exact Gaussian CDF difference in real arithmetic, with the two exterior bins extended to infinity. Its representative is mapped by the exact Riccati step and deposited by positive bilinear weights. Start the lead at \((0,0)\), iterate until successive discrete laws differ by less than \(2\times10^{-14}\) in \(\ell^1\), then propagate a second copy with the survival factors. The terminal is evaluated by the Gaussian–Cauchy convolution (Voigt density), using the unweighted lead on the other side. The terminal contraction drops lead atoms of mass at most \(10^{-18}\) and survival atoms of mass at most \(10^{-18}\) times their total. The sparse zero-width implementation discards transition entries and grid masses below \(10^{-90}\). The stopping tolerance measures change of the discrete iterates. Discretization and stationarity errors in these numerical values are uncertified.

The zero-width check uses the same chart with \(C_1=0\), \(a'=h^2/x,\ w'=h^2(1+w)/x^2\), and terminal density \(\rho(E+a+A)\,w/(1+w+W)\). At the three listed disorders this limit exists at fixed \(E=0\). To verify \(a_s<1\) at \(s=.1\), use the gamma product to obtain
\(\log c_s=s(\gamma_{\rm E}+\log2)/2+\sum_{j\ge2}(1-2^{-j})\zeta_{\rm R}(j)s^j/j\le .64s+s^2/(1-s)\), where \(\zeta_{\rm R}(j)\le2\) is the Riemann zeta function. Adding \(s\log h\le-.0836\) gives a negative bound. The uniform fractional-moment column comparison of §4 step 6, applied to a half-line column, permits taking a fixed finite lead first. Its diagonal and column norm have their real values in the width-zero limit almost surely. Removing the finite-lead restriction gives convergence in probability of \((a,w)\) under a common disorder coupling. For finitely many further steps, \(x=0\) has probability zero by the fresh Gaussian. The terminal is bounded, so the real transition computes the limiting energy density. Numerically the zero-width calculation caps the two transformed coordinate moduli at 32 and 64, and uses \(10^{-5}\) as the scale of the signed integration grid for \(x\).

At the median argument of the Brownian CDF, the following calculations compare positive and zero width at the same energy. The last column divides the two mesh-8 integrands. This is a fixed-distance, energy-resolved ratio. At disorder 12 the zero-width result shifts substantially with mesh refinement, so even this finite-distance ratio has appreciable discretization uncertainty.

| \(\sigma/J\) | zero width, mesh 8 | zero width, mesh 12 | \(\xi=1.223488\), mesh 8 | ratio, mesh 8 |
|---:|---:|---:|---:|---:|
| 2.309 | .00558812 | .00557686 | .00482476 | .8634 |
| 6 | \(7.12563\,10^{-5}\) | \(7.06841\,10^{-5}\) | \(6.66419\,10^{-5}\) | .9352 |
| 12 | \(1.73303\,10^{-6}\) | \(1.51794\,10^{-6}\) | \(1.05436\,10^{-6}\) | .6084 |

**Full energy integral.** At \(d=9,\xi=.25\) the positive-width integrand was also integrated over energy. The table gives \(I_9(\eta)=Q_9^A(\eta)\) at the same widths as above. Centered Gaussian disorder and the unitary staggering \(u_j\mapsto(-1)^ju_j\) make the averaged integrand even in \(E\). We doubled Gauss–Legendre quadrature on the six panels with boundaries \(0,1,2.5,5,12,64,200\). The coarse and fine calculations used respectively five and eight nodes per panel and Riccati meshes 5 and 8. The omitted energy tail is at most \(2(200)(C_*\sqrt9/200)^{18}/(\pi\eta)<9\times10^{-18}\) by the resolvent expansion of §4 step 6 with cutoff 200. This last number controls only the tail, leaving the mesh errors uncertified. [energy.py](scratch20/energy.py)

| \(\sigma/J\) | coarse \(Q_9^A\) | fine \(Q_9^A\) |
|---:|---:|---:|
| 2.309 | \(4.66245\,10^{-4}\) | \(4.69952\,10^{-4}\) |
| 6 | \(4.45312\,10^{-6}\) | \(4.45562\,10^{-6}\) |
| 12 | \(5.17028\,10^{-8}\) | \(5.17000\,10^{-8}\) |

**Commands from the project root.** The calculations use single-threaded BLAS. The two transfer tables use independent angular and Bessel representations for the curvature, and the positive two-coordinate recurrence for the time observable.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 python3 theory/large_t/scratch20/exact.py
nice -n 10 python3 theory/large_t/scratch20/bessel.py
nice -n 10 python3 theory/large_t/scratch20/variance.py --n 3072 --order 192
nice -n 10 python3 theory/large_t/scratch20/riccati.py --n 8
nice -n 10 python3 theory/large_t/scratch20/riccati.py --n 12
nice -n 10 python3 theory/large_t/scratch20/energy.py --n 5 --order 5
nice -n 10 python3 theory/large_t/scratch20/energy.py --n 8 --order 8
nice -n 10 python3 theory/large_t/scratch20/riccati.py --n 8 --xi 1.223488
nice -n 10 python3 theory/large_t/scratch20/riccati.py --n 8 --plateau
nice -n 10 python3 theory/large_t/scratch20/riccati.py --n 12 --plateau
~~~

## 8. What failed and what is there instead

1. A Gaussian tail for the unrestricted displacement, divided by a polynomial plateau floor, costs a logarithm. Equation (3) evaluates the total marking cost over all cyclic cuts *on each path*. Equation (2) then charges the endpoint constraint and the radial event on different halves of the same ring. The bounded six-step attachment permits this comparison in the presence of the two physical endpoint angles. These arguments remove both logarithms for the first crossing.
2. Resolving each signed spectral row separately gives an error factor depending on the volume. The late lower bound integrates a positive resolvent density on a set carrying almost all of the real plateau. Only the two exterior boundary columns enter its width comparison. This avoids having to bound the number of near-degenerate levels in the entire chain.
3. Two-sided comparisons to a bridge do not specify its normalized range CDF. For example, multiply a Brownian bridge law by \(1+1_{\{\mathrm{range}>F^{-1}(1/2)\}}\) and normalize. The density ratio stays between \(2/3\) and \(4/3\), yet the probability below the old median changes from \(1/2\) to \(1/3\). Our cyclic comparisons permit bounded reweightings. Furthermore (10) detects excessive depth and the perturbative estimate detects sufficiently small depth with different height constants. Neither computes the fraction in the intervening width regime. This is the obstruction to deducing (17) from the tight scale bounds or from g-clt.

## 9. What to do next

1. **Conjecture (55% subjective for sufficiently small fixed \(h\)).** Equation (17) holds with the printed bridge-range CDF. At a cut chosen with probability proportional to the squared radial amplitude, identify the joint law of the local environment and the macroscopic excursion. One needs the local environment's effect on both the static normalization and the finite-width survival product. The example in §8 explains why a mere comparison of the two path measures cannot settle this.
2. **80% subjective** that the argument for the first crossing extends to every fixed \(h>0\). The compact angular estimates already allow arbitrary fixed \(h\). The small-disorder-ratio assumption is used in the explicit geometric upper bound and the volume-uniform fractional moment of an exterior column. The strict norm inequality in §4 step 1 holds at all \(h\). An effective uniform-in-energy bound for that column at arbitrary \(h\) would allow different polynomial cutoffs in the positive-width comparison.
3. **70% subjective** that energy-integrated moving-width quadrature can discriminate profile candidates at larger \(d\) using an adaptive grid. The bounded survival kernel keeps each step positive, but the support of \(\log(1+w)\) grows with \(\log(1/\eta)\). Any claimed validation at large \(d\) needs a relative-error estimate for the exponentially small transferred mass.

**Sources and reading level.** Project nodes g-clt, g-path and s-remainder were used at proof level in the specific steps indicated. The Brownian convention and its joint-limit comparison are those of g-joint. The nodes b-chain and b-conjectures give the candidate scale. REPORT16 was read as an unrefereed source of the angular chart, determinant comparisons and (20)–(22). The identities and estimates needed here were derived above. Berezinskii's paper on the one-dimensional random potential was consulted at abstract level for background. [Berezinskii, *Kinetics of a quantum particle in a one-dimensional random potential*](https://jetp.ras.ru/cgi-bin/dn/e_038_03_0620.pdf)
