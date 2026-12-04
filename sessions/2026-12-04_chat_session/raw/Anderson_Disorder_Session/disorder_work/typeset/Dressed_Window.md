# A nearly inverse-disorder time window from a dressed local spin

Use the dimensionless interacting-chain notation of the local-memory theorem. Write \(H=D_0+I+T\), where \(D_0=\sum d_xn_x\), \(I=2v\sum n_xn_{x+1}\), and \(T=\sum T_b\) is the nearest-neighbor hopping. Let \(\delta_b=d_x-d_{x+1}\), \(M=1+\tau\), and \(\ell_\epsilon=1+\log(1/\epsilon)\), for \(0<\epsilon\le1/2\). Constants may depend on fixed \(v,k\).

**Theorem.** Uniformly in chain length for a marked bulk site, if \(\epsilon M\ell_\epsilon\to0\), then
\[
  \mathbb E Y^k=\frac{2\epsilon}{\sqrt\pi} I_k(\tau,v)+o(\epsilon).
\]
In particular this covers \(0\le\tau\le\epsilon^{-\alpha}\) for each fixed \(\alpha<1\). More explicitly, on the indicated window the additive error is at most \(C_{k,v}\epsilon\sqrt{\epsilon M\ell_\epsilon}\). This is an absolute error at times approaching zero.

**Proof.**

\(\langle1\rangle1.\) **Establish local estimates for deleting hops.**

