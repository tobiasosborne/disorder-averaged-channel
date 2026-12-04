# Spectral cuts, disorder mixing and transport on the Gaussian square lattice

## One page for the owner

**Derived here.** A fixed Fermi sea has substantially better spatial bounds than the diagonal ensemble. For \(J,\sigma>0\), put \(\widetilde H=H/\sigma\), \(h=J/\sigma\), \(M=1/\sqrt{2\pi}\), \(P=1_{H<\gamma}\), \(d=\|x-o\|_\infty\). At every deterministic cut and every disorder, \(\mathbb E|P(x,o)|^2=O(h^2/d^2)\), with the explicit constant in (4). A collective bound from twisting the Fermi sea is
\[
 \sum_{|x-o|_2\ge r}\mathbb E|P(x,o)|^2
 \le \frac{u}{1-e^{-u^2/2}}\frac{\sqrt{Mh/2}}r\quad(u,r>0).                 \tag{1}
\]
At the benchmark, the squared Fermi column outside the radius-10 square has expected mass below **0.060**. The square of a single cut amplitude retains interference between energies on the same side. Removing that interference changes the observable.

**Derived here.** For the actual ordinary-window population, the error from deleting interference across one energy cut obeys, for *every* observation projection of real matrix entries, every volume, and \(T\ge W=1/(\sqrt{2\pi}\sigma)\),
\[
 \mathbb E|\text{cross contribution}|\le
             \frac{W}{2T}\big[2+\log(T/W)\big].                         \tag{2}
\]
The benchmark error for escape is below **0.000902** at \(JT=1024\), previously 0.01624. An alternative bound with a strict \(1/T\) rate improves the dependence on the number \(m\) of observation sites from \(m^{3/4}\) to \(O(\sqrt{m\log(2m)})\), with constants in (8). These are bounds on the error of an energy-band decomposition at the actual disorder, with no spatial truncation.

**Derived here using proved inputs.** For the full-spectrum single-landing plateau the logarithmic loss can be removed, giving \(O_h(1/d)\) in (6). I obtain no improvement of its distance *power*, no summable central-band plateau bound, and no all-disorder diffusive moment estimate. The reviewed escape interval at \(\sigma=2.309J\) remains \([1.10\,10^{-15},0.99999750]\). Equation (1) does not give a new plateau interval. The current measure estimate needed for diffusive moments is an explicit necessary and sufficient low-frequency condition in §5. [REPORT4 scoreboard](REPORT4.md) · [REVIEW4](REVIEW4.md)

**Derived here.** The entropy of the disorder-averaged state launched at one site obeys an explicit \(2\log(1+J|t|)+O(1)\) upper bound at every disorder and a time-uniform bound in the certified localization regime. A local entropy-rate inequality weights the potentials by the instantaneous conditional occupations. Neither estimate proves an entropy growth law or saturation time. For the strong-disorder per-step question, the full product distribution saturating the scalar Schur weak-tail estimate has per-step coefficient \(e\sqrt{2/\pi}\), even when integrated exactly. The missing information is the joint constraint on successive pivots and normalized eigenfunction weights.

**Conjectural next theorem and odds.** I would attempt a two-successive-pivot tail inequality retaining the ratio of the two induced column norms, tested analytically first on the embedded axial path with its full depleted resolvent. A targeted result would be a strict improvement over the independent weak-tail upper envelope on a set of logarithmic pivot heights of positive area. My odds are about one in three for a volume-uniform strict gain, below one in ten for obtaining the sharp iterated-limit coefficient and an improved finite-disorder threshold together. The latter requires control of all lattice paths at fixed disorder.

## 1. Which layer cakes apply

1. **Proved input.** For positive matrices \(T,S\), \(S>0\), the noncommutative layer cake is \(D\log[S](T)=\int_0^\infty 1_{T-uS>0}\,du\). The commutation of that threshold projection with \(T-uS\) leads to Stottmeister's sharp \(\|[A,\log B]\|_1\le h_2(p)\) for \(0\le A\le B\), \(\operatorname{Tr}A=p,\operatorname{Tr}B=1\). Here \(h_2\) uses natural logs. Hirche–Tomamichel integrate scalar hockey-stick divergences against the curvature of a generating function. The finite-dimensional operator theorem and entropy bound are used in their stated setting in §6. For the Hamiltonian, the following single-operator identities suffice. [Supplied literature note, §§1–4](LIT_hockey_stick.md)

