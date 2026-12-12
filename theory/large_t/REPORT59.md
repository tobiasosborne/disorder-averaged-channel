# Report 59. Which way along the wall?

**Rung 3 · 12 December 2026 · Research draft for independent review by the other model**

## Summary

PROVED denotes a derivation in this draft, subject to that review. The record is unchanged. The system is the Dirichlet upper half of the square lattice, with independent Gaussian site energies. The benchmark is $(\alpha,\sigma/J)=(1/3,1/5)$.

1. **PROVED. One-way crossing, zero ballistic speed on the conducting intervals** (§§3–8). Write $u=Jt$, $\lambda=\sigma/J$. At $\alpha=1/3$ take the interval centred at $-(1+\sqrt3)/2$ in $J$ units, of half-width $.003$ for $0<\lambda\le .201$ or $.00005$ through $.206$. The bulk there is pure point and the wall purely absolutely continuous of multiplicity one. The interval wave passes every fixed right cut almost surely. After averaging, it passes every $m(u)\ge0$ with $m(u)\log(2+u)/u\to0$, yet has vanishing mass beyond any $c u$, $c>0$. Reverse direction on reversing either gap or field.
2. **PROVED. Deterministic packets** (§8). For the unfiltered channel the instantaneous liminf beyond that cut is at least the mean spectral mass in the directed interval. Wider intervals give a rightward liminf $\ge .528$ for (8.5) on just two rows, $|x_1|\le16$, at $0<\lambda\le .03$, and $\ge .616,.501$ for the 30-row packet through $.130,.137$ respectively. The short packet has displacement $\ge .58u-37$ through $u=.3/\lambda$. No effective onset is claimed for the liminf.
3. **PROVED without a preprint** (§§5,8,14). All nonzero positive wall inputs lose plateau trace at the weak couplings in item 1. The benchmark boundary-site defect exceeds $e^{-250}$. The instantaneous channel at every flux and $\lambda>0$ converges against compact tests to the averaged pinching on atoms. Positive defect precludes weak convergence in trace class.
4. **PROVED** (§§4,9,12). A model-dependent functional of coherent channel blocks gives the corrected current, normalized to $+1$ for the lower interval and $-1$ for the upper one, equal to the bulk Chern marker and $-2\pi$ times the ordered Elgart–Graf–Schenker conductance. Equation (9.5) bounds finite approximation errors.
5. **REFUTED** (§§2,9). No site mixture can drift on the wall. Inputs confined to the boundary row give only field-even drift. Scalar temporal windows cannot universally select absolute sample energy. **PROVED** (§10). For a different two-row packet at the benchmark on $53\times53$ and the wall, $d_\phi(2)>1.35$ and $d_\phi(u)\ge u^2/25$ through $16/5$, odd under field reversal.
6. **PROVED** (§§11,13). All fluxes have exponential confinement and absolute displacement below $10^{44}$ for $\lambda\ge11.249903$. For $0<\theta=2\pi\alpha\le10^{-40}$, $\lambda\le\theta^{5/4}/10$, the first-branch packet has displacement between $.78$ and $3.22$ times $\sqrt\theta\,u$ through $u=1/\theta$.
7. **OPEN.** No proof or refutation of $10^{-6}u-10^3$ for some unfiltered two-row packet at the benchmark, or even a benchmark majority. **CONDITIONAL.** Exponentially localized bulk intervals covering a full Lebesgue set would exclude all ballistic rates (7C). The periodic estimate (15.1) would give a bulk tail upper bound of exponent $\min(1,b)$. Neither premise is proved.
8. **Reproduce** all new integer certificates with `bash theory/large_t/scratch59/run.sh` from the root. Section 16 lists outputs, reading levels, open questions and odds.

## 1. Notation and domains

| Dictionary | Convention in this report |
|---|---|
| $A,H$ | Insert the Peierls factors, $A_\phi(x+e_1,x)=1$, $A_\phi(x+e_2,x)=e^{i\phi x_1}$, $\phi=2\pi\alpha$, with conjugates on reversed bonds. Always restrict by deleting bonds. |
| Units | $K=H/J=K_0+\lambda V$, $K_0=-A_\phi$, $V=\operatorname{diag}(v_x)$, $\lambda=\sigma/J>0$, $u=Jt$, $L=JT$. Energies and resolvents $G(z)=(K-z)^{-1}$ are in $J$ units unless specified. Subscript 0 on a Hamiltonian means the clean comparison. |
| Geometry | $X=x_1$, $Y=x_2$ as multiplication operators. The wall space has $Y\ge0$. Use subscript $+$ for that space when both spaces occur, $j$ for extension by zero, $D=jj^*$. Distances without subscript are Manhattan distances. |
| Scaling and distances | $h=J/\sigma=1/\lambda$, $\widetilde H=H/\sigma$. For a launch at $o=(0,0)$, $P_R(t)$ denotes mean probability at sup distance at least $d=R+1$ for an integer $R\ge0$. Use the translated detector at other sites. |
| Channel | $U(u)=e^{-iuK}$, $\Phi_t(\varrho)=\mathbb E U(u)\varrho U(u)^*$. $E_{xy}=\lvert x\rangle\langle y\rvert$. $\mathsf P_I$ is the spectral projection in the indicated units. In the atomic formula the mark is complex, $\mathsf P_{\{E\}}(x,o)$. Bars on scalars and matrices mean complex conjugation except on window averages. |

$J>0$, $v_x$ independent standard real Gaussians of density $\rho$, $M=\rho(0)=1/\sqrt{2\pi}$. No premise about the spectrum or channel is taken from a previous magnetic draft.

**1A. PROVED.** The following limiting and propagation rules hold on all three geometries. The ordinary window is $T^{-1}\int_0^T\Phi_t\,dt$, the Abel window is $\int_0^\infty a e^{-at}\Phi_t\,dt$ for a physical rate $a>0$, and their limits use $T\to\infty$ and $a\downarrow0$, respectively. The plateau entry $\Pi_{xy}$ is the limiting output population at $x$ for a site launch at $y$.

⟨1⟩1. Real diagonal multiplication is self-adjoint on its multiplication domain with the finite vectors as a core by truncation. The hopping has norm at most four by row and column sums. The same domain and core therefore work for the sum. Open exhaustions extended by the exterior diagonal agree eventually on each core vector. Applying the resolvent bound $1/|\Im z|$ on the dense image of the core under $K-z$ proves strong resolvent convergence. The same argument works for continuously varying couplings on the core. Resolvent algebra approximation gives convergence on continuous tests vanishing at infinity. Scalar site measures have fixed full mass, so tightness gives weak convergence. Polarisation gives the cross measures, and applying this to norms as well as matrix elements gives strong convergence for bounded continuous tests. Spectral kernels are measurable by continuous approximation and the monotone class argument.

⟨1⟩2. Write $\omega_{xy}(I)=\mathsf P_I(x,y)$ and $\mu_y=\omega_{yy}$. Cauchy–Schwarz on partitions gives total variation at most one. For each matrix unit and output entry, the product of two such measures integrates the phase of an energy difference. Its ordinary and Abel windows converge boundedly to the indicator of equal energies. Thus the limits against compact tests are
\[
 \Phi_\infty(\varrho)=\mathbb E\sum_E\mathsf P_{\{E\}}\varrho\,\mathsf P_{\{E\}},
 \qquad
 1-\sum_x\Pi_{xy}=\mathbb E\mu_y^{\rm cont}(\mathbb R).
\]
Here the sum runs over atoms, with the entire eigenspace at each atom. The first formula extends from matrix units by trace-norm contraction (pinching is contractive by duality with the block diagonal compression) and finite-rank approximation in the tests. The second follows by summing nonnegative terms. At positive defect neither the window nor the instantaneous channel can converge weakly in trace class at that launch, since the identity test has value one and any instantaneous limit would have the same window limit.

⟨1⟩3. With the exterior of $y$ fixed the Schur formula gives $G_{yy}=1/(\lambda v_y-\zeta)$ with $\Im\zeta\ge\Im z>0$, and the column has numerator independent of $v_y$. Integrate $\Im G_{yy}/\pi$ against the site law, then let the height go to zero against continuous compact tests. The Poisson kernel has integral one, giving
$\mathbb E_{v_y}\mu_y(B)\le M |B|/\lambda$ on Borel sets, even sets depending on the exterior. In particular any fixed cut has zero projection almost surely. Nevertheless the spectrum in either infinite geometry is almost surely $\mathbb R$. For each rational energy and each integer $n\ge1$ prescribe the centre diagonal within $1/n$ of the energy, its four neighbours within one of $n+|E|+2$. These events occur on infinitely many disjoint interior stars by independence and positive densities. Set the centre amplitude to one and the four neighbour amplitudes to cancel the hopping from it in their equations, of modulus at most $1/n$. The residual norm is at most $1/n+8/n$ by the hopping norm. Use closedness of the spectrum.

⟨1⟩4. In the interaction picture for the diagonal, the norm of the term of hopping order $m$ is at most $(4|u|)^m/m!$ by simplex integration. A column agrees with an open restriction up to orders strictly below the distance to the removed sites. In particular leaving a set at distance $b$ costs at most
\[
 {\cal R}_b(u)=\sum_{m\ge b}(4|u|)^m/m!\le e^{4e|u|-b}
\]
in vector norm for any unit launch with that separation. Twice this bounds the norm difference of columns, or of waves with the same support condition. The commutator velocity $W=i[K,X]$ has norm at most two by row sums. On finite vectors
\[
 U(u)^*XU(u)-X=\int_0^u U(r)^*WU(r)\,dr .
\]
Indeed differentiate on finite restrictions and pass to matrix elements by the series with an extra factor of the initial radius plus $m$. Closure of $X$ extends the identity on its domain. For a state of finite first absolute moment the expected displacement equals the pairing with this bounded difference. To justify this even without a second moment use the clipped functions of $X$ and of $|X|$ at height $n$, whose commutators have norm at most two and converge strongly by finite columns. Monotone convergence for $|X|$ then dominated convergence for $X$ give the claim. Denote the averaged difference by $D_\phi(u)$ and its pairing with $\varrho$ by $d_\phi(u;\varrho)$.


## 2. Symmetries and a complete zero test

**2A. PROVED.** In the specified gauge write $S_{xx}=(-1)^{x_1+x_2}$, $C$ for conjugation and $B$ for $x_1\mapsto-x_1$. Write $\mathcal A_Z$ for action on operators by $Z(\cdot)Z^{-1}$, real-linear for antiunitaries. Reflection carries a patch to its reflection. Then
\[
 \Phi_{-t}^{\phi}=\mathcal A_S\Phi_t^\phi\mathcal A_S,\qquad
 \Phi_{-t}^{-\phi}=\mathcal A_C\Phi_t^\phi\mathcal A_C,\qquad
 \Phi_t^{-\phi}=\mathcal A_B\Phi_t^\phi\mathcal A_B,\qquad
 (\Phi_t^\phi)^*=\Phi_{-t}^\phi
\]
in the last case under trace duality. The corresponding rules for real displacements are
\[
 d_\phi(-u;\varrho)=d_\phi(u;S\varrho S),\qquad
 d_{-\phi}(u;\varrho)=d_\phi(u;S\bar\varrho S)
                    =-d_\phi(u;B\varrho B).
\]

⟨1⟩1. The identities follow samplewise from $K_\phi(-v)=-S K_\phi(v) S$, $C K_\phi C=K_{-\phi}$, and reflection of the hopping and potential. Gaussian sign and permutation invariance allow averaging. The adjoint follows by cyclicity. $X$ changes sign only under $B$. Substituting any real population test gives the same rules without that minus sign, with the detector reflected as appropriate. For the directed current $-2J\,\Im(A_\phi(y,x)\Phi_t^\phi(\varrho)_{xy})$ on $x\to y$ the checkerboard and conjugation operations each supply one minus sign and reflection just relabels the bond. The current formula follows by differentiating the diagonal evolution, which involves only the bounded hopping row.

⟨1⟩2. Magnetic shifts $|x\rangle\mapsto e^{i\phi a_1x_2}|x+a\rangle$ preserve the hopping and shift the disorder. Those with $a_2=0$ preserve the half-plane, so the displacement is invariant under them. In particular all site launches have zero displacement by the preceding rules at their own reflection axis (site phases cancel), and all mixtures do too. This also proves field-even site populations and field-even, time-odd site-launch currents. A patch needs the reflection symmetry for the zero drift conclusion.

⟨1⟩3. For more detail pass by the diagonal gauge $e^{-i\phi x_1x_2}$ to horizontal forward hopping phase $e^{-i\phi x_2}$ and vertical phase one. Now horizontal shifts are ordinary. Use this gauge separately at each flux for the following table, transporting the input too. $B,C,S$ obey the same rules between gauges. Only the part odd under $\mathcal A_{BSC}$ contributes to drift. More precisely decompose Hermitian inputs into simultaneous signs for the commuting involutions $\mathcal A_S,\mathcal A_C,\mathcal A_B$. Writing $p$ for the checkerboard sign and $q$ for the reality sign gives

| $p$ | $q$ | contributing reflection sign | time sign | field sign |
|---|---|---|---|---|
| $+$ | $+$ | $-$ | $+$ | $+$ |
| $+$ | $-$ | $+$ | $+$ | $-$ |
| $-$ | $+$ | $+$ | $-$ | $-$ |
| $-$ | $-$ | $-$ | $-$ | $+$ |

Each entry follows by substitution. For finite inputs first identify terms by horizontal translation, summing entries with the same row pair and horizontal difference. The table then selects exactly the components unconstrained by these sign and translation rules. Indeed the quotient has formal basis indexed by the two rows and the difference, with adjunction reversing difference and exchanging rows. Projection to the indicated signs enforces all the relations on a real linear functional at generic flux and time, and arbitrary real functionals on the surviving components extend by the sign rules. At self-reversing flux discard the field-odd part as well. In a single row the real symmetric horizontal coherences cannot contribute and imaginary coherences at even separation cannot contribute either, by adjunction and reflection. In particular the field-odd displacement requires distinct rows in this gauge. On the wall itself both gauges agree.

