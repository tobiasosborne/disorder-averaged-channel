# A finite-time Gaussian escape certificate on the square lattice

## 1. Summary

1. **PROVED — Width below \(0.01\) through \(J|t|=4.629085\).** On the infinite square lattice with iid standard Gaussian \(v_x\), \(\sigma/J=2309/1000\) and a launch at the origin, the instantaneous escape probability from \(B_{10}\) satisfies
   \[
   L_{143,\,4.7}(z)\le P_{10}(t)\le 0.009999983,\qquad 0\le z=J|t|\le 4.629085.
   \]
   The explicit increasing lower function in §3.3 step 4 vanishes at zero and is strictly positive thereafter. The maximum width of this displayed enclosure is 0.009999983. This extends the accepted \(4.25\) horizon; it also crosses the clean-field obstruction at \(4.4\).

2. **PROVED — Wider enclosures through six and beyond.** Each row applies to **all** \(0\le z\le T\). Take the smallest applicable upper endpoint, including the earlier sharper short-time bounds in `z-finite-time`. Through \(T=6\) use the positive lower functions in §3.3 step 4; zero is also valid in every row. The additional upper rows quantify how far the method is from the requested \(0.01\) width. All horizons and lower-function constants are exact rationals. Upper endpoints are exact rational certificates rounded upward to nine decimals.

| Horizon \(T\) | Upper endpoint | Horizon \(T\) | Upper endpoint |
|---:|---:|---:|---:|
| 4.25 | 0.002902765 | 5 | 0.030186561 |
| 4.44 | 0.005559749 | 5.5 | 0.102032213 |
| 4.5 | 0.006673598 | 6 | 0.244507900 |
| 4.6 | 0.009113702 | 6.5 | 0.419919402 |
| 4.629085 | 0.009999983 | 7 | 0.538707043 |
| 4.75 | 0.014569692 | 8 | 0.715595742 |
| 4.85 | 0.019650379 | 9 | 0.914480496 |

3. **PROVED — Gaussian propagation with a certified exterior residual.** The primary trial runs to dimensionless time \(15/8\) in the Gaussian Hermite space. A backward trial estimates the otherwise first-order cross term, then a tridiagonal inequality bounds the remainder of the physical evolution. It can spend an explicit Gaussian second-moment budget on each time cell. The final calculation has 2,115,612 active reflection orbits and 8,341,067 orbits including their complete one-step exterior (exact integer counts). Neither a disorder cutoff nor a finite physical patch enters the table. The integers, rational inequalities and upward square roots that certify it are in `scratch30/`.

4. **REFUTED — Direct positive gap-measure bracketing for escape.** The zero initial value excludes a positive cosine transform, and the zero initial quadratic coefficient excludes a positive \(1-\cos\) representation. The escape curve is strictly positive at every nonzero time. **PROVED** cost comparisons in §3.4 locate the bottlenecks of unresummed hopping, moment Taylor bounds, compensated modes and direct Gaussian tensor cubature. Width \(0.01\) through \(6\), through \(16\), and at the plateau remains open in this report.

## 2. Notation

The dictionary's Gaussian law, square, launch site and instantaneous population apply. The ratio in this report is exactly \(2309/1000\). Numerical inputs specified by terminating decimals are rationals. A width quoted from a certificate is rounded **up**. The elementary zero lower bound is exact; §3.3 step 4 states the positive pointwise alternative. The results labeled PROVED below are submitted proofs, pending project refereeing.

| Local notation | Meaning |
|---|---|
| \(z,w\) | \(J\lvert t\rvert,\sigma/J\), as in `z-finite-time`. The time unit for every derivative below is \(1/J\). |
| \(j(x)\) | \(\min(11,\lvert x_1\rvert)\), the index of a coordinate shell. The last shell contains the whole tail. |
| \(A_{\rm G}\) | The skew generator of the wavefunction in the real Gaussian Hermite representation. The dictionary's \(A\) is still the lattice adjacency. |
| \(g,\ W\) | A shell weight for a population bound and a strictly positive shell weight for measuring an approximation error, respectively. All shell weights also denote diagonal multiplication operators. |
| \(p,\ e,\ b\) | A trial wavefunction, its error \(\psi-p\), and a backward trial vector. The dictionary's site population always has its time subscript \(p_t(x)\). |
| \(h_c,S,C\) | Numerical time-cell length, integer amplitude scale \(2^{48}\), integer coupling scale \(2^{30}\). \(h_c\) differs from the dictionary's \(h=J/\sigma\). |

## 3. Proofs

### 3.1. PROVED — An infinite-volume Gaussian residual certificate

⟨1⟩1. Use the Hilbert space \(\mathscr H=L^2(\Omega;\ell^2(\mathbb Z^2))\). Evolution is the direct integral of the sample unitaries. Indeed the diagonal multiplication is self-adjoint on its multiplication domain and the hopping has norm at most four, so adding it preserves the domain. Measurability follows, for example, by the absolutely convergent bounded-hopping expansion around the diagonal. The wave launched at the constant vector \(\delta_o\) has norm one. The squared norm of any spatial projection of this wave is already its disorder-averaged probability.

