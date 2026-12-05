# Report 54. Density transfer, return and collision on the square lattice

These proofs and deterministic calculations are submitted for checking by a referee of a different model. Node status remains as recorded in `dag.md`.

## 1. Summary

1. **PROVED.** The population map multiplies a density wave by the real, square-symmetric characteristic function \(F(q,t)\). The sharp second-moment bound for square-symmetric lattice laws is \(1-F\le [2-\cos q_1-\cos q_2]\mathfrak M_2\). An average of \(1-F\) over frequencies of scale \(1/(R+1)\), with an explicit positive weight, bounds escape from the diamond. Return and collision integrate \(F\) and \(F^2\), respectively.
2. **FALSE / PROVED.** Existence of all ordinary-time Fourier limits does not imply tightness. Tightness is equivalent to unit plateau mass and gives uniform convergence to its transform. With a mass defect \(m\), ordinary-time cluster values are within \(m\) of that transform. At every \(q\) the Cesàro and Abel limits exist and equal a temporal gap atom \(K(q)\). The defect in these limits is between \(0\) and \(m\). The squared norm of the averaged landing law has a limit even if the limiting mass is deficient.
3. **PROVED (deterministic).** Replaying the checked Gaussian-space propagation with site masses gives finite-time intervals, including \(F((\pi,0),1/J)\in[-0.00987,-0.00199]\). The budget and escape certificates extend the grid to \(Jt=4.700\), where the \(\pi/16\) axis and diagonal lower endpoints are \(0.73124\) and \(0.46249\). Large-\(q\) intervals at late grid times can be the full \([-1,1]\). The archive did not record site masses.
4. **PROVED.** At \(\sigma/J=2.309\), \(p_t(o)>7\cdot10^{-16}\) and collision exceeds \(6.968\cdot10^{-12}\) for every \(t\). Every Cesàro limit and every positive-rate Abel multiplier is at least \(7\cdot10^{-16}\), including the imbalance. The checkerboard atom is below \(0.657116\). The instantaneous imbalance has no certified positive floor here. The return plateau lies in \([0.000011643517,0.43920983]\) by `z-table`.
5. **NUMERICS / PROVED.** REPORT51’s age-and-prefix sampler gives sampled Fourier and local observables at the four clock rates, with paired radius-11 patch comparisons. Eight fixed-field, positive-rate calculations give certified intervals for all requested modes and return, and separate brackets for the two meanings of Abel collision. Finite-query plateau obstruction applies to quenched return and to the collision of the quenched Abel law at zero clock rate.
6. **PROVED / NUMERICS.** The leading fixed-hopping-time, Cesàro-window and plateau formulas all involve \(4-2\cos q_1-2\cos q_2\), with the remainders below. At \(\sigma/J=1000\) and \(Jt=0.05\), the fixed-time uniform \(\ell^1\) remainder is less than \(8.36\cdot10^{-5}\), and a sampled two-dimensional patch agrees at the reported precision. The moderate-disorder patch plateau comparison is sampled.

## 2. Notation

\(J,\sigma>0\), \(o=(0,0)\), and \(p_t(x)=\mathbb E|\langle x,e^{-itH}o\rangle|^2\) are the dictionary's. Torus integration uses \(dm=dq/(2\pi)^2\) on \([-\pi,\pi]^2\). A bar denotes a time average over \([0,T]\). A superscript \(\lambda\) denotes averaging with \(\lambda e^{-\lambda t}dt\) on \([0,\infty)\). Logarithms and time cutoffs below are in the units shown.

| Symbol | Use here and relation to the dictionary |
|---|---|
| \(B_R\), \(P_R\) | Unchanged, the sup-norm square and its escape. |
| \(D_R\), \(A_R(t)\) | The brief's \(\ell^1\) ball and its escape. In particular \(A_{10}\) is a diamond escape. |
| \(F(q,t)\), \(r_t\), \(C_t\) | Fourier multiplier, \(p_t(o)\), \(\sum_x p_t(x)^2\). |
| \(p^\lambda\), \(C(p^\lambda)\), \(C^\lambda\) | Abel landing law, its collision probability, and \(\lambda\int e^{-\lambda t}C_t\,dt\), respectively. |
| \(\Pi_{xo}\), \(M_\Pi\), \(m_0\) | Dictionary's atomic population, its total mass, and \(1-M_\Pi\). The symbol \(M\) with no subscript is still \(1/\sqrt{2\pi}\). |
| \(z,w,\mathfrak M_2\) | \(z=J|t|,\ w=\sigma/J,\ \mathfrak M_2=\sum_x x_1^2 p_t(x)\), as in `fc-budget`. |
| \(\mu_q, K(q)\) | Probability law of the temporal energy gap for this observable and its atom at zero. |
| \(c_q(x)\), \(d_q\) | \(c_q(x)=(\cos(q_1x_1)\cos(q_2x_2)+\cos(q_1x_2)\cos(q_2x_1))/2\), and \(d_q=4-2\cos q_1-2\cos q_2\). |

## 3. Proofs

### 3.1. The multiplier, moments and diamond escape

**Statement.** For the population map on \(\ell^\infty(\mathbb Z^2)\), \(x\mapsto e^{iq\cdot x}\) is an eigenvector with eigenvalue \(F(q,t)\). For \(R\in\mathbb N_0\), let \(d=R+1\), put \(b(q)=d_q/2\), and let \(a_{\rm in}^{-},a_{\rm in}^{+}\) and \(a_{\rm out}^{-},a_{\rm out}^{+}\) be the infima and suprema of \(1-c_q(x)\) inside and outside \(D_R\). Then
\[
\begin{split}
0\le 1-F(q,t)&\le b(q)\mathfrak M_2(z)\le \tfrac12|q|_2^2\mathfrak M_2(z),\\
(1-A_R)a_{\rm in}^{-}+A_R a_{\rm out}^{-}
&\le 1-F(q,t)\le (1-A_R)a_{\rm in}^{+}+A_R a_{\rm out}^{+}.
\end{split}
\tag{1}
\]
The right side of the second line is at most \(2A_R+(1-A_R)\min(2,R^2|q|_\infty^2/2)\). In particular when \(a_{\rm out}^{-}>0\), \(A_R\le(1-F)/a_{\rm out}^{-}\). There is also a frequency-averaged bound, with no restriction on the phase at infinity, given in step 4.

**⟨1⟩1. Population map and symmetries.** Stationarity under translation gives the averaged column from launch \(y\) as \(p_t(x-y)\), with sum one by unitarity. The convolution series for any bounded input converges absolutely at each site. Inserting the plane wave and setting \(u=x-y\) yields \(e^{iq\cdot x}\sum_u e^{-iq\cdot u}p_t(u)\). Reflections and the exchange of axes preserve \(p_t\), so \(F=\sum c_qp_t\) and is real. At \(q=(\pi,\pi)\) the sign is \((-1)^{x_1+x_2}\). The eigenvector statement is for populations after taking the output diagonal. For full bounded-operator conjugation of the diagonal wave, the derivative of an adjacent matrix entry at \(t=0\) is the corresponding entry of \(-i[-JA,\operatorname{diag}(e^{iq\cdot x})]\), generally nonzero. The derivative follows on basis vectors in the Hamiltonian domain and passes through the expectation using the first absolute Gaussian moment.

**⟨1⟩2. Sharp moment coefficient.** In one dimension, the repeated addition formula gives \(|\sin(k u)|\le |k|\,|\sin u|\) for integer \(k\). Hence \(1-\cos(kv)\le k^2(1-\cos v)\). Also \(1-ab\le(1-a)+(1-b)\) for \(a,b\le1\). Apply both inequalities under the separate reflections in \(F\) and use \(\mathbb E_p X_1^2=\mathbb E_p X_2^2=\mathfrak M_2\). The coefficient \(b(q)\) is attained for any mixture of the origin and the uniform nearest-neighbour orbit. The Euclidean version also follows from \(1-\cos v\le v^2/2\) and the covariance matrix \(\mathfrak M_2 I\), and its \(1/2\) is sharp as \(q\to0\) for the same orbit.

**⟨1⟩3. Sharp split at fixed \(q,R\).** Split the expectation of \(1-c_q\) at \(D_R\). Both extrema bounds are optimal given only the split mass and square symmetry, by distributing the two masses uniformly on extremizing or approaching-extremum orbits. The inside minimum is zero. For \(x\in D_R\) the supremum of \(|q\cdot x|\) is \(R|q|_\infty\), giving the explicit weaker upper bound in (1). At grid frequencies \(q\in(\pi/16)\mathbb Z^2\) there are sites arbitrarily far away with \(c_q=1\), so the lower split coefficient can vanish completely.

**⟨1⟩4. Frequency-averaged reverse inequality.** Let \(\theta,\phi\) be independent, each the sum of two independent uniform variables on \([-\pi/d,\pi/d]\), and set \(Q=(\theta+\phi,\theta-\phi)\) modulo the torus. This law is explicit, supported before identification in \(|Q|_1\le 4\pi/d\). Its spatial transform is
\[
B(x)=\sinc^2(\pi(x_1+x_2)/d)\,\sinc^2(\pi(x_1-x_2)/d).
\]
Since \(\max(|x_1+x_2|,|x_1-x_2|)=|x|_1\), \(B(x)\le 1/\pi^2\) off \(D_R\). Thus
\[
 A_R(t)\le
 \frac{\mathbb E_Q[1-F(Q,t)]}{1-\sup_{x\notin D_R}B(x)}
 \le\frac{\mathbb E_Q[1-F(Q,t)]}{1-\pi^{-2}}.
\tag{2}
\]
The first constant is sharp, by a uniform orbit approaching the outside supremum with the rest of the mass at \(o\). The same statement holds after either time average. At \(R=10\) the chosen scale is \(\pi/11\) in the two rotated coordinates and the simpler factor is less than \(1.113\). The square benchmark is a different detector: \(P_R\le A_R\le P_{\lfloor R/2\rfloor}\) by containment of the two squares around the diamond.

### 3.2. Ordinary time, Cesàro and Abel limits

