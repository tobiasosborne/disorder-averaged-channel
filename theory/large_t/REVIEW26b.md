# REVIEW26b — Referee report on the added steps in the qc nodes

I read the project rules, the qc transcription audit, and the relevant passages of REPORT26, REVIEW26 and the cited nodes. I checked the listed additions and standard facts, with the local transcription discrepancies in §5. This is a supplemental review under rule 7. Step numbers with a second level are identified by their enclosing step. The proofs of the standard facts below are supplied directly.

## 1. Finite Kraus rank and the erasure completions

**Verdict — CORRECT as written**, with the finite environment understood as one that can be chosen. In `qc-conditioned` step 1.4 the decoded channel has input and output dimension $2$. Its unnormalised Choi matrix has size $4\times4$, so the construction in §4(a) gives at most four Kraus operators and an environment of dimension at most four. In step 2.2 under step 1.5, $\mathcal Z_d\tilde{\mathcal E}$ has input dimension $2$ and output dimension at most $d+1$, so its environment can have dimension at most $2(d+1)$. A nonminimal dilation may have a larger environment. Antidegradability transfers between dilations by the environmental compression and fixed-state replacement in §4(a). The same dimension argument applies to the half-plane truncations.

The literal hypothesis of `j-definitions` (f) is satisfied in both steps. Finite dimension of the receiver and environment is unnecessary for the conclusion within the finite-input setting. Let $\rho_{\mathsf R\mathsf B\mathsf E}$ be the pure output of a dilation on a purified input, with $\mathsf R$ finite dimensional and $\mathsf B,\mathsf E$ separable. Project the two latter systems onto increasing finite-rank subspaces and normalise the resulting pure vectors. The vectors and their reduced states converge in norm and trace norm, respectively. For each finite approximation,
$$
 I(\mathsf R:\mathsf B)+I(\mathsf R:\mathsf E)=2H_{\mathrm{vN}}(\mathsf R)
$$
by equality of the entropies of complementary subsystems of a pure state. The conditional-entropy continuity bound in `j-definitions` (g)(i), together with finite-dimensional entropy continuity on $\mathsf R$, passes this identity to the limit. The antidegrader gives $I(\mathsf R:\mathsf B)\le I(\mathsf R:\mathsf E)$ by data processing. Thus $I_c=I(\mathsf R:\mathsf B)-H_{\mathrm{vN}}(\mathsf R)\le0$. Tensor powers use the tensor product of the antidegrading map, and `j-definitions` (d) yields $Q=0$. This also gives a direct proof of the quantum-capacity conclusion for the two completions.

The proof in the node takes the finite-output route. The two marginals of the broadcast (2) are the same completion, and its third term is CP since $I-2\mathcal E^*(I)\ge0$, with the same inequality for $\mathcal E_{\mathrm h}$. Postprocessing both marginals with $\mathcal Z_d$ preserves the broadcast property. Hence every truncated channel is antidegradable by `qc-reduction` (a) and has $Q=0$ by `j-definitions` (f). The truncation convergence proved in `j-definitions` step 1.2 gives $Q=0$ for each completion. For the untruncated completions, Eve can simulate Bob on the entire block by applying the antidegrader on each use. If $K$ is the equiprobable message count, Bob's error is $\varepsilon$, and $\delta=K^{-1}\sum_j\|\mathfrak e_j-\mathfrak e\|_1$ in the convention of `qc-upper`, reliability and secrecy give $1-\varepsilon\le1/K+\delta$. In fact the simulation followed by Bob's decoder is a guessing measurement on Eve's system. Its success on a common Eve state is $1/K$, and replacing that state by the actual message states adds at most $\delta$. As $\varepsilon+\delta\to0$, $K=1$ for all sufficiently large blocks. This proves $P_{\mathrm{priv}}=0$ without a private coding theorem or finite complement. Part (c) follows from the same finite-dimensional application of (f), since a broadcast of the row channel would decode to a broadcast of the qubit channel with $I_c\ge y_\ast>0$.

## 2. Monotonicity of the bounds used beyond the first row