⟨1⟩2. Index the Gaussian basis by a finite multiset \(m\) of sites, using the product of probabilists' Hermites divided by the square roots of the multiplicity factorials. Independence and Hermite orthogonality give an orthonormal system. It is complete by density of finite-coordinate functions and completeness of the one-dimensional Gaussian Hermites. Multiplication by \(v_x\) changes the multiplicity \(k=m(x)\) by one. Its coefficients for raising and lowering are \(\sqrt{k+1}\) and \(\sqrt{k}\). This follows by dividing the identity \(v\,{\rm He}_k={\rm He}_{k+1}+k{\rm He}_{k-1}\) by \(\sqrt{k!}\). Hopping changes the particle site only. Every finite trial therefore belongs to the generator domain and its exact image has finite support calculable by listing all these neighbours.

⟨1⟩3. Remove the factor \(i^{(x_1+x_2+|m|)\bmod 2}\) from each amplitude. Every edge flips this parity. The real source-to-destination skew matrix entry is the Hamiltonian entry times \(-1\) for an even source and \(+1\) for an odd source. Reflections in either coordinate preserve the initial condition, dynamics and parity. Store a common amplitude for the entire orbit of \((x,m)\) under these reflections. Its squared-norm weight is the number of distinct orbit elements, \(o_i=4/|\mathrm{Stab}(i)|\). To scatter an entry into an orbit row, sum the edges of a single source representative with multiplicity and multiply by the source-to-destination orbit size ratio. Summing over the entire source orbit and dividing by the size of the destination proves the rule, including on the axes. There is no periodic identification of sites. The coordinate encoder rejects an out-of-range new coordinate.

⟨1⟩4. Let \(P\) project onto any selected finite list of reflection orbits containing the launch. The verification reads the frozen integer list afresh and reconstructs its one-step exterior. Replace the magnitude \(w\sqrt{k}\) of each disorder edge by \(\lfloor Cw\sqrt{k}\rfloor/C\), on both directions. The integer calculation uses \(\lfloor\sqrt{2309^2 C^2 k}\rfloor\) followed by integer division by 1000. This implements the required floor. The difference on vectors in \(P\mathscr H\) has operator norm at most \(2/C\). Before taking the orbit quotient, there are at most two such differences in every row and column, each smaller than \(1/C\). Cauchy–Schwarz in the row sums and then summing columns proves the norm bound. The quotient is an isometry with the stated orbit norm. Write \(\widehat A\) for the rounded generator on those columns, \(A_P=P\widehat A P\), and \(B=(1-P)\widehat A P\). If the maximal multiplicity on a listed raising edge is \(m_*\) after raising, \(\|A_P\|\le4+5(\lfloor\sqrt{m_*}\rfloor+1)=K\), by the same row/column bound and \(2w<5\).

