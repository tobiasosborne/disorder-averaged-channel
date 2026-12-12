# Report 56. Effective localisation by sparsely opening resonant cells

## Summary (project status draft, awaiting review by a different model)

1. **PROVED in this report, Theorem 17.** For every \(2\le\sigma/J\le3\), including the exact benchmark, in the plane and in every open rectangle, \(\mathbb E\|\mu_{xy}\|_{\rm TV}\le 2\exp[-\kappa|x-y|_1]\), also bounding the expected time supremum. Here \(\kappa=(\log2)/(32r_*\log(10^{10}r_*^{1/4}))\) and \(r_*\) is the explicit finite integer recursion (9), (24) with starting parameters in §§3,6,7. No conditional input or sampled step. This report has not been independently refereed.
2. **PROVED in this report, Corollary 18.** With \(D_{\rm win}=(3+4/\kappa)^2\) and \(W_m=256m^{3/4}D_{\rm win}\), the window error for \(m\) sites is at most \(W_m(1+\log(2JT))^2/(JT)\) for \(JT\ge1\). The finite-cut plateau error is at most \(32m^{3/8}(l+1)^{3/2}e^{-\kappa l/2}\) at margin \(l\) by (34). Equation (35) gives the finite-box small-gap target with exponent \(1/2\) and constant \(16m(2+4W_1)\), in particular for \(m=441\).
3. **PROVED in this report, Corollary 19.** A list of alternative finite-box tests with threshold \(10^{-160}\) suffices at the benchmark. The displayed recursion supplies a passing list analytically.
4. **CONJECTURE.** At \(w=2.309\) the pair \(C=100,\ \kappa=1/30\) works. I give it 40% odds. The scale bound here is much too large to compute plateau values. There is no computer-assisted proof step. **NUMERICS (sampled).** Four open squares of side 89 are diagnostic only. See §13 for the script, outputs and rerun command.

**All inputs to the rate.** The rate only uses this integer recursion, with no tests on spectral data.
\[
\begin{gathered}
 L_j=2^j10^{10^{13}},\qquad Q(j)=2^{100L_j^3},\qquad
 \mathscr B_j=2^{Q(j)^{1000}},\qquad S_j^\circ=2^{Q(j)^{10000}},\\
 D_*=\mathscr B_0^{100},\qquad M_0=2^{D_*^{20}},\qquad
 n_0=2^{4M_0^{1000}},\qquad j_*=2D_*n_0,\\
 n_{a+1}=S_{n_a}^\circ M_0^{1000}\quad(0\le a<j_*),\qquad
 r_*=L_{n_{j_*}}^{100}.
\end{gathered}
\]
The real-energy contraction follows from a quantitative decrease of the scattering energy. A fixed tile can support every level because a Gaussian diagonal can supply barriers of increasing height. Rare cell probabilities enter the relative comparison only through their logarithms. A local minor estimate makes the screening distance explicit. Logarithmic cutoffs in the plane and a common Gaussian shift then force a decrease until one scale contracts. The choice of scale may depend on the energy, while its upper bound is uniform.

## Notation

The dictionary applies, with these local conventions. All logarithms are natural unless a base is indicated. In particular \(M=1/\sqrt{2\pi}\) throughout.

| Symbol | Meaning here |
|---|---|
| \(w,E,q_j\) | \(w=\sigma/J\in[2,3]\), energies in units of \(J\), \(q_j=wv_j-E\), so the matrix to invert is \(\operatorname{diag}q-A\). The benchmark means exactly \(2309/1000\). |
| \(r,\,\lvert i-j\rvert_\infty\) | Local geometric radii and distances use the maximum norm unless specified. The final estimate uses the Manhattan norm. |
| \(K,\kappa,\lambda\) | An auxiliary scalar, a rate and a strength, as specified locally. The rate and port strengths without argument are distinct from the dictionary functions of \(\tau\). |
| \(\Vert\cdot\Vert,\Vert\cdot\Vert_2,\Vert\cdot\Vert_{\rm tr}\) | Euclidean or induced operator norm, Hilbert–Schmidt norm, trace norm. A transpose is written \({}^{\mathsf t}\), an adjoint \({}^*\). |

In §3 \(A_0\) denotes the undamped nonroot matrix. Subscripts naming sets on \(A\) denote adjacency restricted to those sets. The matrix with absorption is denoted by \(\mathcal L\). Indices of ports also denote their locations in geometric formulas. All lattice side lengths count sites. All grids are axis-aligned. The symbol \(i\) in a complex coefficient is the imaginary unit. All auxiliary randomness is integrated along with the Gaussian variables. The underlying physical variables always have their original product law. In particular uniform intervals and Cauchy kernels below describe auxiliary conditioning of a Gaussian law. The proof uses only planar rectangles, including their boundary layers. All finite-volume claims refer to open boundaries. I describe the source of the scattering argument in the literature section.

## Proofs

### 1. Ports and elementary analytic bounds

