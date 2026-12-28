# The current near zero gap and instantaneous subballistic motion

Unrefereed synthesis. This chapter treats the infinite magnetic plane at flux one third and disorder one fifth. It uses no premise about bulk spectral type. The current measure concerns two energies of the same disorder sample. The estimate sought is on their difference, before any average in the observation time.

## 1. Setting and objective

Use hopping units, \(K=K_\phi=-A_\phi+\lambda V\), \(\phi=2\pi/3\), \(\lambda=1/5\), \(u=Jt\). The hopping is in the Landau gauge of the dictionary. The independent site energies \(\theta_x=\lambda v_x\) have density \(W\exp[-\theta^2/(2\lambda^2)]\), \(W=1/(\lambda\sqrt{2\pi})\). For a coordinate multiplication \(X\) and \(C=i[K,X]\), let \(\nu_C\) be the joint measure of left and right energy on \(C\) in the covariant trace Hilbert space. Write \(\mathcal J\) for the sum over the two coordinates. Define
\[
  \omega=e-e',\qquad a_s=(1+s^2\omega^2)^{-1},\qquad
  q_s=\int a_s\,d\nu_C,\qquad \delta_s=q_s-q_{2s},\quad s\ge1 .
\]
The target is \(\mathcal J\{|\omega|\le r\}\le A' r^{b'}\) with \(b'>0\) for every \(0<r\le1\). A power of a logarithm and a power of the energy difference are different conclusions. The earlier unrefereed [H1](../proofs/H1.md) gives a logarithmic rate with exponent \(1/3124\). Its sharp conditional obstruction and scalar iteration example concern narrower questions.

Use the following notation at all positive heights \(\eta=1/(2s)\). Inner products are linear in the second argument. Subscripts on \(\mathbb E\) specify which Gaussian variables are integrated, all others being fixed. Use
\[
 \begin{aligned}
 G&=(K-E-i\eta)^{-1},& Z_+&=\sqrt\eta G,& Z_-&=Z_+^*,\\
 D&=\Im G=Z_\pm^* Z_\pm,& D_x&=D_{xx},& w&=Z_+\delta_o,\\
 B^\pm&=Z_\pm^* C Z_\pm,& b_x^\pm&=B^\pm_{xx}/D_x,& b&=b_o^+,\\
 L_x^\pm&=(B^\pm-b_x^\pm D)_{x,\cdot},&
 \Delta&=B^+-B^-,& \Gamma_x&=L_x^+-L_x^- .
 \end{aligned}
\]
Here \(\Im\) is the operator imaginary part, and \(L_x^\pm\) are rows. Write \(\mathfrak I f=\int_{\mathbb R}\mathbb E f\,dE/\pi\), and \(\mathfrak I_5\) for its restriction to \([-5,5]\).

## 2. Spectral calculus at one dyadic pair

**Lemma 1.** Each \(\nu_C\) is symmetric of mass two. For every \(s\ge1\),
\[
 \begin{aligned}
 q_s&=\mathfrak I (C B^+)_{oo}
       =\tfrac12\mathfrak I\|2\eta X w\|^2,\\
 \mathfrak I\frac{|\Delta_{xy}|^2}{D_x+D_y}&\le\frac{16}{3}\delta_s,\quad
 \eta\mathfrak I\|\Delta\delta_x\|^2\le\frac{32}{3}\delta_s,\\
 \mathfrak I |(\Gamma_x)_y|&\le7\sqrt{\delta_s},\qquad
 \eta\mathfrak I\|\Gamma_x\|^2\le\frac{128}{3}\delta_s .
 \end{aligned}                                                    \tag{1}
\]
In particular these bounds include \(y=x\) in the estimate for \(\Delta\).

**Proof.**

⟨1⟩1. On the core of finite vectors the real diagonal has self-adjoint closure on its multiplication domain by truncation. The hopping has norm at most four by row and column sums. The bounded perturbation thus leaves the domain and core unchanged. Commuting on the core gives the two coordinate bonds of modulus one in each row of \(C\), hence its self-adjoint extension has norm at most two. The site resolvent entries are measurable by strong convergence from open restrictions extended by the exterior diagonal. Indeed on the image of the core under \(K-E-i\eta\), the inverse eventually agrees, with norm bound \(1/\eta\) on all vectors. Continuous approximation and the monotone class theorem give measurability for spectral entries. Conjugation by the magnetic shifts translates the random diagonal, preserving the hopping and velocity.

⟨2⟩1. For bounded covariant operators take \(\mathcal T(Y)=\mathbb E Y_{oo}\). Translation of the intermediate site in the mean diagonal of a product cancels the magnetic phases, giving cyclicity by Cauchy–Schwarz. This is also me-spectral, REVIEW58 §6 A1. Complete in the norm \(\|Y\|_2^2=\mathcal T(Y^*Y)=\mathbb E\|Y\delta_x\|^2\) for any fixed site. Adjunction is isometric. Left and right spectral multiplications are commuting projection measures. Strong countable additivity on bounded kernels follows on the left by dominated convergence on the column and on the right by adjunction, then everywhere by density. The joint spectral theorem defines \(\nu_C\) on \(C\), with mass \(\|C\|_2^2=2\) and symmetry by adjunction. Thus \(q_s\) decreases and lies in \([0,2]\).

⟨2⟩2. The site numbers \(D_x\) are strictly positive by injectivity and \(\int D_x\,dE/\pi=1\) even before expectation by the scalar Poisson integral. Also \(D\le1/\eta\). Conjugating \(K\) by \(e^{ikX}\) leaves its domain unchanged and differentiates the bounded hopping twice in norm. The inverse identity then differentiates the conjugated resolvent twice in norm. On site entries this gives \(Xw,X^2w\in\ell^2\). Both are in the domain of \(K\) by multiplying the equation for \(w\) by these coordinate powers and using finite hopping range. Commuting \(X\) through the equation and using \(X(o)=0\) gives
\[
             Xw=-iG Cw.                                          \tag{2}
\]

⟨1⟩2. Put \(e_1'=e,e_2'=e'\), \(z_j=\sqrt\eta/(e_j'-E-i\eta)\), \(h_j=|z_j|^2\). The two scalar integrals needed are
\[
  \int \bar z_1z_2\frac{dE}{\pi}=\frac{2i\eta}{\omega+2i\eta},
  \qquad \int h_1h_2\frac{dE}{\pi}=\frac{2\eta}{\omega^2+4\eta^2}.
\]
The first is the residue at \(e+i\eta\). The second follows by convolution of Poisson densities whose Fourier transforms are \(e^{-\eta|v|}\) by residues. The real part of the first integral is \(a_s\), the imaginary part odd in \(\omega\). Symmetry gives \(\mathfrak I(C B^+)_{oo}=q_s\). For the second representation of \(q_s\), (2) gives the squared-norm multiplier \(4\eta h_1h_2\) for \(2\eta Xw\). These exchanges use Tonelli for nonnegative integrands, \(\int |z_j|^2dE/\pi=1\) for the first multiplier, and \(|B^+_{xy}|\le2\sqrt{D_xD_y}\) for the entries of the trace.

