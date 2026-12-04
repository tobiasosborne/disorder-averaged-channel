# Analytic bounds for the Gaussian square lattice

| Score | Before | After | Class and proof |
|---|---|---|---|
| S1, sufficient full-spectrum disorder \(\sigma/J\) | 17.40 | **12.00 → 11.90 → 11.85** | Deterministic, §§1–3. The 12 rung is reached. |
| S2 at 21, escape and return | [0,.0084], [.7090,.9036], pointwise 95% | **[6.32e−34,.001949], [.00897,.91707]** | Deterministic, §§4–6. The earlier sampling interval for return remains more informative. |
| S2 at 12 | No certified intervals beyond probability bounds supplied | **[1.14e−28,.96868], [.0006720,.87519]** | Deterministic, §§4–6 |
| S2 at 6 | Same | **[1.78e−22,.98835], [.00007190,.79333]** | Deterministic, §§4–6 |
| S2 at 4 | Same | **[2.97e−19,.99867], [.000006780,.68201]** | Deterministic, §§4–6 |
| S2 at 2.309 | Return >1.8e−71 | **[1.10e−15,.99999750], [7.27e−8,.490328]** | Deterministic, §§4–6. The benchmark width .01 is open. |
| S3 at 21, lower and upper inverse rates | .35767 and 8.9262 | **log(2.26) and 5.86865** | Deterministic, §7. The ratio is below 7.20. |
| S4, fixed observation square | Unspecified constant, log power 13/2 in REPORT2, improved to 2 in REPORT3 | **Explicit \(T(\epsilon,\sigma,R)\)** with log power 2 for \(\sigma/J\ge11.85\) | Deterministic, §8. No full benchmark time bound. |

**Status.** D means derived here, P a previously proved input, N an exploratory numerical check. All new scoreboard endpoints are D. All energies below are in units of \(\sigma\), all times in units of \(1/\sigma\), and \(h=J/\sigma\). Results concern the infinite lattice. The central-band benchmark plateau is undetermined. No samples enter any certificate.

## 1. Signed conditional integration on a depleted lattice

**D. Criterion.** Write \(c=\mathbb E|v|^{-s}\), \(d(b)=\mathbb E|v-b|^{-s}/c\) for a standard normal, and put
\[
 M(r)=\mathbf1_{r>0}\min(r^s,r^{s-1})\quad (M=0\text{ at }r\le0).
\]
Fix \(h_0\). Suppose \(d\le f\le1\) and, for all real \(a,b,k,B\),
\[
 \int_{\mathbb R}\frac{\rho(b+u)}{c|u|^s}
 f(a+k^2h_0^2/u)M(k+Bu)\,du\le\lambda f(b).                 \tag{1}
\]
If \(\mu c h_0^s\lambda<1\), with \(\mu=2.693851\) from the refereed walk bound, both S1 conclusions follow. The proof below also gives their constants. A form of (1) with a quantitative loss on an interval gives the whole half-line in disorder.

1. **D.** First take real energy and a finite induced graph, including arbitrary deletions. Its poles at the chosen energy have probability zero. For distinct \(x,y\) write \(G_{xy}=S_x/(v_x-\xi_x)\), where \(S_x=\sum_{j\sim x}hG^{(x)}_{jy}\) and \(\xi_x\) is the Schur shift. For \(x=y\) set \(S_y=1\). All shifted quantities in this notation refer to the current depleted graph. Integrating \(v_x\) gives \(c\,d(\xi_x)|S_x|^s\).

2. **D.** For real summands \(A_j\) of \(S\), allocate \(|S|^s\) to the summands of the same sign as S, in proportion to \(|A_j|\). Their total modulus is at least both \(|S|\) and each participating \(|A_j|\). This proves \(|S|^s\le\sum_j |A_j|^s M(S/A_j)\), omitting zero summands. This allocation retains cancellation even after taking a fractional power.

3. **D.** Apply step 2 to \(A_j=hG^{(x)}_{jy}=hS_j/u\), \(u=v_j-b\), with \(b=\xi_j^{(x)}\). Conditional on the graph with \(x,j\) deleted, let \(K=h+b_x^TG^{(x,j)}b_j\), where each \(b_i\) is h times the neighbour indicator on that graph. The exact two-site Schur complement gives \(\xi_x=a+K^2/u\) and \(S_x=C+(K/h)A_j\). Indeed, each other row of the singly deleted Green column is its doubly deleted value plus its response to site j times \(G^{(x)}_{jy}\). For \(j=y\) the doubly deleted source is zero. Thus \(S_x/A_j=k+Bu\), with \(k=K/h\) and \(B=C/(h S_j)\). All four parameters in (1) are independent of \(v_j\). This is an identity inside the lattice, with arbitrary indirect links and arbitrary source responses.

4. **D.** Applying (1) separately to the allocated summands bounds \(\mathbb E f(\xi_x)|S_x|^s\) by \(a_*\sum_{j\sim x}\mathbb E f(b)|S_j|^s\), with \(a_*=ch^s\lambda\) at \(h=h_0\). The recursive state is the weighted numerator on the singly deleted graph. In particular a gain is earned on **every** edge. The terminal state is at most one. Iteration proves
\[
 \mathbb E|G_{xy}|^s\le c\sum_{\gamma:x\to y} a_*^{|\gamma|} .       \tag{2}
\]
The sum uses vertex-self-avoiding paths. The same bound holds in the upper half-plane. For each finite realization use the Poisson majorant of the subharmonic function \(|G_{xy}(z)|^s\). This follows by applying the Poisson inequality above height \(\delta>0\), then taking \(\delta\downarrow0\). The finite spectral sum bounds the boundary values by an integrable sum of local \(|E-E_j|^{-s}\) singularities against the Poisson kernel. The rational function vanishes at infinity. Integrate in disorder by Tonelli and use (2), uniform in real energy. This continuation is applied **after** the real signed allocation.