**Verdict — CORRECT as written.** The use is `qc-conditioned` step 2.3 under step 1.1. Hold $a,s,l_0$ fixed while moving the row. For $j\ge1$, $a^2/(j+1)$ and $2/(j+2)$ are nonincreasing, and the exponential and square root are increasing on their arguments. For an instant $u_j=v_j=0$ and $\varkappa_j=1$. For a window the product $(2j+2)(2j+3)$ increases, as do $2j+2$ and $2j+1$, hence $u_j$, $v_j$ and $\varkappa_j=(2j+1)^{-1}$ decrease. All the multipliers in the displayed $e_j,m_j$ of `qc-row` (1) are nonnegative. It follows that $e_{L+k}\le e_L$, $m_{L+k}\le m_L$, $\mathsf k_{L+k}\le\mathsf k_L$ and $\varkappa_{L+k}\le\varkappa_L$ for $k\ge0$, including the bond case $l_0=0$. Each bound concerns the tilted law of its own row in the window case.

For either time law the mass bound from the rms triangle inequality is $|c_{L+k}|^2\varkappa_{L+k}(1+e_{L+k})^2$. The factorial ratio gives $|c_{L+k}/c|=\prod_{j=1}^k a/(L+j)\le\mathsf q^k$. Orthogonal row projections make the positive half-plane mass the sum of row masses. Summing from $k=0$ gives the upper bound in (1). Summing from $k=1$ and using the first-row lower bound gives the claimed relative tail bound with the factor $\mathsf q^2/(1-\mathsf q^2)$. The cutoff $\mathsf q\le1/131072$ and $e_L<1/64$ suffice for the strict $1/30$ bound. This argument bounds the row masses by decreasing envelopes.

## 3. The two computations in qc-distillable

**Step 1.3 — CORRECT as written.** The expansion of the Bell overlap gives $2\vartheta=\omega_{11,11}+\omega_{22,22}+2\Re\omega_{11,22}$. The witness is half of $\omega_{12,12}+\omega_{21,21}-2\Re\omega_{11,22}$. Since the sum of all four diagonal entries is one, this equals $1/2-\vartheta< -15/32$ when $\vartheta>31/32$. Display (3) uses a valid weak inequality.

**Step 1.7 — CORRECT as written.** Here $a>0$, and for $x>0$,
$$
 \frac{d}{dx}\log((a/x)^x)=\log(a/x)-1.
$$
It is nonpositive exactly for $x\ge a/\mathrm e$ and negative above that endpoint. The cutoff (1) gives $L\ge65536(1+a^2)\ge131072a$, so the whole comparison interval $[D_i,D_{\max}]$ is contained in $[L,\infty)\subset[a/\mathrm e,\infty)$. With the integer $D_i\ge1$, $D_i!\le D_i^{D_i}$, hence $|c_i|\ge(a/D_i)^{D_i}\ge(a/D_{\max})^{D_{\max}}$. The harmonic mean $2/(|c_1|^{-2}+|c_2|^{-2})$ is at least the smaller squared modulus. Combining $\varkappa\ge1/(2L+1)$ and $1-e_L>63/64$ with (4) gives the stated coarse lower bound.

## 4. Standard facts

### (a) Normal Stinespring dilation, transfer between complements, and Choi reconstruction

**Verdict — CORRECT** for the dilation and transfer uses. **CORRECT AFTER REPAIR** for the wording of `qc-reduction` step 2.4 under step 1.4. The construction uses the unnormalised operator $n\Theta$, and the channel's normalised Choi state is $\Theta$.

The exact uses are as follows.

- `qc-reduction` step 1.1 uses existence for the original channel and its broadcast, and uniqueness to transfer the antidegrader to a specified environment. The input is finite dimensional and both possible receivers are separable. The node proves the broadcast equivalence using those facts and describes the fixed-state extension.
- `qc-reduction` step 2.4 under step 1.4 uses finite-input Choi reconstruction for the positive trace-class extension on a separable double receiver, and step 1.10 uses its unnormalised version. Step 2.4 gives the rank-one construction in outline. The formula, trace condition and distinction between the two normalisations are explicit below.
- `qc-conditioned` steps 1.4 and 2.1 and 2.2 under step 1.5 invoke the broadcast equivalence. Steps 1.4 and 2.2 use the finite Kraus rank consequence. Step 2.3 invokes `qc-upper` (c) with the full complementary output. Those facts are not separately proved in `qc-conditioned`.
- `qc-vacuum` statement before (a) and step 2.2 under step 1.1 use a dilation of the **antidegrader**, with separable, possibly infinite-dimensional input $\mathcal E=L^2(\mathbb R^{\mathbb Z^2},\mathbb P)$ and separable output. This $L^2$ is separable since product cylinder sets with rational endpoints give a countable generating algebra. The node already has the direct channel's explicit field dilation. It invokes existence for the antidegrader and describes the extension from the minimal environment.
- `qc-upper` step 1.1 uses the positive Choi operator criterion for a CP **difference**, so no unit trace or trace-preservation hypothesis applies to that difference. The node gives the rank-one argument in outline. Step 2.1 under step 1.3 uses local purifications of the encoder and decoder and a channel dilation, and step 2.4 there uses the complementary output of a normal channel. The encoder has finite-dimensional input for the coherent code and the decoder may have separable input. The node invokes these dilations. Step 1.4 gives its own common field/time isometries.
- `qc-mixed` step 2.1 under step 1.3 uses `qc-reduction` (a) and a finite complement for the comparator. The physical receiver can be taken to be the $N$-dimensional range of the box projection, so the Kraus rank is at most $nN$ by the same construction. The proof does not give the rank argument. Embedding the box receiver isometrically in the plane preserves the nonzero spectrum of the output and hence the entropy calculation in step 2.2.