⟨1⟩3. Factor the incoming and outgoing difference. Its joint multiplier on \(C\) is
\[
    m=\bar z_1z_2-z_1\bar z_2=2i\omega h_1h_2 .
\]
Let \(Y\) be the multiplier \(z_1m/(h_1+h_2)\) applied to \(C\). This scalar multiplier is bounded at fixed height since \(|m|\le2\sqrt{h_1h_2}\). Adjunction interchanges the energies and conjugates the symbol. Therefore \(\Delta=Z_+^*Y+Y^*Z_+\) in trace Hilbert norm. For the entry formula one approximates \(Y\) by bounded covariant kernels. Left multiplication by \(Z_+^*\) is continuous and the second term is the adjoint of the first. The column embedding in step 1 thus gives
\[
      |\Delta_{xy}|\le\sqrt{D_x}\|Y\delta_y\|+\sqrt{D_y}\|Y\delta_x\|
\]
almost surely. Jointly measurable versions follow by simple-function approximation in energy, since the symbols are continuous in that Hilbert norm by dominated convergence at fixed height.

⟨2⟩1. By symmetry, \(\mathfrak I\|Y\delta_x\|^2\) equals half the joint integral of \(|m|^2/(h_1+h_2)\) against \(d\nu_C\,dE/\pi\). With \(d_j'=\eta/h_j\), completing the square gives \(d_1'+d_2'\ge(\omega^2+4\eta^2)/2\). Hence
\[
 \int\frac{|m|^2}{h_1+h_2}\frac{dE}{\pi}
 =4\omega^2\eta\int\frac{h_1h_2}{d_1'+d_2'}\frac{dE}{\pi}
 \le4a_s(1-a_s)\le\tfrac{16}{3}(a_s-a_{2s}).
\]
The last comparison follows on writing \(v=s^2\omega^2\), since \(a_s-a_{2s}=3v/((1+v)(1+4v))\).

⟨2⟩2. Cauchy–Schwarz in the entry bound proves the claim with denominator \(D_x+D_y\). For the squared column use \(\eta(h_1+h_2)\le2\) directly in the joint multiplier integral.

⟨1⟩4. Now \(\Gamma_x=\Delta_{x,\cdot}-(\Delta_{xx}/D_x)D_{x,\cdot}\). The squared row claim follows by the two-term square inequality and \(\eta D^2\le D\). For the entry, use \(|D_{xy}|\le\sqrt{D_xD_y}\), then Cauchy–Schwarz with the two preceding weighted estimates. The constant is \(2\sqrt{32/3}<7\).

⟨1⟩5. QED by steps 1–4.

## 3. A phase regression and a vector identity

**Lemma 2.** Set \(w_x'=\mathbb E_x D_x\), where the single-site average is over \(\theta_x\). Then \(0<w_x'\le\pi W<7\), and
\[
 \eta\mathfrak I (w_x')^2\|L_x^+\|^2\le 1600\pi\delta_s,\qquad
 \mathfrak I_5 |(L_x^+)_y|\le 10^4\delta_s^{1/10}.                \tag{3}
\]
With \(U=1+2i\eta G\), \(j=\|2\eta Xw\|^2/D_o\), \(\epsilon=j-2b^2\), there is the pointwise identity
\[
  U^*U=UU^*=1,\qquad
  \|2\eta Xw-b(1-U)w\|=2\sqrt\eta\,\|L_o^+\|.                    \tag{4}
\]
In particular
\[
 b=\langle w,2\eta X w\rangle/D_o,\quad b^2\le j\le16,\qquad
 \mathfrak I(w_o')^3|\epsilon|^2\le10^6\delta_s .                \tag{5}
\]
The vector identity retains information about orientation that the scalar error alone discards.

**Proof.**

⟨1⟩1. At fixed exterior of \(x\), Schur elimination gives
\[
 g=G_{xx}=(\theta_x-a-i\beta)^{-1},\quad
 a+i\beta=E+i\eta+\langle c_x,(K^{(x)}-E-i\eta)^{-1} c_x\rangle,
 \quad D_x=\beta|g|^2 ,
\]
where \(K^{(x)}\) is the deletion and \(c_x\) the hopping column into it. Positivity gives \(\beta\ge\eta\), and integrating the Cauchy kernel gives the bound on \(w_x'\). The columns \(Z_\pm\delta_x\) are fixed vectors times \(g,\bar g\), respectively. Thus \(b_x^\pm\) are independent of \(\theta_x\), with modulus at most two.

⟨2⟩1. A real increase \(q\) of \(\theta_x\) changes \(Z_+\delta_y\) to \(Z_+\delta_y-q G_{xy}Z_+\delta_x/(1+qg)\) by multiplication of the inverse identity. In the centred form the subtracted component against the column at \(x\) vanishes. Consequently the plus row is divided by \(1+q\bar g\), and the minus row by \(1+qg\) by the same argument with the adjoint inverse. We can write \(L_x^+=\sqrt{D_x}\bar g\,u_+/|g|\), \(L_x^-=\sqrt{D_x}g\,u_-/|g|\), with measurable fixed rows obtained by evaluating at \(\theta_x=0\).

⟨2⟩2. Let \(\chi=g/\bar g\) with mean \(m'\) under the probability \(D_x\,d\mathbb P_x/w_x'\). Completing the square gives
\[
   \mathbb E_x\|\Gamma_x\|^2
   =w_x'\big(\|u_--\bar m' u_+\|^2+(1-|m'|^2)\|u_+\|^2\big).
\]
Put \((\theta_x-a)/\beta=\tan v\) for \(-\pi/2<v<\pi/2\). Then \(D_x\,d\theta_x=dv\), \(\chi=-e^{-2iv}\), and the angle has density at most \(W/(2w_x')\). The distance \(d'\in[0,\pi]\) to the argument of the mean, arbitrary if the mean vanishes, has second moment at least \((w_x')^2/(3W^2)\) by integrating \(2v(1-v W/w_x')\) to \(w_x'/W\). Since \(1-\cos d'\ge2(d')^2/\pi^2\), we have \(1-|m'|^2\ge (w_x')^2/(3\pi^2 W^2)\). Integration using (1) gives the first assertion of (3) since \(128\pi^2 W^2=1600\pi\).

⟨1⟩2. For the unscaled entry retain \(|\theta_x|\le1/l\), \(D_x\ge l\), \(|\theta_x-a|\le\beta/l\) for \(0<l\le1\). The discarded \(\mathfrak I_5 D_x\) is at most \(\lambda^2l^2+(10/\pi)(l+2Wl)\le21l\). For the first cutoff integrate all energies before using the Gaussian second moment. For the last integrate the conditional Cauchy tail. Discarding thus costs at most \(4\sqrt{21l}\) by \(|(L_x^+)_y|\le4\sqrt{D_x D_y}\).

⟨2⟩1. Increase the site energy by \(q=\min(\beta,\lambda^2l/2)\), a translation at fixed energy and exterior. The Gaussian density ratio on the retained set is at most \(e\) since \((2q/l+q^2)/(2\lambda^2)\le1\). There \(|1+qg|\le2\), and \(qD_x\ge l^2/50\) by the two alternative cutoffs on \(D_x\) and the angle. If the changed difference is \(\Gamma_x'\), the row laws in step 1 give
\[
         2iqD_x L_x^+=|1+qg|^2\Gamma_x'-(1+q\bar g)\Gamma_x .
\]
The retained entry costs at most \(25l^{-2}(4e+2)7\sqrt{\delta_s}\) by (1). Choose \(l=\delta_s^{1/5}\) in the unit range, with a limit at zero. Above one use the trivial integrated bound four.

⟨1⟩3. By spectral calculus \(U=(K-E+i\eta)(K-E-i\eta)^{-1}\) is unitary. By (2) the difference in (4) is \(-2i\eta G(C-b)w\). Since \(G\) is normal, its norm equals \(2\sqrt\eta\|Z_+^*(C-b)w\|\), proving (4).

⟨2⟩1. Commuting \(X\) in the equation \((K-E)w=i\eta w+\sqrt\eta\delta_o\) gives \(\langle w,C w\rangle=2\eta\langle w,Xw\rangle\) as the root term vanishes. The first moment formula follows. By (2), \(\|2\eta Xw\|\le4\|w\|\), so \(b^2\le j\le16\).

⟨2⟩2. Write \(r=2\eta Xw-b(1-U)w\). By the first moment formula \(\Re\langle w,r\rangle=b\Re\langle w,Uw\rangle\). Expanding the norm and cancelling this term yields
\[
    D_o\epsilon=\|r\|^2-2b\Re\langle Uw,r\rangle.
\]
Equivalently, writing \(v=2\eta Xw\), use \(\|v-bw\|^2=(j-b^2)D_o\) and \(v-bw=-bUw+r\). The difference of norms formula gives \(D_o|\epsilon|\le(\sqrt{j-b^2}+|b|)\sqrt{D_o}\|r\|\le 6\sqrt{D_o}\|r\|\). By (4), square and integrate with weight \((w_o')^2/D_o\). Both \(b,j\) are independent of \(\theta_o\), so the left integral is \(\mathfrak I(w_o')^3|\epsilon|^2\). The right side is at most \(144\cdot1600\pi\delta_s\le10^6\delta_s\) by (3). All squared integrals used Tonelli.

⟨1⟩4. QED by steps 1–3.
