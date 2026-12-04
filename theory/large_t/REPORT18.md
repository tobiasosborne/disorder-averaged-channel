# Interacting particles at strong Gaussian disorder

## 1. Summary

1. **PROVED (with the localization input specified in §3 for infinite-time, infinite-volume assertions).** In the two-magnon sector of the open XXZ chain, launch at $X=\{0,1\}$ and land at $Y=\{1,2\}$. For this translation of an adjacent pair the plateau is $h^2\ell/\sqrt3$ to leading order at fixed $U/J$. The ordinary window at $JT=h^{-\tau}$, divided by $h^2\ell$, tends to $\min(1,\max(0,\tau))/\sqrt3$. The same result holds along a coordinate axis for spinless fermions on the square lattice. With fixed $u=U/\sigma$, the window coefficient is multiplied by $e^{-u^2/3}$. This last scaling at the infinite-volume **plateau** is PROVED MODULO (L) below on the corresponding parameter ray. Polynomial-time results require no localization input. The mechanism is a two-hop translation through the broken-pair configuration. The virtual denominator varies over a logarithmic interval. The leading logarithm saturates at exponent $\tau=1$.
2. **PROVED.** For a specified allowed hop of a hard-core configuration with any fixed number of particles, the plateau coefficient of $h$ is $\pi f(c)=(\sqrt\pi/2)e^{-c^2/4}$, where $c$ is the change of interaction energy divided by $\sigma$, and $f(z)=e^{-z^2/4}/(2\sqrt\pi)$. Equation (9) gives the finite-time crossover. Scope of the plateau input as in item 1. For a finite patch the comparison is effective directly, including at the plateau.
3. **PROVED. A universal law depending only on hop distance is REFUTED.** Launch $N\ge2$ ordinary bosons on one site and land with $j\in\{1,\dots,N\}$ of them on a specified neighbour. At fixed nearest-neighbour interaction $U/J=\kappa$, **every** such landing has a positive order-$h$ plateau. Its coefficient is the one-dimensional integral (10), and the time fraction is already one for every fixed $\tau>0$. For the two-boson translation the integrand is rational, (11). This and item 1 are two different answers at configuration-graph distance two. The proof isolates a set of *configurations in the full lattice* by the rank of the disorder constraints. The block has dimension $N+1$; §6 also treats any fixed spectator occupations and initial bond split.
4. **PROVED.** At $U=\sigma$, two bosons initially on the same site have a genuine pair resonance with $JT\asymp h^{-1}$. Section 7 gives an explicit event of probability at least $c_*h^2$, on which transfer to the neighbouring double occupation is order one on that window and vanishes on $JT=o(h^{-1})$. This is a contribution, not a full asymptotic in this different scaling.
5. **PROVED.** At positive density, indeed in operator norm on the entire XXZ chain, $\mathbb E\|n_i(t)-n_i\|\le (4+20J|t|)h/\epsilon+12f(0)\epsilon$ for every $\epsilon>0$ and every $U$. Thus the local occupation stays within a vanishing mean norm difference on every $J|t|\le h^{-\tau}$, $\tau<1$. At fixed $U/J$ the normalized bulk magnetization autocorrelation in the product state of density $\nu$ is $1-\sqrt\pi h+o(h)$ for $Jt=h^{-\tau}$, $0<\tau<1/6$, by (19a).
6. **PROVED.** With an independent diagonal product bath of density $0<\nu<1$, the one-site channel is approximated by Gaussian and interaction dephasing followed by generalized amplitude damping. The damping probability is the sum of the actual spectator-shifted bond kernels (16). Equations (17)–(19) bound the diamond error, uniformly in chain length, by $o(h)$ on $0\le Jt\le h^{-\tau}$ for every fixed $0\le\tau<1/6$. The proof deletes the off-resonant hopping around a resonant physical bond. No many-body localization input enters items 5–6.
7. **PROVED in polynomial windows.** For two disjoint inward hops with $U/\sigma=\gamma h^\alpha$, $\gamma\ne0$, $0\le\alpha\le1$, the coefficient at scale $h^2\ell$ is $e^{-(\lim u)^2/4}\max(0,\min(\tau,1-\alpha))$. Section 10 gives the cancellation and the plateau input. For an adjacent XXZ launch the exact distance-two shell is (21); at fixed $U/J$ its plateau is $4h^2\ell/\sqrt3$ to leading order. Section 11 also sums the order-$h$ escape over all displacements at fixed $N$.

There is no general all-distance coefficient here. In particular, a translation of a nearest-neighbour pair is a different observable from the sum over a configuration sphere. The paper's square-escape multiplicity four does not apply. The effective estimates below distinguish a finite-time lattice statement, a finite-patch plateau, and the qualitative all-time localization input. **The numerical localization threshold and prefactor for the latter are missing**. The two-sided all-volume plateau error at a specified $h$ is PROVED MODULO numerical values in (L). Section 11 gives effective one-sided plateau bounds without this input. No formal big-O constant from the literature is used as a certificate.

## 2. Notation and choices

| Dictionary notation or departure | Meaning here |
|---|---|
| $J,\sigma,h,\ell,\tau$ | Unchanged. $a=JT$ for a window, or $a=J\lvert t\rvert$ for an instantaneous bound. Time in the propagator of $H/\sigma$ is $s=\sigma t$; §5 uses $s$ separately as the pivot exponent, always with $0<s<1$. |
| Sites and configurations | Physical dimension $D=1,2$. $X,Y,C$ are occupation vectors of mass $N$; $\lvert C\rangle$ is normalized. Distance in hops counts allowed single-particle nearest-neighbour moves. $p_t(Y\mid X),\bar p_T(Y\mid X),\Pi_{YX}$ extend the dictionary's populations. |
| Diagonal and hopping | Write $H/\sigma=D_v+B$, $E_C=\sum_i C_i v_i+u I(C)$, $I(C)=\sum_{\langle i,j\rangle}C_i C_j$, $u=U/\sigma$. Unless indicated $u=\kappa h$. $b=2DNh$ bounds $\lVert B\rVert$ by the triangle inequality for $N$ one-body hoppings, also after compression. Hard-core edges have modulus $h$; for bosons the modulus is $h\sqrt{n_i(n_j+1)}$. |
| XXZ convention | Physical Hamiltonian $\sigma\sum_i v_i n_i+U\sum_i n_i n_{i+1}-J\sum_i(\sigma_i^+\sigma_{i+1}^-+\mathrm{h.c.})$. Open boundary. Uniform chemical potentials cancel in fixed sectors; a boundary field arising from a different Ising convention must be included in the detuning. |
| Statistics | In 1D ordered hard-core particles on an interval and antisymmetric particles have identical hopping matrices in increasing order. In 2D the fixed-time proofs also allow hard-core bosons; the quoted all-time input is used for fermions and unrestricted bosons. On-site repulsion with double occupation is a different model from XXZ. In item 3 a physical on-site interaction replaces $\kappa j(N-j)$ by its negative, up to a scalar, at fixed $N$ on the bond. The finite-time proof works for it. |
| Uniformity | Open patches containing the specified sites, with induced hopping. A missing bond makes no contribution. Bounds in §5 for the adjacent-pair landing require the two axial bonds. Infinite-volume statements follow by the same arguments on the diagonal domain plus bounded hopping for fixed $N$. |
| Temporary departures | In §§4–5 $p_i$ is a difference of two configuration energies, and $R$ in (6) is a diagonal inverse on a finite set. $V_L$ in §3 denotes a set of configurations. None is the pivot, escape radius or excursion volume of the one-particle dictionary. |
| Local notation | $P$ is a projection onto finitely many specified configurations, $Q=1-P$; $G_*$ is a level spacing, not a resolvent. $f$ is the $N(0,2)$ density. $\operatorname{sinc}(0)=1$. |

The comparisons are with the accepted nodes `s-coefficient` (one-particle plateau), `l-axial`, `l-volume` (time cut and its volume), `l-two`, `c-log` (the distance-two logarithm). None of their independent configuration-site integrations is used below. The unrefereed `x-ic-xxz` motivated the one-bond kernel and the distinction between mean and typical behaviour. The channel and the estimates here have independent proofs.

## 3. Two ways to keep a resonant multiplet in the lattice

