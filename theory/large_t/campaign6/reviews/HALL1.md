# Internal mathematical challenge to the Hall synthesis

Review of [HALL](../synthesis/HALL.md), initial SHA-256 `771a94143c03d6209a5f3177454e20ac447be92966df5cb6d0960a01cf9d6454`. All new arguments here are unrefereed. This review makes no change to the record.

## Findings

* **Derived here.** In the magnetic dictionary orientation the closed certified strips have indices \(+1,-1\). The three signed increments are \(+1,-2,+1\). These are net increments. A single central transition and two unit transitions are different possibilities.
* **Open.** At the stated Gaussian benchmark neither isolation of four points nor regularity at zero is an input. An index at a single cut need not be a value attained on any open regular interval.

## A. Independent sign and endpoint calculation

Use [REVIEW58 §6](../../REVIEW58.md) as specified by [PENDING5](../../../../consolidation/audit/PENDING5.md). The inputs are `me-spectral` A1, `me-gap` A2, `me-moments` A3, `me-certificate` A4, `mk-marker` A5. The A4 computer certificate has the limits in REVIEW58 §0. The comparison `mk-clean` A6(ii) alone only fixes a residue class. A10 alone only gives a nonzero magnitude. No spectral gap of the random Hamiltonian is used.

**Claim A.** For \(\phi=2\pi/3\), \(0<\lambda\le .201\), let \(g=(1+\sqrt3)/2,\ \epsilon=.003,\ b=2+\sqrt3\). The values of the marker at any four cuts in the successive ranges
\[
 (-\infty,-b],\quad [-g-\epsilon,-g+\epsilon],\quad
 [g-\epsilon,g+\epsilon],\quad [b,\infty)
\]
are \(0,1,-1,0\). Any interval between certified cuts has marker given by subtraction, irrespective of which endpoints are included.

⟨1⟩1. A4 gives \((w,B)=(1/500,100000)\) on both closed strips along the entire coupling path. The exterior has distance at least one from the clean bands, so A2 gives \((1/500,18000)\) there. By A3 and A5 each cut has the clean marker, with mean absolute prefactor \(B+4\). The clean exterior projections are zero and identity.

⟨1⟩2. Compute the lower clean marker using the magnetic translation \(T_a|x\rangle=e^{i\phi a_1x_2}|x+a\rangle\), the **forward** matrix elements \(-1,-e^{i\phi x_1}\), and \(2\pi i\mathcal T(P[[X_1,P],[X_2,P]])\).

⟨2⟩1. The Fourier series with exponent \(-i(nk+ml)\) on \((3n+r,m)\) gives diagonal entries \(d_r=-2\cos(l-2\pi r/3)\), wrap entries \(L_{02}=-e^{-ik}, L_{20}=-e^{ik}\), and the other off-diagonals \(-1\). The two vertical hops contribute complex conjugates. Every eigenvalue of any fibre lies in the clean spectrum by unit-vector tests localized on shrinking momentum balls. A4 separates the lower band uniformly. Thus the contour projection \(p\) is periodic smooth of constant rank. At \((\pi,\pi)\) its rank is one since the three energies are \(-2,1\pm\sqrt3\) by the characteristic polynomial, with lowest eigenvector \((0,1,1)^t\).

⟨2⟩2. In this fibre the commutators are \(3ip_k+[D,p],ip_l\), \(D=\operatorname{diag}(0,1,2)\), by differentiation on trigonometric polynomials. Magnetic covariance equates the three real-space diagonal curvatures, so the trace per site is one third the normalized trace integral. The off-diagonal blocks of \(p_l\) relative to \(p\) give \(\operatorname{tr}p[[D,p],p_l]=-\partial_l\operatorname{tr}(Dp)\), integrating to zero. The coefficient on the unnormalized integral of \(\operatorname{tr}p[p_k,p_l]\) is \(2\pi i(3i)i/(3(2\pi)^2)=1/(2\pi i)\).

⟨2⟩3. A zero of \(p e^{(0)}\) requires a lowest vector \((0,1,z)^t\). Its first row gives \(z=-e^{ik}\), and the other rows give the real eigenvalue \(d_1-z=d_2-1/z\). Thus \(z=\pm1\), \(d_1=d_2\), \(l=0,\pi\). At zero the candidate energies are \(0,2\), at \(\pi\) they are \(-2,0\). Only \(-2\) lies in the A4 lower band, giving the single zero \((\pi,\pi)\).

⟨2⟩4. An independent way to obtain the sign is to expand the cyclic determinant. Put \(b'=e^{ik}\). Its last two rows after deleting the constant first column and first row are
\[
 \begin{pmatrix}
 -1&-d_0-d_1+b'\\
 -b'&1-b'(d_0+d_2)
 \end{pmatrix}.
\]
The determinant is \(b'(d_2-d_1)+(b')^2-1=b'(2\sqrt3\sin l+2i\sin k)\). In oriented increments \((a',b'')=(k-\pi,l-\pi)\) its differential is \(2\sqrt3 b''+2ia'\), of real determinant \(-4\sqrt3\). The linear term dominates the remainder on small circles, giving winding \(-1\). In a smooth eigenframe on that disk the determinant factors into a nonvanishing frame determinant, nonvanishing Vandermonde and three overlaps \(h_j^*e^{(0)}\). Only the lowest overlap can vanish there by ⟨2⟩3 and the first-row constraint at the zero. The other factors have winding zero by contraction. Thus the phase \(\zeta\) of the lowest overlap winds \(-1\).

⟨2⟩5. For a unit frame \(h\) direct differentiation of \(hh^*\) gives curvature \(d(h^*dh)\), since products of its two scalar connection entries cancel in the antisymmetrization. The outside frame \(p e^{(0)}/\|p e^{(0)}\|\) is the disk frame times \(\zeta\). Stokes with disk boundary positive gives the integral of \(-\zeta^{-1}d\zeta\), equal to \(+2\pi i\). Thus the lower marker is \(+1\), consistent with A6(ii).

⟨1⟩3. The involution \(K(-v)=-\Gamma K(v)\Gamma\), \(\Gamma(x)=(-1)^{x_1+x_2}\), preserves the multiplication domain and reflects the energy axis. For each fixed deterministic cut A1 annihilates its singleton projection almost surely by nonnegative diagonals and a countable basis. In a clean gap this holds directly. Thus a reflected cut is a conjugated complement. Conjugation preserves the marker by cancellation of diagonal phases, complement negates it by additivity, and \(-v\) has the original law. Hence the upper marker is \(-1\).

⟨1⟩4. **QED.** The difference of nested cuts is an orthogonal summand with the sum of their envelopes, at most \(200008 e^{-|x-y|_1/500}\). A5 and ⟨1⟩1–3 give the signed increments \(+1,-2,+1\), including the exact closed windows of §1. Nullity at fixed endpoints suffices for every deterministic finite list. Open regularity at a strip endpoint is a separate question, unnecessary here.