2. **Derived here, O1.** At anchor \(a\), Taylor integration gives \(f(s)=f(a)+(s-a)f'(a)+\int_a^\infty f''(g)(s-g)_+dg+\int_{-\infty}^a f''(g)(g-s)_+dg\). Integrating the indicator of an interval gives \((s-g)_+=\int_g^\infty 1_{s>v}dv\). The spectral theorem gives both operator formulas, initially on bounded spectral windows, then on vectors for which the integrals converge. For \(x\ne o\), integration by parts of the complex spectral measure gives \(U_t(x,o)=it\int e^{-itg}P_g(x,o)dg\). Total mass zero and finite first absolute moment justify this ordinary integral (Cauchy–Schwarz of the local spectral measures, with site vectors in the domain). On the diagonal subtract \(1_{g>0}I\) inside the integral and add \(I\) outside. Cesàro averaging the resulting off-diagonal square gives the kernel \(T^{-1}\int_0^T t^2 e^{-it(g-g')}dt\). Its oscillation scale is \(1/T\), with signed long tails, so truncation to \(|g-g'|<1/T\) needs an error bound.

3. **Derived here, O2.** For a spectral projection, \([V,P]=J[A,P]\). In the splitting \(P\oplus(1-P)\) the two off-diagonal blocks of the commutator are adjoints up to sign. Thus \(\|[A,P]\|=\|(1-P)AP\|\le4\), giving the proposed sample bound \(16J^2\) on the squared detuning-weighted column. The identity extends to bounded spectral functions, which preserve the domain of \(H\). The bound changes, e.g. \(\|[A,f(H)]\|\le 8\inf_c\|f-c\|_\infty\). For unbounded functions domain conditions are required. For a covariant spectral projection such as a fixed cut, in trace per site \(\tau(C)=\mathbb E C(o,o)\), \(\tau(|[A,P]|^2)=2\tau(PA(1-P)AP)\le2\min(\tau(PA^2),\tau((1-P)A^2))\le\tau(A^2)=4\). Hence the *expected* detuning-weighted squared column is at most \(4J^2\). Detuning of two iid sites carries no distance factor. There is also a bound after summing all atomic projections,
\[
 \mathbb E\sum_{x,E}(V_x-V_o)^2|P_{\{E\}}(x,o)|^2\le8J^2 .
\]
Indeed at time \(t\) the detuning-weighted sum for \(U_t\) equals \(J^2\tau(|[A,U_t]|^2)=2J^2(\tau(A^2)-\Re\tau(AU_t^*AU_t))\). In the trace Hilbert space the ordinary average of the last correlation converges to the squared norm of the invariant projection of \(A\), hence is nonnegative in the limit. Apply the scalar spectral Cesàro identity at each landing and then Fatou with the nonnegative random weights.

4. **Derived here, O3.** In an open box with coordinate \(X_j\), square the eigenbasis entries \((f(E_i)-f(E_k))X_{ik}\) and sum. This proves the Hilbert–Schmidt Lipschitz bound with constant one. Divide by the volume and take expanding boxes to obtain \(\mathbb E\sum_x x_j^2|f(H)_{xo}|^2\le2J^2\operatorname{Lip}(f)^2\) with \(o=0\). For detail, bounded continuous clipped functions converge on interior translates by strong resolvent convergence on the finitely supported core. Keep a finite displacement sum before Fatou. For general Lipschitz functions clip the energy argument and pass on site vectors by the spectral theorem. The right side counts at most two axial bonds per site. This includes the negative-part hockey stick. Symmetry and stationarity are for the infinite lattice.

5. **Derived here, O4.** In an open finite box \(H(\theta)=e^{i\theta X_j}He^{-i\theta X_j}\) has constant spectrum. Differentiate the sum of occupied eigenvalues twice at a cut off the spectrum. With \(v_j=i[H,X_j]\), internal pairs cancel, giving \(2\sum_{E_i<\gamma<E_k}|(v_j)_{ik}|^2/(E_k-E_i)=\operatorname{Tr}(P[X_j,[H,X_j]])\). The double commutator is \(+J\) times axial adjacency. A torus flux is a different perturbation and can have energy curvature. Passing to an infinite-volume zero-frequency formula also requires accounting for any limiting weight at zero. The finite twist argument below avoids a division by small gaps.

## 2. A collective spatial bound at a fixed cut

1. **Derived here.** Use dimensionless energies and let \(Q=e^{ik\cdot X}Pe^{-ik\cdot X}\), \(N=\tau(P(1-Q))=\tau((1-P)Q)\). The positive particle and hole measures, obtained by resolving \(Q\) above the cut and \(1-Q\) below it under the trace, each have mass \(N\) and density bounded by \(M\). Indeed their measures are dominated by the density of states. Conditional integration of a diagonal Green function \(1/(v_i-z-a_i)\) against the Gaussian gives \(\mathbb E\Im G_{ii}\le\pi M\), and Stieltjes inversion gives the density bound. Each measure costs at least \(N^2/(2M)\) in energy distance from the cut, by filling density \(M\) from distance zero outward. Therefore \(N^2/M\le\tau((\widetilde H-\gamma/\sigma)(Q-P))\).

2. **Derived here.** The potential drops out of this trace by equality of the diagonals. The hopping contribution is \(2h\sum_j c_j(1-\cos k_j)\), where \(c_j=\Re\tau(PS_j)\) for a unit translation \(S_j\). Reality eliminates the sine term. Since \(0\le P\le1\), \(c_j\le\tau((\Re S_j)_+)=1/\pi\) by the lattice Fourier transform. Also \(N=\sum_x(1-\cos(k\cdot x))\mathbb E|P(x,0)|^2\) by expanding \(\tau((P-Q)^2)\). Thus \(N\le\sqrt{Mh/\pi}\,|k|_2\). Average over \(k\sim N(0,(u/r)^2I_2)\). Its mean Euclidean length is \((u/r)\sqrt{\pi/2}\). This proves (1). Take \(u=1.6,r=11\) for the benchmark. This use of two dimensions is the radial Gaussian mean. The argument works in any dimension with the corresponding mean, and needs only a bounded density for one-site averaging.

## 3. Individual Fermi matrix elements and the atomic plateau

1. **Proved input.** At dimensionless \(z=E+i\eta\), write \(G=(\widetilde H-z)^{-1}\). The two-endpoint formula gives
\[
 \mathbb E|G_{xo}|^2\le \frac{\pi^2 M^2}{\eta}\,
            \frac{\kappa_*^2}{\sqrt{\kappa_*^2+\eta^2}}                 \tag{3}
\]
for any deterministic upper bound \(\kappa_*\) on the normalized effective hopping. The underlying conditional bound holds before averaging the depleted lattice. In its notation \(Y=(Y_o,Y_x)\) has endpoint block \(I_2\), and \((\widetilde H-z)Y\) is supported on the endpoints. For a real spatial multiplier \(F\) of endpoint difference one, \(|g|=|Y_o^T[\widetilde H,F]Y_x|\) and \(\kappa=|g|/\sqrt{\det Y^*Y}\). Subtracting the Hermitian projection of \(Y_x\) onto \(Y_o\) preserves the transpose pairing. [REPORT6 §3, (7)–(7a)](REPORT6.md) · [REVIEW6 §1](REVIEW6.md)

2. **Derived here, optimized coordinate.** Assign the \(d\) successive axial bond layers nonnegative coordinate increments of sum one, clipped outside the slab. The commutator norm is at most \(h\) times the norm of the weighted path adjacency on \(d+1\) vertices (unitary diagonal phases remove its skew signs). Let \(a=\lceil(d+1)/2\rceil,b=\lfloor(d+1)/2\rfloor\). Partition \([0,1]\) into \(a\) equal even-vertex intervals and separately \(b\) equal odd-vertex intervals, in path order within each parity. Assign each overlap length to the corresponding edge. For \(a=b\) these form a matching. For \(a=b+1\) each positive overlap joins neighbors by interlacing the division points. Row and column sums of the parity block are \(1/a,1/b\), so its norm is \(1/\sqrt{ab}\) by the Schur test and the constant-vector lower bound. Testing constant vectors likewise bounds below the norm for any choice of increments of sum one. Therefore \(k=h/\sqrt{ab}\) bounds \(\kappa\), improving \(2h/d\) at every distance. This optimality is for the axial multiplier norm step only.

3. **Derived here, interior resolvent estimate.** Suppose \(d\ge4\), choose \(1\le l<d/2\), orient the axial coordinate from 0 to \(d\), and use a cutoff \(w\) equal to one on \([l,d-l]\), zero outside \((0,d)\), linear on either ramp. For every linear combination \(y\) of the induced columns,
\[
 \eta\|wy\|\le\|(\widetilde H-z)wy\|=\|[\widetilde H,w]y\|
             \le (2h/l)\|y\|.
\]
Now place all the increments of \(F\) uniformly on the \(d-2l\) middle bonds. Both indices in its commutator lie in that middle slab. Apply the last estimate to \(Y_o\) and the orthogonalized second column separately. Division by their product norm gives \(\kappa\le L\min(1,(b_0/\eta)^2)\), \(L=2h/(d-2l), b_0=2h/l\). All multipliers are bounded and preserve the operator domain.

4. **Derived here, projection bound.** The scalar identity \(\int_0^\infty \Re(s-E-i\eta)^{-1}d\eta=(\pi/2)\operatorname{sgn}(s-E)\) gives \(P_{xo}=-\pi^{-1}\int_0^\infty (\Re G)_{xo}d\eta\) off diagonal, \(E=\gamma/\sigma\). Here \(\Re G=(G+G^*)/2\). Reality permits entrywise real parts. At the deterministic cut there is almost surely no local atom. Use spectral calculus for truncated integrals and Minkowski in disorder. By (3) the integrand in this norm, including \(1/\pi\), is at most \(M\min(\sqrt{k/\eta}, k/\eta,Lb_0^2/\eta^3)\). Split at \(k\) and \(c=b_0\sqrt{L/k}\ge k\). Integration proves
\[
 \boxed{\mathbb E|P_{xo}|^2\le
      M^2k^2\,[5/2+\log(c/k)]^2.}                                    \tag{4}
\]
The continuous minimum of \(c\) occurs at \(l=d/3\). Testing the two adjacent admissible integers gives the discrete optimum and keeps \(c/k\) bounded. At \(d=11,100\), choose \(l=4,33\) for benchmark bounds of 0.01528 and 0.000203, respectively. For any distance there is also the projection bound \(1/4\) from \(\|P-I/2\|=1/2\). These estimates and the middle-slab proof work for higher-dimensional hypercubic lattices. The two independent bounded-density endpoints and the axial hopping enter separately.

5. **Derived here, single levels.** A fixed deterministic energy carries zero expected atomic mass. A random selected eigenvalue has expected squared matrix element at most the entire atomic sum \(\Pi_{xo}\). In dimensionless energy an interval \(I\) has
\[
 \Pi_I(x,o)=\mathbb E\sum_{E_i\in I}|P_{\{E_i\}}(x,o)|^2\le |I| k/2. \tag{5}
\]
Sum over distinct energies here and below. Integrate \(\eta\mathbb E|G_{xo}|^2/\pi\) over \(I\), use (3), \(\pi M^2=1/2\), then take the Abel limit. Against the two spectral measures the integral tends to the atomic diagonal in \(I\), by the disjoint-pole argument of REPORT2 §7. Deterministic endpoints have zero mass. The full resolvent, including the lattice between the endpoints, enters (3).

6. **Derived here, removing the plateau logarithm.** With \(e=5+12h\), \(Q_0=4/(.96\,12^{3/4})<1\), the reviewed tail-band estimate bounds exterior mass at axial distance at least \(d\) by \(|I|M Q_0^d/(1-Q_0)\) for bounded intervals in either tail. For \(K\ge e\), split the real line at \(\pm e,\pm K\). Equations (5) and the Gaussian root spectral tail give
\[
 \Pi_{xo}\le e k+2(K-e) M Q_0^d/(1-Q_0)+2e^{-(K-4h)^2/2}.             \tag{6}
\]
Choose \(K=e+d\) for \(O_h(1/d)\). At the benchmark the certified choice \(e=4,Q_0=0.854834\) also works (the cavity walk sum starts at length \(d\)). Taking \(K=12,d=100\) gives less than 0.03432. This last result combines the cut estimate with a genuinely spatial high-energy input. [REPORT2 §7](REPORT2.md) · [REPORT4 §4](REPORT4.md)

7. **Derived here, obstruction.** Equation (4) integrates the *amplitude* over imaginary energy before squaring. In (5) the square comes first, and the factor \(\eta\) survives at the atomic poles. The middle-slab estimate tends to its trivial branch as \(\eta\downarrow0\). A staircase with many small jumps can have a small signed partial sum and a large sum of squared jumps. Resolving the jumps needs joint energy and distance information. Summing \(1/d\) over shells of size \(8d\) supplies no tail control. In infinite volume the escape is \(1-\sum_{x\in B_R}\Pi_{xo}\), which includes continuous root mass. Even a decaying bound on the exterior *atomic* sum alone would not dispose of that mass. The commutator steps do not distinguish two from three dimensions. Weak-disorder metallic behavior in the standard three-dimensional model is a physical expectation, not an input theorem here.

## 4. Energy-cut interference with explicit constants

1. **Derived here, a size-independent window estimate.** Work in physical energy units with \(W=M/\sigma\). Set \(a_i=\gamma-E_i>0,\ b_j=E_j-\gamma>0,\ g=a_i+b_j\). With real eigenvectors and a real observation projection \(D\), the cross term is \(2\sum_{ij} u_i(o)u_j(o)D_{ij}\sin(Tg)/(Tg)\). Across the cut \(D\) may be replaced by \(D-I/2\), of norm \(1/2\). For any \(s\ge0\), the modulus of the sum with kernel \(e^{-sg}e^{itg}\) is bounded by \(1/2\) times the product of the norms of the two band vectors \(e^{-s|H-\gamma|}P_\pm\delta_o\). Phases are unitary on each band. AM–GM and one-site averaging bound the expected product by \(\min(1/2,W/(2s))\). This estimate applies to real or imaginary parts, with the absolute value inside the disorder expectation.

2. **Derived here.** For \(S>0\) use the positive gap layer \(1/g=\int_0^\infty e^{-sg}ds\) in the exact identity
\[
 \frac{\sin(Tg)}g=\int_0^S e^{-sg}\sin(Tg)\,ds+
                       e^{-Sg}\int_0^T\cos(tg)\,dt.                  \tag{7}
\]
Apply step 1 to both terms and take \(S=T\). Integration proves (2). The trivial cross bound \(1/2\) holds also at small \(T\). The spectral-theorem proof works directly on the lattice. Orthogonality makes the signed errors for complementary observation projections opposites. Reflection of energies at \(\gamma=0\) then identifies the benchmark mean escape with twice its lower-band part to the stated tolerance, also below 0.000481 at \(JT=2048\). [Energy-reflection argument in REPORT3 §8](REPORT3.md)

3. **Derived here, a pure \(1/T\) bound.** For a set projection \(D\) of rank \(m\), let
\(\chi_D=2\mathbb E\sum_{i-,j+}|D_{ij}|^2/g\). Write \(C_1=1\) and for \(m\ge2\) set
\[
 C_m=\min\{\sqrt m,\ 1+\sqrt e\log2+\log\sqrt{2m/\pi}\}.
 \qquad
 \chi_D\le m W C_m,\qquad
 \mathbb E|\text{cross contribution}|\le W\sqrt{m C_m}/T .            \tag{8}
\]
In (8), \(\sqrt e=\exp(1/2)\). To prove the second assertion apply Cauchy–Schwarz across level pairs and disorder, with the root susceptibility \(\chi_o\le W\) from REPORT3. The same report gives the first entry \(\sqrt m\) in the minimum. The new entry uses Gaussian analyticity at a *fixed energy cut*.

4. **Derived here, curvature calculation for (8).** Write \(G_D=D(H-\gamma-i\eta)^{-1}D\) on the observed subspace. Replace the decreasing occupation step by \(f_\epsilon(s)=1/2-\pi^{-1}\int_\epsilon^\infty\Re(s-\gamma-i\eta)^{-1}d\eta\). Differentiating \(\operatorname{Tr}D f_\epsilon(H+vD)\) at \(v=0\) gives \(\pi^{-1}\int_\epsilon^\infty\Re\operatorname{Tr}G_D^2\,d\eta\). In the eigenbasis the negative derivative is the sum of \(-f_\epsilon^{[1]}(E_i,E_j)|D_{ij}|^2\), including the derivative on the diagonal. Every summand is nonnegative. Taking \(\epsilon\downarrow0\) and Fatou bounds \(\chi_D\) by \(\pi^{-1}\int_0^\infty|\mathbb E\operatorname{Tr}G_D^2|d\eta\). The following integrable majorant justifies the limit.

5. **Derived here, contour shift.** For a shift \(v_i\mapsto v_i-i\alpha\) on all \(m\) observed sites, Gaussian contour translation costs \(e^{m\alpha^2/(2\sigma^2)}\) in absolute expectation. The integrand is analytic in the lower half-planes and bounded at fixed \(\eta>0\). Gaussian decay removes the vertical edges. For the shifted inverse, the imaginary-part resolvent identity gives
\((\eta+\alpha)\operatorname{Tr}G_D^*G_D\le\operatorname{Tr}\Im G_D\).
One-site averaging still gives \(\mathbb E\Im G_{ii}\le\pi W\) against the original real Gaussians since the scalar inverse has its pole in the upper half-plane. In particular,
\[
 |\mathbb E\operatorname{Tr}G_D^2|
 \le e^{m\alpha^2/(2\sigma^2)}m\pi W/(\eta+\alpha)
\]
for the original unshifted expectation on the left. Also \(|\mathbb E\operatorname{Tr}G_D^2|\le m/\eta^2\). Set \(a=\sigma/\sqrt m,\ b=1/(\pi W)\). For \(m\ge2\), \(a<b\). Use \(\alpha=a\) from 0 to \(a\), zero shift from \(a\) to \(b\), and the last bound thereafter. The three integrals divided by \(m\pi W\) are bounded by \(\sqrt e\log2,\log(b/a),1\). This proves (8) on boxes. For finite observation sets the cross-window bound passes by strong resolvent convergence. For \(m=441\) it gives \(8.082/(JT)\) at the benchmark. Equation (2) is stronger at the two quoted windows.

## 5. Time averaging and current-weighted small gaps

1. **Derived here.** Define the finite positive joint spectral measure of the current by \(C_j(dE,dE')=\tau(P(dE)v_jP(dE')v_j)\), equivalently the joint measure of left and right multiplication by \(H\) on the current vector in the trace Hilbert space. Let \(\nu_j\) be its pushforward under \(\omega=E-E'\). Its mass is \(2J^2\). Resolving the commutator of the unitary into spectral layers, or integrating \([X_j,U_t]\) by Duhamel, gives the divided difference of \(e^{-itE}\) multiplying the current. In the trace Hilbert space the squared norm equals the spatial second moment of the column. This obtains the position observable associated to O1 with the oscillatory kernel retained exactly. In physical units,
\[
 \sum_x x_j^2\bar p_T(x)=\int K_T(\omega)d\nu_j(\omega),\qquad
 K_T(\omega)=\frac{2(1-\operatorname{sinc}(T\omega))}{\omega^2},
 \qquad K_T(0)=T^2/3 .                                                \tag{9}
\]
These averaged populations already include disorder expectation. The bounded commutator of position with \(H\) justifies Duhamel on the site core and its bounded extension. Left and right spectral multiplication also supplies the formula in the presence of continuous spectrum or weight on the diagonal.

2. **Derived here.** The pointwise bound \(K_T\le\min(T^2/3,4/\omega^2)\) gives mean-square Euclidean displacement at most \(4J^2T^2/3\), and square or disc escape requiring \(|x|_2\ge r\) at most \(\min(1,4J^2T^2/(3r^2))\). For a half-plane \(x_1\ge r>0\) reflection gives \(J^2T^2/(3r^2)\). These statements hold throughout the averaging window with its region held fixed. The instantaneous moments are bounded by \(2J^2t^2\) per coordinate.

3. **Derived here, criterion.** If \(\nu_j([-s,s])\le D_j s\) for all \(s>0\), layer integration of that minimum gives \(4D_jT/\sqrt3\) for the corresponding coordinate in (9). Indeed its superlevel length in frequency extends to \(2/\sqrt u\) at heights \(0<u<T^2/3\). A bound only near zero suffices after adding the bounded high-frequency contribution. Conversely \(K_T\ge19T^2/60\) on \(|T\omega|\le1\) by Taylor's inequality for the sinc. An upper moment bound \(A_jT\) entails \(\nu_j([-1/T,1/T])\le 60A_j/(19T)\). This criterion concerns diffusive *moments*. The escape-only statement is weaker. The measure is the energy-integrated current correlation relevant to conductivity. Bounded symmetric density at frequency zero in this cumulative sense suffices without pointwise absolute continuity.

4. **Derived limitation.** Wegner averaging controls either energy marginal (using bounded current). Bounded marginals permit even a joint measure supported on \(E=E'\). The finite-cut sum rule weighs only pairs straddling a cut. Integrating the cut over its location supplies an interval of length \(|E-E'|\), cancelling the inverse gap rather than bounding the mass of a narrow gap strip. These inputs establish no finite \(D_j\) at the benchmark. No claim of superdiffusion, or of impossibility of a different proof using the Gaussian law, follows. In the previously certified strong-disorder range the independent uniform spatial bound already implies bounded moments. [REPORT4 §3](REPORT4.md)

5. **Derived here, the small-gap estimate that two-site averaging actually gives.** For one oriented bond \(b=(x,y)\), let \(j_b=iJ(|x\rangle\langle y|-|y\rangle\langle x|)\) and use the ordinary trace. For \(I\) of finite length and \(P_I=1_I(H)\), real symmetry gives
\[
 \mathbb E\operatorname{Tr}(P_I j_bP_I j_b)
 =2J^2\mathbb E\det(P_I|_{\{x,y\}})\le2\pi^2J^2W^2|I|^2.
\]
The determinant here is of the two-site compression. At the interval midpoint with \(\eta=|I|/2\), \(P_I\le |I|\Im G\) by scalar calculus. The two-site inverse has the form \((\operatorname{diag}(u,v)-S)^{-1}\) with \(B=\Im S>0\) independent of the two potentials. Its imaginary-part determinant is \(\det B/|\det(\operatorname{diag}(u,v)-S)|^2\). For fixed \(v\), factor the denominator using the Schur pole \(\xi=S_{11}+S_{12}(v-S_{22})^{-1}S_{21}\). With \(w=(1,(v-S_{22})^{-1}S_{21})^T\), \(\Im\xi=w^*Bw\ge\det B/B_{22}\). Flat integration first in \(u\) therefore bounds the result by \(\pi B_{22}/|v-S_{22}|^2\), whose integral is \(\pi^2\). Two Gaussian densities cost \(W^2\). This proves the bound, including on the lattice at positive \(\eta\).

6. **Derived here, where spatial correlations enter.** Restrict both energies of this one-bond measure to \([-K,K]\) and their gap to \([-s,s]\). Partition the first energy into at most \(\lceil2K/s\rceil\) intervals of length at most \(s\). Both energies then belong to an enlarged interval of length \(3s\). The one-bond strip has mass at most \(18\pi^2J^2W^2s^2\lceil2K/s\rceil\), linear in \(s\) at each fixed \(K>0\). The current in (9) is a sum of all parallel bond currents. Its squared matrix element contains cross terms between distinct bonds. The one-bond bound and Cauchy–Schwarz on these terms allow an extra factor of the volume after trace normalization. Controlling the spatial sum of these correlations, and the energy tails with uniform constants, would turn the local bound into the transport estimate.

## 6. Four further uses of the layer cake

### F1. Entropy of the quenched ensemble

1. **Derived here, exact reduction.** Write \(\rho_V(t)=U_V(t)|o\rangle\langle o|U_V(t)^*\), \(B=\mathbb E\rho_V(t)\), \(D_x=|x\rangle\langle x|\), \(C_x=\mathbb E[V_x\rho_V(t)]\). In a finite box
\[
 \dot B=-i[-JA,B]-i\sum_x[D_x,C_x].
\]
The common hopping drops out of \(\dot S=-\operatorname{Tr}\dot B\log B\). Conditioning on the sign of one potential leaves many different Hamiltonians within each class. The two conditional states do not in general have unitary dynamics under a pair of fixed Hamiltonians. Instead use the scalar layer cake for each \(V_x\). Its exact representation is
\(C_x=\int_0^\infty(A_{x,+,s}-A_{x,-,s})ds\) with \(A_{x,\pm,s}=\mathbb E[1_{\{\pm V_x>s\}}\rho_V(t)]\). These satisfy \(0\le A\le B\), \(\operatorname{Tr}A=p_s=\Pr(V_x>s)\). The entropy integrand pairs the commutator \([A,\log B]\) with \(D_x-I/2\), of norm \(1/2\). Stottmeister therefore gives on \(n\) sites
\[
 |\dot S|\le n\int_0^\infty h_2(p_s)\,ds .
\]
This is an explicit Gaussian integral constant times \(n\sigma\). It is finite by Gaussian decay and has no finite infinite-volume limit. For regularization in finite dimension divide both \(B+\epsilon I\) and \(A\) by \(\operatorname{Tr}(B+\epsilon I)\), apply the theorem and take \(\epsilon\downarrow0\) to recover the displayed bound. Equivalently one can work on the support in the unregularized trace pairing.

2. **Derived here, local rate.** Put \(p_x^V=(\rho_V)_{xx}\), \(p_x=B_{xx}\), and \(L=\log B\) on its support. For arbitrary real constants \(\alpha_x,c_x\), which can depend on \(B,t\),
\[
 |\dot S|\le 2\sum_x
 \sqrt{\mathbb E[(V_x-\alpha_x)^2 p_x^V]}\,
 \sqrt{\langle x|(L-c_x)B(L-c_x)|x\rangle}.                         \tag{10}
\]
Indeed the derivative is a sum of imaginary parts of \(\mathbb E V_x\langle x|\rho_V L|x\rangle\). Centering \(V_x\) adds a multiple of the real diagonal of \(BL\). Centering \(L\) adds another real quantity. Cauchy–Schwarz first in the positive state and then in disorder gives (10). For \(p_x>0\) the optimal centers in these factors are \(\mathbb E[V_xp_x^V]/p_x\) and \((BL)_{xx}/p_x\). A zero-occupation site contributes zero. The threshold-resolved form also bounds each \(|\operatorname{Tr}D_x[A,L]|\) by the minimum of \(h_2(p_s)/2\) and \(2\sqrt{A_{xx}\langle x|(L-c_x)B(L-c_x)|x\rangle}\), since \(A\le B\). Steps 1–2 hold for mixed initial states whenever the pairings exist. The first factor in (10) accounts for the covariance between occupation and potential. Substituting unconditioned Gaussian variance at each occupied site would discard that dependence.

3. **Derived here, finite rate on the lattice.** Taking \(\alpha_x=0,c_x=-S(B)\) gives the convenient global bound \(2(\sqrt{\sigma^2+4J^2}+4J)\sqrt{\operatorname{Tr}B(\log B+S(B))^2}\). In fact \((\mathbb E\|V U_V\delta_o\|^2)^{1/2}\le(\mathbb E\|H\delta_o\|^2)^{1/2}+4J\) by conservation and Minkowski. For justification at small eigenvalues, use \(L_\epsilon=\log(B+\epsilon I)\) as the entropy derivative, up to a scalar, of the regularized scalar primitive. On compact time intervals the interaction-picture hopping expansion gives \(|(U_V)_{xo}|\le\exp(4eJ|t|-|x-o|_1)\), since a hop changes the distance by at most one. Hence \(\operatorname{Tr}B^{1/2}\le\sum_x\sqrt{p_x}<\infty\) uniformly there by diagonal Jensen. This controls both the entropy and \(\operatorname{Tr}B|\log B|^2\) tails uniformly at small eigenvalues, since \(s^{1/2}|\log s|^2\to0\). The derivative identity for the regularized trace follows from trace-norm differentiability of \(B\) by the Schrödinger equation and the preceding energy bound. Integrate first in time, then take the regularization away by dominated convergence. This gives (10) a.e. in time on the lattice. The centered site estimates also follow directly by Cauchy–Schwarz in the limiting trace pairing. No differentiability at changes of rank is needed.

4. **Derived here, large times.** Dephasing in position increases entropy. Relative entropy against the classical probability proportional to \(e^{-a|x-o|_1}\) and the instantaneous moment in §5 give
\[
 S(B)\le 2\log\coth(a/2)+2\sqrt2\,aJ|t|,\qquad a>0.                 \tag{11}
\]
For \(a=(1+J|t|)^{-1}\), this is at most \(2\log(3+2J|t|)+2\sqrt2\), since \(\coth(a/2)\le1+2/a\). This is an all-disorder logarithmic *upper envelope*. In the certified regime \(\sigma/J\ge11.85\), use the explicit constants \(U_0,\beta=-\tfrac12\log q>0\) from REPORT4 (6). Summing its tail gives \(\mathbb E_{\rm landing}|x-o|_1\le 2U_0/(e^\beta-1)\) uniformly in time. Thus the right side of (11) also holds with its last term replaced by \(2aU_0/(e^\beta-1)\). This proves bounded entropy there. Constancy of a limiting entropy, monotone growth, and a logarithmic pre-saturation asymptotic do not follow. REPORT5's law concerns populations in specified windows and a strong-disorder limit. [REPORT4 §3](REPORT4.md) · [REPORT5, results and §1](REPORT5.md)

### F2. Shape-free retention

1. **Derived here.** List the eigenvalues \(\lambda_i\) of any trace-class state \(B\) in descending order. For integer \(m\ge1\),
\[
 K_m(B)=\sup_{\operatorname{rank}D=m}\operatorname{Tr}DB
       =\sum_{i\le m}\lambda_i
       =\inf_{\gamma\ge0}\{\operatorname{Tr}(B-\gamma I)_++m\gamma\}.
\]
Order the eigenvalues to maximize the linear objective, then choose \(\gamma\) between the \(m\)-th and \((m+1)\)-st eigenvalues. The hockey stick at one threshold alone is insufficient. Every \(m\)-site box has escape at least \(1-K_m\). Arbitrary subspaces include coherent superpositions across the entire lattice.

2. **Derived here.** For the *Cesàro state* \(\bar B_T\), the Hilbert–Schmidt mean ergodic theorem sample by sample and bounded convergence give convergence in mean-state Hilbert–Schmidt norm to
\(B_*=\mathbb E\sum_E P_E|o\rangle\langle o|P_E\).
Indeed the invariant Hilbert–Schmidt part is supported on equal-energy atoms by the product spectral measure, with whole eigenspaces at degeneracies. Consequently \(K_m(\bar B_T)\to K_m(B_*)\) by the \(\sqrt m\)-Lipschitz bound in that norm. At \(\gamma>0\) the hockey sticks converge too, since an optimizing projection has rank at most \(1/\gamma\) for subnormalized inputs. Continuous root mass can be lost in this norm. The eigenvalues of \(B_*\) need off-diagonal ensemble data in addition to the known diagonal \(\Pi_{xo}\). This limit does not interchange optimization separately at each instantaneous time with Cesàro averaging.

3. **Derived here.** For any optimizing projection \(D\) commuting with \(B\), the derivative of its linear functional satisfies
\[
 |\operatorname{Tr}D\dot B|\le
  2(\sqrt{\sigma^2+4J^2}+4J)\sqrt{k(1-k)},\qquad k=\operatorname{Tr}DB .
\]
The common hopping cancels. Center \(D\) by \(kI\) and apply Cauchy–Schwarz to the potential commutator using §6 F1 step 3. This controls the a.e. derivative of \(K_m\) by the variational formula (at ties, each active slope obeys the same bound). The same argument applies to active slopes of the positive-threshold hockey stick with its occupied trace \(k\). It controls short-time change. It supplies no plateau spectrum or log-time law. Projection onto a prescribed box is simpler for a spatial retention upper estimate because shape-free optimization changes the direction of the escape inequality.

4. **Derived here, a scalar return bound for shape-free retention.** There is a shortcut for upper bounds. Jensen for the squared Hilbert–Schmidt norm and the group property for each sample give
\[
 \operatorname{Tr}\bar B_T^2\le
 \frac{2}{T^2}\int_0^T (T-t)p_t(o)\,dt,\qquad
 \operatorname{Tr}B_*^2\le\Pi_{oo}.
\]
Indeed the overlap of the two rank-one sample states at times \(s,u\) is the sample return probability at \(s-u\). Integration proves the first inequality and triangular averaging gives the second. Thus \(K_m(B_*)\le\min(1,\sqrt{m\Pi_{oo}})\), and \(\operatorname{Tr}(B_*-\gamma I)_+\le\Pi_{oo}/(4\gamma)\) from \((z-\gamma)_+\le z^2/(4\gamma)\). At the benchmark, even an optimally chosen one-dimensional subspace has limiting Cesàro retention below 0.70024, and a two-dimensional one below 0.99029. The corresponding bounds at \(m=441\) give no improvement. [Reviewed benchmark return cap of 0.490328](REPORT4.md)

### F3. What an exact scalar weak-tail recursion gives

1. **Derived here.** In dimensionless units a pivot conditional on its depleted shift satisfies
\[
 \Pr\{h/|v-z|>t\mid z\}\le\min(1,a/t),\qquad a=2Mh .
\]
This follows by integrating the Gaussian over an interval of length at most \(2h/t\). Integrating \(s t^{s-1}\) gives \(a^s/(1-s)\) for \(0<s<1\). If \(a<e^{-1}\), optimization gives \(s=1-1/\log(1/a)\) and \(ea\log(1/a)\). The true centered Gaussian pivot moment has the same leading coefficient for this optimization because the density at its pole is \(M\).

2. **Derived here, obstruction even without moments.** The envelope is the exact law of \(W=a e^Y\), \(Y\) exponential of mean one. For a sequence with each conditional tail bounded by this envelope, successive quantile couplings dominate its product by a product of independent such \(W\)'s. The upper envelope itself is admissible given just the conditional inequalities. This comparison refers to a putative scalar recursion with that filtration, not to an independence assertion about actual Schur pivots. For \(a<1\), the exact tail for \(d\) envelope factors is
\[
 \Pr\{\textstyle\prod_{j=1}^d W_j>1\}
 =a^d\sum_{k=0}^{d-1}\frac{(d\log(1/a))^k}{k!}.                    \tag{12}
\]
Integrating the gamma density for \(\sum Y_j\) proves this equality. At fixed \(d\), divide by \(h^d\log^{d-1}(1/h)\) and send \(h\) to zero. The coefficient is \((2M)^d d^{d-1}/(d-1)!\). Its \(d\)-th root tends to \(2Me=e\sqrt{2/\pi}\). Thus even exact product tails admit the same excess factor \(e/2\) over \(4M=\sqrt{8/\pi}\). This is an obstruction to extracting the smaller coefficient from these scalar weak bounds alone. It uses no few-site Hamiltonian and makes no comparison of a single product event with the actual plateau as an equality.

3. **Proved input and scope.** The sharp plateau coefficient is for the ordered limits \(h\downarrow0\) at fixed \(d\), then \(d\to\infty\). The bridge volume includes return and endpoint normalization constraints on neighboring logarithmic heights. The scalar weak estimate contains neither those constraints nor interference between alternative lattice paths. I obtain no improvement of 11.85. Even a sharp iterated-limit coefficient would require a fixed-disorder remainder and path-count control before it could certify a threshold. [REPORT2 (13)–(14)](REPORT2.md) · [REPORT4 §§1–3](REPORT4.md)

### F4. The plateau as the corner of the Fermi energy

1. **Derived here, distributional identity in a finite box.** Put \(F_\gamma=\sum_i\min(E_i-\gamma,0)\), \(n_x=(P_\gamma)_{xx}\). The first derivative in \(V_x\) is \(n_x\) away from crossings. Write \(a_{ij}^x=u_i(x)u_j(x)\) for real normalized eigenvectors. Differentiating the eigenvectors and the indicator gives
\[
 -\partial_{V_y} n_x=\chi_{xy}(\gamma)+\pi_{xy}(\gamma),\quad
 \chi_{xy}=2\sum_{E_i<\gamma<E_j}\frac{a_{ij}^x a_{ij}^y}{E_j-E_i},
 \quad \pi_{xy}=\sum_i\delta(\gamma-E_i)|u_i(x)u_i(y)|^2.            \tag{13}
\]
One rigorous derivation is to test against a smooth compactly supported function of \(\gamma\) first. The resulting smooth occupation has the usual divided-difference derivative, with the diagonal derivative contributing the last term. Simplicity holds a.s. on boxes with independent continuous site laws. The two matrices are positive semidefinite as quadratic forms at each cut in the measure sense, but \(\chi_{xy}\) need not have either sign for a specified pair. Gaussian integration by parts proves the proposed sign and normalization:
\(\mathbb E(\chi_{xy}+\pi_{xy})=-\sigma^{-2}\mathbb E[V_y n_x]\).

2. **Derived here, two checks and a limitation.** Integrating (13) in \(\gamma\) gives \(\int\pi_{xy}d\gamma=\sum_E|P_E(x,y)|^2\) and \(\int\chi_{xy}d\gamma=\delta_{xy}-\int\pi_{xy}d\gamma\) sample by sample, the latter by orthonormal completeness. The integrated Gaussian right hand side is exactly \(\delta_{xy}\). Subtract the potential-independent reference \(1_{\{\gamma>0\}}\), integrate \(n_x-1_{\{\gamma>0\}}\) to get \(-H_{xx}\), and use the Gaussian covariance. Also, at each cut, orthonormality of \(V_y/\sigma\) in disorder \(L^2\) gives
\[
 \sum_y\left|\sigma^{-2}\mathbb E[V_y n_x]\right|^2
 \le \operatorname{Var}(n_x)/\sigma^2\le 1/(4\sigma^2).
\]
This last bound, and the integrated covariance identity, hold directly on the infinite lattice. The finite-box decomposition into corners need not commute with the thermodynamic limit. A sequence of corner measures may include levels that contribute to continuous spectrum in the limit.

3. **Derived here, spatial decay of the one-projection response.** For \(x\ne y\) there is also a pointwise bound
\[
 \big|\sigma^{-2}\mathbb E[V_y n_x(\gamma)]\big|
           \le 2M\sqrt e\,k/\sigma,                                  \tag{14}
\]
where \(k\) is the optimized endpoint constant in §3 for this pair. To see it, use dimensionless energies and the smoothed occupation from §4, step 4. Gaussian integration by parts expresses its covariance with \(v_y\) through \(\pi^{-1}\int_\epsilon^\infty \Re\mathbb E G_{xy}^2\,d\eta\), up to sign. Shifting the two endpoint Gaussians by \(-i\) costs \(e\). The two-site compressed shifted inverse has norm at most one by the imaginary-part resolvent inequality. Thus the integrand before \(1/\pi\) is bounded by \(e\). Independently (3) bounds it by \(\pi^2M^2 k^2/\eta^2\). The integral of their minimum is \(2\pi M\sqrt e\,k\). Send \(\epsilon\) to zero and take the box limit by bounded convergence of the occupations against the integrable \(v_y\). This proves algebraic decay and the preceding square-summability bound. Absolute summability or exponential decay at all disorders has not been established here. Even short range of the *sum* in (13) would allow cancellation between an atomic intensity and the smooth response. Its integrated value off the diagonal illustrates that cancellation exactly. It gives no further benchmark escape interval.

All benchmark numbers newly reported above are evaluations of displayed analytic upper bounds. No disorder simulation was used.

**Question for the owner.** Would a certified improvement of the two-pivot tail coefficient at fixed strong disorder meet your next target, or should the next theorem narrow the central-band escape interval at the benchmark?