**Proof of normal Stinespring existence.** Let $\mathsf A,\mathsf B$ be separable Hilbert spaces, and let $\phi:\mathcal B(\mathsf B)\to\mathcal B(\mathsf A)$ be a normal CP map. For a channel on trace-class operators use its unital adjoint as $\phi$. Put the sesquilinear form $\langle X\otimes a,Y\otimes b\rangle=\langle a,\phi(X^*Y)b\rangle$ on the algebraic tensor product and extend by linearity in the second argument. Complete positivity makes the form positive. Divide by the null space and complete to a Hilbert space. Left multiplication defines a bounded representation $\pi(C)$ with norm at most $\|C\|$. Indeed the matrix with entries $X_i^*(\|C\|^2I-C^*C)X_j$ is positive, so applying $\phi$ entrywise bounds the squared norm after left multiplication by $\|C\|^2$ times the original squared norm. With $Va=[I\otimes a]$ one has $\phi(C)=V^*\pi(C)V$, and $V^*V=\phi(I)$.

For matrix units $F_{ij}$ of an orthonormal basis of $\mathsf B$, write $P_m=\sum_{i\le m}F_{ii}$. Normality gives $\pi(P_m)\to I$ strongly. For a finite sum of algebraic tensors the squared norm of its image under $I-\pi(P_m)$ is a sum of matrix elements of $\phi(X_i^*(I-P_m)X_j)$, each tending to zero by ultraweak continuity on bounded operators. Density gives the assertion on the completion. Set $\mathsf K=\pi(F_{11})\mathsf H$, where $\mathsf H$ is the completed space. The maps $b_i\otimes\eta\mapsto\pi(F_{i1})\eta$ are isometries with orthogonal ranges spanning $\mathsf H$, and multiplication of matrix units shows that $\pi(C)$ becomes $C\otimes I_{\mathsf K}$. The environmental slices $(\langle b_i|\otimes I)Va$ have dense linear span in $\mathsf K$ since the span of $\pi(C)Va$ is dense in $\mathsf H$. Countably many slices with $a$ from a basis of $\mathsf A$ suffice, so $\mathsf K$ is separable. If $\phi$ is unital, $V$ is an isometry and the trace-class channel is $X\mapsto\operatorname{Tr}_{\mathsf K}VXV^*$.

**Proof of uniqueness and transfer.** For two dilations of the same adjoint map, the Gram matrix of the slices agrees, since
$$
 \langle(\langle b|\otimes I)V a,(\langle c|\otimes I)V d\rangle
    =\langle a,\phi(|b\rangle\langle c|)d\rangle .
$$
Sending the slices of one dilation to the corresponding slices of the other defines a unitary between their closed spans. In a minimal dilation these spans are the full environments. In nonminimal dilations extend the identification by zero on the orthogonal complement of the source span to get a partial isometry $W$. The dilation vectors and complementary states are supported on the corresponding environmental spans. The map
$$
 Y\longmapsto WYW^*+\operatorname{Tr}[(I-W^*W)Y]\tau
$$
with any fixed state $\tau$ on the target environment is normal and CPTP. It transfers the complementary output exactly and so transfers an antidegrader by composition. This also proves independence of the operational secrecy criterion from the environment chosen, since complementary outputs can be transferred in both directions.