⟨1⟩5. The forward trial on one cell, in local time \(\theta\in[0,1]\), has degree \(D_p\) and is \(p(\theta)=\sum_{k=0}^{D_p} v_k\theta^k/S\). The vectors \(v_k\) are integers. Take \(v_0\) from the last mesh point, set \(v_{k+1}=\operatorname{trunc}(h_c A_P v_k/(k+1))\) coordinatewise toward zero, and take \(\sum v_k\) for the next mesh point. This defines a continuous piecewise polynomial exactly. In backward time use \(-A_P\) instead. If \(n\) is the number of active orbit representatives, set
\[
 \epsilon_i={\lceil\sqrt{8n}\rceil_+\over S h_c}{D_p(D_p+1)\over2}
       +{2\over C}\sum_{k=0}^{D_p} {\lceil\|v_k\|\rceil\over S}
       +K\,{\lceil\|v_{D_p}\|\rceil\over S}.
\]
Here \(\lceil\sqrt{8n}\rceil_+=\lfloor\sqrt{8n}\rfloor+1\); using eight instead of four only enlarges the bound. Coefficient matching of \(p'-A_P p\) leaves at most \((k+1)\sqrt{8n}/(h_c S)\) from each rounded vector, plus the degree-\(D_p\) term. Step 4 pays for every coupling-rounding error including those outside \(P\). Thus the full residual is the signed exterior polynomial \(\pm Bp\) plus an error of norm at most \(\epsilon_i\). Also \(\sup_{\theta}\|p(\theta)\|\le\sum_k\lceil\|v_k\|\rceil/S\le4\), verified for every cell of both trials. These estimates require neither a Taylor remainder for the unknown solution nor any bound on the Gaussian variables.

⟨1⟩6. For each shell the checker outputs \(b_{ij}\), an upper bound on the root mean square over the cell of \(\|(Bp)_j\|\). Here and below integer norm outputs are divided by \(S\). The simpler checker sums the ceiling norms of all coefficients and actually bounds the supremum. The refined checker rounds the first three exterior coefficient entries, in amplitude-integer units, toward zero to \(f,d_1,e_2\). Their quadratic polynomial has shifted-Legendre coefficients \(f+d_1/2+e_2/3,\ (d_1+e_2)/2,\ e_2/6\). Integrating the three squared basis polynomials on \([0,1]\) gives \(1,1/3,1/5\); their pairwise integrals vanish. Thus 180 times its integrated square is
\[
 5(6f+3d_1+2e_2)^2+15(d_1+e_2)^2+e_2^2 .
\]
Sum with orbit weights before taking the square root. Add \(3\lceil\sqrt{\sum o_i}\rceil\) in each exterior shell for the three roundings. Each higher coefficient norm contributes at most its upward norm divided by \(\sqrt{2k+1}\), since \(\int_0^1\theta^{2k}d\theta=(2k+1)^{-1}\). The code first rounds absolute entries up, squares and sums, divides the sum upward by \(2k+1\), and rounds the square root up. Minkowski in time and configuration space proves the stated root-mean-square bound. All discarded configurations reachable in one step are included, even if they had zero trial amplitude. Further propagation of this residual is by the **full unitary** in step 9.

⟨1⟩7. A deterministic shell barrier consists of functions \(g_j(u)\), in remaining time \(u\). For the basic barrier \(g_j(0)=1_{j=11}\). The operator joining neighbouring shells has norm at most \(c_j\) across \(j,j+1\), where \(c_0=\sqrt2\) and subsequent \(c_j=1\). This follows by grouping the two horizontal shifts out of the central column into orthogonal outputs and, thereafter, using the disjoint positive and negative interfaces. Vertical motion and the diagonal field commute with the weight. The tridiagonal matrix with diagonal \(g'_j\) and off-diagonal \(c_j(g_{j+1}-g_j)\) being positive semidefinite suffices for
\[
 \|\Pi_{\rm tail} U(v)f\|^2\le\langle f,g(v) f\rangle,\qquad
 \|U(s_2-s_1)f\|_{W(s_2)}\le \|f\|_{W(s_1)}
 \quad(W(s)=g(H-s),\ H\ge s_2).
\]
Here \(\|f\|_W^2=\langle f,W f\rangle\). Differentiate the weighted energy in forward time. Each edge current is bounded by twice \(c_j|g_{j+1}-g_j|\) times the two shell norms. A diagonal sign conjugation on the chain gives the tridiagonal with all off-diagonals negative in absolute value. This proves the differential inequality, first on the domain and then for all vectors by density. Its diagonal also gives \(g'_j\ge0\). This is the matrix argument of accepted `z-finite-time` (b), applied to arbitrary Gaussian-space source vectors.

⟨1⟩8. The frozen weights are Bernstein polynomials with integer controls divided by \(10^{11}\) on \(N_b\) equal cells in \(u\). For duration \(a/b\) in lowest terms, degree \(D\), control \(r_l\) on a cell, the degree-elevated derivative controls times \(a10^{11}\) are
\[
 N_b b\{(D-l)(r_{l+1}-r_l)+l(r_l-r_{l-1})\}.
\]
Terms with zero coefficient are dropped. Squared off-diagonals at the same scale are \(a^2 c_j^2(r_{l,j+1}-r_{l,j})^2\). A common integer shift on each cell makes every control matrix positive definite: test the first diagonal and every subsequent leading determinant using \(D_i=a_iD_{i-1}-e_{i-1}^2D_{i-2}\), where \(a_i\) is the shifted diagonal, starting with \(D_0=1\) for the empty matrix. Positive leading minors imply positive definiteness by successive scalar Schur complements. Integrate the shifts into all weights, which leaves differences unchanged and adds exactly \(\epsilon/(N_b b\,10^{11})\) per full cell. The matrix at any intermediate time is a convex combination of the verified controls. The checker evaluates the corrected weights by exact rational Bernstein sums. This both imports and rechecks the REPORT14 weights, and checks newly fitted ones by the same criterion.

⟨1⟩9. The initial error is zero. Duhamel's formula in the full Hilbert space gives \(e(u)=\int_0^u U(u-v)r(v)\,dv\), \(r=A_{\rm G}p-p'\). For any pure metric \(W(s)=g(H-s)>0\) in step 7, or the identity, a cell with left and right metrics \(W^+,W^-\) gives
\[
 R_{p,i}=\big(\sum_j W^+_j b_{ij}^2\big)^{1/2}+\sqrt{\max W^+}\,\epsilon_i,\qquad
 E_{i+1}=E_i+h_c R_{p,i},\quad E_0=0.
\]
Duhamel, step 7 and Cauchy–Schwarz in time show \(\|e(i h_c)\|_{W(i h_c)}\le E_i\). At elapsed time \(v\le h_c\) on that cell use \(E_i+\sqrt{v h_c}\,R_{p,i}\). The pure metric is nonincreasing in forward time, so \(W^+\) bounds every intermediate weight componentwise. The space and time cutoffs have now been paid in the endpoint. As a simpler primal-only certificate, propagate each residual to a tail at horizon \(T\) using any pure barrier evaluated at \(T-i h_c\), and bound the trial at stopping time \(s\) with any pure barrier at \(T-s\). Add the resulting norm bounds before squaring. One may minimize the barrier choice independently in each term. This is implemented in `certify.py`.

### 3.2. PROVED — A backward test for the signed cross term

⟨1⟩1. Fix a primal stopping time \(s\) on the mesh and a positive rational terminal vector \(q\), obtained from a pure barrier. Propagate a second polynomial backward from an approximation of \(q p(s)\), on the same list. Its terminal entries use the integer weights \(Q_j=\lceil S q_j\rceil\) and integer truncation after multiplication by \(Q_j/S\). Their total norm discrepancy from \(q p(s)\) is at most \(\delta=(\lfloor\sqrt{8n}\rfloor+4)/S\) in this calculation: rounding individual coordinates costs at most \(\sqrt{4n}/S\), and rounding the weight costs at most \(4/S\); \(\lfloor\sqrt{8n}\rfloor\ge\sqrt{4n}\) for the listed dimensions. The stored initial dual shell norms also enclose the shell norms of the primal endpoint. If their upward integers are \(u_j\), use
\[
 l_j={S\over Q_j}\max(0,(u_j-1)/S-\delta),\qquad
 a_j={S\over Q_j}(u_j/S+\delta).
\]
The dual start differs from \((Q_j/S)p_j\) only by amplitude rounding. These formulas therefore bound the primal norm below and above in each shell.

⟨1⟩2. In forward time differentiate \(\langle b,e\rangle\). Skew symmetry cancels both generator terms, leaving \(\langle b,A_{\rm G}p-p'\rangle+\langle b'-A_{\rm G} b,e\rangle\). The first exterior residual is orthogonal to \(b\) throughout because both trials stay inside \(P\); hence its first inner product is at most \(4\epsilon_i\) in absolute value. For the second inner product use the inverse metric on the dual residual. On a forward cell its root mean square in that metric is at most
\[
 R_{b,i}=\big(\sum_j b_{ij,\rm backward}^2/W_j^-\big)^{1/2}
                  +\epsilon_{i,\rm backward}/\sqrt{\min W^-},
\]
using the corresponding cell in reverse order. By step 9 above the root mean square of \(\|e\|_W\) is at most \(E_i+h_c R_{p,i}/\sqrt2\), since the mean of \(v/h_c\) is \(1/2\). Cauchy–Schwarz integrates the product. With \(.708>1/\sqrt2\) (rational comparison by squaring), a common upper bound for \(|\langle q p(s),e(s)\rangle|\) is
\[
 C_b=\delta E_I(s)+\sum_i h_c\left[4\epsilon_i+
    \min_W\{(E_i+.708h_cR_{p,i})R_{b,i}\}\right].
\]
The minimization uses the error history for that same metric up to cell \(i\). The initial cross term vanishes. The indicated \(\delta E_I(s)\) accounts for rounding at the dual start. This is where analytic Gaussian orthogonality saves a term linear in the exterior forcing times the full trial norm.

⟨1⟩3. Suppose a valid continuation bounds the coordinate tail by \(\langle\psi(s),G\psi(s)\rangle+K_0\). For any real \(c\), \(\lambda\ge0\), set \(\gamma_j=G_j-c\). With two optionally different pure metrics \(W_A,W_B\) at \(s\), the coordinate upper endpoint is
\[
 \begin{split}
 K_0+c &+\sum_j \gamma_j (a_j^2\,1_{\gamma_j\ge0}+l_j^2\,1_{\gamma_j<0})\\
 &+E_A(s)^2\max(0,\max_j\gamma_j/W_{A,j})
 +2\lambda C_b
 +2E_B(s)\left(\sum_j{(\gamma_j-\lambda q_j)^2a_j^2\over W_{B,j}}\right)^{1/2}.
 \end{split} \tag{1}
\]
Indeed \(\|\psi(s)\|=1\) exactly. Expand the quadratic form for \(\psi=p+e\) after removing \(c I\). Bound the error quadratic form by the displayed maximum. In the mixed term subtract \(\lambda q p\), use the backward test on that part, and use weighted Cauchy–Schwarz on the rest. The last shell includes both signs of the horizontal coordinate. By rotation symmetry the same upper endpoint holds for the vertical tail. The union bound gives the square-escape endpoint by doubling (1).

⟨1⟩4. A joint bound on the same error improves (1). For each available endpoint metric \(W_k\) let \(E_k>0\) be its norm bound. Take any rational \(x_k\ge0\), \(c\in\mathbb R\), \(\lambda\ge0\); put \(\gamma_j=G_j-c\) and \(d_j=\sum_k x_k W_{k,j}/E_k^2-\gamma_j>0\). The coordinate upper endpoint is also at most
\[
 K_0+c+\sum_j \gamma_j (a_j^2\,1_{\gamma_j\ge0}+l_j^2\,1_{\gamma_j<0})
 +2\lambda C_b+\sum_k x_k
 +\sum_j {(\gamma_j-\lambda q_j)^2 a_j^2\over d_j}. \tag{2}
\]
To see this, subtract \(\sum_k x_k\|e\|_{W_k}^2/E_k^2\) inside the expansion of the payoff and pay at most \(\sum_k x_k\) outside it. In each shell complete the square
\(2\operatorname{Re}\langle(\gamma_j-\lambda q_j)p_j,e_j\rangle-d_j\|e_j\|^2
\le(\gamma_j-\lambda q_j)^2\|p_j\|^2/d_j\).
This permits a single error vector to be tested against several certified metrics. If rounded choices give an insufficient denominator, increase the identity metric coefficient by \(E_I^2\max(0,10^{-11}-\min_j d_j)\) and pay for it. The conic solver only selects numbers; the frozen coefficients, the repaired denominators and (2) are evaluated rationally.

⟨1⟩5. The strongest run also intersects the simultaneous error bounds at every mesh point. Let \(R_k\) be the raw endpoint error norm for metric \(W_k\) after a step. If \(y_\ell\ge0\), \(W_k\le\sum_\ell y_\ell W_\ell\) componentwise at the new endpoint, then \(\|e\|_{W_k}^2\le\sum_\ell y_\ell R_\ell^2\), by summing the componentwise inequality against the actual squared shell norms. Use the smaller of this and the raw squared bound for the next step. Add the positive part of the largest uncovered component to the identity weight and include its cost \(R_I^2\) per unit; hence even rounded, nonoptimal multipliers suffice. No estimate from a later cell enters an earlier cell.

There is also a time-cell version for the cross term. Put \(A_k=E_{k,i}+.708h_cR_{p,k,i}\) and \(Z_j=\sum_k t_k W_{k,j}^-/A_k^2\), \(t_k\ge0,\ \sum t_k=1\). The mean over the cell of \(\|e\|_Z^2\) is at most one by the root-mean-square bound in step 2 and \(W_k^-\le W_k(u)\). Thus the exterior part of the dual residual costs only \((\sum_j b_{ij,\rm backward}^2/Z_j)^{1/2}\) in the mean cross term, by space-time Cauchy–Schwarz. Pay additionally \(A_I \epsilon_{i,\rm backward}\) for its remaining error, and \(4\epsilon_i\) for the primal interior error. Multiply by \(h_c\), sum and add \(\delta E_I(s)\) as before. The checker verifies the componentwise covers, the convex weights, and all their costs rationally. The endpoint formula is still (2).

### 3.3. PROVED — Using a Gaussian current constraint throughout the continuation

⟨1⟩1. In the trace-per-site Hilbert space use the horizontal current \(j_{\rm cur}=i[H/J,X_1]\), the generator \(\mathcal L=[H/J,\cdot]\), and the frozen REPORT14 trial \(b_{\rm cur}\), suppressing the common phase as there. From accepted `k-moment` (a), instantaneous spectral representation, and `z-finite-time` proof (b), rational sinc majorant and completion of squares,
\[
 M_2(t)=\sum_x x_1^2 p_t(x)
 \le z^2\|j_{\rm cur}-\alpha\mathcal L b_{\rm cur}\|^2+12\alpha^2\|b_{\rm cur}\|^2
\]
for every real \(\alpha\). The current has squared norm two. Put \(A_1=\langle j_{\rm cur},\mathcal L b_{\rm cur}\rangle\), \(A_2=\|\mathcal L b_{\rm cur}\|^2\), \(A_3=\|b_{\rm cur}\|^2\). Their exact rationals are printed by `moment.py` in `gram.out`. Its recurrence takes the difference of the two hopping actions (translating the site labels for right multiplication) and multiplies by \(w(v_x-v_o)\) via the two unnormalized Hermite recurrences. Distinct basis keys are checked and squared norms use the products of factorials. On any time interval where the mean squared dimensionless time is \(m\), choose the one scalar \(\alpha=mA_1/(mA_2+12A_3)\). The mean current budget is then \(F(m)=2m-m^2 A_1^2/(mA_2+12A_3)\). It is valid also when the dynamics is held fixed after an earlier target time, since each pre-minimization expression has a nonnegative coefficient of \(z^2\).

⟨2⟩1. A four-vector refinement lowers the budget further. Adjoin the three finite columns \(\mathcal L j_{\rm cur},\mathcal L^3 j_{\rm cur},\mathcal L^5 j_{\rm cur}\) to \(b_{\rm cur}\), denoting the list by \(b_k\). Set \(a_k=\langle j_{\rm cur},\mathcal L b_k\rangle,\ M_{kl}=\langle\mathcal L b_k,\mathcal L b_l\rangle,\ D_{kl}=\langle b_k,b_l\rangle\). The script `currentpoly.py` iterates the commutator on the current through six actions with integer coefficients (each action first scaled by 1000), and forms factorial-weighted Gram entries exactly. At each of the eighteen rational witness values \(m_0\) listed in the script it solves \((m_0 M+12D)v=m_0a\) by rational elimination with checked positive pivots. For **every** \(m\ge0\), this gives the line
\[
 m(2-2v^\top a+v^\top Mv)+12v^\top Dv
\]
as an upper budget, by inserting \(\sum v_k b_k\) into the same current inequality. The two coefficients are rounded up independently at \(10^{-12}\); their nonnegativity is checked. In the rest of the proof \(F(m)\) denotes the minimum of the preceding scalar budget and these eighteen lines. Optimizing at the witness value places no restriction on the \(m\) at which the line is used. On an interval held after the target, use the unminimized nonnegative-slope line with the hypothetical unpaused squared-time mean. This justifies taking the same minimum.

⟨1⟩2. Use terminal weights \(g_j(0)=1_{j=11}-\beta j^2\) and a nonnegative rate \(\lambda_k\) constant on each remaining-time cell. Require the matrices of §3.1 step 7 with diagonal \(g'_j+\lambda_k j^2\) to be positive semidefinite. The same integer proof applies, adding \(a(10^{11}\lambda_k)j^2\) to diagonal controls at the stated scale. Step 8's common shift still applies. These modified weights may have negative components and are used as terminal payoffs in (1), never as error metrics.

⟨1⟩3. For \(s\le z\le T\), evolve up to \(z\) and then hold the state fixed until \(T\). On the moving part the differential inequality bounds the derivative of weighted energy by \(\lambda_k\langle j(x)^2\rangle\). On the held part there is no crossing term and the diagonal constraint gives the same inequality. Since \(j(x)^2\le x_1^2\), the resulting continuation has \(G=g(T-s)\) and
\[
 K_0=\beta F(T^2)+\sum_{[u,v]}\lambda_k(v-u)
 F\!\left({(T-u)^2+(T-u)(T-v)+(T-v)^2\over3}\right).
\]
The sum partitions \([0,T-s]\) at the remaining-time cell edges, including any fractional final cell. Use \(\beta,\lambda_k\ge0\) and step 1 on each interval. For a pure barrier both are zero. With \(s=0\) there is no Hermite calculation and the bound is \(2[g_0(T)+K_0]\). For the positive prefixes in the table, `z-finite-time` (b) supplies the interval before the prefix: its upper bound through \(z=3\) is the upward decimal \(0.00002956604256144\). This constructs enclosures of the entire time intervals, without gridding the actual target time.

⟨1⟩4. An explicit positive lower endpoint can be retained at essentially no computational cost. Use `z-finite-time` (a), inequality (2), and its bound \(\mathfrak B_d\ge1-w^2z^2/(d+2)\). For \(0\le y<1\), \(e^y\le1/(1-y)\) by the power series. Thus, for \(d\ge11,\ T^2<d+1,\ z\le T\), define
\[
 c(d,T)=1-\frac{w^2T^2}{d+2}-\frac{T^2}{d+1-T^2},\qquad
 L_{d,T}(z)=2\left(\frac{z^d}{d!}\right)^2[c(d,T)]_+^2 .
\]
Then \(P_{10}(t)\ge L_{d,T}(z)\) by replacing both increasing losses by their upper-horizon values. Use \(d=143,T=47/10\) through \(4.7\), where \(c=1162648519961/176769500000000\), and \(d=233,T=6\) through \(6\), where \(c=933381/646250000\). Both are positive exact rationals. The first lower function is at least \(10^{-320}\) throughout \([4.25,4.7]\), the second at least \(10^{-608}\) throughout \([4.44,6]\), by exact factorial comparisons at their left endpoints in `floor.py`. The two functions are increasing, and vanish at zero. This last assertion concerns the lower functions only; monotonicity of the escape curve is not used.

### 3.4. PROVED — Costs and a positivity obstruction

⟨1⟩1. For a trace-norm accuracy of \(1/100\), the sufficient compensated-mode cutoff of accepted `o-truncation` (a,b) is **9,147,827** at \(z=6\) and **456,686,067** at \(z=16\). These are exact ceilings, not lower bounds on the number physically necessary. Substitute \(b=w^2z^2,\ L=4z\) into \(4b(L+2L^2)/(\pi^2\varepsilon)\). The script bounds \(\pi=16\arctan(1/5)-4\arctan(1/239)\) between rationals by taking sixteen alternating terms and bracketing the first omitted term. The identity follows from the tangent double-angle formula twice, then the subtraction formula (the resulting angle is \(\pi/4\) in the first quadrant). Both ceiling endpoints agree. An observable with values in \([0,1]\) costs at most half the trace norm on the traceless difference of channel outputs, by its positive/negative part decomposition. This accounts only for replacing the channel; the truncated model would still need to be evaluated. We have no improved Richardson remainder. The \(1/N\) lower bound in `o-truncation` (c) concerns a different small-time range.

⟨1⟩2. A direct hopping expansion around the diagonal has a rigorous trace-norm error at most \((8T)^{n+1}/(n+1)!\) through order \(n\), uniformly for \(z\le T\). In the interaction picture each insertion is a commutator with a unitary conjugate of the hopping of norm at most four, hence has induced trace norm at most eight. Iterating Duhamel with the exact channel for the last unexpanded factor leaves a contraction and the ordered simplex of volume \(T^{n+1}/(n+1)!\). Averaging preserves the estimate. The first orders making this particular bound at most \(1/200\) are \(132\) at \(T=6\) and \(349\) at \(T=16\) (exact integer factorial comparisons). Direct product-lattice words have up to eight choices per insertion before endpoint restrictions. The Gaussian formula in `x-ch-series` retains their signs and dwell times. Neither this crude absolute bound nor the two-hop bond walk of `o-walk` supplies a small enough bound on the error of replacing the full sum by that bond model here. Our simulation resums paths meeting on the same Hermite configuration, before bounding the remaining forcing in norm.

⟨1⟩3. For comparison, a fully specified elementary Gaussian cubature *in principle* suffices at both finite horizons. Use the cut norm error \(2\sqrt2\,z^{L+1}/(L+1)!\) for an open square \(B_L\) from `z-finite-time` proof (step 6, as detailed in REVIEW14 §5). Multiplication by two bounds the probability error since both state norms are one. In brief, the norm on a one-sided half-plane at distance \(j\) is at most \(\int_0^z s^{j-1}/(j-1)!\,ds\) by compression to that half-plane and its sole entrance edge in each row. This induction works for the cut state; the four boundary sides cost \(2z^L/L!\) in norm, the coupling outward has norm at most \(\sqrt2\), and time integration gives the cut error. The integers \(L=21,48\) at \(T=6,16\), respectively, satisfy \(6T^{L+1}/(L+1)!<1/1000\) exactly. With \(N=(2L+1)^2\) potentials, omit the complement of \([-9,9]^N\) at cost at most \(2N e^{-81/2}<2N/2^{40}\), by the Gaussian exponential moment bound and \(e>2\). Use \(m=\lceil 18wT\,1000\rceil\) equal bins in each coordinate and exact Gaussian product bin masses. On each cell the largest potential error in units of \(\sigma\) is \(9/m\); Duhamel and the projection inequality just used cost at most \(18wT/m\le1/1000\) in probability. A midpoint sum, if evaluated with bounded arithmetic error, thus has the explicit symmetric radius \(2/1000+2N/2^{40}\) plus that evaluation error. The sums have \(249372^{1849}\) and \(664992^{9409}\) terms, respectively (all integers exact). They were **not evaluated**. No endpoint in the summary uses this cubature, a QMC discrepancy assumption, or a putative low effective dimension.

⟨2⟩1. A local dimension-reduction estimate follows from the same argument. If only \(v_y\) is changed by \(\Delta\), \(r=|y|_\infty\), the absolute change in the escape probability for that field is at most \(2w|\Delta|\min\{z,z^{r+1}/(r+1)!\}\). Duhamel inserts \(w\Delta\,|y\rangle\langle y|\). At time \(u\) the norm of the resulting source is at most \(w|\Delta|\min\{1,u^r/r!\}\), by the half-plane bound in the dominant coordinate (use one for \(r=0\)). Integrate and use the norm-to-probability factor two. Telescoping pays the sum for any finite list of changed coordinates. This justifies reduced precision at distant sites but by itself gives no small-dimensional ANOVA remainder for the sites near the launch.

⟨1⟩4. **REFUTED** — A direct finite positive cosine-gap measure for escape, or a positive measure representation \(P_{10}(t)=\int(1-\cos(z\omega))\,d\mu(\omega)\). For the first proposal \(P_{10}(0)=0\) forces the total mass to vanish. For the second, the half-plane induction above implies \(P_{10}(t)\le 4z^{22}/(11!)^2\). Divide the proposed representation by \(z^2\) and apply Fatou to the nonnegative integrand as \(z\downarrow0\). The second moment is zero, so the measure away from zero vanishes. Either proposal gives identically zero escape, contradicted by the strictly positive Gaussian pointwise lower endpoint in `z-finite-time` (a). This rules out direct positive-measure moment bracketing for that observable in those forms. Return has a positive spectral autocorrelation measure, the landing gap measures in `p-gap-measure` (c) are signed, and the current used in §3.3 has its own positive measure. We do not extrapolate a finite escape Taylor polynomial in real time.

⟨1⟩5. **PROVED (remainder test; coefficients not computed here).** The absolute gap-moment bound of accepted `p-moments` (a) gives a quantitative comparison. With all Taylor coefficients through even degree \(k-2\) available, the absolute real-time remainder is bounded by
\[
 441\,\big[2(4+w\sqrt{2k})T\big]^k/k! .
\]
Indeed use the degree-\((k-1)\) Taylor polynomial of cosine; its odd last coefficient vanishes and its real-axis \(k\)-th derivative has absolute value at most one. Integrate the absolute remainder against the variation of the signed escape measure. Its nonzero \(k\)-moment is bounded by the sum of the 441 landing absolute-moment bounds, and converting from \(\sigma\)-time to \(J\)-time gives the displayed expression. For degrees 30 and 40 the last thousandths of \(T\) at which *this majorant* gives a symmetric width at most \(0.01\) are respectively \(0.199\) and \(0.250\). The next thousandth fails in each case by the integer square-root and rational factorial comparisons of `taylorcost.py`. These are limitations of this inexpensive absolute-moment test, not of all moment methods.

## 4. Checks and reproduction

All paths below are relative to `theory/large_t/scratch30/`. The large trial spaces are frozen lists of integer particle positions and Hermite site multisets. The selection programs used binary floating point to choose which trial vectors to keep and to propose controls for the shell inequalities. Errors in those choices can worsen the endpoint; their scores and convergence flags are not certificate data. The checkers reconstruct all couplings independently from the integer keys and test every matrix inequality. No sampled disorder enters any of these steps. No literature outside the project was used.

Run from the project root (Linux with GNU C++, OpenMP, gzip and Python 3).

    cd theory/large_t/scratch30
    nice -n 10 bash reproduce.sh --scalars-only
    nice -n 10 bash reproduce.sh

The first command after changing directory checks the independent small propagation, the arithmetic constants, and the final endpoints from the saved large residual table. The full command also rebuilds the large table and compares it byte for byte. It compiles with signed-overflow traps. The full-size production computation and the small independent comparison were run; the scalar-and-small replay was run again on the final frozen data.

The decisive large call streams the decompressed integer orbit list to `rms3` with arguments `/dev/stdin 16 10 30 refined.weights`. These denote sixteen cells per unit time, polynomial degree ten, and thirty cells per forward or backward pass, giving the prefix \(s=15/8\). The source is `rms3.cpp`, with orbit interning and reflection helpers from `grow.cpp`. The output is `refined.out`. Its header counts cells **per direction** and its last norm row is the end of the backward pass. `splitdual` relabels that trailing row and doubles the cell count for the common parser. The proof uses the middle dual-start norm row and all sixty residual rows. All component counts are integers.

The standalone scalar replay is `REPLAY=1 python3 -S socmix.py refined.out barrier_93_20_64_4.json 4.65 refined.weights` followed by the rational horizons in `final.horizons`. It reads `refined.out.mix.json` for the cellwise metric covers and `refined.out.socmix.json` for the terminal multipliers. Each terminal entry is recomputed by `complete.py`; exact barrier controls and the current charge are checked by `barrier.py`, `moment.py` and `currentpoly.py`. The replay needs only the Python standard library. The target column in `final.cert` identifies the spatial witness for each row. `final.sha256` records the frozen certificate inputs and source files.

The principal floating-point searches can be identified without running them: `deep.cpp` generated the first large list with arguments `380000 2.0 27 deep.txt`; `refine.cpp` added two rounds with `410000 2.12 2 refined.txt deep.txt`. The lists are stored with gzip compression. `fit.py`, `dynfit2.py`, `jointfit.py` and `final_search.sh` proposed the spatial, moment and terminal witnesses. A failed optimizer or a different selection would simply propose different data for the exact checker.

The large programs use signed 128-bit accumulators, 64-bit stored coordinates, exact integer division and integer square roots. Here is a range check for the runs. In each coefficient vector the absolute coordinate is checked before summing squares to be at most \(4S\); even the preliminary sum over at most three million four-element orbits then fits 128 bits. The norm is checked to be at most \(4S\) before computing the exterior coefficients. The coefficient operator norm bound \(K\le59\) follows from the enforced multiplicity cutoff \(m_*\le120\). The total squared norm of any one of the first three exterior coefficient arrays after truncation toward zero is at most \((4KS)^2\); their combined Legendre numerator is at most \(180(12KS)^2<2^{127}\) by the time-norm triangle inequality. Rounding later exterior coefficients upward costs at most \(\sqrt{4\cdot10^7}\) more in norm before squaring. A row is incident to at most six edges per physical orbit member, each source multiplicity is at most four, and each integer edge before multiplying by orbit size has magnitude below \(26C\). Hence even partial sums of edge times amplitude fit 128 bits. The trial step count and \(D_p\le 50\) bound the running amplitude sums by \(204S\), within 64 bits. All terminal scalar weights used for the paired runs are checked below \(64S\); the conversion on reweighting therefore fits. The check of \(\sum\|v_k\|/S\le4\) includes ceiling costs. The scalar postprocessor uses arbitrary-size Python integers and fractions, upward square roots at \(10^{-13}\) resolution, and a final upward ceiling at \(10^{-9}\).

The small independent checker spells out every reflected configuration on the actual square lattice and uses arbitrary-size Python integers. At graph distance at most three it has 80 uncompressed active states and 189 one-step exterior states. In four forward/backward cells all mesh shell norms, integrated residual bounds and coefficient-norm totals agree exactly with the quotient C++ calculation (`independent.out`). This checks arithmetic and reflection multiplicities. It is not evidence extrapolated from a small physical system. The scaled current Gram entries are independently rebuilt from the finite Hermite keys of the earlier accepted trial. Their exact values are in `gram.out`. `costs.py` reproduces the bridge ceilings, Dyson orders and tensor-grid costs; its floating display of the cut size is diagnostic, while the comparison to \(1/1000\) uses fractions.

## 5. What failed and what is there instead

**PROVED.** The field-independent shell comparison already encounters the clean-versus-linear-field obstruction of `z-finite-time` (d). It does not give the new narrow interval by changing the time mesh. The law enters here through exact Gaussian orthogonality in the early wave and the backward test. The additional current inequalities can charge disorder dependence at later times. The sampled crossing data of `n-exp1` and `n-exp2` concern finite patches, and `x-td-numerics` measures return. None supplies a benchmark constraint to the verifier.

**PROVED (cost for these algorithms).** For \(n\) active orbit keys and \(n_{\rm out}\) distinct one-step exterior keys, the usual one-sided generator has at most \(6n\) stored edges before coalescing. After graph construction each polynomial step costs \(O(D_p(n+n_{\rm out}))\) arithmetic operations and \(O(n+n_{\rm out})\) vector storage, in addition to the edge lists; the graph interning also stores the site-multiset keys and their reflections. The backward pass has the same step count as the forward pass. The operation bound follows by one scatter-list pass per polynomial coefficient and a fixed number of shell reductions. A fixed trial size does not control accuracy at longer times. A graph built by retaining all configurations reachable in \(k\) generator steps has at most \(1+6+\cdots+6^k\) states by direct counting. The adaptive selection avoids this enumeration, but we have no law proving a modest required size as \(T\) increases. For the simple Dyson remainder the required order grows linearly as \(T\) grows (the explicit factorial test specifies it for each \(T\)); the bridge guarantee grows as \(T^4\) at fixed tolerance. The displayed cubature quantifies the gap to a numerical endpoint at 16 even though it settles computability at any fixed finite horizon.

**PROVED (where this calculation stops).** At \(T=4.629085\) the doubled payoff of the *trial* plus its continuation current charge is in \([.008427532,.008427533]\). The final endpoint including state uncertainty is \(.009999983\). At \(T=6\) the corresponding trial-plus-charge interval is \([.227008820,.227008822]\) before the correction, and the certified endpoint is \(.244507900\) after it. These are downward/upward rational endpoints from `breakdown.py` and the final check. The trial value is not a bound for the actual wave by itself. Within this particular certificate the continuation at six is already much too large even before paying the residual allowance. In the immediate time search the tested witness at \(4.62909\) gave the rounded-up value \(.010000140\) (`finaledge.out`); this is a limit of the tested witnesses, not a physical threshold or an optimality theorem.

**PROVED (scope).** Zero already suffices for the reported widths, and §3.3 step 4 gives explicit positive lower endpoints at every nonzero time in the table through six. At larger times the presented enclosures widen. The pointwise floor in `z-finite-time` (a) can replace zero if strict positivity is desired. There is no new lower bound on the plateau here, and no exchange of finite-time, disorder, or volume limits is used.

## 6. What to do next

**CONJECTURE (subjective odds, not a certificate).** I assign roughly 2 in 3 odds that explicitly resolving selected high-flux exterior configurations during the backward pass, with their signed overlap with the forward forcing retained, would extend the narrow interval again under a comparable memory limit. Formula (1) identifies the test: reduce the integrated dual residual and the terminal weighted square error more than the added work costs. I assign below 1 in 5 odds to reaching \(Jt=6\) under this memory limit by increasing the individual Hermite lists alone. A route to test there is to compress the many configurations that differ only by disorder occupations left behind the advancing particle, while retaining a certified norm for the lost part. None of these odds is inferred from sampling.