**N.** A full rational 5-by-5 lattice calculation at three energies checks both Schur identities for each root neighbour and all 24 sources. [Exact check](scratch4/pivot_identity.py) · [Output](scratch4/pivot_identity.out)

## 2. A scalar verification of the criterion

1. **D.** Use \(s=6/7\). Given \(U>0\), let \(D=U(1-s)/(2-s)=U/8\), \(e(b)=\exp(-b^2/2-D|b|)\), and
\[
 f(b)=\min\{1,[d(b)-(1-\lambda)e(b)]/\lambda\}.
\]
The Gaussian shift and evenness give \(d(b)\ge e^{-b^2/2}\) by averaging the hyperbolic cosine. Hence \(d\le f\le1\). Let \(g(t)\) be any nondecreasing lower bound on \(\inf_{|v|\ge t}(1-f(v))\). Set \(H(k)=2[1-\max(1/2,\min(1,|k|)^s)]\).

2. **D.** Pair \(u\) and \(-u\) for \(u>0\), writing \(t=k^2h_0^2/u\), \(A=|a|\). The sum of the two deficits \(1-fM\) is at least
\[
 W(u)=\max\{H(k),\ g(t+A)+g((t-A)_+)\}.
\]
One shifted pole has modulus \(t+A\), the other at least \((t-A)_+\). For the allocation term, opposite signs of \(k\pm Bu\) leave at most one nonzero M, bounded by one. When both are positive, concavity of the power gives a sum at most \(2k^s\), and each is at most one. This proves the bound for either sign of k. Thus very weak effective coupling loses weight by cancellation, while substantial coupling moves a conditional pole away from the density maximum.

3. **D.** Use the smaller of the two Gaussian densities, \(\rho(u)e^{-b^2/2-|b|u}\), and keep \(0<u<U\). The mean of \(u\) under weight \(u^{-s}\rho(u)W(u)\) is at most \(D\), since \(\rho W\) is nonincreasing and the mean under \(u^{-s}\) alone is D. Jensen then supplies \(e^{-D|b|}\). The loss from the normalized unweighted integral \(d(b)\) is at least \(e(b)L\) provided
\[
 \inf_{k,A\ge0} \int_0^U \rho(u)u^{-s}W(u)\,du/c\ge L,
 \quad L\ge\max\{1-\lambda,\sup_b (d(b)-\lambda)/e(b)\}.       \tag{3}
\]
This proves (1), including the cap at one in f. For \(h=r h_0\), \(0<r\le1\), retain \(u\le r^2U\) and substitute \(u=r^2v\). The losses have the same shift argument, the smaller Gaussian increases, and the loss is at least \(r^{2(1-s)} L e(b)\). Since \(d\le f\), convex combination of the bounds \(d\le f\) and \(d-Le\le\lambda f\) gives the edge weight
\[
 a(h)= c h^s[1-(1-\lambda)r^{2(1-s)}],\qquad A_h=ch^s/a(h).       \tag{4}
\]
The function is increasing up to \(h_0\) since \(1-\lambda<s/(2-s)\). The response from a deleted root starts with a bare hop and a Green column. Thus its endpoint sums use (2) with the additional factor \(A_h\). This first-hop factor matters for numerical bounds.

4. **D. Finite sums for (3).** The normal convolution is decreasing in \(|b|\) by layer cake. With \(w=b^2/2\),
\[
 d(b)=e^{-w}\sum_{n\ge0}\frac{((1-s)/2)_n}{(1/2)_n}\frac{w^n}{n!}.
\]
This follows by expanding the Gaussian-shift cosh and integrating the centered moments. For \(|b|\le12\) the sum through 180 has upper remainder \(2w^{181}/181!\) before the exponential. Farther out, split at \(|v|=j|b|\): \(d(b)\le[(1-j)|b|]^{-s}/c+2^{(1-s)/2}e^{-j^2b^2/4}\). These bounds and monotonicity enclose every interval of shifts, including the unbounded last interval. Take a running minimum from infinity to obtain g. The program lower-sums the integral by \(u=U(i/N)^7\) at right endpoints. On a rectangle in \((|k|,A)\) use the lower k for the shifts and upper k for H, lower A in the first g, upper A in the second. All \(k\ge1\) are covered by the cells ending at 1. Unbounded A needs only the first g. All table indices, weighted sums and subdivisions are integer operations after outward rounding the one-variable functions. The second inequality of (3) uses a separate upper sum in b. These finite sums are an analytic certificate and do not estimate any random input.

| \(1/h_0\) | \(\lambda\) | U | N | Upper bound on required L | Verified lower sum | \(\mu a(h_0)\) upper |
|---:|---:|---:|---:|---:|---:|---:|
|12|.5522|.70|1024|.44975313|.44982402|.999664|
|11.90|.5483|.70|1536|.45370547|.45379217|.999749|
|11.85|.5464|.65|3072|.45535786|.45535811|.999887|

**D.** The listed lower sums can depend on the adaptive partition even when the underlying function enclosure improves. The comparison to the required loss is the certificate. [Verification code](scratch4/pivot.py) · [12](scratch4/pivot12.out) · [11.90](scratch4/pivot119.out) · [11.85](scratch4/pivot1185.out)