**Statement.** At every disorder in the setting, the \(p_t(x)\) have the limits \(\Pi_{xo}\) from `p-pointwise` (also `cu-pointwise`). The following are equivalent: \(M_\Pi=1\), asymptotic tightness of \(p_t\), \(\ell^1\) convergence to \(\Pi_{\cdot o}\), and uniform convergence \(F(\cdot,t)\to\widehat\Pi\). They are also equivalent to existence of the pointwise Fourier limit on the torus with continuity at zero. For any \(q\), even without these conditions,
\[
\widehat\Pi(q)-m_0\le\liminf_t F(q,t)\le\limsup_t F(q,t)\le\widehat\Pi(q)+m_0 .
\tag{3}
\]
There are always measures \(\mu_q\) on \(\mathbb R\) with
\[
F(q,t)=\int\cos(t\omega)\,d\mu_q(\omega),
\quad \bar F(q,T),F^\lambda(q)\longrightarrow K(q)=\mu_q(\{0\}),
\quad 0\le K(q)-\widehat\Pi(q)\le m_0 .
\tag{4}
\]
Here \(F^\lambda\downarrow K\) as \(\lambda\downarrow0\), \(K(0)=1\), \(K=\widehat\Pi\) almost everywhere, and \(\liminf_t F(q,t)\le K(q)\le\limsup_t F(q,t)\). In particular any ordinary-time limit at a specified \(q\) equals \(K(q)\).

**⟨1⟩1. Tightness and the mass defect.** On a finite set \(S\) the population sums converge. By Fatou \(M_\Pi\le1\). If it is one, choose \(S\) retaining at least \(1-\epsilon\) of \(\Pi\). The \(\ell^1\) error is at most the finite-set error plus the two complement masses. Conversely, tightness implies \(\sum_S\Pi\ge1-\epsilon\) for some \(S\), and uniform Fourier convergence implies \(M_\Pi=F(0,t)=1\) on evaluating at zero. Holding \(S\) finite, the upper and lower bounds on the cosine sum's tail are plus and minus \(1-\sum_Sp_t\). Let \(t\) and then \(S\) go to infinity to get (3). At a single \(q\) the necessary and sufficient condition for ordinary convergence is convergence of the residual \(F(q,t)-\widehat\Pi(q)\), and (4) fixes its limit if it converges.

**⟨1⟩2. Positive gap law for the wave.** On an open square \(\Lambda\) let \(D\) be diagonal with entries \(e^{iq\cdot x}\). The normalized trace \(|\Lambda|^{-1}\mathbb E\operatorname{Tr}(D^* U_tD U_t^*)\) is the spatial average of the launch-referenced Fourier transforms. In an energy basis it is the transform of the averaged weights \(|D_{ef}|^2/|\Lambda|\) at gaps \(e-f\) up to an immaterial sign. The trace is real and even because \(U_t^{\mathsf T}=U_t\), \(U_{-t}=\overline{U_t}\). One can symmetrize the gap measure. Its second moment is \(\mathbb E\|[H_\Lambda,D]\|_{\rm HS}^2/|\Lambda|\le 4J^2 b(q)\), from the two directed bonds per horizontal or vertical axis and the commuting potential. For fixed \(t\), couple the field to the lattice. Interior columns at distance at least \(L\) from the boundary have Fourier errors tending uniformly to zero as \(L\to\infty\): the bounded-hopping expansion around the diagonal agrees through order \(L-1\). The state difference is at most \(2\sum_{n\ge L}(4J|t|)^n/n!\). The boundary strip fraction at fixed \(L\) tends to zero as the square grows. Thus the trace tends to \(F(q,t)\). The second-moment bound yields subsequential weak limits of the gap measures. Uniqueness of a probability law by its characteristic function identifies all such limits and gives \(\mu_q\). This uses only the population autocorrelation trace.

**⟨1⟩3. Time means and pointwise assertion.** Integrate the cosine against the two clocks to get \(\sinc(T\omega)\) and \(\lambda^2/(\lambda^2+\omega^2)\). Both are dominated by one and approach the zero atom's indicator. The latter is monotone in \(\lambda\), so \(K\) is the infimum of continuous \(F^\lambda(\cdot)\) and hence upper semicontinuous. Each Fourier coefficient of \(K\) is \(\Pi_{xo}\): first take the Abel limit under the torus integral by dominated convergence, then the local limit using step 1. Uniqueness of torus Fourier coefficients (trigonometric polynomials are dense in continuous functions) gives \(K=\widehat\Pi\) almost everywhere. Upper semicontinuity then gives \(K\ge\widehat\Pi\) everywhere, since the equality holds on a dense set and \(\widehat\Pi\) is continuous. The upper endpoint of (3) also bounds either time mean by discarding any fixed initial time interval and then taking its length to infinity. Thus (4). An ordinary-time limit must equal both its time means. Even if all ordinary-time limits exist, their value at zero is one and their values on a full-measure set are \(\widehat\Pi\). Continuity at zero forces \(M_\Pi=1\). The same criterion applies to \(K\). Also \(M_\Pi\) is the limit of the averages of \(K\) on squares shrinking to \(q=0\), by the almost-everywhere identity and continuity of \(\widehat\Pi\).

**⟨1⟩4. Counterexamples to the sketch as a statement about taking Fourier transforms.** Probability uniform on increasing squares has zero limit at each site and a Fourier limit of \(1\) at zero and \(0\) at every other \(q\), by the geometric-sum formula. The same example with a fixed mass \(a\delta_o\) has plateau mass \(a<1\) and pointwise Fourier limits everywhere. Alternately place a unit mass uniformly on the four axial sites of distance \(n\), with \(n\to\infty\). At the checkerboard mode the value is \((-1)^n\), achieving both extremes of (3). These are examples of symmetric lattice laws and are not claims about the Gaussian dynamics. A distribution moving to infinity can retain a particular phase forever, for example along the same axial orbits with even \(n\). Thus neither mass loss alone nor the existence or size of a particular Fourier limit diagnoses tightness. Even a diffusive scaling limit alone does not force vanishing at every nonzero fixed mode. Two independent simple symmetric walks with spatial steps of size two converge on the diffusive scale to a Gaussian law while their checkerboard phase is always one.

### 3.3. Integrated modes and the two collisions

**Statement.**
\[
r_t=\int F(q,t)\,dm,\qquad C_t=\int F(q,t)^2\,dm.
\tag{5}
\]
For \(w_0\in L^1(dm)\), \(\int w_0(q)F(q,t)\,dm=\sum_x\widehat w_0(x)p_t(x)\), converging to the same functional on \(\Pi\) as \(t\to\infty\). It is exactly local for finite support of \(\widehat w_0\). Put \(C_\Pi=\sum_x\Pi_{xo}^2\). Then
\[
 C_\Pi\le\liminf_t C_t\le\limsup_t C_t\le C_\Pi+m_0^2/4,
\qquad C(p^\lambda),\ C(\bar p_T)\longrightarrow C_\Pi .
\tag{6}
\]
The Abel and Cesàro means of \(C_t\) themselves have the common limit
\[
 \int\sum_{\omega\in\mathbb R}\mu_q(\{\omega\})^2\,dm(q).
\tag{7}
\]
This reduces to \(C_\Pi\) in the tight case. If \(S\) is a finite set, \(C_t\ge\sum_Sp_t^2\ge |S|^{-1}(\sum_Sp_t)^2\).

**⟨1⟩1. Fourier inversion and local approximation.** Absolute summability allows termwise integration and, for \(F^2\), termwise multiplication. The integral picks \(x=0\) or opposite displacements, giving (5). For a weight, \(\widehat w_0\) vanishes at infinity by approximation of \(w_0\) in \(L^1\) by trigonometric polynomials. Since all the distributions have mass at most one, the tail error of the weighted sum is bounded by the supremum of \(|\widehat w_0|\) there, and the finitely many remaining terms have the asserted limits.

**⟨1⟩2. Bounds and limits.** The finite-set inequality is Cauchy–Schwarz. On a square-symmetric complement of \(o\) every orbit has at least four sites. A tail with mass \(a\) therefore contributes at most \(a^2/4\) to \(C_t\), by summing squared orbit masses divided by orbit sizes. This proves (6) by first using finite symmetric sets and then taking their union. It also gives \(C_t\le r_t^2+(1-r_t)^2/4\). For the collision of the averaged law, integrate the squares of the Fourier transforms of those averages and use (4) and dominated convergence. For the average of \(C_t\), \(F(q,t)^2\) is the cosine transform of \(\mu_q*\mu_q\). Both clock kernels from §3.2 select its zero atom, which is the sum of squared atom masses by symmetry. A final dominated convergence over the torus gives (7). Under tightness, \(\ell^1\) convergence gives \(C_t\to C_\Pi\) directly. These two types of averages satisfy \(C^\lambda\ge C(p^\lambda)\) and the analogous Cesàro inequality by Jensen.

### 3.4. What the finite-time certificates give

**⟨1⟩1. Archive audit.** `z-finite-time` and the checked `fc-curve` horizons bound a particular escape or coordinate tail. At \(z=4.700\) the bound \(0.009961368\) is for \(P_{10}\), the square. `fc-budget` additionally gives the instantaneous horizontal second moment as a minimum of 216 affine functions of \(z^2\). `ft-certificate` represents the infinite-volume averaged state as one unit vector in the Gaussian-site Hilbert space, and gives residual and error bounds in identity and several spatial shell metrics. As described in `ft-enclosure`, the saved outputs contain rounded shell norms of the forward trial and the backward terminal test, shell residual RMS bounds, and the total and last-term coefficient norm bounds. The continuation bounds only the target charge tested by the barrier. `fc-tags` adds trial masses grouped by the horizontal shell and three capped occupation tags on shells 0, 1 and 2, and inequality checks for that target. Neither a shell norm nor a tagged norm resolves the vertical landing inside its sector. The backwards cross-term test pertains to the frozen shell weights. The archive does not give a narrow signed certificate for a general weight within those sectors. Axis weights constant on the stored shells can be applied to those shell data at the stopping time, with an error charge. For a generic axis mode the collapsed last shell adds a phase range.

