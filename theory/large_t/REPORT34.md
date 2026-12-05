# Finite-distance bounds for the Gaussian chain

## 1. Summary

1. **REFUTED as a probability bound.** The parenthesis “probability cost” in the statement of `ch-shear` (d), before (6), is false. At every fixed \(h>0\), \(|E|\le1\), the first discarded event alone has probability at least \(1-10C_b\log(n)/\sqrt{n-1}\), \(n\ge19\). The displayed cost is valid for its *weighted integral*, as used in REPORT27 §7 and in the proof of that node. A second coefficient issue in `ch-profile` proof (a), step ⟨2⟩3, is detailed in §3.4 step 1. Both corrections preserve the physical limits.
2. **PROVED.** For \(0<p<P<\infty\), \(h>0\), put \(L_d=(d-1)^{1/10000}\). The onset (A) below is explicit in the constants of the chain nodes. For all distances above it, the relative error in the sharp plateau equivalent and the absolute error of the Abel fraction at \(\eta=(h/2)e^{-\xi s_h\sqrt d}\), uniformly on \([p,P]\), are each at most \(L_d^{-1/2}\). For a different width multiplier \(u\) use the effective argument \(\xi-\log(u)/(s_h\sqrt d)\). For fixed \(u>0\) the same bound on \([p,P]\) follows with \(d\ge\max\{d_1(h,p/2,2P),1+(2|\log u|/(p s_h))^2\}\) when the target is \(F\) at that effective argument. For target \(F(\xi)\), add \(\sup_{[p/2,2P]}|F'|\,|\log u|/(s_h\sqrt d)\), using the explicit derivative bound in §3.4. A finite-distance shear bracket with a displacement \(O_h(\log d/\sqrt d)\) is given in §3.5. Its residual error is larger than its displacement.
3. **PROVED.** With the onset evaluated on the enlarged interval specified in §3.6, the ordinary error is at most \(100 N^{-1/4}\), where \(N=\lfloor\log L_d/(8\log 3)\rfloor\). On a compact interval of fractions the first-crossing error is at most this bound divided by the explicit positive density lower bound (Q). The proof uses positivity of time populations and allows recrossings.
4. **PROVED.** These convergences are locally uniform in \(h\in(0,\infty)\). The degeneration of one input is explicit. Already at energy cutoff 1, \(\log\mathsf D\) grows as a positive constant times \(h^{-70000}\) as \(h\downarrow0\), and \(a_*^{-1}=10^{20}(hM)^{-6}\exp[3(1+200h)^2]\) for large \(h\). Details and the leading constant are in §3.7. Uniform convergence all the way to zero is open outside the joint window of `u-strong`.
5. **PROVED.** At \(h=1000/2309\), \(0.4281320<v_h<0.4281340\) and \(1.308636<s_h<1.308644\) by the interval certificate in §3.8. The latter certifies six significant digits.
6. **PROVED MODULO (O).** If the instantaneous normalised probability differs from its running mean by at most \(K_0d^{-\beta}\) on the polynomial time neighbourhood in §3.9, the ordinary error is at most \(L_d^{-1/2}+3K_0d^{-\beta}+100d^{-4}\).
7. **CONJECTURE** (subjective odds 60%). The first broadening or displacement in the logarithmic time variable is bounded at fixed \(h\). Neither its order-one coefficient nor the absence of a logarithmic displacement is proved.

These are proposed proofs for referee review. All new rates concern the full-line nearest-neighbour Gaussian chain.

## 2. Notation and constants

The units and normalisations are those of the dictionary and the `ch` nodes. In particular \(m=n-1\), \(s_h=2\sqrt{v_h}\), and heights in the lifted walk are logarithms of norms. Write \(v=v_h\). In the proof the following shorter symbols are local.

| Symbol | Dictionary object or definition |
|---|---|
| \(b,G,B,D,\delta\) | \(\mathsf b,\mathfrak G_{\mathrm r},\mathsf B,\mathsf D,1/\mathsf B\) |
| \(t,k,\pi_E,P_E,Q_E\) | \(\mathfrak t,\varkappa\), the angular probability in \(\Upsilon_E=\pi_E\,dy\), the stochastic step and soft-killed step in `ch-local` |
| \(c\) | \(c_E>0\) in `ch-crossing` (the constant in its Gaussian energy majorant) |
| \(g_w(x)\) | Gaussian density of variance \(w\), unrelated to the angular eigenfunction \(g_E\) |
| \(L\) | \(m^{1/10000}\) in site estimates, distinct from the step norm |
| \(a\) | Barrier depth in units of \(\sqrt m\) in heat kernels |

Here is one prescription for the deliberately large common onset. Use \(\mathsf K\) of `ch-crossing` (1) throughout. Let
\[
 A=\min(1,p\sqrt v/8),\qquad U=8(1+P)(1+\sqrt v).
\]
Form \(H\) by adding the following positive numbers to \(10^8\).

* \(h,1/h,1/p,P,1/A,U,v,1/v,\mathsf K,1/c,1/b,(1-b_\sharp)^{-1},(1-q)^{-1},1/\gamma_\flat,1/\mathfrak c_h,\mathfrak c_h\).
* \(B,D,G,V,C_*,\mathfrak L,\mathfrak L_{\rm c},\upsilon_h,C_5,\mathfrak L_9,C_b,C_F,C_A,C_2,C_3,C_4,k_1,\widehat{\mathsf W}_{\rm c},\widehat{\mathsf C}_{\rm tr}\) of `ch-leads`, `ch-crossing`, `ch-local`, `ch-shear`.
* \(\int h\rho((h|a|-1)_+)(2+|a|)^{4}\,da\), and
\[
  (1+A^{-1}+U+1/v+v)^{20}
  \left[1+\sum_{j=1}^\infty(1+j)^8
  \exp\{-\pi^2 vj^2/(8U^2)\}\right].
\]
These convergent Gaussian sums/integrals can equally be majorised by integrals of polynomial times Gaussian. Including both \(\mathfrak c_h\) and its inverse is optional: their upper bounds follow from `ch-crossing` (3) by taking the limit. Set
\[
 \boxed{d_1(h,p,P)=2+\lceil H^{10^{12}}\rceil+
 d_0(h,1/2).} \tag{A}
\]
At \(d\ge d_1\) every site \(m\ge d-1\) has \(L\ge H^{10^8}\). This convention makes powers of constants inexpensive to verify. Below, for example, \(100 H^{1000}\le L^{1/100}\). Supremum norms of signed measures mean their full variation (no factor \(1/2\)). Bounds for angular endpoint densities are essential suprema.

## 3. Proofs

### 3.1. The discarded mass and the free local theorem

**Statement.** For \(r\ge H^{10000}\), \(|E|\le1\), the density of \(r\) free steps with respect to \(\pi_E(d\phi)\,dz\) satisfies
\[
 \sup_{\theta,\phi,z}|\sqrt r\,p_{r,E}(\theta,\phi,z)-g_{v_E}(z/\sqrt r)|
 \le H^{300}r^{-1/4},\qquad \delta/18\le v_E\le 2 H^{20}. \tag{1}
\]
The row variation distance from the independent terminal-angle Gaussian kernel is at most \(H^{400}r^{-1/8}\). Here \(v_E\) is the same-energy log-pressure curvature; \(v_0=v\).

⟨1⟩1. By `ch-local` (b), integrating the free density of the final displacement on \([-5\log n,5\log n]\) gives at most \(10C_b\log n/\sqrt m\). Since \(W_m\le e^{-|S_m|}\), outside that interval \(W_m\le n^{-5}\). This proves the probability counterexample in the summary, at every starting angle. The discarded weighted amount in units of `ch-shear` (2) is bounded by \(2M^2G n^{-5}\) for the first event and \(M^2G n^{-5}\) for the second using the bounds on the numerator there. We use only this weighted assertion.

⟨1⟩2. Here are explicit analytic perturbation estimates, including energy. On angular \(L^\infty\), at every \(|E|\le1\), write \(P=P_E\) for the angular marginal, \(P(t)\) for its twist by \(e^{t\log\mathsf L}\), and \(\Pi f=\pi_E(f)\mathbf1\). Six-step splitting in `v-bridge` (b) gives \(\|P^j-\Pi\|\le2(1-\delta)^{\lfloor j/6\rfloor}\) by coupling the angles at the first successful block. On the circles \(|z-1|=\delta/40\), \(|z|=1-\delta/20\), the resolvents cost at most \(1000/\delta\). Indeed, sum \(\Pi/(z-1)+\sum_{j\ge0}(P^j-\Pi)z^{-j-1}\) in groups of six using \((1-\delta)/(1-\delta/20)^6\le1-\delta/2\) and \((1-\delta/20)^{-6}<2\). The same bound holds outside the two disks. For \(|t|\le1/2\), the one-step integral and \(e^{|\log\mathsf L|}\le2+|a|\) give \(\|P(t)-P\|\le H^5|t|\) (use \(|u|e^{|u|/2}\le2e^{|u|}\), \(\mu_E\ge2\gamma_\flat\) and the eigenfunction ratio \(G\)).

For joint continuation near zero energy use the operator with integrand \(h\rho(E+ha)\mathsf L^{t-1}g_0(\theta')/[b g_0(\theta)]\), so its value at \((0,0)\) is \(P_0\). Its norm on the unit bidisk is at most \(e^{1/2}G b^{-1}\int h\rho((h|a|-1)_+)(2+|a|)^2da\le H^4\). The same bound holds as a kernel variation bound before projecting to angles. Cauchy's formula, or integration of the derivatives on the half disk, bounds the perturbation there by \(4H^4(|E|+|t|)\). With \(R=H^{-10}\), Neumann inversion on either perturbation disk of radius \(R\) (both variables in the joint case) costs at most \(2000/\delta\). The circle about 1 has rank-one spectral projection by continuity from zero and norm-continuity of that projection. The other circle gives a power remainder of norm at most \((2000/\delta)(1-\delta/20)^j\) by contour integration. In the single-variable case the projection changes by at most \(H^{10}|t|\), by the resolvent identity on the small circle. The log of the isolated eigenvalue has modulus at most 1 (its eigenvalue stays within \(\delta/40\) of 1).

⟨1⟩3. Near \((0,0)\) write \(l(E,t)\) for the joint log eigenvalue. The conditional angular transform at \(E\) differs from this transfer by conjugation and a scalar, so its log eigenvalue is \(l(E,t)-l(E,0)\). Indeed applying the joint projection at \(t=0\) to 1 gives \(1+e_E\) with \(\|e_E\|_\infty\le H^{10}|E|\) by the same contour identity. Multiplying by \(g_0\) and normalising to integral one yields the positive \(g_E\) for \(|E|\le R/4\). For real energies this argument gives, for \(|E|\le R/4\),
\[
 \|g_E/g_0-1\|_\infty+\|d\pi_E/d\pi_0-1\|_\infty+
 |\mathfrak Z_E/\mathfrak Z_0-1|+
 \sup_\theta\|P_E(\theta;d a)-P_0(\theta;d a)\|_{\rm var}
 \le H^{25}|E|. \tag{2}
\]
For the last bound factor the stochastic kernel into the joint kernel from step 2 and ratios of \(1+e_E\) and \(e^{-l(E,0)}\). For the others use the normalisation integral and \(d\pi_E\propto g_E(g_E\circ\mathcal C_{\rm s})\,d\mathfrak m\); each denominator involving \(1+e_E\) is at least \(3/4\). The single-variable log has zero first derivative by cylinder reversal, and curvature \(v_E\). Minorisation bounds \(r(P(i t)^6)\le1-\delta(1-|\operatorname{sinc} t|)\), so comparing quadratic terms gives \(v_E\ge\delta/18\). Cauchy's bound gives \(v_E\le2/R^2\) and a single-variable Taylor error at most \(2R^{-3}|t|^3\) for \(|t|\le R/2\). `v-pinned` identifies \(v_0\) with the Bessel curvature. The two-variable Cauchy coefficients and evenness of \(l(E,0)\) (`ch-plateau` (a)) give
\[
 |v_E-v|\le4R^{-3}|E|,\qquad
 |\log(\mu_E/b)+\kappa_h E^2/2|\le2 R^{-4}|E|^4 \quad(|E|\le R/4).
 \tag{3}
\]

⟨1⟩4. Fourier inversion with constants. Reserve six final steps for the small-frequency calculation. For fixed terminal angle their Fourier column (relative to \(\pi_E\)) has sup norm at most \(BG^2\) and changes by at most \(BG^2|t|\) from its value at zero for real Fourier argument \(t\), using `v-bridge` (b)'s exponentially weighted angular bound. The projection at zero sends this column to 1 by stationarity. Write \(T=t\sqrt r\). For \(|T|\le r^{1/32}\) the exponent error between \((r-6)\log\lambda_E(it)\) and \(-v_E T^2/2\) is at most \(2R^{-3}r^{-1/2}|T|^3+3v_E T^2/r<1\). Here \(\lambda_E\) denotes the stochastic eigenvalue. The two exponentials then differ by at most three times that bound. The leading Fourier eigenvalue has modulus at most one since the imaginary twist is dominated by the stochastic kernel. The small projection variation and the remainder from step 2 add at most \(2BG^2H^{10}|t|+2000BG^2\delta^{-1}(1-\delta/20)^{r-6}\). Integrating in \(T\) on this interval costs in total at most \(H^{50}r^{-1/4}\) (the cubic term integrates to at most \(12R^{-3}r^{-3/8}\)).

For completeness the remaining inversion bounds of `ch-local` (b), REPORT27 §6 step 2, are used with their frequency cutoffs intact. Before a final nine-step reserve use \(b_r=\lfloor(r-9)/6\rfloor\ge r/12\) independent flags. Fewer than \(\delta b_r/2\) successes cost \(e^{-\delta b_r/8}\), their actual joint density is at most \(G^2\mathfrak L_9 e^{-\delta b_r/8}\), and their Fourier angular density is at most \(BG^2e^{-\delta b_r/8}\). The complementary transform on \(|t|>1/2\) has integral bounded by \(\pi BG^2\operatorname{sinc}(1/2)^{\delta b_r/2-2}\), by the uniform displacement splits. At \(r^{1/32}<|T|\le \sqrt r/2\) the full transform is bounded by \(BG^2e^{-\delta T^2/84}\) using \(1-\operatorname{sinc}(t)\ge t^2/7\). The limiting Gaussian transform has that same envelope with 84 replaced by 36. For \(a=\delta/84\), \(u=r^{1/32}\), use \(\int_u^\infty e^{-aT^2}dT\le e^{-au^2}/(2au)\), \(e^{-x}\le 8!x^{-8}\), and \(\operatorname{sinc}(1/2)<e^{-1/30}\). All four tail costs including the \(\sqrt r\) on the unscaled bounds sum to at most \(H^{40}r^{-1/4}\). Invert the integrable good transform, subtract the bad transform only on the inner frequency interval, then add its bounded physical density. This proves (1), with room for \(1/(2\pi)\). Finally integrate the estimate (1) over \(|z|\le r^{1/2+1/16}\). The two outside probabilities cost at most \((B^{20}+3v_E^2)r^{-1/4}\) by the fourth moment of `ch-local` proof (b) and the Gaussian fourth moment. This proves the row-variation bound.

### 3.2. The middle killed kernel without division by an endpoint density

**Statement.** Suppose \(L=m^{1/10000}\ge H^{10^8}\), \(|E|\le L/\sqrt m\), \(k_m=\lfloor mL^{-10}\rfloor\), \(j=m-2k_m\). Write \(x_i=-y_i/\sqrt m\), \(t_m=j/m\). For all interface heights and almost all angular endpoints, the middle soft-killed density, multiplied by \(\sqrt m\), differs by at most \(L^{-18}\) from \(K_v(t_m;x_1,x_2)\). Here \(K_v\) is the Brownian heat kernel killed at zero, also killed at \(a\) if the discrete walk has the additional lower-height barrier \(-a\sqrt m\), \(A\le a\le U\). Both kernels use the same extra barrier. The Dirichlet kernel is extended by zero.

⟨1⟩1. Divide the middle path at its half (integer part), and each half into \(\lceil L^{200}\rceil\) blocks whose lengths differ by at most one. There are at most \(4L^{200}\) blocks, with lengths \(r_i\) between \(m/(10L^{200})\) and \(m/L^{200}\). All exceed \(H^{10000}\). For any fixed interval or half-line, keep only the tests that its mesh vertices belong to the domain. Replacing the first through penultimate transition one at a time by the Gaussian transition of variance \(v_E r_i\) with independent angle costs at most
\[
 4 L^{200} H^{400}(m/(10L^{200}))^{-1/8}
 C_b\sqrt{10 L^{200}}
\]
in the density multiplied by \(\sqrt m\). In fact every earlier factor including a restriction has row mass at most one, the difference at the replacement has the variation bound from §3.1, and the final exact block has density at most \(C_b/\sqrt{r_{\rm last}}\). Replacing the last transition costs at most \(\sqrt{10 L^{200}}H^{300}(m/(10L^{200}))^{-1/4}\) by (1). The total is below \(L^{-300}\). This argument applies to a translated or widened mesh domain and does not impose a compact restriction on the heights.

⟨1⟩2. Let \(w_0=L^{-20}\). The unnormalised joint density of paths for which some block has displacement from its start exceeding \(w_0\sqrt m\) in absolute value, including intermediate vertices, is at most \(100 C_b B^{20}L^{-200}w_0^{-4}/\sqrt m\) (use oscillation in a block, which costs a factor 16). For blocks of the first half, the other half supplies \(C_b/\sqrt{\lfloor j/2\rfloor}\le 2C_b/\sqrt m\); sum the estimates \(16B^{20}r_i^2/(w_0^4m^2)\) using \(\sum r_i^2\le m^2 L^{-200}\). For blocks of the last half apply the same oscillation bound under reversal from the terminal point, using cylinder reversal in `ch-local` (a). These are density inequalities before conditioning. The same proof for Brownian motion of variance \(v_E\) applies on continuous blocks: the fourth maximal moment from a block start is at most \((4/3)^4\,3v_E^2r_i^2\) by Doob's inequality, and the completing half has density at most \(2(2\pi v_E m)^{-1/2}\). The combined scaled exception is at most \(H^{100}L^{-120}\).

⟨1⟩3. On paths with all \(x=-y/\sqrt m\ge w_0\), the loss in the middle soft weights is at most \((m+1)e^{-2w_0\sqrt m}\) by \(1-e^{-u}\le u\). A path with some \(x<-w_0\) contributes at most \(\exp[-e^{2w_0\sqrt m}/2]\) times its free mass. The hard barrier \(x\le a\), if present, acts at every vertex. Thus, outside the exceptions of step 2, the middle density is between mesh densities on the domain with both boundaries moved inward by \(2w_0\) and outward by \(2w_0\), with additive scaled error bounded by
\[
 H^{101}L^{-120}+2C_b[(m+1)e^{-2w_0\sqrt m}+\exp(-e^{2w_0\sqrt m}/2)].
\]
Use step 1 on each mesh and step 2 on the Gaussian side to compare with the continuous Brownian domain shrunk or enlarged by \(3w_0\). Endpoint tests are included. For one barrier the joint density of paths staying above \(b_0\) is
\(\mathbf1_{\min(x,z)>b_0}[g_{v_E t_m}(x-z)-g_{v_E t_m}(x+z-2b_0)]\).
It is continuous through the endpoints, with global Lipschitz constant in \(b_0\) at most \(2/(v_E t_m)\) by differentiating the Gaussian. Reflection in space gives the same bound at the upper barrier. The density of the symmetric difference for two moved barriers is bounded by the sum of the two one-barrier strip densities (in either direction). The resulting scaled error from moving both walls is at most \(24w_0/v_E\), since \(t_m\ge1/2\). This estimate includes exterior endpoints.

⟨1⟩4. Replace \(v_E\) by \(v\). By (3), \(v_E\in[v/2,2v]\) and \(|v_E-v|\le4H^{30}L^{-4999}\). For the half-line, differentiation of either Gaussian gives \(|\partial_v g_{vt}(w)|\le 4(1+v^{-1})^2\) on this variance interval, \(t\in[1/2,1]\) (enlarging this bound by a factor 4 also suffices). For the interval use the Dirichlet sine series in `ch-local`, termwise differentiation bounded by \(\pi^2 A^{-3}\sum r^2\exp[-\pi^2 vr^2/(8U^2)]\). Thus the error from this replacement is at most \(100H^{34}L^{-4999}\). Combining steps 1–4, \(m=L^{10000}\) and \(L\ge H^{10^8}\) give the asserted \(L^{-18}\) bound.

### 3.3. Short arcs, energy dependence and marked endpoint tests

**Statement.** For \(m,L,E\) as in §3.2, let the tests be the two physical tests of `ch-plateau` (4), or the two open tests \(t/(g_E\circ\mathcal C_{\rm s}),t/g_E\). Write \(f_{10},f_{20}\) for the corresponding zero-energy tests, and \(P_1=\langle f_{10},\mathfrak H\rangle_{\Upsilon_0}\), \(P_2=\langle\mathcal C_{\rm s}\mathfrak H,f_{20}\rangle_{\Upsilon_0}\). For a minimum-barrier insertion or the unrestricted kernel one has
\[
 \left|m^{3/2}\langle f_{1E},(Q_E^m;\text{barrier}) f_{2E}\rangle
       -c_a P_1P_2\right|\le L^{-3/2}.                         \tag{4}
\]
Here \(c_a=c_\infty F(a/\sqrt v)\), and \(a=\infty\) denotes the uncut case. For a range insertion \( \operatorname{rg}_m\le a\sqrt m\), the same bound with \(2L^{-3/2}\) holds when \(2A\le a\le U/2\).

⟨1⟩1. A useful treatment of the leads works simultaneously at the slightly moved real energy and at the small positive width. Set \(N=\lceil L^{50}\rceil\). For a column at either specified energy and width, `ch-leads` (d) and Markov bound the probability of a finite-to-infinite difference greater than \(L^{-200}\) by \(H^2 L^{50}q^{(N-1)/2}\). A column of either length has norm exceeding \(L^{100}\) with probability at most \(\upsilon_h L^{-50}\) by `ch-leads` (c). On the good event the squared-norm difference is at most \(2L^{-100}\), and shifts differ by at most \(h L^{-200}\). Thus substituting a finite real lead in the test divided by \(t/g_E\) costs at most \(10H^3L^{-50}\) in supremum, using the bounded derivative of \(\rho\) and \(\sup_{z\ge0}2z e^{-(1+2\beta)z}\le2/e\). Here and below \(q^{(N-1)/2}\le\exp[-(1-q)L^{50}/4]\); the inequality \(e^{-s}\le j!s^{-j}\) with \(j=10\) suffices for these substitutions. For the finite real lead at \(E\), shift each of its \(N\) Gaussian potentials by \(-E\) so its resolvent at energy zero is exactly the required one. The joint Gaussian densities differ in \(L^1\) by at most \(N|E|\), by telescoping the product and \(\|\rho'\|_1<1\). The external \(E\) in the final Gaussian costs \(M|E|\). Together with (2) and the finite-to-infinite error at both energies, this gives
\[
 |f_{iE}|\le Gt,\qquad
 \|(f_{iE}-f_{i0})/t\|_\infty\le 100H^{28}L^{-50}.              \tag{5}
\]
For the open tests only (2) is needed. The inequality for the swapped test follows by changing the angle and taking the same supremum.

⟨1⟩2. For later use, if \(0<\eta\le L^{-1000}\), compare the two finite columns at \(E,E+i\eta\). The probability of a finite pole within \(L^{-120}\) of \(E\) is at most \(2MN L^{-120}\): condition on the other potentials, integrate the diagonal spectral density over this interval by the diagonal Schur formula (a Poisson convolution bounded by \(M\)), take the zero-width limit, then sum the \(N\) diagonal spectral masses. Off this event the resolvent identity bounds the column difference by \(h\eta L^{240}\). For each pair of leads drop the four finite/infinite comparisons and the norm exceptions of step 1 at both widths. Their total exceptional probability including the two pole events is at most \(50H^3 L^{-50}\). On the complement, each infinite squared-norm difference is at most \(4L^{-100}+2h\eta L^{340}\le L^{-90}\). These events are independent of the interior trajectory under the integral with fixed initial uniform angle. The tested real norms squared are at most \(L^{200}\le n^{16}\).

⟨1⟩3. The unrestricted short-arc terminal first moments (with \((-y)_+\)) at lengths \(k_m\) differ from \(P_i\) by at most \(L^{-20}\). To verify this first compare lengths \(k_m\) and \(N\) at the same energy with the same test. In the first moment replace \((-y)_+\) by \((-y-\mathsf k_E)_+\) at cost at most \(G\widehat{\mathsf W}_{\rm c} C_A/\sqrt{N+1}\) at either length, using `ch-local` (c). The telescoping Green series from `ch-local` (a), with the hatted constants, bounds the remaining difference by \(2G\widehat{\mathsf C}_{\rm tr}G^2 D/\sqrt{N-2}\), since \(N-2\ge2D\). The same procedure at zero compares length \(N\) to \(P_i\) by this bound plus the single corrector cost. It remains to compare two length-\(N\) uncorrected terminal moments. Cap \((-y)_+\) at \(L^{100}\). For either energy the removed moment is at most
\[
 L^{-100}G[2C_2\sqrt{N+1}+2\widehat{\mathsf W}_{\rm c}^2\sqrt{\pi/2}]
\]
by `ch-local` (c). Compare the initial tests using (5) *before capping*, costing \(100H^{28}L^{-50} C_F\) by the same node. The remaining initial stationary density and the \(N\) marked steps differ by full variation at most \(G\sqrt{\pi/2}(N+1)H^{25}|E|\) by (2), telescoping stochastic kernels, with the two killings contractions. The cap multiplies this last cost by \(L^{100}\); it is below \(L^{-4000}\). All the stated costs sum to less than \(L^{-20}\). Under reversal the stationary densities and kernels are the swapped ones of `ch-local` (a), so applying this calculation to the swapped right test gives precisely \(P_2\).

⟨1⟩4. Disintegrate at the two interfaces of §3.2 with end measures \(\nu_L,\nu_R\) of length \(k_m\), restricted by the lower-height barrier if present. Replacing the middle scaled density by \(K_v\) costs at most \(mL^{-18}G^2C_A^2/(k_m+1)\le G^2 C_A^2 L^{-8}\) after normalisation by \(m^{3/2}\). This uses the uniform *absolute* middle estimate, so there is no cutoff of the near-zero endpoint density. Write the Brownian term as an integral of \(K_v(t_m;x,z)/(xz)\) against the two terminal measures weighted by \((-y)_+\). When either argument is nonpositive the kernel is zero; the quotient there can be set to zero. At positive \(x,z\) it is bounded by \(2/(v t_m\sqrt{2\pi v t_m})\) by the half-line reflection formula and domain inclusion. Removing a barrier on either end arc costs at most \(GC_3\sqrt{k_m+1}/(A\sqrt m)\) in weighted mass by `ch-local` (c). The weighted mass outside \(0<x\le L^{-1}\) in the positive quadrant is at most
\[
 \frac{GL}{\sqrt m}\big[2 C_2\sqrt{k_m+1}
        +2\widehat{\mathsf W}_{\rm c}^2\sqrt{\pi/2}\big]\le10H^4 L^{-4}.
\]
The other weighted measure has mass at most \(GC_F\) in each of these comparisons.

⟨1⟩5. For \(0<x,z\le L^{-1}\), the quotient differs from \(c_a\) by at most \(100H^4(L^{-2}+L^{-10})\). For the half-line write the quotient as
\[
 \frac{2g_{vt_m}(x-z)}{vt_m}\int_0^1 e^{-2xz u/(vt_m)}du.
\]
Use \(1-e^{-w}\le w\) and \(|1-t_m|\le2L^{-10}\). For a finite interval divide each sine by its argument in the sine series of `ch-local` (7). The factors differ from 1 by at most \((r\pi x/a)^2/6\) and \((r\pi z/a)^2/6\); both have modulus at most 1. Differentiating the exponential in time costs \(r^2\pi^2v/(2a^2)\). The sum of the resulting coefficients is below \(100H^2\) by the Gaussian sum in §2. Multiplying by the two bounded weighted masses, adding the removed mass times the bound on the quotient and the error of step 4, and replacing the two first moments by step 3 proves (4): each product of constants in these five operations is below \(1000H^{12}\), and \(10^4H^{12}L^{-2}<L^{-3/2}\).

⟨1⟩6. To replace the minimum barrier by a range condition use `ch-local` (e) with unscaled cutoff \(w=10\log m\) for the maximum \(y\). With the test bounds (5) the scaled cost is at most \(G^2m^{3/2}[\exp(-w)+(m+1)\sqrt{\pi/2}\exp(-e^{2w}/2)]\), below \(L^{-5}\). On the retained paths the minimum-barrier tests with depths \(a\pm w/\sqrt m\) sandwich the range test. On \([A,U]\), \(|dc_a/da|\le100 H^2\) by differentiation of the same exponential series in `ch-local` (7), with the extra prefactor derivative \(3/a\). With \(P_i\le GC_F\), the additional cost from this displacement is below \(L^{-5}\). This proves the claimed range inequality.

### 3.4. Landing densities and the two shear thresholds

**Statement.** Put \(D_*=4\pi h\mathfrak Z_0 c_\infty\mathfrak P_h^2\), \(z_m=\log(1/\eta)/(s_h\sqrt m)\). For \(d\ge d_1\), \(d\le n\le d+L_d\), \(\xi\in[p,P]\), \(\eta=(h/2)e^{-\xi s_h\sqrt d}\), \(|E|\le L/\sqrt m\), write \(D_m^\bullet=m^{3/2}p_n^\bullet/\mu_E^m\) (use a superscript \(*\) for the plateau). In this subsection \(D_m^\bullet\) is a density, distinct from the range. Then
\[
 |D_m^*-D_*|\le L^{-5/4},\qquad
 |D_m^{\rm A}-D_*F(z_m)|\le L^{-1}.                           \tag{6}
\]

⟨1⟩1. By `ch-plateau` (4), (2) above, and \(G^{-2}\le\mathfrak Z_E\le G^2\), (4) and its range version give error at most \(L^{-5/4}\) for the physical scaled density, both uncut and at cutoff \(a\sqrt m\) (in the latter case its main term is \(D_* F(a/\sqrt v)\)). The same calculation for the open comparison uses `ch-local`, proof of (e), \(\mathcal O_m(X)=2\mathfrak Z_E\langle t/(g_E\circ\mathcal C_{\rm s}),(Q_E^m;X)t/g_E\rangle\). Its main term after multiplication by \(m^{3/2}\) is \(D_{\rm op} F(a/\sqrt v)\) with \(D_{\rm op}=2\mathfrak Z_0 c_\infty P_1P_2\) taken with the open tests. Both \(D_*,D_{\rm op}\le100H^{10}\), by the first moment bound of §3.3 and the formula for \(c_\infty\). The two coefficients cannot be identified. The physical tests are bounded by \(M\) times the open tests, so \(D_*\le 2\pi hM^2 D_{\rm op}=hD_{\rm op}\). At the benchmark \(h<1\) this gives strict separation since \(D_*>0\). In particular `ch-profile` proof of (a), step ⟨2⟩3, should use the open coefficient in estimating the intervening band.

⟨1⟩2. Take
\[
 2H_\pm=\log(1/\eta)\ \pm 300\log(n+2),\qquad
 z_\pm=2H_\pm/(s_h\sqrt m).
\]
Our onset gives \(\eta\le L^{-1000}\) and \(2A\le H_\pm/\sqrt m\le U/2\): indeed \(p\sqrt v\le \xi s_h/2\le P\sqrt v\), \(|\sqrt{d/m}-1|\le2(L_d+1)/d\), and \((300\log(n+2)+|\log(2/h)|)/\sqrt m\le L^{-4000}\) from \(m=L^{10000}\). On \(\operatorname{rg}_m\le H_-\), the \(\Delta\) of `ch-shear` (c) is at most \(1000(2+h+1/h+\mathsf K)^{10}(n+2)^{-100}\). Use \(\epsilon'=L^{-40}\) there. With §3.3 step 2, the bad leads cost at most \(50H^3L^{-50}\) times the conditional open bound \(4\pi h M^2D\) in scaled units, since both multipliers are dominated by \(2M^2 W_m\). Bad angular/coefficient sets cost at most \(4\pi h M^2 G C_5 n^{-11}m^{3/2}\). The good comparison costs at most \(100\pi h M^2 D(\epsilon'+\sqrt\Delta)\). The sum is below \(L^{-35}\).

⟨1⟩3. Above \(H_+\), `ch-shear` (d) bounds the retained scaled contribution by
\[
 2\pi hM^2G\,48\pi hG(hM)^3(2\gamma_\flat)^{-3}
  m^{3/2} n^{45}(2+n^{12})^6\log(2+n^{12})(n+2)^{-300}.
\]
Together with the discarded weighted costs of §3.1 step 1 and the angular cost in step 2 this is below \(L^{-35}\): use \((2+n^{12})^6\le64n^{72}\) for \(n\ge2\) and \(\log(2+n^{12})\le13\log n\). In the band use \(2\pi h M^2 m^{3/2}\mathcal O_m(H_-<\operatorname{rg}_m\le H_+)\). By step 1 it is bounded by \(2\pi hM^2[D_{\rm op}(F(z_+)-F(z_-))+2L^{-5/4}]\). These comparisons give a lower bracket \(D_*F(z_-)-L^{-5/4}-L^{-35}\), and an upper bracket \(D_*F(z_+)+L^{-5/4}+2L^{-35}\) plus that open band cost. In this application \(\sup |(d/da)F(a/\sqrt v)|\le100H^2/c_\infty\) by §3.3 step 6. The band width in \(a\) is \(300\log(n+2)/\sqrt m\); multiplying by this derivative and all prefactors costs below \(L^{-4}\). Summing proves (6).

### 3.5. Energy and excess landing sums

**Statement.** The plateau and Abel errors in summary 2 are at most \(L_d^{-1/2}\) from (A). One may in particular use the bracket
\[
 F(\xi-\Delta_d)-L_d^{-1/2}\le Q_d^{\rm A}(\eta)/Q_d(\infty)
 \le F(\xi+\Delta_d)+L_d^{-1/2},\qquad
 \Delta_d=\frac{300\log(2d+4)+|\log(2/h)|}{s_h\sqrt{d-1}}
                 +2(P+1)(L_d+1)/d .                             \tag{7}
\]
The two arguments also enclose every \(z_-,z_+\) in the preceding site comparison. We give the stronger unshifted absolute estimate.

⟨1⟩1. Divide the total by \(b^{d-1}d^{-2}\). On \(|E|\le\mathsf K\) both widths are bounded per landing by \(V\mu_E^m n^{-3/2}\) (`ch-crossing`, or its proof from \(2\pi hM^2 W_m\) at either width, an algebraic domination valid throughout this compact band). Since \(\mu_E/b\le e^{-cE^2}\), the omitted landings \(n>d+L_d\) and the omitted central-band energies \(|E|\sqrt m>L\) together cost at most
\[
 \frac{8V\sqrt{2\pi/c}}{1-b}\,[b^{\lfloor L_d\rfloor}+e^{-c L_d^2/2}]
   <L_d^{-5}.
\]
Use \(d/m\le2\), then \(b\le b_\sharp\) and \(e^{-s}\le10!s^{-10}\). On \(\mathsf K<|E|\le d\), the absolute tail is at most \(4\pi hM^2 d(\gamma_\flat/2)^{d-3}/(1-\gamma_\flat/2)\). On \(|E|>d\), the absolute costs are respectively \(2e^{-(d-4h)^2/2}\) and \(2d(C_*^2/d)^d/(\pi\eta)\) by `v-marks` proof (f), with the replacements of `ch-crossing` (c). For clarity, after scaling, the first is at most \(100H^5 d^3 4^{-d+3}\) for the intermediate band, using \(2\gamma_\flat\le b\). Each outer band costs at most \(100H^4 d^3 2^{-d}\) since \(d\ge8h\), \(d/8\ge\log(4/b)\), \(C_*^2/(db)\le1/4\) and \(1/\eta\le(2/h)e^{P s_h\sqrt d}\le (2/h)2^d\), all from (A). Their sum is below \(L_d^{-5}\).

⟨1⟩2. Change variables to \(x=E\sqrt m\). In the retained region (3) bounds the error in \(m\log(\mu_E/b)+\kappa_h x^2/2\) by \(2H^{40}L^4/m<L^{-9000}\). Thus the ratio of the two exponential weights differs from 1 by at most \(2L^{-9000}\). The per-site scaled-energy errors from (6) integrate against \(e^{-cx^2}\), of integral \(\sqrt{\pi/c}\). In the Abel main term replace \(F(z_m)\) by \(F(\xi)\), costing at most \(L^{-4}\) before integration since \(|z_m-\xi|\le 2P(L_d+1)/d+|\log(2/h)|/(s_h\sqrt m)\) and the derivative bound of §3.4 applies. For either main term extend the \(x\) integral to the real line with cost at most \(100H^{10}\sqrt{2\pi/c}\,e^{-cL^2/2}\), as \(\kappa_h\ge2c\). Each such site is weighted by \(b^{n-d}(d/m)^2\); the latter square differs from 1 by at most \(10(L_d+1)/d\) at these landings, by \(|d-m|\le L_d+1,\ m\ge d-1\). Extend the resulting geometric series, paying \(D_*\sqrt{2\pi/\kappa_h}\,b^{\lfloor L_d\rfloor}/(1-b)\). The uncensored mass is \(D_*\sqrt{2\pi/\kappa_h}/(1-b)=\mathfrak c_h\) by `ch-plateau` (6), and the Abel main term multiplies this by \(F(\xi)\).

⟨1⟩3. In the units of step 1 the absolute error for each total is bounded by \(1000H^{20} L_d^{-1}\), by the preceding estimates and \(\sum b^{n-d}\le (1-b_\sharp)^{-1}\). The plateau therefore exceeds \(\mathfrak c_h/2\) in these units. Division costs at most \(4000H^{20}/\mathfrak c_h\) times \(L_d^{-1}\) in the fraction. This proves summary 2 and (7); the constants fit \(L_d^{1/2}\) by (A). In particular the factor removed from the physical exponent grows only logarithmically in the range comparison. Its large coefficient and the error in (4) preclude identification of a centring constant.

### 3.6. An effective Tauberian estimate and first crossings

**Statement.** Use (A) with interval \([p/2,2P]\) to bound the ordinary error on \([p,P]\). Let \(N=\lfloor\log L_d/(8\log3)\rfloor\). Then the error is at most \(100N^{-1/4}\).

⟨1⟩1. At \(T=e^{\xi s_h\sqrt d}/J\), push the measure \(e^{-x}Q_d(Tx)\,dx/Q_d(\infty)\) to \([0,1]\) by \(y=e^{-x}\), obtaining \(\nu\). Its moment of degree \(k\) is the Abel fraction at multiplier \(u=k+1\) divided by \(k+1\), by the change of variables in `u-riccati` (c). The target measure \(F(\xi)\,dy\) has moment \(F(\xi)/(k+1)\). For \(0\le k\le N\) the effective \(\xi'=\xi-\log(k+1)/(s_h\sqrt d)\) belongs to the enlarged compact and \(|F(\xi')-F(\xi)|\le L_d^{-1/2}\), by the derivative estimate of §3.4 (including the factor \(\sqrt v\) for differentiation in \(\xi\)). Hence each moment discrepancy is at most \(2L_d^{-1/2}\), and the mass of \(\nu\) is at most 2. This takes a growing, explicitly bounded set of positive Laplace arguments.

⟨1⟩2. The ordinary fraction is the integral of \(\mathbf1_{[a,1]}(y)/y\) against \(\nu\), \(a=e^{-1}\). Put \(w=N^{-1/4}\); (A) gives \(w<a/2\). Bound this test above by the linear ramp increasing from 0 to 1 on \([a-w,a]\), constant outside, times \(1/\max(y,a/2)\). Bound it below using the ramp on \([a,a+w]\) times that same factor. Each integral differs from the target test integral against \(F(\xi)\,dy\) by at most \(2e w\). Both ramps times the factor are bounded by \(2e\) and Lipschitz with constant \(2e/w+4e^2\). Their degree-\(N\) Bernstein polynomials approximate them in sup norm to within this Lipschitz constant divided by \(2\sqrt N\), by writing the polynomial as an expectation at a binomial sample fraction and using its variance \(\le1/(4N)\). Expanding the Bernstein basis in monomials costs at most \(2e\sum_j\binom Nj 2^{N-j}=2e\,3^N\) in coefficient norm. For either bounding integral the total error is at most
\[
 2ew+\frac{3(2e/w+4e^2)}{2\sqrt N}+4e\,3^N L_d^{-1/2}
 \le100N^{-1/4}.
\]
The reference integral is \(F(\xi)\int_a^1dy/y=F(\xi)\). No monotonicity of the ordinary fraction has entered.

⟨1⟩3. For an interval of fractions \(0<f_0\le f\le f_1<1\), take \(\epsilon=\min(f_0,1-f_1)/(100e)\) in `ch-crossing` (1),(2). Let \(d_{\rm cross},c_{\rm cross},C_{\rm cross}\) be its common onset and constants at this \(\epsilon\). Choose, for example,
\[
 p=\tfrac12\min(c_{\rm cross}/s_h,F^{-1}(f_0)),\quad
 P=2\max((C_{\rm cross}+1)/s_h,F^{-1}(f_1)).
\]
For \(d\ge\max(d_{\rm cross},d_1(h,p/2,2P))\) both the first crossing coordinate and the target quantile are in \([p,P]\). The first crossing takes the value \(f\) by continuity. There is a closed-form lower bound
\[
 q_{p,P}=\min\{8e^{-2P^2},\
 \sqrt{2\pi}\,\pi^2(\pi^2-3)P^{-4}e^{-\pi^2/(2p^2)}\}
 \le\inf_{p\le z\le P}F'(z).                                  \tag{Q}
\]
For \(z\ge1\) differentiate the original Gaussian series: the \(j\ge1\) paired terms have derivative \(8 j^2z(4j^2z^2-3)e^{-2j^2z^2}\). For \(z\le1\) differentiate the reciprocal series from `ch-local` (7); each term is positive with factor \((r^2\pi^2/z^2-3)\), and its \(r=1\) term gives the second entry of (Q). Absolute uniform convergence of the derivative series on compact positive intervals follows by a Gaussian times polynomial majorant. The mean-value theorem bounds the scaled quantile error by \(100N^{-1/4}/q_{p,P}\).

### 3.7. Dependence on disorder

**Statement.** The above onsets are locally bounded in \(h>0\). For the six-step constants evaluated at the smaller fixed compact \(\mathsf K=1\),
\[
 \lim_{h\downarrow0} h^{70000}\log\mathsf D
 =10^{600}\left(6400\int_0^\infty x^{34}e^{-((x-1)_+)^2/2}\,dx\right)^{2000}. \tag{8}
\]

⟨1⟩1. On a given compact \(h_-\le h\le h_+\), \(h_->0\), the elementary constants, shell sums and Gaussian integrals are locally bounded with their positive elementary denominators bounded away from zero. For shell variables \(j\) use the lower \(h_-\) in the tail exponent and the compact maximum of the elementary cutoff \(\mathsf K\). For the remaining spectral denominators, the closed norm bounds below (1) give \(v_h\ge1/(18B)\) and \(v_h\le2R^{-2}\) with \(R\) as in §3.1, where only the one-step integral and \(B,G,\gamma_\flat\) enter that contour radius. Explicitly one may use \(R=(10^8+B+G+\gamma_\flat^{-1}+\int h\rho((h|a|-1)_+)(2+|a|)^4 da)^{-10}\) in the single-energy proof of (1). Thus \(v,1/v\) are locally bounded independently of the aggregate constant \(H\). Also \(b\ge2\gamma_\flat\), \(1-b\ge1-b_\sharp\). To see local boundedness of \(1/c\), the self-adjoint operator \(\mathcal B=\mathcal N\mathcal I\mathcal N\) of `u-transfer` varies in norm: its Gaussian multiplier \(\exp[-k^2/(4h^2)]\) has locally uniformly bounded \(h\) derivative by taking the supremum of \(k^2e^{-k^2/(4h_+^2)}/(2h_-^3)\). The simple isolated eigenvalue and its projection then vary continuously by the contour resolvent identity. Locally choose the positive unit \(\varphi_h\) continuously by projecting the eigenvector at the central parameter, taking positive overlap and normalising. Both \(m_*\) and the Fourier integral in `ch-crossing` (b) are continuous, the latter by \(L^2\) continuity and dominated convergence for its moving indicator on a bounded frequency interval. Their combination \(c\) is strictly positive by that node. Finally its (3) bounds \(\mathfrak c_h\) and its inverse locally by taking \(d\to\infty\). This establishes compact uniformity of the rates with the pointwise explicit prescription (A). For a stable compact of fractions the confinement constants and (Q) are locally bounded in the required directions by the same reasoning.

⟨1⟩2. In `v-bridge` (1), at \(\mathsf K=1\), multiply the shell sum defining \(\mathsf U\) by \(h^{35}\). It becomes a Riemann sum in \(x=hj\) of mesh \(h\), with polynomial \(100(1+h)^6(2x+2h)^6(x+2h)^{28}\) multiplying \(\exp[-((x-h-1)_+)^2/2]\). For \(0<h\le1\) the step-function integrands on \([h(j-1),hj)\) are bounded by \(10^8(3+x)^{34}\exp[-((x-2)_+)^2/2]\), which is integrable. The limit is the integral in (8) times 6400. Since \(1/a_*=10^{20}(h\rho(1+200h))^{-6}\) has order \(h^{-6}\), the \(\mathsf U\) term dominates the bracket in \(\mathsf B\), proving (8) from \(\log\mathsf D=\mathsf B^{100}\). For \(h\to\infty\) the exact same formula for \(1/a_*\) gives the exponential deterioration in the summary, since \(h\rho(1+200h)<1\). The actual campaign cutoff satisfies \(\mathsf K\ge1\), which can only worsen these bounds. These facts locate a loss in the proof. In the opposite window \(d\le\ell^{1/1000}\), \(h\le\exp[-\exp(10000)]\), `u-strong` (b) already gives the same ordinary limiting function when using \(s_h\sqrt d\), since `v-curvature` (3) gives \(s_h/\ell\to 2/\sqrt3\). Our compact theorem and that result leave a gap between the two simultaneous limits.

⟨1⟩3. At the actual cutoff of `ch-crossing`, one can price the larger loss as well:
\[
 \log\log D\sim6000\mathsf K^2,\qquad
 \mathsf K\sim 2^{17}h(1+h)\gamma_\flat^{-4}
 \quad(h\downarrow0\ \text{or}\ h\to\infty).
\]
Indeed \(u_*=\gamma_\flat^4/[2^{16}(1+h)]\) there. In \(\mathsf K=1+2h/u_*+2\sqrt{2\log(128\sqrt{2(1+h)/u_*}/\gamma_\flat^2)}\), the logarithmic square root is lower order at each end, by \(\gamma_\flat=hM e^{-(1+h)^2/2}/2\) eventually. Thus \(\mathsf K/(1+h)\to\infty\). The shell sum contributes only a polynomial in \(1+h+h^{-1}+\mathsf K\): split at \(j=4+4(\mathsf K+1)/h\), majorise the terms below by \(10^8(1+h)^6(j+2)^{34}\) and those above by that expression times \(e^{-h^2j^2/32}\). For the latter one can use \(e^{-x}\le18!x^{-18}\) to sum \(j^{-2}\) with factor \(10^8(1+h)^6 3^{34}18!32^{18} h^{-36}\). Hence \(\log\mathsf U=o(\mathsf K^2)\); the dominating term in \(\log(1/a_*)\) is \(3\mathsf K^2\). Taking the two logarithms of \(D\) proves the equivalents. In particular with \(g_*=\rho(1)/2\),
\[
 \lim_{h\downarrow0} h^6\log\log D=6000(2^{17}g_*^{-4})^2.
\]

### 3.8. A certified scale at \(h=1000/2309\)

**Statement (computer-assisted).** With the Bessel normalisation of `v-curvature`,
\[
 0.4281320<v_h<0.4281340,\qquad
 1.308636<s_h<1.308644.                                         \tag{9}
\]
In particular the six-significant-digit rounding of \(s_h\) is \(1.30864\). The interval computation and exact rational stencil checks are in `scratch34/certify.py`. The infinite-matrix reduction and all truncation errors are as follows.

⟨1⟩1. Write \(z=h^2\in(0.18,0.19)\), \(a=z/2\), \(q'=t/2\), and \(\Gamma=\Gamma(t)\) as in `v-curvature` (1). In this subsection \(t\) is the complex *tilt*, and \(a,q'\) are local Bessel parameters. Eliminate all positive indices via the scalar function
\[
 R_*(\lambda,t)=\Gamma_{00}-\lambda+
          \Gamma_{0,+}(\lambda I-\Gamma_{+,+})^{-1}\Gamma_{+,0}.
\]
It is even in \(t\) by transposition. At \(t=0,\ 2.2\le\lambda\le2.5\), its derivative in \(\lambda\) is at most \(-1\), by symmetry and the resolvent derivative. Any zero there is the simple largest eigenvalue: the lower block has norm below \(0.2\) by step 2, and any larger eigenvalue would also solve this strictly decreasing scalar equation. The analytic eigenvalue branch \(\Lambda(t)\) satisfies \(R_*(\Lambda(t),t)=0\), hence
\[
 v_h=-R_{*,tt}(\Lambda_0,0)/[\Lambda_0 R_{*,\lambda}(\Lambda_0,0)] .
\]
This implicit differentiation retains the eigenvector response in the skew first-order tilt.

⟨1⟩2. Uniform bounds for \(|t|\le1/5\). Put \(c_k=2^{k-1}\Gamma_{\rm Eu}(k)/\sqrt{(2k)!}\) for integer \(k\ge1\), \(b_i'=z^{2i}/(2i)!\), using \(\Gamma_{\rm Eu}\) for the Euler gamma function. Define
\[
 U_x=\Gamma_{\rm Eu}(x)^{-1}\int_0^\infty u^{x-1}e^{-u-a^2/u}du
 \quad(x>0).
\]
The two-sided exponential integral for the Bessel function (substitute \(u=a e^y\) in the symmetrised \(\cosh\) integral) gives
\[
 z^k K_{k+s}(z)=2^{k-1}a^{-s}\Gamma_{\rm Eu}(k+s)U_{k+s}
 \quad(k+s>0,\ s\text{ real}).                                  \tag{10}
\]
For complex order the modulus is bounded by the same integral at its real part. The integral formula was checked at the level of the displayed formula in [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9). For \(|s|\le1/10\), the gamma ratio is at most \(k^s\) for \(s\ge0\) by Jensen under the shape-\(k\) gamma density. For \(s<0\), it is at most \(\Gamma_{\rm Eu}(1+s)\le1/(1+s)+e^{-1}<2\), by the recurrence and splitting the defining integral at 1. Thus either off-diagonal entry with indices \(i,i+k\) has modulus at most \(4b_i' c_k k^{1/10}\), using \((2i+2k)!\ge(2i)!(2k)!\). The diagonal is bounded by \(4b_i'\): in the Bessel integral bound \(\cosh(sy)\le e^{y/10}\), split at \(y_0=\log(1/a)<2.5\), and bound the two integrals by \(e^{1/4}(2.5+e^{-1}/0.9)<4\) using \(e^{y-y_0}\ge1+y-y_0\) after the split.

The estimate \(c_k^2\le1/(2k^{3/2})\) follows from the central binomial bound in `v-curvature` proof (b). A one-sided coupling from a fixed minimal index has squared sum at most \(8(1+1/0.3)(b_i')^2<36(b_i')^2\). The block on indices \(\ge s\) has norm at most \(\sqrt{88\sum_{i\ge s}(b_i')^2}<10 b_s'\), since \(b_{i+1}'/b_i'\le0.19^2/2<0.019\). In particular \(\|\Gamma_{+,+}\|<0.2\), \(\|\Gamma\|<10\), and the couplings between 0 and the positive block cost at most 6 each. For fixed real \(\lambda\in[2.2,2.5]\) and \(|t|\le1/5\), \(|R_*|<40\). For \(t=0\) and complex \(\lambda\) within \(1/2\) of this real interval the same bound follows from \(4+3+36/(1.7-0.2)<40\).

⟨1⟩3. First eliminate just indices \(J=\{9,10,\ldots\}\), writing \(I=\{0,\ldots,8\}\). For real \(\lambda\in[2.2,2.5]\) replace the resulting nine-dimensional matrix by
\[
 B_9=\Gamma_{II}+\lambda^{-1}\Gamma_{IJ}\Gamma_{JI}.
\]
The matrix error has norm at most \(100(10b'_9)/[2.2(2.2-10b'_9)]<10^{-24}\) by the resolvent identity. In the exact effective matrix and in \(B_9\), the block on \(I\setminus\{0\}\) has norm at most \(0.2+0.2^2/(2.2-0.2)<0.23\), using the bounds on the full positive block also for its subblocks. The two couplings to zero are at most \(6+6(0.2)/(2.2-0.2)<7\). Eliminate \(I\setminus\{0\}\) in \(B_9\) by an eight-dimensional solve. The resulting scalar differs from \(R_*\) by at most \(10^{-24}(1+7/(2.2-0.23))^2<10^{-22}\): telescope both couplings and the inverse with the resolvent identity. Exact elimination in stages agrees with the full elimination by solving the two block equations successively.

⟨1⟩4. Absolute tails of the Gram matrix \(G_{ij}=\sum_{k\ge9}\Gamma_{ik}\Gamma_{kj}\). Put \(d_i'=(z^2/2)^i/\sqrt{(2i)!}\). For real \(t\), (10) gives the summand as \(d_i'd_j' c_k^2\) times
\[
 \frac{\Gamma_{\rm Eu}(k-i-q')\Gamma_{\rm Eu}(k-j+q')}
      {\Gamma_{\rm Eu}(k)^2}\ U_{k-i-q'}U_{k-j+q'}.              \tag{11}
\]
In particular all summands have the same sign. At \(k\ge4096\) the following three enclosures suffice. For \(i+j=0\) the factor (11) is \(1+(q'^2-2a^2)/k\) with absolute error at most \(10/k^2\). For \(i+j=1\) it is \(1/k\) with absolute error at most \(10/k^2\). For \(i+j\ge2\) it lies between zero and \(2/(k-10)^{i+j}\).

To verify these bounds, the unshifted gamma product \(V_k=\Gamma_{\rm Eu}(k-q')\Gamma_{\rm Eu}(k+q')/\Gamma_{\rm Eu}(k)^2\) equals \(\prod_{\ell=k}^\infty(1-q'^2/\ell^2)^{-1}\), by the gamma recurrence and the limit \(V_k\to1\) from Stirling's formula. Since \(\sum_{\ell\ge k}\ell^{-2}\in[1/k,1/k+1/k^2]\) and \(0\le-\log(1-x)-x\le x^2\) for \(x\le1/2\), \(|\log V_k-q'^2/k|\le(q'^2+2q'^4)/k^2\). Exponentiating gives \(|V_k-1-q'^2/k|\le1/k^2\) here. Shifting the gamma arguments down introduces \(i+j\) reciprocal factors, each between \(1/k\) and \(1/(k-10)\) (each subtracted integer is at least 1). The two \(U\)'s lie in \([0,1]\); for \(x>2\),
\[
 0\le U_x-1+a^2/(x-1)\le a^4/[2(x-1)(x-2)]
\]
by integrating \(1-w\le e^{-w}\le1-w+w^2/2\). For \(x=k\pm q'\) the absolute difference from \(1-a^2/k\) is therefore below \(1/k^2\). For a single downward gamma shift, both \(U\)'s are at least \(1-2a^2/k\) and the one reciprocal factor differs from \(1/k\) by at most \(2/k^2\). Multiplying these bounds proves all three assertions, with the printed slack.

⟨1⟩5. For \(i+j\le1\) sum explicitly to \(K-1\), \(K=262144\); otherwise use \(K'=4096\). The weight tail \(T_K=\sum_{k\ge K}c_k^2\) is \(\pi^2/8-\sum_{1\le k<K}c_k^2\), by `v-curvature` proof (b). The approximation to \(\sum_{k\ge K}c_k^2/k\) is \(2c_K^2/3\), with error at most \(2T_K/K^2\): the exact ratio \(c_{k+1}^2/c_k^2=2k^2/[(k+1)(2k+1)]\) gives \(|1/k-(2/3)(1-c_{k+1}^2/c_k^2)|\le2/k^2\), then telescope. Thus add \(T_K+(q'^2-2a^2)2c_K^2/3\) for the \(00\) tail, and \(d_1'2c_K^2/3\) for each \(01,10\) tail, with errors \(50T_K/K^2\) and \(50d'_1 T_K/K^2\), respectively. For the other pairs use an error interval of radius \(2d_i'd_j'T_{K'}/(K'-10)^{i+j}\) around zero.

In the finite sums the script uses \(A_k^\pm=z^kK_{k\pm q'}(z)/(2^{k-1}(k-1)!)\), starting with Arb at \(k=1,2\). For \(k\ge3\),
\[
 A_k^\pm=(1\pm q'/(k-1))A_{k-1}^\pm+
             z^2 A_{k-2}^\pm/[4(k-1)(k-2)] .
\]
This is the three-term Bessel recurrence, also obtained by integrating the derivative of \(e^{-z\cosh y+(k-1\pm q')y}\) on the real line. The Gram summand is \(c_k^2\) times the product of \(d_i'A_{k-i}^-/[(k-1)\cdots(k-i)]\) and \(d_j'A_{k-j}^+/[(k-1)\cdots(k-j)]\). These identities reproduce the normalisations of the finite sums without growing factorials.

⟨1⟩6. Certification of derivatives. The script brackets the scalar zero using the two sign tests at \(2.2,2.5\) and bisection. At its final midpoint the interval residual bounds the root error because \(R_{*,\lambda}\le-1\). With this entire interval as argument, use a centred eight-order stencil for \(R_{*,tt}\). At mesh \(s=1/200\) the coefficients at 0 and \(\pm1,\ldots,\pm4\) are
\[
 C_0=-205/72,\quad C_1=8/5,\quad C_2=-1/5,\quad C_3=8/315,\quad C_4=-1/560
\]
divided by \(s^2\). Odd terms vanish by symmetry. For degrees \(0,2,4,6,8\) their moments are \(0,2,0,0,0\), checked over the rationals. Since \(|R_*|\le40\) on the tilt disk of radius \(r=1/5\), the absolute Taylor remainder of this stencil is at most
\[
 \frac{80}{s^2}\sum_{j=1}^4 |C_j|(js/r)^{10}/[1-(4s/r)^2].
\]
For the centred \(\lambda\)-derivative take mesh \(e_0=1/50000\); odd Taylor orders starting at 3 cost at most \(40(2e_0)^3/[e_0(1-(2e_0)^2)]\) by the radius-\(1/2\) disk. All the intermediate real scalar evaluations are within the interval of step 3. Add both remainders outward before dividing, as in the code. This proves (9).

### 3.9. A conditional power bound for ordinary windows

**PROVED MODULO a log-time oscillation estimate.** Suppose that on \(Td^{-2}\le t'\le Td^2\), uniformly for the \(T\)'s in summary 3,
\[
 \left|Q_d(t')/Q_d(\infty)-f_d(t')\right|\le K_0 d^{-\beta}       \tag{O}
\]
with explicit \(K_0,\beta>0\). Then, at the enlarged onset of §3.6 and the onset of (O), the ordinary error is at most \(L_d^{-1/2}+3K_0d^{-\beta}+100d^{-4}\). Estimate (O) concerns the instantaneous probability minus its running average. It is an additional physical estimate and the logarithmic theorem does not require it.

⟨1⟩1. The log-time derivative of the running mean equals the difference in (O) by the fundamental theorem of calculus. The Abel mean is \(\int_0^\infty y e^{-y} f_d(yT)\,dy\) in plateau units by `u-riccati`. The central difference from \(f_d(T)\) is bounded by \(K_0 d^{-\beta}\int_0^\infty y e^{-y}|\log y|dy\le3K_0d^{-\beta}\), splitting at 1 and using \(\log y\le y\) on the right.

⟨1⟩2. Positivity gives \(f_d(t')\le e\) times the Abel fraction of mean time \(t'\). This bounds \(f_d(T), f_d(Td^{-2})\) by \(2e\), by §3.5 on the enlarged compact (the coordinate shift costs \(2\log d/(s_h\sqrt d)<p/2\) at (A)). For \(y<d^{-2}\), positivity of the accumulated time integral gives \(f_d(yT)\le d^{-2}f_d(Td^{-2})/y\), hence the small tail costs at most \(3e d^{-4}\) including the constant test. On \(y>d^2\), \(e^{-y}\le e^{-d^2/2}e^{-y/2}\); scaling the integral at mean \(2T\) then bounds it by \(8e^{-d^2/2}\). The constant test there costs at most \(2e(d^2+1)e^{-d^2}\). This proves the claimed conditional bound.

## 4. Checks

The two scripts use one computation thread. From the project root the following commands reproduce the certificate and the finite-distance diagnostic.

~~~sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 uv run --no-project --with python-flint==0.9.0 python theory/large_t/scratch34/certify.py
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch34/check.py
~~~

The certificate used 160-bit Arb ball arithmetic, including Bessel seed enclosures, every recurrence step, the eight-dimensional solves, and the final signs. The output was

~~~text
lambda [2.32852425377 +/- 2.33e-12] Ftt [1.21868 +/- 5.23e-6] F_lambda [-1.222450 +/- 6.04e-7] v [0.428133 +/- 9.02e-7] s [1.30864 +/- 3.10e-6]
~~~

The benchmark at \(d=1000\) in REPORT32 and its archived fine-grid log give the following checks, **unrefereed deterministic floating point without certification**. The Abel fractions from the log are \(0.065499512\) at \(\xi=0.8\) and \(0.6152822\) at the limiting median. The respective \(F\) values are \(0.021648925\) and \(0.5\). REPORT32's Bessel scale \(1.308637871050\) lies in (9). The term \(300\log(1002)/(s_h\sqrt{999})\) alone moves the argument by about \(50.12\) in either direction. Thus the finite-distance bracket has no resolving power for these discrepancies at this distance. In particular these data do not test the onset (A). The numerical inputs are the benchmark-disorder run only; no sampling was used.

## 5. What failed and what is there instead

Dividing a killed bridge by its exact endpoint density makes its modulus-of-continuity constant depend on a lower density bound. In the boundary integral it suffices to compare unnormalised joint densities, with one complementary half providing a uniform upper density bound. This permits \(k_m/m\) to tend to zero at a prescribed power of \(m\).

The two shear thresholds give an absolute comparison to a thin *range* band. They allow either sign for a displacement within the band, and the soft local theorem proved here has a larger additive error. Consequently no signed coefficient of \(\log d\), or constant shift, follows from (7). For the ordinary fraction (7) holds with the residual replaced by \(100N^{-1/4}\) under §3.6's onset, just by monotonicity of \(F\) and its unshifted error bar. The ordinary estimate loses a power through the \(3^N\) coefficient norm of the positive-polynomial approximation. We have no lower bound showing that this loss is necessary for the physical chain.

The unconditional proof covers the compact-disorder rates and (9). The ordinary power bound in §3.9 is conditional on (O). Uniformity up to zero and the leading finite-distance term remain open.

## 6. What to do next

1. **Subjective odds 60%.** An order-one logarithmic-time shift accounts for the first correction at each fixed \(h\). The free local theorem would have to be sharpened through the first boundary correction, with comparable control of the signed complex-width transition at a depth within order one of the maximum. The coarse polynomial shear comparisons in (7) do not provide that control.
2. **Subjective odds 65%.** An unconditional ordinary-window power rate can be obtained by resolving oscillatory contributions to the time integral. A sufficient local estimate is (O). It would avoid approximating a discontinuity using only positive real Laplace arguments.
3. **Subjective odds 45%.** A proof of convergence uniform on \(0<h\le h_0\) is possible after rescaling individual displacements by \(s_h\) before estimating their smoothing and regeneration constants. The blow-up (8) quantifies the loss of the current minorisation. The joint range of `u-strong` leaves distances larger than \(\ell^{1/1000}\) to control.
