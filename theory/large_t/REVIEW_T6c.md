# Fourth supplemental referee report, part c

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| MM1 | `mm-spatial` | CORRECT AFTER REPAIR | Yes. Complete (c)(iii) with the field pullback and its strip convention. Correct the description of the resolvents in (a). |
| MM2 | `mm-spectrum` | CORRECT for every admissible radius | No. Correct the last Gramian estimate in the proof. |
| MM3 | `mm-cutoffs` | CORRECT AFTER REPAIR | No. Both certificates use the larger expression. |
| MM4 | `mm-forgetting` | CORRECT | No. The remark follows from the duration and the single-cell depth. |
| MM5 | `mm-cutoffs` | CORRECT | No. The combined bound holds for the disorder-averaged, finite-time escape comparison in the remark. |
| MM6 | `mm-update` | CORRECT, audit rows 1–2 | No |
| MM6 | `mm-reached` | CORRECT, audit rows 3–6 | No |
| MM6 | `mm-cutoffs` | CORRECT, audit rows 7–11 | No |
| MM6 | `mm-spatial` | CORRECT, audit rows 12–16 | No change from these rows |

## MM1. The marked transfer on a field of tests

REPORT46 §6, step 4, gives the forward row update. REVIEW46 §5, step 3 (line 149), gives its dual for a **field** of Hermitian tests. The printed \(F(g')\) is the value of the field at the new surface matrix. Reading (i) incorrectly treats the function argument as a matrix factor. For example, take a scalar physical test \(F(Y)=\operatorname{Im}Y\), one old site, one new site, \(J=1,z=i\) and both site energies zero. Then \(g=i\), \(g'=i/2\), and the pullback integrand is \(1/8\). Evaluating the field at the old surface gives \(1/4\). The distinction already holds before the fresh-row average. For a constant test with value \(F_0\) the integrand does reduce to \(J^2(g')^*F_0g'\).

The forward equations in (c)(iii) are correct. To meet the orientation specification in REVIEW46, accepted statement 6, insert the following after the sentence on trace mass in (c)(iii).

> For a bounded measurable Hermitian matrix field \(F\) on physical surface matrices, the pullback on column-source tests under the ordinary trace pairing is
> \[
> (\mathcal T F)(g)=\mathbb E_v\!\left[J^2(g')^* F(g')g'\right],
> \qquad g'=(\mathcal H_{\rm row}(v)-z-J^2g)^{-1},
> \]
> where only the fresh row is averaged. In strip units put \(h=J/\sigma\), \(\tilde z=z/\sigma\), \(X=Jg\), \(\mathcal A=Jg'=(D_{\tilde z}(v)-X)^{-1}\), where \(D_{\tilde z}(v)=(\mathcal H_{\rm row}(v)/\sigma-\tilde z I)/h\). On fields in the variable \(X\), the pullback reads \((\widetilde{\mathcal T}H)(X)=\mathbb E_v[\mathcal A^*H(\mathcal A)\mathcal A]\). Under pointwise transpose \((\tau H)(X)=H(X)^{\mathsf t}\) it becomes
> \[
> (\tau\widetilde{\mathcal T}\tau H)(X)=\mathbb E_v[\mathcal A H(\mathcal A)\mathcal A^*],
> \]
> the positive transfer of \(\texttt{q-abel}\) (a) at dimensionless energy \(E/\sigma\) and height \(b/\sigma\).

**Insert in proof step 7.** With \(m'=J^2g'm(g')^*\), cyclicity gives
\[
 \operatorname{tr}(F(g')m')=\operatorname{tr}\!\left((J^2(g')^* F(g')g')m\right).
\]
Averaging first in the fresh row and then against the old marked measure gives the duality for all bounded measurable Hermitian fields. These integrals exist since \(\|g'\|\le b^{-1}\) and the old measure has finite trace. Identify fields by \(H(X)=F(X/J)\). Dividing the denominator of \(g'\) by \(J\) gives \(D_{\tilde z}(v)-X\). The matrix \(\mathcal A\) is complex symmetric, so \((\mathcal A^*H(\mathcal A)^{\mathsf t}\mathcal A)^{\mathsf t}=\mathcal A H(\mathcal A)\mathcal A^*\). Transposition preserves the Hermitian positive cone and commutes with the fresh-row integral. This is precisely (1) of `q-abel` on its continuous fields. Use a node citation to `q-abel` for this explicit identification. Only the definition of its transfer is used.

Replace Repair (ii) and Reading (i) on the supposed misprint with the following single sentence.

> In REVIEW46 §5 step 3, \(F(g')\) denotes evaluation at the updated surface, and the final \(g'\) multiplies that evaluated matrix on the right, as in (c)(iii).

**Related statement correction in (a).** The parenthesis “real symmetric entries” is false if read as describing \(G_L,G_R\). On a single insulated site of energy \(v_0\), even the diagonal entry \((v_0-E-ib)^{-1}\) has strictly positive imaginary part. Replace the whole sentence in (a) with the following.

> The insulated resolvents \(G_L,G_R\) are complex symmetric in the real site basis, since the insulated Hamiltonians are real symmetric (in infinite volume the same transpose identity follows by conjugation in that basis). For each full or insulated resolvent at height \(b\), \(\operatorname{Im}G=(G-G^*)/(2i)=bG^*G\).

## MM2. The common cube in the factorial lower bound

Display (5) holds for each \(r=r_*>0\) with \(Q=[-r,r]^n\) inside both windows, in the same orthonormal coordinates on the hyperplane. REPORT46 §4, step 5, expressly gives this quantifier. REVIEW46 §2, step 2, exhibits one such radius. Its argument uses containment only. Compression from the two windows to \(L^2(Q)\) on each side contracts singular values. On this cube the reflected Gaussian convolution is positive. Its kernel is the sum of the positive rank-one kernels of the real columns \(e^{-\|x\|^2/2}x^\alpha/\sqrt{\alpha!}\), by the absolutely uniformly convergent power series for \(e^{x\cdot y}\) on \(Q^2\). Keeping \(|\alpha|<m\) gives \(d=\varpi_m\) independent columns and decreases the operator in quadratic-form order.

There is a misplaced division in step ⟨1⟩10, sub-step 4. The Gramian lower bound on the polynomial norm and the lower bound on that norm must be applied successively. **Replace its first sentence with the following.**

> Put \(B^2=(m-1)!\,\varpi_m[(2m-1)/(2r_*)]^n[3\max(1,r_*^{-1})]^{2(m-1)}\). For a unit coefficient vector \(c\), sub-step 3 gives \(1\le B\|p\|_{L^2(Q)}\). Thus the retained column Gramian \(G_m\) satisfies
> \[
> c^*G_m c=\int_Q e^{-\|x\|^2}|p(x)|^2\,dx
> \ \ge\ e^{-nr_*^2}\|p\|_{L^2(Q)}^2
> \ \ge\ e^{-nr_*^2}/B^2 .
> \]
> Its least eigenvalue bounds the \(\varpi_m\)-th singular value of the full operator from below, by positivity on the cube and contraction under compression. This proves (5).

Indeed each normalized Legendre product of total degree \(<m\) has monomial coefficient 1-norm at most \([(2m-1)/(2r)]^{n/2}[3\max(1,1/r)]^{m-1}\), including for \(r>1\). Each unscaled Legendre factor has coefficient sum at most \(3^j\) in degree \(j\) by the recurrence bound \(S_{j+1}\le2S_j+S_{j-1}\). Rescaling multiplies the degree-\(k\) coefficient by \(r^{-k}\), with normalization \(\sqrt{(2j+1)/(2r)}\). Passing to the factorial-weighted coefficients costs at most \(\sqrt{(m-1)!}\); Cauchy–Schwarz in the \(d\) basis coefficients costs \(\sqrt d\). Their Euclidean norm in the orthonormal basis equals \(\|p\|_2\). This gives exactly \(B\). For clarity, Reading (ii) can say “Display (3) uses the exhibited radius \(2\min(a_1,a_2)/\sqrt{Nn}\). Display (5) permits every positive radius of a common centered cube.”

## MM3. Which patch estimate the decimals certify

Write \(d_a=2\sinh a\). Denote the two upper bounds in `mm-cutoffs` (1) by \(B_1=(16/d_a)e^{-aL}(e^{JT d_a}-1)\) and \(B_2=(16/d_a)e^{-aL+JT d_a}\). Their difference is \(B_2-B_1=(16/d_a)e^{-aL}>0\). REPORT46 §8 check 5 uses a lower bound for \(d_a e^{aL-JT d_a}\) and compares it with \(16\cdot400\). In `review46_scratch/independent.py`, \(d_0\le d_a\le d_1\), and `elo` is a positive lower bound on \(e^{aL-Td_1}\) at \(J=1\). Thus `16/(d0*elo)` is an upper bound on \(B_2\). Its ceiling in millionths gives the three printed decimals.

**Replace the last parenthesis in proof step 5 with the following.**

> Both rational checks use the second, larger bound of (1), with the minus one dropped. The report proves this bound is below \(1/400\); REVIEW46 bounds this same expression by \(738/10^6,1065/10^6,1943/10^6\), respectively. These numbers also bound the first expression in (1).

## MM4. Remaining time versus single-cell depth

The remark is true. REPORT46 §5, step 5, gives the deletion hypothesis for **one cell**. Use the strictly ordered suffix of REVIEW46 §4, step 5, as in (e). The following can replace the unrefereed remark.

> Let \(w>0\) be the final coincident hold in (e). The suffix duration is \(u=\varepsilon+\kappa+s+w>s\). At the cut the largest single-cell imbalance is \(s-\varepsilon<u\). Part (d) would require \(u\le u_0<\Lambda<|D_x|\) for some cell, which is impossible here. The opposite contributions of the two separated holds in the suffix are \(\varepsilon(e_a-e_b)\) and \(-s(e_a-e_b)\), so the word cancels the past imbalance exactly.

## MM5. The combined finite-time probability error

Use the cut and split estimates at the same time and on the same induced square. The proof yields a bound even on the mean absolute samplewise difference when the patch uses the restriction of the plane field. The following can replace the unrefereed remark.

> For each benchmark row of (d) and each \(0\le t\le T\), set \(\delta=t/m\). Let \(p_v(t)\) be the full-lattice escape probability for one field and \(p^L_v(t),p^{L,\mathrm{split}}_v(t)\) the corresponding exact and split-step patch probabilities. Use the same launch, detector outside \(B_{10}\), and restricted field on \(B_L\) in both patch evolutions. The patch Duhamel estimate in the proof of (a) is samplewise. Therefore
> \[
> |P_{10}(t)-\mathbb E p^{L,\mathrm{split}}_v(t)|
> \le \mathbb E|p_v(t)-p^{L,\mathrm{split}}_v(t)|
> \le \mathbb E|p_v(t)-p^L_v(t)|+\mathbb E|p^L_v(t)-p^{L,\mathrm{split}}_v(t)|
> \le 1/400+1/400=1/200 .
> \]
> The last term uses the Gaussian expectation of the samplewise commutator estimate in (b). The bound concerns the exact disorder average of the specified split-step probability. Errors in computing that average would enter separately.

Uniformity is pointwise in time with \(m\) fixed per row and \(\delta=t/m\) chosen for that time, as in REPORT46 §7, step 3 and REVIEW46 §6, step 2. At \(t=0\) both evolutions are the identity.

## MM6. The supplied derivations

The row numbers below are those of the audit's sixteen-line table for the fourteen marked passages. All sixteen lines are correct. The correction to the field reading in MM1 and the arithmetic attribution in MM3 concern different passages.

**`mm-update`, rows 1–2.** REPORT46 §3, steps 4–5, and REVIEW46 §1, step 3, use the standard Gaussian density and the signed head increment \(\beta=e_p-e_q\) of `mm-register`. In one coordinate
\[
 -(v+i\sigma D)^2/2-\sigma^2D^2/2=-v^2/2-i\sigma vD.
\]
The finitely supported case follows by products. The scalar ratio for a hold is \(\exp[-\sigma^2u D\cdot\beta-\sigma^2u^2\|\beta\|^2/2]\). Differentiating its product with \(f(p,q,D+u\beta)\) at zero yields \(\beta\cdot\nabla_D f-\sigma^2(D\cdot\beta)f\), including coincident heads.

**`mm-reached`, rows 3–6.** REPORT46 §4, steps 7–8, and REVIEW46 §3, steps 1–2, use two exponential weights. On spectral value \(\lambda\), \(i/[b+i(\lambda-E)]=(\lambda-E-ib)^{-1}\). Thus the substitution \(t=T+t'\) in the amplitude integral factors out \(e^{(iE-b)T}U_v(T)\), leaving \(bG_v(E+ib)e_o\). Unitarity gives exactly the omitted norm in (2). The probability clock has tail \(\int_T^\infty\eta e^{-\eta t}dt=e^{-\eta T}=\alpha\) at the specified \(T\). For the midpoint approximation, integrating the derivative of \(e^{-isv}\) gives a difference of modulus at most \(|s|V/m_v\) within every bin. The feature has modulus one on the discarded cells, whose Gaussian mass is at most \(2e^{-V^2/2}\). This gives the stated squared error. Finally the distance-\(j\) half-plane argument in step 4 of the node (also `ft-positivity`, proof step 1 in \(J\)-units) bounds the integrand by both \(1\) and \((J l)^j/j!\) for each field. Taking the rms preserves both bounds. Integrating each bound gives \(t\) and \(J^jt^{j+1}/(j+1)!\), respectively, including \(j=0\).

**`mm-cutoffs`, rows 7–11.** REPORT46 §5, steps 3–4 and §7, step 3, and REVIEW46 §4, step 4 and §6, step 2, give the inputs.

- Row 7. The displayed (2) in `mm-forgetting` bounds an rms norm. Its proof step 5 first bounds each of the four half-plane norms for every field by \(e^{-aL+2Jl\sinh a}\). Their union costs at most a factor of two in norm. At \(L=0\) unitarity suffices. Embed the insulated patch evolution in the plane with the crossing bonds removed. Their hopping operator has norm at most \(4J\) and is supported at square distance at least \(L\). Duhamel therefore costs at most \(8Je^{-aL}\int_0^T e^{2Jl\sinh a}dl=(4/\sinh a)e^{-aL}(e^{2JT\sinh a}-1)\) in state norm. The quadratic projection on two unit vectors costs at most twice their distance, giving \(8/\sinh a\) in probability.
- Rows 8–9. The Gaussian readout has gradient norm \(\sigma^2r e^{-\sigma^2r^2/2}\) at radius \(r\); its maximum at \(r=1/\sigma\) is \(\sigma/\sqrt e\). Rounding a hold incurs at most \((\delta/2)\|e_p-e_q\|\le\delta/\sqrt2\). There are \(k+1\) holds. The bound \((2\Delta Jt)^k/k!\) follows by choosing a head and neighbor at every hop and integrating its ordered simplex, as in `mm-register` (a). Summing at \(x=2\Delta Jt\) uses \(\sum_{k\ge0}(k+1)x^k/k!=(1+x)e^x\).
- Row 10. For \(\Delta=4,J=1,\delta=t/m\), (2) is at most \(8\sigma T^2 V/m\) because \(0\le t\le T\) and \(2N<e^{V^2/2}\). Taking the ceiling of \(400\cdot8\sigma T^2V\) gives the printed step counts and the bound \(1/400\).
- Row 11. For \(M_v=\max_x|v_x|\), Jensen and the signed Gaussian moment sums give \(e^{z\mathbb E M_v}\le \mathbb E e^{zM_v}\le 2N e^{z^2/2}\) for \(z>0\). The minimum of \(\log(2N)/z+z/2\) occurs at \(z=\sqrt{2\log(2N)}\) with the claimed value.

**`mm-spatial`, rows 12–16.** REPORT46 §6, steps 1, 3, 6 and 7, and REVIEW46 §5, steps 1, 2, 4 and 5, specify the matching negative hopping block, positive height and detector.

- Row 12. With \(\varphi=\mathsf r_Lu_L\) the right block equation gives \(u_R=JG_R\mathsf r_R^*\varphi\), and the left gives \((I-J^2g_LK)\varphi=a_L\). A solution of its homogeneous equation would reconstruct a homogeneous full resolvent solution, hence vanishes. Taking the squared norm after the orthogonal projection gives \(J^2\operatorname{tr}(\mathsf N_R\varphi\varphi^*)\).
- Row 13. For the source-free exterior attached by \(-C\), \(u_{\rm ext}=G_{\rm ext} C^*u\); subtracting the two resolvents at conjugate energies gives \(\operatorname{Im}G_{\rm ext}=bG_{\rm ext}^*G_{\rm ext}\). Thus \(\|u_{\rm ext}\|^2=u^*(\operatorname{Im}S)u/b\), with positive sign.
- Rows 14–15. The time function \(\mathbf1_{t\ge0}e^{-bt}\mathcal O U_v(t)e_o\) lies in both \(L^1\) and \(L^2\). Its Fourier transform with phase \(+iEt\), multiplied by \(i\), is \(\mathcal O G_v(E+ib)e_o\). Plancherel gives the factor \(2\pi\) with Lebesgue energy measure, as in `a-slab` (a) after rescaling its height to \(b/\sigma\). For \(\mathcal O=I\), unitarity gives the prefactored mass \(2b\int_0^\infty e^{-2bt}dt=1\) samplewise. Tonelli permits the Gaussian expectation.
- Row 16. The imaginary-part bound on both denominators gives inverse norms at most \(1/b\). The resolvent identity yields \(\|u-u'\|\le b^{-2}\|S-S'\|\). Changing the middle factor \(Y\) costs at most \(b^{-3}\|S-S'\|\) since \(\|\operatorname{Im}(S-S')\|\le\|S-S'\|\). Changing the left and right vectors costs at most \(b^{-1}\|Y'\|(\|u\|+\|u'\|)\|u-u'\|\le2\|C\|^2 b^{-5}\|S-S'\|\). Expectation under the given coupling proves (7).

**Reproducibility.** From the project root the independent checks for this pass run with the following command.

```sh
nice -n 10 taskset -c 0 bash -ec 'ulimit -v 1600000; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1; python3 theory/large_t/reviewT6c_scratch/check.py'
```

The script verifies the fresh-row identities and a nonconstant test field by exact complex arithmetic, tests the factorial-weighted coefficient estimate by exact polynomial moments on two-dimensional cubes at radii \(1/3,4/3\) for \(1\le m\le4\), and independently certifies the three larger patch bounds, grid budgets and their sums by fractions. It also checks the Gaussian exponents, the hold derivative, the exponential sum and the scalar Laplace sign symbolically. The general identities and bounds follow from the proofs above. I reran `scratch46/check.py`, `scratch46/check_schur.py` and `review46_scratch/independent.py` sequentially under the same CPU and virtual-memory limits. The exact checks passed; the replay of the archived quadrature reproduced its floating-point ranks.

**Statements that change.** In `mm-spatial` (c)(iii), include the pullback on fields and its pointwise-transpose relation to the strip transfer. In `mm-spatial` (a), identify the resolvents as complex symmetric. Every other correction in this pass is to a proof or a remark.