**Proof of finite-input Choi reconstruction.** Let $T\ge0$ be trace class on $\mathbb C^n\otimes\mathsf B$, with the reference first. Write $T=\sum_r|u_r\rangle\langle u_r|$ by spectral decomposition, absorbing nonzero eigenvalues into the vectors. Define $A_r|i\rangle=(\langle i|\otimes I)u_r$. Then $T_{ij}=\sum_r A_r E_{ij}A_r^*$, and $\sum_r A_r^*A_r=(\operatorname{Tr}_{\mathsf B}T)^{\mathsf T}$, in the reference basis. The sum of the squared Hilbert–Schmidt norms of the $A_r$ is $\operatorname{Tr}T$. Thus $X\mapsto\sum_r A_r X A_r^*$ converges in trace norm, including on tensoring with the identity on any separable memory, by the bound $\|A_r\|^2\|X\|_1$ on each summand. It is CP, its adjoint is normal, and the block formula determines it uniquely. It is trace preserving when $\operatorname{Tr}_{\mathsf B}T=I$. Conversely, a channel gives a positive $T$ by applying it to the second factor of the unnormalised maximally entangled vector projector, and the trace-preserving condition gives $\operatorname{Tr}_{\mathsf B}T=I$. For the normalised convention take $T=n\Theta$ for a state $\Theta$ with reference marginal $I/n$. Partial traces on the output give the Choi operators of the marginal channels. When $\dim\mathsf B=d$, the rank of $T$ is at most $nd$. The resulting Kraus family gives an isometry with that many environmental coordinates for a channel.

**Replacement for `qc-reduction` step 2.4 under step 1.4.**

```tex
\pf The reference marginal of $\Theta$ is $I/n$. Write the positive
trace-class operator $n\Theta=\sum_r\lvert u_r\rangle\langle u_r\rvert$
with the eigenvalues absorbed into the vectors. Set
$A_r\lvert i\rangle=(\langle i\rvert\otimes I)u_r$. The channel is
$X\mapsto\sum_r A_r X A_r^\ast$: the Kraus sum converges in trace norm
since $\sum_r\norm{A_r}_2^2=\Tr(n\Theta)=n$, and
$\sum_r A_r^\ast A_r=(\Tr_{\mathsf B\mathsf B'}n\Theta)^{\mathsf T}=I$.
Its normalised Choi state is $\Theta$, by the block formula
$(n\Theta)_{ij}=\sum_r A_r E_{ij}A_r^\ast$. Both marginal Choi states
are $\Gamma_u$, so both marginal channels are $\mathcal N_u$.
By (a), $\mathcal N_u$ is antidegradable.
```

### (b) Unitary extension after padding the shield

**Verdict — CORRECT as written.** `qc-upper` step 2.2 under step 1.3 invokes the extension of a partial isometry between the Schmidt supports of two purifications of the same state on Eve's separable space. The node states the padding and does not prove the extension. The Uhlmann characterisation in `in-assisted` (b) supplies the optimisation of overlaps.

Fix an orthonormal list $e_i$ of eigenvectors of Eve's density operator for its positive eigenvalues $\lambda_i$. A purification on a joint shield and Eve has the expansion $\sum_i\sqrt{\lambda_i}s_i\otimes e_i$, with $\{s_i\}$ orthonormal, since its Eve matrix elements are $\lambda_i\delta_{ij}$. All components on the kernel of the density operator have zero squared norm. A second purification has the same expansion with an orthonormal list $t_i$ on its shield. The isometry $s_i\mapsto t_i$ extends to a unitary between the closed spans. The idle space can be added by adjoining a countably infinite-dimensional local ancilla in a fixed unit vector. Each original support then has a countably infinite-dimensional orthogonal complement in the common padded shield. Mapping an orthonormal basis of one complement to an orthonormal basis of the other gives a unitary extension. The same proof works when the original shields were different separable spaces, after embedding them in the common shield with infinite-dimensional unused subspaces.

For the application keep the actual correctly projected purification of $\mathfrak b_j$ and one fixed purification of $\mathfrak e$ in the padded shield. For $p_j>0$, embed a pair of purifications from the overlap optimisation in an infinite-codimension subspace of the same shield. A shield unitary sends the optimising purification of $\mathfrak b_j$ to the actual one. The optimising purification of $\mathfrak e$ carried along by this unitary still has an infinite-dimensional complementary subspace. A second shield unitary $V_j$ sends the fixed purification of $\mathfrak e$ to it. A phase makes the overlap real and nonnegative. Choosing overlap within $\delta_k/2$ of $F_{\mathrm{rt}}$, with $\delta_k=1/k$, gives squared vector error at most $2(1-F_{\mathrm{rt}})+\delta_k\le\|\mathfrak b_j-\mathfrak e\|_1+\delta_k$, using the fidelity inequality in the node. Adding the projection error by the squared triangle inequality gives at most $4(1-p_j)+2\|\mathfrak b_j-\mathfrak e\|_1+2\delta_k$. For $p_j=0$ the squared distance between unit vectors is at most $4=4(1-p_j)$. Averaging over the mutually orthogonal labels gives vanishing squared error as claimed.