## 3. Explicit spatial constants and the plateau series

1. **P/D.** Put \(q=\mu a(h)<1,\ t=-\log q,\ S=4\cdot3^{51}/(1-q)\). The previously refereed suffix supersolution has entries between 1 and \(3^{36}\) and transfer norm at most \(\mu\) in that weight. A path through its first 15 edges has at most \(4\cdot3^{14}\) possibilities. Bounding also the shorter paths gives at most \(4\cdot3^{51}\mu^n\) walks of length n. Consequently the unrestricted susceptibility is at most S and the endpoint sum at distance at least d is at most \(Se^{-td}\). The deliberately large prefactor avoids a new walk enumeration. [REPORT2 §3](REPORT2.md) · [Referee check](REVIEW2.md)

2. **D.** Substitute \(X=S\) and \(D_d=A_h S e^{-td}\) into REPORT2 (5)–(7), with the column sum bounded by \(cS\). In particular, with \(C_h=3\|\rho\|_\infty+2h\|\rho'\|_\infty\) and \(K>4h\), the error of the finite-square plateau for any site projection or its complement is at most
\[
 4e^{-(K-4h)^2/2}+2K C_h h^{s/2}S\sqrt{2A_hc(8L+4)}e^{-tL/2}.       \tag{5}
\]
Take \(K=4h+\sqrt{tL}\). The finite-square integral or equivalently its exact finite connected-set sum is therefore an exponentially convergent approximation. With \(d=R+1\) and \(K=4h+\sqrt{2td}\), the corresponding dynamical bound gives
\[
 \sup_t P_R(t)\le U_0 e^{-td/2},\qquad U_0=4\rho(0) A_h S(4h+1)+4.      \tag{6}
\]
Here the t on the **right** denotes the spatial rate \(-\log q\). This follows by squaring the sum of the two square roots in REPORT2 (7) and using \(\sqrt{2y}e^{-y/2}\le1\). The same proof holds on every finite patch. In particular the infinite-volume root measure is pure point throughout this range. These substitutions use only the two separate fractional-moment estimates in the original Cauchy–Schwarz argument, permitting all boundary correlations.

## 4. Tail criterion at arbitrary disorder

1. **D.** Choose \(0<s<1\) afresh. For \(E\ge e>0\) define
\[
 k_s(e)=\inf_{a\in\mathbb R}\frac{\int (e-v)_+^s |v-a|^{-s}\rho(v)\,dv}
                                          {\int |v-a|^{-s}\rho(v)\,dv}.
\]
If \(k\le k_s(e)\) and \(Q=4h^s/k<1\), every bounded interval in \(|E|\ge e\) satisfies REPORT2 (17) with these \(k,Q,s\), including pure point type in the interval. This gives a sufficient uncovered central half-width as a function of disorder by taking the infimum of e satisfying the strict test (use any strictly admissible e). At full-spectrum disorders §3 covers the center as well.

2. **D.** The ratio also applies to complex Schur shifts. Indeed \(((v-a)^2+b^2)^{-s/2}\) is a positive mixture of translates of \(|v-y|^{-s}\), with mixing density proportional to \(b^{1-s}((y-a)^2+b^2)^{-1+s/2}\), \(b>0\). To verify the identity combine the two powers in the convolution by the beta integral with parameters \(s/2,1-s/2\), complete the square in y and integrate it. The remaining beta integral has weight \(x^{s/2-1}(1-x)^{(1-s)/2-1}\) times \((b^2+x(v-a)^2)^{-1/2}\). Substitution or the binomial beta integral gives the asserted power. Normalizing the mixing density gives equality. Now \(|v-E-i\eta|^s\ge(e-v)_+^s\). Conditioning on row i multiplies the moment by at least k when the row is multiplied by \(v_i-z\). The row equation iterates with step \(h^s/k\) times adjacency. The point source for a column costs \(1/k\), and the cavity source is the first hop out of 0 with step weight \(h^s/k\). The finite-volume comparison, positive-height limit and band-purity proof of REPORT2 §7 now apply unchanged. Reflection covers negative energies.

3. **D.** A useful sharpened exterior sum follows by summing ordinary walks over the transverse coordinate. Put \(r=(1-Q/2+\sqrt{1-Q})/(Q/2)>1\). The displacement-m generating coefficient of \([1-Q(2+z+1/z)/4]^{-1}\) is \(r^{-|m|}/\sqrt{1-Q}\). For plateau populations the exterior band contribution on an interval of length H is at most
\[
 H\rho(0)\,g_s\,4 r^{-d}/[\sqrt{1-Q}(1-1/r)],\quad
 g_s=(s/2)^{s/2}(1-s/2)^{1-s/2}.                                \tag{7}
\]
Indeed \(y^2/(1+y^2)\le g_s y^s\) and the root-averaged integrand is \(\rho(\zeta)\|w_{\rm out}\|^2/(1+\|w\|^2)\) at real energy. Use \(\|w_{\rm out}\|^s\le\sum |w_x|^s\), then a union bound over the four half-spaces. In an energy interval the finite-volume formula passes to the lattice by the spatial truncation just proved.

4. **D. Scalar verification.** The numerator minus k times the denominator is integrated directly. Use \(y=v-a\), a mesh of width 1/80 for a and y, \(|a|\le16, |y|\le24\). The Gaussian times \((e-v)_+^s-k\) has an explicit bin lower bound from its two monotone factors, using the upper density for negative terms. Integrate \(|y|^{-s}\) exactly in each cell. The remaining negative tail costs at most \(k2^{(1-s)/2} c_s e^{-16}\) since \(|v|>8\). For \(|a|>16\), multiply by \(|a|^s\). On \(|v|\le8\) the ratio of powers is between \(1.5^{-s}\) and \(.5^{-s}\). Outside it is at most \(1+|v|^s/|v-a|^s\), with \(|v|^s\rho_{\sqrt2}(v)\le4\rho_2(v)\) (subscripts denote standard deviation, checked by maximizing \(x^s e^{-x^2/8}\)). The integer lower sums and both residuals are in the outputs. The following are certified half-widths in units of \(\sigma\).

| \(\sigma/J\) | Prior tail edge | First edge here | Further edge here | Second band used for population bounds, \((e,s,k)\) |
|---:|---:|---:|---:|---|
|21|5.572|1.25|full spectrum|1.8, 3/4, .78|
|12|6|1.65|full spectrum|2.1, 3/4, 1.02|
|6|7|2.18|2.10|2.5, 4/5, 1.26|
|4|8|2.64|2.54|3, 5/6, 1.50|
|2.309|10.1971|3.60|**3.46**|4, 7/8, 2.25|

**D.** At the benchmark the stronger spatial bound for population estimates uses \(Q<.854834\) beyond 4. The tighter edge 3.46 uses \(Q<.999157\). [Band sums](scratch4/bands.py) · [Verified residuals](scratch4/bands.out) · [Edge refinement](scratch4/band_edges.py) · [Refined residuals](scratch4/band_edges.out)

## 5. Lower bounds on return and retention, and a positive escape floor

1. **D. Spectral mass.** Let \(p(x)=\Pr(v>x)\) in this section. The expected root spectral mass in \(I=[e,K]\) is at least
\[
 m=p(e)(1-p(e))^4-p(K-4h).
\]
In a square take the independent set of sites with \(v_i>e\) and all their neighbours at most e. H restricted as a quadratic form to these basis vectors is diagonal and exceeds e, giving the count lower bound by min–max. Weyl's eigenvalue bound with hopping norm \(4h\) gives the upper count above K. Normalized expected eigenvalue counts converge to the expected root spectral distribution. For example, test a fixed-time propagator and bound the hopping-series tail beyond distance n by \(\sum_{k\ge n}(4h|t|)^k/k!\). Interior sites converge uniformly with their distance to the boundary, and the relative boundary vanishes. The expected measure has atomless endpoints by one-site averaging. Reflection supplies a distinct negative band of equal mass. The computed bounds use the two Mills inequalities \(x\rho(x)/(1+x^2)\le p(x)\le\rho(x)/x\).

2. **D. Retention and spatial averaging.** Write \(F(i,j)=\sum_{E\in I}|P_E(i,j)|^2\) per field. Its expected kernel is translation invariant and positive semidefinite by the Schur product theorem. Thus \(\mathbb EF(0,x)\le\mathbb EF(0,0)\). With single-band allowance \(b_l\) from (7), the two-band return is at least \(2(m-b_l)/(2l+1)^2\). For \(l\le10\) the two-band retention in \(B_{10}\) is at least \(2(m-b_l)\). For larger l use the discrete tent \(w(x)=\prod_j(1-|x_j|/11)_+\), the normalized autocorrelation of a side-11 square indicator. Translates centered on \(11\mathbb Z^2\) sum to one. Each translated tent integral against \(\mathbb E F\) is bounded by the centered one by kernel Cauchy–Schwarz, which is at most retention in \(B_{10}\). At most \((2\lceil l/11\rceil+1)^2\) translates have nonzero overlap with \(B_l\). Dividing the two-band retained mass by this count gives the bounds on total escape in the table. [Scalar formulas and maximizing parameters](scratch4/probabilities.py) · [Output](scratch4/probabilities.out)

3. **D. Sparse high-potential sites improve return.** Set \(D_v=\{i:v_i>v_*\}\) with \(v_*<e-4h\), \(c_0=1-(4h/(e-v_*))^2\). For every eigenstate in the positive band its squared norm on \(D_v\) is at least \(c_0\) of its total norm by \((V-E)\psi=h A\psi\). This holds for every vector in a degenerate eigenspace. Consequently the expected joint mass of (origin,landing) both in \(D_v\) is at least \(c_0^2 m\): for a spectral projection vector at the origin the landing constraint costs at most a factor \(c_0\) from below. The one-endpoint total is at least \(c_0m\) by the same argument and translation invariance exchanging source and landing. Band purity from §4 is used here. Restricting to \(|x|_\infty\le l\) costs at most \(b_l\). Discard high endpoints having more than n high sites in their own \(B_l\), at cost at most \(2p(v_*)\Pr(\mathrm{Bin}((2l+1)^2-1,p(v_*))\ge n)\). Each origin's total mass is at most one, and symmetry handles bad landings. On the surviving pairs \(F(i,j)\le (F(i,i)+F(j,j))/2\) per field. Each diagonal is now counted at most n times. Subtract the costs, divide by n and double for the reflected band. The script uses the exponential-moment upper bound \(\exp(n-v-n\log(n/v))\) for a binomial of mean at most \(v<n\). This is an inequality on the **model distribution**, with no sampling. [Sparse-site certificate](scratch4/rare.py) · [Bounds and parameters](scratch4/rare.out)

4. **D. Positive lower endpoint for escape at every disorder.** The expected root spectral mass of \([-K,K]\) is at least \(m_0=2a\rho(a)(1-4h^2/b^2)\) when \(K=a+b,\ b>2h\), by the conditional root mean \(v_0\) and variance \(4h^2\) on \(|v_0|\le a\). For each site inside \(B_R\) perform the directed substitution of REPORT2 (8) toward its nearest exterior side. The absolute coefficient sum \(Z_i\) bounds \(|\psi(i)|/\|1_{B_R^c}\psi\|\) simultaneously for every band eigenvector. On any directed path each diagonal random variable appears in a new column. Writing \(a_0=2+(K+\sqrt{2/\pi})/h\), \(b_0=(a_0+\sqrt{a_0^2+4})/2\), the mean coefficient sum obeys the recursion with upper coefficients \(a_0,1\), initial termination values one at distances 0 and −1. At distance one its bound is \(a_0+1\le b_0+1\), hence at distance d it is at most \((1+1/b_0)b_0^d\). Summing over the interior gives \(\mathbb EZ\le z=(1+1/b_0)b_0^{R+1}(1+8b_0/(b_0-1)^2)\) for \(Z=\sum_i Z_i\). This Z bounds the whole interior norm relative to the exterior. On \(Z\le3z/(2m_0)\) every band atom has exterior fraction at least \(1/[1+(3z/(2m_0))^2]\). All continuous root mass counts as escape. Markov leaves at least \(m_0/3\) in expected band mass on that event. This proves the first positive lower endpoints with no assumption on central spectral type. [Parameters and results](scratch4/probabilities.out)

5. **D. A polynomial test for escape.** Let \(d=R+1\), \(N=(2R+1)^2\), and let \(u\) be the normalized sum of the four axial sites at distance d. For any monic polynomial P of degree d, \(|\langle u,P(H)\delta_0\rangle|=2h^d\) by the unique shortest axial paths. Put \(M=\mathbb E\|P(H)\delta_0\|^2\). For a sample write \(\psi_E=P_E\delta_0/\sqrt{m_E}\), with \(m_E=\|P_E\delta_0\|^2>0\). Call an atom good if \(\|1_{B_R}\psi_E\|^2\ge\beta\). On good atoms Cauchy–Schwarz bounds the test amplitude by the square root of the sample escape times \((\sum_{\rm good}|P(E)|^2)^{1/2}\). The last squared factor is at most \(\beta^{-1}\sum_{i\in B_R}\|P(H)\delta_i\|^2\), by Bessel. The squared norm of the remaining source (including continuous spectrum) is at most the sample escape divided by \(1-\beta\). Pair it with \(P(H)u\), whose expected squared norm is at most \(4M\) by spatial stationarity and Cauchy–Schwarz. Cauchy–Schwarz in disorder and optimization in \(\beta\) give
\[
 P_R(\infty)\ge 4h^{2d}/[(N^{1/3}+4^{1/3})^3 M].
\]
To upper-bound M for \(P=\mathrm{He}_d\), expand the diagonal heat kernel in hopping on a finite patch. A closed n-hop word contributes \((hz)^n/n!\) times the simplex average of \(\exp(z^2 v/2)\), where \(0\le v\le1\) is the sum of squared residence fractions. Only even n occur. Extracting polynomial moments gives the same sum with \(\mathbb E[(P^2)^{(n)}(\sqrt{v} Z)]\) at each word, \(Z\) standard normal. All terms for this moment are finite and depend only on a fixed neighbourhood. For \(0\le v\le1\), \(\mathbb E\mathrm{He}_k(\sqrt vZ)^2\le k!\): Gaussian integration of the diagonal Mehler generating function gives \([(1-t)(1+(1-2v)t)]^{-1/2}\), whose coefficient moduli are at most those of \((1-t)^{-1}\). Leibniz, the Hermite derivative and Cauchy–Schwarz bound \(M\) by
\[
 \sum_{\substack{0\le n\le2d\\n\ {\rm even}}}\binom n{n/2}^2\frac{h^n}{n!}
 \sum_{j=\max(0,n-d)}^{\min(n,d)}\binom n j\frac{(d!)^2}{\sqrt{(d-j)!(d-n+j)!}}.
\]
The walk count follows by taking the sum and difference of the two lattice coordinates, which each make independent sign steps. At 4 and 2.309 this improves the §5.4 lower endpoints from \(1.94\cdot10^{-26}\) and \(1.99\cdot10^{-24}\) to \(2.58\cdot10^{-25}\) and \(1.45\cdot10^{-21}\). [Finite sum](scratch4/polynomial_escape.py) · [Output](scratch4/polynomial_escape.out)

6. **D. Use propagation to a whole column.** There is also a localization-free inequality \(P_R(t)\le(N^{1/3}+1)^3P_R(\infty)\). In the preceding good/bad decomposition the number of good orthonormal vectors is at most \(N/\beta\). Their evolved exterior norm is at most \(\sqrt{N/\beta}\) times the square root of the sample escape by Cauchy–Schwarz. The bad part costs at most \(1/\sqrt{1-\beta}\) times that same square root. Optimize \(\beta\) and average. This inequality permits any rigorously established finite-time lower bound to be used here.

Use J units just for the rest of this step, write \(z=Jt\), \(w=\sigma/J\). Expand solely in the two horizontal hoppings, leaving the full one-dimensional vertical Hamiltonian in each independent column propagator. For landing column d, the straight horizontal itinerary has d steps and simplex factor \(i^d z^d/d!\). The norm of the sum of all longer itineraries is at most
\[
 \sum_{k\ge1}\frac{z^{d+2k}}{k!(d+k)!}\le \frac{z^d}{d!}[\exp(z^2/(d+1))-1].
\]
All intermediate vertical propagators have norm one. The straight itinerary visits distinct columns. Conditional on the simplex fractions \(l\), its expected operator is the product of the independent, translation-invariant averaged single-column unitaries at times \(zl_j\). Project its output against the clean vertical propagation of \(\delta_0\) for time z. The aligned real part divided by its simplex factor is \(\mathbb E\cos(zY)\), where \(Y=\sum_{j=0}^d l_jX_j\). At a common uniformly distributed vertical momentum p, the independent \(X_j\) have the averaged single-column spectral law, shifted by its mean \(-2\cos p\). Their variance is exactly \(w^2\), since the deterministic hopping has that plane wave as an eigenvector and the centered diagonal variance is \(w^2\). One rigorous construction uses vertical periodic columns of increasing length and normalized Bloch vectors; take their averaged momentum after the calculation. All fixed-order Laurent moments stabilize and the fixed-time dynamics converges by the hopping-series bound. It follows already that \(\mathbb E\cos(zY)\ge1-w^2z^2/(d+2)\) by the simplex second moment. Use both disjoint columns \(\pm d\), Jensen for the norm of the expected output, and the good/bad bound above. This gives the intermediate cell values in [second-moment script](scratch4/column.py) and [output](scratch4/column.out).

7. **D. Finite-sum refinement.** For even \(n\le14\), the Dirichlet integral gives
\[
 \frac{\mathbb E Y^n}{n!}=\frac{d!}{(d+n)!}\,[u^n]\int_{-\pi}^{\pi}
 \left(\sum_{j=0}^{n} u^j\mathbb E[X_0^j\mid p]\right)^{d+1}\frac{dp}{2\pi}.
\]
The centered single-column moments are finite Laurent polynomials in \(e^{ip}\). Apply the one-dimensional hopping and the Gaussian Hermite recurrence from §6.3 to a site delta, extract the Hermite constant terms, Fourier transform and center by adding \(2\cos p\). The final integral is just a Laurent constant term. At degree 14 these are integer sums after clearing the rational value of w. Taylor's cosine polynomial through degree \(4j+2\) bounds cosine from below on the entire real line (induct by integrating the alternating second-derivative inequalities from zero). Subtract the longer-itinerary bound in step 6 before squaring the positive lower estimate. At the benchmark \(Jt=1.62\) gives \(P_{10}(\infty)>1.10\cdot10^{-15}\). Every scoreboard cell improves on its preceding lower floor. This uses full random vertical propagation on each column and includes a norm bound on every discarded horizontal return. [Gaussian moments and scalar optimization](scratch4/column_moments.py) · [Chosen times, degrees and lower endpoints](scratch4/column_moments.out)

## 6. Upper bounds on return and the stronger escape bound at 21

1. **D. Variational principle.** For the root density matrix \(R_0=|0\rangle\langle0|\), its squared Hilbert–Schmidt projection norm onto the operators fixed by conjugation by \(e^{-itH}\) is the sample return plateau. This follows by the mean ergodic theorem on Hilbert–Schmidt space or by the product spectral measure. Every \([H,B]\) for a finitely supported real antisymmetric B is orthogonal to that subspace (differentiate the conjugation group on B). Hence
\[
 \Pi_0\le \mathbb E\|R_0-[H,B]\|_{\rm HS}^2.                       \tag{8}
\]
B can depend on the potentials. Continuous spectrum is allowed. No finite-patch plateau enters this inequality.

2. **D. A scalar trial.** Write \(B=|0\rangle\langle b|-|b\rangle\langle0|\) with \(b_j=[(v_j-v_0)^2+10h^2]^{-1}\) on the four neighbours. Allow an overall real multiplier optimized in (8). Then \(\langle R_0,[H,B]\rangle=2h\sum b_j\). To compute the squared norm, the root–neighbour entries contribute \(2\sum(v_j-v_0)^2b_j^2\), the root diagonal contributes \(4h^2(\sum b_j)^2\), the neighbour block contributes \(2h^2[(\sum b_j)^2+4\sum b_j^2]\), and the root–distance-two entries give \(2h^2\|T b\|^2\), where T is the adjacency between shells 1 and 2. Thus the mean norm squared is \(8L+88h^2\mathbb E b_1 b_2\), with \(L=\mathbb E b_1\), distinct neighbours in the last expectation. Conditional independence given \(v_0\) and Gaussian unimodality give \(\mathbb E b_1 b_2\le L L_0\), \(L_0=\mathbb E[b_1\mid v_0=0]\). With \(d=\sqrt{10}h\), Gaussian integration gives \(L=\sqrt\pi\,\mathrm{erfcx}(d/2)/(2d)\) and \(L_0=\sqrt{\pi/2}\,\mathrm{erfcx}(d/\sqrt2)/d\). Optimizing the multiplier proves \(\Pi_0\le1-8h^2L/(1+11h^2L_0)\). [Evaluation](scratch4/probabilities.py) · [Output](scratch4/probabilities.out)

3. **D. Polynomial trials.** Use J units in this step. Within Manhattan distance two of the root take all antisymmetric elementary matrix pairs \(i,j\) times \(\mathrm{He}_a(v_i)\mathrm{He}_b(v_j)\), with standard-normal inputs and total degree at most 2, 4 or 8. Sum their images under the eight lattice symmetries; the code omits duplicates and the parity with zero source overlap. The commutator includes every hop leaving the trial support. Its coefficients follow from \(v\mathrm{He}_n=\mathrm{He}_{n+1}+n\mathrm{He}_{n-1}\); the squared Gaussian norm is the sum of squared coefficients weighted by products of factorials. A small least-squares system selects trial coefficients. Round them to multiples of \(10^{-14}\) and evaluate (8) again by **exact integers**. Only this last norm is used for an upper bound. The three systems have 38, 96 and 290 columns. Benchmark upper endpoints progress through .6023290, .5684839 and .5480843. All intermediate cells, including cases where the scalar trial wins, are printed. [Trial and integer residual](scratch4/commutator.py) · [Three degree cutoffs](scratch4/commutator.out)

**D. A frozen benchmark witness.** Allow spectator-site Hermite monomials in the symmetry sums. Selecting additional directions by the commutator of the current least-squares residual gives a 355-term rational trial with an exact upper endpoint **.49032736**. Its coefficients are stored, so verifying this endpoint needs only additions and multiplications of integers and the rule in step 3. The fitting procedure is dispensable. The output records each intermediate upper bound from .74733887 to .49032736. [Rational witness](scratch4/return_witness.json) · [Construction and independent evaluation mode](scratch4/adaptive_return.py) · [Intermediate bounds](scratch4/adaptive_return.out) · [Exact residual check](scratch4/witness_check.out)

4. **D. A direct spatial sum at 21.** For this calculation use the 11.90 certificate in (4), yielding \(a<.256225,\ A_h<1.623473\). Remember the heading and a signed run of at most two equal nonzero quarter-turns. Reversal is forbidden and a third equal turn would close a unit square. This 20-state relaxation bounds all SAWs. Propagate its displacement along one coordinate for lengths 1 through 110 with integer counts. For larger length the **whole exterior** costs at most \((4/3)(3a)^{111}/(1-3a)\). For the finite part add the four half-spaces. On \(|E|\le1.8\) use the resulting \(D_d\) times \(2(1.8)\rho(0)g_s A_h\) from the root-integrand bound in §4.3. On \(1.8\le|E|\le8\) use (7) for each side, and add at most \(2e^{-(8-4h)^2/2}\) above 8. These separate **static** spectral populations add without an amplitude cross term. This gives \(P_{10}<.001949\). The same calculation gives \(P_4<.2727\), hence \(\Pi_0\ge(1-.2727)/81>.00897\) by the positive-kernel inequality. [20-state calculation](scratch4/side.py) · [Every distance and tilt](scratch4/side.out)

## 7. Bracketing the spatial inverse rate at 21

1. **D.** Weight each transition of the 20-state matrix above by \(a z^{\Delta x_1}\). For \(z=2.26\), iterating \(v\gets1+Mv\) 35 times starting at one gives \(\max (Mv)_i/v_i<.999797\) by rational arithmetic. Thus the tilted susceptibility is finite and the unweighted exterior has rate at least \(\log(2.26)=.8153648\ldots\). The polynomial factor from choosing the energy cutoff in (7) of REPORT2 does not affect the liminf. The earlier admissible tilts 2.20 and 2.25 and the failed supersolutions at 2.27 and 2.30 are in the output. [Rational check](scratch4/side.out)

2. **D.** For an upper rate, the prefactor in the lower escape bound may depend on the central band. Every interval \((-K,K)\), however narrow, has positive expected root mass. For a direct proof use a cutoff zero-energy plane wave of the clean lattice with unit norm and hopping residual below \(K/3\) in a sufficiently large square. Its support has all \(|v_i|<K/3\) with positive probability. Its spectral measure then charges the interval, by the squared residual bound. If the expected root mass vanished there, translation invariance would force zero projection on every basis vector almost surely. Apply §5.4 with that positive mass (only its positivity is needed), then send \(K\downarrow0\) **after** taking the limsup in R. This gives
\[
 \limsup_R \frac{-\log P_R(\infty)}{R+1}\le 2\log\frac{u+\sqrt{u^2+4}}2,
 \quad u=2+\sqrt{2/\pi}/h.
\]
At 21 the right side is 5.868644 or less. Neither a limiting rate nor the ratio-two target follows. [Scalar endpoint check](scratch4/summary.py) · [Output](scratch4/summary.out)

## 8. Time to plateau with constants

1. **P.** For a finite observation set of size m on an N-site patch, the absolute mean-window deviation from its plateau is at most \((N-1)m^{3/4}\rho(0)/x\) at dimensionless time \(x=\sigma T\). The index-cut curvature estimate controls every pair across at least one cut. The common diagonal shift on the observation region and on the source bounds the two squared matrix elements by concavity. Both the estimate and its all-disorder one-cut version have now been independently refereed. [REPORT3 §8, (24)–(26)](REPORT3.md) · [REVIEW3](REVIEW3.md)

2. **D.** Let \(t=-\log(\mu a)>0\) and \(S,A_h,U_0\) be as in §3. For \(L\ge R\) the finite-time population comparison by Duhamel costs at most \(8h x\sqrt{U_0}\,e^{-tL/4}\) since the cut hopping norm is at most \(4h\) and its source is on the inner boundary. The static error (5) costs at most \(W e^{-tL/4}\) with
\[
 W=4+2(4h+2) C_h h^{s/2} S\sqrt{2 A_h c}\,(2+\sqrt{32/t}).
\]
Indeed \(\sqrt{y}e^{-y/8}\le2\) and \(\sqrt{8L+4}e^{-tL/8}\le2+\sqrt{32/t}\). This uses the finite observation square for retention. Its error is exactly the error for complementary escape.

3. **D.** For \(x\ge1\) choose \(L=R+\lceil(8/t)\log(2x)\rceil\), \(m=(2R+1)^2\). Since \(2L+1\le (2R+3+16/t)(1+\log x)\), the combined deviation is bounded by \(C(1+\log x)^2/x\), where
\[
 C=W+8h\sqrt{U_0}+\rho(0)m^{3/4}(2R+3+16/t)^2.
\]
In particular for **all** \(T\ge T_\epsilon\) the desired error is at most \(\epsilon\), where
\[
 B=\max(1,C/\epsilon),\qquad
 T_\epsilon=4B[1+\log(4B)]^2/\sigma .                             \tag{9}
\]
At this endpoint \(1+\log(\sigma T_\epsilon)\le2[1+\log(4B)]\), and the error envelope decreases thereafter. These constants sacrifice usable time scales near the S1 threshold. They require no unspecified localization constant.

4. **D. A smaller explicit sufficient time.** In (9) the static prefactor enters C linearly. It can instead enter logarithmically in the radius. For \(0<\epsilon\le1\), put \(D_0=1+W+8h\sqrt{U_0}\), \(F=\sqrt{2\rho(0)m^{3/4}/\epsilon}\), \(C'=F[2R+3+(8/t)\log(2D_0/\epsilon)]\), \(D'=8F/t\), \(K'=\max(2,C'+2D')\). A sufficient dimensionless time is
\[
 X=\max(1,2[C'+2D'\log(2K')])^2.
\]
Indeed for \(x\ge X\) use \(L=R+\lceil(4/t)\log(2D_0x/\epsilon)\rceil\). The two spatial costs sum to at most \(\epsilon/2\). For the spectral cost it suffices that \(y=\sqrt{x}\ge C'+2D'\log y\). At \(\sqrt X\) this follows from \(\log(\sqrt X)\le2\log(2K')\); thereafter \(y-2D'\log y\) increases. At \(R=10,\epsilon=.01\), sufficient \(\sigma T\) are \(3.365\cdot10^{10}\) at 21, \(3.573\cdot10^{14}\) at 12 and \(2.249\cdot10^{18}\) at 11.85. At 21 the simple count \(4\cdot3^{n-1}\) permits \(q=3a,S=4/[3(1-q)]\). [Both time formulas](scratch4/times.py) · [Numbers](scratch4/times.out)

5. **D. Scope at the benchmark.** The one-cut bound of REPORT3 applies there. Summing over fixed-index cuts in an increasing square costs its number of levels. The curvature estimate on a prescribed cut does not bound the weight of close levels lying on the same side. I obtain neither (23) of that report nor a benchmark version of (9). The verified negative curvature of the positive spanning-tree sheet also rules out applying a convex-density estimate directly to that sheet. [Source-response and curvature calculations](REPORT3.md)

## 9. Computations, limiting inequality and scope

**D.** The computational inputs are the previously proved walk growth bound, scalar Gaussian integrals, binomial inequalities and finite matrices or sums displayed above. `pivot.py` takes the disorder times 1000, \(10^4\lambda\), the quadrature count and \(100U\). The three argument lists are `12000 5522 1024 70`, `11900 5483 1536 70`, and `11850 5464 3072 65`. The band and probability scripts take no arguments. `mpmath.iv` encloses scalar special functions, and the band integral dot products check the signed 64-bit overflow bound before use. The variational least-squares search uses floating point only to choose a trial in an exact rational inequality. Runs used single-threaded BLAS, positive niceness and timeouts. No production disorder fields or walk enumerations were generated. The stationary benchmark witness is verified by `adaptive_return.py --check`, which reads the saved coefficients and skips the fit.

**N. Failed approaches.** An unweighted two-pivot average earns a gain only on alternating edges and its parameters can nearly saturate the independent bound when the effective link cancels. Pairing the signs in the source numerator and carrying f from one edge to the next removes both losses. A deterministic Dirichlet diamond guarded by an upper bound on its potentials was also tested as a return minorant. At the benchmark its event probability and the fractional moment of the exterior column left a numerical estimate below the proved sparse-site bound. This check supplied no scoreboard endpoint. [Diamond check](scratch4/diamond_pilot.py) · [Output](scratch4/diamond_pilot.out)

**D. Lowest rung and binding constraint.** The named full-spectrum rung is **12**, with sufficient threshold **11.85**. For 8 the exact missing inequality for this route is (1) with \(h_0=1/8\) and \(\lambda<8^s/(2.693851 c_s)\). At \(s=6/7\) this requires \(\lambda<.390218\), hence a normalized loss greater than .609782 at the central shift. In the lower-sum proof take \(k=A=0\). Then \(g(0)=0\), and the certified loss is at most \(\int_0^\infty \rho(u)u^{-s}du/c=1/2\), even with infinitely fine quadrature and arbitrary U. In that case the discarded slope B determines *which* detunings can make one signed numerator large. Estimating both signs separately at each detuning loses that information. This obstruction is to the verification (3), not a necessity theorem for the physical Hamiltonian or even for (1) with different weights. Raising the quadrature budget cannot reach 8 with this proof. No finite CPU estimate for that refinement exists; a stronger analytic inequality is required. At 2.309 the spatial series for the central interval \(|E|<3.46\sigma\) still lacks a small remainder. The finite-torus values near .4 do not narrow the proved intervals. [Required contractions](scratch4/summary.out)