We work in finite volume. Attach a port of strength \(a>0\) at a site \(i\) by including the column \(\sqrt a\,e_i\) in \(Y\). Allow coincident ports. Write
\[
 \mathcal L=\operatorname{diag}q^\#-A-iYY^{\mathsf t},\qquad G=\mathcal L^{-1},\qquad
 S=I+2iY^{\mathsf t}GY.
\]
Real reference changes \(q^\#-q\) occur only at port sites. Call a complex symmetric matrix passive if its imaginary part is negative semidefinite. For real vector data \(f\) on sites, read at each port, set
\[
 {\cal E}_S(f)=\tfrac12\sum_{a,j}|S_{ja}|^2|f_j-f_a|^2,\qquad
 m_a(f)=\sum_j|S_{ja}|^2|f_j-f_a|^2 .
\]
An index on \(S\) refers to a port, and its location is used in distances.

**Lemma 1.** The matrix \(S\) is symmetric unitary. If a family of ports is removed and a real increment \(u\) times each removed strength is added at its site, the new scattering matrix is
\[
 S(z)=D+T_c z(I-zB_c)^{-1}T_c^{\mathsf t},\quad
 S=\begin{pmatrix}D&T_c\\T_c^{\mathsf t}&B_c\end{pmatrix},\qquad z=(u+i)/(u-i).       \tag{1}
\]
The lower block corresponds to the removed ports. For one removal \(a\), write \(b=S_{aa}\), \(g=(b-1)/(2i)\). If the increment in the real diagonal has conditional density proportional to
\[
 \chi(v)\,\frac{a_0}{\pi(v^2+a_0^2)},\qquad
 \chi(v)=\min(1,(2-2|v|)_+),
\]
where \(a_0\le 10^{-6}\) is its strength and the data and open matrix are fixed, the conditional expected increase in \({\cal E}\) is at most \(2|\mu|m_a(f)\), with
\[
 |\mu|\le10^5,\qquad |\mu|\le10^5\sqrt{a_0}\quad\text{if }|g|>\sqrt{a_0}.              \tag{2}
\]

⟨1⟩1. A kernel vector of \(\mathcal L\) vanishes at all ports by taking imaginary parts, so is also in the kernel with the physical real diagonals and no absorption. That determinant has leading monomial \(\prod q_j\) and vanishes on a null set by slicing in one variable at a time. This covers adaptive choices and all deterministic restrictions in the finite graph. For a general invertible passive \(\mathcal L\), writing \(D_0=-\operatorname{Im}\mathcal L\),
\[
 \operatorname{Im}G=G^*D_0G=GD_0G^*,\qquad
 \|Y^{\mathsf t}GY\|\le1\quad(D_0\ge YY^{\mathsf t}).
\]
Indeed subtract the two inverses and bound the squared output by the imaginary part of the input-output inner product. Expansion of \(S^*S\) now gives \(I\) for the stated system. Schur complements preserve passivity and any absorption on retained coordinates, by evaluating the quadratic form on the vector extended to solve the eliminated rows.

⟨1⟩2. The change to \(\mathcal L\) in (1) is \((u+i)Y_cY_c^{\mathsf t}\) with \(Y_c\) the removed columns. Multiplying out the inverse update and using \(2iY_c^{\mathsf t}GY_c=B_c-I\) gives (1). The inverse exists off a finite exceptional set of \(u\), since the determinant is nonzero at \(-i\). As \(\|B_c\|\le1\), (1) is analytic in the disk. Its rational entries extend across the circle since their unitary boundary values exclude genuine poles.

⟨1⟩3. For one removal let \(p=T_c\), \(\gamma=z/(1-bz)\), \(\mu=\mathbb E\gamma\) if \(|b|<1\). If \(|b|=1\) then \(p=0\) and use \(\mu=0\). Subtract \(f_a\), and for each scalar component form its remaining diagonal matrix \(D_f\). Unitarity gives energy \(\operatorname{tr}(D_f^2-D_f D D_f D^*)\) before closure. Its change is
\[
 -2\operatorname{Re}(\gamma p^{\mathsf t}D_fD^*D_fp)-|\gamma|^2(p^*D_fp)^2.
\]
The first coefficient is bounded in modulus by \(2\|D_fp\|^2\) and the last term is nonpositive. Add the components.

⟨1⟩4. Without the cutoff, \(u=v/a_0\) gives uniform \(z=e^{i\alpha}\) and mean zero by the geometric series. The deleted fraction \(d_0(\alpha)=1-\chi(a_0\cot(\alpha/2))\) is supported on \(|\alpha|\le4a_0\) modulo \(2\pi\), has Lipschitz bound \(10/a_0\) by differentiation on the sloping parts, and the surviving normalisation exceeds \(1/2\). On this arc \(|1-bz|\ge2|g|-4a_0\), proving the second bound. For the first bound, the sum of absolute Fourier coefficients of \(d_0\) is at most
\[
 \Big(\sum_{k\in\mathbb Z}(1+a_0^2k^2)^{-1}\Big)^{1/2}
 \left(\int (d_0^2+a_0^2|d_0'|^2)\,\frac{d\alpha}{2\pi}\right)^{1/2}
 \le (5/a_0)^{1/2}(200a_0)^{1/2}.
\]
This follows from Cauchy–Schwarz, Parseval and integral comparison. It bounds the deleted integral by expansion of \(\gamma\). This proves (2).

**Lemma 2.** For any contraction \(B_c\), the moment of order \(p\) on the uniform circle of either
\[
 \|U(I-zB_c)^{-1}V\|_2,\qquad |\operatorname{tr}D'(I-zB_c)^{-1}|
\]
is at most \(10^4\) times, respectively, \((\|U\|_2\|V\|_2)^p,\ \|D'\|_{\rm tr}^p\), for \(0<p\le1/2\).

⟨1⟩1. Write \(Z=(I-zB_c)^{-1}\). The real part of \(2Z-I\) is \(Z^*(I-|z|^2 B_c^*B_c)Z\ge0\). For any scalar analytic \(a\) with positive real part, \(\operatorname{Re}a^p\ge\cos(p\pi/2)|a|^p\). Averaging on inner circles, then applying Fatou at the rational boundary values, bounds the moment by \(2|a(0)|^p\). This applies to \(v^*Zv\) and \(\operatorname{tr}D'Z\) for positive \(D'\) (zero mass is trivial). Decompose general \(D'\) into positive and negative parts of its Hermitian real and imaginary parts, each of trace at most \(\|D'\|_{\rm tr}\). Subadditivity proves the trace assertion, in particular the scalar bilinear estimate with constant 8.

⟨1⟩2. For independent random sign vectors \(l,r'\) and any matrix \(C'\),
\(\mathbb E|l^{\mathsf t}C'r'|^2=\|C'\|_2^2\) and its fourth moment is at most \(9\|C'\|_2^4\). For a single sign sum of Hilbert vectors the fourth moment is at most three times the squared sum of squared lengths, by expanding and keeping the three pairings. Apply first to \(l\), then to the column sum in \(r'\). Thus with probability at least \(1/36\) the modulus exceeds \(\|C'\|_2/\sqrt2\) when the matrix is nonzero, by Cauchy–Schwarz on the upper part of the second moment. Apply this to \(UZV\), then the scalar bound of step 1 with vectors \(U^*l,Vr'\). Their expected norm powers are bounded by \(\|U\|_2^p,\|V\|_2^p\) by Jensen. The constant follows.

**Averaging convention.** If the diagonal on a coordinate subspace of rank \(k\) in a passive matrix increases by a real scalar \(u\), the integral over any interval of the trace of the imaginary part of the inverse on those coordinates is at most \(k\pi\). Add \(-i\epsilon I\), eliminate the complement and sum the diagonal of the inverse in triangular form. Each eigenvalue contributes a translated Cauchy kernel of integral \(\pi\), by strict passivity. Fatou removes the regularisation wherever the inverse exists. For systems with a varying real diagonal of derivative \(D'(u)\) we also use
\[
 \partial_u\arg\det\mathcal L=\operatorname{tr}(D'(u)\operatorname{Im}G).
\]
For a strictly passive matrix the continuous argument can be chosen in \([-k'\pi,0]\) where \(k'\) is its full dimension, by summing the arguments in the lower half-plane, including multiplicity. Continuity follows from continuity of the multiset of polynomial roots. The derivative follows by differentiating the determinant.

### 2. A fixed interface and a weighted regularity estimate

Tile the physical rectangle with disjoint \(64\times64\) squares from a fixed grid, retaining only whole tiles. If the shorter side is less than 128 use instead successive whole length-64 intervals along the long axis, spanning the entire short side. For the square grid use any fixed origin, including when a boundary cuts a tile. In the narrow case align one interval endpoint with the end of the rectangle. Use the site at offset 32 in length 64 and a middle row transversally for a narrow tile.

In a square tile take \(V=[-20,20]^2\) about the center with the four corner sites omitted, and in a narrow tile take \([-20,20]\) times all rows. Write \(B\) for the adjacent *physical* exterior sites of \(V\), \(Z\) for the sites of \(V\) touching \(B\), and \(Z^+\) for \(Z\) and its neighbors inside \(V\). Let \(M_b:\mathbb R^B\to\mathbb R^V\) be the adjacency across the cut and \(P\) the orthogonal projection onto its row space. In a narrow tile \(P=I\) and \(M_b\) maps the two end columns isometrically onto \(Z\). In the square case each corner has the block
\(\left(\begin{smallmatrix}1&0&1\\0&1&1\end{smallmatrix}\right)\)
using the two outward neighbors of the adjacent side ends and the omitted corner. The remaining rows on \(Z\) have a single private neighbor. Thus on \(P\) the singular values are in \([1,2]\). In each triple put
\[
 n=(-1,-1,1)/\sqrt3,\quad b_1=(1,-1,0)/\sqrt2,\quad b_2=(1,1,2)/\sqrt6.
\]
Only \(n\) is omitted. All physical counts \( |V|+|B| \) are less than 6000, \(\operatorname{rank}P<300\).

On \(B\) use the following auxiliary distribution of \(q\). Single coordinates are independent uniform on \([0,1]\). On each triple use
\(sI+\theta_1\operatorname{diag}(b_1/n)+\theta_2\operatorname{diag}(b_2/n)\)
as diagonal, with coordinatewise division and independent \(s,\theta_1,\theta_2\) uniform on \([0,1]\), independent between triples and from the singles. Set \(\theta=(\theta_1,\theta_2)\). The Jacobian has modulus \(3\sqrt3\) since multiplication by \(\operatorname{diag} n\) gives the orthonormal columns \(n,b_1,b_2\).

**Lemma 3.** Let \(D\) be an arbitrary fixed complex symmetric passive matrix on \(B\) plus the random real diagonal just specified. Let \(k\) be any fixed complex vector there. Put
\[
 W_b=\|P(D-iP)^{-1}k\|^2,\qquad K_b=10^{100000}.
\]
Then
\[
 \mathbb E_B[W_b\,{\bf1}_{\{\|PD^{-1}P\|\le K_b\}}]\ \ge\ \tfrac12\mathbb E_B W_b .    \tag{3}
\]
The same bound thus applies in the presence of arbitrary fixed nonnegative diagonal absorptions. The weight is integrable by the averaging convention, since it is at most \(\|k\|^2\operatorname{tr}\operatorname{Im}(D-iP)^{-1}\), and each triple or singleton has an independent common shift. Inverses here exist almost everywhere by the diagonal polynomial argument. On the omitted subspace the four common shifts play the same role.

⟨1⟩1. Put \(\eta=K_b^{-1}\), \(G_\eta=(D-i\eta P)^{-1}\). If \(\|PG_\eta P\|<1/(2\eta)\), inverse difference and a Neumann series give the desired bound on \(PD^{-1}P\). Otherwise
\(\eta\operatorname{tr}P\operatorname{Im}G_\eta\ge\eta^2\|PG_\eta P\|_2^2\ge1/4\).
Test the basis of singles and plane vectors \(b_j\) for
\[
 {\cal B}_b=\{\eta\operatorname{Im}b^{\mathsf t}G_\eta b\ge10^{-4}\}.
\]
Their union covers the exception. Each conditional unweighted probability is at most \(10^6\eta\) upon averaging its common shift, by the averaging convention. A bounded change \(P\Delta P\) between two matrices with absorption at least \(P\) changes their squared projected response to \(k\) by a factor at most \((1+\|\Delta\|)^2\) in either direction, by inverse difference and Lemma 1. Hence on single coordinates the weighted exceptional fraction is at most \(4\cdot10^6\eta\).

⟨1⟩2. Freeze everything outside one triple. In \(D-iP\) freeze only the real *variation* of its plane-plane block at zero. This costs a factor at most 100 either way in the weight. Delete \(n\) in this modified matrix and denote the remaining inverse by \(G_a\), independent of the three variables. It exists almost surely in the other variables since any kernel lies on the other omitted directions by absorption, with independent common shifts there. The column to \(n\) is \(p=p_0+\theta_1b_1+\theta_2b_2\). The scalar Schur denominator is \(s-e(\theta)\), \(e=e_0+p^{\mathsf t}G_a p\). For \(k_a\) the remaining vector, put
\[
 a=PG_a k_a,\quad u=PG_a p,\quad \beta=p^{\mathsf t}G_a k_a-k_n,\quad
 W=\frac{\|N\|^2}{|s-e|^2},\qquad N=a(s-e)+u\beta .
\]
This is the modified weight by block elimination. The Schur extension of \(n\) gives \(\operatorname{Im}e\ge\|u\|^2\). The derivatives in \(\theta_j\) of \(u,\beta,e\) are bounded by \(1,\|a\|,2\|u\|\) using \(PG_aP\) contractive. Write \(U_b=\max_\theta\|u\|\).

⟨1⟩3. We use the elementary polynomial estimate
\(\max_{[0,1]^j}\|N\|^2\le 9^j\int\|N\|^2\)
for degree at most two in each variable. Expand in tensor products of \(1,\sqrt3(2x-1),\sqrt5(6x^2-6x+1)\), orthonormal by direct integration, and use Cauchy–Schwarz. This applies also on rescaled intervals with probability measure. If \(|s-e|\ge1\) throughout, its largest and smallest moduli differ by at most \(1+4U_b\), and the smallest is at least \(\max(1,(U_b-2)_+^2)\). The ratio is at most 30. The polynomial estimate and the unweighted exceptional probability therefore bound \(\mathbb E[W{\bf1}_{{\cal B}_b}]\) by \(10^{13}\eta\mathbb EW\).

⟨1⟩4. Suppose some modulus is below one and \(U_b\ge\eta^{1/100}\). Then \(U_b\le3,\ \max |s-e|\le 20\). Put \(N_*=\max\|N\|\). We have \(\mathbb EW\ge10^{-6}N_*^2\), \(\|a\|\le2N_*\) by differencing in \(s\), and \(\max|\beta|\le100N_*/U_b\) by evaluating \(u\beta\) at a maximiser of \(\|u\|\) and using the derivative bound on \(\beta\). Put \(b_*=\eta^{1/8}\). The set \(\|u\|\le b_*\) has area at most \(10 b_*/U_b\). If this set is nonempty, take a real linear functional of norm one attaining \(U_b\) on the vector at a maximiser of \(\|u\|\) over the entire square. The change between a small value and that maximum forces a slope at least \(U_b/4\) in one coordinate. Slice in that coordinate. For every \(\theta\), integrating in \(s\) gives
\[
 \int W\,ds\le 2\|a\|^2+2\pi|\beta|^2
\]
since \(\|u\|^2\le\operatorname{Im}e\). Off that small set, \(W\le N_*^2/b_*^4\). Using the unweighted exceptional probability there gives the bound
\(10^{15}(b_*/U_b^3+\eta/b_*^4)\mathbb EW\)
for the weighted exception.

⟨1⟩5. Suppose \(U_b<\eta^{1/100}\). For the tested \(b=b_j\), \(\|PG_a b\|\le 2U_b\) by the unit variation in \(\theta_j\). Write \(G_r\) for the inverse with \(n\) deleted in the actual \(D-i\eta P\), \(u_r=PG_rp\), \(s-e_r\) its Schur denominator. The difference of the two remaining matrices is supported on \(P\), of norm at most 10. Consequently
\[
 \eta |b^{\mathsf t}G_rb|\le22U_b,\qquad
 |b^{\mathsf t}u_r|\le\|u\|+20U_b\|u_r\|.
\]
For the first inequality use inverse difference with \(PG_a b\) on the left and \(\|PG_r P\|\le1/\eta\) on the right, and for the second apply the same identity to \(p\). On the test exception this forces
\[
 \eta |b^{\mathsf t}u_r|^2/|s-e_r|\ge 10^{-5},\quad
 \eta\|u_r\|^2\le |s-e_r|,\quad
 \|u_r\|\le 1000\|u\|,\quad |s-e_r|\le 10^{11}\eta\|u\|^2 .                   \tag{4}
\]
For the first inequality use \(b^{\mathsf t}G_\eta b=b^{\mathsf t}G_rb+(b^{\mathsf t}u_r)^2/(s-e_r)\) and subtract \(22U_b\) from the test threshold. The second inequality is absorption on the Schur extension, the third follows by absorbing \(20\sqrt{10^5}U_b\), and the fourth then follows from the first. Since \(s\) changes \(G_r^{-1}\) only on the tested plane, \(|\partial_s e_r|\le\|u_r\|^2<1/2\) on the exception. There are fewer than 100 interval components of the test on each generic \(s\)-slice, including splitting at poles. Only three rows carry \(s\) in the full matrix, so determinants and cofactors have degree at most three, and clearing the squared denominator gives degree at most six. Deleted inverses have no more poles than their degrees. Identically zero test polynomials give the full slice away from poles. By (4) and the derivative lower bound for \(\operatorname{Re}(s-e_r)\) the exceptional length is at most \(10^{14}\eta\|u(\theta)\|^2\). When \(u=0\) the exception is empty off poles. Otherwise on an interval of length \(\|u\|^2\) in the slice containing a maximiser of \(W\), \(|s-e|\) is at most twice its value at that maximiser since \(\operatorname{Im}e\ge\|u\|^2\). Step 3 gives \(\max_s W\le36\int W\,ds/\|u\|^2\). This proves the needed fractional bound \(10^{16}\eta\) even for arbitrarily small nonzero coupling.

⟨1⟩6. Multiply the triple bounds by \(10^4\) to undo both comparisons. Since \(\eta=10^{-100000}\), the sum of all 300 upper bounds is less than \(1/2\), proving (3).

### 3. Fixed-size cells with increasing barrier height

Assume \(|E|\le4096\) until §10. Use integer parameters
\[
 B_*=10^{10^{10}},\qquad L_0=10^{10^{13}},\qquad L_j=2^jL_0\quad(j\ge0),\qquad
 p(L)=2^{-L^3}.
\]
Here \(L\) denotes a **barrier height**. At height \(L=L_j\) put \(e_*=L^{-16}\), \(a_0=e_*^2\). Use one root at the tile center. Write \(I\) for the nonroot part of \(\{|x|_1\le16\}\) in a square tile and of the 33 central columns \(\{|x_1|\le16\}\) in a narrow tile, with coordinates relative to the root. Put \(O=V\setminus(I\cup\{\text{root}\})\), \(J_0=I\cup O\). The origin of the column index is the central column.

Use the following auxiliary branch law.

* On \(B\) take §2. On \(I\) use independent uniforms on \([L,2L]\), except in the central column of a narrow tile where the nonroot values are uniform on \([10,11]\).
* On \(O\) take independent uniforms on \([10,11]\) and add a common independent uniform \(r\in[0,1]\) on \(Z^+\subset O\). All blocks just specified are independent.
* Put \(A_0=\operatorname{diag}q_{J_0}-A_{J_0}\), and \(p_0\) the vector of root neighbors in \(J_0\). The reference for the root is \(c=p_0^{\mathsf t}A_0^{-1}p_0\). Set the physical \(q\) there to \(c+v\), using the cutoff law of Lemma 1 at strength \(a_0\). All unused sites retain their Gaussian law.

Since \(A_0\ge6I_{\rm id}\) (here \(I_{\rm id}\) denotes identity), \(0\le c\le 2/3\). On opening the branch replace its root by \(c\) with strength \(a_0\). In addition allow one artificial port of strength \(\lambda\) on any prescribed sites, independent of the disorder. In all cell comparisons \(0\le\lambda\le a_0\), with zero denoting absence. Such a port survives cell closure.

**Lemma 4 (local estimates).** Freeze all exterior data beyond \(V\cup B\), including other open cells, and a source port \(j'\) there. Write \(a\) for the active root. For a common nonnegative number \(W_{\rm ext}\) independent of the height, the conditional branch means satisfy
\[
 B_*^{-1}W_{\rm ext}\le\mathbb E |S_{j'a}|^2\le B_* W_{\rm ext},\qquad
 \mathbb E[|\mu|\,|S_{j'a}|^2]\le L^{-15}\mathbb E |S_{j'a}|^2.                 \tag{5}
\]
Uniformity includes fixed masks and arbitrary exterior volume. The estimates also hold when the only source is an exterior artificial port.

⟨1⟩1. Eliminate the exterior, yielding a fixed passive matrix plus the boundary diagonal on \(B\), denoted by \(D\) as in §2, and a fixed source \(k\) including the source strength factor. Schur complements here and in the comparison between heights are legitimate for almost every exterior. In fact the exterior restrictions with real changes only at ports have the null-set property of Lemma 1, and all tile decisions have sublaws absolutely continuous in the true variables. Eliminate \(I_{\rm id}-P\) on \(B\), obtaining \(\widehat D,\widehat k\) on \(P\), so
\[
 \widehat D^{-1}=PD^{-1}P,\qquad
 k_*=(\widehat D-iI_{\rm id})^{-1}\widehat k=P(D-iP)^{-1}k,\qquad
 W_{\rm ext}=\mathbb E_B\|k_*\|^2 .
\]
Below \(M_b\) denotes its restriction to \(P\). The resulting matrix on \(V\oplus P\) has cut entries \(-M_b,-M_b^{\mathsf t}\). Put \(u=\sqrt{a_0}G e_{\rm root}\) there, \(g=\sqrt{a_0}u_{\rm root}\). Then \(|S_{j'a}|=2|\widehat k^{\mathsf t}u_P|\). Explicitly, if the exterior block is \(D_e\), its incident column \(y_{j'}\) and the matrix from exterior to boundary \(C_e\), then \(k=-C_eD_e^{-1}y_{j'}\). The outgoing pairing with \(y_{j'}\) against the root solution is \(k^{\mathsf t}u_B\) by transpose symmetry. Eliminating the missing directions replaces that pairing by \(\widehat k^{\mathsf t}u_P\). The \(Z\)-rows have coefficients of modulus at most 13, use only \(Z^+\) and \(P\), and the smallest singular value of the cut is at least 1. The \(P\)-rows give \(\widehat D u_P=M_b^{\mathsf t}u_Z\). In particular \(\|u_P\|\le(13+4)\|u_{Z^+}\|\) by the diagonal and adjacency norms. Thus
\[
 |\widehat k^{\mathsf t}u_P|\le \|k_*\|\|(\widehat D-iI_{\rm id})u_P\|
 \le 30\|k_*\|\|u_{Z^+}\| .                                                     \tag{6}
\]

⟨1⟩2. The root profile on \(Z^+\) obeys \(\|(A_0^{-1}p_0)_{Z^+}\|\le10^{30}e_*\). For details, denote by \(\mathcal D_I\) the undamped inner block, by \(C_{OI}\) the positive adjacency from \(I\) to \(O\), and put \(b=C_{OI}\mathcal D_I^{-1}p_0\), restricting \(p_0\) to \(I\) in such expressions. In the walk series for \(\mathcal D_I^{-1}\), each arrival at a vertex divides by its diagonal. The series converges by row sum at most \(4/10\). To enter \(O\) every contributing walk visits at least 16 high sites, counting repeats. For \(m\ge16\) internal visits there are at most \(4^{m+1}\) walks starting at the root and taking a last step into \(O\), each bounded by \(L^{-16}10^{16-m}\). Hence \(\|b\|\le10^{15}e_*\). Solving the \(O\)-rows by the Schur complement of \(\mathcal D_I\) (inverse norm at most \(1/6\) by compression) proves the stated bound. With artificial absorption, the same walk estimate holds in modulus. The undamped \(b\) is nonnegative, supported on the first layer of \(O\) (radius 17 in the diamond or columns \(\pm17\)). On each such site \(b\ge10^{-200}e_*\) by one shortest path, using at most 127 central-column steps of weight at least \(1/11\) and 16 high visits of weight at least \(1/(2L)\).

⟨1⟩3. With the common shift \(r\) on \(Z^+\), differentiation gives
\[
 |c'|=\|(A_0^{-1}p_0)_{Z^+}\|^2,\qquad
 g'=-u_{Z^+}^{\mathsf t}u_{Z^+}-(c'/a_0)g^2,\qquad |c'|/a_0\le10^{60}.
\]
Here \(c'\le0\). Ward's identity in Lemma 1 gives \(|g|^2\le\operatorname{Im}g\le1\) and
\(\|u_{Z^+}\|^2\le\operatorname{tr}_{Z^+}\operatorname{Im}G\), where the trace is compressed. The phase formula in §1 integrated on the unit interval gives
\[
 \int\operatorname{tr}_{Z^+}\operatorname{Im}G\,dr\le 10^{62}.
\]
Indeed the root contribution to the derivative is \(c'\operatorname{Im}g/a_0\), and the phase range is at most \(6000\pi\). This estimate first holds with extra \(-i\epsilon I_{\rm id}\), then by Fatou. The generic inverse for the actual system follows also by restoring the root in a putative kernel and varying the independent physical coordinates. For the complex symmetric matrix, \(\operatorname{Im}G=G^*(-\operatorname{Im}G^{-1})G\) is entrywise real. Cauchy–Schwarz for this positive matrix gives
\[
 \|(\operatorname{Im}u)_{Z^+}\|^2\le\operatorname{Im}g\,\operatorname{tr}_{Z^+}\operatorname{Im}G .
\]
On \(|g|\le e_*\), integrate the real part of the formula for \(g'\) using
\(\|u_{Z^+}\|^2=\operatorname{Re}(u_{Z^+}^{\mathsf t}u_{Z^+})+2\|(\operatorname{Im}u)_{Z^+}\|^2\).
There are at most \(10^6\) component intervals after removing poles. Indeed \(c\) is a quotient of determinants of degree at most 6000, the root row occurs at most once in the full determinant, and clearing that denominator gives degrees at most 12000 in the inverse ratio for \(g\). The squared inequality and poles give the stated count, also for an identically saturated inequality. Each endpoint difference costs at most \(2e_*\), taking one-sided limits. It follows that
\[
 \int_{|g|\le e_*}\|u_{Z^+}\|^2\,dr\le10^{64}e_* .
\]
With (6) and (2) this gives the upper bound in (5) with \(10^{68}\) and bounds the error mean by \(10^{75}e_*W_{\rm ext}\).

⟨1⟩4. We prove the lower bound without any lower singular-value condition on interior resonant matrices. Retain the boundary event in (3). Eliminate \(P\) and \(I\), writing \(\mathcal D_{I,\lambda}\) for the inner block including its prescribed absorptions, \(b_\lambda=C_{OI}\mathcal D_{I,\lambda}^{-1}p_0\), \(c_{I,\lambda}=p_0^{\mathsf t}\mathcal D_{I,\lambda}^{-1}p_0\). In these formulas the positive hopping adjacency is used in \(b_\lambda\). Rescale the root row and column by \(e_*^{-1}\), so the incident root vector becomes the unit coordinate. The reduced matrix and the exterior source on \(O\) are
\[
 {\cal A}=\begin{pmatrix}
 (c-c_{I,\lambda}-ia_0-i\lambda_{\rm root})/e_*^2 & -b_\lambda^{\mathsf t}/e_*\\
 -b_\lambda/e_* & D_O
 \end{pmatrix},\qquad l_b=M_b\widehat D^{-1}\widehat k ,
\]
\[
 D_O=\operatorname{diag}(q_O-i\lambda_O)-A_O-
 C_{OI}\mathcal D_{I,\lambda}^{-1}C_{OI}^{\mathsf t}-M_b\widehat D^{-1}M_b^{\mathsf t}.
\]
Here \(\lambda_i\) is either 0 or \(\lambda\). The source is supported on \(Z\), and \(\|l_b\|\ge\|k_*\|\) since \(k_*=(I_{\rm id}-i\widehat D^{-1})^{-1}\widehat D^{-1}\widehat k\), the inverse factor contractive by \(\operatorname{Im}\widehat D^{-1}\ge0\). We have
\[
 |\widehat k^{\mathsf t}u_P|=\left|\frac{(b_\lambda/e_*)^{\mathsf t}\operatorname{adj}(D_O)l_b}{\det{\cal A}}\right|.                       \tag{7}
\]
Expand the root cofactor or solve the block equations and clear denominators. In particular *the numerator is independent of the calibrated root diagonal*. All entries have modulus at most \(10^{100010}\). For the root entry use \(c-c_{I,0}=b^{\mathsf t}(A_{0}/\mathcal D_I)^{-1}b\), with slash denoting the Schur complement, step 2, and \(|c_{I,\lambda}-c_{I,0}|\le\lambda\) by inverse difference. Thus \(|\det{\cal A}|\le10^{10^9}\) by the permutation formula.

⟨1⟩5. Condition on \(r,I,B\). The numerator in (7) is multiaffine in the independent outer variables. Take \(y\in Z\) with \(|(l_b)_y|\) maximal, at least \(\|k_*\|/100\) if nonzero. There is a path from the first layer of \(O\) to \(y\) whose only \(Z\)-site is \(y\), whose only first-layer site is its start, and whose successive vertices have strictly increasing Manhattan radius in a square. Indeed step inward first along the side normal, then decrease absolute coordinates up to radius 17. In a narrow cell move along the row. Call its vertex set \(P_y\). The coefficient of the product of precisely the outer variables off \(P_y\), with zero powers on \(P_y\), is up to sign
\((b_\lambda/e_*)_{\rm start}(l_b)_y\).
To see this, selecting the outside diagonal variables deletes their rows and columns. On the remaining vertices the two Schur corrections act only at the two respective endpoints, since they are supported on the first layer and \(Z\). No nonconsecutive physical edge occurs by the radius or column order. The endpoint cofactor of this tridiagonal chain is the product of its links, of modulus one. This calculation concerns a polynomial coefficient in the full two-dimensional patch. The shift of the interval origins to \(10+r{\bf1}_{Z^+}\) changes no such coefficient because the endpoint cofactor is independent of every remaining diagonal. Inverse difference gives \(\|b_\lambda-b\|\le 2\lambda\), so \(|(b_\lambda)_{\rm start}|/e_*\ge 10^{-200}-2L^{-16}\ge10^{-201}\) by step 2.

⟨1⟩6. For a polynomial multiaffine in \(m\) independent uniforms on \([0,1]\), every coefficient in the monomial expansion has squared modulus at most \(16^m\) times its mean square. Indeed the Gram matrix of \(1,x\) has trace \(4/3\), determinant \(1/12\), smallest eigenvalue at least \(1/16\), and tensoring multiplies eigenvalues. Apply this to step 5 in interval coordinates, use (7), then (3). The result is at least
\[
 4\cdot\tfrac12\,16^{-6000}10^{-406}10^{-2\cdot10^9}W_{\rm ext}
 \ \ge B_*^{-1}W_{\rm ext}.
\]
Step 3 now gives the relative error since \(10^{75}B_*\le L\). A zero weight needs only (6). This proves Lemma 4.

### 4. A single set of independent tile decisions and successive closures

On each eligible tile draw the true Gaussian field, then give the tile a label \(j\ge0\) with conditional probability \(p(L_j)\) times the density ratio of its branch law in §3 to the true law. Otherwise leave it unlabeled. One independent uniform per tile implements this rule. Use the same labels throughout. At stage \(n\), open the roots with \(j\ge n\). A pass on a specified collection of tiles from \(n\) to \(m>n\) closes labels \(n,\ldots,m-1\) there in order, restoring the true value. When a pass is local, other tiles may still be at stage \(n\) or already at stage \(m\).

**Lemma 5.** These decisions exist independently on disjoint tiles and preserve the true product field. Given that label \(j\) occurs, the tile has exactly the branch law. For site data \(f\) fixed independently of this field and decisions let \(\omega_D\) be its oscillation on each tile \(D\). Put
\[
 b_n=L_n^{-10}.
\]
Suppose the artificial strength \(\lambda\le L_m^{-32}\). For a pass as above, and data \(f'\) chosen at its start with \(|f'_i-f'_j|\le c_f |f_i-f_j|\), the estimate is
\[
 \mathbb E{\cal E}_{\rm end}(f')\le \mathbb E{\cal E}_{\rm start}(f')
   +c_f^2 b_n\left(\mathbb E{\cal E}_{\rm start}(f)+\sum_D\omega_D^2\right).          \tag{8}
\]
The sum may run over all tiles. The pass region and artificial mask are fixed independently of the tile decisions and disorder. The data \(f'\) may use the start-of-pass open matrix, labels, external independent randomness and information that leaves each pending hidden root law unchanged given the rest of the physical variables and labels. They may not inspect those hidden variables, their numerical acceptance uniforms or the pass interpolation marks. Only increments matter, so one may anchor the data at a fixed site before taking expectations.

⟨1⟩1. On the branch support the true \(q\) density at each changed site is at least \(10^{-1}\exp(-10L^2)\), since \(2\le w\le3\), \(|E|\le4096\) and \(|q|\le2L\). The joint auxiliary density is bounded by \(2L^{32}\), by the triple Jacobian, the interval lengths, mixture in \(r\), and the root cutoff. Its ratio is at most \(2^{L^3/2}\) since there are at most 6000 affected sites. Summing \(2^{-L_j^3/2}\) gives less than one. Integrating the conditional assignment rule proves the claimed law. In particular with labels and other sites fixed the root shift law is exactly Lemma 1, provided the numerical acceptance uniform is not revealed. This remains true with other labels restored or left open and with a fixed artificial mask.

⟨1⟩2. At the current height \(L\) retain each scheduled active root independently with probability \(\theta\) from 1 down to 0. Put \(\mathscr E(\theta)=\mathbb E{\cal E}_{\rm current}(f)\). The expectation of either energy is a polynomial in \(\theta\). Differentiating the Bernoulli products in the direction of removal sums expected single removals, or equivalently sums over current retained roots and divides by \(\theta>0\). Lemma 1 and step 1 apply to each such removal. After domination by \(c_f^2\) times squared increments of \(f\), within-tile terms cost at most \(2\cdot10^5 c_f^2 p(L)\sum_D\omega_D^2\) in the derivative, by unit row mass. For exterior terms let \(Z_L(\theta)\) be the expectation of the sum of \(m_a(f)\) over scheduled retained roots, restricted to ports outside the corresponding tile. Condition on its label and all exterior variables. An exterior source in that sum is outside \(V\cup B\). Any unused parts of the tile can be frozen since their true law is independent. Lemma 4 gives a derivative cost at most \(2c_f^2 L^{-15}Z_L(\theta)/\theta\).

⟨1⟩3. We have
\[
 Z_L(\theta)\le2\mathscr E(\theta)\min\{1,\theta B_*^2 p(L)/p(2L)\}.
\]
The first bound is by inclusion. For the other, leave the label of the tested tile free. For the same fixed exterior, each oriented transmission from its retained label at height \(L\) is bounded in expectation by \(\theta B_*^2p(L)/p(2L)\) times the contribution from its label at height \(2L\), using (5) twice. This latter label is open throughout this interpolation because the tile is in this pass. Its root location is identical. Sum the comparisons, without repeating any oriented higher-label entry. This avoids any comparison of two different cut geometries.

⟨1⟩4. The integral of \(\min(1/\theta,K)\) from zero to one is \(1+\log K\) for \(K\ge1\). With the \(K\) of step 3 this is at most \(10L^3\). Summing levels gives for any prefix a cost at most
\[
 c_f^2\left(100L_n^{-12}\sup_{\rm prefixes}\mathbb E{\cal E}_{\rm current}(f)
             +10^6p(L_n)\sum_D\omega_D^2\right).
\]
Applying first to \(f\) with factor one bounds the supremum by twice the sum in parentheses in (8), using \(100L_n^{-12}<1/2\). Substitution gives (8). This also works for a second pass in a complementary set of tiles. The comparison with a different label is made only after the random increments have been eliminated from the error bound.

### 5. Effective screening at a fixed stage

For \(L=L_n\) use the explicit scales
\[
 Q=2^{100L^3},\quad l_0=Q^{1/4},\quad D_1=2^{Q^{20}},\quad
 D_2=2^{Q^{100}},\quad \mathscr B_n=2^{Q^{1000}},\quad S_n^\circ=2^{Q^{10000}}.                 \tag{9}
\]
The unsubscripted \(Q\) in this section is a length. It is distinct from the observable \(Q_d\). Here \(\mathscr B_n\) is a scalar auxiliary length. The local estimates apply whenever the longer rectangular side is at least \(Q\). A full stage has not undergone any passes. Artificial masks of strength at most 1 are allowed.

**Lemma 6 (observations).** Partition the lattice into squares of side \(Q\), calling their intersections with the rectangle cores and picking a fixed anchor in each nonempty core. There are events called good cores, each decided within maximum distance \(5Q\) of its anchor, with failure probability at most \(2^{-10^9}\). For any collection of good cores where the full-stage physical rows on radius \(3Q\) and their nearest-neighbor layer remain intact, let \(J_g\) be inclusion of the core coordinates. Changes to artificial ports are allowed, as are arbitrary removals of cell ports elsewhere. With \(\Xi=[J_g\ \ Y]\),
\[
 \|\Xi^{\mathsf t}G\Xi\|\le D_1 .                                                  \tag{10}
\]

⟨1⟩1. In the radius-\(2Q\) neighborhood of an anchor require a net of label-\(n\) roots at graph distance at most \(l_0\) from every site, allowing roots in radius \(3Q\). For any site there are at least \(l_0/1000\) eligible centers within this distance. In the longer direction use the interval of length \(l_0/2\) extending into the rectangle, dropping partial tiles at its ends. Transversally a full tile center lies within 128 in the square tiling because the width is at least 128, and within 127 for the narrow tiling. The rectangle contains a shortest coordinate path. A union bound gives failure probability at most \((5Q)^2\exp(-p(L)l_0/1000)\). Also require no active label of height greater than \(Q\) within radius \(3Q\), at cost at most \(2(8Q)^2\,2^{-Q^3}\).

⟨1⟩2. On the radius-\((3Q+1)\) variables consider the linear map of a vector \(u\) to its true residual \((\operatorname{diag}q-A)u\) in radius \(3Q\) and its values on any such net there. Neighborhoods here always intersect the physical rectangle. Almost surely each vector in the kernel vanishes in the core. It suffices to handle real vectors and fix a possible support pattern meeting the core and the net pattern. Some integer \(r\in[Q,2Q]\) has the support count between radii \(r-l_0\) (excluded) and \(r+1\) (included) at most \(10^{-4}l_0^{-2}\) times the count \(d'\) in radius \(r-l_0\). Otherwise iterating the strict reverse inequality at spacing \(l_0+1\), starting with nonempty support at radius \(Q\), gives more than \(\exp(10^{-5}Q/l_0^3)>(8Q)^2\) sites. In that iteration start with \(r=Q+l_0\), so the first inner radius includes the core. There are at least \(Q/(3l_0)\) steps and \(\log(1+10^{-4}l_0^{-2})\ge(10^{-4}/2)l_0^{-2}\). In particular one may select the required radius with \(d'>0\).

⟨1⟩3. Each deep support site has a path of length at most \(l_0\) to a net zero. At the first missing vertex the residual gives a nonzero homogeneous linear constraint on the \(m'\) support coordinates in radius \(r+1\). Select a maximal collection of such missing vertices separated in graph distance by more than two. Their constraints have disjoint support and are independent. Balls of graph radius \(l_0+2\) about them cover the deep sites, so there are at least \(d'/(25 l_0^2)\) constraints. If \(p'\) counts support in radius \(r\), the remaining linear space has dimension less than \(p'\), by step 2. At its \(p'\) nonzero entries the equations prescribe \(q_x=\sum_{y\sim x}u_y/u_x\). The image in these \(p'\) variables is null. Indeed restrict to bounded coordinate sets with denominators bounded away from zero, where the ratio map is Lipschitz. Cover a bounded subset of a space of dimension \(a<p'\) by at most \((1+C/\epsilon)^a\) cubes of side \(\epsilon\), where \(C\) is twice the side of a containing cube. Its image has vanishing \(p'\)-dimensional volume as \(\epsilon\downarrow0\). Take the countable union and then the finite union over patterns. This proves the kernel assertion using only the density of the true variables.

⟨1⟩4. Make the norm in this kernel assertion effective. For each net take a nonzero polynomial minor of maximal generic rank of the residual-and-observation matrix. This is a multiaffine integer polynomial in \(q\) of degree \(k\le(8Q)^2\). For \(0<\delta<1\) its probability of modulus less than \(\delta\) is at most \(2k\delta^{1/k}\) for \(k>0\), zero for \(k=0\). Choose a variable of a top-degree monomial. Apply induction to its coefficient at threshold \(\delta^{(k-1)/k}\) and use the density bound one in the chosen variable for the remaining event (degree one uses the nonzero integer coefficient directly). Require all chosen minors at least \(2^{-Q^{8}}\) in modulus and \(|q_i|\le Q\) throughout. By the preceding bound, a union over at most \(2^{(8Q)^2}\) nets and the Gaussian tail \(2e^{-Q^2/100}\) per site for this last test, the total failure including step 1 is below \(2^{-10^9}\). Count the null set of step 3 as failure. For each input use the selected columns to reproduce the output by inverting the chosen minor on its rows. This works since its rank is maximal. The difference is in the kernel. The permutation formula for the inverse, with size at most \((8Q)^2\) and entries at most \(Q\), bounds the core norm by \(2^{Q^{10}}\) times the output norm.

⟨1⟩5. For \(u=G\Xi v'\), set \(a=\|J_g^{\mathsf t}u\|\), \(b=\|Y^{\mathsf t}u\|\), \(c'=\|v'\|\). On the tested rows the true residual is \(\Xi v'+(\operatorname{diag}q-\operatorname{diag}q^\#)u+iYY^{\mathsf t}u\). Reference changes are at most one, supported on ports of strength at least \(Q^{-32}\) there. The net values are also absorbed at least this strongly. The tests overlap at most \(20^2\) times, and \(\|Y\|\le\sqrt2\). Summing their squared inequalities gives \(a\le2^{Q^{11}}(b+c')\). Taking imaginary parts yields \(b^2\le (a+b)c'\). If \(b\ge c'\) this implies \(b\le(2\cdot2^{Q^{11}}+1)c'\), and otherwise the same bound holds. Substituting proves (10).

**Lemma 7 (decay and comparison).** Give unit cost to edges joining two sites in counted good cores and zero to all others, with permission to discard any positive costs. Between source and output sectors of \(\Xi\) separated by cost at least \(a\), the projected inverse norm is at most
\[
 2D_1\exp(-a/(100D_1)).
\]
If two systems share the region of the sources and a surrounding belt with intact tests in both, use costs only on the common good edges in the belt. If the cost to exit is at least \(a\), the inner common scattering blocks differ in norm by at most \(100 D_1^2\exp(-a/(500D_1))\). In a full stage, for sites separated by \(r\ge D_2\), the mean squared scattering entry between any specified ports (absent entries read as zero) is at most \(e^{-r/D_2}\). The same bound in mean absolute norm holds for the inner block difference with a full-stage belt of radial width \(r\) inside radius at most \(10r\), leaving at least \(10Q\) buffer for the tests at its edges.

⟨1⟩1. Let \(d_*\) be cost distance from the sources. Conjugate \(\mathcal L\) by \(\exp(d_* /(100D_1))\), diagonal on sites. The change is \(J_g\Delta J_g^{\mathsf t}\) of norm at most \(4(e^{1/(100D_1)}-1)\) by the row and column sums. The projected resolvent identity and (10) bound the new projected inverse by \(2D_1\) by the geometric series. Giving coincident columns the same weight proves the first assertion.

⟨1⟩2. For \(a\ge 6\) multiply the first solution by a cutoff in cost distance, equal to one up to \(a/3\), zero from \(2a/3\) on and linear between. Correct the residual in the second system. The commutator with hopping is supported on common good sites at distance at least \(a/3-1\), and has norm at most 4. The attenuated input there and (10) for the correction, including the factor 2 in \(S\), give the stated bound. This applies also to a cut at the physical boundary of a restriction when the cutoff vanishes before the cut. For smaller \(a\) use norm at most 2.

⟨1⟩3. Here is a counting bound also used for perforated systems below. Color the grid by the two coordinate residues modulo 20 so failures in one color are independent (the underlying neighborhoods have radii at most \(5Q\) and tile randomness is included). A simple path of \(k\) distinct cores, successive cores touching even at a corner, has probability at most \(400\cdot 2^k(2^{-10^9})^{k/1600}\) of at least \(k/4\) bad cores. Choose a color containing at least \(k/1600\) bad cores and union over subsets. There are at most \(8^k\) paths per starting core. Given a physical crossing, erase loops of its visited core sequence to obtain such a path. Consecutive cores of the erased path correspond to actual distinct crossing edges in the original path in order. With fewer than \(k/4\) bad cores at least \(k/2-1\) of those edges have two good endpoints. For a radial belt of width \(r\ge D_2\) use the middle half, discarding the partial end cores and keeping costs there. A path has at least \(r/(4Q)\) cores, and except with probability at most \(10^6(1+r)^2 2^{-r/(4Q)}\) every crossing costs at least \(r/(16Q)\). The bound follows by summing the geometric estimates over starting cores and lengths. It remains valid for a belt clipped by a physical edge, as every existing path still crosses in the radial coordinate. For a pair at distance \(r\), use the part of any joining path that crosses from \(r/4\) to \(3r/4\) about one endpoint. After dropping the partial end cores the displacement still exceeds \(r/4\), giving the same count. Using steps 1–2 and unitarity on failure gives the stated \(e^{-r/D_2}\) bounds, since \(D_2\ge(10^6 QD_1)^{100}\). In these estimates a shorter or empty set of possible paths only improves the bound.

### 6. A local density of squared jumps, without an infinite-volume limit

For the wide square tiling on the whole plane define a **finite** number \(d_n^\circ\). In the square of radius \(2\mathscr B_n\) about a tile center, keep whole tiles of the same grid, use stage \(n\), no artificial probes, open physical boundary. At the central tile take the expectation of
\[
 X_i=\frac1{2\cdot64^2}\sum_{a:\ |i-a|_\infty\le\mathscr B_n/2}
                         |S_{ai}|^2 |a-i|_2^2 .                                      \tag{11}
\]
Here \(i\) is the central root port (read zero if absent), \(a\) ranges over root ports, and locations are used in the formula. Thus \(d_n^\circ=\mathbb E X_i\). Translate the same experiment keeping the field and the label uniforms to obtain a local random variable at any bulk tile center. Below write \(B'=\mathscr B_n,\ S'=S_n^\circ\). All statements are uniform in \(w,E\) in the stated ranges.

**Lemma 8 (localisation of the auxiliary calculation).** Let \(r\ge S'\), \(0\le\lambda\le r^{-1/2}\), on a rectangle of longer side at least \(r\). For the full stage \(n\) the following hold.

(a) At every physical site \(i\) the expected sum over all ports there and all destinations of \(|S_{ai}|^2 |a-i|_2^2/2\) is at most \((B')^3\). At sites at least \(4B'\) from all physical sides the expected sum is at most \(64^2 d_n^\circ\) times the tile-center indicator, plus \((B')^{-10}\). At a bulk center the truncated root-to-root contribution divided by \(64^2\) differs from (11) in mean absolute value by at most \((B')^{-20}\). The latter comparison also works when only this fixed neighborhood is intact through radius \(2B'\), with arbitrary permitted changes beyond it.

(b) In a square of side \(N\ge S'\) divisible by 64 with whole tiles, no probes and affine data \(f(i)=i\in\mathbb R^2\),
\[
 \left|N^{-2}\mathbb E{\cal E}_S(f)-d_n^\circ\right|\le (B')^{-2}.                \tag{12}
\]
In the deep interior of a square of radius \(r\) where the stage is intact, possibly with the stated probes, the sum of the directed jumps from roots in radius \(r/4\) to roots within distance \(B'/2\) of each of them, weighted by \(|a-i|_2^2/(2r^2)\), is at least \(d_n^\circ/100\) with probability at least \(0.99\), provided \(d_n^\circ\ge10^{-2000}\).

(c) For scalar or vector data supported in a square of radius \(r\) of Euclidean Lipschitz constant \(K/r\) (distances on the lattice), the full-stage mean energy is at most
\[
 10^7 K^2(d_n^\circ+(B')^{-2}).                                                 \tag{13}
\]
In a wide square let \(M_0\ge 100\), \(r\ge S'M_0^{100}\), and assume the square of radius \(M_0^2r/4+4B'\) about \(c_0\) lies inside the volume. A scalar voltage \(\phi\) is zero through radius \(2r\), one from \(M_0r\) to \(2M_0r\), zero from \(M_0^2r/4\) on, with interpolation linear in log radius on each intervening interval. Then
\[
 \mathbb E{\cal E}_S(\phi)
 \le \frac{10^{10}(d_n^\circ+1)}{\log M_0}+10^{10}M_0^4(B')^{-2}.                 \tag{14}
\]

⟨1⟩1. Lemma 7 bounds the expected tail beyond \(B'/2\) by
\(\sum_{k\ge B'/2}100k^3 e^{-k/D_2}\le(B')^{-100}\).
For example \(e^{-x}\le200!/x^{200}\), and \(B'\ge D_2^{1000}\). Nearer terms use unit row mass and at most two ports per site. Compare the inner block of radius \(B'/2\) to the cut at \(2B'\) by Lemma 7 in the common belt from \(3B'/4\) to \(7B'/4\). For this comparison at a general bulk site, center the cut at that site, retain the existing grid and keep just the whole tiles within the cut. Where the site is not a tile center, its outgoing contribution after removing the probes is zero. Even after multiplication by \(100(B')^5\) the expected cutting error is below \((B')^{-100}\) by (9).

⟨1⟩2. In that local square, except with probability at most \((B')^{-90}\), no label has height \(>B'\) and the true inverse has norm at most \((B')^{100}\). Indeed union-bound the heights by \(2(5B')^2 2^{-(B')^3}\). For the inverse, the mean of the \(q\)'s is Gaussian independent of their centered differences, with density at most \(5B'\) by the site count and \(w\ge2\). It shifts all eigenvalues equally, so the failure probability is at most \(2(5B')^3(B')^{-100}\). On this event the inverse with cell ports and without probes has norm at most \((B')^{300}\). For unit forcing and solution \(u\), absorption gives \(\|Y^{\mathsf t}u\|\le\sqrt{\|u\|}\), and the true inverse gives
\[
 \|u\|\le (B')^{100}\{1+((B')^{16}+2)\sqrt{\|u\|}\}.
\]
This proves the claim by separating \(\|u\|\le1\) and its complement. Adding the probe diagonal now changes the old inverse by at most \(2\lambda (B')^{600}\) by a Neumann series. Between old ports the scattering difference is bounded by \(4\lambda(B')^{600}\). Entries involving a new port, omitting the identity, are bounded by \(4\sqrt\lambda(B')^{300}\). Since \(S'\ge(B')^{10^6}\), these bounds with \(\big||a|^2-|b|^2\big|\le2|a-b|\) for contractions allow the claimed errors even with \(100(B')^5\) as multiplier and unitarity on failure. The truncated comparison only needs intact rows in the common belt and interior. This proves (a).

⟨1⟩3. Sum (a) in the large square. Within \(4B'\) of its boundary use at most \(20NB'\) site contributions of size \((B')^3\) and the corresponding omitted bulk scores (bounded by \(64^2(B')^2\) per center). Inside use the mean absolute comparison, including the tail. This gives (12). In the deep square, the number \(m'\) of centers lies between \(r^2/(10\cdot64^2)\) and \(r^2/64^2\). Each \(X_i\le (B')^2\), and the local copies are independent when the two centers are more than \(5B'\) apart. Hence the variance of their average is at most \(200(B')^6/m'\) by summing covariances. The chance of a deviation exceeding \(10^{-2000}/4\) is at most \(3200\cdot10^{4000}(B')^6/m'\). The mean absolute comparison costs a further \(4\cdot10^{2000}(B')^{-20}\) by Markov at the same tolerance. Their sum is below \(0.01\). Restoring the factor \(64^2m'/r^2\) gives (b).

⟨1⟩4. By symmetry one may count outgoing terms from the support twice. A square of radius \(r\) contains at most \(9r^2\) sites, with at most \(100 r B'\) in the four edge layers of the ambient rectangle (this covers a narrow rectangle). Part (a) gives (13). For (14) first discard jumps longer than \(B'/2\) at cost at most \(20 M_0^4(B')^{-100}\) using the global Lipschitz bound \(2/r\). For the rest with starting radius \(s'\), the difference is bounded by
\[
 10 |a-i|_2/(\max(r,s')\log M_0).
\]
This follows from the slopes of the logarithmic ramps, \(\log(M_0/8)\ge(\log M_0)/2\), and \(B'<r\). At most \(8s'\) sites have integer radius \(s'\ge1\). Summing \(\max(r,s')^{-2}\) over the support gives at most \(50\log M_0\) by integral comparison. Part (a) proves (14).

**Corollary 9.** Put \(D_*=\mathscr B_0^{100}\). For all \(m>n\),
\[
 d_m^\circ\le d_n^\circ+10^6 b_n(1+d_n^\circ),\qquad 0\le d_n^\circ\le D_* .          \tag{15}
\]
⟨1⟩1. Use (12) in a square of side divisible by 64 exceeding \(S_m^\circ\) and apply (8) to the entire square with affine data. Each tile has oscillation at most 100. The two errors in (12) are below \(b_n\), since the indices in (9) increase. This proves the first inequality. Apply it directly from 0, with \(d_0^\circ\le\mathscr B_0^2\), to obtain the second.

### 7. A quantitative decrease forced by the planar geometry

Use fixed parameters
\[
 u_*=10^{-2000},\quad M_0=2^{D_*^{20}},\quad
 a_*=2^{-M_0^{1000}},\qquad \delta_*=a_*^4 .
\]
For the tile assignment of §4, use disjoint slots of lengths \(2^{-L_j^3/2}\) in the independent unit interval, in increasing order of \(j\). Within a slot accept on its initial segment of the required conditional length. Step 1 of Lemma 5 justifies this implementation.

**Proposition 10.** If \(n\ge0,\ L_n\ge\delta_*^{-1}\), \(m>n,\ L_m\ge S_n^\circ M_0^{1000}\), then
\[
 d_n^\circ\ge u_*\quad\Longrightarrow\quad d_m^\circ<d_n^\circ-\delta_* .           \tag{16}
\]

⟨1⟩1. Fix such a pair and write \(r=L_m^{100}, H_*=M_0^2r\). Use a finite square of side \(N\) a multiple of \(H_*\) with \(N\ge100 S_m^\circ H_*^{10}\), tiled by squares of side \(H_*\), called large squares. Their centers \(c_D\) use the integer site at half the side from the lower left. Align the 64-grid, so no small tile straddles two large squares. Start at stage \(n\) and pass to \(m\) only in the gaps, the small tiles whose root location has distance strictly between \(r\) and \(H_*/3\) from its large center. Denote the intermediate matrix with no artificial ports by \(S'\). In each large square \(D\) let \({\cal P}_D\) be the absence of all uniform draws in slots with indices at least \(m\). Its failure probability is at most \(2H_*^2\,2^{-L_m^3/2}<r^{-10}\), since \(M_0\le L_m\). On \({\cal P}_D\) the gap has no ports, and no small tile of \(D\) has a surviving port upon completion of the complementary pass. These events inspect no hidden real shift of a port being closed. In fact any label below \(m\) forces its slot test to pass the absence requirement automatically, so that for a still active such label the event uses only other tiles.

⟨1⟩2. Choose a uniformly random large square \(D\), independently. Write \(c_0=c_D,\ {\cal P}={\cal P}_D\), and \(I_c\) for the intermediate root ports in radius \(r\) there. Use two-component affine data \(f(i)=i\), \(\mathsf F_\nu(i)=(i_\nu-c_{0,\nu})/r\) on ports, also writing \(\mathsf F_\nu\) for the corresponding diagonal, \(\mathsf F_{I,\nu}={\bf1}_{I_c} \mathsf F_\nu\). Define the real first variation
\[
 H_c^0=\sum_{\nu=1}^2\operatorname{tr} \mathsf F_{I,\nu}(\mathsf F_\nu-S'\mathsf F_\nu S'^*).
\]
Assume towards contradiction \(d_n^\circ\ge u_*\), \(d_n^\circ-d_m^\circ\le\delta_*\). We claim
\[
 \mathbb E[{\bf1}_{\cal P}|H_c^0|]\le a_* .                                        \tag{17}
\]
To prove this choose simultaneously in every large square its own sign of \(H_{c,D}^0\) and define site data
\[
 \psi(i)=-{\bf1}_{{\cal P}_D}\operatorname{sgn}(H_{c,D}^0)\,
         (i-c_D)\min(1,(2-|i-c_D|_\infty/r)_+).
\]
The nearest-neighbor increments of \(\psi\) are at most 5 by the product rule and vanishing near seams, so the Euclidean Lipschitz bound is 10. On the intermediate ports the adjustment is exactly the signed affine change on the inner sets on \({\cal P}_D\). On the final ports it vanishes. The sign depends only on the intermediate open matrix. These data are admissible in (8) on the complementary pass. For \(0<t'<1\), symmetry and unitarity give
\[
 N^{-2}\mathbb E{\cal E}_{S'}(f+t'\psi)
 =N^{-2}\mathbb E({\cal E}_{S'}(f)+t'^2{\cal E}_{S'}(\psi))
     -2t'M_0^{-4}\mathbb E{\bf1}_{\cal P}|H_c^0|.
\]
Indeed the cross term is twice the pairing of \(\psi\) with \(f-|S'|_{\rm ent}^2 f\) for the entrywise squared matrix, whose rows have sum one. First use (8) on the gaps for \(f\), then on the complement for \(f+t'\psi\), with \(c_f\le11\). Use \({\cal E}_{S'}(\psi)\le100{\cal E}_{S'}(f)\), (12), (15) and \(\sum\omega_D^2/N^2\le10^4\) for the small tiles. They give
\[
 2t'M_0^{-4}\mathbb E{\bf1}_{\cal P}|H_c^0|
 \le \delta_*+10^{10}(1+D_*)(b_n+t'^2).
\]
Take \(t'=a_*^2\) and \(b_n\le \delta_*^{10}\). This proves (17).

⟨1⟩3. Add artificial ports on every site of the annulus
\[
 {\cal C}=\{M_0 r\le|i-c_0|_\infty\le2M_0 r\},\qquad
 \lambda=M_0^{10}/r .
\]
In the augmented intermediate system let the blocks of \(S\) be \(D',T_c,B_c\) as in (1), with \(B_c\) on the new ports. The root sets are unchanged. Write \(K=\|T_c\|_2^2\). We have \(\lambda\le\min(L_m^{-32},r^{-1/2})\). Use the same first pass with these probes and the voltage of (14). On \({\cal P}\), the intermediate energy is \(K\), since all roots have voltage zero. The radius \(M_0^2r/4\) support fits in \(D\) with clearance at least \(4\mathscr B_n\) also at an edge square. The sum of squared small-tile oscillations is bounded by \(10^7 M_0^4\) by counting the sites within \(H_*+100\) and using the Lipschitz bound \(2/r\). Thus (8) and (14) imply
\[
 \mathbb E[{\bf1}_{\cal P} K]\le
 10^{10}(1+D_*)/\log M_0+10^{12} M_0^4(\mathscr B_n^{-2}+b_n)(1+D_*)
 \le 10^{-20000}.                                                              \tag{18}
\]
The strong separation here uses \(D_*\ge 10^{10^6}\), \(\log M_0=D_*^{20}\log2\), and \(L_n\ge\delta_*^{-1}\).

⟨1⟩4. The augmented intermediate system satisfies the following estimate for transmission across the retained walls.
\[
 \mathbb E\sum_{\substack{a\ {\rm root}\\|a-c_0|_\infty\ge100 H_*}}
 \sum_{j\in{\cal C}} |\mathsf F(a)|_2^2 |S_{aj}|^2\le 1/100.                              \tag{19}
\]
Here and below \(\mathsf F(a)\) denotes the pair of affine values. We give details to ensure uniformity in \(N\). For any large square centered at \(c\), the belt from \(1.4H_*\) to \(1.6H_*\) about \(c\) lies in intact walls wherever physically present, with buffer at least \(H_*/20\) to gaps after rounding. At an attaining coordinate the distance to the nearest grid center coordinate is at least \(0.4H_*\), whereas the gap ends at \(H_*/3\). Call the square successful if every crossing of this belt costs at least \(H_* /(100Q)\) on intact good-good edges of the belt. The proof of Lemma 7 step 3 on its middle half gives failure probability at most \(2^{-H_* /(100Q)}\): the erased path has at least \(H_* /(20Q)\) vertices and one sums at most \(10^6(1+H_*)^2\) geometric bounds. This test is supported within \(3H_*\) of \(c\) and succeeds vacuously if no crossing exists. It uses no artificial-mask randomness.

Take any path from a site of \({\cal C}\) to a site at radius \(s'\ge100H_*\). Loop erase its sequence of large squares, obtaining \(k\ge s'/(2H_*)\) distinct squares starting at \(D\). Outside an event of probability at most \(2^{-s'/(10^7Q)}\), every such sequence has at most \(k/4\) failures. Indeed the 400-color count of Lemma 7 now bounds the sum by
\(\sum_{k\ge s'/(2H_*)}400\,16^k\,2^{-k H_* /(160000Q)}\),
giving the assertion. For each of its successful squares whose center is at distance \(>2H_*\) from the destination, the original path visits that square and must subsequently cross its belt. Discarding at most 25 near the destination leaves at least \(k/4\) such squares for \(k\ge50\). A color class contains at least \(k/1600\) of them, with disjoint belts. The path therefore costs at least \(s'/(4\cdot10^5 Q)\). Use Lemma 7 step 1 on all intact wall costs and unitarity on failure. Since \(D_2\ge(10^6 QD_1)^{100}\) and \(H_*\ge S_n^\circ\), the expected squared entry is at most \(e^{-s'/D_2}\). Summing at most \(10^4(s')^5 e^{-s'/D_2}\) per radius (including all source sites) gives (19) by the tail estimate of Lemma 8. This proof includes a large square touching the physical boundary.

⟨1⟩5. There is an event \({\cal G}\) of probability at least \(1/2\), contained in \({\cal P}\), on which
\[
 K\le10^{-10000},\quad
 10^{-2003}\le
 J_c:=\tfrac12\sum_{a,j\in I_c}|D'_{aj}|^2 |\mathsf F(a)-\mathsf F(j)|_2^2
 \le M_0,\qquad
 \|\mathsf F_\nu T_c\|_2\le M_0^3 .                                                     \tag{20}
\]
Indeed (18) gives the first except with probability \(10^{-10000}\) on \({\cal P}\). Lemma 8(b) in the deep square gives the lower bound except with probability 0.01, since the deep neighborhoods are wholly intact. For the upper bound extend \(\mathsf F\) from \(I_c\) by the same radial cutoff as in step 2, without the sign or indicator. It has support radius \(2r\) and Euclidean Lipschitz bound \(10/r\). Apply (13) with radius \(2r\) (the probe strength is at most \((2r)^{-1/2}\)), and (8) with sum of squared oscillations at most \(10^9\) (at most \((4r+201)^2\) tiles of oscillation at most \(1000/r\)). The expected internal contribution is bounded by \(10^{13}(1+D_*)\), giving exceptional probability at most 0.01. In (19) the far weighted squared norm is at most 1 except with probability 0.01, and the near squared norm is at most \(10^4M_0^4 K\). Including the slot error proves the asserted probability.

⟨1⟩6. A deterministic cutoff comparison will also be used later. For a solution matrix \(\Psi=GY_{\rm sources}\) and a site multiplier \(\varphi\) with nearest-neighbor differences at most \(a'\), assume both endpoints of every changing edge have an artificial port of strength \(\lambda\). Write \(Y_{\rm belt}\) for those artificial columns, or any larger set of such columns. The commutator residual \([-A,\varphi]\Psi\) equals \(Y_{\rm belt}C'\) with
\[
 \|C'\|_2\le(4a'/\lambda)\|Y_{\rm belt}^{\mathsf t}\Psi\|_2 .                       \tag{21}
\]
Indeed divide each changed-edge coefficient by the two square-root strengths and bound the operator norm by row and column sums. The absorbed correction has norm at most \(\|C'\|_2\) by Lemma 1. This works also after right multiplication of the source columns and when correcting in a different system agreeing on the support of the cutoff including changing edges.

On \({\cal P}\) put \(J_c'=I_c^c\) among the root ports. All \(J_c'\) ports are beyond the annulus. Use sources \(J_c'\) with identity or \(\mathsf F_\nu|_{J_c'}\) on the right, and a cutoff one inside \(M_0r\), zero from \(2M_0r\) on, linear in between. The cutoff kills the original sources. By (21), symmetry and (20), on \({\cal G}\) we have for both components
\[
 \|D'_{I_c J_c'}\|_2+\|D'_{I_c J_c'}\mathsf F_\nu|_{J_c'}\|_2
 \le4(\sqrt K+M_0^3)/(M_0r\lambda)\le M_0^{-7}.                                  \tag{22}
\]

⟨1⟩7. Form the analytic function
\[
 h_c(z)=\sum_{\nu=1}^2\operatorname{tr}\mathsf F_{I,\nu}
 \big[\mathsf F_\nu\det S(z)- S(z)\mathsf F_\nu\operatorname{adj} S(z)\big],
\]
where \(S(z)\) closes the artificial ports by (1). On the circle its modulus is that of \(H_c(z)\), the real expression for \(H_c^0\) with \(S'\) replaced by \(S(z)\), by unitarity. On \({\cal G}\),
\[
 |h_c(0)|\ge10^{-2005},\qquad \int |H_c(z)|^{1/4}\,dm(z)\le M_0^{10}               \tag{23}
\]
for normalised circle measure \(m\).

⟨2⟩1. We have \(D'D'^*=I_{\rm id}-T_cT_c^*\), hence \(|\det D'|\ge\sqrt{1-K}\) by multiplying \(1-\lambda_j\) over eigenvalues of \(T_cT_c^*\), and \(\|(D')^{-1}-D'^*\|_{\rm tr}\le K/\sqrt{1-K}\). In \(h_c(0)/\det D'\), replacing the internal block of the inverse by the adjoint costs at most \(4K\) by \(\|\mathsf F_{I,\nu}\|\le1\). The internal expression then equals
\[
 J_c+\sum_{a\in I_c}|\mathsf F(a)|_2^2\big(1-\sum_{j\in I_c}|D'_{aj}|^2\big).
\]
This follows by expanding the square and using symmetry. The added term lies between 0 and \(2(K+M_0^{-14})\). The external trace has modulus at most \(2M_0^{-7}(M_0^{-7}+2K)\) by (22) and the inverse-adjoint difference. This proves the lower bound and also bounds the expression with \(D',D'^*\) throughout by \(2M_0\) in modulus.

⟨2⟩2. Write \(\Delta=S(z)-D'\). In \(H_c(z)\) the two linear terms for each component are conjugates with trace coefficient \(T_c^{\mathsf t}\mathsf F_\nu D'^* \mathsf F_{I,\nu}T_c\), of trace norm at most \(M_0^3\sqrt K\) by the Hilbert–Schmidt product inequality. Lemma 2 applies, since \(|z|=1\). The quadratic term is bounded by \(\|\mathsf F_{I,\nu}\Delta\|_2\|\Delta \mathsf F_\nu\|_2\). The sandwich scales of Lemma 2 are at most \(K,\sqrt K M_0^3\), respectively. Cauchy–Schwarz with moments \(1/2\) and subadditivity at exponent \(1/4\), including the constant from step 1, give the second bound of (23).

⟨1⟩8. The common closing shift of the \(q_i\) on \({\cal C}\) is \(\lambda u\), with \(u\) standard Cauchy under \(m\). On \({\cal P}\), recomputing the labels after this shift gives exactly \(H_c(z)=H_c^0(q+\lambda u{\bf1}_{\cal C})\) using the same acceptance uniforms. Every affected tile lies wholly in the gap and no higher slot was drawn there. The gap uses true values throughout in the intermediate system on this event, and all other tiles are disjoint. The event itself is unchanged. For \(|u|\le M_0^{100}\) the \(L^2\) norm of the shifted density relative to the true one is
\[
 \exp\big(|{\cal C}|\lambda^2 u^2/(2w^2)\big)\le\exp(M_0^{224}),
\]
by completing the square and \(|{\cal C}|\le25 M_0^2r^2\). The choice of test square is independent. For \(b=10^{-40000}\), by (17), Markov and Cauchy–Schwarz the joint probability of \({\cal G}\) and \(|H_c(z)|>b\) under circle and original randomness is at most
\(M_0^{-100}+\exp(M_0^{224})\sqrt{a_*/b}\le2 M_0^{-100}\),
where the first term bounds the Cauchy tail. Consequently
\[
 \mathbb E {\bf1}_{\cal G}\int |H_c(z)|^{1/8}\,dm
 \le b^{1/8}+M_0^5\sqrt{2M_0^{-100}}<10^{-1000}.
\]
Yet the left side is at least \(\tfrac12(10^{-2005})^{1/8}\) by (23) and submean for \(|h_c|^{1/8}\). For clarity, if \(h_c\) is rational and regular on the closed disk, \((|h_c|^2+\varepsilon)^{p/2}\) has Laplacian \(2p|h_c'|^2(|h_c|^2+\varepsilon)^{p/2-2}(\varepsilon+(p/2)|h_c|^2)\ge0\). Its circular mean is nondecreasing by integration over concentric disks, and one can let \(\varepsilon\) decrease to zero. Lemma 1 supplies regularity. This contradiction proves (16).

**Corollary 11 (a bounded list of scales).** Define integers by
\[
 n_0=\delta_*^{-1},\qquad n_{j+1}=S_{n_j}^\circ M_0^{1000},\qquad
 j_*=2D_*/\delta_* .                                                            \tag{24}
\]
For every \(|E|\le4096,\ w\in[2,3]\), at least one of the indices \(n=n_j,\ 0\le j<j_*\) has \(d_n^\circ<u_*\). For this choice set \(m=n_{j+1}\) and \(r=L_m^{100}\). Always \(r\le r_*:=L_{n_{j_*}}^{100}\).

⟨1⟩1. Each pair satisfies the scale ordering of Proposition 10, since \(L_k\ge k\) for all integers \(k\ge0\). If none of the starting indices worked, summing (16) would force a negative density by (15). The deterministic recursion (24) involves only finitely many integer operations. No numerical evaluation of any \(d_n^\circ\), and no common winning index for different energies, is required.

### 8. From a small auxiliary density to a contraction in a physical rectangle

Fix \(w,E,n,m,r\) as in Corollary 11, and put \(C_0=10^6,\ \lambda=C_0/r,\ s=1/4\). Use any finite physical rectangle containing two sites \(x,y\) at distance \(|x-y|_\infty\ge10r\). In this section the system has true Gaussian potentials and any deterministic mask of ports of strength \(\lambda\), at most one per site. Let \(X,Y'\) be arbitrary sets of these ports within radius \(r\) of \(x,y\), respectively. Fill any unoccupied sites of
\[
 {\cal C}=\{i\text{ in the rectangle}:2r\le |i-x|_\infty\le4r\}
\]
with a port. Use the filled scattering matrix to define
\[
 U=\|S_{{\cal C}X}\|_2,\qquad V'=\|S_{{\cal C}Y'}\|_2,\qquad D''=\|S_{Y'X}\|_2 .
\]

**Lemma 12.** Uniformly in the masks,
\[
 \mathbb E U^2\le10^{-1900},\qquad
 \mathbb E\|S^{\rm old}_{Y'X}\|_2^s\le10^{-10}\mathbb E(V')^s.                    \tag{25}
\]

⟨1⟩1. Retain the filled mask in the auxiliary scheme from stage \(n\) to \(m\). The radial voltage one through \(r\), zero from \(2r\) on and linear between has Lipschitz bound \(1/r\) and support radius \(2r\). Use (13) with radius \(2r\), and (8) on the entire rectangle. Its small-tile oscillation charge is at most \(10^8\), since a narrow tile has diameter below 150, at most \((4r+301)^2\) affected tiles occur and each oscillation is at most \(150/r\). All size conditions hold since the longer side is at least \(10r\), \(r\ge S_n^\circ\), and \(\lambda\le\min((2r)^{-1/2},L_m^{-32})\). The squared stage-\(m\) block \(U_m^2\) for the corresponding artificial ports is bounded by the energy. Thus
\(\mathbb EU_m^2\le(1+b_n)4\cdot10^7(d_n^\circ+\mathscr B_n^{-2})+10^8b_n\le10^{-1980}\).
This use of (13) includes narrow rectangles, where the edge contribution alone suffices.

⟨1⟩2. The probability of any slot at level at least \(m\) in a tile touching radius \(5r\) is at most \(2(10r+301)^2 2^{-L_m^3/2}\le r^{-10}\). Otherwise the stage-\(m\) and true systems agree there. Cut off the stage-\(m\) fields sourced at \(X\) by a multiplier one through \(2r\) and zero from \(3r\) on, linear in between. By (21) the output in \({\cal C}\) in the true system has \(U\le(1+4/C_0)U_m\). Specifically, the absorbed cutoff fields themselves cost at most \(U_m/2\), and the correction costs \(4U_m/(2r\lambda)\) before multiplying by 2. On failure \(U^2\le(2r+1)^2\) by unitarity. This gives the first inequality in (25).

⟨1⟩3. Close just the newly added ports with one common phase. By (1), Lemma 2 and \((a+b)^s\le a^s+b^s\), the mean over that phase of the \(s\)-power of the resulting block is at most
\((D'')^s+10^4(UV')^s\).
The closed system is the old mask with Gaussian variables \(q_i\) shifted on the new sites by a common amount \(v\) of Cauchy scale \(\lambda\). This mixture dominates \(1/(10^4 C_0)\) times the unshifted law. Indeed at each output point take whichever of \([0,1/(10r)]\) and \([-1/(10r),0]\) makes the linear exponent in the product density ratio nonnegative. The quadratic exponent is at least \(-81r^2 v^2/(2w^2)\ge-1\). The chosen interval has probability at least \(1/(100 C_0)\) by the Cauchy density. Therefore
\[
 \mathbb E\|S^{\rm old}_{Y'X}\|_2^s\le10^8 C_0\,\mathbb E[(D'')^s+(UV')^s].       \tag{26}
\]

⟨1⟩4. Deterministically \(D''\le2^{-10000}V'\). For integer \(l'=\lceil 8/\lambda\rceil\le9r/C_0\) put \(r_j=4r-jl'\), \(j=0,\ldots,10000\). For the fields sourced at \(Y'\) cut off to one through radius \(r_j\), zero from \(r_{j-1}\) on, linearly between. The source disappears and (21) bounds the norm of the scattering output through \(r_j\) by half the norm in the part of \({\cal C}\) through \(r_{j-1}\), since \(4/(l'\lambda)\le1/2\). The starting norm for the latter is \(V'\) and \(r_{10000}>2r\). This proves the claim by iteration and transpose symmetry.

⟨1⟩5. For \(U\) keep the field through radius \(3r\) and replace the exterior by fresh independent Gaussians, giving \(U_{\rm in}\). For \(V'\) keep the field strictly outside that radius and replace the rest by a second independent copy, giving \(V'_{\rm out}\). The mask is unchanged. For \(U_{\rm in}\) use a cutoff one through \(2r\), zero from \(3r\) on. For \(V'_{\rm out}\) use zero through \(3r+1\), one from \(4r\) on. Correct the two cutoff fields in the original system as in step 2. The slope is at most \(2/r\), so \(U\le2U_{\rm in}, V'\le2V'_{\rm out}\). These two comparison variables are independent with the respective original laws, by disjoint use of original variables and fresh copies. Hence
\[
 \mathbb E(UV')^s\le 4^s(\mathbb EU^2)^{s/2}\mathbb E(V')^s .
\]
The multiplier in (26) is thus at most \(10^{14}(2^{-2500}+2\cdot 10^{-1900/8})<10^{-10}\), proving (25).

**Lemma 13.** For every finite rectangle, any such deterministic mask, and port subsets \(X,Y'\) within radius \(r\) about any sites \(x,y\) (no separation restriction), one has
\[
 \mathbb E\|S_{Y'X}\|_2^{1/4}\le 100 r^{1/4}\exp(-|x-y|_\infty/(8r)).              \tag{27}
\]
⟨1⟩1. At distance at least \(10r\), partition \({\cal C}\) into at most 100 subsets of diameter at most \(r\), by dividing the containing square along each axis into consecutive intervals of at most \(r+1\) lattice points. Choose a center in each nonempty subset. Their distances to \(y\) are at least \(|x-y|_\infty-4r\). The \(s\)-power of the Hilbert–Schmidt norm \(V'\) is bounded by the sum of those powers for the subsets. The filled mask belongs to the same class. Thus the supremum of the moments over masks, sets and centers at distance at least \(l'\) is at most half the corresponding supremum at \(l'-4r\) when \(l'\ge10r\), by (25). The supremum over an empty family is zero. At smaller separations use \((2r+1)^{1/4}\) by rank and unitarity. Iterating and using \(\log2>1/2\) gives (27), also if the rectangle is too short to admit the first step.

### 9. Central real energies and total variation

**Lemma 14.** For every finite rectangle at \(|E|\le4096,\ w\in[2,3]\), the physical real inverse in \(J\)-units, denoted \(G^0=(\operatorname{diag}q-A)^{-1}\), satisfies
\[
 \mathbb E|G^0_{xy}|^{1/8}\le 10^3 r_*^{1/4} e^{-|x-y|_1/(32r_*)}.                \tag{28}
\]
⟨1⟩1. For distinct sites place just the two artificial ports there. With \(g\) the two-site compression of \(G^0\), its damped version is \((I-i\lambda g)^{-1}g\) by inverse subtraction. Direct expansion of that matrix gives
\[
 G^0_{xy}=S_{xy}\det(I-i\lambda g)/(2i\lambda).
\]
This is a compression identity in the full patch. Conditional on the remaining variables and the difference of the two potentials, \(g^{-1}\) is a fixed real symmetric matrix plus the independent common mean times identity. That mean is Gaussian with variance \(w^2/2\), with density at most one. For any translate of such a density the integral of the inverse square root of the modulus is at most \(1+2\int_0^1 x^{-1/2}dx=5\). Diagonalising the fixed matrix gives \(\mathbb E\|g\|^{1/2}\le10\). Hence
\(\mathbb E|\det(I-i\lambda g)|^{1/4}\le11\).
The same one-coordinate integration gives a diagonal \(1/8\)-moment at most 5.

⟨1⟩2. Use Cauchy–Schwarz in step 1 with (27), \((2\lambda)^{-1}\le r\), \(|x-y|_\infty\ge |x-y|_1/2\), and \(r\le r_*\). The bound is uniform even though the choice in (24) may depend on the deterministic energy. No integration of a random choice of scales is needed.

**Lemma 15.** For \(I_0=[-4096,4096]\) in \(J\)-units, on every finite rectangle
\[
 \mathbb E|\mu_{xy}|(JI_0)\le 10^9 r_*^{1/4} e^{-|x-y|_1/(32r_*)}.              \tag{29}
\]
⟨1⟩1. At a fixed real energy define \(R_{y|x}(E)=G^0_{yx}(E)/G^0_{xx}(E)\), for \(y\ne x\), using the almost sure inverse. By elimination this is the \(y\)-entry of the inverse with \(x\) deleted applied to the neighbor vector of \(x\). It does not involve \(v_x\). At poles use the deleted formula when it exists, and assign zero at the remaining exceptional energies. Write \(G^0_{xx}=1/(wv_x-b)\) with real \(b=E+p^{\mathsf t}G^{(x)}p\), \(p\) the neighbor vector. At all such \(b\),
\[
 \rho_w(b)\le10\,\mathbb E_{v_x}|wv_x-b|^{-1/8}.                                \tag{30}
\]
Indeed the probability of \(|wv_x|\le6\) is at least \(3/4\) by the variance bound. The resulting lower bound is \((3/4)(6+|b|)^{-1/8}\). The density \(\rho_w(b)\le e^{-b^2/18}\) is at most 1 for \(|b|\le6\). For \(|b|\ge6\), \((6+|b|)^{1/8}e^{-b^2/18}\) decreases. This proves (30).

⟨1⟩2. Conditional spectral averaging at \(x\) gives, for any nonnegative measurable \(g_0(E)\) independent of \(v_x\),
\[
 \mathbb E_{v_x}\int g_0(E)\,d\mu_{xx}(JE)
   =\int g_0(E)\rho_w(b(E))\,dE .                                               \tag{31}
\]
Indeed diagonalise the deleted operator. Off its eigenvalues \(b(E)=E+\sum_j c_j/(e_j-E)\) with \(c_j\ge0\), and \(b'=1+\sum_j c_j/(e_j-E)^2\). Between successive genuine poles it increases from \(-\infty\) to \(+\infty\) (using also the two outside intervals). Solving \(wv_x=b(E)\) gives the eigenvalues with positive \(x\)-mass, of weight \(1/b'\) by normalising the column with root component one. Any canceled pole is reached by these roots only at a null value of \(v_x\). States orthogonal to the coupling there have zero \(x\)-mass. Changing variables proves (31).

⟨1⟩3. The finite spectrum is simple almost surely since the discriminant polynomial is nonzero for distinct sufficiently separated diagonal values (the hopping norm is at most 4). At an eigenvalue with both endpoint components nonzero its mark in absolute value is bounded by
\[
 |u_j(x)|^2|R_{y|x}(e_j)|^{1/8}+|u_j(y)|^2|R_{x|y}(e_j)|^{1/8}.
\]
Indeed use the term based at the larger component, so the modulus of the ratio is at most one and the \(1/8\)-power dominates it. The ratios at the marked levels agree with the eigenvector ratios by step 2. For a zero mark the upper estimate is automatic. Apply (31), (30) and the equality \(G^0_{yx}=R_{y|x}G^0_{xx}\) at fixed energy, then integrate (28). The multiplier is bounded by \(2\cdot8192\cdot10\cdot10^3<10^9\). The diagonal uses total mass one.

### 10. Spectral tails and conclusion

**Lemma 16.** For \(2\le w\le3\), every finite rectangle, \(s'=1/2\), and \(|E|\ge4096\),
\[
 \mathbb E|G^0_{xy}(E)|^{s'}\le5(12/\sqrt{|E|})^{|x-y|_1},\qquad
 \mathbb E|\mu_{xy}|(\{|E_{\rm phys}|\ge4096J\})\le10^7\,2^{-|x-y|_1}.           \tag{32}
\]

⟨1⟩1. Uniformly for \(b\in\mathbb R\), under weighting of \(\rho_w(a)\) by \(|a-b|^{-1/2}\) and normalising, \(|a|\le |E|/2\) has probability at least \(1/2\). The normalisation is at least \((3/4)(6+|b|)^{-1/2}\) as before. For \(|a|> |E|/2\),
\(\rho_w(a)\le\sqrt2 e^{-E^2/144}\rho_{\sqrt2 w}(a)\).
For \(|b|\le100\), the inverse square-root integral against the wider density is at most 5. For \(|b|>100\), split at \(|a|=|b|/2\), obtaining an upper bound
\((2/|b|)^{1/2}+5\sqrt2 e^{-b^2/288}\)
by repeating the density comparison. Thus the wider integral is at most \(100(6+|b|)^{-1/2}\) (for the second term use decreasing \(\sqrt{6+|b|}e^{-b^2/288}\) beyond 100). This proves the claimed half.

⟨1⟩2. In any row \(x\) the entry is a numerator independent of the potential at \(x\), divided by \(wv_x-b\). Thus multiplication by \(|wv_x-E|^{1/2}\) inside its half-moment increases the conditional integral by a factor at least \(\sqrt{|E|/2}/2\). For \(x\ne y\) the row equation and subadditivity now give
\[
 \mathbb E|G^0_{xy}|^{1/2}\le(12/\sqrt{|E|})\max_{j\sim x}\mathbb E|G^0_{jy}|^{1/2},
\]
using four neighbors and \(8\sqrt2<12\), with an empty maximum zero. The diagonal is bounded by 5 by one-site integration. The maximum over \(x\) in the finite graph, finite by the two-coordinate calculation of Lemma 14, cannot exceed 5 by the strict contraction. Iterate for \(|x-y|_1\) steps.

⟨1⟩3. The comparison (30) also holds for exponent \(1/2\), since \((6+|b|)^{1/2} e^{-b^2/18}\) is at most \(\sqrt{12}\) for \(|b|\le6\) and decreases beyond. Repeat Lemma 15 steps 2 and 3. For \(a'=|x-y|_1\ge4\), the bound after both energy tails is
\[
 200\,\frac{4096}{a'/2-1}(12/64)^{a'}\le 10^7\,2^{-a'} .
\]
For \(a'<4\) use the total variation bound one, which follows by orthogonality and Cauchy–Schwarz on every spectral partition.

**Theorem 17 (full spectrum).** On \(\mathbb Z^2\) and on every finite open rectangle, uniformly for \(2\le\sigma/J\le3\) and all \(x,y\), put
\[
 A_*=10^{10}r_*^{1/4},\qquad k_*=1/(32r_*),\qquad
 \boxed{C=2,\qquad \kappa=k_*\,\frac{\log2}{\log A_*}} .                        \tag{33}
\]
The integer \(r_*\) is specified by (9), (24) and the displayed starting parameters in §§3,6,7. Then
\[
 \mathbb E\sup_{t\in\mathbb R}|\langle x|e^{-itH}|y\rangle|
 \ \le\ \mathbb E\|\mu_{xy}\|_{\rm TV}
 \ \le\ \min(1,A_*e^{-k_*|x-y|_1})\ \le\ C e^{-\kappa|x-y|_1}.
\]

⟨1⟩1. Equations (29) and (32) give the middle bound for finite rectangles. The outer exponential follows from \(\min(1,z)\le z^{\log2/\log A_*}\) for \(z>0\). The spectral theorem gives the first inequality pathwise, and continuity in \(t\) allows the supremum over rationals.

⟨1⟩2. Couple expanding open squares to the same infinite field. The real multiplication operator on the plane is self-adjoint on its maximal domain with finitely supported vectors a core by truncation. Adding the bounded symmetric hopping gives a self-adjoint sum on the same domain, still with the finite vectors as a core. Subtract the bounded term in the adjoint test and compare the two graph norms by the triangle inequality. Extend each open-square operator with the outside diagonal and no other hopping. The difference from the full operator is bounded by \(8J\) and converges strongly to zero, first on finite vectors and then by density. The inverse difference identity with nonreal \(z\) proves strong resolvent convergence since each resolvent norm is at most \(1/|\operatorname{Im}z|\). For completeness this implies convergence against compactly supported continuous scalar functions. Convolve such a function with the Poisson kernel of width \(\epsilon>0\), use the imaginary parts of the resolvents, bounded convergence in the compact integration variable and then uniform approximation as \(\epsilon\downarrow0\) (split the kernel at a fixed small distance and use uniform continuity). Thus \(\mu_{xy}\) is the vague limit. Its total variation norm is at most the liminf of the norms, by taking the supremum over continuous compactly supported tests of modulus at most one. This characterisation follows by approximating the polar phase by simple functions, then using disjoint compact cores of the finitely many sets up to arbitrarily small variation and continuous cutoffs with disjoint supports. A countable dense family on integer compact intervals suffices for measurability. Fatou proves the bound on the plane. No assertion about prior spectral type is used.

### 11. Consequences for the benchmark observables

**Corollary 18.** In the setting of Theorem 17 let
\[
 D_{\rm win}=(3+4/\kappa)^2,\quad W_m=256 m^{3/4}D_{\rm win},\quad
 b(s)=1+\log(2s),\qquad D_{\rm gap}=2+4W_1 .
\]
For a site launch and the projection on any \(m\ge1\) sites, or its complement, the ordinary window error from its plateau in the same ambient volume is at most \(W_m b(JT)^2/(JT)\) for \(JT\ge1\). On restricting to the intersection of that volume with the radius-\(l\) square about the launch, the two plateaux differ by at most
\[
 32m^{3/8}(l+1)^{3/2}e^{-\kappa l/2},\qquad l=0,1,\ldots .                        \tag{34}
\]
In each finite box the absolute pair sum on the left of (1) of `f-target`, with the launch and the observation set of this corollary, is at most
\[
 mD_{\rm gap}(\delta/J)b(J/\delta)^2\le16mD_{\rm gap}\sqrt{\delta/J},
                      \qquad 0<\delta\le J .                                     \tag{35}
\]
In particular this gives the requested constants of that node with \(m=441\). These consequences use the accepted fixed-patch estimate `f-cut` (d), (4), and the dyadic and triangular window argument in `p-window`, adapted below. Theorem 17 does not rely on either.

⟨1⟩1. On cutting at \(l\), Duhamel's formula with the cut evolution on the launch side bounds the expected norm difference at time \(t\ge0\) by \(2Jt(8l+4)e^{-\kappa l}\). Indeed each of the at most \(8l+4\) outward bonds carries a cut amplitude at Manhattan distance at least \(l\), and the other evolution is unitary. The cut is a rectangle and the estimate follows by Theorem 17 and the triangle inequality. The identity also holds on the plane by differentiating the product on the common domain, since the cut perturbation is bounded. An observation probability differs by at most twice the norm error for unit vectors by subtracting quadratic forms.

⟨1⟩2. Write \(s=JT\ge1\), \(l=\lceil2\log(2s)/\kappa\rceil\), so \((2l+1)^2\le D_{\rm win}b(s)^2\). For the windows \(s,2s\) in these time units the cut comparison costs at most \(2(8l+4)/s\) each. The two cut-window errors from the same cut plateau cost at most \(2(2l+1)^2m^{3/4}/s\) together by `f-cut` (4), since \(M/w\le1\). An empty compressed observation has zero error. Thus the difference of the ambient windows is bounded by \(18D_{\rm win}m^{3/4} b(s)^2/s\), using \(8l+4=4(2l+1)\). Telescope at \(2^js\) and use \(\sum_{j\ge0}2^{-j}(j+1)^2=12\) by differentiating the geometric series and \(b(2^js)\le(j+1)b(s)\). The window limit equals the plateau by bounded convergence on each product of finite spectral measures, and conservation handles complements. This proves the window bound. Using it in both volumes with \(s=e^{\kappa l/2}\) and step 1 proves convergence of the cut plateaux as \(l\to\infty\), with error at most \([2W_m b(e^{\kappa l/2})^2+4(8l+4)]e^{-\kappa l/2}\).

⟨1⟩3. To sharpen the prefactor, first compare cuts with margins \(l\) and \(2l+1\). Step 1, averaged in time, bounds their window difference by \(2s(8l+4)e^{-\kappa l}\). Their two finite-window errors sum to at most
\[
 [(2l+1)^2+(4l+3)^2]\,m^{3/4}(M/w)/s\le4(l+1)^2m^{3/4}/s
\]
by `f-cut` (4) and \(M/w\le1/5\). Set \(s=\tfrac12 m^{3/8}\sqrt{l+1}\,e^{\kappa l/2}\). The two bounds add to at most \(16m^{3/8}(l+1)^{3/2}e^{-\kappa l/2}\). Replacing \(l\) successively by \(2l+1\) multiplies this last bound by \(2^{3/2}e^{-\kappa(l+1)/2}<1/2\) if \(\kappa(l+1)\ge4\). Sum and use the convergence just proved. For smaller \(\kappa(l+1)\) the right side of (34) exceeds one. This proves (34). More generally if a correlator bound \(C'e^{-\nu |x-y|_1}\) with \(C'\ge1,\nu>0\) is used instead, the same comparison gives (34) with \(\nu\) and an extra factor \(\sqrt{C'/2}\). Indeed multiply the first window comparison by \(C'/2\) with the changed exponent and divide the chosen \(s\) by \(\sqrt{C'/2}\). For convergence take \(s=e^{\nu l/2}\) with the existing window bound. The finite-patch estimate holds for every positive window.

⟨1⟩4. On a finite box the return averaged with triangular density \(2(1-v/s)/s\) for \(0\le v=Jt\le s\) is the sum of the return pair weights \(|u_i(x)u_j(x)|^2\) multiplied by \(\operatorname{sinc}^2((E_i-E_j)s/(2J))\), by integration. This is nonnegative term by term and at least half the weight for \(0<|E_i-E_j|\le J/s\), since \(\sin z/z\ge1-z^2/6\) for \(|z|\le1/2\). The excess over the return plateau is at most \(s^{-2}+2 W_1 b(s)^2/s\) by integrating ordinary window errors against \(2v/s^2\) and using the trivial bound for \(v\le1\). Thus the selected ordered return weight is bounded by \(D_{\rm gap} b(s)^2/s\). For each observation site use Cauchy–Schwarz over disorder and selected pairs on the two return weights, one at the launch and one at that site. Sum over the \(m\) sites, and put \(s=J/\delta\). Finally \(b(s)^2/\sqrt{s}\le16\) by maximising in \(\log s\). This proves (35).

**Additional check on the spatial interpretation.** For integer \(a_d\ge1\) the expected supremum of the probability at Manhattan distance at least \(a_d\) from a site launch is at most
\[
 8 e^{-\kappa a_d}\left(\frac{a_d}{1-e^{-\kappa}}+\frac{e^{-\kappa}}{(1-e^{-\kappa})^2}\right).
\]
⟨1⟩1. Bound the squared amplitude by its modulus, use Theorem 17 and sum \(4j\) sites per Manhattan shell using the derivative of the geometric series. On the plane this also implies pure point spectrum almost surely. For every finite landing set the averaged time limit is the expected sum over atoms of the squared norms of the restricted spectral projections applied to the launch vector, by the product-measure argument of step 2 above. Increase the landing sets to the lattice. The tail bound forces the expected sum of the atomic masses of the launch spectral measure to equal one by monotone convergence. This gives mass one almost surely for each of the countably many launch sites, hence the eigenvectors span. This argument also appears in `h-spatial` (c) in the strong disorder setting. The new shell bound alone is vacuous at radius 10. For the supremum taken after averaging, `z-table` already gives the upper bound \(0.999944565749\) at the benchmark by a different estimate.

**Corollary 19 (a finite test for replacing the scale bound).** Fix \(w=2309/1000\). Give a nonempty finite list of integers \(r\ge10^6\). For each \(r,E\), test all subrectangles of \([-4r,4r]^2\) containing 0, with 0 as center of the annulus of §8. Use the true Gaussian field and arbitrary masks of strength \(10^6/r\) inside radius \(2r\) (strict), filling the annulus from \(2r\) to \(4r\) inclusive. Take \(X\) to be all present ports within radius \(r\). Let \(\mathsf F_{\rm test}(r,E)\) be the maximum of \(\mathbb E U^2\) of §8 over these finite choices. If
\[
 \max_{|E|\le4096}\ \min_{r\ {\rm listed}} \mathsf F_{\rm test}(r,E)<10^{-160},
\]
then Theorem 17 holds at this disorder with \(r_*\) replaced by the largest listed radius. The list from (24) passes this test. No smaller list is claimed here.

⟨1⟩1. Fix an energy and a passing radius. Cut the rectangle about \(x\) at \(4r\) with the filled mask. A subset of the input columns gives no greater squared norm. With cutoff one through \(2r\) and zero from \(3r\) on, the cut solutions give \(U\le2U_{\rm cut}\) by (21) as in Lemma 12 step 2. Thus \(\mathbb EU^2\le4\cdot10^{-160}\). Lemma 12 steps 3–5 now use only \(r\ge10^6\) and this estimate, giving coefficient at most
\(10^{14}[2^{-2500}+2(4\cdot10^{-160})^{1/8}]<10^{-5}\).
This suffices for the contraction by \(1/2\) in Lemma 13. The remainder of §§9–10 is unchanged. For the original list, apply Lemma 12 steps 1–2 directly to the test rectangles with the index of Corollary 11. These steps do not need \(y\). With the possible short sides, one can instead justify the size assumption as follows. In Lemma 8(a),(c) it suffices that the longer side be at least the radius used in (13). If the annulus is nonempty that side has length at least \(2r+1\), enough for the voltage of radius \(2r\). Otherwise \(U=0\). Hence for each energy some listed value gives \(\mathsf F_{\rm test}\le10^{-1900}\).

⟨1⟩2. The strict test can be verified by a finite computation whenever it holds. For a rectangle with \(n'\) sites the integrand in the \(q\) variables is rational off a null polynomial zero set and bounded by \(n'\) by unitarity, with the density shifted by \(E\). The integral is Lipschitz in \(E\) with constant \((n')^2\), by differentiating the product density whose \(L^1\) derivative is bounded by \(n'\mathbb E|v_x|/w\). Use \(n'\le(8\max r+1)^2\) for the maximum and minimum. On the energy mesh of spacing \(2^{-k}\) use that error times the spacing. For mesh-point integrals cut to \([-4096-k,4096+k]^{n'}\) at cost at most \(2(n')^2 e^{-k^2/18}\). On unit cubes subdivided at spacing \(2^{-k}\), use rational interval arithmetic on determinants and cofactors, falling back to \([0,n']\) on the integrand if division is undecided, and intersecting with this interval otherwise. Bound the Gaussian density by endpoint extrema of the squared arguments on each cube. For its scalar values enclose \(\pi\) by the alternating series for \(4\arctan(1)\), square roots by bisection and exponentials of nonnegative arguments by the Taylor series with twice the next term bounding the remainder once the successive ratio is below \(1/2\), using reciprocals for negative arguments. Refine each endpoint density product to absolute error \(2^{-k}(8192+2k)^{-n'}\). The rounding contribution after integration vanishes. On each fixed compact set the rational interval widths tend to zero almost everywhere, and the density bounds converge uniformly there for all indicated energies. Outside fixed compact sets the density upper bounds for mesh at most one are dominated by the integrable product of \(\exp[-((|q_j|-4097)_+)^2/18]\). Bounded convergence on compact sets and this tail estimate give vanishing errors uniformly over the mesh, hence eventual verification of a strict inequality. This is a specification of a test, with no numerical execution needed for the original list.

## 12. Obstructions and checks

**O1. Exact single-site phase averaging by a positive-probability conditional branch fails.** This is an obstruction to asking for \(\mu=0\) in Lemma 1 simultaneously for every \(|b|<1\), with a fixed positive port strength and reference after the other sites have been exposed.

⟨1⟩1. If \(\mathbb E[z/(1-bz)]=0\) throughout the disk, series expansion at zero makes all positive Fourier moments zero. Conjugation gives the negative ones. Hence the phase law agrees with Haar on trigonometric polynomials, and thus on all continuous functions by uniform approximation. Under the inverse Cayley map the hidden real increment must have the uncut Cauchy law.

⟨1⟩2. A positive-probability selection from the remaining Gaussian coordinate has density bounded above by the Gaussian density divided by that probability, by integrating its acceptance likelihood. No translate of a nondegenerate Cauchy density has such a bound, by its polynomial tails. This is why the relative error in (5) matters. The argument does not forbid other representations that randomise the reference along with the physical value.

**O2. The fixed-stage net cannot certify a practical rate at the chosen densities.** Even on the square geometry, the probability of seeing *any* stage-\(n\) root within radius \(l\) is at most \(2(2l+1)^2 2^{-L_n^3}\).

⟨1⟩1. There are at most \((2l+1)^2\) possible centers. Each has probability \(\sum_{j\ge n}2^{-L_j^3}\le2\cdot2^{-L_n^3}\). This proves the bound. A probability of at least \(1/2\) already needs \(2l+1\ge 2^{L_n^3/2}/2\). The high barrier itself is expensive even if acceptance probabilities are optimised. Requiring just one specified \(q_i\ge L\) in §3 costs probability at most \(\exp(-(L-4096)^2/18)\), by the Gaussian exponential moment and \(w\le3\).

⟨1⟩2. The chosen recursion is far above this necessary scale. In (33), \(r_*\ge L_0^{100}\) implies \(\kappa<1/(32L_0^{100})\). Thus (34) cannot approximate the benchmark plateau on a computationally accessible rectangle. These limitations are properties of the estimates here. No upper bound on the model's best rate is inferred.

**Relation to the previous obstructions.** The accepted `z-obstruction` (e) excludes constant-edge signed path weights at the benchmark. The accepted `zb-obstruction` (d) excludes the all-deletion buffered square test through radius 19, and `zb-fits` reports sampled evidence only for a necessary undepleted term. Here the quantity contracted is an averaged **block** norm over deterministic artificial masks, using a filled annulus and two independent comparisons. Neither a sum of scalar path weights nor an all-deletion test is needed. No stationary relaxation, strong-disorder series at the center, or presumed exponential fit is used.

## 13. Sampled numerical diagnostic (floating point only)

**Purpose.** Check the size of the full correlator itself, as distinct from the block test of an earlier report, near the first distances where \(100e^{-a/30}\) falls below 1. This concerns the *practical* target only. The proof uses no random simulation, floating-point enclosure or experimental extrapolation.

Take open squares of side 89 with independent standard Gaussian site variables, \(J=1,\ \sigma=2.309\), seeds 56001 through 56004. On each square diagonalise the full symmetric band matrix and form \(\sum_j |u_j(x)u_j(y)|\). For each \(k=10,20,\ldots,80\), average over all translates of both displacements \((k,k)\) and \((k,-k)\) that fit in the square. The Manhattan distance is \(2k\) and there are \(2(89-k)^2\) strongly dependent pairs within a field. Distance 140 is the first tested one with a nontrivial proposed envelope. Only four fields are used.

The script is `scratch56/efc.py`. A serial rerun from any directory on the test machine uses the following commands. NumPy was 1.26.4 and SciPy 1.11.4. The original jobs were each pinned to one core, with at most four concurrent, at niceness 10.

```bash
script=/home/tobias/.t3/scratch/2026-12-04-our-setting-today-suppose-we-45287457/theory/large_t/scratch56/efc.py
for seed in 56001 56002 56003 56004
do
  nice -n 10 taskset -c 2 env OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B "$script" 89 "$seed"
done
```

The output for each seed gives the root mean squared eigenvector residual norm, then distance, pair count, pair mean and pair maximum, then elapsed seconds. The residual is a consistency check only.

**NUMERICS (sampled float64).** The four seed columns give the means within each field. The last column equally weights those four means. The pair count is per field. Values are rounded from the logged outputs.

| Distance | Pairs | 56001 | 56002 | 56003 | 56004 | Mean |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 12482 | 0.1425828 | 0.1485004 | 0.1428244 | 0.1469822 | 0.1452225 |
| 40 | 9522 | 0.064936 | 0.06985947 | 0.06305952 | 0.06757505 | 0.06635751 |
| 60 | 6962 | 0.03357625 | 0.03707964 | 0.03138339 | 0.03466769 | 0.03417674 |
| 80 | 4802 | 0.01826314 | 0.02084296 | 0.01659921 | 0.01859291 | 0.01857456 |
| 100 | 3042 | 0.009867567 | 0.01177664 | 0.009123703 | 0.01082397 | 0.01039797 |
| 120 | 1682 | 0.005672316 | 0.006715844 | 0.005318548 | 0.006235694 | 0.005985601 |
| 140 | 722 | 0.003172056 | 0.004075547 | 0.002672756 | 0.003669751 | 0.003397528 |
| 160 | 162 | 0.001046804 | 0.002240157 | 0.001264655 | 0.001504459 | 0.001514019 |

Raw outputs are `scratch56/efc-89-56001.txt` through `scratch56/efc-89-56004.txt`, including the maxima. The four elapsed times in seed order were 1231.278, 1239.990, 1242.423 and 1241.740 seconds. The root mean squared residual norms ranged from \(5.92\cdot10^{-14}\) to \(6.83\cdot10^{-14}\) with bounds rounded out. Each process used about 1.5 GB. The system BLAS and LAPACK were the reference libraries 3.12.0.

**Reading the sampled diagnostic.** At 140 and 160 the proposed envelopes are about 0.94036 and 0.48279, much larger than these measured means. The decay rate is a different question. Writing \(m_a'\) for the last column, the secant \(\log(m_{60}'/m_{120}')/60\) is about 0.0290, below \(1/30\). The corresponding secant from 20 to 60 is 0.0362. The longest separations select sites near opposite corners, and all the pairs reuse the eigenbasis of one of just four fields. This experiment supplies neither a bulk asymptotic rate nor a uniform estimate on individual pairs or rare events.

**What to do next.** My subjective odds for \(C=100,\ \kappa=1/30\) at the benchmark, uniformly in the plane and in open boxes, are 40%. The prefactor leaves substantial room over the measured range. The possible decrease in the rate for the mean due to rare resonances and the sensitivity to distance range keep me from assigning higher odds. I would compare diagonal displacements in the interior at fixed distance with progressively larger buffers, with independent fields as the units of replication. For a useful proof the main quantitative losses to address are the very rare labels in §3 and the common-shift comparison in §8. The finite test of Corollary 19 isolates the latter even without the former. It still forces a large radius by its choice of strength.

## 14. Literature and scope

* OpenAI, *Pure-Point Spectrum for the Two-Dimensional Anderson Model at Every Positive Disorder*, manuscript dated September 23, 2026. **Direct reading of the relevant sections of the repository PDF**, including Lemmas 3.1–3.5, §4.1, Proposition 5.1 and §§5.2–5.6, Propositions 6.1 and 6.2, Theorem 7.3 and Lemma 7.4, Lemma 8.1 and Proposition 8.2, Proposition 9.1 with its proof, and Theorem 10.1 with its annular argument. This is the source of the scattering energy, projected boundary weight, derivative test for a small root response, comparison along thinnings, observation method, planar first variation, analytic determinant test and annular contraction. I used it as an unverified source of ideas. The arguments needed here are given above. In particular (3) is a fixed-dimensional, constant-absorption version of its weighted interface argument. §§3–4 use increasing potential heights on a fixed tile, a cofactor coefficient for transmission and same-tile alternatives. §§5–7 use finite bounds on minors and a finite list in place of a limiting energy density. §8 allows clipped annuli at physical edges. I did not verify the uniform-disorder theorem or use it as an input.
* S. Barez, [*Exponential dynamical localization for the two-dimensional Anderson model with Gaussian-smoothed disorder*, Hexagon 2612.00422v1](https://hexagonmath.org/pdf/2612.00422v1), December 4, 2026. **Partial reading**, including Lemma 4 and the discussion of Proposition 6 in §4, plus the project's literature note for the statement of Theorem 1 and status. This suggested constant artificial strengths and common translations for a full-support law. The Gaussian translation estimates used here are derived directly. Theorem 1 and Proposition 6 of that manuscript are unverified and neither is assumed. I did not run its Lean repository.
* Project sources. The relevant node statements and the closed routes in the paper set the comparison. The only previous project estimate used for the extra Corollary 18 is the accepted fixed-index-cut estimate in `nodes/f-cut.tex` (d), (4), read with the argument through step 5. The window comparison follows the proof of `nodes/p-window.tex` (a)–(b), steps 1–4, read directly. The pure point consequence compares with `h-spatial` (c), and the previous ceiling is the first row of `z-table`, both read directly. No previous project localisation estimate is needed for Theorem 17.