### (c) The bilateral Pauli twirl

**Verdict — CORRECT as written.** `qc-distillable` step 2.1 under step 1.5 uses the twirl on the postselected two-qubit state. `qc-conditioned` step 1.2 uses it on the deterministically decoded two-qubit state, and step 1.3 reuses that entropy argument. Both nodes invoke the diagonalisation and overlap identity. The twirl in `qc-conditioned` is used as an entropy comparison. Conditional entropy of the decoded state is invariant under each local unitary and can only increase under their mixture. The concavity used there follows from the binary mixture assertion in `j-definitions` step 1.6 by iterating the mixture.

Use the average of conjugation by $I\otimes I,X\otimes X,Z\otimes Z,(XZ)\otimes(XZ)$ with uniform probability $1/4$. The two generating involutions $X\otimes X$ and $Z\otimes Z$ commute. The four Bell vectors have distinct pairs of eigenvalues $\pm1$, so in the average every off-diagonal entry between distinct Bell vectors cancels. All four diagonal entries are preserved. In particular the overlap with the specified $\Phi^+$ is preserved and the receiver marginal of the average is $I/2$. Either party can sample the common two-bit index locally and send it to the other, followed by the two local unitaries. For `qc-distillable`, Bob can send it with his success flags, before hashing. The hash then acts on the twirled state, with the twirl indices discarded from its input.

### (d) Success selection, one-way hashing and the two-way rate

**Verdict — CORRECT as written.** The locations are `qc-distillable` steps 2.1 and 2.2 under step 1.5, and step 1.6 for copies of the Choi state. The node constructs the two-way protocol and invokes `in-assisted` (a) for the hashing theorem. Its hypothesis is independent copies of a Bell-diagonal state of two qubits. The rate in nats per copy can approach $\log2-H_{\mathrm{cl}}(\varsigma)$ from below. The full-text passages supporting the input theorem are identified in REVIEW26 and `in-assisted` (a). The argument here uses that recorded input.

Independent uses with the same weighted preparation and the same success instrument give independent flagged trials. Conditioned on any full string of flags, the kept successful systems are in a product of the same conditional state $\omega$. Selecting the first $\lfloor kq\rfloor$ successes for any $0<q<p_{\mathrm{succ}}$ preserves that product on every nonabort flag string. Use independent random Pauli indices across kept pairs. Conditioned on nonabort, the state submitted to hashing, after discarding all the other registers, is an independent product of the Bell-diagonal average from §4(c). Its entropy satisfies $H_{\mathrm{cl}}(\varsigma)\le H_2(1-\vartheta)+(1-\vartheta)\log3\le H_2(1/32)+(\log3)/32$.

For each fixed $0<y<y_\ast$, hashing achieves $y$ nats per kept pair with error vanishing as $\lfloor kq\rfloor\to\infty$. The probability of fewer than $\lfloor kq\rfloor$ successes tends to zero by the law of large numbers. On abort a fixed output of the target register size can be substituted, adding at most the abort probability to the trace half-distance. The overall rate approaches $qy$ nats per use. Taking $q\uparrow p_{\mathrm{succ}}$ and $y\uparrow y_\ast$ in the supremum yields $p_{\mathrm{succ}}y_\ast\ge\mathsf p_\ast(1-e_L)^2y_\ast$. Bob's reverse success message, twirl coordination, and the one-way hashing messages are all allowed by the two-way definition. For step 1.6 Alice can first communicate the reference-filter flags. The two stages have joint success probability $p_F p_{\mathrm{succ}}$ on each copy and the same conditional kept state. This gives the additional factor $p_F$ in (d).

## 5. Other transcription details and proof additions

### qc-reduction (f), the grid for the gluing constant

**Verdict — CORRECT AFTER REPAIR.** REPORT26 §8 imports the constants of `j-box` (a). The transcribed explicit formula treats $\mathcal Y$ as a set unless multiplicity is specified. The vectors $(1,\ldots,1)$ and $(2,\ldots,2)$, for instance, give the same normalised $f$ and must each contribute a summand. The Gram operator used in `j-box` counts all $4^{N_0}$ grid points. The gluing inequality keeps its form, with the originally cited constant. Replace the sentence defining the constants by the following.