**⟨1⟩2. Reuse and extension.** Replay the same forward fixed-point Taylor recurrence of `ft-certificate` (b), on the frozen `ft-enclosure` list `scratch30/refined.txt.gz` of \(2{,}115{,}612\) reflection orbits. At each mesh point accumulate \(\sum_{i:\,|X_i|=x,|Y_i|=y}o_i u_i^2/S^2\), where \(u_i\) is the integer forward coefficient, \(S=2^{48}\), and \(o_i\) is its reflection-orbit size. The recurrence and exterior residual calculation are unmodified. Reporting integer floor and ceiling after multiplying by \(10^9\) encloses each trial mass. The full archived calculation uses subdivision 8 and degree 12 at benchmark \(w=2309/1000\), through mesh time \(38/8\). The archived checked trajectory uses a stop before this endpoint and a backward propagation. The extended forward run has its own arithmetic and norm guards, as in `ft-certificate`. The identity metric gives at mesh step \(k\)
\[
 E_k=\sum_{i<k} h_{\mathrm c}\left[(\sum_j \nu_{ij}^2)^{1/2}+\epsilon_i\right],\qquad h_{\mathrm c}=1/8.
\tag{8}
\]
The RMS bounds \(\nu_{ij}\) and the numbers defining \(\epsilon_i\) are the emitted B and D rows. The square root is rounded up to a multiple of \(2^{-48}\). The first 16 cumulative exterior charges alone already rise from below \(10^{-6}\) through \(z=3/8\) to \(0.0454\) at \(z=1.5\) and \(0.4476\) at \(z=2\). This is an upper-error calculation, so a large charge does not imply a large true error.

**⟨1⟩3. Extract populations and signs.** Let \(v\) be the trial vector and \(u\) the exact unit state. The trace distance between the unit-vector states of \(u\) and \(v/\|v\|\) is \(\sqrt{1-|\langle u,v/\|v\|\rangle|^2}\), the distance of \(u\) to the line spanned by \(v\), and hence at most \(E_k\). The formula follows by diagonalizing the difference of the two rank-one projections on their span, whose eigenvalues are plus and minus that square root. Measuring the site projections gives total variation at most \(E_k\), by testing against a sum of site projections. For a signed multiplication with values in \([a,b]\), the error is at most \((b-a)E_k\). For a single projection it is \(E_k\). The collision error is at most \(2E_k\), by coupling two independent pairs or taking the total variation of the product measures. Dividing the mass of an absolute-coordinate sector by \(2^{\mathbf1_{x>0}+\mathbf1_{y>0}}\) gives each trial site mass. Products of outward rational intervals for \(\cos(\pi u/16)\) and \(\cos(\pi v/16)\) enclose the sector's contribution to \(F\). The rational cosine table uses three half-angle roots starting with \(\cos(\pi/2)=0\), then the Chebyshev recurrence up to 16. Since exact and trial masses are handled as probability laws, tail-unknown contributions or possibly negative Fourier terms are included in the certified interval.

**⟨1⟩4. Late and continuous intervals.** Intersect with (1), the bound \(z\mapsto\min(2z^2,\mathsf f_{216}(z^2))\) from `k-moment` and `fc-budget`, and \(C_t\ge (1-0.009961368)^2/441\) through \(z=4.700\). A stronger computable local bound uses \(W_a(x)=(1-|x|_2^2/a)_+\). From \(W_a\ge1-|x|_2^2/a\) and Cauchy–Schwarz, \(C_t\ge(1-2\mathfrak M_2/a)_+^2/\sum_x W_a(x)^2\). The code takes the maximum of the nine such lower bounds for \(a=4,8,16,24,32,48,64,96,128\). For return use \(r_t\ge1-2\mathfrak M_2\), since every nonzero displacement has squared norm at least one, and §3.5. The late high-frequency rows are consequently weak. To fill gaps in time one can intersect the continuous moment bound with any interval at a mesh time \(z_*\) widened by \(4|z-z_*|\) for \(F,C_t\) or \(2|z-z_*|\) for return. In each field \(\|(H-V_o)o\|=2J\). The spectral theorem applied after removing \(e^{-it V_o}\) bounds the distance between the two wave vectors at most \(2J|t-t_*|\). Total variation is at most that distance, and the same signed and product tests as in step 3 give the announced widening.

**⟨1⟩5. Cost of sharper certificates.** Pure-metric propagation can target a single coordinate or an \(\ell^1\) cutoff, but the verified backward tests are for the square escape. A narrow table at \(z=4.7\) requires a substantially better late trial/error in identity or a different backward test for the requested multipliers. With the existing list, each additional Taylor cell applies the sparse generator across \(8{,}341{,}067\) active and exterior representatives for every coefficient. Each new terminal-weight test also needs its own backward trajectory unless a joint error allows reuse. The larger checked trajectory of `fc-curve` used \(13{,}681{,}815\) active orbits and peaked at \(6{,}488{,}088\) KiB in the referee replay, outside the 4 GB budget. The checked \(3{,}515{,}612\)-orbit run cost \(4{:}27.79\) and \(3{,}406{,}808\) KiB for 16 forward and backward cells, which indicates the cost per cell. A site-resolved mass output is cheap relative to rebuilding and propagating the graph. The present replay also shows why extracting more spatial bins alone does not remedy the late error.

### 3.5. Bounds valid for every time at the benchmark

**Statement.** Define the explicit budget \(B(z)=\min(2z^2,\mathsf f_{216}(z^2))\). For \(\epsilon=0.01,0.1\), the region certified by (1) with that budget is \(b(q) B(z)\le\epsilon\). Its Euclidean inner region is \(|q|_2\le\sqrt{2\epsilon/B(z)}\), with all \(q\) allowed at \(z=0\). In addition
\[
\begin{split}
r_t &> 7\cdot10^{-16},&
C_t &> 6.968\cdot10^{-12},\\
F(q,t)&\ge 2(7\cdot10^{-16})-1,&
F^\lambda(q)&\ge K(q)> 7\cdot10^{-16}.
\end{split}
\tag{9}
\]
The last bound holds for every \(q\) including \((\pi,\pi)\). \(r_t,C_t,F\) all have upper endpoint one uniformly over \(t\ge0\), attained at \(t=0\). The sharper time-dependent or plateau upper bounds below have different scope.

**⟨1⟩1. Moment region.** The 18 pairs are in `scratch30/currentpoly.out`. Adjoin the six pairs of `fc-budget` (c) and use the minimum over the nine \((\mathsf A,\mathsf B)\) there with the line \(\mathsf A\mathsf a\,z^2+\mathsf B\mathsf b_0/12\). For fixed \(q\ne0\) the exact plotted or tabulated region is the union, over all these lines and \(2z^2\), of \(0\le z\le\sqrt{(\epsilon/b(q)-\mathrm{intercept})/\mathrm{slope}}\) for nonnegative numerator. All slopes are positive, so this argument does not provide any fixed nonzero \(q\) with a 1% or 10% bound for all \(t\). The 1% and 10% Euclidean radii at \(z=1,2,4.7,10\), rounded down, are respectively \((.12080,.38202),(.07267,.22982),(.03781,.11957),(.01893,.05988)\). For positive Abel clock use the same moment function with \(z^2\) replaced by \(2(J/\lambda)^2\). Every line separately integrates to its value at that mean.

**⟨1⟩2. Positive instantaneous return via a majority spectral weight.** Work first in finite open squares, in \(\sigma\)-units, and allow the root to be any site. Use the checked lower ratio row \((e,s,\chi)=(6.1,11/12,3.759)\) among the 84 rows in `z-retention` (f), recorded in `scratch14/bands14.json`. Its role is solely \(\chi\le \chi_s(e)\). Step \(\langle1\rangle5\) of `z-retention` then bounds \(\mathbb E\|\mathbf q_E\|^s\) by the killed-walk sum from the root, with \(\mathbf q_E=(\widetilde H^o-E)^{-1}h\mathbf1_{\rm neigh(o)}\), for each \(E\ge6.1\). Enlarging to the full plane only adds walks. For \(Q=4h^s/\chi<0.4942\), the full killed sum is increasing in \(Q\). At \(Q=0.4942\) its value is bounded by
\[
 \frac1{(1-Q)\sum_{j=0}^4\binom{2j}{j}^2(Q/4)^{2j}}-1 <0.846.
\]
The sum divides the unrestricted walk generating function by the return generating function, by the last visit to the root, and subtracts the empty path. The stated bound uses the first five return coefficients and applies even to a root near a boundary of its finite square. On \(I=[6.1,6.25]\), \(\Pr(\|\mathbf q_E\|\le r)\ge 1-0.846/r^s\ge1-0.846/r\) with \(r=0.88\), by Markov.

**⟨1⟩3. Integrate the root energy.** On this good event the Schur change of variable of `z-retention` (a) is \(v_o=\zeta(E)=E+\langle h\mathbf1_{\rm neigh(o)},\mathbf q_E\rangle\), with \(\zeta'=1+\|\mathbf q_E\|^2\) and root spectral weight \(a_E=1/\zeta'\). Then \(|\zeta|\le6.25+2hr<7.02\) and \(a_E\ge1/(1+r^2)>1/2\). A field has at most one eigenvalue with this much root weight. Integrating \(a_E\) on the good set over the Gaussian \(v_o\) cancels the Jacobian and gives a lower bound on the event probability itself:
\[
 |I|\rho(7.02)(1-0.846/r).
\]
On that event the reverse triangle inequality on the root spectral measure gives \(|\langle o,U_t o\rangle|\ge 2a_E-1\ge(1-r^2)/(1+r^2)\) for all \(t\). Thus the averaged return has the common lower bound \(|I|\rho(7.02)(1-0.846/r)((1-r^2)/(1+r^2))^2>7\cdot10^{-16}\). For each \(t\), strong local convergence of finite squares follows from the bounded-hopping expansion used in §3.2, and preserves this uniform bound. The numerical comparisons are rational in `scratch54/constants.py`, including the exponential Taylor upper bound proving \(\rho(7.02)>7.9\cdot10^{-12}\).