\(\langle2\rangle1.\) Write \(R_b=c_x^\dagger c_{x+1}\), \(T_b=R_b+R_b^\dagger\), and \(S_b=(R_b-R_b^\dagger)/\delta_b\) whenever \(\delta_b\ne0\). Then \([D_0,S_b]=T_b\). If \(H'=H-T_b\), then
\[
 H S_b-S_bH'=T_b+[I+T,S_b]+S_b T_b .
\]
Only finitely many local terms occur in the commutator, so the norm of the last two terms is at most \(C_v/|\delta_b|\). Integration of the derivative of \(e^{-i(\tau-s)H}S_be^{-isH'}\), followed by Duhamel's formula, gives
\[
 \|e^{-i\tau H}-e^{-i\tau H'}\|\le C_v\min(1,M/|\delta_b|).
\]
The same proof works with any subset of the other hopping terms present.

\(\langle2\rangle2.\) To isolate an incident dimer, delete the bonds crossing the boundaries of that dimer and the outer incident bonds of its two spectator sites. There are at most four deleted bonds, none equal to the dimer bond. The spectators are conserved. Conditioning on their occupations splits the dimer and exterior Hamiltonians into commuting factors, giving exactly the singleton \(Y_i=g(\delta_i/2)\) in the normalized trace. The memory difference is at most twice the unitary norm difference, and \(x\mapsto x^k\) is Lipschitz on \([0,2]\). Thus the error in \(Y^k\) on isolating dimer \(i\) is bounded by \(C_{k,v}\sum_{b\text{ deleted}}\min(1,M/|\delta_b|)\).

\(\langle1\rangle2.\) **Construct an almost conserved spin when the two incident gaps are large.** Let \(i\) range over the two incident bonds. Work on the event \(G_D=\{\min_i|\delta_i|>D\}\), with \(D\ge1+4|v|\).

\(\langle2\rangle1.\) For \(i=(x,x+1)\), \([D_0+I,R_i]=L_iR_i\), where \(L_i=\delta_i+2v(n_{x-1}-n_{x+2})\) and a missing spectator occupation is taken as zero. Let \(s_i=1\) if 0 is the left endpoint and \(s_i=-1\) if 0 is the right endpoint. Since \([T_i,Z]=-2s_i(R_i-R_i^\dagger)\), the Hermitian operator
\[
 A_i=2s_i L_i^{-1}T_i
\]
satisfies \([D_0+I,A_i]=-[T_i,Z]\). The inverse acts only on exterior spectator occupations, commutes with \(T_i\), and has norm at most \(2/|\delta_i|\). Thus \([T_i,A_i]=0\).

\(\langle2\rangle2.\) The remaining commutators \(C_{ij}=[T_j,A_i]\) involve only \(j\ne i\) at index distance at most 2. Split each into at most four oriented commutators \(C_{ij}^{\sigma\rho}=[R_j^\rho,2s_iL_i^{-1}R_i^\sigma]\), where \(R^+=R\), \(R^-=R^\dagger\), and signs in frequencies have values \(\pm1\). By the derivation property and commutation of \(D_0\) with \(L_i\),
\[
 [D_0,C_{ij}^{\sigma\rho}]=(\sigma\delta_i+\rho\delta_j)C_{ij}^{\sigma\rho},
 \qquad \|C_{ij}^{\sigma\rho}\|\le 8/|\delta_i|.
\]
All these nonconstant Gaussian denominators are nonzero almost surely. Put
\[
 B_{ij}=-\sum_{\sigma,\rho}
  \frac{C_{ij}^{\sigma\rho}}{\sigma\delta_i+\rho\delta_j}.
\]
This operator is Hermitian: adjunction negates the commutator and negates the frequency of its oppositely oriented term. It has fixed bounded support and \([D_0,B_{ij}]=-C_{ij}\).

\(\langle2\rangle3.\) Set \(Q=Z+\sum_i A_i+\sum_{ij}B_{ij}\). All first-order terms and the \(C_{ij}\) cancel. Only \([H,Q]=\sum_{ij}[I+T,B_{ij}]\) remains. Each summand is bounded by \(C_v\|B_{ij}\|\), because only a bounded number of terms overlap the support. The exact inequality \(\|Z(\tau)-Z\|\le2\|Q-Z\|+\tau\|[H,Q]\|\) now gives on \(G_D\)
\[
 \|Z(\tau)-Z\|\le C_v\sum_i\frac1{|\delta_i|}
 + C_v M\sum_{i,j,\sigma,\rho}
    \frac1{|\delta_i|\,|\sigma\delta_i+\rho\delta_j|}.
 \tag{1}
\]
No small-denominator truncation of \(B_{ij}\) is required in this pointwise inequality.

\(\langle1\rangle3.\) **Average (1) on the far event.**

\(\langle2\rangle1.\) For \(i\ne j\) the two gaps have variances \(2\epsilon^{-2}\) and covariance of magnitude at most \(\epsilon^{-2}\). Thus \(\delta_j\mid\delta_i=x\) has density bounded by \(C\epsilon\), uniformly in \(x\). The same holds for \(y=\sigma\delta_i+\rho\delta_j\) conditional on \(\delta_i=x\). For every \(a>0\), integrating the cap on the line gives
\[
 \mathbb E[\min(1,a/|y|)^2\mid x]\le C\epsilon a .
\]
The first term of (1) squared and integrated on \(|x|>D\) costs at most \(C\epsilon/D\). For a product term in (1), use the displayed bound with \(a=M/|x|\). Then integrate \(x\) on \(|x|>D\ge1\); splitting at \(1/\epsilon\) gives \(\mathbb E[|x|^{-1};\ |x|>D]\le C\epsilon\ell_\epsilon\).

\(\langle2\rangle2.\) The trace identity \(Y=\tfrac12\langle (Z(\tau)-Z)^2\rangle\), together with \(Y\le2\), bounds \(Y^k\) by a constant times the square of the norm in (1) capped at 1. There is a bounded number of terms, and \(\min(1,\sum u_j)^2\le N\sum\min(1,u_j)^2\) for \(N\) nonnegative summands. Step 3.1 consequently shows
\[
 \mathbb E[Y^k;G_D]\le C_{k,v}(\epsilon/D+\epsilon^2 M\ell_\epsilon).
\]
Each singleton has \(Y_i^k\le C_v/(1+\delta_i^2)\), so both singleton contributions on this event cost at most \(C_v\epsilon/D\).

\(\langle1\rangle4.\) **Compare with the two singletons on the near event.**

\(\langle2\rangle1.\) In \(G_D^c\), choose one incident bond \(i\) with \(|\delta_i|\le D\) by a fixed priority. Bound the error on its selection event by the error on \(|\delta_i|\le D\). For every deleted \(b\ne i\) the conditional Gaussian bound, integration on \(|\delta_b|\le1/\epsilon\) and the trivial tail bound give
\[
 \mathbb E[\min(1,M/|\delta_b|)\mid\delta_i=x]\le C\epsilon M\ell_\epsilon
\]
when \(1\le M\le1/\epsilon\). Also \(\mathbb P(|\delta_i|\le D)\le C\epsilon D\). By step 1 the error in the selected single-dimer comparison costs at most \(C\epsilon^2DM\ell_\epsilon\).

\(\langle2\rangle2.\) The unselected incident dimer \(j\) on the same event costs at most \(C\epsilon^2 D\), because its integrable envelope \(C_v/(1+\delta_j^2)\) has conditional expectation at most \(C_v\epsilon\). This includes configurations with both incident gaps small.

\(\langle1\rangle5.\) **Optimize and pass to the bulk.** Together these bounds give
\[
 \left|\mathbb E Y^k-\sum_{i\,\mathrm{incident}}\mathbb E Y_i^k\right|
 \le C_{k,v}\,[\epsilon/D+\epsilon^2(D+1)M\ell_\epsilon].
\]
Set \(D=(\epsilon M\ell_\epsilon)^{-1/2}\), which eventually exceeds \(1+4|v|\). The exact singletons differ from their flat-density leading coefficient by \(O_v(\epsilon^2)\), absorbed in the stated bound. Every estimate is uniform over finite open chains; the factorial locality lemma gives the infinite-volume statement at each \(\epsilon,\tau\). \(\square\)

The proof also works at \(v=0\). It does not control \(\tau\) of order \(\epsilon^{-1}\), where a typical second-order energy shift can accumulate a phase of order one. That scale remains outside this estimate.

**Corollary (Anderson graphs).** Let the one-particle Hamiltonian on a simple graph of uniformly bounded degree have independent \(N(0,\epsilon^{-2})\) site energies, unit nearest-neighbor hops, and root \(o\) of degree \(z\). For \(Y_{\rm A}=1-|\langle o|e^{-i\tau H}|o\rangle|^2\), the same window and uniform error hold with leading term
\[
     \frac{z\epsilon}{\sqrt\pi}\int p_\tau(u)^k\,du .
\]
The constants can depend on the degree bound and \(k\).

**Proof.**

\(\langle1\rangle1.\) Use \(Z=2|o\rangle\langle o|-1\), \(R_i=|x\rangle\langle y|\), and \(I=0\). For rank-one projections, \(\|Z(\tau)-Z\|=2\sqrt{Y_{\rm A}}\): restrict to the span of \(|o\rangle\) and \(e^{i\tau H}|o\rangle\) and diagonalize their projection difference. The mean-value bound on the memory when deleting edges also follows directly from \(||U_{oo}|^2-|U'_{oo}|^2|\le2\|U-U'\|\).

\(\langle1\rangle2.\) Sum \(A_i\) over the \(z\) root edges and \(B_{ij}\) over overlapping edges. The matrix-unit commutators and bare frequency eigenoperator identities from step 2 apply unchanged. Each term now has support on at most three vertices. The number of terms and the number of overlaps in every residual commutator are bounded using the degree bound. Distinct simple edges have the same two-gap covariance bound whether or not they share a vertex.

\(\langle1\rangle3.\) In the near event, select any root edge of gap at most \(D\) by priority and cut every other edge incident to its two endpoints. This leaves an isolated dimer with \(Y_i=p_\tau(\delta_i/2)\). There are at most \(2(\deg_{\max}-1)\) deleted edges. The other root dimers each have integrable envelopes. Apply the same far and near estimates and sum \(z\) identical single-edge densities. For an infinite bounded-degree graph the adjacency operator is bounded and the diagonal random operator is self-adjoint on its multiplication domain. Finite-ball dynamics converge on the root vector: expand in the diagonal interaction picture, where the hopping norm is bounded by the degree bound, and retain words of order less than the graph distance to the boundary. The remaining exponential-series tail tends to zero at fixed time. \(\square\)

**Remark (cutoffs and frequency denominators).** The threshold \(D\) in this theorem belongs only to the large-time estimate. The fixed-time rank-two coefficient separately takes \(\epsilon\downarrow0\) with the full Gaussian kernel on each support and its own factorial spatial cutoff. No threshold or deletion from the present proof enters those coefficients.