```tex
Let $\mu_{N_0},c_{N_0}$ be the constants of \nref{j-box}\,(a) for
$\Lambda_0$ and $h$. For $x\in\{1,2,3,4\}^{N_0}$ put $f_x=x/\norm x_2$,
and let $\gamma^2$ be the smallest eigenvalue on
$\operatorname{Sym}^3\ell^2(\Lambda_0)$ of
\[
 4^{-N_0}\sum_{x\in\{1,2,3,4\}^{N_0}}
 \lvert f_x^{\otimes3}\rangle\langle f_x^{\otimes3}\rvert .
\]
Then $r_0=\min(1,h\gamma/(512N_0^2))$,
$\mu_{N_0}=(\gamma^2/4)[2r_0M\ee^{-(16h+r_0)^2/2}]^{N_0}$, and
$c_{N_0}=\sqrt{\lambda_{\min}(\mathsf T_\ast\mathsf T_\ast^\ast)}$,
where $\mathsf T_\ast:\mathrm{Herm}(\operatorname{Sym}^3)\to
\mathrm{Herm}(\operatorname{Sym}^2)$ is the partial trace in
orthonormal Hilbert--Schmidt coordinates. Both constants are positive.
```

Keep the preceding definition of $U_0$ in the statement. In step 1.10 the instruction to add the two tail operators directly to $X$ omits its input compression. $X$ in step 1.9 acts on the full finite-box symmetric cube, while the two tail operators have reference $\ell^2(S)$. **CORRECT AFTER REPAIR** with the following replacement. The factor $2$ in the sufficient test stays as stated.

```tex
\pf Put $P=\one_S\otimes I\otimes I$ on the finite-box triple space,
and start from $PXP$ on the reference $\ell^2(S)$ and the two box
receivers. Embed both receivers in the plane. Add $\mathcal D_t$ on
the reference and first receiver tensored with
$\lvert x_\flat\rangle\langle x_\flat\rvert$ on the second receiver,
and add its receiver swap. The resulting operator is positive and
has two equal receiver marginals. Each is the core marginal
$U_0+\mathsf E$ of $PXP$ plus
$\mathcal D_t+Z_t\otimes\lvert x_\flat\rangle\langle x_\flat\rvert$.
By the definition of $\mathsf E$ this sum is exactly $\mathcal C$,
including the cross entries $\mathsf X_{12}$. Its reference marginal
is therefore $I$ in the unnormalised convention, so Choi
reconstruction gives a trace-preserving broadcast channel.
By (a), $\mathcal N_u$ is antidegradable.
```

### qc-reduction, the kernel and flag coefficients

**CORRECT AFTER REPAIR** for two local proof references or descriptions. In step 1.2 the kernel claim is cited as `qc-vacuum` (a), whose full statement is under quantification over antidegraders and assumes an instant and $n\ge2$. The unconditional calculation in its proof is what is needed. It also applies samplewise before averaging windows. For $n=1$ every listed antisymmetric vector is zero. Replace step 1.2 with the following.

```tex
\pf Use the sample kernel calculation of \nref{qc-vacuum},
step $\langle2\rangle1$ of step $\langle1\rangle1$. For any sample
propagator $U$, the Choi vector
$n^{-1/2}\sum_{j\in S}\lvert j\rangle_{\mathsf R}U\lvert j\rangle$
contracts against $\lvert i,k\rangle-\lvert k,i\rangle$ to
$n^{-1/2}(U_{ki}-U_{ik})=0$ by transpose symmetry. Thus the
antisymmetric vectors are in the kernel after disorder averaging,
and also after averaging the sample time for a window. Truncation
$\mathcal Z_m$ retains $S$ and preserves the kernel. The plateau
vectors have symmetric coefficients on $S\times S$, since there
they have entries $\psi_\lambda(i)\psi_\lambda(k)$ with real
$\psi_\lambda$. Hence the kernel property also holds for
$\Gamma_{\infty,m}$ where defined. If a positive state $\Theta$
has either marginal equal to $\Gamma_{u,m}$, the corresponding
projection $\Pi^-_{\mathsf R\mathsf B}$ or
$\Pi^-_{\mathsf R\mathsf B'}$ has expectation zero in $\Theta$.
For a projection $\Pi$ this entails $\Pi\Theta^{1/2}=0$ by
$\Tr(\Theta\Pi)=\norm{\Pi\Theta^{1/2}}_2^2$. Two such marginals
therefore force support in $\mathscr S_m$.
```

