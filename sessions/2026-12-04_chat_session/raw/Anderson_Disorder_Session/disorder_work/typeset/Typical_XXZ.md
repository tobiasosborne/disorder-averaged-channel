## Typical samples at a fixed positive time

Couple all disorder strengths by writing \(d_x=G_x/\epsilon\), with independent standard normal \(G_x\). For each incident bond let \(\Delta_i=G_x-G_{x+1}\) with the same left-to-right orientation. The two gaps have variances 2 and covariance \(-1\). Let \(\Theta_i\) be independent uniform phases on \([0,2\pi)\), independent of the gaps.

**Proposition.** At fixed \(\tau>0\) and fixed \(v\), in the bulk,
\[
  \frac{Y}{\epsilon^2}\ \Longrightarrow  X=\sum_{i\,\mathrm{incident}}\frac{2[1-\cos(\Theta_i)\cos^2(v\tau)]}{\Delta_i^2}.
\]
This law describes typical samples and has infinite mean. Its upper tail satisfies
\[
  \lim_{x\to\infty}\sqrt{x}\,\mathbb P(X>x)
   =\frac{2}{\sqrt\pi}\,\mathbb E\sqrt{2[1-\cos(\Theta)\cos^2(v\tau)]}.
\]
The mean of the unscaled loss is of order \(\epsilon\), while its typical scale is \(\epsilon^2\).

**Proof.**

\(\langle1\rangle1.\) **Use the dressed spin with sample-dependent bounds.** Almost surely every gap and every two-edge signed combination in the preceding construction is nonzero on the fixed finite neighborhood of the root. Hence \(A_i=2s_i\epsilon T_i/\Delta_i+O_G(\epsilon^2)\), \(B_{ij}=O_G(\epsilon^2)\), and \([H,Q]=O_G(\epsilon^2)\) in operator norm. At fixed time,
\[
 Z(\tau)-Z=\sum_i[A_i-A_i(\tau)]+O_{G,\tau,v}(\epsilon^2).
\]
All sample constants here involve only finitely many local Gaussian variables and are independent of chain length.

\(\langle1\rangle2.\) **Compute the leading operator with diagonal evolution.** Delete all hopping edges incident to the endpoints and the two spectator sites of bond \(i\). The previous deletion bound gives a unitary-norm error \(O_G(\epsilon)\) at fixed time, hence an \(O_G(\epsilon^2)\) error in evolution of \(A_i\). In the cut Hamiltonian all four occupations are static. Its evolution of \(R_i\) is exactly \(e^{i\tau L_i}R_i\), since the coefficient \(L_i=\Delta_i/\epsilon+2v(n_{x-1}-n_{x+2})\) commutes with the cut Hamiltonian. Denote the resulting evolution of \(T_i\) by \(T_i^D(\tau)\). Step 1 becomes
\[
 Z(\tau)-Z=2\epsilon\sum_i s_i [T_i-T_i^D(\tau)]/\Delta_i+O_G(\epsilon^2).
\]

\(\langle1\rangle3.\) **Take the squared normalized Hilbert--Schmidt norm.** Different bonds are orthogonal in the trace, because their individual occupation changes cannot cancel. In the singly occupied sector of bond \(i\), the diagonal entries of \((T_i-T_i^D(\tau))^2\) are \(2[1-\cos(\tau L_i)]\); the other sector contributes zero. The singly occupied sector has normalized weight \(1/2\). Averaging the two independent spectator bits multiplies the complex phase \(e^{i\tau\Delta_i/\epsilon}\) by \(\cos^2(v\tau)\). The trace identity for \(Y\) gives, almost surely,
\[
 \epsilon^{-2}Y=\sum_i\frac{2[1-\cos(\tau\Delta_i/\epsilon)\cos^2(v\tau)]}{\Delta_i^2}
                      +O_G(\epsilon).
\]
The almost-sure remainder makes no integrable-majorant claim near resonances.

\(\langle1\rangle4.\) **Average the rapid phases in distribution.** For any nonzero integer two-vector \(m\), the vector \(m\) is a nonzero frequency direction in the two-dimensional Gaussian gap space, which has a nonsingular joint density. For each bounded continuous test function of the gaps, Riemann–Lebesgue applied to its product with that density shows the mixed Fourier moment at \(\tau m/\epsilon\) tends to zero. The zero Fourier mode is the original Gaussian marginal. Trigonometric approximation on the phase torus and tightness of the Gaussian gaps imply joint weak convergence to the stated gaps and independent uniform phases. The mapping in step 3 is continuous except at gaps equal to zero, a null set. This proves the claimed weak convergence, with the same argument for the thermodynamic limit by the volume-uniform bounds.

\(\langle1\rangle5.\) **Evaluate the tail.** For one term \(A/\Delta^2\), \(A=2[1-\cos(\Theta)\cos^2(v\tau)]\in[0,4]\) is independent of the gap. Its centered Gaussian gap density at zero is \(1/(2\sqrt\pi)\), so \(\sqrt{x}\,\mathbb P(A/\Delta^2>x)\to\mathbb E\sqrt A/\sqrt\pi\) by bounded convergence. Both terms exceeding \(\eta x\) has probability \(O_\eta(x^{-1})\), from boundedness of the joint gap density. If their sum exceeds \(x\), either one term exceeds \((1-\eta)x\) or both exceed \(\eta x\), for \(0<\eta<1/2\). Bound below by the union of the one-term events at \(x\), then let \(\eta\downarrow0\) in the upper bound. This proves the displayed tail and infinite mean. \(\square\)