**⟨1⟩4. Collision and the positive temporal atom.** By `z-table`, the average mass inside the radius-10 square is at least \(0.000055434251\) at every time. Its square divided by \(441\) is greater than \(6.968\cdot10^{-12}\). To bound \(K\), in the finite trace of §3.2 each good site of step 3 has a majority eigenstate, and two distinct sites cannot be the majority sites of the same normalized eigenstate. For the assigned eigenstate \(u_E\),
\(|\langle u_E,D u_E\rangle|\ge2a_E-1\) for every \(q\), by the same reverse triangle inequality on its site masses. Each good site thus contributes separately to the zero-gap weight of the finite trace. The expectation per site is bounded below by the constant of step 3, independent of the box and \(q\). Passing to the limiting positive gap law through the bounded continuous Abel kernel at each positive \(\lambda\) preserves the bound. Taking \(\lambda\downarrow0\) yields the bound on \(K\), and \(F(q,t)\ge K-(1-K)\) gives the instantaneous Fourier floor shown in (9). It does not settle the sign of the instantaneous imbalance. The certified axis result at \(Jt=1\) rules out a general instantaneous nonnegativity theorem for \(F\).

**⟨1⟩5. Plateau bounds and all-time upper bounds.** `z-table` gives the return plateau interval in the summary, and `p-pointwise` identifies its ordinary-time limit. Thus arbitrarily late windows have a certified positive limiting mean, without use of a Wegner density as an atom bound. The separate `h-return-lower` result also gives a benchmark lower floor \(7.27\cdot10^{-8}\) for that limit. The benchmark Abel return intervals of `fm-return` are \([.331734,.496239],[.050619,.440237],[.005999,.434563]\) at rates \(1,.3,.1\), respectively, in \(J\)-units. The upper endpoint \(.434563\) remains valid at \(.03\) by monotonicity of the positive return gap law, and the return plateau lower endpoint is an Abel lower bound at every rate. The pointwise bound \(C_t\le r_t^2+(1-r_t)^2/4\) gives \(\limsup_t C_t\le .271550\) by taking the larger quadratic endpoint from the return plateau interval. Also \(C_\Pi\ge \Pi_{oo}^2>1.355\cdot10^{-10}\). These bounds apply to its limit in (6) and bracket (7) as well. For any time or positive rate the Fourier upper bound is one, and for times covered by finite propagation it can be sharpened by the signed residual test. `p-rate` uses \(h\le 1/11.85\), so it supplies no benchmark late-time error estimate. The two positive floors for local observables in (9) do not assert \(M_\Pi=1\).

**⟨1⟩6. An explicit upper bound on the positive-clock multiplier.** Set \(b_i=1-\cos q_i\) and define
\[
 m_2(q)=4J^2(b_1+b_2),\qquad
 m_4^+(q)=24J^4(b_1^2+b_2^2)+96J^4 b_1b_2+2\sigma^2 m_2(q).
\]
For \(q\ne0\),
\[
 F^\lambda(q)\le 1-\frac{m_2(q)^2}{\lambda^2 m_2(q)+m_4^+(q)},\qquad
 K(q)\le 1-\frac{m_2(q)^2}{m_4^+(q)}.
\tag{9a}
\]
To derive the bound, take the normalized finite-square trace law of §3.2. Its fourth gap moment is the normalized expected squared Hilbert–Schmidt norm of \([H,[H,D]]\). Write \(H=T+V\) with \(T=-JA\), so \([H,D]=[T,D]\) has entries only on bonds. The expected norm of \([H,[H,D]]\) squared equals the free squared norm of \([T,[T,D]]\) plus \(2\sigma^2\|[T,D]\|_{\rm HS}^2\). The cross term vanishes by centering, and each bond multiplier \(V_x-V_y\) has variance \(2\sigma^2\). For the free term, the range is at most two, so boundary terms divided by volume vanish and interior columns give the same squared norm. Fourier transformation of the free hopping gives the fourth moment of the clean energy difference across \(q\). In terms of independent uniform momenta \(k_1,k_2\), the difference is distributed as \(4J(\sin(q_1/2)\sin k_1+\sin(q_2/2)\sin k_2)\). The second and fourth sine moments are \(1/2\) and \(3/8\), giving the two \(J^4\) terms above. The finite-square second moments tend to \(m_2\) by the bond count. Their uniform fourth bound ensures uniform integrability of the second moment in the weak limit, and the fourth moment of that limit is at most \(m_4^+\) by lower semicontinuity. For \(X=\omega^2\) under \(\mu_q\), Cauchy–Schwarz gives
\[
 (\mathbb E X)^2\le
 \mathbb E[X/(\lambda^2+X)]\,\mathbb E[X(\lambda^2+X)] .
\]
This proves (9a) by taking the Abel average and then \(\lambda\downarrow0\). At the benchmark, the checkerboard has \(K(\pi,\pi)<.657116\), and its finite-rate upper bound is \(1-16/[(\lambda/J)^2+36+2(2.309)^2]\). Also \(F(q,t)\le 1-t^2m_2(q)/2+t^4m_4^+(q)/24\) by the global cosine upper polynomial, useful at short times.

### 3.6. Positive clocks and the finite-query obstruction

**⟨1⟩1. The exact sampler and the reported realization.** Given a lazy iid Gaussian field, choose an independent exponential age \(t\) at rate \(\lambda\) and an independent uniform \(U\). Order sites by concentric squares with a fixed order on each new boundary. REPORT51 §3 and REVIEW51 §3 certify prefix decisions against open squares. At square radius \(L\), the state error is at most \(\min(2,2\sqrt2\, z^{L+1}/(L+1)!)\). The proof removes one horizontal or vertical half-plane at a time for the factorial propagation, then integrates the cut by Duhamel. With an exact-real oracle and increasing arithmetic precision the comparisons succeed almost surely: \(U\) falls strictly between the two prefix boundaries of a finite selected index, and the prefix errors tend to zero. This argument also allows clock and queried potential precision to be increased. Conditional on the age the selected site has the instantaneous field law, so averaging over age gives the Abel law. The executable certifies the infinite-lattice decisions on reproducible binary inputs. The finite PRNG, Gaussian generator and binary clock are the sampling convention, and the table is sampled evidence for the ideal law. For the patch comparison the same age, prefix uniform and interior potentials are used on the open square \([-11,11]^2\). Intersections against a second exterior load, or REPORT52’s fast sweep, are unnecessary here.

**⟨1⟩2. Estimands and standard errors.** On each sampled landing, score \(\cos(q\cdot x)\) for all \(q\), and the indicator of \(o\) for return. The reported standard errors are sample standard deviations divided by \(\sqrt N\). For \(C(p^\lambda)\) use the fraction of all ordered pairs of distinct primary draws that agree, with delete-one jackknife standard error. Each such pair uses independent fields and independent ages, so its expectation is \(C(p^\lambda)\). For \(C^\lambda\) use a second independent field and uniform at the *same* age, and score equality of the two landings. Conditional on the age they are independent with law \(p_t\), so this score has expectation \(C^\lambda\). Two draws in the same field would generally estimate a different collision quantity. The finite-sample column differences use the same primary observations, so their precision can be assessed with the paired standard errors in `scratch54/stats.out`.

**⟨1⟩3. Per-field checks.** Use REPORT51 §7 and REVIEW51 §7 for the Cayley coefficients, with \(a=4\), \(b=\lambda/2\), \(D=a+b+iH_F\), \(K_F=I-2aD^{-1}\) and \(h_j=K_F^j e_o\) on the fixed patch \(F\). Set \(\alpha=\sqrt{4ab}\). The exact coefficient vector \(v_j=\alpha D^{-1}h_j\) has squared norms summing to one, and its sitewise squared sums are exactly the patch Abel law. This follows by the eigenmode geometric series: for energies \(e,f\), the sum of coefficient cross products is \(2b/(2b+i(e-f))\). The remaining coefficient mass from \(j\ge k\) has norm \(\|h_k\|\) by the same identity applied to \(h_k\). The cut \(C_F\) maps the patch vector into its first omitted sites. Its norm is at most \(4\) (row and column absolute sums at most four). Applying it to the coefficient vectors gives squared sum \(\|C_F U_\cdot^F e_o\|_{L^2(\lambda e^{-\lambda t}dt)}^2\). From Duhamel the infinite state's distance from the open-patch state in this clock space is at most \(2\|C_FU_\cdot^F e_o\|/\lambda\). Indeed, after multiplying by \(e^{-\lambda t/2}\), the time integral is bounded by convolution with \(e^{-\lambda s/2}\mathbf1_{s\ge0}\), whose integral is \(2/\lambda\). Minkowski gives the displayed \(L^2\) norm bound. It holds for every exterior, including coherent return. With coefficient vector error bounded by \(E\) and cut norm bounded by \(G\), the site distributions of the unit exact vector and the normalized stacked numerical vector differ in total variation by at most \(\delta=\min(1,E+2G/\lambda)\), as in §3.4. One can identify both time and coefficient vectors using the Gram identity just shown, including mixed modes of the two evolutions by spectral integration. Alternatively apply the trace-distance inequality separately to the normalized patch coefficients and to the two unit states in clock space, which gives the same sum of errors.

**⟨1⟩4. Per-field scalar readouts.** For return the error is at most \(\delta\), for the imbalance or any of the cosine modes at most \(2\delta\). For collision of the Abel law, \(|\sqrt{C(p^\lambda)}-\sqrt{C(p_F^\lambda)}|\le\sqrt{2}\delta\) with the numerical center in place of \(p_F^\lambda\): the positive and negative parts of the difference of the probability vectors each have sum at most \(\delta\), so their squared norms sum to at most \(2\delta^2\). Intersect with the product-law error \(2\delta\). This gives a Jensen lower bound also for the per-field \(\lambda\int C_t(v)e^{-\lambda t}\,dt\). For a strict upper bound let \(\tau=\min(0.1,1/(1+|V_o-V_{(1,0)}|))\) in \(J=1\) units. At \(0<t\le\tau\), the first-hop amplitude to \((1,0)\) has modulus at least \(7t/8\) by centering the interaction-picture phase. The sum of higher odd hops has norm at most \((4t)^3 e^{.4}/6< .16t\). The probability at \(o\) is at least \(1-4t^2\) by the vector speed bound with the root phase removed. Thus \(1-C_t(v)\ge2p_t(v,o)p_t(v,(1,0))\ge t^2/2\) on this interval. Integrating just \([\tau/2,\tau]\) gives upper bound \(1-\lambda e^{-\lambda\tau}\tau^3/16\). The saved per-field intervals include it.