In step 2.4 under step 1.3 the flag formula in statement (c) is correct. The parenthesis in the proof referring to diagonal blocks should refer to all reference blocks. The tail estimate follows from the operator-norm Dyson majorant applied before choosing the launch superposition. Replace the step with the following.

```tex
\pf The retained entries of $\Gamma_{u,m}$ are the plane Choi
entries $\E[f_{xi}\overline{f_{yj}}]/n$. The trace of its $ij$
reference block is $\delta_{ij}/n$, so the $ij$ entry on the
flag is $\delta_{ij}/n$ minus the sum of the retained same-site
entries in that block. The compression creates no coherences
between a retained site and the flag. The plateau entries are the
four-point moments of \nref{d-structure}\,(c) divided by $n$.
The ordered-hop expansion of \nref{d-hopping}, step
$\langle1\rangle1$, uses the factor
$\exp[-\sigma^2\sum_x(l_x-l'_x)^2/2]$ for physical dwell times.
Its operator-norm remainder beyond $k$ hops is at most
$R_k=\sum_{j>k}(4hu)^j/j!$ by $\norm A\le4$, uniformly on a
window. Each exact column has norm one and each column error
has norm at most $R_k$, so expanding the product of two
truncated columns changes an unnormalised entry by at most
$2R_k+R_k^2$. The terms with at most $m$ hops from any launch
are supported in $\Lambda_m$, so the plane propagator followed
by projection outside $\Lambda_m$ has norm at most $R_m$ on
the input subspace. The escaped mass is therefore at most
$\min(1,R_m^2)$ for every input state, including the maximally
mixed input used for the Choi state. The kernel compression
uses only coordinate equalities.
```

The support implication added in step 1.7 is **CORRECT as written**. If $0\le D\le C$ and $Cv=0$, then $0\le\|D^{1/2}v\|^2\le\langle v,Cv\rangle=0$, so $Dv=0$. Apply this to $D=\mathcal D_t$ and $D=\mathcal C-\mathcal D_t$. The blank term has the same antisymmetric kernel because its output is at $x_\flat\notin S$. The two-sector support condition and the generality of (a) agree with the referee's argument. There is no separate repair to REVIEW26 item 4.

### qc-upper, Choi terminology and the energy event

**CORRECT AFTER REPAIR** for the wording of step 1.1. The trace of $nI_{\mathsf R}\otimes Z_+$ is $n^2\operatorname{Tr}Z_+$, which can even be zero. The normalised convention divides the unnormalised Choi operator by $n$. Replace the sentence identifying the added map by the following.

```tex
The operator $nI_{\mathsf R}\otimes Z_+$ is the Choi operator
in the normalised convention of the CP map
$X\mapsto n^2\Tr(X)Z_+$. Its trace and the preparation weight
are both $n^2\Tr Z_+$.
```

Step 1.2 uses that an EB call preserves separability between the two labs, including separable memories. **CORRECT as written** for that inference. The node uses a measure-and-prepare description from the two sources. One can also prove the needed implication directly from the finite-reference EB definition in `d-structure`: for a product across the labs, apply the call to the sent register and the identity to the local sending memory. Finite-rank compression of that memory followed by the trace-norm limit gives a separable state of the memory and receiving output. Tensoring with the other party's old state, taking convex combinations, and using continuity on the trace-norm closure prove the claim for every separable input across the labs. The comparators here are normal trace-preserving channels. The same argument applies before the privacy test in step 2.3 under step 1.3. That test can be evaluated on the laboratories' reduced state, since its operator on Eve is the identity.

**CORRECT AFTER REPAIR** for the good-energy probability written in step 1.6. The estimate from covering is for the intersection with the good-energy event, as stated in REPORT26 §7 step 6. The layer-cake calculation and $G_N$ are correct. Replace the passage from the probability bound through the layer-cake estimate by the following, with the sample trace-norm argument and the subsequent assembly retained.