⟨1⟩4. There is also an exact all-input test including accidental cancellations. Keep a pair of walks of lengths $m_1,m_2$ from the two input indices to a common landing, with unit-time dwell fractions $l,l'$ summed by site on the two simplices. Form the coefficients of the output population by integrating
\[
 (iu)^{m_1}(-iu)^{m_2}\,a(P)\overline{a(P')}
 \sum_{n\ge0}\frac{(-\lambda^2u^2\|l-l'\|_2^2/2)^n}{n!},
\]
where $a$ is the ordered hopping phase product and the simplex volumes are $1/m_i!$. This is the interaction expansion of 1A followed by the Gaussian characteristic function. Multiply by landing $X$ minus the first launch $X$ (unitarity supplies the subtraction), and sum against the input. All coefficients of degrees $m_1+m_2+2n\ge1$ must vanish for zero drift at all times, and that countable list is sufficient. Indeed $\|l-l'\|^2\le2$. For fixed lengths, fixing the first launch and summing over the other and the landing leaves at most $4^{m_1+m_2}$ choices by reversing the second walk, and the same column bound holds. Thus the coefficient operators converge absolutely on compact complex disks by the row and column estimate with majorant $8|u|e^{8|u|+\lambda^2|u|^2}$. Pair with any trace-class input by continuity. The identity theorem proves both directions.


## 3. Bulk localization, including a conditional estimate

**3A. PROVED with integer enclosures.** Let $\alpha=1/3$, $\gamma=-(1+\sqrt3)/2$ and $I=(\gamma-\epsilon,\gamma+\epsilon)$. Take any row of
\[
\begin{array}{c|c|c|c|c|c}
\lambda_* &\epsilon&w&B_0&k& B_c\\ \hline
 .030&.500&.0005&100000&.012&10500\\
 .100&.280&.0005&100000&.016&5000\\
 .130&.210&.0005&100000&.014&8500\\
 .137&.194&.0005&100000&.014&11000\\
 .201&.003&.002&100000&.012&8700\\
 .206&.00005&.00005&250000&.010&9300
\end{array}
\]
and $0<\lambda\le\lambda_*$. In the **plane**, set $s=2/3$. For $\Re z\in\overline I$, $\Im z\ne0$,
\[
 \sum_x e^{w|x-y|_1}\mathbb E |G_{xy}(z)|^s\le B_0 .                 \tag{3.1}
\]
The same bound holds conditional on $|v_x|<b'$ on any deterministic finite set, $0<b'\le1/2$. This extra uniformity will allow the use of very rare events. All probabilities in the proof refer to the original Gaussian field or such conditioning. The arithmetic programs for this section are included in scratch59, adapted from the previous bulk calculation. The proof and hypotheses are given here.

⟨1⟩1. **Clean estimates.** Write $b_0=-\gamma$, $\Delta=2-b_0$, $p(E)=E^3-6E$. Use horizontal periods of three sites and vertical Fourier transform. In the fibre with quasi-momenta $q_1$ per cell and $q_2$ per site the diagonal is $-2\cos(q_2-2\pi r/3)$ for $r=0,1,2$ and the links are $-1$ with wrap phase $e^{\pm iq_1}$. In the characteristic determinant the diagonal product is $E^3-3E+2\cos(3q_2)$, the transpositions give $-3E$ and the cycles $2\cos q_1$. Thus the spectrum is $|p(E)|\le4$, the three intervals $[-1-\sqrt3,-2]$, $[1-\sqrt3,\sqrt3-1]$, $[2,1+\sqrt3]$. Also $p(K_0)$ is minus the sum of the four ordinary translations by $\pm3e_i$. This follows by the fibre polynomial identity. Since
\[
 4-p(E)=(1+\sqrt3-E)((E-\gamma)^2-\Delta^2),
\quad 2+2\sqrt3<1/.182,
\]
we have
\[
 \|(K_0-\gamma)g\|^2\ge\Delta^2\|g\|^2+.182\sum_{\{x,y\}}|g_x+g_y|^2 . \tag{3.2}
\]
In this clipping argument neighbours mean the four **three-step** neighbours, counted once per bond.

⟨2⟩1. For $z_0=\gamma+i\eta$, $|\eta|\le.04$, $g=(K_0-z_0)^{-1}\delta_a$ has norm $\le.76$ and norm on $a+3\mathbb Z^2$ at most $.05$. For the first bound the largest norm occurs at zero height. Magnetic translations give one third the normalized integral of the fibre trace for its square. Minus the second logarithmic derivative of the absolute determinant gives integrand
\[
 6b_0/(p(\gamma)+S_0)+(3b_0^2-6)^2/(p(\gamma)+S_0)^2,\quad
 S_0=2\cos q_1+2\cos(3q_2).
\]
Here $p(\gamma)>5.647$ and $|3b_0^2-6|<.403$. The second inverse moment of $p(\gamma)+S_0$ is below $.27^2$. Both checks expand through order 40, using zero odd moments and even moments $\binom{2n}{n}^2$ by taking constant terms (choose $n$ positive steps then match their directions). For higher terms use $4^{2n}$ and the geometric sum and its derivative. For the sublattice use the inverse
$(K_0^2+z_0K_0+z_0^2-6)(p(K_0)-p(z_0))^{-1}$. The second factor preserves the sublattice and its column norm is at most $.27$ since $\Re p(z_0)=p(\gamma)+3b_0\eta^2$. Compression of the first factor there is $z_0^2-2$, of modulus at most $.18$.

⟨1⟩2. **Clipping.** Put $r=\lambda_*/.2$, $b=.575$, $a_0=.149$, $A_0=23/8$. Mark $|v_x|>A_0$ high. Set $u_x=(b^2-.04v_x^2)_+$ and let $m_x$ count high neighbours. With $L_m(u)=a_0u/(ma_0+u)$ put
\[
 U_x=u_x+\sum_{y\sim x:\ y\ {\rm low},\,m_y=0} L_4(u_y)
 \quad(x\ {\rm low},\,m_x\ge1),\qquad
 R_a'=\sum_{x\sim a:\ x\ {\rm low}}L_{m_x}(U_x)
\]
where the latter calculation treats $a$ as high irrespective of its value. Clip $\lambda v_a$ in absolute value at $r\sqrt{b^2+R_a'}$ with sign retained, obtaining diagonal $V_c$ and residual $D_a'=\lambda v_a-V_c(a)$. Low sites are unchanged. Then
\[
 \|V_c g\|\le (rb/\Delta)\|(K_0-\gamma)g\|.
\]
Indeed $.182(b/\Delta)^2>a_0$. Divide the squared comparison by $r^2$. Low sites have unused allowance at least $u_y|g_y|^2$. Those with no high neighbour can give one fourth to each adjacent low site with a high neighbour, using
$a_0|g_y+g_x|^2+(u_y/4)|g_y|^2\ge L_4(u_y)|g_x|^2$ by square completion. At each recipient distribute $U_x$ equally to its $m_x$ high neighbours by the same inequality. Neither site allowances nor bonds are duplicated.

⟨1⟩3. **Two scalar bounds.** For a full Gaussian, any $\beta\in\mathbb C$, $A'\ge A_0$,
\[
 \frac{\mathbb E (|v|-A')_+^s |v-\beta|^{-s}}{\mathbb E |v-\beta|^{-s}}
 \le M e^{-(A')^2/2}\,2.49\, A_0^{-1/3}.                         \tag{3.3}
\]
For a density proportional to $e^{-v^2/2}|c_1v+c_2|^s/|v-\beta|^s$, with nonzero affine numerator, the moment of $\min(v^2,24)$ is at most three. The survival probabilities of $|v|$ at $j/8$, $j=4,\dots,23$, are at most the following percentages in order
\[
 93,89,85,80,76,71,66,61,55,50,45,39,34,29,25,21,17,14,11,8.       \tag{3.4}
\]
The last two bounds are automatic at a site conditioned as above. Details of the enclosures follow.

⟨2⟩1. All comparisons are linear after clearing the normalizer. Average real projections of each complex affine factor over independent angles, taking the indicated power, positive or negative. The average is the corresponding modulus power times the finite positive average of $|\cos\theta|^{\pm s}$. Thus it suffices to use real poles and real affine numerators, by Tonelli, with pole nonnegative by reflection. Constant factors cancel.

⟨2⟩2. For (3.3) write $a=A'$, $y=a(\beta-a)$, and $|v|=a+x/a$ on the two tails. If $y\le0$, the denominator is at least $(1+\beta^2)^{-s/2}$ by Jensen. The two ratios of powers on the tails are bounded by one and $x^s/a^{2s}$, respectively. Using $\int_0^\infty x^se^{-x}dx\le1$ by concavity gives coefficient $\le(1+A_0^{-2})^{s/2}(1+A_0^{-2s})<2.49$ after removing $M e^{-a^2/2}A_0^{-1/3}$. For $y\ge0$, convex pairing on $[-\beta,\beta]$ and $2M e^{-A_0^2/2}/A_0<.005$ give denominator $\ge.995\beta^{-s}$. The coefficient is then at most
\[
 \frac{(A_0/a)^{1/3}}{.995}\left[
 (1+y/a^2)^s \int_0^\infty \frac{x^s e^{-x-x^2/(2a^2)}}{|x-y|^s}\,dx
 +\left(\frac{1+y/a^2}{2a^2+y}\right)^s\right].
\]
For $y\ge8$ split at $y/2$, using $e^{-x}\le e^{-y/4-x/2}$ above it. The integral is at most $(2/y)^s+5.12e^{-y/4}$. Indeed for the rescaled integral the kernel $|x-y'|^{-s}$ against density $x^se^{-x}$ costs at most $(2(s/e)^s)^s/(1-s)<2.56$ by integrating the mass bound $\min(1,2r'(s/e)^s)$ for radius $r'$. The two terms multiplied by $(1+y/A_0^2)^s$ decrease from eight onwards, giving upper coefficient $(1.6(.4+5.12\cdot.136)+.25)/.995<2.49$.

⟨2⟩3. For $0\le y\le8$, overflow.py splits $a$ at $13/4$ and $4$, using the upper endpoint in the exponential and the lower elsewhere, and the upper $y$ endpoint outside the integral. For $i/N\le y\le(i+1)/N$, $N=256$, integrate over cells $(j-i)/N\le x-y\le(j+1-i)/N$, $-1\le j<24N$. Use $x\le(j+2)/N$ for the power, $x\ge\max(0,j/N)$ in the exponential on the positive part. Beyond 24 the cost is $\le2e^{-24}<2\cdot10^{-10}$. The primitive $3\sqrt[3]{x-y}$ uses signed real roots with two units added per difference at scale $10^8$. All powers are bounded by integer cube roots of scaled rationals. The Newton iteration from above the root decreases to the floor by the arithmetic-geometric mean inequality. The exponential $e^{-x'}$ is bounded above by $(1+x'/2^{28})^{-2^{28}}$ with reciprocal and squarings rounded up at $10^{20}$. Integer ceilings give $2.4812,2.3728,2.2405$.

⟨2⟩4. In finer.py normalize the numerator before taking its power to $v-c$ with $|c|\le8$ or $1-cv$ with $|c|\le1/8$. For pole $\beta\ge16$ include a factor $\beta^s$. At $|v|\ge8$ the numerator before its power is bounded by $2|v|$. In the scaled case either $|v-\beta|\ge\beta/2$ or $\beta\le2|v|$. Thus the unnormalized integrand is bounded by $4v^2e^{-v^2/2}(1+\mathbf1_{|v-\beta|\le1}|v-\beta|^{-s})$. Its tail integral is below $10^{-6}$ by integration by parts giving $2(8+1/8)e^{-32}$ for the first term before factor four, and $6\cdot64 e^{-32}$ for the singular part.

⟨2⟩5. For $N=128$, $i/N\le\beta\le(i+1)/N$, $0\le i<16N$, use $(j-i)/N\le v-\beta\le(j-i+1)/N$, $-8N-1\le j<8N$, so $v\in[j/N,(j+2)/N]$. These cells cover $[-8,8]$. The same primitive as above has scale $10^5$. For poles beyond 16 use ordinary $v$ cells of width $1/N$ with first padded weight zero and scaled inverse between $(16N/(16N+|j|+1))^s$ and $(16N/(16N-|j|-1))^s$. Bound the Gaussian by reciprocating the exponential series through term 160 with remainder at most twice term 161 (argument at most 33). Bound the affine factors at endpoint extrema including zero where possible, using four corners for the bilinear expression. Numerator root and reciprocal meshes are $1/64,1/256$ respectively, with scales $10^6$ for Gaussian and $10^4$ for numerator power. At threshold $m/N$ keep $-m\le j<m-1$ for the inside lower sum. Put the remaining cells and tail allowance into the outside upper sum. Test $(100-p')\,{\rm outside}\le p'\,{\rm inside}$ by integer comparisons for (3.4). For the moment test round $\min(v^2,24)-3$ up in units of $1/32$ at the largest absolute argument of each cell, using upper bounds for the positive part, lower for the negative magnitude and outward rounding when reducing numerator scale by 100. The tail multiplier is $21\cdot32$. The matrix products here and in overflow.py have positive terms with maximum entry times maximum row sum checked before use, and the final factor 100 checked separately, within signed 64 bits.

⟨1⟩4. **Residual estimate.** At a conditioned site the residual vanishes. At an unconditioned site $a$ apply (3.3) by Schur elimination, conditional on all other sites. The threshold $A'=r\sqrt{b^2+R_a'}/\lambda$ has $(A')^2/2\ge A_0^2/2+R_a'/.08$. Thus
\[
 \mathbb E|D_a'G_{ay}|^s\le b_*\,\mathbb E|G_{ay}|^s,\qquad
 b_*=.4\cdot.0161\cdot2.49(\lambda_*^2/A_0)^{1/3}\cdot .02614 .    \tag{3.5}
\]
Here is the last factor. Tilt by $|G_{ay}|^s$ (zero total weight needs no estimate). Away from $a$ each conditional density has exactly the affine quotient form of step 3 by a one-site inverse, possibly restricted at a conditioned site. $e^{-R_a'/.08}$ increases with all absolute site values because increasing a high count only reduces contributions, and site allowances decrease. Conditional dominance by the same discrete distribution implies joint upper domination for this increasing function by independent upper values. Indeed it persists under conditioning on fewer sites by averaging, so one can integrate out one site at a time. Round upwards to the next cut of (3.4) with survival probabilities given there, keeping the final class high.

⟨2⟩1. In units of three spacings, fix the high flags of the four neighbours of $a$. A high neighbour costs probability $.08$ and factor one. For each low direction integrate the low neighbour using its unconditional low masses, retaining the second and third shells. Opposite directions use disjoint variables after fixing the flags. Cauchy–Schwarz between the horizontal and vertical pairs thus requires just the square root of the second moment in each low direction. In the east the three outer neighbours are $(2,0),(1,1),(1,-1)$ relative to $a$ and their high count plus one is $m_x$. Further high flags at $(3,0),(2,1),(2,-1),(1,2),(1,-2)$ decide whether the three contributions to $U_x$ are active. In that order the required vanishing sums are $z_1+z_2+z_3,z_2+z_4+l,z_3+z_5+r'$ with $l,r'$ the adjacent north and south flags. High sites contribute zero allowance anyway. Rotate for other directions. In branch.py round allowances and transfers down at scale $10^7$, round the final transfer down further to a multiple of 100 units, bound $e^{-x'}$ as in step 3 with 20 squarings and scale $10^{15}$, then round square roots up. This gives bounds $.3147407,.3323444,.3323444,.3541186$ in flag order $00,01,10,11$. The 16 choices give less than $.02614$ in total, proving (3.5).

⟨1⟩5. **Weighted clipped inverse.** Conjugate by $e^{k l(x)}$, where $l$ is the distance from $a$ folded at a high integer into a nonnegative triangular wave with increments $\pm1$. The change of hopping has norm at most $2.733(e^k-1)$, since the increments times the hopping matrix equal its conjugate by $i^{l(x)}$ divided by $i$ and the two coefficients are $\cosh k-1,\sinh k$. The clipped resolvent $G_c$ after conjugation has norm at most $1/g_*$ where
\[
 g_*=\Delta-rb-\epsilon-2.733(e^k-1)>0 .
\]
Indeed factor against $(K_0-\gamma-i\eta)^{-1}$ and use step 2 and spectral calculus to bound the relative perturbation by $1-g_*/\Delta$. Apply the resolvent identity once to the unweighted clean column $g$ of step 1 and remove the fold by Fatou. The weighted column norm is at most
\[
 .76+(\|V_c g\|+.76(\epsilon+2.733(e^k-1)))/g_*
\]
for $|\eta|\le.04$. Under the tilt by $|D_a'G_{ay}|^s$ the mean of $\|V_c g\|^2$ is at most $(.268r)^2$. Indeed off $a+3\mathbb Z^2$ the residual factor does not depend on the site, so use the capped moment and $V_c(x)^2\le .04 r^2\min(v_x^2,24)$, since $b^2+4a_0<.927$. On that sublattice use $.927r^2$. Then $.12\cdot.76^2+.927\cdot.05^2<.268^2$. This holds also untilted. By Hölder with exponents $2/s,2/(2-s)$ and concavity the mean of the sum in (3.1) for the clipped column, under either law, is at most
\[
 \left(.76+\frac{.268r+.76(\epsilon+2.733(e^k-1))}{g_*}\right)^s
 (1+2/(k-w/s))^{2-s}<B_c .
\]
Here $2s/(2-s)=1$ and $\sum_{n\in\mathbb Z} e^{-a|n|}\le1+2/a$ for $a>0$.

⟨1⟩6. **Absorption.** Use $G=G_c-G_c D'G$ on a column, valid since $G$ maps into the multiplication domain. Take the $s$ power by subadditivity, using the bounded weight $e^{w\min(|x-y|_1,n)}$. The inner sum for the clipped column at $a$ carries its full weight from $a$ by the triangle inequality and the multiplier $|D_a'G_{ay}|^s$. Thus the required truncated sum is bounded by $B_c$ plus itself times $B_cb_*<.32,.35,.66,.88,.90,.96$ respectively. At any fixed nonzero height the unweighted sum is finite by the folded argument applied to the full operator at $k'=\log(1+|\eta|/8)$. Send $n\to\infty$ by monotone convergence. For $|\eta|\ge.04$ use that full argument directly at $k'=.0075$, giving $(.04-4(e^{k'}-1))^{-s}(1+2/(k'-w/s))^{2-s}<B_0$. The rational comparisons in constants.py use 22 terms of the positive exponential series and twice the first omitted term for the upper remainder at arguments below five, with cubing for positive fractional powers. This proves 3A.


**3B. PROVED.** In 3A let $p'=1$ without conditioning and $p'=\mathbb P(|v|<b')$ otherwise. On $I$ the bulk is almost surely pure point, and, writing $P=\mathsf P_I(K)$,
\[
 Z(x,y)=\sum_{E\in I}|\mathsf P_{\{E\}}(K)(x,y)|,\qquad
 \mathbb E Z(x,y)\le C_0 e^{-w|x-y|_1},\quad
 C_0=1+2M\lambda^{-1/3}|I|B_0/p'.                                \tag{3.6}
\]
The bound and pure point conclusion also hold on the reflected energy interval and with flux reversed by §2.

⟨1⟩1. With $-b_y$ the hopping column to the exterior of $y$, put $w_y=(K^{(y)}-z)^{-1}b_y$, $\zeta=z+b_y^*w_y$. Then $G_{\cdot y}=(1,w_y)/(\lambda v_y-\zeta)$. For almost every exterior and Lebesgue almost every $E\in I$, $w_y(E+i\eta)$ has a strong limit as $\eta\downarrow0$, with real scalar pairing. To see this, $\Re\sqrt{-i\zeta}$ is positive harmonic and at least $|\zeta|^{1/2}/\sqrt2$. Its value at $2i$ is at most two since $\|b_y\|\le2$, and dominates the Poisson integral of its values at height $0<\eta<1$ by mapping the upper region to the disk centred at the image of $2i$ and using Fatou in the circle means. The boundary density is $(2-\eta)/(\pi(E^2+(2-\eta)^2))$. Thus on $[-2,2]$ the integrals of $|\zeta|^{1/2}$ are at most $16\sqrt2\pi$. Apply Fatou to $|\zeta|^{1/2}+\|G_{\cdot y}\|^s$ using (3.1) along $\eta=1/n$ in disorder and energy. Almost everywhere both terms are bounded on a common subsequence. Hence so is $\|w_y\|$, and its squared spectral integral with integrand $((a-E)^2+\eta^2)^{-1}$ increases to a finite value. Dominated convergence now gives the full strong limit. The conclusion depends only on the exterior.

⟨1⟩2. The exceptional set is invisible to $\mu_y$ by 1A with density cap $M/(\lambda p')$. At a regular point either $\lambda v_y=\zeta(E)$, when $(1,w_y(E))$ solves the eigenvector equation by closedness, or $\int|a-E|^{-2}\,d\mu_y(a)$ is finite by the column formula. For any finite measure the latter set has measure zero. Cover a bounded region on which the integral is at most $n$ by intervals of length $r'$ and charge each meeting that set at most $n(r')^2$, then send $r'\downarrow0$ and exhaust. This proves pure point type by taking all sites. At an atom seen by $y$ the normalized projection column divided by its diagonal is $(1,w_y(E))$, by taking the ratio of resolvent entries at vanishing height. One may enumerate atoms measurably by the quantiles of a fixed strictly positive summable mixture of the site measures, testing for jumps containing rational probabilities in their interiors and omitting repeats. Projection entries follow from shrinking intervals.

⟨1⟩3. For completeness, visible atoms are simple. For fixed exterior the closed span of the resolvent columns at nonreal rational arguments is the cyclic space at $y$, by uniqueness of the Poisson transforms of cross measures and continuity. This space is independent of $v_y$ by the scalar denominator. The orthocomplement is reducing with fixed restriction there, whose countable eigenvalue set has zero conditional $\mu_y$ mass. On the cyclic space the visible eigenspace is one-dimensional. Take all sites, with the restriction measurable by projecting the countable site family off the cyclic space via Gram–Schmidt. This proof works also outside $I$ and at a wall.

⟨1⟩4. On regular energies, the conditional mean site measure has density bounded above by $\rho(\zeta(E)/\lambda)/(\lambda p')$. Indeed its Poisson extension is the convolution of the site energy density with the Poisson kernel of width $\Im\zeta$ evaluated at $\Re\zeta$. Majorize by the unrestricted Gaussian density divided by $p'$ and take the boundary limit at Lebesgue points. By Jensen and the conditioned second moment $\le1$,
\[
 \rho(\zeta/\lambda)/(\lambda p')\le
 (M\lambda^{s-1}/p')\,\mathbb E_{v_y}|\lambda v_y-\zeta|^{-s}.
\]
This uses $e^{-t'^2/2}(1+t'^2)^{s/2}\le1$. At an atom use as anchor whichever of $x,y$ has larger eigenvector modulus. If it is $y$, the absolute mark is bounded by the diagonal weight times the $s$ power of the modulus of the column ratio at $x$. Integrate the last bound against this power. Fatou in energy and disorder on the resolvent quotient bounds the cost by $M\lambda^{s-1}|I|B_0 e^{-w|x-y|_1}/p'$ because equality of the random denominator to zero has zero probability at a Lebesgue-typical regular energy. The other anchor uses the reversed entry of (3.1). This proves (3.6).


## 4. A conserved current with a spatial cut

Use $\alpha=1/3$ and the negative interval of 3A until stated otherwise. The proof does not assume a bulk-edge theorem. The idea of modifying the spatial cut on localized bulk orbitals is motivated by Becker–Yang. Here positive contractions suffice. Trace-class estimates, comparison in rare regions and the direction argument below are proved directly.

For a bounded real diagonal $\chi$ on the plane put
\[
 P_E=\mathsf P_{\{E\}}(K),\quad Q=1-P,\qquad
 \mathfrak A(\chi)=Q\chi Q+\sum_{E\in I}P_E\chi P_E,\qquad \mathfrak A_+(\chi)=j^*\mathfrak A(\chi)j .
\]
The sum converges strongly by orthogonality. This map is positive and unital. Use $\chi_a=\mathbf1_{X>a}$, $a\in\mathbb Z$, and $f$ a real smooth function compactly supported in $I$. Set $f_+=f(K_+)$,
\[
 J_a(f)= i[K_+, f_+ \mathfrak A_+(\chi_a) f_+] .
\]
The commutator is bounded since both outside factors have bounded energy support. These are sample operators. Section 9 will distinguish what is obtained from the averaged channel.

**4A. PROVED.** $J_a(f)$ is trace class a.s. and integrable in trace norm. Its trace is deterministic. If $\chi_a$ is replaced by $\mathbf1_{X>a+|Y|}$ or $\mathbf1_{X>a-|Y|}$, or $a$ is changed, the trace and the spectral diagonal specified in §5 are unchanged. For any one such $f$,
\[
 \operatorname{Tr}J_a(f)=\operatorname{Tr}J_a^{\,0}(f),\qquad
 \inf_{\text{positive-probability events }{\cal B}}
 \mathbb E(\|J_a(f)-J_a^{\,0}(f)\|_1\mid{\cal B})=0,                \tag{4.1}
\]
where the superscript means the clean wall, with $P=0$. The conditional approximation holds simultaneously for any finite list.

⟨1⟩1. **Transverse bound.** Write $B'=jK_+-Kj$ for the missing bond map of norm one from row zero to row $-1$. Let $\widehat f$ have convention $f(E)=\int\widehat f(r)e^{-irE}dr$, including the inverse factor $1/(2\pi)$ in the transform. For all sites $x$ put $n=|x_2|$ and
\[
 b_f(n)=2\|\widehat f\|_1 e^{-n/2}+
 2\int_{|r|\ge n/(8e)}|\widehat f(r)|\,dr .
\]
Then $\|(j f_+-f(K)j)^*\delta_x\|\le b_f(n)$ by 1A applied on the two decoupled half-planes, keeping only the part above the wall. For $n=0$ the trivial bound suffices. For tail estimates the integral at threshold $a'>0$ is at most $\|f^{(m)}\|_1/(\pi(m-1)(a')^{m-1})$ for each integer $m\ge2$ by integration by parts. Put $D_f=Qj f_+$, $B_f=\|f\|_\infty$, $S(b)=(1+2/b)^2$ for $b>0$. Since $Q f(K)=0$,
\[
 \mathbb E\|D_f^*\delta_x\|\le
 d_f(n)= (1+C_0 S(w))b_f(n/2)+2B_f C_0 S(w/2)e^{-wn/4}.
\]
Indeed split the $Q$ row at distance $n/2$, using (3.6), the trivial norm $2B_f$ for the far columns, and $\sum_z e^{-b|z|_1}\le S(b)$. In particular the sum with weight $(1+n)^2$ is finite, using $m=6$.

⟨1⟩2. **Boundary term.** Put $L_\chi=\mathfrak A(\chi)-\chi$. For an indicator, $\|L_\chi\delta_x\|$ is at most
\[
 2\left(\sum_{z:\chi(z)\ne\chi(x)}Z(z,x)\right)^{1/2}.
\]
Indeed subtract $\chi(x)$ inside each block, drop the left projections by orthogonality, and use $Q_{zx}=-P_{zx}$ off the diagonal and $\sum_E |P_E(z,x)|^2\le Z(z,x)$. For $\chi_a$ this gives
\[
 \mathbb E\|L_{\chi_a}\delta_x\|^2
 \le 4 C_0 S(w/2)e^{-w|x_1-a|/2}.                                 \tag{4.2}
\]
In forming commutators, $P_E$ on the bounded interval commutes with $K$, and the block sum there maps into the domain. The $Q$ block preserves the domain because $\chi$ does. Thus $[K,\mathfrak A(\chi)]=Q[K,\chi]Q$. Substitution gives
\[
 J_a(f)=iD_f^*[K,\chi_a]D_f+
 i f_+(B'^*L_{\chi_a}j-j^*L_{\chi_a}B')f_+ .                       \tag{4.3}
\]
In the first term sum rank-one operators over two orientations of each crossing. Its mean trace norm is bounded by $2B_f\sum_{n\in\mathbb Z}d_f(|n|)$. In the second term sum along row $-1$, costing at most $4B_f^2\sqrt{C_0 S(w/2)}(1+8/w)$ by (4.2). These estimates also control the tails by retaining just the omitted indices.

⟨1⟩3. **Changing the cut.** For $\chi=\mathcal P_x=E_{xx}$, the filtered observable $f_+\mathfrak A_+(\chi)f_+$ is trace class with norm at most $B_f^2$ by the sum of squared projection norms. Its commutator multiplied by $i$ has mean trace norm at most
\[
 2\|E f(E)\|_\infty d_f(|x_2|)+
 2 B_f^2\sqrt{C_0 S(w/2)}\,e^{-w|x_2+1|/4}.                        \tag{4.4}
\]
For the $Q$ term differentiate the rank-one product. For an atomic term use $(K_+-E)j^*P_E=B'^*P_E$ on the projection, then Cauchy–Schwarz in the atoms, $\sum_E\|P_E\delta_x\|^2\le1$ and (3.6) on row $-1$. The sum of (4.4) over the difference of the stated cuts is finite since the number of sites per row is at most $1+|a-a'|+2|x_2|$. Thus the difference of the commutators is a trace-norm convergent sum of commutators each of trace zero (cycle the bounded restriction of $K_+$ to the energy interval). The sum equals the claimed difference by strong convergence of the observables, from positivity and unitality or directly by orthogonality. The same reasoning applies after multiplication by any bounded operator commuting with $K_+$. In particular the trace is unchanged by integer shifts of the cut. Magnetic covariance then makes it invariant under the horizontal shift of the random field. This shift is ergodic since cylinder events become independent at large separations, and approximation by cylinders in probability extends mixing to all events. Thus the trace is constant almost surely.

⟨1⟩4. **Evaluation on rare events.** First fix $0<b'\le1/2$. Condition on $|v_x|<b'$ on squares increasing to the plane. Couple by replacing the variables inside by independent draws from that conditional Gaussian, using one such array for all squares. The limiting plane operator differs from $K_0$ by at most $\lambda b'<\Delta-\epsilon$, so it has no spectrum on $\overline I$ by the resolvent identity. By 1A the projections $P$ tend strongly to zero (majorize on $\overline I$ by a continuous bump in the limiting gap). Hence $Q\to1$ and $L_\chi\to0$ strongly, the atomic block being bounded on each vector by $\|\chi\|\|P\psi\|$. Both $f_+$ and $D_f^*$ converge strongly to the corresponding operators of that bounded comparison. Each finite rank sum in (4.3) converges in mean trace norm by bounded convergence, and the tails are uniform in the squares by 3A–3B at **fixed** $b'$. This proves convergence in mean trace norm to the comparison current with $P=0$. Finally let $b'\downarrow0$. Now only the first term remains and its tail uses just $b_f(n)$ since the full comparison has $f(K)=0$. On any finite list of rows use $\|f(K_+)-f(K_{0,+})\|\le\lambda b'\int|r\widehat f(r)|dr$ by Duhamel. Thus (4.1) follows, since conditioning a constant trace on positive-probability events cannot change it. This argument never imposes smallness on the entire Gaussian field.

**4B. PROVED.** For this interval the clean comparison has a single increasing branch, and
\[
 \operatorname{Tr}J_a(f)=\frac{1}{2\pi}\int_I f(E)^2\,dE .           \tag{4.5}
\]
Moreover for $\operatorname{supp} f$ contained in an interval of length $l$ within $I$,
\[
 \operatorname{Tr}(J_a^{\,0}(f))_-\le \frac{100l}{2\pi}\int f^2 .
                                                                    \tag{4.6}
\]
Here $B_-$ of a self-adjoint operator means its positive negative part. At reversed flux or in the opposite gap the sign of (4.5) reverses and (4.6) applies to the correspondingly signed current.

⟨1⟩1. In the horizontal gauge of §2 the fibre of quasi-momentum $k'$ with waves $e^{ik'x_1}$ has diagonal $d_y=-2\cos(k'+2\pi y/3)$ and links $-1$. The wall solution of energy $E$ has $\psi_{-1}=0,\psi_0=1$, recursion $\psi_{y+1}=(d_y-E)\psi_y-\psi_{y-1}$. In the bulk gap the three-step transfer matrix has real reciprocal distinct multipliers off the unit circle. Indeed determinant is one and a unit multiplier would give a bulk Bloch eigenvalue. The wall vector must lie on the contracting line for an eigenvalue. Off this line the energy is resolvent for the half-line. To see the latter, extend a forcing by zero, apply the full-line fibre inverse (bounded at distance at least $\Delta-\epsilon$ from the spectrum, by continuity of the finite Bloch matrices), and add the decaying homogeneous solution to cancel the value at $-1$. Its value there is nonzero precisely off the wall eigenvalue condition. This is a bounded inverse at each such fixed fibre.

⟨1⟩2. The line condition is $\psi_2=0$, or $(d_0-E)(d_1-E)=1$, with $a'=d_0-E$, $|a'|<1$. The multiplier is $-a'$. Put $\theta=k'+\pi/3$, $c=\cos\theta$, $b=-E$. Then $d_0=-c-\sqrt3\sin\theta$, $d_1=-c+\sqrt3\sin\theta$. In our interval $.86<b<1.87$, so
\[
 b=c+\sqrt{4-3c^2},\qquad c=(b-\sqrt{16-3b^2})/4,\qquad
 a'=\sqrt{4-3c^2}-\sqrt3\sin\theta .
\]
The other quadratic root exceeds one. Decay selects $\sin\theta>0$. Here $-.72<c<-.11$, $0<a'<.37$ (use $a'=1/(\sqrt{4-3c^2}+\sqrt{3-3c^2})$), and
\[
 v(E)=dE/dk'=\sin\theta(1-3c/\sqrt{4-3c^2})\in(1,2].
\]
For the lower bound use $\sqrt{1-z^2}(1+1.5z)$ at $z=|c|$, log-concave with both endpoint values above one. At the midpoint $-.466<c<-.464$ and $.29<a'<.30$ by substitution. The upper bound follows also by differentiating the normalized fibre eigenvector equation, giving the expectation of the derivative of the diagonal. The normalized real vector $b(E)$ consists of successive triples $(-a')^m(1,a',0)\sqrt{(1-a'^2)/(1+a'^2)}$ for $m\ge0$. This gives the full clean spectral representation on $I$ with measure $dk'/(2\pi)=dE/(2\pi v(E))$.

⟨1⟩3. By translation take $a=0$. On the two crossing columns let $h_E=(b(E),e^{ik'} b(E))/\sqrt{v(E)}$, in order $0,1$. In measure $dE/(2\pi)$ the clean current has kernel
$f(E)f(E')\langle h_E,i[K_0,\chi_0]h_{E'}\rangle$ on these columns. The middle operator has norm one and the diagonal pairing equals one since the bond sum is $\sum_y2\sin(k'+2\pi y/3)b_y(E)^2/v(E)$. Factor the kernel through the Hilbert–Schmidt map of columns $f(E)h_E$. This proves (4.5) by the trace pairing. To bound its negative part freeze $h$ at one energy of the support. The frozen operator is positive. We have $\|h_E\|\le\sqrt2$ and $\|h'_E\|\le 35$. For details, $|dk'/dE|\le1$, $|da'/dE|\le3$ from $d_0-E$, the squared derivative norm of the unnormalized triples in $a'$ is $\sum_{n\ge1}2n^2 |a'|^{2n-2}<4$ (each positive power occurs twice). Normalization of a real vector of norm at least one cannot increase this derivative. Hence $\|b'\|\le6$, $|dv/dE|\le 2+4\cdot6=26$ by the diagonal derivative formula, and $\sqrt2(6+13)+1<35$. The product inequality for Hilbert–Schmidt norms gives trace distance at most $2\sqrt2\cdot35\,l\int f^2/(2\pi)$, proving (4.6). Complex conjugation reverses $i$ and the field. Checkerboard and Gaussian sign reversal negate energy and velocity. This proves the sign rules.


## 5. Spectral type and the direction of the current

**5A. PROVED.** Almost surely on $I$ the wall spectrum has an absolutely continuous component of multiplicity at least one Lebesgue almost everywhere. In fact it is purely absolutely continuous there. For each interior compact interval and any real smooth filter $f$ supported in $I$, the energy diagonal of $J_a(f)$ on the absolutely continuous fibres is positive, of trace $f(E)^2/(2\pi)$. All these claims are independent of any preprint theorem.

⟨1⟩1. **A trace argument.** Work with the spectral representation of $K_+$ on $I$. If $A'$ is bounded supported in this energy space and $J'=i[K_+,A']$ is trace class, then $\operatorname{Tr}\mathsf P_N(K_+) J'=0$ on every Lebesgue null Borel set. For a compact null set cover it by finitely many disjoint intervals of total length $<n^{-2}$ (merge overlaps). In each spectral piece of that compact set project onto the span of the restrictions of the first $n$ site vectors. Their orthogonal direct sum converges strongly to the compact-set projection since it acts correctly on each of those $n$ vectors. In each piece subtract an interval endpoint in the commutator. Its trace against the chosen projection costs at most $2n\|A'\|$ times interval length, by testing an orthonormal basis there. The limit follows by trace class. Regularity of finite complex measures gives the Borel statement. This also deals with the singular continuous spectrum.

On the absolutely continuous space use Lebesgue measure $dE$, with fibre vectors denoted $\psi(E)$. For a trace-class operator define its diagonal $\mathcal D J'(E)$ by expanding in rank-one terms and replacing $|g\rangle\langle h|$ by $|g(E)\rangle\langle h(E)|$ using the absolutely continuous components. The map is contractive into integrated trace norm by the singular value expansion and Cauchy–Schwarz. Uniqueness follows by testing against bounded measurable fibre matrices (the integral is the trace pairing with the associated decomposable operator). In particular it preserves positivity and
\[
 \int\operatorname{tr}(\mathcal D J')_-\,dE\le\operatorname{Tr}(J')_-
\]
for self-adjoint $J'$, by positive and negative decomposition. If $A'$ itself is trace class, $\mathcal D J'=0$ since both energy multipliers coincide. This proves the diagonal assertion about differences in 4A by its step 3. All diagonal and multiplicity assertions can be made measurably in the sample. In detail the fibre is the completion of the site symbols with Gram matrix given by the Lebesgue densities of the absolutely continuous cross measures (symmetric shrinking interval derivatives a.e.). This realizes the spectral representation by applying bounded Borel multipliers to those symbols, by the spectral theorem. Gram–Schmidt in site order and omission of zero vectors gives measurable fibre coordinates. For trace-class fields first take finite site compressions and then the integrated trace-norm limit. The resulting scalar integrals, including the negative trace, are measurable.

⟨1⟩2. **Trace and sign.** For $f$ fixed and a smooth compact test $g$ on $I$, cycling gives
$\operatorname{Tr}g(K_+)J_a(f)g(K_+)=\operatorname{Tr}J_a(gf)$.
Step 1 and (4.5) give
$\operatorname{tr}\mathcal D J_a(f)(E)=f(E)^2/(2\pi)$ almost everywhere, by polarization of real smooth tests (a countable dense list suffices). Take cutoffs one on a compact exhaustion to obtain the multiplicity lower bound. On overlaps the corresponding diagonals agree where both functions are one by multiplying on each side by a common cutoff. More generally
$\mathcal D J_a(f)=f^2\,\mathcal J(E)$ with $\mathcal J$ defined locally using such cutoffs. The integrated negative trace for each fixed $f$ is invariant under horizontal shifts by 4A, since diagonal construction respects unitary equivalence of spectral representations. It is therefore deterministic. Its value is at most the conditional mean of $\operatorname{Tr}(J_a(f))_-$ on every positive-probability event. The latter functional is 1-Lipschitz in trace norm by the variational characterization using positive contractions. Equations (4.1),(4.6) give
\[
 \int f^2\operatorname{tr}(\mathcal J)_-\,dE\le(100l/2\pi)\int f^2
\]
on every supporting interval of length $l$. Use countably many rational subintervals and cutoffs increasing to their indicators, then Lebesgue differentiation. Thus $\mathcal J\ge0$. This sign argument is stronger than the trace calculation alone.

⟨1⟩3. **Boundary values used below.** Every fixed resolvent entry has finite vertical limits Lebesgue almost everywhere from both half-planes, and an entry nonzero as an analytic function has nonzero boundary values almost everywhere. Here are details of the analytic facts being used. For each nonzero vector the upper half-plane scalar resolvent is Herglotz. Its Cayley transform is bounded analytic in the disk after a conformal change of argument. A bounded analytic disk function has square-summable Taylor coefficients by circle Parseval, hence is the Poisson extension of the $L^2$ boundary series. At Lebesgue points the Poisson integrals tend nontangentially to the boundary value. Indeed at radial deficit $\delta$ and angular shift $\le b\delta$, radius at least $1/2$, the kernel is bounded by $20(1+b)^2\delta/(\delta^2+\theta^2)$ for angular distance $|\theta|\le\pi$ from the limiting point, by $1-\cos\theta\ge2\theta^2/\pi^2$ and the triangle inequality. Decomposing at distances $2^j\delta$ gives a summable geometric multiplier on the local mean deviations, which tend to zero. A nonzero bounded analytic function has nonzero boundary values a.e. by the sub-mean inequality for the log modulus after factoring the finite zero at zero, then Fatou on the log of the supremum divided by the modulus. Thus the inverse Cayley denominator is nonzero a.e. Polarization writes cross entries as quotients of bounded analytic functions, proving both claims (vertical approach maps to nontangential approach away from the pole of the change of variables). For the lower half-plane take adjoints. On a nearest-neighbour link the analytic function is nonzero since the coefficient of $-1/z^2$ at imaginary infinity is the hopping entry by the spectral theorem on domain vectors. The imaginary part of a diagonal limit is $\pi$ times its absolutely continuous density by the Poisson approximation theorem for finite measures. This last assertion follows by the same annular estimate at differentiation points, using zero Lebesgue derivative for the singular part.

⟨1⟩4. **Propagation to every site.** At a.e. energy let $w_x(E)$ be the site symbol in the wall fibre. On changing the diagonal at $y$ by a real $q$, the resolvent changes by
$G'=G-qG\mathcal P_yG/(1+qG_{yy})$.
Taking the imaginary part as a matrix before the boundary limit gives the Gram matrix of
\[
 w'_x(E)= w_x(E)-\frac{qG_{yx}(E+i0)}{1+qG_{yy}(E+i0)}w_y(E) .       \tag{5.1}
\]
Indeed $\Im G'=(1+qG^*\mathcal P_y)^{-1}(\Im G)(1+q\mathcal P_yG)^{-1}$. These identities are for the wall resolvent. For adjacent $x,y$ with $w_y\ne0$, the displayed vector for $x$ is nonzero for almost every $q$ by step 3 and injectivity of the scalar fraction. The symbol for $y$ stays nonzero. Resample $v_y$ independently. Conditional on the original sample, the change has a density, and if $w_y=0$ it stays zero. Thus in the resampled law the event $w_y\ne0,w_x=0$ has zero product measure in disorder and energy. This is the original law. Use countably many edges in both orders and connectedness. Since at least one symbol is nonzero a.e. by step 2, all are.

⟨1⟩5. **Removal of singular mass.** For almost every exterior of each site $y$ of the wall, choose a typical diagonal value for which its upper diagonal resolvent has finite boundary limit with strictly positive imaginary part a.e. on $I$, by step 4. On that same full-Lebesgue set the scalar fraction $G_{yy}/(1+qG_{yy})$ has finite limit for every real $q$. Equivalently the exterior parameter $\zeta$ in 1A has a finite boundary limit with strictly positive imaginary part there. This defines a measurable good set independent of the site's diagonal. The complementary null set has zero site measure a.s. by conditional averaging. A finite measure's singular part is supported where its Poisson extension has infinite upper limit, since at almost every point for that part its mass on $[E-\eta,E+\eta]$ divided by $2\eta$ tends to infinity by differentiation of Lebesgue measure with respect to the sum of the two measures. The kernel there is at least $1/(2\pi\eta)$. Hence the singular part vanishes. Intersect over sites. In particular localization of the bulk on this interval coexists with purely absolutely continuous spectrum of the wall even for columns arbitrarily far from the wall.


## 6. From a current to outgoing waves

**6A. PROVED.** Almost surely on $I$, for *every* wall vector $\psi$ with spectral support there, and every fixed integer $a$,
\[
 \|\mathbf1_{X\le a}U_+(u)\psi\|\longrightarrow0\quad(u\to+\infty),
 \qquad
 \|\mathbf1_{X>a}U_+(u)\psi\|\longrightarrow0\quad(u\to-\infty).
                                                                    \tag{6.1}
\]
The multiplicity is exactly one almost everywhere on $I$. Reverse $X$ for the other gap or opposite field, and keep it when both signs reverse.

⟨1⟩1. **Transverse propagation.** Here and below a convenient dense family in the interval consists of $f_+\delta_b$ for fixed sites $b$ and smooth $|f|\le1$ supported a positive distance $\delta$ from $I^c$ (take $\delta\le1$). The family can be taken countable by using cutoffs on a compact exhaustion and their linear span. For $r\ge1$ let $h_r$ be the indicator of the interval obtained by shrinking $I$ by $\delta/2$ at both ends, convolved in energy with a centred Gaussian of variance $1/r$. Then
\[
 \|(1-h_r(K_+))f_+\|,\ \|Qh_r(K)\|\le2e^{-\delta^2 r/8},\qquad
 |\widehat h_r(v')|\le e^{-(v')^2/(2r)} .
\]
These follow from the Gaussian tail by Chernoff and $|I|\le2\pi$. For $|x_2|=n\ge1$ use $r=n$ in
\[
 Q j f_+=Qj(1-h_r(K_+))f_+ +Qh_r(K)j f_+
                  +Q(jh_r(K_+)-h_r(K)j)f_+ .
\]
For the last term split the $Q$ row at $n/2$ as in 4A. On the near part use 1A up to $|v'|=n/(16e)$ and the Gaussian Fourier tail thereafter. The near row norm of the difference before multiplication by $Q$ is bounded by
$2\sqrt{2\pi n}\,(e^{-n/4}+2e^{-n/(512 e^2)})$. Thus
\[
 \mathbb E\|(Qjf_+)^*\delta_x\|
 \le H_0(1+n)e^{-\beta n},\qquad
 \beta=\min(\delta^2/8,1/(512e^2),w/4),\quad H_0=30(1+C_0 S(w/2)).
                                                                    \tag{6.2}
\]
For $n=0$ use one. The polynomial factor is harmless but the strictly positive exponent uses the spectral buffer.

⟨2⟩1. Put $b_L=\lceil |b|_1+ 30e(L+1)\rceil$. For $|u|\le L$ the norm outside $|X|\le b_L$ of $U_+(u)f_+\delta_b$ is bounded by
\[
 e^{-L}\|\widehat f\|_1+\int_{|r|>L}|\widehat f(r)|dr
\]
by Fourier superposition and 1A. At $L\ge1$ this tends to zero with any prescribed inverse power by the explicit bound in 4A. The same estimate applies outside $|x|_1\le b_L$. To bound the high part of $jU_+(u)f_+\delta_b$ within this horizontal span, first take its $Q$ component. By (6.2) the expected norm on $Y\ge n$ is bounded by
\[
 (2b_L+1)H_0\sum_{m\ge n}(1+m)e^{-\beta m}.                         \tag{6.3}
\]
This bound also holds for the supremum of the norm over those times because it sums time-independent row norms.

⟨2⟩2. For the $P$ component use
\[
 PjU_+(u)f_+\delta_b=U(u)Pj f_+\delta_b
       -i\int_0^u U(u-r)P B' U_+(r) f_+\delta_b\,dr .
\]
This follows by differentiation on the domain. The integral has expected norm on the same region at most
$L(2b_L+1) C_0 S(w/2)e^{-wn/2}$ by (3.6), summing entry moduli first over source row $-1$ and heights $\ge n$ for each output abscissa. For the first term discard the initial part above $Y=n/2$ at cost
\[
 e^{-(n/2-|b|_1)/2}\|\widehat f\|_1+
 \int_{|r|>(n/2-|b|_1)/(8e)}|\widehat f(r)|\,dr
\]
when $n>2|b|_1$, using 1A. For the rest the same summation costs at most $(2b_L+1) C_0(1+4/w)^3 e^{-wn/4}$. Indeed reserve half the exponent for the separation and sum the rest over source abscissae, source heights below $n/2$ and output heights above $n$. All costs again hold with the supremum inside expectation. Consequently for
\[
 n_L=\left\lceil 2|b|_1+2+(10/\beta)\log(2+L)\right\rceil             \tag{6.4}
\]
the mean norm on $Y\ge n_L$ tends to zero uniformly up to $L$. The same holds almost surely on dyadic $L$ by summability (use $m=6$ in the initial Fourier tail), hence for all times with the next larger dyadic horizon. These statements extend by linearity to each finite sum using the largest width. A general vector on the energy interval can be approximated in norm before propagating.

⟨1⟩2. **Physical and modified cuts agree in time mean.** For any absolutely continuous vector $\psi$ of density bounded by $D'$ and any finite site set $\mathcal B$,
\[
 \int_{\mathbb R}\|\mathbf1_{\mathcal B}U_+(u)\psi\|^2\,du
             \le 2\pi D'|\mathcal B| .                               \tag{6.5}
\]
Plancherel applies to $\langle w_x(E),\psi(E)\rangle$, of squared integral at most $D'$ by the unit site mass. For other absolutely continuous vectors truncate the density at $D'$ by spectral restriction, bounding the missing norm uniformly in time and sending $D'$ to infinity last. In particular every sequence of deterministic boxes of cardinality $o(L)$ has vanishing occupation averaged on $[0,L]$ or $[-L,0]$. For the dense family of step 1 use rows $Y<n_L$ and $|X-a|\le \lceil(20/w)\log(2+L)\rceil$. Outside those abscissae in the same rows the expected squared Hilbert–Schmidt norm of $L_{\chi_a}$ on the corresponding input columns is bounded by the sum of (4.2), summable at dyadic $L$. Use 6.4 at dyadic horizons, (6.5) on the box, and the bound two on $L_{\chi_a}$. This proves almost surely
\[
 L^{-1}\int_0^L\|(\mathfrak A_+(\chi_a)-\chi_a)U_+(\pm u)\psi\|^2du\to0
                                                                    \tag{6.6}
\]
for the dense family and hence all vectors on $I$. The dyadic assertion implies the full assertion by positivity of the integrand. Also for smooth $g$ compactly supported in $I$, $[g(K_+),\chi_a]U_+(\pm u)\psi$ vanishes in the same mean. Indeed the commutator on columns at horizontal distance $\ge m$ from the cut (on either side) has operator norm at most $2b_g(m)$ by 1A and the Fourier integral. For fixed $m$ the remaining strip has vanishing mean occupation by the same box argument. Let $m$ increase.

⟨1⟩3. **Asymptotic projections.** We use the published Pearson trace-class theorem, in the form of Simon, Theorem 13.4, cited at the end. For self-adjoint generators on the two spaces and bounded identification $A'$ with their intertwining difference trace class in form sense, $e^{iuH_2}A'e^{-iuH_1}$ has strong limits on the absolutely continuous subspace of $H_1$ at both time ends. Here take both generators $K_+$ and $A'=f_+\mathfrak A_+(\chi_a)f_+$, $0\le f\le1$. The hypothesis is (4.3), the domain condition follows from the outside filters. The limits commute with the evolution by translation of time, so preserve spectral subspaces. On a compact subinterval where $f=1$, the conjugated operator agrees in squared time mean on every vector with the conjugated physical cut, by 6.6 and the smooth commutator estimate. Hence the limits there are independent of filter and cut location (a fixed-width strip has vanishing mean occupation). They are orthogonal projections. Indeed each is a positive contraction $N$ and the equality $\|N\psi\|^2=\langle\psi,N\psi\rangle$ follows by averaging the corresponding identity for the physical projection. Exhaust to obtain projections $N_+,N_-$ on $I$, for future and past respectively. They are covariant in the horizontal direction and measurable, as strong limits. For tilted cuts the next step compares the **difference** of the two limits. This bypasses any need to exchange the large-time limit with an infinite sum of single-site changes.

⟨1⟩4. **Ordering.** With $f=1$ on a compact subinterval, the limit difference there is
\[
                    N_+(E)-N_-(E)=2\pi\mathcal J(E) .                \tag{6.7}
\]
Indeed integrate the derivative of the conjugated operator from $-L$ to $L$ and test on vectors with bounded spectral densities. For a rank-one term in $J_a(f)$ use Plancherel in time on the two factors, giving $2\pi$ times its spectral diagonal paired on those vectors. Absolute integrability of each product follows by Cauchy–Schwarz as in (6.5), with bound $2\pi$ times the product of the square roots of the two density caps times the two rank-one vector norms. Sum a singular value decomposition. Such tests are dense, and restriction to sets of bounded fibre norms among the site symbols identifies the measurable fibre form a.e. Thus (6.7) holds. The proof gives the identical difference for each tilted cut by 4A and Pearson, without needing its individual limits in advance. By 5A the projections are ordered $N_+\ge N_-$ and their difference has rank one a.e. The following two steps exclude a common reflected sector. This is necessary because ordering alone allows such a sector.


⟨1⟩5. **A one-site scattering computation.** Write $H'=K_++q\mathcal P_y$, where $q$ is the change on independently resampling the Gaussian at $y$. Primes below refer to the changed sample. For almost every such pair all conclusions so far apply to both. Use Pearson with identification one, since the difference is rank one, in both orders. The strong limits
$W_\pm=\lim_{u\to\pm\infty}e^{iuH'}e^{-iuK_+}$ on the absolutely continuous space intertwine the evolutions and are isometries. They map into the absolutely continuous space by equality of the vector spectral measures and are onto it by taking the reverse limits and composing, using unitarity at finite times. On $I$ they carry $N_\pm$ into $N'_\pm$ by unitary conjugation with matching sign. Indeed waves launched at $\psi$ and $W_\pm\psi$ in the two systems have norm difference tending to zero at that time end. Compare the time means of the *physical* cut and polarize. This avoids identifying the two bulk modifications of the cut.

⟨2⟩1. In the spectral representation of the old operator, the images by $W_\pm^*$ of the new site symbols are
\[
 W_\pm^* w'_x(E)=w_x(E)-q\,G'_{yx}(E\pm i0)\,w_y(E)
   =w_x(E)-\frac{qG_{yx}(E\pm i0)}{1+qG_{yy}(E\pm i0)}w_y(E) .       \tag{6.8}
\]
To prove this, restrict the output of $e^{iuK_+}e^{-iuH'}\delta_x$ to the old interval $I$. It converges weakly there by the forward strong wave operators tested on vectors of $I$, which are absolutely continuous. Take its one-sided Abel average with rate $\eta>0$. Differentiation gives $-iq e^{iuK_+}\mathcal P_y e^{-iuH'}\delta_x$ and integration gives exactly the first expression with $\pm i\eta$ in place of $\pm i0$ by scalar Laplace integration. At each height the interchange follows by exponential integrability. These averages have $L^2(dE)$ norm at most one. A.e. convergence by 5A and boundedness in $L^2$ identify the weak limit, by truncating bounded tests on sets of uniform convergence and using Cauchy–Schwarz on the rest. The last equality is the rank-one resolvent identity. This also fixes the time convention of the wave operators.

⟨2⟩2. Let $R'=N_-$ and $L'=1-N_+$ on the **old** interval space (use these letters only in this subargument). They are orthogonal. Their changed versions are $W_-R'W_-^*$ and $W_+L'W_+^*$ and are orthogonal too. By (6.8), $W_+^*W_-$ on each old fibre fixes the orthogonal complement of $w_y$, since the two formulas have identical projection there on a spanning family, and multiplies $w_y$ by
\[
              (1+qG_{yy}(E-i0))/(1+qG_{yy}(E+i0)).
\]
This differs from one a.e. by 5A and $q\ne0$ almost surely. Therefore $L'W_+^*W_-R'=0$ implies
\[
             \|L'w_y(E)\|\ \|R'w_y(E)\|=0                         \tag{6.9}
\]
for almost every original field and energy, at every site.

⟨2⟩3. Each of these two subspaces, wherever nonzero, is seen by **every** site. For $R'$ project (6.8) with the minus sign onto $R'$, and for $L'$ do so with the plus sign onto $L'$. By the matching intertwining, the resulting norms are exactly the changed projected norms. For a neighbour $x$ of $y$, if the old projected $y$ vector is nonzero, the new one stays nonzero and the new projected $x$ vector is nonzero except for at most one change $q$, since the link entry has nonzero boundary value by 5A. If the projected $y$ vector vanishes, it stays zero. Resampling and connectedness as in 5A prove the assertion. This argument uses randomness along the wall and throughout the half-plane.

⟨1⟩6. **No common sector.** At almost every fixed energy the events $N_-\ne0$ and $1-N_+\ne0$ each have probability zero or one by covariance, measurability and horizontal ergodicity. They have the same probability because reflection followed by complex conjugation preserves the law and exchanges time ends and right with left. The finite-width change of cut under reflection does not affect the mean limits by step 2. Thus (6.9) forces both probabilities to be zero. It follows that $N_+=1,N_-=0$. Equation (6.7) and its trace now give multiplicity one. No uniqueness of a conducting mode was assumed.

⟨1⟩7. **Instantaneous physical escape.** The tilted cut $\chi=\mathbf1_{X>a+|Y|}$ has the same limit difference one on each compact subinterval by (6.7). Its individual limits there are positive contractions by Pearson with a cutoff one on that interval, so they are one and zero. In particular for a unit vector there, $\|(1-\mathfrak A_+(\chi))U_+(u)\psi\|\to0$ at the future end by positivity. Also $\mathbf1_{X\le a} \mathfrak A_+(\chi)$ is Hilbert–Schmidt almost surely. For a row $x$ with $x_1\le a$ the argument of 4A step 2 gives expected squared row norm at most $4C_0 S(w/2)e^{-w(a-x_1+|x_2|)/2}$ since distance to the opposite region is at least $a-x_1+|x_2|$. Sum and use Tonelli. The compact term on the evolved vector vanishes by absolute continuity and the Riemann–Lebesgue lemma. For the past take $\chi=\mathbf1_{X>a-|Y|}$ and use $\mathbf1_{X>a}(1-\mathfrak A_+(\chi))$, with the bound $4C_0 S(w/2)e^{-w(x_1-a+|x_2|)/2}$ there. Exhaust the interval by norm approximation. This proves (6.1), at all fixed cuts simultaneously. The transformations of §2 give both reversals.

**6B. PROVED.** For $L\to\infty$ and any deterministic $m(L)\ge0$ with $m(L)\log(2+L)/L\to0$, almost surely on $I$,
\[
 \frac1L\int_0^L\|\mathbf1_{X\le m(L)}U_+(u)\psi\|^2\,du\to0.          \tag{6.10}
\]
The averaged channel with a deterministic launch vector $\psi_0$ of norm one satisfies
\[
 \begin{split}
 \liminf_{t\to\infty}\operatorname{Tr}\mathbf1_{X>a}\Phi_t^+
       (|\psi_0\rangle\langle\psi_0|)&\ge
             \mathbb E\|\mathsf P_I(K_+)\psi_0\|^2,\\
 \liminf_{L\to\infty}\operatorname{Tr}\mathbf1_{X>m(L)}\bar\Phi_{L/J}^+
       (|\psi_0\rangle\langle\psi_0|)&\ge
             \mathbb E\|\mathsf P_I(K_+)\psi_0\|^2 .
 \end{split}                                                       \tag{6.11}
\]
Both hold leftwards with the opposite gap. In the first line some deterministic increasing staircase of cut positions tending to infinity is allowed, without a rate.

⟨1⟩1. Use (6.1) at zero, then 6A steps 1–2 on $0<X\le m(L)$, $Y$ below (6.4) at the next dyadic horizon. The cardinality is $o(L)$, so (6.5) and truncation suffice. This proves (6.10) by density. In fact for a fixed $m(L)$ the estimate is simultaneous on the interval space by separability. For the full wave split off the orthogonal component outside $I$. The cross term on the passing region is minus the cross term on its complement, bounded in modulus by the norm of the failed part of the interval wave. Use Cauchy–Schwarz in time for the second line, and bounded convergence in disorder. Equivalently, on the failing region the complementary wave has squared norm at most its total mass, and the interval wave there disappears. For the staircase pick successively larger times after which the first line at cut $n$ holds to within $1/n$, enforcing gaps of at least one between successive times. This last assertion is qualitative. The input of (6.11) has no filter depending on the sample.


## 7. Speed, including a zero-speed obstruction

**7A. PROVED.** The second inequality of (6.11) holds **instantaneously**, with $L=Jt$ in $m(L)$ and $\Phi_t^+$ in place of its window. In fact for the part of any fixed packet in $I$, the expected failed squared norm tends to zero at every such growing cut. The instantaneous assertion at growing cuts is after disorder averaging.

⟨1⟩1. **Smoothing the current.** Put $\chi=\mathbf1_{X>a+|Y|}$, $A_f=f_+ \mathfrak A_+(\chi) f_+$, $0\le f\le1$, and $J'=i[K_+,A_f]$. Write
\[
 J'_{b'}=\frac1{b'}\int_0^{b'}U_+(r)^* J' U_+(r)\,dr \quad(b'>0).
\]
Then $\mathbb E\operatorname{Tr}(J'_{b'})_-\to0$ as $b'\to\infty$, uniformly in deterministic integer $a$. Indeed on the spectral interval the diagonal of $J'$ is nonnegative by 4A and §5. In multiplicity one it is the diagonal of a positive trace-class operator, e.g. the rank-one operator on the square root of that density in a unit fibre frame. The trace-class difference with zero diagonal belongs to the trace-norm closed linear span of $B-U_+(r)^*BU_+(r)$ there for trace-class $B$ and real $r$. Otherwise a bounded separating functional by trace duality and Hahn–Banach commutes with the group and is therefore a multiplier, pairing to zero by the diagonal property. For clarity, in multiplicity one commutation with the group implies commutation with spectral projections by uniqueness of Fourier transforms of finite measures. Apply to the constant function on the finite interval and then simple functions to get multiplication by an essentially bounded function. The mean of each difference has norm at most $2|r|\|B\|_1/b'$ by endpoint cancellation. Approximate in trace norm and use positivity of the other mean. Dominated convergence applies since $\|J'\|_1$ is integrable by 4A, and translation in law makes the expectation independent of $a$.

⟨1⟩2. **Little return through a smoothed cut.** Take a unit-bounded sample vector $\psi$ on a compact subinterval where $f=1$, first with spectral density bounded by a deterministic $D'$. Set $q_a(u)=\langle U_+(u)\psi,A_f U_+(u)\psi\rangle$, and let $q_{a,b'}$ denote its forward mean over length $b'$. For every $v\le L$,
\[
 q_{a,b'}(v)-q_{a,b'}(L)\le 2\pi D'\operatorname{Tr}(J'_{b'})_- .
                                                                    \tag{7.1}
\]
Differentiate the forward mean and bound the negative contribution by its integral over the full line on the evolved vector. Diagonalize the positive trace-class negative part and apply Plancherel as in (6.5) on each normalized eigenvector. The result holds in expectation for vectors with unbounded density with added error $4\mathbb E\|\psi-\psi_{D'}\|$, by dropping the energies where the vector density exceeds $D'$ to form $\psi_{D'}$. That error tends to zero by dominated convergence. The order here is essential, with the density cap fixed while $b'$ increases.

⟨1⟩3. **Comparing the tilted cut with the ordinary detector.** For integers $m_0\ge1$ each of the two products on the second line below has expected squared Hilbert–Schmidt norm bounded by the first line
\[
 \begin{gathered}
 C_*e^{-wm_0/4},\quad C_*=4C_0 S(w/2)(1+4/w)^2,\\
 \mathbf1_{X\le a-m_0}\mathfrak A_+(\chi),\qquad
 \mathbf1_{X>a+2Y+m_0}(1-\mathfrak A_+(\chi)).
 \end{gathered}
\]
For the first product, sum the estimate of 6A step 7 over the indicated rows. For the second product the distance to $X\le a+|Y|$ is at least $x_1-a-|x_2|$ at every indicated row. Use 4A step 2 for the complementary contraction and sum two geometric series. Both bounds are uniform in the cut. For a vector with norm at most one, the square root of the expectation bound controls the mean norm of either error even when the vector depends on the field.

⟨1⟩4. Use $\psi=g(K_+)\delta_b$ supported where $f=1$ with $|g|\le1$ smooth, and then finite sums of such vectors of total norm at most one (for a sum use its own density truncation). Choose $a=\lceil m(L)\rceil+2m_0$. The expected mean of $q_{a,b'}(v)$ on $0\le v\le L$ differs from $\mathbb E\|\psi\|^2$ by at most $\sqrt{C_*}e^{-wm_0/8}$ in upper limit as $L\to\infty$ at fixed $m_0,b'$. Indeed the forward mean changes the ordinary mean by at most $2b'/L$. By (6.10) and the transverse bound (6.4), the ordinary mean norm outside $X>a+2Y+m_0$ tends to zero (use (6.10) at $a+2n_L+m_0$, enlarging $n_L$ to the next dyadic width). Apply the second wrong-side estimate to the remaining norm. Equation (7.1) transfers this lower bound to the mean just after $L$. By the first wrong-side estimate and $\|(1-\mathfrak A_+(\chi))\psi^{\flat}\|^2\le\langle\psi^{\flat},(1-\mathfrak A_+(\chi))\psi^{\flat}\rangle$, the mean norm failing $X>a-m_0$ over that short interval is bounded by the square root of the mean deficit plus $\sqrt{C_*}e^{-wm_0/8}$. Propagate backwards for at most $b'$ using 1A. At $L$ the mean norm failing $X>m(L)$ costs at most this plus $e^{4eb'-m_0}$. Take the upper limit in $L$, then $m_0\to\infty$, $b'\to\infty$ and finally $D'\to\infty$. This gives zero. Approximate a deterministic launch projected onto $I$ in mean square by these smooth cutoffs and finite sites by the spectral theorem. The argument for the complement in 6B proves the instantaneous assertion. This proof asserts no effective onset for the cut law.

**7B. PROVED.** In the same Gaussian model at every positive coupling in 3A the conducting interval has **zero ballistic velocity**. For every deterministic $\psi_0\in\ell^2$,
\[
 \mathbb E\|\mathbf1_{|X|>\epsilon' |u|}U_+(u)\mathsf P_I(K_+)\psi_0\|^2
       \longrightarrow0\qquad(\epsilon'>0,\ |u|\to\infty).            \tag{7.2}
\]
For smooth energy filters $g$ of compact support there and a finite launch, the mean square of $X/u$ itself tends to zero on the filtered wave. Thus any positive linear lower bound for the full input would have to come from **outside both certified intervals**. Longitudinal distances $|u|/\log^2(2+|u|)$ and $\epsilon'|u|$ give different answers in this problem.

⟨1⟩1. **The Hilbert space for the mean.** For horizontally covariant random kernels on the wall use
\[
 \|B\|_{\parallel,2}^2
       =\sum_{y\ge0}\mathbb E\|B\delta_{(0,y)}\|^2 .
\]
This is a Hilbert space by identifying a kernel with the displayed collection of random columns and extending by covariance. Its adjoint is an isometry by shifting each summand horizontally to exchange the two endpoints. Left multiplication by a uniformly bounded covariant operator acts boundedly by the column estimate, right multiplication by adjunction. They commute, as follows first for bounded kernels with finite displacements and finitely many rows, dense by truncating the columns and their entries, and then by continuity (for bounded products the column and adjoint actions are the ordinary products). Conjugation by $U_+(r)$ is a strongly continuous unitary group here by dominated convergence on the left and adjunction on the right. Its time means converge in this Hilbert norm to the projection on fixed vectors. Indeed the orthogonal complement of fixed vectors is the closed span of differences under the group, whose means go to zero by endpoint cancellation.

⟨1⟩2. **Summing the corrected currents.** For $f$ smooth compactly supported in $I$, $0\le f\le1$, the series $\sum_a J_a(f)$ converges on the columns at abscissa zero in the Hilbert norm above, giving a covariant kernel $J_\Sigma$. Here individual summands are evaluated on those columns, without asserting covariance for a single cut. We give details of the summability needed in this step. For $r_0\ge0$ put
\[
 b^*(r_0)=\min(1,b_f(r_0)),\quad
 q(r_0)=2 b^*(r_0/2)+2 C_0 S(w/2)e^{-wr_0/4}
                       +2C_0 S(w)b^*(r_0/2).
\]
Then $\mathbb E |(D_f)_{zx}|\le q(|z-x|_1)$ by splitting the $Q$ row at half that distance and bounding $f_+$ entries by $b^*$ via 1A. This formula includes the $Q$ identity term. Also
\[
 \mathbb E|(L_{\chi_0})_{zx}|\le q_1(|z-x|_1),\qquad
 q_1(r_0)=(2C_0+2 C_0 S(w/4)) e^{-wr_0/4}.
\]
Indeed expand $Q\chi Q-\chi$ into its two linear and one quadratic terms in $P$, and bound the pinched part by the same quadratic absolute sum with $Z$. Use $Z\le1$ by Cauchy–Schwarz on spectral projections, (3.6), and Cauchy–Schwarz on the two entries of each product. Reserve half the exponent for the endpoint distance and sum the rest. In particular with $z$ on row $-1$,
\[
 \mathbb E |(L_{\chi_0} j f_+)_{zx}|
 \le q_2(|z-x|_1),\qquad
 q_2(r_0)=
 b^*(r_0/2)\sum_{z'\in\mathbb Z^2} q_1(|z'|_1)
 +q_1(r_0/2)\sum_{z'\in\mathbb Z^2} b^*(|z'|_1).
\]
This follows by splitting the convolution by which distance is at least half the total. These explicit sums converge by the bounds after the definition of $b_f$.

⟨2⟩1. For the first term of (4.3) at $a=0$, a rank-one crossing with input row $z$ costs on column $x$ in root mean square at most
$d_f(|z_2|)^{1/4} q(|z-x|_1)^{1/4}$, since both factors have norm at most one and the row entry has mean bounded by each of the two indicated bounds before taking powers. For the second term with input row $z$ on $-1$ acting through $L_{\chi_0}jf_+$, use
$\big(4C_0 S(w/2)e^{-w|z_1|/2}\big)^{1/4} q_2(|z-x|_1)^{1/4}$
by (4.2) and the row bound. Here $\|L_{\chi_0}\|\le1$ as a difference of positive contractions. For the adjoint rank-one term, use
$\big(4C_0 S(w/2)e^{-w|z_1|/2}\big)^{1/2} b^*(|(z_1,0)-x|_1)$.
Sum over $x$ and over the crossing or boundary row. All sums are finite, using for instance $m=16$ in the Fourier bound. Thus
$\sum_x(\mathbb E\|J_0(f)\delta_x\|^2)^{1/2}<\infty$.
Translation in law gives the claimed absolute convergence at abscissa zero and at each shifted column, with covariance of the sum by reindexing.

⟨1⟩3. **Replacing the corrected position by the physical one.** Sum (4.3) over $-n\le a\le n$, subtracting the constant $\chi_a(o)$ inside each position (its filtered commutator is zero). The ordinary diagonal sum $X_n$ is clipped $X$, with $|X_n|\le |X|$ and slopes at most one. For the error $L_n=\mathfrak A_+(X_n)-X_n$ the following estimate is uniform in $n$ and for the entrywise limit:
\[
 \left(\mathbb E|(L_n)_{zx}|^8\right)^{1/8}
 \le b_8(|z-x|_1),\quad
 b_8(r_0)=
 (2C_0)^{1/8}e^{-wr_0/32}
 \left[2(1+r_0)+2\sum_{z'\in\mathbb Z^2}(1+|z'|_1)e^{-w|z'|_1/32}\right].
                                                                    \tag{7.3}
\]
To see this, subtract $X_n(x)$ from the diagonal before expanding $Q=1-P$ as above. The linear part costs at most $|z-x|_1 Z(z,x)$, and the two quadratic parts at most $2\sum_y |y-x|_1 Z(z,y)Z(y,x)$. Use Minkowski, $Z\le1$ and Cauchy–Schwarz on the sixteenth moments, reserving half the exponent. The same absolutely summable bounds give entrywise convergence in eighth mean. In particular no bounded operator assumption on the infinite position correction is needed.

⟨2⟩1. For a wave $\psi^{\flat}=U_+(u)f_+\delta_b$ split at $|x|_1\le N=\lceil 2|b|_1+ 30e(1+|u|)\rceil$. For the inner part sum the bounds for separate displacement diagonals. At displacement $h'$ the root mean square of the maximum entry over these columns is at most $(2N+1)^{1/4} b_8(|h'|_1)$ by the eighth moment. Sum over displacements since $\|\psi^{\flat}\|\le1$. For the outer part use the sum over input columns of the deterministic entry bound
\[
 |\psi^{\flat}_x|\le e^{-|x|_1/4}\|\widehat f\|_1+
      \int_{|r|\ge |x|_1/(16e)}|\widehat f(r)|dr ,
\]
from 1A, times $\sum_{h'}b_8(|h'|_1)$ for the root mean square of each error column. These bounds prove convergence in mean square of $L_n\psi^{\flat}$ at each time, and an error norm divided by $|u|$ tending to zero at infinity. They apply also at time zero.

⟨2⟩2. For finite $n$, integration of the Heisenberg derivative gives exactly the difference of the two conjugated filtered positions at times $u,0$ for the integral of the partial sum. Passage to the limit on the position side follows from step 3 and the Fourier tails. On the integrated current side one must also justify the right multiplication by the evolving wave. For each fixed time range and each site launch, expand $U_+(r)\delta_b$ into site columns. Its entries are bounded by $\min(1,e^{4e|u|-|x-b|_1})$ for $|r|\le|u|$. The root mean square of every partial-sum column is bounded uniformly in its site and cutoff by the last sum of step 2. Thus dominated convergence applies to the series and time integral. This defines the right action in the Hilbert space of step 1 because after finite truncations of the covariant kernel the two definitions agree, and for this multiplication the same exponential majorant times the Hilbert error bounds convergence columnwise. We conclude that
\[
 f_+\,\frac{U_+(u)^*XU_+(u)-X}{u}\, f_+
\]
converges on each column in mean square, as $|u|\to\infty$, to the invariant Hilbert vector of step 1 for $J_\Sigma$.

⟨1⟩4. **No invariant part.** The displayed operators have norm at most two by 1A. Choose a subsequence giving almost sure convergence on the countable family of columns by summable errors on increasing lists. The limit therefore acts as a bounded operator of norm at most two, covariant, supported on $I$, commuting with the wall evolution by Hilbert invariance at rational times, countability and strong continuity. By 6A it is multiplication on the interval by a scalar function of energy. This function is deterministic a.e. by horizontal ergodicity and covariance. For measurability one can divide its pairing on the site symbol by the squared norm of that symbol, nonzero a.e. by 5A. Uniqueness of scalar multipliers and equivalence to Lebesgue measure allow Fubini before using ergodicity.

For any Borel $B\subset I$ of positive Lebesgue measure the sum of the mean spectral masses over $(0,y)$, $y\ge0$, is infinite. An explicit uniform lower bound is supplied in 8C below, using only 1A. Thus a deterministic scalar multiplier nonzero on such a set cannot have finite $\|\cdot\|_{\parallel,2}$. The limit is zero. Taking a smooth $g$ supported where $f=1$, the conclusion also applies with the right input $g(K_+)\delta_b$ by boundedness and approximation by finite random columns. To remove the left cutoff, write $V(u)=(U_+^* X U_+-X)/u$. The commutator $[X,f_+]$ has norm $\le2\int |r\widehat f(r)|dr$ by 1A. Hence $\|[V(u),f_+]\|\le4\int |r\widehat f(r)|dr/|u|$. It follows that $V(u)g(K_+)\delta_b$ tends to zero in mean square. Also $Xg(K_+)\delta_b$ is uniformly bounded in norm by the same Fourier argument. Chebyshev and approximation in the interval now give (7.2). Finally, for an unfiltered finite launch and a smooth cutoff on the intervals, terms of the mean displacement divided by $u$ involving that filtered component vanish by the norm bound and Cauchy–Schwarz. Exhaust the intervals using $\|V(u)\|\le2$. The conclusion extends to trace-class inputs by continuity of this normalized difference.


**7C. PROVED implication for other energies.** For any flux and $\lambda>0$, suppose a bounded open interval $I'$ has pure point bulk spectrum there a.s. and
$\mathbb E Z(x,y)\le C_0 e^{-w|x-y|_1}$ with $C_0,w>0$ for the atomic sum on $I'$. Then (7.2) holds there. No hypothesis on the number, sign or existence of wall modes is required. Consequently, if such intervals cover Lebesgue almost all of the line, **no** deterministic input has nonzero limiting ballistic drift, even along a subsequence. This coverage is open at the benchmark. A pure point part of the wall spectrum by itself never contributes ballistic drift either.

⟨1⟩1. Fix $f$ as in 7B supported in $I'$. Use 4A steps 1–3 and 7B steps 1–3, which require only this bulk hypothesis. Let $V_f$ be the invariant bounded limit in the first two sentences of 7B step 4. In particular along a common subsequence of positive times tending to infinity both signs give almost sure strong convergence to $V_f$, by the same Hilbert mean theorem. For any bounded covariant invariant $\mathcal F$ of finite parallel Hilbert norm,
\[
 \langle \mathcal F,V_f\rangle_{\parallel,2}
   =\sum_{y\ge0}\mathbb E\langle \mathcal F\delta_{(0,y)},J_\Sigma\delta_{(0,y)}\rangle
   =\mathbb E\operatorname{Tr}\mathcal F^*J_0(f) .
\]
Translate each cut back to zero in the middle sum. Absolute convergence follows by 7B step 2 and a uniform operator bound on $\mathcal F$, which is all that will be needed. Take $\mathcal F$ equal to $V_f$ on the singular part and zero elsewhere. The singular projection is covariant and measurable, for instance by restricting the countable positive mixture of site measures to the set of infinite upper Poisson derivative as in 5A step 5. Samplewise $\mathcal F^*J_0(f)=i[K_+,\mathcal F^* f_+ \mathfrak A_+(\chi_0) f_+]$ is supported on the left on a Lebesgue null spectral set. By 5A step 1 its trace vanishes, proving $\mathcal F=0$.

⟨1⟩2. On the absolutely continuous part, resampling any single site as in 6A step 5 gives
\[
                        V_f' W_\pm=W_\pm V_f .
\]
To see this without unbounded position factors, clip $X$ at $\pm\lceil30e(1+|u|)\rceil$ to $X^{[u]}$. Replacing $V(u)$ of 7B by $U_+^*X^{[u]}U_+/u$ changes it strongly by a term tending to zero. On each fixed site the initial position divided by $u$ tends to zero and the removed tail is bounded before division by the sum of $(|b|_1+m)(4|u|)^m/m!$ over $m\ge 30e(1+|u|)-|b|_1$, tending to zero by multiplying summands by $e^{m-30e(1+|u|)+|b|_1}$. Both operators after division are uniformly bounded for $|u|\ge1$, so use density. Apply this to both samples in the common subsequence, valid for almost all pairs since both marginals are the original law. Test on two absolutely continuous vectors. The evolved filtered vectors match in norm at the corresponding time end by the wave operator property and intertwining of $f$. Thus the two limiting matrix elements agree. Both limits commute with the corresponding generators and hence preserve spectral types, proving the displayed identity.

⟨1⟩3. Wherever the absolutely continuous fibre is nonzero, every site symbol is nonzero a.e. by 5A steps 3–4. By step 2, $V_f$ commutes with $W_+^*W_-$ on that fibre. Formula (6.8) applies to the absolutely continuous projection on $I'$ by the same weak-limit proof. Thus this scattering matrix acts by a nontrivial phase on $w_y$ and by one on its orthogonal complement. Each $w_y$ is an eigenvector of $V_f(E)$. For neighbouring $x,y$ the same assertion in the resampled system, carried back by $W_+^*$, says that $w_x-c w_y$ is also an eigenvector, with $c\ne0$ a.e. by (6.8) and the nonzero link limit. The two eigenvalues must agree, since otherwise the nonzero vectors are orthogonal and their indicated combination cannot be an eigenvector. The countable site family spans and the lattice is connected. Thus $V_f$ is scalar, even at infinite multiplicity.

The scalar and presence of the fibre are deterministic a.e. by ergodicity as in 7B. On the deterministic set of presence the argument of 5A step 5 excludes singular wall mass. Each site has uniformly positive mean mass on every positive-measure subset of this set by the finite-support estimate (8.4) below, valid for any bounded energies. Thus the scalar vanishes by finite parallel norm. Finish as in 7B step 4. For full coverage take a countable subcover of the union, with a deterministic null complement invisible to every site by 1A, and use norm approximation. This proves $\mathbb E\|V(u)\psi_0\|^2\to0$ for every fixed vector in that case, which suffices for arbitrary states by mixture and $\|V(u)\|\le2$.

⟨1⟩4. On an individual wall eigenvector of energy $E$, the average of $U_+^*WU_+$ converges in norm to the projection of $W$ applied to that eigenvector back onto the same eigenspace by scalar dominated convergence in the spectral theorem. The compression is zero by using $i[K_+,X_n]$ with clipped positions and passing to the strong limit. Extend to the pure point subspace by density. In particular the only candidates for a nonzero linear rate in this model are continuous wall components outside the union in step 3. No assumption on their existence or size is made here.


## 8. The wall plateau and actual launches

**8A. PROVED.** For any row of 3A, at every wall-space site $y$ and with $B\subset I$ of positive Lebesgue measure,
\[
 \mathbb E\mu_y(B)\ \ge\
 \frac{M |B|}{2\lambda}
          \exp\left[-\frac{(32\sqrt2\pi/|B|)^4}{2\lambda^2}\right].
                                                                    \tag{8.1}
\]
Here and throughout this section the spectral measures are wall measures. A separate star-event bound for the entire interval uses
\[
 b_*'=64/\epsilon,\qquad
 p_*=\frac{M\epsilon}{4\lambda}e^{-(2/\lambda)^2/2}
 \left(\frac{M}{\lambda}e^{-((b_*'+1)/\lambda)^2/2}\right)^4 .      \tag{8.2}
\]
Then at every site
\[
 1-\sum_x\Pi_{xy}\ \ge\ p_*/2 ,
\]
and the signed cut probabilities (6.11), including 7A, for **each** of the two disorder-independent packets
$\psi_\pm=(\delta_o\pm\delta_{e_2})/\sqrt2$
are at least $p_*/9$ in **each** direction. These small lower bounds apply at the benchmark. In fact **every** nonzero positive wall input loses trace and admits no weak trace-class limit, either instantaneous or Cesàro.

⟨1⟩1. By 5A step 5 the exterior parameter of 1A has positive imaginary boundary value a.e. and the mean site density is the mean of the convolution of the $N(0,\lambda^2)$ density with the Poisson kernel of width $\Im\zeta$ at $\Re\zeta$. To verify the equality, take the boundary limit of the conditional Poisson integrals bounded by $M/\lambda$ and use Lebesgue differentiation of the already absolutely continuous average. For a lower bound it is convenient to consider the **full** variable $z'$ in the convolution, rather than only its centre. Given $\zeta$, draw from the Poisson kernel at $\zeta$ as an integration device. The conditional expectation of $\sqrt{|z'|}$ is at most $\sqrt2\Re\sqrt{-i\zeta}$ by the positive harmonic majorization argument of 3B, using the boundary values of that square root. Applying the same argument to the composition with $\zeta(z)$ gives integral at most $16\sqrt2\pi$ on $[-2,2]$, by Fatou as in 3B. Thus at least half the integrated weight on $B$ has $|z'|\le(32\sqrt2\pi/|B|)^2$. Substitute the Gaussian density there to get (8.1). This uniform positive-density-in-mean argument does not require the velocity result of §7.

⟨1⟩2. For (8.2) prescribe the centre diagonal within $\epsilon/8$ of $\gamma$ and each existing neighbour diagonal in $[b_*',b_*'+1]$. Independence and the minimum density give probability at least $p_*$ (at most four neighbours). The star of 1A with target $\gamma$ has vector $\eta'$ with $\|\eta'-\delta_y\|\le2/b_*'$ and residual at most $\epsilon/8+8/b_*'=\epsilon/4$. Thus $\|(1-\mathsf P_I)\delta_y\|\le 1/4+2/b_*'<1/3$. The interval mass exceeds $1/2$. For the two packets at $y=o$, $|\langle\delta_o,\mathsf P_I\psi_\pm\rangle|\ge1/\sqrt2-1/3>1/3$. Reflect all diagonal signs for the opposite interval using §2. Combine with 5A, 1A and 7A. For a site the two directions balance by symmetry. A common lower bound in both directions does not decide the difference.

⟨1⟩3. For any deterministic unit vector choose a site with $q=|\psi_0(y)|>0$. Repeat with $\epsilon$ replaced by $q\epsilon$ in the event of (8.2), but keep the original spectral window. The same calculation gives $\|(1-\mathsf P_I)\delta_y\|<q/3$. Consequently both signs of gap carry at least $(4q^2/9)p_*(q\epsilon)$ in mean, where $p_*(q\epsilon)$ means (8.2) with that substitution. For the explicit two-row input of §10 one can take $q=43/\sqrt{9986}$. The spectral decomposition of a positive trace-class input now gives strict loss by using any one positive eigenweight. No choice of a nonzero deterministic input eliminates one of the two opposite contributions entirely.

**8B. PROVED.** Here is a criterion that *does* select a direction for the full input. Let $s'=+1$ on $I$ at $\alpha=1/3$, change sign under either reversal, and let $\gamma'$ denote the corresponding centre. For a unit packet with clean residual $r'=\|(K_{0,+}-\gamma')\psi_0\|$,
\[
 \liminf_{t\to\infty}
 \operatorname{Tr}\mathbf1_{s'X>m(Jt)}\Phi_t^+(|\psi_0\rangle\langle\psi_0|)
 \ \ge\ 1-\frac{(r')^2+\lambda^2}{\epsilon^2}.                       \tag{8.3}
\]
Thus $(r')^2+\lambda^2<\epsilon^2/2$ suffices for a strict majority, and the same bound applies at fixed cuts and for the window. For the explicit finite packet below on the first 30 rows the lower bounds are $.998,.872,.616,.501$ at $0<\lambda\le .0001,.100,.130,.137$ respectively and $m(u)=u/\log^2(2+u)$, or any of the cuts in 6B. Its reflected packet travels oppositely upon reversing the field, its checkerboard transform oppositely at the same field. Moreover for **both** signs of the field the mass in either interval itself has (7.2).

⟨1⟩1. The expected squared residual of $K_+$ equals $(r')^2+\lambda^2$ by centring and variance one (Tonelli gives domain membership for a deterministic vector). Use the spectral theorem and 7A. A more precise sufficient criterion is mean spectral mass greater than $1/2$ in the chosen interval, computable from channel blocks by §9. These are sufficient conditions for direction of population transport. They do not predict the sign of a first moment weighted by distance.

⟨1⟩2. Use $k'$ and $b(\gamma)$ from 4B at the midpoint and the horizontal gauge. Truncate the transverse vector to its first ten triples and normalize. The discarded norm is $|a'|^{10}<3^{-10}$. Project the fibre eigenvalue equation onto the retained rows and bound both the omitted-row source and the single output bond by $2\cdot3^{-10}/\sqrt{1-3^{-20}}$. For the horizontal factor take $e^{ik'x_1}$ times the normalized first Dirichlet sine on $-100000\le x_1\le100000$, extended by zero (sine argument $\pi(x_1+100001)/200002$). A unit translate changes the real envelope in norm by $\sqrt{2-2\cos(\pi/200002)}\le\pi/200002$ from its adjacency eigenvalue. The two horizontal hops therefore add at most $2\pi/200002$. The total residual is below $.00007$, and the four stated lower bounds follow by substitution into (8.3), using $\epsilon=.28,.28,.21,.194$ in order. In the original gauge multiply the packet by $e^{i\phi x_1x_2}$. The sign changes follow by the clean symmetries and reapplication of step 1. This is a fixed launch independent of the field of site energies. It is wider than the proposed two-row launch of the preceding draft.

⟨1⟩3. The same unsigned escape conclusions hold on growing finite open patches when the distance $b$ of the support to removed sites satisfies $b-4e|u|\to+\infty$, with discrepancy at most $4{\cal R}_b(u)$ on every detector of norm one by 1A. At fixed finite volume the displacement is bounded by the horizontal diameter, and all plateau masses are one by the finite spectral theorem. In the plane the bulk measure on these intervals is entirely atomic by 3B. This contrast does not decide the **total** missing bulk mass.


**8C. PROVED. A more useful lower bound.** For any finite deterministic unit launch $\psi_0$, take its support and all immediate neighbours in the geometry as a set $T'$, $m=|T'|$. At every flux and every positive coupling, on the plane, wall or a patch, the mean spectral measure satisfies the **measure inequality**
\[
 \mathbb E\mu_{\psi_0}(dE)\ \ge\
 \frac{\sqrt m\, M}{\lambda}
 \exp\!\left[-\frac{m\|(K_0-E)\psi_0\|^2}{2\lambda^2}
                  -\frac{m-1}{2}\right]dE .                         \tag{8.4}
\]
In particular at the benchmark the defect of a boundary site exceeds $e^{-250}$, and the liminf in 7A exceeds $e^{-250}$ for that site, $e^{-720}$ for each of the two vertical packets of 8A and $e^{-12000}$ for the packet of §10, in **each direction**. These are absolute lower bounds. They need no hypothesis on the complement of the two intervals.

⟨1⟩1. Work first in finite volume. Condition on the exterior and on the deviations of the site energies in $T'$ from their mean $t'$. The latter mean is independent Gaussian of variance $\lambda^2/m$ by orthogonal decomposition. At each energy off the exterior spectrum the Schur matrix for $K-E$ on $T'$ is $t'1+\mathcal T(E)$ with $\mathcal T(E)$ Hermitian. Its self-energy part annihilates $\psi_0$ since there are no bonds from the support to the exterior. The conditional density of the launch measure at a.e. $E$ is
\[
  \frac{\sqrt m\,M}{\lambda}\,
      \langle\psi_0,\exp[-m\mathcal T(E)^2/(2\lambda^2)]\psi_0\rangle .
\]
Indeed the simple eigenvalues of the full matrix are analytic in $t'$ between the finitely many discriminant zeros. The polynomial is nonzero for almost every conditioning by the joint density of the site energies. The derivative of a branch is the squared norm in $T'$ of its normalized vector. Where positive, changing variables along that branch cancels this factor in the launch weight, leaving the squared overlap with its **normalized restriction**. A zero derivative corresponds to a vector vanishing on $T'$ and carries no launch weight. For each fixed $E$ off the exterior spectrum and the finite exceptional energies at crossings, the possible values of $t'$ are exactly the negatives of the eigenvalues of $\mathcal T(E)$, with normalized restrictions furnishing their eigenbasis by Schur elimination. This proves the density formula by summing the change of variables. Exterior energies themselves carry no conditional launch mass by the same derivative argument.

⟨1⟩2. Apply Jensen first in the spectral measure of $\mathcal T(E)$ on $\psi_0$, then in the deviations. The expected squared residual is $\|(K_0-E)\psi_0\|^2+\lambda^2(1-1/m)$ because the deviations are centred with this common variance. This proves (8.4) in finite volume. Pass against positive continuous compact tests by 1A, with the right side already fixed when the set and bonds are included. Regularity gives the measure inequality. It is the mass of a **sample continuous component** on the intervals of 5A because there the wall type was proved separately. The density of the average alone would not imply this.

⟨1⟩3. On either benchmark interval use $|E|<1.37$ and $|I|=.006$. For the boundary site $m=4$, squared residual $\le3+1.37^2$. For the vertical packets $m=7$, use $3.5+1.37^2+2\cdot1.37$ by the hop norms and nearest bond. For §10 one may pad the support to the full $17$ by $2$ rectangle and use $m=55$ including neighbours. Use residual $\le2.733+1.37$ by compression of the bulk norm in 3A. In all three cases $|I|\sqrt m M/\lambda>e^{-4}$ by $M>.39$ and $e>2.718$. The exponents in (8.4) in absolute value plus four are below $250,720,12000$ respectively. Apply (6.11) and 7A. Conversely at the benchmark each such interval has mass at most $.012$ times the size of the support by 1A and the trace of the compressed projection. Even for a packet on the full $17$ by $2$ rectangle this is only $.408$. This particular single-interval criterion cannot give majority for that support at the benchmark.


**8D. PROVED. Two rows and $|x_1|\le16$.** At $\alpha=1/3$ take $k_0$ and $a_0'$ from 4B at $E=\gamma$. For $x=-16,\ldots,16$, $y=0,1$ use the fixed amplitudes in the original gauge
\[
 \psi_{\rm short}(x,y)=
 \frac{\cos(\pi x/34)\,e^{i(k_0+\phi y)x}(a_0')^y}
      {\sqrt{17(1+(a_0')^2)}} .                                       \tag{8.5}
\]
They vanish elsewhere. For $0<\lambda\le .03$ its **instantaneous** liminf right of any cut of 7A is at least $.528$. At all $\lambda>0$ its displacement satisfies
\[
             d_\phi(u;\varrho)\ge .58u-37
                       \qquad(0\le u\le .3/\lambda).                 \tag{8.6}
\]
The latter becomes informative for sufficiently small disorder. On any finite open patch containing the launch, subtract $8u{\cal R}_{b}(u)$ on the right, with $b$ the distance to the removed wall-space sites. The same half-plane lower bound with slope $.70$ and no time restriction holds for the clean comparison. Reflection together with field reversal reverses the displacement. For opposite motion at the same field use $BSC$ on the input by §2 (a checkerboard alone also reverses the clean **energy** criterion).

⟨1⟩1. The horizontal cosine is the first Dirichlet sine, of squared norm 17 by the finite geometric sum. Pass to horizontal gauge. Put $q'=\pi/34$. At momentum $k_0$ the two-row vector solves the wall equation up to the omitted bond into row two, costing squared norm $(a_0')^2/(1+(a_0')^2)$. The variation with momentum acts on the two retained rows only. Its squared norm integrated against the envelope is at most $4(2-2\cos q')$ since the diagonal variation is at most twice the modulus of the difference of the two unit phases, and the envelope's unit shift has squared difference $2-2\cos q'$ as in 8B. Thus
\[
 (r')^2\le .09/1.09+4(\pi/34)^2<.117 .
\]
Use the first row of 3A in (8.3), giving $1-(.117+.03^2)/.5^2>.528$.

⟨1⟩2. To prove (8.6), retain the clean edge eigenspace on the momentum arc $|\delta|=|k'-k_0|\le .25$. There $-.716<c<-.214$ by the Lipschitz bound for cosine. Thus $.85<b<1.76$, at distance $>.11$ from both bulk bands, $.26<a'<.37$ and $v(E)>1.28$ by 4B and the endpoint test there. There is no other spectral point in this gap at the same momentum. Indeed the full-line fibre has no spectrum in the gap and deleting site $-1$ gives at most one point by the elementary scalar resolvent argument in 13A step 3. The squared overlap of the two-row vector with the edge eigenvector is
\[
 (1-(a')^2)\left(1-\frac{(a'-a_0')^2}{(1+(a')^2)(1+(a_0')^2)}\right)
 \ge (1-.37^2)(1-.11^2)>.85 .
\]

⟨2⟩1. Outside the momentum arc, the modulus of the normalized horizontal transform is at most $2\sin q'/(\sqrt{17}(2\cos q'-2\cos\delta))$ with measure $d\delta/(2\pi)$. This follows by transforming the adjacency equation of the envelope extended by zero, with just the two exterior bond errors of size $\sin q'/\sqrt{17}$. For $.25\le|\delta|\le1$ the denominator without $\sqrt{17}$ is at least $.77\delta^2$ by the quartic cosine bound, and for $1\le|\delta|\le\pi$ it exceeds $.90$. Thus the excluded mass is at most
\[
 \frac{4(q')^2}{17\pi}
 \left(\frac{1}{3(.77)^2(.25)^3}+\frac{\pi-1}{.90^2}\right)<.026 .
\]
The retained eigenvector part has squared norm $p'>.85(1-.026)$. For the clean velocity integral it contributes at least $1.28 p'u$, and the complement at least $-2(1-p')u$. For the mixed term, on each retained fibre integrate the relative evolution on the orthogonal complement. Its integral has norm at most $2/.11$ by spectral separation. With the velocity factor two and both orders the absolute error is at most $(8/.11)\sqrt{p'(1-p')}<37$ by Cauchy–Schwarz. This gives the claimed clean estimate since $3.28p'-2>.70$. Apply 10A step 1 to lose at most $.12u$ in the stated time range. For a finite patch the velocity is the compression of the wall velocity, so the two evolved unit vectors at each earlier time differ in norm by at most $2{\cal R}_b(u)$ and their velocity expectations by at most $8{\cal R}_b(u)$ by 1A. Integrate in time. No continuation of the clean comparison to arbitrarily late times at a fixed positive disorder is used.


**8E. PROVED. Signed displacement with a clipped detector.** Write $X_{[m]}=\max(-m,\min(m,X))$. If the mean mass in the chosen interval is at least $p'$ and $m=m(u)\to\infty$ as in 7A, then
\[
 \liminf_{t\to\infty}\frac{s'}{m}\operatorname{Tr} X_{[m]}
           (\Phi_t^+(\varrho)-\varrho)\ \ge\ 2p'-1,\qquad
 \limsup_{u\to\infty}\frac{|d_\phi(u;\varrho)|}{u}\ \le\ 2(1-p').
\]
The first lower bound is $.056$ for (8.5) up through $\lambda=.03$. For the long packet in 8B at $0<\lambda\le .0001$ the second upper bound is below $4\cdot10^{-7}$. Even a large majority going one way does not guarantee a prescribed ballistic speed.

⟨1⟩1. On the passing part of the detector the signed normalized value is one, and elsewhere it is at least minus one. The initial term divided by $m$ tends to zero by bounded convergence. Use 7A and (6.11). For the second estimate, 7B removes both mixed terms and the compressed interval term in the expectation against $V(u)$. Its norm bound two charges only the complementary mass. Use the actual residual bound $2(.00007^2+.0001^2)/.28^2$ for the last assertion. Mixtures follow by bounded convergence or Fatou on the nonnegative probabilities.


## 9. What is quantized in channel data?

**9A. PROVED.** Here are two functionals, both using disorder-independent inputs. One is a signed integer reconstructed using the Gaussian model. The other is a direct lower bound for crossing a cut in terms of it. For every nonzero real $f\in C_c^\infty(I)$ the first functional described below gives
\[
 {\cal I}_f(\Phi^+)=\frac{2\pi}{\int f^2}\operatorname{Tr}J_0(f)=+1    \tag{9.1}
\]
almost surely in the sample representation, with the two reversals of 4B. For the directed cut, let $s'={\cal I}_f$, $\nu_{\psi_0}(I)$ be the mean spectral mass extracted below from coherent blocks, and $\varrho=|\psi_0\rangle\langle\psi_0|$ a deterministic unit launch with $\nu_{\psi_0}(I)>0$. Then a functional with no removal of disorder from the dynamics obeys
\[
 \liminf_{t\to\infty}
 \frac{\operatorname{Tr}\mathbf1_{s'X>m(Jt)}\Phi_t^+(\varrho)}
      {\nu_{\psi_0}(I)}\ \ge\ |{\cal I}_f| .                           \tag{9.2}
\]
Use either interval with its own sign and the cuts of 7A. The same holds for density matrices by positive summation. The integer here has magnitude one. No assertion for larger multiplicities is implicit.

⟨1⟩1. **A coherent reference.** In the horizontal gauge let $b$ run to horizontal infinity on row zero. One has, for fixed $x,y$,
\[
 (\Phi_t^+(E_{xb}))_{yb}\ \longrightarrow\
       (\mathbb E U_+(u)_{yx})\,\overline{r(u)},\qquad
 r(u)=\mathbb E U_+(u)_{oo} .
\]
Indeed restrict both columns to disjoint balls by deleting the exterior at distance $n$. Independence makes the product factor exactly, with absolute error at most $8{\cal R}_n(u)$ for the two replacements and their undoing by 1A. Use magnetic translates in the original gauge. All matrix units can be measured by polarization of ordinary pure inputs (use relative phases $1,-1,i,-i$). The reference diagonal is real by the checkerboard rule on the mean propagator. Taking both pairs to be wall diagonals, namely $x=y=o$, gives $r(u)^2$. Choose its analytic square root with $r(0)=1$. Divide the remaining products near zero. This determines all Taylor coefficients of $\mathbb E U_+$, including those for computing $\nu_{\psi_0}(I)$.

⟨2⟩1. Convergence and numerical meaning of this inversion can be stated without analytic continuation across any real zero. On $|u|\le b'$ in the complex plane a majorant for the absolute Taylor sum of each mean entry is $e^{4b'+\lambda^2 b'^2/2}$ by the unit-simplex expansion with a single path (the squared dwell fractions sum to at most one). For a channel entry the bound is $e^{8b'+\lambda^2 b'^2}$ by §2. Thus the remainder through degree $N$ on $|u|\le L$ for the mean is at most $2^{-N-1}e^{8L+2\lambda^2 L^2}$ by evaluating the positive majorant at $2L$. For **exact** derivatives through degree $N$ the reference formula is already exact with separation $>2N$ of the starts, since only paths of at most $N$ hops enter. A patch containing the radius $N$ balls in the wall around each start gives those derivatives with zero volume error. Square root and division use only truncated series of constant denominator one. The entries of $\mathbb E K_+^n$ are obtained by multiplying coefficients by $n!i^n$, by differentiating on finite vectors in the domain of every power, with finite Gaussian moments. The disorder strength itself follows from $\mathbb E (K_+^2)_{oo}-3=\lambda^2$.

⟨2⟩2. For mean spectral mass, first use smooth interval minorants and majorants between zero and one with transitions within distance $a'>0$ of the two endpoints. Their mean difference on a launch of support size $n'$ is at most $4n'Ma'/\lambda$ by 1A and bounding the positive compression by its trace. For a smooth test $g$ integrate $\widehat g$ times the extracted mean evolution, with truncation to $[-L,L]$ and then Taylor degree $N$. The mass error is at most
\[
 \int_{|r|>L}|\widehat g(r)|dr+
 n'\|\widehat g\|_1 2^{-N-1} e^{8L+2\lambda^2 L^2}.
\]
Take $N\to\infty$ at fixed times and smooth test, then $L\to\infty$, then $a'\downarrow0$, and finally approximate any infinite input in norm. The mean is an absolute-energy measurement made possible by a reference at infinity and the specified centring and checkerboard symmetry. Equation (9.2) is now precisely 7A and (9.1).

⟨1⟩2. **Integer reconstruction.** The next operation is model dependent. From the extracted moments $M_n'=\mathbb E K_+^n$ construct $C_0'=1$ and
\[
 C_n'=M_n'-\sum_{j'=1}^{n}\lambda^{j'}
 \sum_{l_0+\cdots+l_{j'}=n-j'}\mathbb E\big[
 C_{l_0}' V C_{l_1}' V\cdots V C_{l_{j'}}'\big] .                  \tag{9.3}
\]
Evaluate the expectation by contracting each list of diagonal sites. Use zero for an odd count at a site and $\prod_z (m_z-1)!!$ otherwise for positive even counts $m_z$, by Gaussian integration by parts. The sums for any entry are finite since the moments have range at most their degree. Expansion in the ordered positions of the diagonals proves by induction that $C_n'=K_{0,+}^n$. This inversion uses all the indicated moments, although identifying the hopping already suffices if one can do a fresh clean spectral calculation. In particular (9.3) does **not** make a sample-filtered input into a preparation.

Put $g=f^2$, $B_{\rm cut}=i[C_1',\chi_0]$ on the wall, and use only its two oriented links in rows $0,\ldots,h'$ for $B_{\rm cut}^{h'}$. Compute
\[
 \frac{2\pi}{\int g}\operatorname{Tr} B_{\rm cut}^{h'}
 \int_{-L}^L \widehat g(r)
               \sum_{n=0}^N \frac{(-ir)^n C_n'}{n!}\,dr .             \tag{9.4}
\]
At fixed $h',L$ first increase $N$ with the requisite separation and patch size of step 1 (radius $2N+2$ around the measured cut sites suffices for all subentries of (9.3), with reference balls chosen separately). Next take $L\to\infty$ and last $h'\to\infty$. The absolute error from (9.1) is at most
\[
 \frac{2\pi}{\int g}\left\{
 2(h'+1)\left[\int_{|r|>L}|\widehat g(r)|dr+
    \|\widehat g\|_1\frac{(4L)^{N+1}}{(N+1)!}\right]
     +2\sum_{n>h'} b_g(n)\right\}.                                   \tag{9.5}
\]
The real-time Taylor remainder uses the unitary derivative bound. For rows above the cutoff the full-plane clean $g(K_0)$ vanishes. Apply 4A step 1 to each discarded row. Integrating or summing the displayed Fourier tails with $m=4$ there provides an inverse-power bound. The limit therefore equals the clean flux computed in 4B, which equals the physical random corrected flux by 4A. The infinite trace in this comparison may be taken with the two filters split on the outside as in (4.3) because the sum over rank-one crossings converges absolutely in trace norm, permitting cyclic permutation for each term. This is a nonlinear channel functional with an exact counterterm for the known Gaussian law. The proof of equality to a random current is essential to its interpretation.

⟨2⟩1. If only finitely many exact channel values are available, use the $k$th forward difference at step $b''$ divided by $k!(b'')^k$ for coefficient $k>0$. For $kb''\le1$ its absolute error is at most
$2^k k^{k+1}b'' e^{8+\lambda^2}/k!$
by cancellation of lower powers and the channel majorant at one. Use the exact constant coefficient. Interval arithmetic on the finite recursions gives the additional error (take real and imaginary parts, widening by that radius, and use only the divisions by fixed constants in coefficient recursion with reference constant one). Thus the finite-order prescription uses arbitrarily short times in principle. No numerical stability in $N$ is claimed.

**9B. REFUTED for the direct temporal switch.** A scalar window on $\Phi_t$ alone cannot in general implement an absolute-energy switch on the launch. The uncorrected finite-patch equilibrium current through the entire cut is identically zero.

⟨1⟩1. A weighted time integral on a sample conjugation multiplies two spectral components by a function of $E-E'$ only. Even in finite volume, on all diagonal pairs its multiplier is the same. A nonconstant switch taking different values on two of the sample levels cannot be realized in this manner. Such configurations have positive probability on a patch by Gaussian support, for instance by placing well-separated diagonals and tuning one through the desired interval with the star test of §8. Also any scalar shift of the Hamiltonian leaves the entire conjugation unchanged. The short-time reference construction uses the given **centred** model to resolve this ambiguity. This obstruction is to a universal samplewise prescription, not to all inverse problems on the averaged data.

⟨1⟩2. For a finite matrix and any $g$, $\operatorname{Tr}g(K)i[K,\chi]=0$ by cyclicity. The unregularized half-plane commutator has infinitely many crossing links and is not trace class (orthogonal images of unit vectors of norm one). The ordered truncations in (9.4) avoid returning along the opposite wall. In the actual disordered trace (4.3) the removal of transitions involving the localized bulk orbitals is crucial to the proof of trace class. We have given a spatially modified current instead of assuming that an unmodified spectral switch inside a time average has the desired trace.


## 10. A finite benchmark theorem

**10A. PROVED with integer arithmetic.** Use the original gauge, $\alpha=1/3$, $0\le\lambda\le1/5$, on $[-26,26]\times[0,52]$ or the half-plane. Write $\omega=e^{2\pi i/3}$. The following amplitudes on rows zero and one are indexed by $|x_1|=0,\ldots,8$, reflected without conjugation. Each pair $(a,b)$ denotes $(a+b\omega)/\sqrt{9986}$. The state vanishes elsewhere.
\[
\begin{array}{c|rrrrrrrrr}
0&(43,0)&(21,0)&(-17,0)&(-37,0)&(-19,0)&(9,0)&(19,0)&(11,0)&(-1,0)\\
1&(19,13)&(-1,10)&(5,-11)&(-17,-11)&(-3,-6)&(-6,9)&(11,7)&(6,2)&(3,-5)
\end{array}
\]
For its density matrix the displacement obeys
\[
 d_\phi(u;\varrho)\ge
 \begin{cases}
 u^2/3 & 0\le u\le2,\\
 u^2/25 & 0\le u\le16/5 ,
 \end{cases}
 \qquad d_\phi(2;\varrho)>27/20 .                                    \tag{10.1}
\]
These are overlapping bounds. The displacement reverses exactly at opposite flux with the **same packet**. The clean and random initial velocities are zero.

⟨1⟩1. **Gaussian comparison.** On a finite patch and for any test $O$ of operator norm at most one,
\[
 |\operatorname{Tr} O(\Phi_t^\lambda-\Phi_t^0)(\varrho)|
                  \le 2\lambda^2 u^2
\]
for a unit state. Indeed for variance parameter $b'>0$ differentiate the independent Gaussian integral of the sample conjugation in the site energies with variance $b'$. Differentiating the density gives one half the sum of its second partial derivatives, which can be integrated by parts twice since the sample conjugation and its first two derivatives are bounded by the unitary Duhamel formulas. The second derivative inserts twice the commutator with $\mathcal P_x$ at two ordered times, with factor $-2$ before the ordered integral. After summing $x$ the middle double commutator with the intervening unitary conjugation has induced trace norm at most four. The two same-side terms use $\|\sum_x\mathcal P_x U\mathcal P_x\|\le1$. Each opposite-side term has norm at most one by factoring out unitaries and pinching (pinching is an average over diagonal signs). The time simplex has area $u^2/2$. Integrate the derivative from zero, using continuity there. On the half-plane pass by finite restrictions at each fixed time as in 1A. Use $O=W/2$ and integrate in time to get
\[
                 |d_\phi^\lambda-d_\phi^0|\le(4/3)\lambda^2 u^3 .
\]
This handles the unbounded potential without an operator-norm estimate on a random diagonal.

⟨1⟩2. **Polynomial check.** The script packet.py computes the clean displacement coefficients through degree 96. It forms $a_n=A_\phi^n a_0$ with the unnormalized packet $a_0$. Multiplication of integer pairs uses $\omega^2=-1-\omega$. For $m+n=k$ take the real part of $i^{n-m}\langle a_m,Xa_n\rangle/(9986\,m!n!)$, twice for $m<n$ and once for equality, omitting reversed pairs. At odd degrees the factor $\sqrt3$ is stored separately. The initial position is zero. The first nonzero terms are $(10329/19972)u^2+(1629\sqrt3/4993)u^3$. For the half-plane the same calculation at radius 57 is exact through degree 96. A pair of walks ending together, one of which leaves this square in the wall, costs at least $2(58-8)=100$ steps by following one walk and reversing the other. The clean velocity has $k$th derivative bounded by $2\cdot8^k$ by commutation, so with $b'=16/5$ the displacement remainder divided by $u^2$ is at most
\[
      \frac{2\cdot8^{96}(b')^{95}}{97!(1-8b'/98)}<10^{-6}.
\]
Round $\sqrt3$ in the adverse direction for each coefficient by integer square root at 50 decimal places. Subtract the remainder majorant times $u^2$ and $4u^3/75$. Divide the resulting polynomial by $u^2$ and test against each claimed constant on $[0,h']$, $h'=2,16/5$. For power coefficients $c_k'$ of the difference, degree $n$, the Bernstein coefficients are
$\sum_{k\le j}\binom jk c'_k(h')^k/\binom nk$
by the binomial theorem in $u/h'$. Every one is nonnegative at both radii without subdivision. Evaluation at two gives lower value in millionths $1352745$ after flooring. The field sign follows by $B$ invariance in §2 and the initial velocity by horizontal reflection of the real horizontal hopping. The program checks the norm and all the stated polynomial inequalities. The search for the launch used **exploratory floating-point** diagonalization on a two-dimensional patch (explore.py). That search supplies no estimate in this proof.


## 11. Confinement at strong disorder

**11A. PROVED with integer enclosures.** For every flux, all induced patches, the plane and the wall, let $\lambda\ge11.249903$. In this section use $\sigma$ units, $h=1/\lambda$, $\widetilde H=V-h A_\phi$, $s=12/13$, $c_s=2^{-s/2}\Gamma((1-s)/2)/\sqrt\pi$, $h_0=1/11.25$, $\Lambda=.333664$. Put
\[
 L_h=1-(1-\Lambda)\min(1,(h/h_0)^{2(1-s)}),\quad
 \nu=2.683139\,c_sh^s L_h<.999999945852,\quad S_*=\frac{4\cdot3^{54}}{1-\nu},
 \qquad U_*=4M S_*(4h+1)/L_h+4 .
\]
Then every launch site has
\[
 \sup_t P_R(t)\le U_*\nu^{(R+1)/2},\qquad
 |d_\phi(Jt;\varrho)|\le 8\sqrt{U_*}\frac{r(1+r)}{(1-r)^3},
 \qquad r=\nu^{1/4}.                                                  \tag{11.1}
\]
Use the translated square about the launch. The displacement bound holds **for every deterministic density matrix** with finite first moment, and for the bounded difference even without it. The spectrum is almost surely pure point. A single uniform bound for the right side of the displacement estimate is $10^{44}$ sites. Indeed $h<.09$, $L_h\ge .333664$, $U_*<10^{35}$ and $1-r\ge(1-\nu)/4>10^{-8}$.

⟨1⟩1. **Complex allocation.** In a finite depleted graph at real energy $E$ write $G_{xy}=\mathcal N_x/(v_x-\zeta_x)$ for the resolvent of $\widetilde H$, where $\mathcal N_y=1$ and for $x\ne y$, $\mathcal N_x=\sum_{j\sim x}Y_j$, $Y_j=h A_\phi(x,j)G^{(x)}_{jy}$. The denominators and all those on deletions are well defined off a null set since the determinant has the product of all variables with coefficient one. Every diagonal Schur shift is real. Put $\mathfrak d(b)=\mathbb E|v-b|^{-s}/c_s$. Integrating the root variable costs $c_s\mathfrak d(\zeta_x)$. The following allocation preserves some cancellation:
\[
 |\mathcal N_x|^s\le\sum_{Y_j\ne0}|Y_j|^s\Omega(\mathcal N_x/Y_j),
\quad
 \Omega(z)=|z|^s\min(1,(\Re(1/z))_+),\quad\Omega(0)=0.
\]
Indeed when the sum is nonzero the real fractions $\Re(Y_j/\mathcal N_x)$ add to one, and clipping to $[0,1]$ leaves sum at least one. Also $\Omega(z)\le\min(1,|z|^s,(\Re z)_+^{s/2})$, the last by optimizing $\min(r^s,(\Re z)_+r^{s-2})$ over $r$.

For an edge $x,j$ delete both sites and write $C'$ for that resolvent and $b_i$ for the remaining portion of column $hA_\phi(\cdot,i)$. The effective link is $hA_\phi(x,j)+b_x^*C'b_j=hA_\phi(x,j)k$ with complex $k$. The diagonal shifts with the other site removed are $a=E+b_x^*C'b_x$, $b=E+b_j^*C'b_j$. Eliminating the second site with $u'=v_j-b$ gives
\[
 \zeta_x=a+h^2|k|^2/u',\qquad \mathcal N_x/Y_j=k+\varsigma u' .
\]
Indeed the source response from the doubly deleted graph adds a term independent of $v_j$ to $kY_j$, with $Y_j=h A_\phi(x,j)\mathcal N_j/u'$ for the new numerator. If $j=y$ that added term is zero. Zero summands need no division.

⟨1⟩2. **Scalar criterion.** Suppose $\mathfrak d\le f\le1$ and for real $a,b$ and complex $k,\varsigma$,
\[
 \int\frac{\rho(b+u')}{c_s |u'|^s}
 f(a+h^2|k|^2/u')\Omega(k+\varsigma u')\,du'\le L_h f(b).          \tag{11.2}
\]
Step 1 and conditioning on $v_j$ then transfer the weighted numerator $f(\zeta_x)|\mathcal N_x|^s$ to the sum of the next weighted numerators $f(b)|\mathcal N_j|^s$ with factor $c_sh^sL_h$. Iterate with the current site deleted each time. At $y$ the terminal weight is at most one. This bounds $\mathbb E|G_{xy}(E)|^s$ by $c_s$ times the sum over self-avoiding paths from $x$ to $y$ of $(c_s h^s L_h)^{\text{length}}$. The bound at real energies on finite restrictions will suffice.

⟨1⟩3. **Reduction of (11.2) to positive quadrature.** At $h=h_0$, use $m=13$, $U=.11$ (a scalar in this section), $\mathfrak p=MmU^{1-s}/c_s$, $\mathfrak D=2\mathfrak p U/((m+1)(1-\Lambda))$, and
\[
 e_b=e^{-b^2/2-\mathfrak D |b|},\qquad
 f(b)=\min(1,(\mathfrak d(b)-(1-\Lambda)e_b)/\Lambda).
\]
Gaussian pairing gives $\mathfrak d(b)\ge e^{-b^2/2}$ by the hyperbolic cosine, and layer cake against a symmetric decreasing Gaussian makes $\mathfrak d$ decreasing in $|b|$ from one. Thus $\mathfrak d\le f\le1$. For any nondecreasing lower bound $g(x)\le\inf_{|b|\ge x}(1-f(b))$ with $g\ge0$, let $k_0=|k|$, $u'>0$, $\delta_k=h_0^2 k_0^2/u'$, $g_1=g(\delta_k+|a|)$, $g_2=g(|\delta_k-|a||)$. If the sum of the two multipliers for $\pm u'$ loses at least $\Xi\in[0,2]$ from two, then the combined loss relative to two for $f\Omega$ is at least
\[
 W'=g_1+g_2+\Xi(1-g_1)+(\Xi-1)_+(g_1-g_2).
\]
Allocate the first unit of multiplier loss to the smaller remaining weight $1-g_1$, then the rest to $1-g_2$. This expression is increasing in each lower bound.

⟨2⟩1. With $A'=k_0^{s/2}$, $y'=|\varsigma|u'$ and $w'(y')=\min((y')^s,(y')^{s-1})$ (zero at zero), the sum of the two multipliers is at most $\min(2,\max(1,2A'))$ by concavity if both real parts are positive, and by the one-term cap otherwise. When only one contributes and $k_0\le1$, it is also at most $k_0^s+w'(y')$. This uses subadditivity below one and the derivative bound $1-s$ for the decreasing radial cap above one, including crossing toward its maximum. Thus the sum is at most $2A'+(1-A')w'(y')$ for $k_0\le1$, since this dominates both $2A'$ and $A'+w'$. For $k_0\le1/4$ and both positive use also $\min(2A',2(k_0^s+w'(y')))$ at $y'\le1$ and $w'(y')$ above one, the latter by $2k_0(y'-k_0)^{s-2}\le(y')^{s-1}$.

⟨2⟩2. Under $\rho(u')(u')^{-s}du'/c_s$ on the positive half-line it suffices to find a submeasure of the paired loss of mass at least
\[
 \mathcal L=\max(1-\Lambda,\sup_b(\mathfrak d(b)-\Lambda)/e_b)
\]
and first moment at most $(1-\Lambda)\mathfrak D$. Indeed both shifted densities are at least $\rho(u')e^{-b^2/2-|b|u'}$, so Jensen gives loss $\ge \mathcal L e_b$ and hence both branches of $\Lambda f(b)$. On $(0,U)$ the first moment condition is automatic from the bound two on the loss. For small $k_0$ the preliminary lower bound there is
$(1-A')(2\int_0^U \rho(u')(u')^{-s}du'/c_s-\mathfrak p e^{-s})$.
To verify it set $u'=Ux^m$. For $y_0=(|\varsigma|U)^{-1/m}\le1$ the integral of $w'$ in $dx$ on $[0,1]$ is $y_0/m+y_0\log(1/y_0)\le e^{-s}$, and for $y_0>1$ it is at most $1/m$ including zero slope.

⟨1⟩4. **Integer certificate.** The following specifies the calculations in exact.py and cert.py. This version uses integer and rational endpoints even for the Gaussian tables.

⟨2⟩1. Use $\pi=16\arctan(1/5)-4\arctan(1/239)$ (tangent addition), 34 alternating terms and the first omitted term. Positive rational powers are enclosed on scale $10^{33}$ by integer roots of scaled powers, verified by exponentiation. The gamma integral at $z=1/26$ uses on $[0,48]$ the integrated degree 256 Taylor polynomial for $e^{-x}$, bracketed below by subtracting the integrated next term in magnitude (Taylor remainder). Beyond it the tail is at most $48^{z-1}e^{-48}$. Exponentials $e^{-x}$ on $[0,100)$ use $(1-x/2^{112})^{2^{112}}$ and $(1+x/2^{112})^{-2^{112}}$ by the logarithm inequality, with all squarings rounded out at $10^{80}$. For $x\ge100$ use $[0,10^{-40}]$ since $2.7^{100}>10^{40}$.

For $t'=b^2/2\le72$, pairing the Gaussian and integrating the even series of $\cosh(bu')$ gives
\[
 \mathfrak d(b)=e^{-t'}\sum_{j\ge0}\frac{(1/26)_j(t')^j}{(1/2)_j j!}.
\]
The ratio of successive coefficients is $(1+26j)/(13(1+2j)(j+1))$. The program uses nested evaluation rounded up at $10^{80}$ through term 180, adding $2(t')^{181}/181!$ before the exponential by the ratio bound. For $x=|b|>12$ use the upper bound
\[
 \frac{x^{-s}}{c_s}\left[\sum_{j=0}^7
 \frac{(s)_{2j}(2j-1)!!}{(2j)!\,x^{2j}}+\frac{25\cdot15!!}{9x^{16}}\right]
 +2^{(1-s)/2}e^{-4x^2/25}.
\]
Indeed on $|v|\le4x/5$ the even binomial series has coefficients at most one. Use full Gaussian moments and a geometric tail from degree 16. Outside, enlarge the variance to two as a density majorant with factor $\sqrt2 e^{-4x^2/25}$, then use unimodality for the shifted negative moment. The grid for $|b|$ has scale $10^5$, with step 100 or 25 through 12, then factors 1.01 rounded down on the integer scale up to $10^{17}$ or higher and a final cell to infinity. Use the left-end upper bound on $\mathfrak d$, right-end lower bound on $e_b$ (zero at infinity), and take running minima backwards for $g$. For $\mathcal L$ use half the grid step until $\mathfrak d\le\Lambda$. All final grid lower and upper values are rounded out one extra unit at scale $10^9$.

⟨2⟩2. Use cells of width $1/N_0$ in $x$ for $u'=Ux^m$ up through the first endpoint reaching $.55$ in $u'$, checked below $.70$. Gaussian weights are lowered at right endpoints. Cover $k_0$ on scale $10^6$ and the shift by the breakpoint $x_0$ defined by $|a|=(k_0 h_0)^2/(U x_0^m)$ on scale $128 N_0$, including an infinite last cell. The two distances in step 3 scale by the same $k_0^2$, so lower this common factor first. For the difference use the distance of the two outward intervals for the remaining poles. Saturation at $10^{15}$ in shift units only contracts the difference and lowers the sum. The cell ending at one covers all larger $k_0$ by monotonicity of the distances and zero required multiplier loss. At zero use the preliminary bound. When the slope subdivision is needed, cover $y_0$ on scale $N_0$, bounding $w'$ from above by the minimum of one, the upper increasing power and upper reciprocal branch. A cell meeting $y'=1$ may use the small-argument two-positive bound, which also dominates the large-argument estimate there with upper cap one. Both children of any required subdivision must pass. Premature failures can only trigger more subdivision or rejection.

⟨2⟩3. The lower sum first tests the core $x\le1$. If necessary include cell contributions in increasing order up to the first reaching the required mass after downward rounding per cell. Charge their entire upper first moments using the upper $u'$ endpoints, requiring the resulting sum below the lower budget. Such a discrete selection gives a continuous submeasure by thinning each cell to its guaranteed mass. Interpolation products in $W'$ fit within $3\cdot10^{18}$, pole sums within $2\cdot10^{15}$. Dot products use nonnegative terms and twice the total weight times $10^9$ is checked below $2^{63}$, also sufficient for the moment since $u'<.70$. Scalar powers and subdivision indices use unbounded integers.


The required upper and verified lower losses (billionths) are respectively $666432782,666434539$ on $[0,1/4]$ with $N_0=1024$, grid step 100, and $666423495,666423495$ on $[1/4,\infty)$ with $N_0=32768$, step 25. Equality suffices for the outward integers. The two covers have 375 and 6023 leaves.

⟨1⟩5. For $r'=h/h_0\le1$ substitute $u'=(r')^2 v'$ on the certified loss, absorbing the factor into the slope. The Gaussian lower bound improves to at least the one in step 3 at $v'$, and the power Jacobian gives $(r')^{2(1-s)}$. Interpolate the certified retained weight with $\mathfrak d\le f$ to get $L_h$. For $r'\ge1$ compare the given $|a|$ to $|a|/(r')^2$ at reference hopping. Both absolute distances increase by the factor $(r')^2$, so the same submeasure works. The derivative sign below $h_0$ is that of $s-(2-s)(1-\Lambda)(r')^{2(1-s)}>0$. Above $h_0$ the product increases too, and exact.py checks $2.683139\,c_s\Lambda/(11.249903)^s<.999999945852$ by the scalar enclosures of step 4.

⟨1⟩6. **From paths to probabilities.** The checked node z-walk, inequality (1), bounds the number at length $n$ by $4\cdot3^{54}(2.683139)^n$. It counts walks in the ambient square lattice. After translation of the starting vertex this count includes every allowed walk of the patch. It needs no statistical translation symmetry and uses no hopping signs. Its geometric sum gives $S_*$ and the tail $S_*\nu^d$. For a fixed launch $y$ put $w=G^{(y)}b_y$ at real energy with the column $b_y$ of $h A_\phi$ off $y$. Then
\[
 \sum_{|x-y|_\infty\ge d}\mathbb E|w_x|^s
 \le L_h^{-1} S_*\nu^d.
\]
Use subadditivity over the first hop and step 2 on the deleted graph. Prepending that hop gives a self-avoiding walk with its first factor missing $L_h$.

For a finite patch, condition on the exterior of $y$ and restrict energies to $[-K',K']$. Visible atoms avoid the finite complementary spectrum by conditional spectral averaging with cap $M$ in these units. There the ratio of projection column to diagonal at $x\ne y$ is $w_x(E)$ by the resolvent formula. Write $p_E$ for the atomic weight at $y$. The modulus of the evolved restricted amplitude is at most $\sum p_E|w_x|$. Its square is at most $\sum p_E|w_x|^s$, by Hölder interpolation with $\sum p_E|w_x|^2\le1$ and $\sum p_E|w_x|^s\le1$. Thus conditional spectral averaging and the displayed bound give mean exterior squared norm at most $2K'M L_h^{-1}S_*\nu^d$, uniformly even with the supremum taken inside the average.

The mean spectral weight outside this energy interval is at most $2e^{-(K'-4h)^2/2}$ when $K'\ge4h$. Indeed for the diagonal heat kernel of $e^{v'\widetilde H}$ take absolute values of hopping terms. At fixed simplex fractions the Gaussian exponential average is $\le e^{(v')^2/2}$ since the fractions sum to one. The hopping sum is at most $e^{4h|v'|}$. Chernoff with both signs proves the claim. Use twice the two squared norm bounds with $K'=4h+\sqrt{2d|\log\nu|}$, and $\sqrt{2y'}e^{-y'/2}\le1$ for $y'\ge0$. This gives the first inequality of (11.1). Strong convergence at fixed times passes it to the infinite domains. To keep the supremum inside expectation, first use any finite list of times, then exhaust rational times and use norm continuity of the wave. Take time averages and exhaust the square to get full atomic mass by 1A. Intersect over sites.

⟨1⟩7. The root mean square of each entry of $[X,U]$ is bounded by $n\sqrt{U_*}r^n$ at sup distance $n$. Minkowski in disorder followed by the row and column bound on this numerical matrix bounds its action from deterministic unit vectors to mean-square norm by $8\sqrt{U_*}\sum_{n\ge1}n^2r^n$, since each shell has at most $8n$ sites. Pair with the evolved vector and use mixtures to get the second inequality of (11.1). This rules out transport in the sense of unbounded first displacement or a positive limiting probability beyond diverging cuts from a fixed localized packet (approximate it by finite launches). It gives no monotonicity of transport in disorder. At one third the two explicit mechanisms leave $.206<\lambda<11.249903$ undecided here.


## 12. Comparison with the bulk and the ordered time average

**12A. PROVED using the published Elgart–Graf–Schenker theorem (EGS).** The integer (9.1) equals the bulk Chern marker in the convention
\[
 2\pi i\sum_{x,y}(x_1y_2-x_2y_1)
       \mathbb E[P'(o,x)P'(x,y)P'(y,o)],\qquad
 P'=\mathsf P_{(-\infty,E)}(K),\quad E\in I.
\]
It equals $-2\pi$ times each EGS conductance with their switching orientation. There is also a direct ordered-current reconstruction from the pair of channel data and explicit Gaussian cross terms below. This comparison is not used to prove the packet theorem.

⟨1⟩1. **EGS hypotheses.** The short-range sum (1.1) at exponent $w/2$ is at most $4(e^{w/2}-1)$, with the unbounded diagonal multiplied by zero. The coupling defect (1.6) for the open restriction has bound $e^{w/2}$. For any fixed bulk energy cut in $\overline I$,
\[
 \mathbb E|P'(x,y)|\le(B_0+4)e^{-w|x-y|_1}.
\]
Indeed the symmetric integral of $G(E+i\eta)$ in $\eta$ tends strongly to $\pi(1-2P')$ by scalar integration and the absence of a fixed atom. For heights to one use $|\eta|^{s-1}\mathbb E|G_{xy}|^s$ from 3A. At larger heights subtract the diagonal resolvent of $\lambda V$. The folded weight of exponent $.1$ changes hopping by at most $4(e^{.1}-1)<1/2$, so the weighted resolvent difference has norm at most $8e^{.1}/|\eta|^2$ by the resolvent identity. Integrate off the diagonal using $1/(\pi s)<1$ and $8e^{.1}/\pi<4$. The diagonal is bounded by one. In the clean case the low-height estimate follows from the same conjugation since $\Delta-\epsilon>.13$ using exponent $.01$ in this low-height clean estimate (or the clipped bound in 3A with zero potential). For the EGS Borel envelope use the moduli of the projection below the lower endpoint, the complementary projection above the upper endpoint, and $Z$ from (3.6). Its mean is bounded by $(2B_0+9+C_0)e^{-w|x-y|_1}$. Thus its sum with weights $(1+|x|_1)^{-4}e^{w|x-y|_1/2}$ is finite almost surely by Tonelli. This is (1.2) with the supremum even inside the sum. Condition (1.3) is 3B step 3 or the empty clean interval. Take a smooth decreasing switch with derivative $-f^2/\int f^2$ for (1.8).

⟨1⟩2. **Bulk identification.** Let $\Lambda_i=\mathbf1_{x_i<0}$. EGS (1.4) is $-i\operatorname{Tr} P'[[P',\Lambda_1],[P',\Lambda_2]]$. The trace is unchanged by integer shifts of either switch. Indeed the change of one switch is a finite-width strip. Truncate it along the strip to finite rank. For commuting diagonals $C',D'$ with $C'$ finite rank, compression between $P'$ on both sides gives the commutator of $P'C'P'$ and $P'D'P'$, of trace zero. The truncation passes to the limit absolutely. To check this for both the original and changed expressions, expand the three factors in sites as rank-one terms. With successive offsets $u',v',w'$ each product of three entries has mean modulus $\le (B_0+4)e^{-w(|u'|_1+|v'|_1+|w'|_1)/3}$ by Hölder. A switch difference on a link requires the corresponding coordinate of the initial point within $1+|u'|_1+|v'|_1+|w'|_1$ of its cut. For a truncated strip term one endpoint must have that coordinate in the strip, so enlarge this bound by its width and offset. The two directions bound both coordinates. This proves summability even before taking the trace. Ergodicity makes the result deterministic. Taking expectation and shifting the first site to zero, the product of the switch differences sums over its translates to $(x_1-y_1)y_2$, minus the exchanged product for the commutator. This gives exactly the displayed marker after multiplying the conductance by $-2\pi$.

⟨2⟩1. The deterministic trace equals the clean one by conditioning exactly as in 4A step 4. In fact the last absolute estimate is uniform under the rare conditioning by step 1, each finite product converges by absence of spectrum at the cut for the limiting bounded comparison, and then the bounded comparison tends to the clean operator. For the latter uniform estimate use the folded resolvent at exponent $.01$ (gap distance $\ge\Delta-\max(\epsilon+\lambda_*/2)>.118$ over the rows of 3A, change $\le4(e^{.01}-1)<.041$), which bounds low-height weighted norms by thirteen. Thus no general homotopy or Fredholm assertion is needed. By EGS Theorem 1 and Remark 1(iii) in the clean gap the conductance equals (1.7), which here is $-\operatorname{Tr}J_{-1}^{\,0}(f)/\int f^2$ since $\Lambda_1=1-\chi_{-1}$. The unsplit clean trace converges by the bound on $b_{f^2}$ in 9A. Theorem 1 applies also to the disordered case by step 1. This proves the claimed identification, including the sign.

⟨1⟩3. **Direct time-average version.** In wall coordinates use $C_a=\mathbf1_{0\le Y<a}$, $B=i[K_+,\chi_{-1}]$, $g=f^2$, and write $\{B,D'\}=BD'+D'B$. EGS (1.15), after translating the edge at $-a$ to zero, gives the ordered prescription
\[
 \frac{\pi}{\int g}\,
 \frac1L\int_0^L \operatorname{Tr}
       g(K_+)\{B,U_+(u)^*C_aU_+(u)\}\,du.                            \tag{12.1}
\]
With the wall displaced through **one bulk sample** as in EGS, take $a\to\infty$ at fixed $L$ and then $L\to\infty$. The iterated limit is (9.1) almost surely. With fixed wall and disorder expectation this is also true in the following bounded-test sense. Apply any bounded continuous scalar test to (12.1) before taking expectation. The law for each $a,L$ is the translated EGS law, so bounded convergence twice gives the test on the integer. One need not assume uniform integrability as $a\to\infty$. Alternatively for the **mean** at fixed $a,L$ use the reconstruction in the next step. To obtain the ordered limit directly from those means one can use the uniform bound in step 5.

⟨1⟩4. **Shared disorder in (12.1).** At finite $a,L$ the product $B U_+^*C_a U_+$ is trace class. Sum the crossing links, bounding a row norm by
$b_n=\min(1,e^{4eL-(n-a)_+})$ at height $n$, by 1A, with the adjoint for reverse order. Thus truncating $B$ to heights $n\le H'$ costs at most $4\|g\|_\infty\sum_{n>H'} b_n$ in the unnormalized integrand. For that truncation, using independent copies for $g$ and the evolved detector gives the measurable term
\[
 \operatorname{Tr}\!\left[(\mathbb E g(K_+))\{B^{H'},(\Phi_{u/J}^+)^*(C_a)\}\right].
\]
Obtain the first factor by 9A. Add the following deterministic correction. Fourier expand $g$ and use the interaction walk expansion on the three propagators in order, including their two signs of time. For each trace term with diagonal phase vectors $l$ on the Fourier leg and $l'$ on the two detector legs combined, in actual signed $J$-time units, multiply the hopping and simplex coefficient by
\[
 e^{-\lambda^2\|l+l'\|^2/2}
      -e^{-\lambda^2(\|l\|^2+\|l'\|^2)/2}.
\]
This is exactly joint expectation minus the independent product, by Gaussian integration. All hopping entries and the variance can themselves be obtained from 9A. Restrict Fourier time to $[-b',b']$ first, at correction error at most $8(H'+1)\int_{|r|>b'}|\widehat g(r)|dr$ by unitarity. With that restriction, terms of combined hopping degree $>N$ cost at most $8(H'+1)\|\widehat g\|_1{\cal R}_{N+1}(b'+2L)$, by the three simplex sums and starting each closed path at a crossing endpoint. A patch containing the radius $N$ neighbourhood of the retained links gives exactly all those coefficients through $N$. The independent term admits the same truncations with half the error bounds and a single Gaussian factor. This is one way of using only coherent channel data plus known-model corrections. Omitting the correction would multiply expectations at two occurrences of the **same** potential.

⟨1⟩5. For clarity about the mean limit, subtract inside (12.1) the time-independent detector $C_a$. The difference of detectors is the integral up to $u$ of $U_+^*i[K_+,C_a]U_+$, where the vertical cut has norm one for $a\ge1$. On a column at height $n$ its norm is bounded by $L\min(1,e^{4eL-\operatorname{dist}(n,\{a-1,a\})})$. Thus the difference in the integrand is bounded by $4\|g\|_\infty L\sum_{j'\in\mathbb Z}\min(1,e^{4eL+1-|j'|})$, uniformly in $a$. For the static part subtract the bulk $g(K)$ at each included crossing, at cost $\le4\sum_{n\ge0}b_g(n)$ by 4A. The residual bulk segment has a bound uniform in $a$ in $L^2$ of the disorder. Indeed decompose $g(K)$ into its atoms in $I$. For each eigenvector the net current through the whole vertical cut vanishes, by taking the bounded switch commutator expectation. To sum the segment, assign the fraction $\sum_{z:0\le z_2<a}|\psi_E(z)|^2$ of each such zero to it. The resulting formula weights the contribution at height $n$ and site $z$ by the difference of the two strip indicators. In absolute value the sum over eigenvectors of the link mark times $|\psi_E(z)|^2$ is bounded by $Z(x_n,z)$, $x_n=(-1,n)$, since $|\psi_E(z)|$ and the remaining link endpoint amplitude are at most one. For each displacement $z-x_n=v'$ the number of differing heights is $\le2|v'_2|$. Hence the unnormalized static bulk contribution has $L^2$ norm at most
$8\|g\|_\infty\sqrt{C_0}\sum_{v'} |v'_2|e^{-w|v'|_1/2}$,
using $Z^2\le Z$. The subtraction is legitimate first for a finite set of atoms, then by the absolute estimate and convergence of the original finite segment. This proves uniform integrability in $a$ at each fixed $L$.

For the other limit use the expression after $a\to\infty$. In the detector difference just considered the vertical cut is now the bulk cut in the original coordinates. At any fixed $L$ the term with $g(K_+)$ and this difference converges there to its full-plane counterpart by strong convergence translated back to the original sample, with the summable height bound above. In the latter replace $U^* C U-C$, $C=\mathbf1_{Y<0}$, on the **bulk** by its atomic matrix elements in the trace against $g(K)B$ and $Bg(K)$. For the order $\operatorname{Tr}g(K)B(U^* C U-C)$, a link at height $n$ has source on an atomic vector and its amplitude on that vector can be estimated after subtracting the scalar $C(x_n)$ from $C$ in both terms. Specifically
$\|(U^* C U-C)\psi_E\|\le2\|(C-C(x_n))\psi_E\|$.
For the other order take the adjoint. For an endpoint $x$ of a crossing at $n$,
\[
 \sum_E |\psi_E(x)|\,\|(C-C(x))\psi_E\|
 \le\sum_{z:C(z)\ne C(x)} Z(x,z) .
\]
This gives a time-independent integrable dominating variable for the entire bulk difference, with expectation at most $8\|g\|_\infty C_0\sum_{v'}|v'_2|e^{-w|v'|_1}$, by summing both orientations and orders. The static part already has a limit by EGS Theorem 1, (1.12), and the previous $L^2$ estimate survives by Fatou. Thus the limits in $a$ are uniformly integrable also as $L\to\infty$. This proves convergence of the iterated **means** of (12.1) to (9.1). No rate in the EGS order is inferred. Formula (9.5) gives a different finite approximation with a rate.


## 13. Small flux and the first gap

**13A. PROVED.** Here is an explicit small-field result, in a different regime from the fixed-disorder time limit. Let $\theta=2\pi\alpha$, $0<\theta\le10^{-40}$. The first two clean bulk oscillator energies in units $K_0+4$ lie within $10^{12}\theta^2$ of spectrum at $\theta,3\theta$, and $[1.01\theta,2.95\theta]$ is free of bulk spectrum. In the horizontal gauge a clean edge branch at
$k'=\theta-\kappa\sqrt\theta$, $.249\le\kappa\le.251$, has energy in
$-4+[2.40,2.56]\theta$ and
\[
             .8\sqrt\theta\le dE/dk'\le3.2\sqrt\theta .
\]
For an explicit packet on this branch the clean displacement is between $.8\sqrt\theta\,u$ and $3.2\sqrt\theta\,u$ for every $u\ge0$. At $0<\lambda\le\theta^{5/4}/10$, $0\le u\le1/\theta$ the averaged displacement is between $.78\sqrt\theta\,u$ and $3.22\sqrt\theta\,u$. The mean probability at $Y+1\le 10/\sqrt\theta$ exceeds $.9$ and that at $Y+1\le .1/\sqrt\theta$ is below $.34$ in that time range. This gives bounds on a quantile width and on speed, in the first skipping branch. It does not assert circular classical trajectories or extend the all-time disordered theorem of §6 to small fields.

⟨1⟩1. **Lattice Landau estimate.** Let $U_1,U_2$ be the forward magnetic shifts with $U_1U_2=e^{-i\theta}U_2U_1$. Put $C_j=(U_j+U_j^*)/2$, $B_j=(U_j-U_j^*)/(2i)$, $L_j=2-2C_j$, $\mathcal L=L_1+L_2=4+K_0$, $D'=B_1+iB_2$. For normalized approximate eigenvectors $g$ of $\mathcal L$ at energy $e'\in[0,3\theta]$, eventually $\|\mathcal Lg\|\le4\theta$. Commuting $1-U_1$ through $L_2$ in $\Re\langle L_1g,L_2g\rangle$ leaves a nonnegative form and error at most $2\theta\|(1-U_1)g\|$. Thus
$\sum\|L_jg\|^2\le16\theta^2+8\theta^{3/2}\le9\theta^{3/2}$.
For $a,b=\pm1$ expand the commutator of $U_1^a,U_2^b$ by the scalar $e^{-iab\theta}-1$, with linearization error at most $\theta^2/2$. This gives
\[
 \|[B_1,B_2]-i\theta C_2C_1\|\le\theta^2/2,\quad
 \|[L_1,B_2]-2i\theta C_2B_1\|,\
 \|[L_2,B_1]+2i\theta C_1B_2\|\le\theta^2 .
\]
The last formula uses reversed order of the shifts. Use $B_j^2=L_j-L_j^2/4$, $\|(1-C_2C_1)g\|\le3\theta^{3/4}$, and commute $1-C_j$ past $B_{3-j}$ at cost $\le\theta$ to obtain
\[
 \left|\|D'g\|^2-\langle g,\mathcal Lg\rangle+\theta\right|\le10\theta^{3/2},
 \qquad
 \|([\mathcal L,D']+2\theta D')g\|\le14\theta^{7/4}.
\]
In particular $\mathcal L\ge .999\theta$ since it is nonnegative and every spectral point has approximate eigenvectors. On the alleged interval of exclusion $\liminf\|D'g\|\ge.09\sqrt\theta$. Acting by $\mathcal L-(e'-2\theta)$ on $D'g$ costs at least $.049\theta\|D'g\|$, whereas the commutator bound and vanishing residual give limsup at most $14\theta^{7/4}$. This is impossible.

⟨1⟩2. **Oscillator trials with error bounds.** Write $l=\sqrt\theta$ and $z=l(y+1)$ for row $y$. At the stated momentum the fibre of $(4+K_0)/\theta$ is minus the second difference with spacing $l$ plus $(2-2\cos(l(z-\kappa)))/l^2$. The deleted row imposes zero at $z=0$. On $z>0$ take $G_0(z)=z e^{-a z^2/2}$, $a=.9$. On the whole line at $\kappa=0$ take $a=1$ and both $e^{-z^2/2},z e^{-z^2/2}$. Normalize the samples in each case. The continuum expression $-\partial_z^2+(z-\kappa)^2$ gives the multipliers $1,3$ on the two full-line trials, and on the half-line trial gives
\[
            3a+\kappa^2+(1-a^2)z^2-2\kappa z .
\]
The difference from these multipliers on the normalized samples is bounded in norm by $10^{12}\theta$.

⟨2⟩1. Details of the deliberately loose discretization constants follow. For $0\le m\le 10$, a sum with weight $l$ of $|z|^m e^{-a z^2}$ differs from its integral by at most $10^6l$, by summing variations on each cell (at most four times the maximum, which for $m>0$ is $(m/(2ae))^{m/2}$). The same bound holds for $e^{-.4 z^2}$ with $0\le m\le10$, using $(10/(.8e))^5<10^4$. On the half-line use right endpoints. On both geometries the squared normalization in this convention exceeds $.4$, from the Gaussian integrals. The cosine error is $\le l^2|z-\kappa|^4/12$. The difference error is at most $l^2/12$ times the maximum fourth derivative on $[z-l,z+l]$ by two Taylor formulas. For the two shapes this maximum is at most $10^4(1+|z|^5)e^{-.2z^2}$, by differentiating (polynomials $a^4z^4-6a^3z^2+3a^2$ and $a^4z^5-10a^3z^3+15a^2z$), using $(z+h')^2\ge z^2/2-(h')^2$ for $|h'|\le l$. The column error is therefore dominated before normalization by $10^4l^2(1+|z|^5)e^{-.2z^2}$. Its claimed norm bound follows by the preceding variation estimate and $\int_{\mathbb R}(1+z^{10})e^{-.4z^2}dz=\sqrt{\pi/.4}(1+945/.8^5)<10^5$. This proves the full-line assertions by the spectral theorem. The full-line fibre spectra belong to the plane spectrum by norm continuity in momentum and testing an approximate vector on a short momentum interval.

⟨2⟩2. Let $m_j$ be the continuum moments with density proportional to $z^2 e^{-az^2}$ on the positive half-line. Then $m_1=2/\sqrt{\pi a}$, $m_2=3/(2a)$, $m_3=2m_1/a$, $m_4=15/(4a^2)$ by integration by parts. With $A'=1-a^2$, $c'=3a+1/16-2.48$ one has
\[
 (c')^2+((1/4)+2c'A')m_2+(A')^2m_4-c'm_1-A'm_3<.067^2
\]
using $3.14159<\pi<3.14160$. This is the squared residual at $\kappa=1/4$ before discretization. The variation bounds above change each of these first four moments by less than $10^{-10}$. Moving $\kappa$ by $.001$ adds at most $.001(2\sqrt{1.68}+.501)$ in norm. Including discretization gives residual below $.071$ at $2.48$. On this trial the expectation of the scaled current $2\sin(l(z-\kappa))/l$ is above $1.86$ by $|\sin r-r|\le |r|^3/6$, $m_1>1.18940$ and the fourth moment bound.

⟨1⟩3. **A true wall mode.** In a bulk gap, deleting the site $y=-1$ from the full-line fibre can give at most one spectral point in that gap, a simple eigenvalue. Indeed the scalar resolvent at that site is strictly increasing with derivative the squared column norm. Where it is nonzero subtract the appropriate multiple of the resolvent column from the solution for an extended forcing to enforce zero at that site. This gives a bounded inverse of the deletion. At a zero the column itself gives an eigenvector, and every eigenvector arises that way since its extension solves the original equation with a source only at the deleted site. The deletion is the direct sum of two half-lines. By the residual estimate there must be such an eigenvalue on our half within $.071$ of $2.48$ in scaled units. The trial's component off that eigenspace has norm at most $.071/.47$ by step 1. Its distance to the normalized eigenvector, with positive overlap, is thus at most $\sqrt{2-2\sqrt{1-(.071/.47)^2}}<.153$.

The velocity operator in this fibre is multiplication by $2\sin(l(z-\kappa))$. Its square is bounded by four times $4+K_{0,+}(k')$ since the transverse difference is positive. Both vectors therefore have velocity norm at most $3.2l$. Their velocity expectations differ by at most $.153\cdot6.4l$. Differentiating the simple eigenvalue gives the desired bound, since $1.86-.153\cdot6.4>.8$. For differentiability take the spectral projection by a local circle of radius $.1\theta$ about this eigenvalue (separated by the gap estimates) and normalize its action on the fixed trial. The local choices agree by the positive overlap convention.

⟨1⟩4. **Widths and transport.** The norm on $z>10$ is at most $\sqrt{1.68}/10+.153<.29$ by the trial second moment. Each squared coordinate of the normalized eigenvector is bounded by twice its difference norm by telescoping squared amplitudes from the wall and Cauchy–Schwarz. This is at most $3.2l$ by the energy bound, hence the mass at $0<z\le.1$ is at most $.32$. Multiply these eigenvectors by the normalized Fourier envelope proportional to $(1-((\kappa-.25)/.001)^2)_+$ on the indicated arc, zero elsewhere, with normalization the reciprocal square root of its squared integral in $dk'/(2\pi)$. It has a square-integrable first derivative in momentum after extension by zero, giving a finite horizontal moment. Undo the horizontal gauge. Plancherel integrates the width bounds at every clean time, and the velocity expectation is the fixed weighted average of the eigenvalue derivatives. Use 10A step 1 for the disordered wave. In the specified range the displacement error is at most $\sqrt\theta\,u/75$ and a population error at most $.02\sqrt\theta$. Reflection reverses motion for the reflected packet at negative field. Thus the vanishing clean gap scale, the width proportional to $\theta^{-1/2}$ and a speed proportional to $J\sqrt\theta$ here are joint-limit statements with explicit time and disorder restrictions.


## 14. Instantaneous channel limit, including energies outside the gaps

**14A. PROVED.** At every flux and every positive coupling on the half-plane or plane, $\Phi_t$ converges against compact tests on trace-class inputs to $\Phi_\infty$ of 1A as $|t|\to\infty$. The limit is a trace-nonincreasing entanglement-breaking operation. For a positive unit input the convergence holds in trace norm exactly when the limiting trace is one. The argument below replaces a quantitative two-solution estimate by algebraic independence in the limiting marked law. It needs no assertion about localization outside $I$.

⟨1⟩1. **Marked compactness.** Use $\sigma$ units for this proof, with $\mu_a,\omega_{xy}$ denoting spectral measures in those units. In increasing open squares intersected with the geometry choose, given the potentials, two independent eigenvectors $u_j,u_l$ with weights $m_j(a)=|u_j(a)|^2,m_l(b)=|u_l(b)|^2$ at two fixed sites $a,b$. The finite eigenvalues are simple almost surely by the nonzero discriminant polynomial at widely separated diagonals. Retain the energies $E,E'$ and arrays $r=u_j/u_j(a),r'=u_l/u_l(b)$ extended by zero. The potential retains its iid law. The marked second moments of each coordinate are at most one by completeness, and of each energy at most $1+4h^2$ by the site spectral theorem. Thus the joint laws have weakly convergent subsequences on the countable product, by tightness (choose coordinate cutoffs with summable probabilities of violation). In any limit the two arrays solve the infinite eigenvalue equations pointwise, since each fixed row equation holds eventually and is closed. Their roots are one. No square summability is assumed. The energy marginal is $\mathbb E(\mu_a\otimes\mu_b)$ in these units. To see this, take the weak limit of the two scalar spectral measures in each sample. Tightness and tensor approximation on compact rectangles give weak convergence of their product, so bounded convergence applies.

⟨1⟩2. **No zero coordinates in either limiting array.** We justify this point separately. Around a shortest path from $a$ to any fixed target take a finite set $S'$ containing the path and all its neighbours in the geometry, of size $m$. Eliminate the exterior of $S'$ at $E$ in the finite problem. Poles are absent in the marked law by conditioning on the exterior of $a$ and 1A, since the mark at $a$ integrates its site spectral measure. Let $\Sigma(E)$ be the resulting self-energy on $S'$, zero on path rows and columns. For fixed outside variables the energy length where $\|\Sigma(E)\|>b'$ is at most $32m^4h^2/b'$.

⟨2⟩1. Indeed some entry has modulus above $b'/m$. Test the Hermitian matrix on coordinate vectors and normalized pair sums and differences with phases one and $i$ (at most $2m^2$ tests). Some scalar form has modulus $>b'/(2m)$. Each is a sum $\sum_i c_i/(e_i-E)$ with positive residues after discarding zeros and merging coincident poles, of total residue at most $4mh^2$ by the sum of squared cut-column norms. Its absolute superlevel length at $d'>0$ is $2\sum_i c_i/d'$. To see this solve at $d'$ and $-d'$ by strict increase between poles. The positive-level roots lie one to the left of each pole and have sum $\sum_i e_i-\sum_i c_i/d'$ after clearing denominators and comparing the top two coefficients. The negative-level roots lie one to the right with opposite shift. The two length sums prove the formula. This proves the claimed bound by the union estimate.

⟨2⟩2. By conditional spectral averaging the marked law of $(E,\Sigma(E),(v_x)_{x\in S'\setminus\{a\}})$ is dominated by
\[
 M\,dE\ \mathbb P_{\rm outside}(\Sigma(E)\in d\Sigma)
      \prod_{x\in S'\setminus\{a\}}\rho(v_x)\,dv_x .
\]
This follows because all indicated variables other than $E$ are fixed functions of $E$ and the nonroot disorder. The preceding length bound gives tightness of $\Sigma$ under the mark. It also gives tightness of the dominating laws after a continuous compact energy cutoff, with the remaining Gaussian factors independent. Extract a further subsequence retaining $\Sigma$ and those dominating measures. Domination passes on nonnegative continuous tests, and the product form in the internal Gaussians is preserved by weak convergence. Use cutoffs one on successive bounded intervals and exhaust. The limiting nonroot equations on $S'$ with $r_a=1$ are closed polynomial identities given $\Sigma,E$. The matrix determinant in the remaining potentials has full product coefficient one. Cramer's numerator for the target has a coefficient of modulus $h^{|x-a|_1}$ on the product outside the chosen path. Indeed selecting those diagonal entries leaves a chordless path with no self-energy on it, and its sole traversal from root to the replaced column is forced. Thus neither polynomial vanishes with positive probability by the product domination (for a complex polynomial use a nonzero real or imaginary part). This proves the claim for that target in the original subsequential limit. Repeat with the second root and intersect over sites.

⟨1⟩3. **A finite algebraic obstruction.** When $E\ne E'$ the two squared-modulus arrays cannot be proportional almost surely. Otherwise rescale the second solution by a constant so that all intensities agree. Work in a rectangle of 82 columns numbered $0,\ldots,81$ and 400 consecutive rows in the interior, in the original gauge. The field of rational functions generated over the rationals by $h$, $\cos\phi$ and $\sin\phi$ is countable. Almost surely all the site potentials in this rectangle are algebraically independent over it, by their joint density and countability of nonzero polynomials. Enlarge the base field by the two energies and the real and imaginary initial values of both solutions on the first two columns, at most $8\cdot400+2=3202$ real generators, already allowing the rescaling.

⟨2⟩1. Propagate by the row equation
\[
 r_{i+1,y}=h^{-1}(v_{i,y}-E)r_{i,y}-r_{i-1,y}
                 -\sum_{y'\sim y}^{\rm vert} A_\phi((i,y),(i,y'))r_{i,y'} .
\]
Discard one row at each transverse end per step. At each pair of columns $i,i+1$, $i=1,3,\ldots,79$, choose 100 pairwise nonadjacent rows surviving through $i+2$, possible since at least 240 remain. Adjoin all untested potentials of the pair first, having already adjoined previous columns. For a tested row write $v=v_{i,y}, w'=v_{i+1,y}$. The first two outputs are
$r_1'=vr_{i,y}/h+c'$, $r_2'=(w'-E)r_1'/h+d'$
where the constants are in the field already obtained (real and imaginary parts), because neighbouring first outputs use untested rows. Use the same formulas for the other solution. The difference of squared second outputs minus $(w')^2/h^2$ times the difference of squared first outputs vanishes. It is a nonzero polynomial in $v,w'$ over that field since the coefficient of $v^2 w'$ is $-2(E-E')|r_{i,y}|^2/h^4\ne0$. Thus adjoining each pair adds at most one to transcendence degree, even if $v$ was already algebraic. Adjoin the unused columns as well. If the rectangle has $n'$ sites the total transcendence degree is at most $n'+3202-40\cdot100<n'$, contradicting independence. This use of algebraic independence is about the existence of solutions on one finite rectangle inside a limiting infinite system. None of the conditioning in step 2 is needed in this count.

⟨1⟩4. **Off-diagonal energy density.** In the marked finite law the absolute Jacobian of two eigenvalues with respect to two potentials $v_x,v_y$ is
\[
 m_j(a)m_l(b)\,
 \left||r_x|^2|r'_y|^2-|r_y|^2|r'_x|^2\right|
\]
by differentiation of simple eigenvalues. On the open set where the last factor exceeds $c'>0$ the joint energy measure therefore costs at most $2M^2/c'$ times planar Lebesgue measure. Indeed conditional on other potentials the two determinant equations for prescribed energies are bilinear in the two free variables. Eliminating the second variable gives degree at most two in the first. On a regular solution some coefficient of the second variable is nonzero and fixes it uniquely. If the resultant were identically zero near such a point it would give a curve of solutions by substitution, contradicting regularity. At simple eigenvalues regularity is equivalent by implicit differentiation. This counts all ordered indices, since the simple prescribed roots determine the indices. Use change of variables on countably many local charts disjointified to avoid duplication. On every open energy set the estimate passes to the limit by the open-set inequality on the full marked space. Cover Lebesgue null sets by open sets of arbitrarily small area and take the countable union over $x,y$ and $c'=1/n$. By step 3 this covers all off-diagonal pairs up to a null event. Thus even the **joint** mixed site measure is absolutely continuous off the energy diagonal. Its pushforward by $E-E'$ is absolutely continuous off zero by Fubini.

⟨1⟩5. For two cross spectral measures the absolute product is bounded by the arithmetic mean of the four positive products obtained by choosing a diagonal endpoint on each copy. Use the sum of the four site measures as reference and apply positivity of the matrix densities (test on a countable dense family) and the two-by-two determinant inequality. Thus the averaged cross gap measure has an integrable density off zero. Riemann–Lebesgue and 1A prove the instantaneous compact-test assertion. For finite patches the same Jacobian argument works directly unless two eigenvectors have identical squared moduli. That event has measure zero. Indeed if it had positive measure on an open connected chart of simple roots, the zero-set property of real analytic functions applied to the gradient would force a constant analytic gap there. A fixed nonzero gap cannot occur on an open set because the resultant of the characteristic polynomial and its shift by that gap is a nonzero polynomial (choose far-separated diagonals). This also gives the finite-patch limit.

By 3B step 3 all atoms are simple. Pinching on one sample therefore gives a sum of rank-one preparations, which on an extended positive input are products with positive reference blocks of summable trace. Integration preserves the closed separable cone and gives the asserted operation. If the limiting trace is one on a state, compress the output to a finite set carrying all but $\epsilon'$ of that trace. The finite blocks converge, and on a positive trace-one matrix the trace norm of each off-block is at most the square root of the complementary trace by factoring through its positive square root. Let $\epsilon'\downarrow0$. The converse follows by testing the trace. In particular at the weak-disorder wall we get compact-test convergence with missing mass, and in §11 trace-norm convergence on every input.


## 15. Rung 4. A finite periodic test for the bulk upper tail

**15A. PROVED implication, CONDITIONAL application.** Work in $\sigma$ units at the benchmark, $h=5$. On the periodic square $[-3n,3n-1]^2$ of side $6n$ (the gauge is periodic), remove the origin and form
$w_n(E)=(\widetilde H_n^{(o)}-E)^{-1}b_o$ with $b_o$ the column of $h A_\phi$ off the root. Put $K_n=20+\sqrt{2\log n}$. The **missing estimate** is that for some $C,b>0$ and all dyadic $n\ge8$,
\[
 \int_{-K_n}^{K_n}\mathbb P\!\left\{\max_{|x|_\infty\ge n}|w_n(E)_x|>n^{-14}\right\}\,dE
                       \le Cn^{-b}.                                \tag{15.1}
\]
If so, the bulk is pure point and, with $p=\min(1,b)$ and $n$ the largest dyadic at most $R+1$, $R\ge7$,
\[
 P_R(\infty)\le17n^{-6}+\frac{MC+10000}{1-2^{-p}}n^{-p}.
\]

⟨1⟩1. Embed the periodic solution by zero in a much larger finite open square with common potentials. At fixed real $E$ the true root-deleted solution differs by the full deleted Green matrix applied to the residual. On the good periodic event this residual is the sum of at most $48n$ site terms of modulus at most $5n^{-14}$, from $24n$ directed wrap bonds removed and $24n$ outgoing bonds added. For every fixed Green entry the probability of exceeding $n^6$ is at most $3n^{-6}$. For two distinct sites condition on their difference and all other potentials. The Schur inverse is a Hermitian two-by-two matrix shifted before inversion by the independent mean of variance $1/2$, density bounded by $\sqrt2 M$. Either of two intervals of length $2n^{-6}$ may be bad. Use a single interval at one site. All fixed-energy elimination poles are null by the determinant polynomial. Union over the sources and at most $16n^2$ targets in $n\le |x|_\infty<2n$ costs at most $2304n^{-3}$. Off these exceptions the actual ratios there are bounded by $n^{-14}+240n^{-7}\le n^{-4}$.

⟨1⟩2. Mark at $o$ as in §14. The finite ratios at the marked energy are the actual deleted solution by 11A step 6. The exceptions depend only on nonroot variables and energy. Conditional spectral averaging, $2M K_n\le4n$ and the heat estimate in 11A step 6 (cost $2/n$) bound marked failure by $MCn^{-b}+10000/n$. Take a subsequential marked limit. Violation with strict $>$ is open in the finitely many ratio coordinates so the same bound holds. The dyadic probabilities are summable. Almost surely the limiting array is eventually bounded as above, hence square summable, and its equation gives $Vr=Er+h A_\phi r\in\ell^2$. The limiting conditional energy law given the potentials is the site spectral measure, by 14A step 1 with any additional bounded continuous cylindrical test of the field. Thus the site measure is purely atomic. Translate and intersect over sites. By simplicity the marked normalized eigenstate is $r/\|r\|$ up to phase, so the plateau tail is its mean exterior mass by 1A. On success at all dyadic scales from $n$ on this mass is at most $16n^{-6}/(1-2^{-6})$, using $\|r\|\ge1$. Sum the failure probabilities for the other term.

**Outlook.** I would seek a cover of bad energies of small total length and a scale induction for the remaining probabilities, allowing the cover to change with scale. Large resolvent entries need not themselves have small moments on the bad energies. Finite-volume localization criteria of [Aizenman, Schenker, Friedrich and Hundertmark](https://arxiv.org/abs/math-ph/9910022) (abstract read) motivate the finite test. The energy-dependent length picture in [Nandkishore and Potter](https://arxiv.org/pdf/1406.0847) (full-text passage on the noninteracting packet and diffusion read) motivates integrating over energy. Neither is used as a proof. Using a torus avoids introducing a long outer conducting wall of the kind found in §§5–7. Those results give no control of (15.1) through a bulk band. My odds at this benchmark are 70% for full bulk plateau mass, 55% for some power upper bound, 40% for (15.1) and 10% for proving a power upper bound in the next campaign. These are subjective assessments. This reduction gives no lower bound on escape and does not assume the previous draft's lower bound.


## 16. Checks, reading levels and what remains

**Reproduction.** Run the following in the project root using Bash, Python 3.10 or later with NumPy, integer assertions enabled. The first line suffices. The last two lines provide an alternative that compares the entire transcript.

```bash
bash theory/large_t/scratch59/run.sh
set -o pipefail
bash theory/large_t/scratch59/run.sh | diff -u theory/large_t/scratch59/checks.txt -
```

The runner uses sequential niced processes, one numerical thread and a virtual-memory ceiling of 4,500,000 KiB. No downloads, samples, previous logs or previous working files enter the calculations. The checked geometric inequality z-walk (1) is a cited premise and its original computation need not be repeated.

1. For 3A, finer.py checks the tilted tails and capped moment. branch.py gives $261367$ units of $10^{-7}$ rounded up for the four-branch factor. overflow.py verifies the three coefficients below $2.49$. constants.py verifies all six rows, with upper contraction factors $.32,.35,.66,.88,.90,.96$. The Gaussian quadrature routines are adapted from the unrefereed bulk work. The bounds here use the local scripts with the proof of §3.
2. For 11A, cert.py imports exact.py and checks both subdivisions. Look for $375$ and $6023$ leaves and the ceiling $999999945852$ in trillionths. This adapts the strong-disorder pivot calculation of the preceding drafts with new rational scalar endpoints. There is no floating-point tolerance in either cover.
3. For 10A, packet.py checks both quadratic lower bounds on displacement and the value at $u=2$ for radii 26 and 57. Look for one Bernstein interval in each test and $1352745$ in millionths. For §§4,8,11,13,15, audit.py checks auxiliary scalar comparisons by fractions, with directed roots and the bounds on $\pi$ in exact.py. These checks are in addition to the formulas in the proofs.
4. **Exploratory floating point only.** The clean trial packet search in explore.py (SciPy, $41\times41$) used the reflected launch subspace and several times to find a useful shape for §10. A separate elementary floating-point trial of oscillator residuals suggested constants for §13. No floating-point outcome is a premise. The search can be repeated if desired with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 -B theory/large_t/scratch59/explore.py`. The sampled film at $1/16$, $\lambda=.3$ is outside the estimates in this report.

**Literature and inputs.**

1. [B. Simon, Tosio Kato’s work on non-relativistic quantum mechanics, part 2, Bulletin of Mathematical Sciences (2019), Theorem 13.4](https://link.springer.com/article/10.1007/s13373-018-0121-5). Full-text theorem, formula (13.14) and neighbouring remarks read. The published Pearson theorem is used for strong limits in 6A and 7C. This report labels those limits by the time end. Both Hilbert spaces here are the same. No completeness conclusion for a general identification is imported.
2. [A. Elgart, G. M. Graf and J. H. Schenker, Equality of the bulk and edge Hall conductances in a mobility gap, Communications in Mathematical Physics 259 (2005), 185–221, corrected text v3](https://arxiv.org/pdf/math-ph/0409017v3). Full-text excerpts read, including the assumptions, equations (1.4)–(1.18), Theorem 1, Remark 1(iii) and the bulk appendix. Used in §12 for the published conductance identification and limit existence. Neither this proof nor Pearson's original proof was independently rederived.
3. [S. Becker and M. Yang, Don't mind the gap, arXiv:2609.25000v1](https://arxiv.org/pdf/2609.25000v1). Preprint, full-text excerpts read, including the introduction, Theorem 1.1 and the auxiliary cut argument around (2.6)–(2.7). The proof was not audited. This motivated the cut in §4. No assertion here depends on its correctness. The two background readings for rung 4 are identified with their levels in §15.
4. Project leads were read as drafts, in particular the fractional-moment, channel-limit and wall sections of REPORT58, the symmetry and strong-disorder sections of REPORT57, REVIEW56b §2 and the relevant sections of LIT6_magnetic. Their conclusions are not premises. The only previous graph estimate used is z-walk, read in the node, with its applicability explained in 11A step 6.

**Obstructions and next questions.**

1. The signed cut trace controls propagation on a specified interval. At a positive Gaussian coupling all rows have positive mean spectral mass there, even at unbounded distances from the wall. A common nonzero ballistic velocity on a single absolutely continuous mode would give infinite squared norm per horizontal length, contrary to §7. This is the obstruction to turning the quantized current into a ballistic velocity.
2. On the full channel the other gap contributes with opposite sign, and even the complement of both intervals can affect a first moment. The bounded detector of 8E and the nonzero unfiltered finite-time signal of §10 survive those problems. The proposed all-time linear inequality at $(1/3,1/5)$ remains **open**. My odds are 5% for existence of such a two-row launch with the proposed constants, 75% for the full drift divided by time tending to zero for every fixed launch, 45% for a strict directed majority for some fixed finite launch there, and 15% for proving such a benchmark majority in the next campaign. I would try enlarging the interval and bounding the spectral weight of a clean travelling packet by a mean resolvent bound at nonzero height. Merely shrinking the clean residual leaves the $\lambda^2$ term of (8.3).
3. There is a separation between transport and confinement at one third. This gives neither a unique threshold nor any monotonicity on the intervening range. I put 55% on a single change from a regime with some directed interval to none as disorder increases at this flux. In the small-field problem the clean isolation and the Gaussian time comparison deteriorate on different scales. I have no extrapolation of §13 at fixed $\lambda$, no certificate for a circuit of a finite patch in the film regime, and no rate in the EGS limit order or in the full compact-test limit. For the bulk north star I would pursue the periodic response estimate of §15.