**⟨1⟩5. What the plateau obstruction forbids.** REVIEW51 §4 proves that at zero clock height every finite reveal leaves essential infimum zero for quenched plateau retention on each fixed finite detector. This includes return. Its argument fixes the reveal, extends it periodically with no atoms at the root, uses the small-height root resolvent to force all possible atoms small on a larger open set of fields, and conditions at the finite stopping event. Consequently a sampler based on finite reveals cannot assert a positive quenched plateau return bound almost surely. For the collision of the quenched Abel law, the Abel landing matrix is positive semidefinite: for a finitely supported diagonal test \(D_0\), its quadratic form is the Hilbert–Schmidt autocorrelation of \(D_0\), Abel averaged with the nonnegative kernel \(\lambda^2/(\lambda^2+\omega^2)\) for the commutator generator. This also follows by the finite energy-basis calculation and finite-square passage. Hence \(p^\lambda(v,x,o)\le\sqrt{p^\lambda(v,o,o)p^\lambda(v,x,x)}\le\sqrt{p^\lambda(v,o,o)}\). Multiplying by the landing probabilities and summing bounds \(C(p^\lambda(v))\) by the same square root. Its limsup at zero clock is thus bounded by \(\sqrt{\Pi_{oo}(v)}\), by the quenched Abel site limit of REVIEW51 §4. The same essential-infimum obstruction follows for any positive lower bound on the limiting collision of that law. The finite-detector argument alone does not give an analogous statement about the signed imbalance or the average of instantaneous quenched collisions. It does not obstruct the annealed bounds in §3.5.

### 3.7. Strong-disorder expansions

**Statement.** Use \(a=Jt>0,\ u=\sigma t,\ h=J/\sigma,\ \epsilon=h/a\), and the functions from `d-hopping`. Then
\[
 |F(q,t)-(1-h\mathfrak p(a)d_q)|\le r(a,h)
\tag{10}
\]
with
\[
\begin{split}
 B_2(a)&=20\sum_{k\ge2}(k+1)^5\,8^ka^{k-2}/k!,\quad w_a=\operatorname{erfc}(a/h),\\
 r(a,h)&=h^2B_2(a)+40a e^{-a^2/(4h^2)}\\
 &\quad+8h\sqrt\pi\left[a(h^2/8+w_a/2)+(ah^2/2+h/\sqrt\pi)+(h^2/2+w_a)/2\right].
\end{split}
\]
For \(a=JT\), the Cesàro window has \(h a^{-1}\int_0^a\mathfrak p(s)\,ds\) in place of \(h\mathfrak p(a)\), and a remainder at most \(a^{-1}\int_0^a r(s,h)\,ds+(2/a)\int_a^\infty e^{-(s/h)^2}ds\). For \(0<h\le2^{-64}\),
\[
 \left|F(q,\infty)-\left(1-\tfrac{\sqrt\pi}{2}h\,d_q\right)\right|\le D(h)
 =4\cdot81^6\beta_*+4\sqrt{B_*}\sum_{n\ge40}(2n+1)^6h^{n/8},
\tag{11}
\]
where \(B_*=200\cdot3^{51}\), \(K_*=4h+\sqrt{8\log(1/h)}\) and \(\beta_*=10^8(1+K_*)h^{5/4}+4 B_* h^4\). \(D(h)\le h/100\) for \(h\le2^{-512}\). The fixed-hopping-time expansion from `f-expansion` gives the further term
\[
 F(q,t)=1-\epsilon L(a)d_q+\epsilon^2\left[
  \sum_{|x|_1=1}(c_q(x)-1)\mathcal B_1(a,x)+
  \sum_{|x|_1=2}(c_q(x)-1)\mathcal A_2(a,x)\right]+\mathcal R,
\tag{12}
\]
with the face integrals of that node and \(L(a)=a\mathfrak p(a)\). Explicit remainder bounds are given in steps 3–4.

**⟨1⟩1. Read the channel on one column.** In `d-hopping` the diagonal action of \(L_a\) on the launch projection gives \(\mathfrak p(a)(\delta_y-\delta_o)\) per incident edge \(\{o,y\}\): the two terms in \(\mathfrak c\) cancel, and the term in \(\mathfrak g\) is off-diagonal. Both \(\Delta\) and the identity have the same diagonal on that launch. The \(\ell^1\) population error is bounded by the channel diamond remainder, since measuring sites contracts trace norm. The sum of the four characters minus four is \(-d_q\), and the additional \(\operatorname{id}-\Delta\) term in the window vanishes on the launch. This proves (10) and the window claim. For `d-plateau` the edge map \(S_e\) gives the same signed neighbour change with coefficient \((\sqrt\pi/2)h\). Tightness there follows from the all-energy localization of `d-structure` at this \(h\), so the plateau Fourier transform is also the ordinary-time limit by §3.2. Using the diamond remainder and the constants in `d-four-site` (1) gives (11).

**⟨1⟩2. The two face expansions agree to first order.** Write \(1-F=\sum (1-c_q(x))p_t(x)\), so the return term is eliminated by mass conservation. Up to order \(\epsilon^2\) only the first two landing shells contribute, with the coefficients of `f-expansion` (b)–(d), proving (12) subject to the remainder below. The coefficient from its two-site face is \(L(a)=\sqrt\pi a^2\int_0^1\mathcal J_0(2a\sqrt{s(1-s)})^2\,ds\). Compare the unique coefficient of fixed \(a\), \(h\downarrow0\), for any mode with \(d_q>0\) in (10), whose remainder is \(o(h)\) by `d-hopping` (c). Then \(L(a)/a=\mathfrak p(a)\).

**⟨1⟩3. Explicit higher-order remainder.** Put \(M_a=4(1+4a)^4e^{8a}\), \(G_a=10+80a+256a^2\), and \(\Gamma_k=(2\pi)^{(k-1)/2}/\sqrt{k}\). One bound in (12) is
\[
 |\mathcal R|\le \epsilon^3\left[16000 M_a G_a(\Gamma_2+\Gamma_3)+
 2(2\pi)^{3/2}\sum_{n\ge0}(1+n)^3(8a)^n/n!\right].
\tag{13}
\]
To see this, use the face formula (5) of `f-expansion`. The contribution with union size at least four is bounded by its (9) with index 3, times 2 for the Fourier weight. For union size \(k=2,3\) the cofactor formula of `f-measure` (c) gives the product-density bound \(M_a\) on the simplices: each cofactor is a sum of at most two products of at most two entries, each entry bounded by \(4a\), and each exponential has modulus at most \(e^{4a}\). Along the ray \(\theta u\), \(0\le\theta\le1\), let \(s=\|u\|_1/2\le1\). Each face vector moves by a derivative of \(\ell^1\) norm at most \(2s\). The combined exponential consequently has derivative multipliers bounded by \(16as\) and \((16as)^2\). The prefactor \((1-\theta s)^{c-1}\), \(c\le3\), has first and second derivatives bounded by \(2s,2s^2\). The common simplex has dropped-coordinate volume at most one. Taylor's inequality then yields an error at most \(M_aG_as^2\) when retaining \(W_0,W_1\) for \(k=2\), and \(M_aG_as\) after retaining only \(W_0\) for \(k=3\). On the extended Gaussian cone with \(s>1\) the overlap vanishes, and the bounds still hold by \(|W_0|\le M_a\), \(|W_1|\le M_a(2+16a)s\). For Gaussian \(u=\epsilon Z\) with dimension \(k-1\), \(s^2\le k\|u\|_2^2/4\). For \(k=2\), \(\mathbb E s^2\le\epsilon^2/2\). For \(k=3\), \(\mathbb E s\le\sqrt{3/2}\epsilon<2\epsilon\). There are at most four rooted pairs. The rooted triples number at most 18, from six pairs of distinct root neighbours and at most \(4\cdot3\) neighbour-and-extension choices. Each shape contributes at most 64 face pairs at each of at most three landings. Including the Fourier factor 2, the coefficient for \(k=3\) is therefore at most \(2\cdot18\cdot64\cdot3\sqrt{3/2}<16000\). The \(k=2\) coefficient is at most \(2\cdot4\cdot64\cdot3/2<16000\). This proves (13).

**⟨1⟩4. A smaller leading-order remainder for the numerical check.** Retain only the two-site face pairs for nearest-neighbour landings, in the mass-conservation formula \(F-1=\sum(c_q-1)p_t\). For a specified nearest neighbour, its pair integral is \(a^2\int_0^1\int_0^1 g(s)g(s')e^{-(s-s')^2/\epsilon^2}ds\,ds'\), with \(g(s)=\mathcal J_0(2a\sqrt{s(1-s)})\). The Bessel integral gives \(|g|\le1\) and \(|g'|\le a^2\), using \(|\mathcal J_1(v)|\le |v|/2\) from its integral after one integration by parts. The zero-extended overlap of \(g\) with its translate differs from its value at displacement zero by at most \((1+a^2)|v|\): the lost interval costs at most \(|v|\) and the integrand shift costs \(a^2|v|\). The resulting single-neighbour error is at most \(a^2(1+a^2)\epsilon^2\), since \(\int_\mathbb R |v|e^{-v^2/\epsilon^2}dv=\epsilon^2\). All landing pairs with union size at least three have at least four total hops: both walks have the same parity, and a combined length at most two can only visit at most two sites, because the two landings must agree. Restricting the word bound of `f-expansion` (e) to \(n\ge4\), the absolute sum of those terms is at most \(2\pi\epsilon^2\sum_{n\ge4}(1+n)^2(8a)^n/n!\). For the \(\ell^1\) error of the whole signed distribution, when return is reconstructed by mass conservation, the safer bound would double this if the original return term is discarded. Here the original return has its own two-site pairs, and their net contribution is exactly minus the neighbouring landing contribution on each two-site subsystem by unitarity. Thus the original one- and two-site face contributions over all sites are precisely \(\delta_o\) plus the pair probabilities times \(\delta_y-\delta_o\), and the displayed absolute word error holds over all sites, including return. The resulting uniform \(\ell^1\) remainder is
\[
 8(1+a^2)h^2 + 2\pi(h/a)^2 \sum_{n\ge4}(1+n)^2(8a)^n/n!.
\tag{14}
\]
At \(a=.05,\ h=.001\) this is below \(8.36\cdot10^{-5}\). This use of a two-vertex coefficient tests a full-lattice formula. The sampled comparison uses a two-dimensional patch.

## 4. Checks and tables


### 4.1. Deterministic finite-time grid