**Input (L).** On a strong-disorder ray with $N,\kappa$ fixed, use the expected eigenfunction-correlator bound $A_*e^{-\mu_*d_H(C,C')}$, for all volumes and all sufficiently small $h$, in the labelled product space. Here $d_H$ is Hausdorff distance of the occupied sets. Aizenman–Warzel, *Localization Bounds for Multiparticle Systems*, Commun. Math. Phys. **290** (2009), 903–934, Thm. 1.1, Lemma 5.1 and (6.2), give this input. Reading level: full text consulted for hypotheses, theorem and uniformity, not an independent verification of the multiscale proof. Gaussian A1 holds with exponential moment $e^{t^2/2}$ and in (1.6) $E_0=1,K=e^{1/2}$ by integrating on the unit half-interval toward zero. For fixed $N$, scale the pair occupation interaction by $N^2$ to put its local terms in A2. The difference between their Dirichlet lattice kinetic operator and negative adjacency is a scalar inherited from the full lattice. It changes no probabilities. Orbit normalization in the symmetric/antisymmetric sector costs at most $N!$ in the correlator, by expanding both basis vectors and summing absolute values. We use this theorem for nearest-neighbour interactions, at **fixed hopping-unit coupling**. Chulaevsky–Suhov, *Efficient Anderson localization bounds for large multi-particle systems*, J. Spectr. Theory **7** (2017), read at abstract level, gives related results in a symmetrized metric; no constants or extensions are taken from it. [Aizenman–Warzel](https://arxiv.org/pdf/0809.3436) · [Chulaevsky–Suhov](https://ems.press/journals/jst/articles/14690).

**Comparison lemma.** Let $P$ be spanned by $m\ge2$ configuration vectors. Take the physical box to be the union of sup-norm balls of radius $L\ge3$ around all their occupied sites $S$, intersected with the physical patch; $V_L$ means configurations wholly inside. Suppose a real symmetric matrix $K$ on $P$ has real orthonormal eigenvectors $w_i$, eigenvalues $\lambda_i$ in the same energy origin as $D_v$, pair gaps at least $G_*>0$. For each $i$ suppose there is a normalized vector $z_i$ in $V_L$ with $\|z_i-w_i\|\le e$, $\|(H/\sigma-\lambda_i)z_i\|\le r$. Suppose $|E_C-\lambda_i|\ge d_*>0$ on $V_L\setminus P$ (set notation for basis vectors). Define
$$
 F_0=m(2e+2r/G_*)^2+[e+(b+r)/d_*]^2,\qquad
 S_L=\sum_{C\in P}\sup_t\|1_{V_L^c}e^{-itH}|C\rangle\|^2 .
$$
For $e\le1/8,\ 8r<G_*$, the difference between the two ordinary-window transition probabilities between basis states of $P$, for the full system and for $K$, including the infinite window, is at most
$$
 \min\{1,100m^2(F_0+S_L+e+r/G_*)\}.                                      \tag{1}
$$
A failed test permits the bound 1. Under (L), for any $q>0$,
$$
 \Pr(S_L>q)\le q^{-1} m N! A_*\sum_{k=L}^{\infty}
 [|S|(2k+3)^D]^N e^{-\mu_*k}.                                               \tag{2}
$$
There is also a finite-time version with **no** (L). Apply the lemma to the box itself, $S_L=0$. If $F_0\le1/4, e\le1/8, 8r<G_*,\ d_*>2r+b$, one may add to its probability error
$$
  2\sqrt m\,[4\sqrt{F_0}+\sigma T b\,(b/(d_*-2r))^L].                    \tag{3}
$$
In particular these formulas have no volume-dependent spectral spacing hypothesis outside $V_L$. For explicit finite-$h$ comparisons use $L=\max(3,\lceil\ell^2\rceil)$, $q=h^4$, or choose any $L,q$. In (1)–(3) and below all tests are direct inequalities at the supplied parameters.

⟨1⟩1. Write $W=e^{-itH}$. For $i\ne j$, commuting $H$ through $W$ gives $|\langle z_j,Wz_i\rangle|\le2r/G_*$. Replacing both vectors by $w$'s costs $2e$. On the local complement, $(D_v-\lambda_i)Wz_i=(H/\sigma-\lambda_i)Wz_i-BWz_i$ gives norm of the restricted vector at most $(r+b)/d_*$ after inversion. On the exterior the squared norm for $Ww_i$ is at most $S_L$ by Cauchy–Schwarz. Orthogonally adding the three parts shows $1-|\langle w_i,Ww_i\rangle|^2\le F_0+S_L$.

⟨1⟩2. Write $F'=F_0+S_L$. For $F'\le1/4$ there is one atom of the spectral measure of $w_i$ of mass at least $1-F'$. Indeed the time mean of its squared Fourier transform equals the sum of squared atom masses by integrating the bounded Cesàro kernel against the double measure; the sum is bounded by the largest mass. The spectral projection of $z_i$ at this atom has norm at least $\sqrt{1-F'}-e>1/2$, hence its energy $\lambda_i'$ differs from $\lambda_i$ by at most $2r$. The diagonal amplitude differs from its single exponential by at most $2F'$ at every time. Combined with step 1, the compression of $W$ in the $w$-basis differs from the diagonal phases by norm at most $m(2F'+2e+2r/G_*)$. Squaring a matrix element costs at most twice this, since both compressed operators are contractions.

⟨1⟩3. Products of marks are real. In the time average of the diagonal phase approximation only cosines occur and become sinc terms. The two gaps differ by at most $4r$, and $|x\operatorname{sinc}'x|\le2$; the mean-value bound is $16r/G_*$ since the smaller absolute gap exceeds $G_*/2$. The sum of absolute products of marks is at most one by Cauchy–Schwarz. This proves (1), including the trivial alternative if $F'>1/4$. For (2) group configurations by the maximum sup-distance of any particle from $S$; their Hausdorff distance from every basis state of $P$ is at least that distance. Sum the correlator, using $|W_{ij}|^2\le |W_{ij}|$ and the displayed bound on the number up to shell $k+1$.

⟨1⟩4. In the box let $w_i'$ be the normalized projection of $w_i$ onto its dominant atom. It is an exact eigenstate and $\|w_i-w_i'\|\le2\sqrt{F_0}$. Beyond shell $j-1$, inversion of $D_v-\lambda_i'$ in the eigenvalue equation bounds the norm on shells $\ge j$ by $b/(d_*-2r)$ times the norm on shells $\ge j-1$, since a hop moves the shell index by at most one. Iterate from 1 to $L$. The residual of this box eigenvector in the full lattice is at most $b(b/(d_*-2r))^L$, since a cut hop starts at the boundary. Duhamel and two replacements of $w_i$ cost the bracket in (3); summing the basis coefficients costs $\sqrt m$. This proves (3). For any fixed polynomial time the last term vanishes faster than any power if the ratio is bounded by $h^\alpha$ for a fixed $\alpha>0$. In contrast (2) is needed here to take the infinite-time limit *before* weakening the hopping.

## 4. Bounds for the disorder integrals

**Statement.** If $\Delta=E_Y-E_X$, then at every time
$$
 |W_{YX}|\le\min(1,2b/|\Delta|).
 \tag{4}
$$
If $X,Y$ have hopping distance two with hard-core amplitudes, form a list of $k$ terms: $p_i=E_C-E_X$ for each $C\sim Y$, and $p_i=E_C-E_Y$ for each $C\sim X$. Keep both occurrences of a common neighbour. With $m_i=\min(1,2b/|p_i|)$ and $\omega_i=m_i^2/\sum_j m_j^2$,
$$
 \omega_i |W_{YX}|^2\le\min(1,k h^2 m_i^2/\Delta^2).
 \tag{5}
$$
Both hold for the corresponding probabilities after time averaging and at the plateau (square (4) first).

⟨1⟩1. The matrix element of $D_vW-WD_v=WB-BW$ proves (4). In infinite volume $W$ preserves the domain of $H$, also the domain of $D_v$. For (5) keep the individual first-hop terms in that identity, then apply (4) to each remaining matrix element. Cauchy–Schwarz gives $(\sum_i m_i)^2\le k\sum_i m_i^2$.

⟨1⟩2. Independent integer rows of coefficients of the Gaussian field have joint density bounded by $(2\pi)^{-r/2}$ at rank $r$: the Gram determinant is a sum of squares of integer minors, at least one nonzero. Given $r$ rows of Gram determinant $D_g$, one further independent row has conditional density at most $\sqrt{D_g/(2\pi)}$, by the determinant quotient for the conditional variance. Deterministic shifts leave these bounds unchanged.

⟨1⟩3. Subtract $E_X$ throughout the following second-order construction. Let $P$ span $X,Y$ at distance two. Let $R$ be diagonal, equal to $(E_C-E_X)^{-1}$ for $C\notin P$ within two graph steps of $P$, zero elsewhere. Write $V=QBQ$, $B_1=QBP$, $\Delta_P=\operatorname{diag}(0,\Delta)$ and
$$
 K=\Delta_P-B_1^*R B_1,\qquad
 Z=P-RB_1+RV RB_1,\qquad g_0=\|R\|,\quad c_0=b g_0+(b g_0)^2 .
 \tag{6}
$$
For a unit eigenvector $w$ of $K$, $Zw/\|Zw\|$ is within $e=2c_0$ of $w$ and has residual at most
$$
 r=2b^3g_0^2+c_0 (|\Delta|+b^2g_0).
 \tag{7}
$$
Indeed $\|Zw\|\ge1$, its correction lies in $Q$, and the centered diagonal times $R$ is the identity on both source supports. Multiplication leaves $B_1^*RV RB_1$ in $P$, $VRV RB_1$ in $Q$, and the negative of $(Z-P)K$ in $Q$. This proves (7) for any surrounding volume, without a gap assumption beyond those two steps.

## 5. The translation of adjacent hard-core particles

**Statement.** Write $0,1,2$ for three consecutive collinear physical sites, $X=\{0,1\}$, $Y=\{1,2\}$, $M_c=\{0,2\}$. Let $u=\kappa h$ with fixed $\kappa$, or let $u$ be fixed, and set $u_0=\lim u$. In all fixed polynomial windows uniformly in volume,
$$
 \lim_{h\downarrow0}\frac{\bar p_T(Y\mid X)}{h^2\ell}
 =\frac{e^{-u_0^2/3}}{\sqrt3}\,[\tau]_0^1,\qquad
 [x]_0^1=\min(1,\max(0,x)).
 \tag{8}
$$
For the plateau replace $[\tau]_0^1$ by 1. This last assertion uses (L) for unbounded volumes, and requires no input in any fixed volume or in patches contained in the radius-$L$ box of §3. Physical sites beyond the three axial sites participate through (5) and the complement estimates.

⟨1⟩1. $M_c$ is the unique common neighbour: a one-hop move leaving $X$ and one reaching $Y$ must either move $0$ to $2$ in two steps with $1$ held fixed (blocked at the middle site), or first move $1$ to $2$ and then $0$ to $1$. A perpendicular detour cannot span the axial distance two in two steps. The list in (5) has $k\le8D$. Each pair $(\Delta,p_i)$ has independent coefficient rows, since $\Delta=v_2-v_0$ and the other row modulo it is an actual nearest-neighbour field difference. Each row for $p_i$ is a difference of two two-particle occupation vectors, of squared norm at most four. The Gram determinant is at most eight.

⟨1⟩2. For each chart $i$, integrate its weighted contribution from (5). The part $|p_i|\le h$ costs at most $(2h)/(2\pi)\int\min(1,kh^2/x^2)\,dx=4\sqrt{k}\,h^2/\pi$. On $|p_i|\ge1$ integrate in $\Delta$ using its marginal bounded by $f(0)$; the cost is at most $8f(0)\sqrt{k}hb$. On the rest set $p_i=\pm h^s$, $\Delta=g z$, $g=h^2/|p_i|$, $0<s<1$, $z\in\mathbb R$. The absolute Jacobian is $h^2\ell$. For each sign the density times the weighted probability is dominated by
$$
 D(z)=(2\pi)^{-1}\min(1,4k(b/h)^2/z^2).
$$
This explicit integrable bound applies independently of the size of the box and even at infinite time.

⟨1⟩3. Fix a chart, sign, $s\in(0,1)$, finite $z$. In the box $V_L$, condition on these two Gaussian combinations. Except on a conditional event of probability at most $2[|S|(2L+1)^D]^N\sqrt{8/(2\pi)}\,h^{s/2}$, every further independent difference from $X$ exceeds $h^{s/2}$ in modulus, by §4. On any dependent row write its exact value as $\alpha\Delta+\beta p_i+c u$ for rational coefficients computed by resolving its integer row in this basis and subtracting the interaction shifts. Such rows use only physical sites in the union of the supports of $X,Y$ and the configuration indexing $i$; hence there are finitely many, independent of $L$. A row with $\beta=0$ must index $X$ or $Y$: the only hard-core configurations whose difference from $X$ is a multiple of $e_2-e_0$ are these two. For every other dependent row the ratio $(E_C-E_X)/p_i$ tends to $\beta\ne0$ if $cu$ vanishes or $u=\kappa h$; when $cu$ is fixed nonzero its modulus tends to infinity. Consequently $b g_0\to0$, $g_0|p_i|$ stays bounded, and $K/g$ in (6) has a finite limit. In applying this argument with changing boxes, all independent inverse denominators multiplied by $|p_i|$ are bounded by $h^{s/2}$. There is no growing number of terms in $K$.

⟨1⟩4. In the two charts from $M_c$, the only configurations with dependent rows are $X,M_c,Y$: the support is three sites and the particle number is two. The intermediate gap is $p_i$ or $p_i+\Delta$ and the two hopping moduli are $h$. Thus the diagonal of $K/g$ tends to $(0,z)$ plus a scalar, and its off-diagonal has modulus tending to 1. The two chart weights each tend to $1/2$. Indeed the other occurrence of $M_c$ differs in gap by $\Delta=o(p_i)$, and all other gaps on the list are at least $h^{s/2}-|\Delta|$. In every other chart the indexing configuration involves a physical site outside $\{0,1,2\}$. The row for $M_c$ is independent of the two conditioning rows (look at the outside coordinate, then the coefficient at 1). Thus $(K/g)_{YX}\to0$ since only $M_c$ contributes. Its limiting diagonal difference is $z+c_i$ with $c_i$ independent of $z$: the inverse denominators multiplied by $|p_i|$ have limits $0$ or $\pm1/\beta$. Apart from the single $z=-c_i$, the limiting gap is positive. These charts give zero limiting transfer.

⟨1⟩5. The two-level probabilities in step 4 describe the *full* problem in this integral. Use (6)–(7) with the actual denominators. At the points just described $e\to0$, $r/g\to0$ because $h/|p_i|\to0$ and $|\Delta|=g|z|$. The local separation $d_*=\min_{i'=1,2;\,C\in V_L\setminus P}|E_C-E_X-\lambda_{i'}(K)|$ is bounded below by a positive multiple of $|p_i|$ for each fixed chart point; $G_*/g$ tends to the strictly positive limiting gap. Hence (1) with $S_L=0$ and (3) tend to zero in polynomial windows. For an infinite-volume plateau, remove the event $S_L>h^4$ **before conditioning**: its cost divided by $h^2\ell$ tends to zero by (2). Apply (1) to the remainder. For a formal dominated-convergence argument replace the weighted integrand on the exceptional event by the finite matrix prediction clipped to the bound (5); the change in the original unscaled probability is at most the exceptional probability per chart. On the good set clipping is a contraction towards the true weighted value. Clipping preserves the common-chart limit: it is at most $2/(z^2+4)$ per chart and satisfies the envelope in step 2. On a noncommon chart the limit is zero. This uses no conditional localization estimate. For a fixed finite volume use $S_L=0$ once it is contained in the box.

⟨1⟩6. For a real symmetric two-level matrix of detuning $d'$ and hopping $j'$, ordinary transfer is $2|j'|^2/\Gamma^2[1-\operatorname{sinc}(\sigma T\Gamma)]$, $\Gamma^2=(d')^2+4|j'|^2$, by diagonalization. In a common chart $\Gamma/g\to\sqrt{z^2+4}$ and $\sigma T g=h^{1-s-\tau}$. The time factor tends to the indicator of $s>1-\tau$ off its single boundary; at the plateau it is one. The joint density in the common charts tends to $e^{-u_0^2/3}/(2\pi\sqrt3)$: the two Gaussian differences can be taken as $v_2-v_0,v_2-v_1$, with variances 2, covariance 1 and resonance values $0,u_0$. Replacing the second difference by itself minus the first has unit Jacobian. Adding the two half-weights, both pivot signs, $\int 2/(z^2+4)\,dz=\pi$, and the length $[\tau]_0^1$ proves (8).

⟨1⟩7. Finite-parameter error prescription for (8). Off the central charts use the two absolute costs in step 2 per chart. On them condition as in step 3 and use the exact finite-dimensional Gaussian distribution (orthogonal projection onto the null space gives the conditional Gaussian). Compute $K,e,r,G_*,d_*$ from (6)–(7) and the minima in step 5. Enclose its weighted probability by $\omega_i$ times the two-level answer plus or minus $\omega_i$ times (1),(3) for a polynomial window; intersect with $[0,\min(1,4k(b/h)^2/z^2)]$. For the plateau use (1) with $S_L=q$ and add (2) per chart to the final probability (or use zero for a containing box). On failed tests simply use this whole interval. Integrate with the exact two-variable density, the conditional Gaussian and the stated Jacobian. Subtract the explicit right side of (8) times $h^2\ell$ to obtain error endpoints. On the exterior exceptional event the true value can fall outside this interval; replacing an empty intersection by the full interval incurs at most (2) per chart globally. All these are deterministic integral bounds. Alternatively enclose independent denominators by the cutoff in step 3 and charge its explicit probability.

## 6. One field difference, including a translated boson cluster

**Statement.** For a specified allowed hard-core hop let $c=u(I(Y)-I(X))$, with finite limit $c_0$ in this paragraph only. At $JT=a$ fixed,
$$
 \lim_{h\to0}\bar p_T(Y\mid X)/h
  =f(c_0)\int_{\mathbb R}
      \frac{2[1-\operatorname{sinc}(a\sqrt{z^2+4})]}{z^2+4}\,dz .
 \tag{9}
$$
At $\tau<0$ the limit is zero; at $\tau=0$ take $a=1$; at $\tau>0$ and at the plateau it is $\pi f(c_0)$.

For $N$ bosons launched on $x$, let $j$ land on $y\sim x$ and $N-j$ on $x$. Put
$$
 K_N(z)_{kk}=kz+\kappa k(N-k),\quad K_N(z)_{k,k+1}=-\sqrt{(N-k)(k+1)}
 \quad(0\le k\le N),
$$
with off-diagonal entries only for $k<N$, symmetric completion. Define $B_j(a,z)=a^{-1}\int_0^a |(\exp[-it'K_N(z)])_{j0}|^2dt'$, $B_j(0,z)=0$ for $j>0$, and $B_j(\infty,z)=\sum_\lambda |(\mathbf1_{\{\lambda\}}(K_N(z)))_{j0}|^2$. Then for fixed $a$, or $a=h^{-\tau}$, or the plateau, with $a_0=\lim a$,
$$
 \lim_{h\to0}\bar p_T(Y\mid X)/h
     =f(0)\int_{\mathbb R} B_j(a_0,z)\,dz .                                \tag{10}
$$
At $a=\infty$ the left denotes the plateau. For $N=j=2$ its coefficient is
$$
 f(0)\int_{\mathbb R}
 \frac{4[2\kappa^2+6(z^2+4)]}{\operatorname{disc}_\lambda
  [\,\lambda^3-\kappa\lambda^2-(z^2+4)\lambda+\kappa z^2\,]}\,dz .
 \tag{11}
$$
These are explicit constants including at strong hopping-unit interaction; the expressions require at most a one-dimensional integration. The scope of the localization input is the same as in §5. For arbitrary fixed on-site coupling in hopping units, (10) holds with $\kappa$ negated for the on-site model in finite windows and finite patches; the infinite-lattice plateau there uses (L) for that model.

⟨1⟩1. In the hard-core case condition on $E_Y-E_X=hz$. The parallel disorder rows from $X$ consist only of $X,Y$. For the bosonic case condition on $v_y-v_x=hz$. All and only the parallel rows from $X$ are the $N+1$ occupations on the bond, since a coordinate outside it cannot be produced by that row. The hopping restricted to these configurations is precisely the Jacobi matrix above in units of $J$, after removal of the scalar $E_X$. An on-site interaction counts $\binom{N-k}{2}+\binom k2=\binom N2-k(N-k)$.

⟨1⟩2. In both cases the one conditioning row has norm $\sqrt2$. On the box of §3, except with conditional probability at most $2[|S|(2L+1)^D]^N h^{1/3}/\sqrt\pi$, every nonparallel diagonal has $|E_C-E_X|\ge h^{1/3}$, by §4. Use $K=P(D_v+B)P$ and its actual eigenvalues. At each fixed $z$ they lie within $h\|K_N(z)\|$ of $E_X$ in the boson case, and within $h(|z|+1)$ for a hard-core hop. Their gaps are $h$ times the gaps of the displayed finite matrix. They are simple: the Jacobi recurrence determines an eigenvector from its zeroth component, which cannot vanish. A real symmetric matrix has algebraic multiplicity equal to geometric multiplicity. For the hard-core case the gap equals $h\sqrt{z^2+4}$.

⟨1⟩3. With the actual local separation $d_*$ of §3, correct each $w_i$ by adding $-(D_v-\lambda_i)^{-1}QBPw_i$ on its one-hop source, zero elsewhere, and normalize. Here $e=2b/d_*$ and $r=b^2/d_*$ work, since the correction cancels the entire first-order residual and only hopping acts on it in the new residual. Thus (1)–(3) give convergence to the finite matrix prediction at each fixed $z$, with the same exceptional-event convention as §5. The density after dividing the integral by $h$ tends to $f(c_0)$ or $f(0)$. For the hard-core case (4) majorizes the probability by $\min(1,4(b/h)^2/z^2)$. For the bosonic case its denominator in hopping units is $jz+\kappa j(N-j)$; the same bound with this denominator works and is integrable. These bounds with the density maximum $f(0)$ plus the conditional finite-box comparison give a deterministic half-line-tail and finite-parameter error prescription exactly as in §5 step 7, with one integration variable and no chart weights. This proves (9),(10) by dominated convergence. The limit as $a\to0$ is zero by continuity of the matrix exponential, and the limit as $a\to\infty$ follows term by term from the finite simple spectrum. The plateau integral is positive: the first nonzero coefficient in $(K_N(z)^j)_{j0}$ is the product of $j$ nonzero links, so at least one spectral mark is nonzero at every $z$.

⟨1⟩4. For $N=2$ subtract $z$ times the identity; the diagonal is $(-z,\kappa,z)$ and both links are $-\sqrt2$. Expansion of the determinant gives the cubic in (11). The endpoint resolvent cofactor is 2, hence the squared marks are $4/p'(\lambda)^2$ at the roots of the monic cubic $p$. With common denominator its discriminant, the numerator is four times the sum of the three squared pair differences. Vieta's formulas give $4[2\kappa^2+6(z^2+4)]$. At $\kappa=0$ this gives $6/(z^2+4)^2$ under the integral. The different powers in (8) and (11) thus hold for genuine interactions, including the same nonzero fixed $\kappa$ in both models.

**Fixed-$N$ spectator extension (PROVED in the scope of (10)).** More generally fix *arbitrary* bosonic spectator occupations, let $m$ particles be distributed on the specified bond, initially $k_0$ of them on $y$, finally $j\ne k_0$ on $y$. Formula (10) holds with $N$ replaced by $m$ in the Jacobi matrix and with its $j,k_0$ entry. The leading coefficient is independent of the spectator occupations at fixed $\kappa$.

⟨1⟩1. A row parallel to $e_y-e_x$ fixes every outside occupation and the bond total. Exactly $m+1$ configurations result. On these, after removal of a scalar, the interaction is $\kappa k(m-k)+\kappa k(S_y-S_x)$ in hopping units, where $S_y,S_x$ are the respective sums of adjacent occupations outside the bond. Thus the effective matrix is $K_m(z+\kappa(S_y-S_x))$. The full hopping norm in the error bound still uses the total particle count $N$.

⟨1⟩2. The rank test, conditional Gaussian estimate and quasimodes in §6 steps 2–3 apply to this same single conditioning row. For (4), the detuning in hopping units is $(j-k_0)z$ plus a fixed interaction difference, yielding an integrable majorant. In the limit the Gaussian density is $f(0)$; translation in the one-dimensional integral removes $\kappa(S_y-S_x)$. The connecting product of $|j-k_0|$ nonzero links gives positivity of the plateau as in step 3.

## 7. A delayed pair resonance when the interaction scales with the disorder

**Statement.** Keep nearest-neighbour bosonic repulsion $u=1$, $N=2$, $X=xx$, $Y=yy$, $y\sim x$. Put $B_0=4D$, $K_b=2+4B_0^2$, $C_b=8B_0^3+(2B_0+4B_0^2)(2+2B_0^2)$, $D_b=8(2B_0+4B_0^2+C_b)$. If
$$
 0<h\le\min(1/4,\,1/[4D_b(K_b^2+64)]),
$$
then at $JT=1/h$ one has
$$
 \bar p_T(Y\mid X)\ \ge\ c_* h^2/[2(K_b^2+64)],\qquad
 c_*=\rho(1)^2\,\rho(5)^{2\cdot5^D}/5 .
 \tag{12}
$$
This particular contribution comes from a set on which transfer tends uniformly to zero for $JT=o(1/h)$. This establishes the additional time scale for an actual subset of samples; it gives no upper estimate on other mechanisms in the unconditioned population.

⟨1⟩1. Take $v_x\in[0,1/10]$, $|v_y-v_x|\le h^2$ and all other fields in the union of radius-two sup-balls about $x,y$ in $[4,5]$. Multiply the density minima and the interval lengths: the probability is at least $c_*h^2$. Every configuration needed in (6) other than $xy$ and the endpoints has a high-field occupant, so its energy exceeds $E_X$ by more than $1/2$. For $xy$ the gap is $1+v_y-v_x$. Hence $g_0\le2$. Only $xy$ links both endpoints, giving $|K_{YX}|=2h^2/|1+v_y-v_x|\in[h^2,4h^2]$. The diagonal difference is bounded by $K_b h^2$, by (6) and $|\Delta|\le2h^2$. In particular the gap $\Gamma$ obeys $2h^2\le\Gamma\le h^2\sqrt{K_b^2+64}$.

⟨1⟩2. Formula (7) gives $r\le C_b h^3$, $c_0\le(2B_0+4B_0^2)h$. More directly, Duhamel for the unnormalized map $Z$ gives $\|W P-P e^{-isK}\|\le2c_0+|s|r$ after removal of the common phase (use the operator residual computed in §4). At $\sigma T=h^{-2}$ the probability error is at most $D_b h$. In the effective window the sinc has absolute value at most $1/2$ and the mean transfer is at least $1/(K_b^2+64)$. The stated threshold proves (12). For shorter times the effective instantaneous off-diagonal amplitude is at most $4\sigma |t|h^2$, by integration in the diagonal interaction picture. The same Duhamel error tends to zero when $JT=o(h^{-1})$. All cutoffs involve only this fixed physical neighbourhood.

## 8. Positive-density occupation memory

**Statement.** In any open nearest-neighbour XXZ chain, for all $U$, all $a=J|t|$ and all $\epsilon>0$,
$$
 \mathbb E\|\alpha_t(n_i)-n_i\|
 \le\min\{1,\,(4+20a)h/\epsilon+12f(0)\epsilon\}.                        \tag{13}
$$
For example choose $\epsilon=\sqrt{(4+20a)h/(12 f(0))}$. The bound then is $2\sqrt{12 f(0)(4+20a)h}$, capped at one. It bounds magnetization in any initial state, including a density pattern with a fixed positive fraction of occupied sites.

⟨1⟩1. Use hopping units and write $\mathcal D$ for the physical diagonal divided by $J$. On a bond $j=(l,r)$ put $\Gamma_j=\sigma_l^+\sigma_r^-$, $T_j=\Gamma_j+\Gamma_j^*$. Then $[\mathcal D,\Gamma_j]=\Omega_j\Gamma_j$, with $h\Omega_j=v_l-v_r+u(n_{l-1}-n_{r+1})$, absent spectator bits zero. The bond interaction $n_ln_r$ vanishes on the exchanged states. The three shifted differences on each of at most two bonds incident to $i$ avoid $[-\epsilon,\epsilon]$ except on an event of probability at most $12 f(0)\epsilon$.

⟨1⟩2. On the good event add a local correction $L_i$ to $n_i$. For each incident edge its summand is $-T_j/\Omega_j$ when $i=l$ and $+T_j/\Omega_j$ when $i=r$. Indeed $[-T_j,n_l]=\Gamma_j-\Gamma_j^*$, and $[\mathcal D,T_j/\Omega_j]=\Gamma_j-\Gamma_j^*$. The other endpoint reverses sign by conservation of $n_l+n_r$. Thus $\|L_i\|\le2h/\epsilon$ and only commutators of hopping with $L_i$ remain. Each summand is supported on at most four consecutive sites meeting at most five bonds. Bounding a commutator by twice the product of the norms gives $\|[H/J,n_i+L_i]\|\le20h/\epsilon$. Integrate the Heisenberg equation and subtract the two corrections. On the bad event the difference of two projections has norm at most one (each is between zero and the identity). This proves (13). Normalized sums of such local observables satisfy the corresponding bound by the triangle inequality.

## 9. A reduced channel with the resonant correction resolved

**Statement.** Initialize the complement of site $i$ independently in the product of $\operatorname{diag}(1-\nu,\nu)$, $0<\nu<1$, independently of the fields. The input site can be entangled with an untouched reference. Write $a=J|t|$, $z_i$ for the physical coordination of site $i$, and
$$
 d_i(t)=e^{-(\sigma t)^2/2}(1-\nu+\nu e^{-iUt})^{z_i}.                    \tag{14}
$$
This is the factor on the $10$ matrix entry. For a bond $j=(l,r)$ define its transfer kernel
$$
 k_a(x)=\frac{4h^2}{x^2+4h^2}
       \sin^2\!\left[\frac a{2h}\sqrt{x^2+4h^2}\right].
 \tag{15}
$$
Use independent Bernoulli spectator bits on present sites, zero for missing sites, and put
$$
 S(a)=\sum_{j\ni i}\mathbb E_{\rm bits}\int_{\mathbb R}
             f(v) k_a(v+u(n_{l-1}-n_{r+1}))\,dv .                          \tag{16}
$$
The approximating CPTP map first applies the dephasing (14), then generalized amplitude damping of strength $S(a)$ toward occupation $\nu$. Its $00\to11$ and $11\to00$ probabilities are $\nu S$ and $(1-\nu)S$, and its coherence multiplier is $d_i(t)\sqrt{1-S}$. Indeed mix the usual upward and downward amplitude-damping channels with probabilities $\nu,1-\nu$; each has the no-jump diagonal entry $\sqrt{1-S}$ on the decaying level and jump amplitude $\sqrt S$. This construction applies for $4\pi f(0)h\le1$, because $0\le S\le\min(2a^2,4\pi f(0)h)$ by (15).

For $0<h\le1/4$ take $w=h^{2/3}$, $\delta=h^{3/8}$. The error in either conditional bit-flip probability is at most
$$
 E_p=12f(0)[(4+20a)^2+8]h^2/w+
       (288/\pi)w\delta+
       12 f(0)w[(16+112a)h/\delta+4h^2/\delta^2].                          \tag{17}
$$
For coherence choose $L_c=\lceil1000(1+a+\ell)\rceil$, let $n$ be the number of chain sites within $L_c$ of $i$, $k_c=\lfloor(L_c-4)/4\rfloor$ and $\eta_c=\min(2,96\sum_{m\ge k_c}(32a)^m/m!)$. The diamond error is at most
$$
 4E_p+2E_o,\qquad
 E_o=\eta_c+4h^2+
 \max\{2n^2 h^{4/3},\ 2\exp[-h^{-2/3}/(2n)]\}.                          \tag{18}
$$
Consequently this is $o(h)$ uniformly on
$$
 0\le a\le h^{-\tau},\qquad 0\le\tau<1/6\quad(\tau\text{ fixed}).          \tag{19}
$$
The bounds work for arbitrary $U$, including a fixed nonzero $U/\sigma$. Equation (16) retains the full Gaussian density and applies near chain ends. For fixed $a>0$ and bounded shifts it is of order $h$: set the shifted difference to $hz$ in (15) and use the integrable majorant $4/(z^2+4)$. Equation (18) resolves this correction in absolute norm even through the short dephasing layer.

⟨1⟩1. The local comparison needed for coherence costs at most $\eta_c$ per one-site matrix element. Here are details that keep the velocity independent of $U,\sigma$. Cut the two boundary bonds of the interval about $i$, including their diagonal interactions. In the interaction picture of each model's full diagonal, a hopping term has norm at most one in hopping units, and support in $[l-1,r+1]$; the two spectator phases follow from the commutator in §8. The diagonal evolution of a one-site matrix unit before the hopping evolution is the same in both models and supported on $[i-1,i+1]$. At most six time-dependent hopping terms change, each by norm at most two, with supports at distance at least $L_c-3$ from $i$.

⟨2⟩1. For completeness, with a fixed test operator $D'$ on a defect support, the supremum of the commutator norm with evolved unit observables on a support $A'$ satisfies the integral recursion with initial term $2\|D'\|{\bf1}_{A'\cap\operatorname{supp}D'\ne\varnothing}$ and source $2\sum_{j:\,S_j\cap A'\ne\varnothing}\int C(S_j,s)\,ds$ for $S_j=[j-1,j+2]$. To see this, differentiate the evolved observable's commutator, keeping just the generators meeting its initial support (differentiate at the initial end of the two-parameter dynamics, or forward with fixed initial observable under Heisenberg conjugation). Jacobi's identity gives a commutator with the sum of those evolved generators acting on the current commutator, and terms with $[D',\alpha(B_j)]$ acting on the evolved observable. The first is a time-dependent unitary conjugation and preserves norm; the latter have norm at most $2 C(S_j,s)$ for unit hopping. Integrating gives the recursion, valid on every time subinterval and in either time ordering. Iteration counts ordered paths of overlapping supports; after the first term there are at most seven choices at each step, and there are at most six at the first. The remainder tends to zero since it is bounded by $2\|D'\|(14a)^m/m!$ with first factor rounded up to seven.

⟨2⟩2. Duhamel comparing the two evolutions inserts one of the at most six defects as $D'$ at a prescribed time. A nonzero path must bridge from the central three sites to that support; with the defect insertion included its length is at least $k_c$, since one support extends at most three sites. Indeed with $m-1$ ordinary terms it reaches at most distance $1+3(m-1)$ and must reach $L_c-3$. Ordered integration of $m$ times gives $a^m/m!$. Bounds $6$ for defects, $2$ for the initial commutator, $2$ for defect norm and $14$ for each regular step are dominated by the series defining $\eta_c$. Restriction to one side or a physical end can only remove terms. This yields the claimed $\eta_c$, also for disorder-dependent terminal diagonal conjugations since their norms are at most one. Taking increasing intervals proves existence of the local thermodynamic dynamics for each fixed $a$ by the same factorial bound (the diagonal part is defined locally).

⟨1⟩2. For each physical bond $j=(l,r)$ put $g_j=\min_{m=-1,0,1}|v_l-v_r+mu|$, and let $g$ be the minimum on incident bonds at $i$ (an empty minimum is infinity). For fixed fields and an initial eigenstate of $n_i$, the probability to change this bit is bounded by $\|[W,n_i]\|^2$. The dressed-observable computation of §8 step 2 bounds this by $[(4+20a)h/g]^2$. The sum of the incident isolated-bond flip probabilities for a fixed bath configuration is at most $8h^2/g^2$ by (15). On $g>w$, integrate these bounds. There are at most six shifted differences, each of density at most $f(0)$; $\int_{|x|>w}dx/x^2=2/w$. This gives the first term of (17).

⟨1⟩3. On $g\le w$ designate an incident active bond $j$ with $g_j\le w$, choosing the leftmost if needed. Let $\mathcal B$ contain all other hopping bonds meeting the at most four consecutive sites consisting of its endpoints and its exterior spectator bits. At most four such bonds exist. If any $k\in\mathcal B$ has $g_k\le\delta$, charge an exceptional event. Two distinct physical bond rows have Gram determinant at least one, also when they share a site. Summing the rectangle probabilities $(2/\pi)w\delta$ over at most $2\cdot4\cdot 3^2$ choices and paying two for the difference between a probability and a sum in $[0,2]$ gives the second term of (17). Otherwise every cut bond is nonresonant simultaneously for all spectator occupations.

⟨2⟩1. Delete just the hopping $V=-\sum_{k\in\mathcal B}T_k$, in units of $J$, leaving all diagonal interactions. Write $H/J=H'+V$, $H'=\mathcal D+B'$. With $\Omega_k$ as in §8 put $F=-\sum_{k\in\mathcal B}(\Gamma_k-\Gamma_k^*)/\Omega_k$. Then $[\mathcal D,F]=V$ and $\|F\|\le4h/\delta$. Each summand meets at most five hopping bonds, so $\|[B',F]\|\le40h/\delta$ and $\|VF\|\le16h/\delta$. The derivative of $e^{-i(a-s)H/J} F e^{-isH'}$ inserts $i(V+[B',F]+VF)$. Integrate it in the Duhamel expression with insertion $V$. The two endpoint terms and the two commutators/products give
$$
 \|e^{-iaH/J}-e^{-iaH'}\|\le (8+56a)h/\delta .
$$
No term in this bound scales with chain length or $\|{\cal D}\|$.

⟨2⟩2. In $H'$ both spectator occupations are conserved. Conditional on them, the bond is an isolated hopping block with its shifted energy difference. Couplings of a spectator to the remaining chain act only on that chain once its bit is fixed. For an occupation input the conditional probability of flipping bit $i$ is exactly the allowed transfer (15) on $j$, including zero for equal endpoint bits. The other incident bond, if present, contributes at most $4h^2/\delta^2$ in the sum of bond predictions. Squaring the unitary comparison costs at most twice its norm and the active event has probability at most $12f(0)w$. This proves the last term of (17). The proof applies directly at full length. Averaging diagonal bath configurations gives the two flip probabilities of the proposed channel within $E_p$: the active neighbour has initial probability $\nu$ for an upward flip and $1-\nu$ for a downward flip, independent of the two spectators. Reversal negates the same detuning, and (15) is even.

⟨1⟩4. Gauge covariance of the exact one-site map follows from conservation of total particle number and invariance of the bath under global phase rotations. The $10$ input matrix unit therefore has only a $10$ output coefficient. In a finite interval the mean of its $n$ Gaussian fields is independent of their centered differences and has variance $1/n$. Its Hamiltonian term is the mean times the conserved number (in disorder units). The charge-one coefficient consequently has modulus at most $\exp[-a^2/(2nh^2)]$ after averaging (the centered evolution is a channel with coefficient of modulus at most one). The diagonal Hamiltonian alone gives exactly (14), by averaging the site's Gaussian phase and the independent neighbour phases.

⟨1⟩5. For $a\le h^{2/3}$ the finite-interval coherence differs from (14) by at most $2n^2a^2$. The linear Duhamel term in hopping vanishes on tracing a diagonal bath: a single hop changes at least one bath bit between the bra and ket, and diagonal phases preserve that difference. The ordered second remainder in the interaction picture is bounded in trace norm by $(2n)^2a^2/2$; each hopping commutator has induced norm at most $2n$ and the remaining unitary channel preserves trace norm, also with an ancilla. For $a\ge h^{2/3}$ use step 4 and $|d_i(t)|\le e^{-a^2/(2h^2)}$. Replacing $d_i(t)$ by $d_i(t)\sqrt{1-S}$ costs at most $2a^2 e^{-a^2/(2h^2)}\le4h^2$. Adding the locality comparison gives (18)'s coherence error. On a reference-assisted input of trace norm one each of its four qubit blocks has trace norm at most one by compression. Each of the two diagonal inputs has output error of trace norm at most $2E_p$ by trace preservation; each off-diagonal has trace norm error at most $E_o$. The triangle inequality proves (18).

⟨1⟩6. With this choice of $L_c$, $k_c\ge200(1+a+\ell)$, $n\le2003+2000(a+\ell)$. By $m!\ge(m/e)^m$ and the successive-term ratio at most $1/2$, $\eta_c\le192(32ea/k_c)^{k_c}\le192h^{100}$. Under (19), the terms of (17) have powers at least $4/3-2\tau,\ 25/24,\ 31/24-\tau,\ 23/12$ respectively, all greater than one. In (18), $2n^2h^{4/3}=o(h)$ on the same window and $h^{-2/3}/(2n)$ grows faster than $\ell$. Thus the result is uniform in time on (19) and in volume. This argument proves neither an all-time reduced channel nor a positive-density plateau.

**Corollary (PROVED, local magnetization autocorrelation).** In the stationary product state $\varrho_\nu$ of density $\nu$, let
$$
 C_i(t)=\frac{\mathbb E\,\operatorname{Tr}\varrho_\nu(n_i(t)-\nu)(n_i-\nu)}
                  {\nu(1-\nu)}.
$$
Then $|C_i(t)-(1-S(a))|\le2E_p$. For $a=h^{-\tau}$, $0<\tau<1/6$, if $u\to u_0$ is finite,
$$
 \lim_{h\downarrow0}\frac{1-C_i(t)}h
   =\pi\sum_{j\ni i}\mathbb E_{\rm bits} f\big(u_0(n_{l-1}-n_{r+1})\big).
 \tag{19a}
$$
In the bulk at fixed $U/J$ the coefficient is $\sqrt\pi$, independent of $\nu$ for this *normalized* autocorrelation.

⟨1⟩1. Conditioning on the initial bit shows that the normalized covariance is the difference of the two conditional final occupations, i.e. one minus the upward and downward flip probabilities. This proves the error bound by (17), and also shows that the trace in the definition is real.

⟨1⟩2. In (16) set the shifted difference to $hz$. The Gaussian density converges under the integrable majorant $4 f(0)/(z^2+4)$, uniformly with respect to the bounded sine factor in the sense that the integral of the absolute density-replacement error tends to zero. Expand $\sin^2$ into its constant and cosine parts. On each half-line the substitution $x=\sqrt{z^2+4}$ takes the remaining integrable weight into an $L^1$ density on $[2,\infty)$: its endpoint singularity is proportional to $(x-2)^{-1/2}$ and its tail is integrable. The Riemann–Lebesgue lemma makes the cosine part vanish as $a\to\infty$; the constant part is $\int 2/(z^2+4)\,dz=\pi$. Equation (17) is $o(h)$ in the indicated window. This gives (19a), including the explicit bulk value $2\pi f(0)$.

## 10. Two disjoint hops and the interaction-dependent time cut

**Statement (PROVED in polynomial windows, at a fixed-patch plateau, and at the all-volume plateau subject to (L) on the stated coupling ray).** For hard-core particles on consecutive collinear sites take $X=\{0,3\}$, $Y=\{1,2\}$. Set $u=\gamma h^\alpha$, $\gamma\ne0$, $0\le\alpha\le1$, $u_0=\lim u$. Then
$$
 \lim_{h\downarrow0}\frac{\bar p_T(Y\mid X)}{h^2\ell}
   = e^{-u_0^2/4}\max(0,\min(\tau,1-\alpha)).
 \tag{20}
$$
At the plateau replace the last factor by $1-\alpha$. In particular the entire distance-two logarithm cancels at fixed $U/J$. At intermediate scaling the leading logarithm stops at $\tau=1-\alpha$, where $JT$ has the power of $|U|/J$. No nonzero order-$h^2$ equivalent is asserted at $\alpha=1$.

⟨1⟩1. Write $a_1=v_1-v_0$, $a_2=v_2-v_3$. They are independent with density $f$. The endpoint detuning is $\Delta=a_1+a_2+u$. The two common neighbours have gaps $a_1,a_2$ from $X$; outside these four configurations every first neighbour in the list (5) uses a physical site outside $\{0,1,2,3\}$. The products of hopping entries through the two common configurations have the same sign: the exchanges act on disjoint site pairs and commute, also for fermions since both operators have even fermion parity. Each product has modulus $h^2$.

⟨1⟩2. Use precisely the charts and integral bounds of §5, now with Gram determinant at most sixteen since the endpoint difference has squared norm four. Replace the conditional density constant $\sqrt{8/(2\pi)}$ by $\sqrt{16/(2\pi)}$ and the marginal density of $\Delta$ is still bounded by $f(0)$. In a common chart the two conditioning rows span the independent dipoles on bonds $(0,1),(3,2)$. Any dependent configuration must have one particle on each bond, so only the four displayed configurations occur. Suppose the chart is indexed by the first intermediate. Then $a_1=p_i$ or $p_i+\Delta$ and $a_2=\Delta-u-a_1$. If $s>\alpha$, $|u/p_i|\to\infty$ and only the first intermediate contributes on scale $g=h^2/|p_i|$. The weights of its two occurrences tend to $1/2$. Exactly the same conclusion for the second intermediate follows by interchanging $a_1,a_2$, a permutation preserving their joint density and both hopping products. If $s<\alpha$, then $a_2/p_i\to-1$ and $a_1/p_i\to1$ (with the roles reversed in the second chart). Their inverse denominators cancel in the off-diagonal of $K/g$, including the relative hopping sign from step 1. The limiting diagonal difference is affine in $z$ with slope one. Discard its possible single zero. The transfer tends to zero there.

⟨1⟩3. In an outside chart neither common row is in the conditioning span: a nonzero coefficient of its $p_i$ row would introduce an outside site, and the $\Delta$ row alone is not a single-bond dipole. For other dependent rows $\alpha'\Delta+\beta p_i+c u$ the argument of §5 step 3 applies for $s\ne\alpha$, since $u/p_i$ tends either to zero or to infinity in modulus and $\beta=0$ occurs only at the two endpoints. Thus the cutoffs, residual comparison, and dominated-convergence argument of §5 steps 3–7 apply with limiting off-diagonal zero in each outside chart. In a contributing chart the two-variable density tends to $f(0)f(u_0)$ by the change $(a_1,a_2)\mapsto(p_i,\Delta)$ of absolute determinant one. There are two distinct intermediates, two signs, the integral $\pi$ in $z$, and the allowed $s$ interval satisfies $s>\max(\alpha,1-\tau)$, $s<1$. This gives (20). The proof gives an actual vanishing coefficient in the cancellation regime; adding absolute path contributions would give a positive coefficient there.

## 11. From a landing to a distance event

**Statement (PROVED in the scope indicated).** In the 1D infinite hard-core chain launched at $\{0,1\}$, the probability of *exactly two* configuration hops of displacement (the graph distance of the final occupation from launch, irrespective of how many hops the evolution used) has coefficient at scale $h^2\ell$
$$
  \frac{4e^{-u_0^2/3}}{\sqrt3}[\tau]_0^1+
     e^{-u_0^2/4}\max(0,\min(\tau,1-\alpha))
 \tag{21}
$$
for $u=\gamma h^\alpha$ as in §10. Use the same plateau conventions and input as in (20). At fixed nonzero $U/J$ the second summand vanishes. For a general fixed-$N$ hard-core launch, at fixed $\kappa$ under (L), the plateau probability of *any displacement* is $h\sum_{Y\sim X}\pi f(0)+o(h)$, uniformly in volume. If a ray with fixed disorder-unit interaction satisfies (L), replace $f(0)$ termwise by $f(u[I(Y)-I(X)])$.

⟨1⟩1. Listing the first two layers gives first neighbours $\{-1,1\},\{0,2\}$ and exactly five second neighbours $\{-2,1\},\{-1,0\},\{-1,2\},\{0,3\},\{1,2\}$. The pair translations give two copies of (8). Reversing the central split transition and translating it gives §10; reversal preserves $|W_{YX}|$ by the symmetry of the real Hamiltonian. For $Y=\{0,3\}$ the unique common intermediate is $\{0,2\}$, with gap $p=v_2-v_1-u$ from launch, and $\Delta=v_3-v_1-u$. Both resonance values of the underlying differences are $u$, their covariance is 1 and their variances are 2, yielding the same density as in §5. In a common chart the two rows do not involve site 0, so a dependent configuration must retain that spectator and use only sites $1,2,3$ for the other particle. In a noncommon chart its extra row either changes occupancy at 0 or involves a site outside $1,2,3,0$; the intermediate row is then independent. This verifies both rank tests used in §5. For $0<\alpha<1$ in a noncommon chart the test $\beta p_i+c u$ has the limits in §10 step 3 off $s=\alpha$; the common-chart intermediate is still $p_i$ or $p_i+\Delta$. Reflection about the midpoint of the launch gives the fourth single-intermediate term. Adding the five coefficients proves (21). On finite open intervals containing all five landings the same computation holds: boundaries can delete only noncontributing terms.

⟨1⟩2. To justify the full escape sum in the second assertion, take $L=\max(3,\lceil\ell^2\rceil)$ and cut off landings outside the physical $L$-neighbourhood of the launch sites using the sum in (2) with the launch vector alone, without $q^{-1}$. This costs $o(h)$ uniformly in time. Inside are at most $D_L=[N(2L+1)^D]^N$ candidates. For each non-neighbour $Y\ne X$, use $P=\{X,Y\}$, $w=h^{9/10},\delta=h^{1/3},v_*=h^{11/10}$. Outside $|\Delta|\le w$ its contribution is at most $8f(0)b^2/w$ by (4). The region $|\Delta|<v_*$ costs $2f(0)v_*$. On the rest exclude a third configuration in the comparison box within $\delta$ of $E_X$, at cost $(2/\pi)[2N(2L+1)^D]^N w\delta$. Here no third row is parallel in a hard-core sector. When $w\le\delta/2$, the isolated $K$ is diagonal, with gap at least $v_*$, and §6 step 3 gives $e\le4b/\delta,r\le2b^2/\delta,d_*\ge\delta/2$. Apply (1) with these bounds and $q=h^4$, multiplying its deterministic error by $2f(0)w$, and adding (2) for the removed event. Each resulting bound, even after multiplication by $D_L$, is $o(h)$: the slowest powers in the first two terms are $h^{11/10}$, $w\delta=h^{37/30}$, and $w r/v_*$ is bounded by $2(2DN)^2 h^{22/15}$ (using the displayed values). Polylogarithmic factors do not affect these limits. For finite $h$ failed tests use probability one on the relevant event. This proves negligible *total* non-neighbour probability. Sum (9) over the at most $2DN$ direct landings. The time-uniform exterior summability justifies passing the plateau through this sum.

**One-sided plateau bounds without a localization threshold (PROVED).** For (8)–(11), (20) and (21) the proposed plateau coefficient is an unconditional, volume-uniform **upper** limit for each specified landing or exact shell, also on the moving-coupling rays. For a fixed hard-core launch, the coefficient $\sum_{Y\sim X}\pi f(\lim c_Y)$ is an unconditional **lower** limit for $(1-\Pi_{XX})/h$ when all $c_Y=u[I(Y)-I(X)]$ converge. In these statements use the graph's actual neighbours. The bounds have a finite-parameter version as follows.

⟨1⟩1. With the quasimodes of §3 let $I_j$ be the disjoint intervals of radius $G_*/3$ about $\lambda_j$ and let $P_j$ be their full spectral projections. Spectral calculus gives $\|(1-P_j)w_j\|\le e+3r/G_*$. Replace any unit $v\in P$ by $\widehat v=\sum_j\langle w_j,v\rangle P_jw_j$, of norm at most one by orthogonality and within $\sqrt m(e+3r/G_*)$ of $v$. Do so for both the launch and the readout. The plateau probability changes by at most $4\sqrt m(e+3r/G_*)$, by the unitary norm bound followed by squaring and time averaging. For the replaced vectors, the contribution from $I_j$ is the squared block mark times $\sum_{E\in I_j}\|\mathbf1_{\{E\}}(H/\sigma)w_j\|^4$, at most the squared block mark. This follows by the same Cesàro identity as §3 step 2; different intervals have disjoint atoms. Thus the finite-matrix plateau plus $4\sqrt m(e+3r/G_*)$ is an upper bound in the full volume. Only the support of the local quasimodes needs to be tested. Combining this bound with (4),(5) and the integrations in §§5–6 and 10 proves the asserted upper limits, with no tail estimate (2). In the cancellation case of (20) this proves the zero normalized plateau coefficient unconditionally.

⟨1⟩2. Apply step 1 to return at $X$, using the block for one incident hop and $\Delta=hz$. The complementary return loss is bounded below by the block's transfer plateau minus $4\sqrt2(e+3r/G_*)$. An explicit bound can be summed without counting a sample twice. Choose $K'>0$, $\delta=h^{1/3}$, $h(K'+1)\le\delta/2$, and write $d_X$ for the degree of $X$. For each incident $Y$ restrict to $|\Delta_Y|\le K'h$; discard any other incident detuning at most $K'h$ and any third configuration within one step of $\{X,Y\}$ with gap from $X$ at most $\delta$. There are at most $4DN$ third neighbours to test (enlarging this bound to $4DN+2$ is harmless). All discarded rows are independent of the selected row by the hard-core argument. The union cost per selected bond is at most $(2/\pi)K'h[(d_X-1)K'h+(4DN+2)\delta]$. On the retained event take $e=4b/\delta,r=2b^2/\delta,G_*\ge2h$. The events for different $Y$ are disjoint, and the loss on other samples is nonnegative. It follows that
$$
 1-\Pi_{XX}\ \ge\ \sum_{Y\sim X}h\int_{-K'}^{K'}
       f(hz-c_Y)\frac{2}{z^2+4}\,dz
 -d_X\!\left[\frac{2K'h}{\pi}\big((d_X-1)K'h+(4DN+2)\delta\big)
       +2f(0)K'h\,4\sqrt2(4b/\delta+3b^2/(h\delta))\right].
$$
For each fixed $K'$ divide by $h$ and let $h\downarrow0$, then increase $K'$ to infinity. This gives the stated effective one-sided counterpart to the all-time use of (L).

## 12. Checks

1. **Deterministic, exact.** From the project root run the following command.
   
       nice -n 10 python3 theory/large_t/scratch18/check.py

   On the $7\times7$ open square the script enumerates all $\binom{49}{2}=1176$ hard-core configurations. For each of the three geometries (adjacent translation, two outward hops by one particle, two disjoint inward hops), the numbers of first-neighbour chart entries and common intermediates are $(12,1),(14,1),(14,2)$. Integer Gram determinants verify every chart rank and the full list of dependent configurations in the common charts. The patch checks the geometry; the support argument proves it in all volumes.
2. **Closed form.** For the adjacent translation the Gaussian covariance has determinant 3. Its density at $(0,u)$ times $2\pi$ is $e^{-u^2/3}/\sqrt3$. For the disjoint hops each common chart pair sees independent Gaussian dipoles with determinant 4, hence $4\pi f(0)f(u)=e^{-u^2/4}$. At fixed $U/J$ the reciprocal sum through the two disjoint intermediates at zero total detuning has leading part $1/p+1/(-p)=0$; the exact symbolic check is in the script.
3. **Closed form.** For the bosonic endpoint, the script reproduces the cubic, cofactor 2, the zero-coupling rational kernel, and the two integrals $3\pi/8$ and $\pi$ in §§5–6. In particular (11) gives $3\sqrt\pi/16$ at $\kappa=0$. Independently, at zero interaction the two-boson transition in the restricted bond is the square of a single-particle transfer probability; averaging $\sin^4$ gives $3/8$ and the same $6/(z^2+4)^2$. This last identity checks the block algebra only. The lattice result uses §3 and the Gaussian row estimates.
4. **Spin commutators.** On seven sites the same script checks the signs and the spectator shifts in both local corrections exactly on all 384 oriented hopping transitions, with integer fields and interaction chosen to avoid zero denominators. These are identities at deterministic arguments, independent of any use of Gaussian probabilities.
5. **Norm and density checks.** At $t=0$ the channel in §9 is the identity. Both the approximation and the exact channel preserve the one-site state of density $\nu$: the full product state is proportional to a function of total number in each finite volume. At $U=0$, (14) reduces to Gaussian dephasing and each incident bond sees the unshifted $N(0,2)$ density. No disorder sampling was used.

## 13. What failed and what is there instead

- Conditioning on all configuration energies but one can determine the remaining energy exactly. On two disjoint bonds the four diagonal energies satisfy $E_X+E_Y-E_{C_1}-E_{C_2}=u$ in the setting of §10. Thus replacing physical-site randomness by independent Gaussian energies on configuration space already changes the leading answer at distance two. The proof uses the rank of the physical-site difference rows and adds amplitudes before squaring.
- The one-particle excursion-volume coefficient is specific to its geometry. A single intermediate yields a logarithm with a shifted Gaussian density, disjoint paths can cancel its entire coefficient, and multiple bosonic occupations can carry order-$h$ population across many configuration hops. Even the hard-core examples in (8) and (20) distinguish paths at the same distance with the same interaction and statistics.
- (3) and (13) both have a time multiplied by a residual. At fixed particle number the all-time argument replaces the former by a probability estimate for spatial tails and a spectral atom. At positive density the number of potential local configurations grows exponentially with the interval length. The fixed-$N$ Hausdorff correlator gives no useful control uniform in density or chain length. To carry the dressed-observable proof to all times one would need, for example, exact conserved local approximants $L_i^{\rm cons}$ with $\mathbb E\|n_i-L_i^{\rm cons}\|\to0$ uniformly in length: then the two replacements cost at most twice that expectation for every time. Neither such a localization estimate nor all-time control of the one-site coherences is supplied by (13). This identifies a sufficient missing estimate for this route, not a necessity theorem for every possible proof.
- For the infinite-volume plateau the input (L) is qualitative. A numerical $A_*,\mu_*,h_*$ valid together on the desired ray would turn (2) and the displayed integrals into an all-volume, finite-$h$ error bound. None of the numerical constants of this report is a replacement for that missing triple.

## 14. What to do next

1. **70% subjective odds** that for fixed $0<|U/J|<\infty$ the disjoint-hop probability in (20) has a positive order-$h^2$ plateau. A concrete missing estimate is uniform integrability at scale $h^2$ outside the two-bond resonance: for $X,Y$ of §10, show that $\lim_{K\to\infty}\limsup_{h\downarrow0} h^{-2}\mathbb E[{\bf1}_{\max(|a_1|,|a_2|)>Kh}\sum_E |\langle Y,\mathbf1_{\{E\}}(H)X\rangle|^2]=0$, or compute the additional mass if this limit is nonzero. Equation (5) alone loses a logarithm.
2. **60% subjective odds** for a general fixed-distance classification in terms of occupation-difference ranks, effective matrices on tied configurations and cancellation of virtual paths. At distance three the commutator expansion can revisit a small denominator. A dominating bound after grouping these repeated rows is missing; the distance-two chart argument does not prove an arbitrary-distance spline.
3. **75% subjective odds** that the order-$h$ one-site population part of (16) persists through $Jt=h^{-1/3}$ at fixed $U/J$. A local proof would need to control shifts of the resonant bond's frequency over that time. The diamond estimate also needs charge-one coherence control. The time-growing localization length and a positive-density infinite-time magnetization plateau are separate questions.