```tex
Let $\mathcal A_{\rm en}$ be the event that the spectrum lies
in $[-K_s,K_s]$. The bad-energy probability is at most $2Ns^{-3}$
by the Gaussian cutoff. For $0<\mathsf m\le1$, on
$\mathcal A_{\rm en}$ any pair of levels with spacing below
$\mathsf m$ is captured by one of at most $2K_s/\mathsf m+2$
intervals of length $2\mathsf m$, with endpoints on a mesh of
size $\mathsf m$. The factorial moment bound of
\nref{d-windows}, step $\langle1\rangle3$, gives
$\Prob(\{0<g<\mathsf m\}\cap\mathcal A_{\rm en})
\le16(K_s+1)N^2\mathsf m$. Split off the bad-energy event.
In the layer cake for $\min(1,2/(sg))$ on $\mathcal A_{\rm en}$,
the part below $2/s$ is at most $2/s$. For $2/s\le y\le1$
take $\mathsf m=2/(sy)$ and integrate to obtain at most
$32(K_s+1)N^2\log(s/2)/s$. Adding the bad-energy probability
and using $s\ge2$ gives the bound $G_N$ of (1). For a one-level
sample the Choi difference is zero.
```

### qc-vacuum, choice of coordinates

**CORRECT AFTER REPAIR** for the parenthesis in step 2.1 under step 1.2 saying the axis exchange commutes with all the objects. The lattice symmetry is a relabelling of both sites and field. For example, the axis exchange does not commute with the sample diagonal potential when the Gaussian values at $(0,1)$ and $(1,0)$ differ. Replace the first sentence by the following. All the displayed array estimates keep their constants.

```tex
\pf Fix a pair $i\ne k$ in $S$. Name the coordinate axes so that
the two horizontal coordinates differ. This is a relabelling
of the lattice, the input sites and the field coordinates, under
which the adjacency and the product Gaussian law have the same form.
```

### Other elaborations checked

**CORRECT as written.** In `qc-distillable` step 1.4, pulling the witness back multiplies its first term by $\min_i|c_i|/c_1$ and the second by $\min_i|c_i|/c_2$. These factors use the transpose of the reference filter on the right of the transposed block, as stated in the node. Finiteness of the reference makes partial transpose a bounded operation on trace-class operators. Each block extraction is a contraction in trace norm, and summing the transposed $n^2$ blocks gives the sufficient norm bound $n^2$. In `qc-row` step 1.7, $\mathrm e^x-1\le(\mathrm e-1)x\le2x$ on $[0,1]$ by convexity, so the transcribed intermediate estimate $\beta_L\le2a^2/L$ follows. The $u_L,v_L$ factors are each at most $1/L$ for both time laws.

**CORRECT as written.** The extra explanation of the reference filter in `qc-mixed` step 1.4 follows from $(I\otimes\omega^{1/2})\sum_i|ii\rangle=((\omega^{1/2})^{\mathsf T}\otimes I)\sum_i|ii\rangle$. Since $\omega^{1/2}$ is Hermitian its transpose equals its entrywise conjugate. The norm bound is $\sqrt n$ as stated. In the threshold arithmetic of steps 1.6 and 1.7, the highest power before the $N^{3/2}$ factor is from $N^8\le\mathfrak D^8\mathfrak b^{16}$. The window bound uses at most $\mathfrak b^6$. The bound on $\mathfrak b^{19}\mathrm e^{-(\alpha/2)\log s}$ uses $\mathfrak b\le4\log s$ for $s\ge2$ and the maximum of $x^{19}\mathrm e^{-\alpha x/2}$ at $x=38/\alpha$. For $0<z\le1$, $-\sqrt z\log z\le2/\mathrm e$ and $(1+z)\log(1+z)\le2z$. They give the stated $\mathsf f_n(z)\le(2\log n+3)\sqrt z$ including $z=0$ by continuity. The finite comparator dimension used in the proof is justified in §4(a).

## Statements and proof text affected

- **Statements that stand unchanged.** All parts of `qc-row`, `qc-distillable`, `qc-conditioned`, `qc-vacuum`, `qc-upper` and `qc-mixed`, and parts (a) through (e) of `qc-reduction`. The open status and wording of `qc-open` are unaffected.
- **Statement text to change.** In `qc-reduction` (f), count grid points with multiplicity in the definition of $\gamma^2$. This restores the exact `j-box` constant intended by both sources. The sufficient inequality (2) and the antidegradability conclusion stand with that constant.
- **Proof text to change.** In `qc-reduction`, steps 1.2, 2.4 under step 1.3, 2.4 under step 1.4, and 1.10. In `qc-upper`, steps 1.1 and 1.6. In `qc-vacuum`, the first sentence of step 2.1 under step 1.2. The replacement text is given above. These corrections preserve the claimed bounds, rates and capacity conclusions.