All times \(z=Jt\) are exact rationals in the calculation. The cells below are outward-rounded intervals. The complete grid in `scratch54/finite.csv` records each signed width exactly in units of \(10^{-5}\). Selected widths are displayed after the grid. A displayed zero lower endpoint for return does not replace the strict floor in (9). The radius-10 square ceiling is used in the collision column. No radius-10 diamond ceiling was assumed.

**Axis.**

| Jt | 1π/16 | 2π/16 | 4π/16 | 8π/16 | 16π/16 |
| --- | --- | --- | --- | --- | --- |
| 0 | [1.00000,1.00000] | [1.00000,1.00000] | [1.00000,1.00000] | [1.00000,1.00000] | [1.00000,1.00000] |
| 0.25 | [0.99772,0.99773] | [0.99099,0.99100] | [0.96558,0.96559] | [0.88506,0.88507] | [0.77723,0.77724] |
| 0.5 | [0.99200,0.99204] | [0.96859,0.96863] | [0.88238,0.88242] | [0.63216,0.63220] | [0.35078,0.35082] |
| 0.625 | [0.98838,0.98859] | [0.95476,0.95497] | [0.83324,0.83344] | [0.50272,0.50292] | [0.17971,0.17992] |
| 0.75 | [0.98431,0.98513] | [0.93996,0.94079] | [0.78308,0.78390] | [0.38823,0.38906] | [0.06615,0.06697] |
| 0.875 | [0.97945,0.98221] | [0.92420,0.92695] | [0.73337,0.73613] | [0.29374,0.29649] | [0.00754,0.01030] |
| 1 | [0.97366,0.98083] | [0.90683,0.91471] | [0.68442,0.69230] | [0.21961,0.22748] | [-0.00987,-0.00199] |
| 1.25 | [0.96271,0.99157] | [0.85945,0.90443] | [0.58284,0.62782] | [0.11660,0.16158] | [0.00669,0.05168] |
| 1.5 | [0.95093,1.00000] | [0.80562,0.94554] | [0.44601,0.62737] | [0.01951,0.20086] | [-0.01741,0.16394] |
| 1.75 | [0.93971,1.00000] | [0.76119,1.00000] | [0.17988,0.78297] | [-0.19265,0.41045] | [-0.21083,0.39227] |
| 2 | [0.92724,1.00000] | [0.71176,1.00000] | [-0.10906,1.00000] | [-0.78069,1.00000] | [-0.80870,0.98144] |
| 2.125 | [0.92047,1.00000] | [0.68495,1.00000] | [-0.21223,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 2.5 | [0.89889,1.00000] | [0.59946,1.00000] | [-0.54116,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 3 | [0.86906,1.00000] | [0.48130,1.00000] | [-0.99583,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 3.5 | [0.83426,1.00000] | [0.34342,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 4 | [0.79475,1.00000] | [0.18690,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 4.5 | [0.75043,1.00000] | [0.01133,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 4.7 | [0.73124,1.00000] | [-0.06469,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |

**Diagonal (last column is the imbalance).**

| Jt | 1π/16 | 2π/16 | 4π/16 | 8π/16 | 16π/16 |
| --- | --- | --- | --- | --- | --- |
| 0 | [1.00000,1.00000] | [1.00000,1.00000] | [1.00000,1.00000] | [1.00000,1.00000] | [1.00000,1.00000] |
| 0.25 | [0.99545,0.99546] | [0.98207,0.98208] | [0.93239,0.93240] | [0.78379,0.78380] | [0.60575,0.60576] |
| 0.5 | [0.98409,0.98413] | [0.93828,0.93833] | [0.78007,0.78012] | [0.41331,0.41335] | [0.16235,0.16240] |
| 0.625 | [0.97702,0.97722] | [0.91196,0.91217] | [0.69822,0.69843] | [0.28398,0.28419] | [0.10413,0.10433] |
| 0.75 | [0.96930,0.97012] | [0.88451,0.88533] | [0.62118,0.62200] | [0.20271,0.20353] | [0.09250,0.09332] |
| 0.875 | [0.96073,0.96348] | [0.85639,0.85915] | [0.55135,0.55411] | [0.15542,0.15818] | [0.07971,0.08247] |
| 1 | [0.95050,0.95838] | [0.82727,0.83514] | [0.48883,0.49671] | [0.12630,0.13418] | [0.05865,0.06653] |
| 1.25 | [0.92543,0.96184] | [0.75872,0.80370] | [0.37627,0.42125] | [0.08003,0.12502] | [0.02636,0.07134] |
| 1.5 | [0.90187,1.00000] | [0.64575,0.82711] | [0.24312,0.42448] | [0.00195,0.18330] | [-0.02941,0.15194] |
| 1.75 | [0.87943,1.00000] | [0.52239,0.99885] | [-0.01100,0.59209] | [-0.20564,0.39746] | [-0.23020,0.37289] |
| 2 | [0.85448,1.00000] | [0.42352,1.00000] | [-0.63183,1.00000] | [-0.79129,0.99885] | [-0.81624,0.97390] |
| 2.125 | [0.84094,1.00000] | [0.36990,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 2.5 | [0.79779,1.00000] | [0.19893,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 3 | [0.73813,1.00000] | [-0.03740,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 3.5 | [0.66852,1.00000] | [-0.31315,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 4 | [0.58950,1.00000] | [-0.62619,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 4.5 | [0.50087,1.00000] | [-0.97734,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |
| 4.7 | [0.46249,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] | [-1.00000,1.00000] |

**Return and collision.**

| Jt | Return | Collision |
| --- | --- | --- |
| 0 | [1.00000,1.00000] | [1.00000,1.00000] |
| 0.25 | [0.78692,0.78693] | [0.62896,0.62897] |
| 0.5 | [0.43909,0.43912] | [0.23673,0.23678] |
| 0.625 | [0.32259,0.32270] | [0.15401,0.15421] |
| 0.75 | [0.24773,0.24815] | [0.11056,0.11138] |
| 0.875 | [0.20022,0.20160] | [0.08542,0.08817] |
| 1 | [0.16879,0.17274] | [0.06769,0.07556] |
| 1.25 | [0.13082,0.15332] | [0.03418,0.07682] |
| 1.5 | [0.09211,0.18279] | [0.02762,0.13686] |
| 1.75 | [0.00000,0.29085] | [0.02201,0.25000] |
| 2 | [0.00000,0.58972] | [0.01861,0.38986] |
| 2.125 | [0.00000,0.83682] | [0.01705,0.70692] |
| 2.5 | [0.00000,1.00000] | [0.01343,1.00000] |
| 3 | [0.00000,1.00000] | [0.01019,1.00000] |
| 3.5 | [0.00000,1.00000] | [0.00816,1.00000] |
| 4 | [0.00000,1.00000] | [0.00662,1.00000] |
| 4.5 | [0.00000,1.00000] | [0.00529,1.00000] |
| 4.7 | [0.00000,1.00000] | [0.00499,1.00000] |

| Quantity | Width at 0.5 | Width at 1 | Width at 4.7 |
| --- | --- | --- | --- |
| 1:0 | 0.00004 | 0.00717 | 0.26876 |
| 2:0 | 0.00004 | 0.00788 | 1.06469 |
| 4:0 | 0.00004 | 0.00788 | 2.00000 |
| 8:0 | 0.00004 | 0.00787 | 2.00000 |
| 16:0 | 0.00004 | 0.00788 | 2.00000 |
| 1:1 | 0.00004 | 0.00788 | 0.53751 |
| 2:2 | 0.00005 | 0.00787 | 2.00000 |
| 4:4 | 0.00005 | 0.00788 | 2.00000 |
| 8:8 | 0.00004 | 0.00788 | 2.00000 |
| 16:16 | 0.00005 | 0.00788 | 2.00000 |
| ret | 0.00003 | 0.00395 | 1.00000 |
| C | 0.00005 | 0.00787 | 0.99501 |


### 4.2. Sampled positive-rate Abel transfer

**NUMERICS.** Rates are \(\lambda/J\). Each cell is infinite-lattice landing mean (one standard error) / open radius-11 square landing mean (one standard error). We use the square-symmetrized cosine \(c_q(x)\) for variance reduction. The local estimators are specified in §3.6. There were 800, 800, 600 and 360 independent primary samples in order of decreasing clock rate, with a second independent field at their shared age. The base seeds were 54100, 54030, 54010 and 54004. The largest exposed square radii were 23, 44, 82 and 156. The primary landing changed under patch truncation in 0, 13, 92 and 177 draws, respectively, out of the four sample sizes. The full estimates and paired standard errors are in `scratch54/stats.out`.

| \(q/(\pi/16)\) or observable | 1 | 0.3 | 0.1 | 0.03 |
| --- | --- | --- | --- | --- |
| ret | 0.425 (0.017) / 0.425 (0.017) | 0.223 (0.015) / 0.223 (0.015) | 0.152 (0.015) / 0.148 (0.015) | 0.106 (0.016) / 0.106 (0.016) |
| (1,0) | 0.975 (0.002) / 0.975 (0.002) | 0.924 (0.005) / 0.924 (0.004) | 0.847 (0.009) / 0.851 (0.009) | 0.704 (0.019) / 0.738 (0.016) |
| (2,0) | 0.909 (0.006) / 0.909 (0.006) | 0.759 (0.011) / 0.758 (0.011) | 0.600 (0.018) / 0.593 (0.018) | 0.410 (0.028) / 0.375 (0.030) |
| (4,0) | 0.731 (0.014) / 0.731 (0.014) | 0.457 (0.018) / 0.456 (0.018) | 0.339 (0.022) / 0.348 (0.022) | 0.222 (0.029) / 0.241 (0.028) |
| (8,0) | 0.482 (0.020) / 0.482 (0.020) | 0.233 (0.021) / 0.234 (0.021) | 0.206 (0.023) / 0.212 (0.022) | 0.087 (0.029) / 0.079 (0.029) |
| (16,0) | 0.375 (0.025) / 0.375 (0.025) | 0.172 (0.026) / 0.170 (0.026) | 0.162 (0.030) / 0.128 (0.030) | 0.069 (0.039) / 0.092 (0.038) |
| (1,1) | 0.952 (0.003) / 0.952 (0.003) | 0.861 (0.008) / 0.861 (0.008) | 0.733 (0.014) / 0.742 (0.013) | 0.552 (0.025) / 0.581 (0.022) |
| (2,2) | 0.841 (0.009) / 0.841 (0.009) | 0.631 (0.014) / 0.631 (0.014) | 0.441 (0.021) / 0.434 (0.022) | 0.285 (0.030) / 0.295 (0.030) |
| (4,4) | 0.619 (0.016) / 0.619 (0.016) | 0.341 (0.019) / 0.339 (0.019) | 0.204 (0.024) / 0.218 (0.024) | 0.172 (0.028) / 0.146 (0.028) |
| (8,8) | 0.390 (0.021) / 0.390 (0.021) | 0.200 (0.020) / 0.200 (0.020) | 0.127 (0.024) / 0.120 (0.023) | 0.072 (0.029) / 0.089 (0.029) |
| (16,16) | 0.270 (0.034) / 0.270 (0.034) | 0.105 (0.035) / 0.110 (0.035) | 0.103 (0.041) / 0.090 (0.041) | 0.106 (0.052) / 0.061 (0.053) |
| C(Abel) | 0.198 (0.014) / 0.198 (0.014) | 0.063 (0.006) / 0.063 (0.006) | 0.033 (0.004) / 0.032 (0.004) | 0.016 (0.003) / 0.016 (0.003) |
| Abel(C) | 0.315 (0.016) / 0.315 (0.016) | 0.128 (0.012) / 0.128 (0.012) | 0.052 (0.009) / 0.052 (0.009) | 0.033 (0.009) / 0.033 (0.009) |

| \(q/(\pi/16)\) or observable | 1 | 0.3 | 0.1 | 0.03 |
| --- | --- | --- | --- | --- |
| pi/128-1 | 1.000 (0.000) / 1.000 (0.000) | 0.999 (0.000) / 0.999 (0.000) | 0.997 (0.000) / 0.997 (0.000) | 0.993 (0.001) / 0.995 (0.000) |
| pi/128-2 | 0.999 (0.000) / 0.999 (0.000) | 0.997 (0.000) / 0.997 (0.000) | 0.994 (0.000) / 0.995 (0.000) | 0.987 (0.001) / 0.990 (0.001) |
| pi/64-1 | 0.998 (0.000) / 0.998 (0.000) | 0.995 (0.000) / 0.995 (0.000) | 0.988 (0.001) / 0.989 (0.001) | 0.974 (0.003) / 0.981 (0.001) |
| pi/64-2 | 0.997 (0.000) / 0.997 (0.000) | 0.990 (0.001) / 0.990 (0.001) | 0.977 (0.002) / 0.979 (0.001) | 0.949 (0.004) / 0.962 (0.002) |
| pi/32-1 | 0.994 (0.000) / 0.994 (0.000) | 0.980 (0.001) / 0.980 (0.001) | 0.956 (0.003) / 0.959 (0.003) | 0.903 (0.008) / 0.925 (0.005) |
| pi/32-2 | 0.988 (0.001) / 0.988 (0.001) | 0.960 (0.002) / 0.961 (0.002) | 0.915 (0.006) / 0.921 (0.005) | 0.828 (0.012) / 0.859 (0.009) |

In the second table, the suffix 1 means axis and 2 means diagonal. At the smallest tested rate, the diagonal gives \(0.9867(13)\) at \(s=\pi/128\), \(0.9494(45)\) at \(\pi/64\), \(0.8285(122)\) at \(\pi/32\) and \(0.5520(248)\) at \(\pi/16\). The data are compatible with a profile continuous at zero. They also show a narrowing peak over the measured rates and do not determine whether its width stabilizes as the rate vanishes. At \(\pi/16\) on the axis and rate \(0.03\), the paired infinite-lattice minus square difference is \(-0.03466\) with standard error \(0.00786\). In this sample the patch biases that mode visibly while return and either collision show little difference at the available precision. The sign of a sampled high-frequency mean close to zero is a poor diagnostic, since the true Abel multiplier is positive by (9).

![Sampled Abel profiles with one standard error](scratch54/abel_shape.png)

### 4.3. Per-field positive-clock intervals

**PROVED (fixed rounded inputs).** All entries refer to the unexposed infinite exterior of a revealed finite field. These certificates are simultaneously valid for any completion of each displayed input. C is collision of the field's clock-averaged law, and Abel(C) is the clock average of the field's instantaneous collision. The latter uses the Jensen lower bound and a short-time strict upper bound. Full raw values, including the patch centers, cut norm estimates and total-variation charges per field, are in `scratch54/fields_final.csv`. Columns \(i,j\) refer to \(q=(i,j)\pi/16\).

| Seed | Rate | Radius | ret | 16,16 | C | Abel(C) |
| --- | --- | --- | --- | --- | --- | --- |
| 54501 | 1.0 | 18 | [0.38874495,0.38908382] | [0.38182947,0.38250718] | [0.17358379,0.17398337] | [0.17358379,0.99994376] |
| 54502 | 1.0 | 18 | [0.36825587,0.36861375] | [0.29792168,0.29863741] | [0.16284511,0.16325385] | [0.16284511,0.99994376] |
| 54501 | 0.3 | 27 | [0.17973449,0.18275043] | [0.23165563,0.23768748] | [0.05321985,0.05520597] | [0.05321985,0.99998182] |
| 54502 | 0.3 | 27 | [0.16337734,0.16708443] | [0.18998613,0.19740028] | [0.04791355,0.05023618] | [0.04791355,0.99998182] |
| 54501 | 0.1 | 42 | [0.09306209,0.09912036] | [0.13222050,0.14433702] | [0.02291458,0.02558189] | [0.02291458,0.99999382] |
| 54502 | 0.1 | 42 | [0.07824853,0.08809467] | [0.13434344,0.15403569] | [0.01858415,0.02257456] | [0.01858415,0.99999382] |
| 54501 | 0.03 | 65 | [0.05029313,0.06750686] | [0.05813401,0.09256145] | [0.01106887,0.01678390] | [0.01106887,0.99999814] |
| 54502 | 0.03 | 65 | [0.03110442,0.05623127] | [0.07028194,0.12053561] | [0.00703614,0.01426031] | [0.00703614,0.99999814] |

| Seed | Rate | Radius | 1,0 | 2,0 | 4,0 | 8,0 | 16,0 | 1,1 | 2,2 | 4,4 | 8,8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 54501 | 1.0 | 18 | [0.97335482,0.97403253] | [0.90264538,0.90332309] | [0.70436756,0.70504528] | [0.40037141,0.40104912] | [0.18960128,0.19027900] | [0.95692984,0.95760756] | [0.85862602,0.85930374] | [0.66878682,0.66946454] | [0.46201235,0.46269006] |
| 54502 | 1.0 | 18 | [0.97717555,0.97789128] | [0.91713393,0.91784966] | [0.75175563,0.75247136] | [0.51559796,0.51631369] | [0.37138446,0.37210019] | [0.94392211,0.94463784] | [0.81477343,0.81548916] | [0.56746538,0.56818111] | [0.33786017,0.33857590] |
| 54501 | 0.3 | 27 | [0.91448692,0.92051877] | [0.72993360,0.73596545] | [0.38020600,0.38623785] | [0.14402937,0.15006123] | [0.02612428,0.03215614] | [0.84913627,0.85516812] | [0.62071814,0.62674999] | [0.41253024,0.41856210] | [0.26611603,0.27214788] |
| 54502 | 0.3 | 27 | [0.92357570,0.93098985] | [0.76102219,0.76843634] | [0.46078050,0.46819465] | [0.25022836,0.25764251] | [0.09662877,0.10404292] | [0.83073321,0.83814736] | [0.54655824,0.55397239] | [0.26515549,0.27256963] | [0.13973253,0.14714667] |
| 54501 | 0.1 | 42 | [0.82179250,0.83390902] | [0.53779173,0.54990825] | [0.17059506,0.18271158] | [0.05223940,0.06435592] | [-0.02748314,-0.01536662] | [0.67777732,0.68989384] | [0.38250196,0.39461848] | [0.22085813,0.23297465] | [0.15140746,0.16352399] |
| 54502 | 0.1 | 42 | [0.82683941,0.84653166] | [0.55606555,0.57575780] | [0.24157808,0.26127033] | [0.10964231,0.12933456] | [-0.01976840,-0.00007615] | [0.67763753,0.69732978] | [0.32287950,0.34257175] | [0.12042604,0.14011829] | [0.06476105,0.08445329] |
| 54501 | 0.03 | 65 | [0.68827190,0.72269934] | [0.37315729,0.40758473] | [0.07193403,0.10636146] | [0.00209671,0.03652414] | [-0.05761383,-0.02318639] | [0.48811867,0.52254610] | [0.22339874,0.25782617] | [0.10063577,0.13506320] | [0.07331860,0.10774603] |
| 54502 | 0.03 | 65 | [0.67036908,0.72062275] | [0.35377866,0.40403233] | [0.11379204,0.16404570] | [0.02423337,0.07448704] | [-0.06499806,-0.01474439] | [0.47534877,0.52560244] | [0.15747695,0.20773062] | [0.02607483,0.07632850] | [0.01269509,0.06294876] |

### 4.4. Numerical arithmetic for the positive clocks

**⟨1⟩1. Sparse clock solver.** The factorization in `scratch54/fields.py` only proposes \(w_j\) for \(D^{-1}\hat h_j\). With \(u=2^{-53}\), a chain of \(m\) rounded elementary operations contributes relative factor \(\gamma_m=mu/(1-mu)\) to its absolute-value majorant. This follows by bounding products of \((1+\delta_i)^{\pm1}\), \(|\delta_i|\le u\), by the geometric series. The code checks \(N\le10^5\), \(k\le6000\), \(a+b+4+\max|V|\le100\), uses IEEE binary64 with one BLAS thread, and charges absolute underflow in the norms. Each row of \(D\) has at most five entries, consisting of the complex diagonal and four signed imaginary unit entries. Separating real and imaginary parts, fewer than 12 operations per component bound the residual formation error by \(\gamma_{12}(\|\hat h_j\|+(a+b+4+\max|V|)\|w_j\|)\). The extra \(2\cdot10^{-14}\) coefficient in the code exceeds this bound, even after norm rounding. A norm uses two products per complex entry and sums nonnegative squares. The \(2N+20\) operation budget gives \(\gamma_{2N+20}<2.3\cdot10^{-11}\), covered by \(1+10^{-8}\) and the additive \(10^{-130}\) in the stored residual. These estimates allow the last square root and rounding of the real diagonal \(a+b\). The cut has up to four entries in any row, and its rounding error on the approximate coefficients is covered by the same norm slack and the explicit \(10^{-10}\) in \(G\). Applying the cut is bounded in absolute norm error by \(4\gamma_{12}\) times the norm of the coefficient stack. The stack norm is within \(E\) of one. Its error allowance covers cancellation in individual cut entries. The sums of squared cut norms are nonnegative, so \(k\) additional summands incur only a relative \(\gamma_k\) error.

**⟨1⟩2. Insert the verified errors.** The exact solve has operator norm at most \(1/(a+b)\); the one-step error in \(\hat h_{j+1}\) is at most \(2a\) times the solve error plus the rounding of \(h_j-2a w_j\), covered by \(3\cdot10^{-15}(\|\hat h_j\|+2a\|w_j\|)\). The local coefficient costs another \(\alpha\) times the solve error. An inserted error at one step has its entire future coefficient sequence of norm equal to the inserted vector's norm by the Gram identity in §3.6. Summing all defects and adding the tail bound \(\|\hat h_k\|\) covers the difference in the full stacked vector. The script doubles both charges and adds \(10^{-10}\). The cut-norm certificate adds \(4E\) to the measured norm and outward allowances. The cosine centers use the directed cosine table from the rational finite-time computation (modulo 32). Rounding the nonnegative site norms and normalizing their sum, the final signed cosine sum, and the collision dot product incur less than \(10^{-8}\) absolute error using the \(\gamma_m\) bound with the stated \(N,k\). In particular there are at most four elementary operations per site per coefficient and at most \(N\) in each final sum, with normalization of a nonzero stack. The \(10^{-8}\) and final directed decimal padding cover those operations. The saved strict upper endpoint for Abel(C) uses \(e^{-\lambda\tau}\ge1-\lambda\tau\) and adds \(10^{-9}\) before outward decimal rounding.

**⟨1⟩3. Time-domain landing decision.** In `scratch54/time.cpp` each substep uses a degree-20 Taylor vector for \(-iH_F\Delta\), with \(\Delta\|H_F\|\le2\). The norm bound follows from the maximum diagonal magnitude plus 4 and the extra substep beyond the ceiling in the binary64 implementation. The exact local truncation is at most \(2^{21}/21!\) times the initial norm, by the integral remainder with unitary evolution. The same coefficient gives a bound for the time integral of the exact polynomial's residual. On arithmetic, if \(s\) is the numerical substep start, the norm error in term \(j\) is bounded by \(25j u(2^j/j!)\|s\|\), by applying the row-wise absolute majorant from step 1 at each recurrence and including the rounding of the step length and division by \(j\). It follows directly by bounding the product of the \(j\) per-step factors \(1+\gamma_{12}\) and scalar rounding factors by \(1+25ju\) for \(j\le20\). Thus the sum of coefficient errors is below \(25u\cdot 2e^2\|s\|\). Summing the terms costs at most \(\gamma_{20}e^2\|s\|\). These constants and the Taylor integral remainder give error below \(2\cdot10^{-13}\) per substep, even with \(\|s\|\le1.000001\). That norm bound follows inductively from exact unitarity, the error just obtained, and the guard of \(10^5\) substeps. The integrated error in evaluating the cut of the polynomial using the rounded terms is at most \(2\cdot10^{-13}\) times the total time, since the square cut has norm at most \(\sqrt2\) and the same coefficient bound applies. The implementation uses Minkowski on the cut polynomials, adding \(\Delta/(j+1)\) times each coefficient cut norm. Each non-corner side site maps to one distinct exterior site. At a corner there are two exterior sites, exactly as counted in the code. Norm summations on the boundary and the accumulation over at most \(21\cdot10^5\) terms cost less than the relative slack \(10^{-5}\). Duhamel for the piecewise polynomial with its endpoint rounding included gives the full state error charge \(\text{flux}(1+10^{-5})+(\#\text{steps}+t)2\cdot10^{-13}\). The comparison also uses the factorial open-square bound where smaller. For products in its guard range the arithmetic relative error is bounded by \(\gamma_{2(L+1)}<7\cdot10^{-14}\), covered by using 6 in place of \(4\sqrt2\) for the probability charge. Finally the clock or patch state error costs at most twice that in any prefix probability for the unnormalized trial, with the extra \(2\cdot10^{-12}\) padding and the third step-error factor in the patch charge covering arithmetic in the squared norm and long-double cumulative sum. These estimates apply to the rounded inputs as exact values. A script guard exits on an undecided comparison at the radius cap. All scheduled draws in the table finished with certified inequalities.

### 4.5. Sampled strong-disorder check

**NUMERICS.** \(J=1,\ \sigma=1000,\ a=.05\), 16,000 iid Gaussian fields on the open \(7\times7\) square, seed 54900, binary64 diagonalization. The fixed-time comparison has an extra infinite-volume patch error at most \(4\sqrt2(.05)^4/4!<1.48\cdot10^{-6}\) in each displayed observable from the deterministic factorial cut. The plateau column uses the diagonal ensemble of this patch. The disorder ratio used for this check falls outside the range of the explicit small plateau remainder (11), so the plateau comparison is only sampled.

| Quantity | Fixed-time leading | Sampled fixed time (SE) | Plateau leading | Sampled patch plateau (SE) |
| --- | ---: | ---: | ---: | ---: |
| Return | .999645805 | .999652514 (.000005922) | .996455092 | .996484659 (.000233292) |
| \(F(\pi,0)\) | .999645805 | .999650155 (.000008319) | .996455092 | .996437674 (.000318916) |
| \(F(\pi,\pi)\) | .999291609 | .999305129 (.000011842) | .992910185 | .993076615 (.000460915) |
| \(F(\pi/4,\pi/4)\) | .999896259 | .999898204 (.000001735) | .998961721 | .998941135 (.000074811) |

The return leading coefficients use four incident edges in (10)–(11). The finite-time bound in (14) is a rational check using \(\pi<22/7\) and an exponential-series tail bound, saved in the constants script. The collision built from each leading law with neighbour probability \(\alpha\) is \((1-4\alpha)^2+4\alpha^2=1-8\alpha+20\alpha^2\). For either expansion with \(4\alpha\le1\), its error is at most twice the total variation remainder by the product-law argument.

## 5. What failed and what is there instead

- **D4 correctly identifies the limit with \(\widehat\Pi\) when the plateau has full mass.** Pointwise existence alone can coexist with loss of mass, so the proposed diagnosis one wavevector at a time fails. Existence with continuity at zero gives the stated tightness equivalence. Both time means give a temporal gap atom at every \(q\) even if mass is lost. Its equality with the spatial transform is an almost-everywhere result.
- **D3 requires the detector convention.** The radius-10 numerical budget is for the square. For the diamond, (2) gives the reverse inequality with an explicit positive frequency average. A single rational-grid cosine can have exterior phase exactly one. In **D5**, therefore, absolute tail truncation is a sufficient general error bound, not a necessary requirement for each frequency or each one-sided bound. The total-variation argument readily certifies a negative ordinary-time Fourier value.
- **D6 is a positive-rate procedure.** Finite-query positive-height bounds certify landings and fixed fields. Repeated sampled successes, or broad intervals on a clock grid, do not certify Gaussian-ensemble averages or full-mass zero-height limits. The finite-query obstruction addresses quenched detectors. The annealed majority-eigenstate argument uses spectral averaging across unobserved values of the root potential and escapes that obstruction.

## 6. What to do next

Return has the clearest leverage. It has a positive temporal gap law, a certified positive limiting mean, and a uniform instantaneous lower bound. Optimizing the majority criterion is a concrete one-sided problem. I would first replace the bound on \(\|\mathbf q_E\|^s\) in the whole cavity by near and far bounds tailored to the majority threshold, using the excursion test and energy slicing of `z-retention`. Subjective odds \(55\%\) for an improvement by two orders of magnitude in the all-time floor in one campaign, and \(25\%\) for a certified return plateau floor of \(0.01\). Collision inherits local lower bounds and admits a separate positive gap law through (7). Its all-time floor from the square is stronger than squaring the instantaneous return floor.

The zero-frequency curvature and an accurate generic signed wave at long times retain the tail difficulty of escape. The time-averaged imbalance enjoys a uniform positive lower bound, but its certified size is too small to resolve the sampled contrast. I would test temporal gap moments of the checkerboard and axis observables with low-order Gauss and zero-Radau brackets as in `fm-return`, using the positive trace law of §3.2 and recycling its commutator columns. Subjective odds \(65\%\) of a nontrivial rate-\(0.1J\) checkerboard bracket from that route and \(20\%\) of a macroscopic zero-clock lower bound from it alone. For an accurate ordinary-time checkerboard trace at \(Jt=4.7\), a new terminal-specific residual test is likely more useful than replaying larger escape barriers. Subjective odds \(25\%\) of width \(0.01\) there with one campaign at the present memory cap.

## 7. Reproduction

Run `scratch54/reproduce.sh` from this repository. It fixes the numerical thread counts and niceness and regenerates the source, forward replay, finite tables, rational comparisons, four sampled files, per-field checks, strong-disorder sample and the profile figure. It takes significantly longer to replay all 360 realizations at the smallest clock than to regenerate the printed tables. The CSVs contain the actual sample seeds, times, uniforms, patch and infinite-lattice landing decisions and the detector-specific field brackets. The Hermite replay stores site-mass endpoints. The archived full run through \(38/8\) checks each endpoint norm range against the independent shell norms. A guarded replay matched it byte for byte through every completed line up to and including mesh 30 and regenerated the complete finite table. The reproduction script therefore uses 30 Taylor cells. Use `scratch54/verify.py` for exact mass regrouping and output-width checks.

Project sources read are the dictionary, status register, `paper/open.tex`, the nodes cited in the proofs, REPORT51 with REVIEW51, REPORT52 and the local `LIT_fourier.md` note. The literature note was read as project context. No primary literature claim from it enters the report. No result or numerical primitive from unrefereed REPORT52 enters the proofs.
