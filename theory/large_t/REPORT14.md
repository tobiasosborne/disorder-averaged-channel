# Confinement and the Gaussian benchmark on the square lattice

## 1. Summary

1. **PROVED (computer assisted, pending independent review).** On the infinite square lattice with iid standard Gaussian site variables, full-spectrum uniform-in-time exponential confinement holds for \(\sigma/J\ge 11.249903\). Section 3 gives the edge weight, rate and prefactor. The signed-pivot verification keeps both shifted poles and integrates the cancellation multiplier over its slope scale. The earlier threshold was 11.85.
2. **PROVED.** The signed criterion of `h-criterion` with walk multiplier 2.693851 necessarily has walk factor at least \(2M(2.693851)hK_0(h^2)\), simultaneously for **every** \(0<s<1\) and admissible weight. This exceeds one at each requested disorder and even at 10.25. The same one-step obstruction holds with the improved walk multiplier. A positive-matrix iteration and an exactly counted bridge family strengthen this to an obstruction at all five points **even with the true square-lattice walk growth rate**. At 10.1 its necessary factor is at least 1.001636. Using the numerical walk multiplier from this report, the necessary factor exceeds one at 11.02.
3. **PROVED.** The following infinite-volume Cesàro plateau intervals and instantaneous escape ceilings hold. Each row uses \(R=10\). The time-uniform column has the supremum **outside** the expectation. Endpoint digits in this table are rounded outward.

| \(\sigma/J\) | Escape plateau | Return plateau | Escape ceiling, every time |
|---:|---:|---:|---:|
|2.309|[7.376e−13, .999889596108]|[.000011643517, .43920983]|.999944565749|
|4|[5.550e−16, .997245626816]|[.000219567755, .60942578]|.998254314538|
|6|[3.568e−19, .989951937945]|[.001511477289, .74339746]|.991266896652|
|8|[1.094e−21, .981673661005]|[.004142629273, .82440525]|.983482182287|
|10|[9.886e−24, .969078824839]|[.007910962112, .87449616]|.972300802119|

4. **PROVED.** The escape floor uses an exact second-moment recursion for signed propagation across successive independent columns. Lower bounds on return and retention use energies above the certified edge and one-sided estimates of the Lebesgue length of excursions of the cavity self-energy. The upper bound on return uses a 3,059-term Hilbert–Schmidt commutator witness. At the benchmark the expected spectral mass of \(|E|\ge3.46\sigma\) is at most .00979720. Even retaining that entire mass cannot prove either of the proposed .01 lower bounds on return or retention from those energies alone.
5. **PROVED.** At the benchmark the width of the finite-time enclosure is below .01 throughout \(0\le Jt\le4.25\), and below .02 through 4.44. Section 7 gives the curve bounds, including positive lower endpoints at every fixed nonzero time, an upper bound .104198642 through 5, and .972088 through 9. The all-time ceiling in the table applies thereafter. Accuracy .01 on the entire curve, and a macroscopic lower bound on the escape plateau, remain open.

## 2. Notation

The dictionary conventions for the initial site \(o\), the hopping \(J>0\), \(h=J/\sigma\), \(B_R=[-R,R]^2\cap\mathbb Z^2\), \(d=R+1\), \(M=\rho(0)=1/\sqrt{2\pi}\), \(P_R(t)\) and \(\Pi_{oo}\) apply. The notation \(P_R(\infty)\) denotes the limit of the Cesàro mean. The expected root spectral measure is denoted by \(\mathcal N\). Local conventions are as follows.

| Symbol | Meaning and units |
|---|---|
| \(w\) | \(\sigma/J\), exactly \(2309/1000\) in the benchmark |
| \(E\) | energy in units of \(\sigma\) in §§3,5,6 (except the explicitly labeled return trial), in units of \(J\) in §4 |
| \(z\) in §7 | \(J\lvert t\rvert\), dimensionless time |
| \(c_s,D_s,\omega_s\) | \(c_s=\mathbb E\lvert v\rvert^{-s}\), \(D_s(b)=\mathbb E\lvert v-b\rvert^{-s}/c_s\), \(\omega_s(r)=\mathbf1_{r>0}\min(r^s,r^{s-1})\) |
| \(u,\boldsymbol w,S_o\) in §§5–6 | root-to-neighbour vector, cavity response vector and scalar self-energy |
| \(K_0(x)\) | the integral \(\int_0^\infty e^{-x\cosh v}\,dv\) |

## 3. Signed-pivot certificate and its obstruction

**Statement.** Put \(h_0=1/11.25, s=12/13, \Lambda=.333664, U=.11, \mu=2.683139\). For \(0<h\le 1/11.249903\), set
\[
 a=c_sh^s[1-(1-\Lambda)\min(1,(h/h_0)^{2(1-s)})],\quad \nu=\mu a,\quad
 C=4\cdot3^{54}/(1-\nu),\quad \Gamma=c_sh^s/a .
\]
Then \(\sup_tP_R(t)\le[4M\Gamma C(4h+1)+4]\nu^{d/2}\), and the operator is almost surely pure point.

⟨1⟩1. **Conditional transfer to be bounded.** By `h-criterion`, (1)–(2), it suffices to find \(D_s\le f\le1\) for which
\[
 \int \rho(b+u)|u|^{-s} f(a_0+k^2 h_0^2/u)\omega_s(k+B u)\,du/c_s \le\Lambda f(b)
 \tag{1}
\]
for arbitrary real \(a_0,b,k,B\). This cited step uses the exact two-site Schur complement on **every depleted graph** and gives a gain on every step of a self-avoiding walk. It includes the continuation to positive imaginary height after the signed real-energy calculation.

⟨1⟩2. **Weight and paired loss.** Write \(m=1/(1-s),\ P=M m U^{1-s}/c_s,\ D=2PU/[(m+1)(1-\Lambda)], e_b=e^{-b^2/2-D|b|}\), and set \(f=\min(1,[D_s-(1-\Lambda)e_b]/\Lambda)\). The shifted Gaussian cosh integral gives \(D_s(b)\ge e^{-b^2/2}\), and Gaussian unimodality by layer cake gives \(D_s\le1\), hence the required sandwich. Use a monotone lower bound \(g(x)\le\inf_{|v|\ge x}(1-f(v))\). For paired arguments \(\pm u, u>0\), let \(\delta_k=k^2h_0^2/u,\ A_0=|a_0|,\ g_1=g(\delta_k+A_0),\ g_2=g(|\delta_k-A_0|)\). If the two multipliers \(\omega_\pm=\omega_s(k\pm Bu)\) lose at least \(H\) in total, the two full integrands (relative to their respective free weights) lose at least
\[
 W=g_1+g_2+H(1-g_1)+(H-1)_+(g_1-g_2). \tag{2}
\]
Indeed in maximizing their retained weight, place multiplier deficit on the smaller remaining weight \(1-g_1\) first, up to one, then on \(1-g_2\). This expression increases with both lower bounds when \(0\le H\le2\).

⟨1⟩3. **Two cancellation bounds.** One can take the maximum of
\[
 2[1-\max(1/2,\min(1,|k|)^s)],\qquad 2-2|k|^s-\omega_s(|B|u).
\]
The first follows from concavity if both arguments are positive, and from the cap one if one is nonpositive (`h-certificate`, paired allocation). For the second, put \(y=|B|u\). For \(k\ge0\), \(\omega_s(k-y)\le k^s\) and \(\omega_s(k+y)\le k^s+\omega_s(y)\) by subadditivity when \(y\le1\) and decrease on \([1,\infty)\) otherwise. For \(k<0\) only the argument \(y-|k|\) can contribute. If \(y>1\) and \(|k|<1\), crossing toward the maximum at 1 raises \(\omega_s\) by at most \((1-s)|k|\) by the derivative on \([1,\infty)\). If the interval crosses 1 use only its part above 1. For \(y\le1\) the smaller argument gives no increase, and \(|k|\ge1\) already covers the cap. More sharply, with $y=|B|u$ and $0\le |k|\le1$ the sum of the two multipliers is at most $\max(2|k|^s,|k|^s+\omega_s(y))$. For $y\le |k|$ both vanish at negative $k$, and at positive $k$ concavity gives the first term. For $y>|k|$ at most one contributes. The positive argument is $y\pm |k|$. If $y\le1$ its multiplier is at most $y^s+|k|^s$. Above 1, increasing the argument decreases its multiplier, and decreasing it costs at most $(1-s)|k|\le|k|^s$ as just proved.

⟨1⟩4. **Slope integral for small coupling.** With \(u=Ux^m\) the power weight becomes constant in \(x\in[0,1]\). If \(y=(|B|U)^{-1/m}\), the multiplier is \((x/y)^{m-1}\) below \(y\) and \(y/x\) above it. For \(y\le1\) its integral is \(y/m+y\log(1/y)\), maximized at \(y=e^{-s}\). For \(y>1\) it is at most \(1/m\le e^{-s}\). At \(B=0\) the integral is zero. Thus, writing \(P=M m U^{1-s}/c_s\), the normalized, Gaussian-weighted paired loss is also bounded below by
\[
 2(1-|k|^s)\int_0^U \rho(u)u^{-s}\,du/c_s-Pe^{-s} \quad (|k|\le1).
\]

Since $\max(2a,a+x)\le2a+(1-a)x$ for $0\le a,x\le1$, one can sharpen the last term to $-(1-|k|^s)P e^{-s}$. Either small-coupling bound suffices wherever its interval test passes.

⟨1⟩5. **Removing the shift \(b\).** The script uses its integer upper bound on the required loss, divided by its scale, as \(L\) and proves this is a lower bound for the integral of the actual paired loss against \(\rho(u)u^{-s}/c_s\) on \((0,U)\). Its unnormalized first moment is at most \(2MU^{2-s}/[(2-s)c_s]=(1-\Lambda)D\), since the paired loss is at most two. The certificate checks \(1-\Lambda\le L\). Jensen against the actual positive loss measure therefore gives a factor at least \(e^{-D|b|}\) when both shifted Gaussian densities are lowered to their smaller value. The total deficit in (1) is at least \(Le_b\). The two tests \(L\ge1-\Lambda\) and \(L\ge\sup_b(D_s(b)-\Lambda)/e_b\) now prove (1), including its capped branch. This first-moment argument permits the nonmonotone second pole in (2).

⟨1⟩6. **Finite certificate.** `pivot14.py` uses the positive Kummer expansion and running infimum construction of `h-certificate`, proof ⟨2⟩1–2. Explicitly at \(y=b^2/2\), for $|b|\le12$ it upper-bounds \(D_s\) by \(e^{-y}[\sum_{j=0}^{180}((1-s)/2)_j y^j/((1/2)_j j!)+2y^{181}/181!]\). The tail ratio is below one half. For $x=|b|>12$ integrate first over $|v|\le4x/5$. Symmetry removes the odd powers of $v/x$ in the binomial expansion of $(x-v)^{-s}$. Each binomial coefficient $(s)_j/j!$ is at most one. Bound every nonnegative even Gaussian moment by its full-line value, giving the normalized inside bound
\[
  \frac{x^{-s}}{c_s}\left[\sum_{j=0}^{7}
   \frac{(s)_{2j}(2j-1)!!}{(2j)!\,x^{2j}}
   +\frac{25\cdot15!!}{9x^{16}}\right],\qquad (-1)!!=1.
\]
The last term sums a geometric tail on $|v|/x\le4/5$. Outside this region the standard density is bounded by the doubled-variance density times $\sqrt2 e^{-4x^2/25}$. Unimodality bounds its convolution with $|v-x|^{-s}$ by the centered value $2^{-s/2}c_s$, giving an additional $2^{(1-s)/2}e^{-4x^2/25}$ after normalization. Monotonicity encloses each interval in \(|b|\), in the radial lookup grid (width .001 through 12, followed by factors of 1.01 rounded down on the integer scale), and the last bin extends to infinity. The cap test uses a step .0005 until \(D_s\le\Lambda\). The \(x\)-quadrature has 16384 equal cells with the lower Gaussian weight at the right endpoint.

⟨2⟩1. Cover \(|k|\in[0,1]\) by adaptive closed cells. Parameterize \(A_0=(|k|h_0)^2/(U x_0^m)\), allowing \(x_0=\infty\) for zero shift. On a cell lower \(|k|\) **before** bounding both pole distances, since both contain the same factor \(k^2\). For the difference use the distance between the two intervals for the remaining factors. Monotone clipping to \(10^{15}\) on the integer shift scale contracts that distance. For the sum it only lowers the value. The cell ending at \(|k|=1\) covers every larger \(|k|\) by this scaling with zero cancellation gain. At exactly zero coupling the small-coupling bound applies independently of the unparameterized \(A_0\). The program covers the infinite last resonance cell by setting the lower reciprocal to zero.

⟨2⟩2. When necessary cover the slope breakpoint \(y\) by additional intervals. Upper-bound its multiplier by the minimum of 1, the upper endpoint of the increasing-power branch and the upper endpoint of the reciprocal branch, with a missing denominator giving bound 1. All subdivisions test both children before accepting their union. If an auxiliary slope child fails its test, the verifier can fall back to the slope-independent bound for the whole rectangle. Integer products use scale \(10^9\). The loss interpolation products sum to at most \(3(10^9)^2<2^{63}\). The positive weighted dot products are separately checked against this range. Endpoints of the one-variable functions are evaluated with 35-decimal-place interval arithmetic and rounded farther out.

⟨2⟩3. The 8,241 accepted rectangles give required loss at most .666432781 and verified loss at least .666432851. With the preliminary walk bound 2.683147, the pivot run gives \(2.683147 c_s h_0^s\Lambda<.999994969\). The loss comparison certifies the finite computation. The number of rectangles is an audit aid.

⟨1⟩7. **All higher disorders.** For \(h=r h_0, 0<r\le1\), restrict to \(u=r^2 v\) up to \(r^2U\). Both pole arguments are as before and the free slope can absorb the factor \(r^2\). The smaller density is bounded below by \(\rho(v)e^{-b^2/2-|b|v}\), and the power Jacobian contributes \(r^{2(1-s)}\). Interpolating the resulting deficit with \(D_s\le f\) gives the stated \(a\). Its derivative is positive by \(1-\Lambda<s/(2-s)\). For $h\ge h_0$ up to the stated endpoint keep the original $u$-interval and compare the given shift $A_0$ to $A_0(h_0/h)^2$ at the reference hopping. Both absolute pole distances at the larger hopping are those at the reference multiplied by $(h/h_0)^2$. Thus the monotone lower bounds $g_1,g_2$ only increase. All multiplier and small-coupling bounds remain valid. The universal first-moment majorant of step 5 still applies, giving edge weight $c_sh^s\Lambda$ there. Direct interval evaluation at $h=1/11.249903$ gives $\mu c_s h^s\Lambda<.999999945852$. The length-\(n\) walk count is at most \(4\cdot3^{54}\mu^n\), as verified in the next substep, giving full and exterior susceptibilities \(C,C\nu^d\). The bare first hop costs \(\Gamma\) on the exterior response. Substitution in the arbitrary-\(s\) estimate `s-rate` (1) with cutoff \(4h+\sqrt{-2d\log\nu}\) gives the displayed confinement bound by the squaring in `h-spatial` (c). Tightness of the time-averaged column gives pure point mass one by its finite-site Cesàro identity. Take the countable intersection over origins.

⟨2⟩1. **Suffix count with explicit prefactor.** Encode a self-avoiding walk suffix of length 19 with its first heading rotated to east and its next 18 turns in base three (straight, left, right). A depth-first enumeration checks vertex occupation at every step and finds 83,779,155 states. In the nonnegative matrix \(D_{\rm walk}\) allow each of the three turns which avoids every site of the current suffix, discarding the oldest turn after appending the new one. Rotation normalization then gives code \((3c+j)\bmod 3^{18}\). A true self-avoiding walk is accepted at every step. Forgetting the earlier vertices only adds transitions. The integer program starts at the all-ones vector, computes $v'=1+D_{\rm walk}v$ for its first 36 updates and uses $v'=1+\lfloor 3D_{\rm walk}v/8\rfloor$ componentwise thereafter. At every input it computes the largest componentwise ceiling of $10^6(D_{\rm walk}v)/v$. The best maximum through 36 updates is 2,683,147, and through 132 is 2,683,139. All entries of every tested input are between 1 and $2^{57}<3^{36}$ by exact checks on the vectors. The recurrence and three outgoing edges keep all intermediate additions and rescalings in unsigned 64-bit range under this check; the first violating input, if any, would be detected since the preceding input bounds its possible size. Induction gives at most \(3^{36}\mu^k\) extensions of length \(k\) from a fixed suffix. Its first 19 edges have at most \(4\cdot3^{18}\) choices. Shorter walks obey the same loose bound. Index codes fit signed 32 bits, the positive vector and its one-step sums fit unsigned 64 bits, and the scaled quotient uses 128-bit arithmetic. This is the suffix-supersolution method of `s-threshold` at larger memory.

⟨1⟩8. **Necessary walk factor.** In (1) set \(a_0=b=B=0, k=1\). Then \(f(0)=1, \omega_s(1)=1, f(h^2/u)\ge e^{-h^4/(2u^2)}\). Substitute \(u=h e^x\) on the positive half-line, pairing the two signs of \(x\). The necessary factor becomes at least
\[
 4M\mu h\int_0^\infty e^{-h^2\cosh(2x)}\cosh((1-s)x)\,dx
 \ge 2M\mu h K_0(h^2).
\]
Right-endpoint sums on \([0,9]\) with step \(1/2000\) certify lower bounds 1.688554, 1.554047, 1.325492, 1.148545 and 1.014721 with the earlier \(\mu=2.693851\) in order of increasing disorder in the summary table, and 1.000325 at 10.25. With the 36-update \(\mu=2.683147\) the five corresponding lower bounds are 1.681845, 1.547872, 1.320225, 1.143981 and 1.010689. No necessity for localization itself follows.

⟨1⟩9. **Iterated centered pivots obstruct even the true walk growth rate.** Write $\alpha=c_s h^s\Lambda$ and $\eta=(1-s)/2$. Fixing $a_0=B=0$ and $k=1$ for every $b$ in (1) gives $Tf\le\alpha f$, where
\[
 (TF)(b)=h^s\int\rho(b+u)|u|^{-s}F(h^2/u)\,du .
\]
Here (1) is the general signed criterion at the tested $h$. The function $f$ dominates $\varphi_0(b)=e^{-b^2/2}$ and $f(0)=1$. This inequality is necessary independently of the particular weight chosen in step 2.

⟨2⟩1. Put $K_q(a)=\int_0^\infty e^{-a\cosh v}\cosh(qv)\,dv$ and $\varphi_j(b)=e^{-b^2/2}b^{2j}/\sqrt{(2j)!}$. For any finite $N$, expanding the Gaussian shift cosh in nonnegative even powers gives $T\varphi_j\ge\sum_{i=0}^N (A_\eta)_{ij}\varphi_i$, with
\[
 (A_\eta)_{ij}=\frac{2Mh\,h^{2i+2j}K_{\eta+i-j}(h^2)}{\sqrt{(2i)!(2j)!}} .
\]
Indeed $u=h e^{v/2}$ on the positive half-line leaves the exponential $e^{-h^2\cosh v}$ and the power $e^{(\eta+i-j)v}$ integrated over the whole real axis, with Jacobian $dv/2$. Evaluating positive iterates at zero gives $\alpha^n\ge(A_\eta^n)_{00}$. By Cauchy–Schwarz on the integral over the full real line, $K_q(a)$ is log convex in $q$, so each matrix entry at $\eta=0$ is at most the geometric mean of the entries at $\pm\eta$. Multiply along each length-$n$ path from 0 to 0 and apply Cauchy–Schwarz to the sum of paths. Since $A_{-\eta}=A_\eta^T$, the two outer sums coincide. This proves $(A_\eta^n)_{00}\ge(A_0^n)_{00}$ for every $s$.

⟨2⟩2. In $A_0$ keep only the first row and first column, reducing entries. The resulting symmetric matrix has positive eigenvalue $[d+\sqrt{d^2+4\sum_{j=1}^N b_j^2}]/2$, where $d=2Mh K_0(h^2)$ and $b_j=(A_0)_{0j}$. Its eigenvector at this eigenvalue has nonzero first entry. The even powers tested at zero dominate that squared entry of the normalized eigenvector times the corresponding eigenvalue power, by the spectral decomposition. Taking even roots gives the same eigenvalue as a necessary lower bound for $\alpha$. Integration by parts with $\sinh(jv)e^{-a\cosh v}$ gives $K_{j+1}=K_{j-1}+(2j/a)K_j$. In particular
\[
 \alpha\ge Mh\left[K_0(h^2)+\sqrt{K_0(h^2)^2+
     4 S_N\big(h^2K_1(h^2)\big)^2}\right],\qquad
 S_N=\sum_{j=1}^N\frac{4^{j-1}((j-1)!)^2}{(2j)!}.
\]
For $h^2K_1(h^2)$ use $y=h^2\sinh v$ to obtain $\int_0^\infty e^{-\sqrt{y^2+h^4}}dy$. On $[0,h]$ bound the square root above by $y+h^2$, and on $[h,\infty)$ by $y+h^3/2$. This gives the lower bound $e^{-h^2}(1-e^{-h})+e^{-h-h^3/2}$.

⟨2⟩3. **Constructive lower bound on the true square-lattice walk growth.** At positive step fugacity $z=1/2.544$, consider walks in columns $0,\ldots,m-1$ that begin at $(0,0)$, take horizontal steps and north steps, and exit for the first time into column $m$ by a final east step. A horizontal piece on each row must be straight, and the next north step enters a fresh row. With $C_{ij}=z^{|i-j|}$ on these $m$ columns, the sum of all these weights is $F_m=z[(I-zC)^{-1}C]_{0,m-1}$, by summing over the number of north steps. The row sum of $zC$ is at most $z(1+z)/(1-z)<1$. Set $F_0=1$. An internal vertical cut crossed exactly once must be crossed east. Splitting just after its crossing uniquely decomposes a walk at its first such cut into a first piece with no internal singly crossed cut and an unrestricted remaining piece. Therefore the weight of the former pieces of span $m$ is $B_m=F_m-\sum_{j=1}^{m-1}B_jF_{m-j}$.

⟨2⟩4. Allow either vertical orientation independently in each piece and concatenate pieces of spans at most seven. Different pieces occupy successive disjoint column slabs up to their common joining vertex. Their cuts, including the final exit, are exactly the singly crossed vertical lines and hence recover the ordered pieces. The two orientations overlap only on a horizontal straight path, which belongs to the primitive class only at span one. The total weight of one piece is consequently $2\sum_{m=1}^7 B_m-z$. Exact rational elimination gives a value above 1.000114. The sum over all numbers of concatenated pieces diverges at $z=1/2.544$, so the exponential growth rate of all square-lattice self-avoiding walks is at least 2.544. In particular any spatial susceptibility using a constant edge weight $\alpha$ diverges if $2.544\alpha>1$.

⟨2⟩5. The script `rank14.py` combines this count with $N=2048$, the exact rational sum $S_N$ and lower right-endpoint sums for $K_0$ on $[0,10]$ of mesh $1/4000$. The lower bounds for $2.544\alpha$ in table order are 1.988883, 1.649855, 1.353222, 1.152162 and 1.007798. At 10.1 the bound is 1.001636. With any fixed multiplier at least 2.683138 the product is at least 1.000588 at 11.02. The full bridge and rank calculation took 107.3 seconds. Thus optimizing the walk count alone cannot remove the centered-pivot obstruction at any of the five points. This conclusion concerns the single-edge scalar signed criterion.

## 4. Escape from signed column substitution

**Statement.** In \(J\)-units let \(w=\sigma/J\). The lower endpoints of the escape column in §1 hold without any assumption about the central spectral type.

⟨1⟩1. **One column at a time.** From each \(i\in B_{10}\) choose a direction realizing its nearest exterior side (fix any deterministic tie rule pointing outward). Call its distance \(j=11-|i|_\infty\). Write the eigenvalue equation on the next column as
\(\phi_0=(wV_1-E-A_y)\phi_1-\phi_2\), with transverse adjacency \(A_y\). The subscript now counts columns from \(i\). Iterating on the coefficient of the nearest remaining column gives
\[
 \phi(i)=\langle b_j,\phi_j\rangle-\langle b_{j-1},\phi_{j+1}\rangle,\qquad
 b_{-1}=0,\quad b_0=\delta_{i_\perp},\quad
 b_n=(wV_n-E-A_y)b_{n-1}-b_{n-2}.
\]
This follows by substituting the equation once in the term with \(b_{n-1}\) and moving the real symmetric column matrix onto that vector. Both final columns are exterior. Thus, for every eigenvector,
\(\|\chi_{B_{10}}\phi\|^2\le Z(E)\|\chi_{B_{10}^c}\phi\|^2\),
where \(Z\) sums \(\|b_j\|^2+\|b_{j-1}\|^2\) over starting sites. Every random entry in \(Z(E)\) lies strictly beyond its starting site along a direction away from the origin. In particular \(Z(E)\) is independent of \(v_o\) at fixed \(E\). Overlap between cones from different starting sites does not affect the sum.

⟨1⟩2. **Exact second moments.** Let \(B_{-1}=0,B_0=1,\ B_n=(-E-A_y)B_{n-1}-B_{n-2}\), and \(F_n(E)=\|B_n\delta_0\|^2\). Variation of the preceding recurrence gives
\(b_n=B_n b_0+\sum_{a=1}^n B_{n-a}wV_a b_{a-1}\).
Different noise terms have mean-zero inner product by conditioning on the last random column. Within one such column, different sites have zero covariance and variance one. The squared mean norm of its \(a\)-term is \(w^2F_{n-a}(E)\mathbb E\|b_{a-1}\|^2\) by transverse translation invariance. Consequently
\[
 L_n=F_n+w^2\sum_{k=0}^{n-1}F_k L_{n-1-k},\qquad
 \mathbb EZ(E)=\sum_{r=0}^{10}n_r(L_{11-r}+L_{10-r}),\quad n_0=1,\ n_r=8r\ (r>0).
 \tag{3}
\]
To upper-bound \(F_n\) at \(|E|\le b\), remove the overall sign \((-1)^n\), and take the Laurent coefficients of the time-generating function
\[
 \big[(1-zt)(1-t/z)-Et\big]^{-1}.
\]
The term \(E^k t^k(1-zt)^{-k-1}(1-t/z)^{-k-1}\) gives coefficients \(\binom{a+k}{k}\binom{c+k}{k}E^k\) at \(n=k+a+c\), displacement \(a-c\). Replacing \(E\) by \(b\) therefore bounds every modulus. The sum of the squares of the resulting coefficients is exactly \(F_n(b)\). All operations in (3) at rational \(b,w\) are rational.

⟨1⟩3. **A density lower bound.** In a finite square, delete the root and integrate its potential. The diagonal resolvent Schur identity, or the real-energy change of variables in §5 below, gives the expected root density
\[
 N'(E)=\mathbb E\,\rho_w(E+S_o(E)),\qquad
 S_o(E)=\langle n,(H^o-E)^{-1}n\rangle,\qquad n=\mathbf1_{x\sim o}
\]
with \(\rho_w(a)=M e^{-a^2/(2w^2)}/w\). Decompose the four neighbour potentials into their common mean \(Z\sim N(0,w^2/4)\) and centered contrasts. Independence follows from zero covariance of the Gaussian linear forms. Conditional on the contrasts and the other sites, the compression of the cavity Green function to the four sites is \((Z I-D)^{-1}\) with a real symmetric \(D\) by Schur complementation (exceptional fixed-energy poles have probability zero). As a function of \(Z\), \(S_o\) is a sum of simple fractions with residues of one sign and total modulus four.

⟨2⟩1. For a finite positive measure with distinct poles \(t_i\) and weights \(a_i>0\), the sets where \(\sum_i a_i/(t_i-x)>s\) and where it is below \(-s\) each have length \(\sum_i a_i/s\), for \(s>0\). The function increases between poles. Its \(+s\) crossings interlace them, ending at each pole from the left. Comparing the second-highest coefficients after multiplying the equation by \(\prod_i(t_i-x)\) gives the difference between the sum of poles and the sum of crossings as \(\sum_i a_i/s\). Replacing \(x,t_i\) by \(-x,-t_i\) gives the negative excursion. Zero residues are omitted. This proves the one-sided Boole identity used again below.

⟨2⟩2. The exceptional set \(|S_o|>a\) has length \(8/a\). Of sets with this length the centered interval has the greatest Gaussian probability, by integration of the centered superlevel intervals of the density. Thus \(|S_o|\) is stochastically bounded above by \(8/(w|G|)\) for \(G\sim N(0,1)\). For \(|E|\le b\) the density is bounded below by
\[
 D_w(b)=\mathbb E\,\rho_w\big(b+8/(w|G|)\big).
\]
The same interval-mass bound passes from increasing squares to the infinite lattice by strong resolvent convergence on the finitely supported core and atomless deterministic endpoints from one-site averaging. The argument conditions on the full adjoining lattice and its random self-energy.

⟨1⟩4. **From band mass to escape.** Let \(I\) be an energy bin or two reflected bins, let \(m_I=\mathcal N(I)\), and let \(Z_b\) denote the upper bound in (3) on that set. On an atom, apply step 1 to the normalized root projection \(P_{\{E\}}\delta_o/\|P_{\{E\}}\delta_o\|\). It gives exterior fraction at least \(1/(1+Z(E))\). All continuous root mass escapes in the Cesàro mean since the observation projection has finite rank (apply the scalar Cesàro identity to each of its entries). Hence the contribution to escape is at least the integral of \(1/(1+Z(E))\) against the joint disorder/root-spectral measure on \(I\). By Cauchy–Schwarz this is at least
\[
 \frac{m_I^2}{m_I+\mathbb E\int_I Z(E)\,d\mu_o(E)}
 \ \ge\ \frac{m_I^2}{m_I+|I|(M/w) Z_b}.
 \tag{4}
\]
The second inequality uses conditional root spectral averaging for the **fixed nonnegative function** \(Z(E)\) after conditioning on all sites except \(o\). Truncation permits unbounded coefficients. This avoids replacing random energy-dependent transfer norms by their supremum over the sample. The rational function on the right increases with \(m_I\).

⟨1⟩5. **Certificate and limitation.** Use paired bins \((\pm)\,[(j-1)/20,j/20]\), \(1\le j\le60\), so \(|I|=1/10\). Lower-bound \(D_w(j/20)\) on \(|G|\)-bins of length \(1/32\) up to 5 using the density at the right and the transfer factor at the left. Omit the first bin and the far tail. Insert \(|I|D_w\) in (4) and sum. The exact column recursion and interval sums give the reported floors. For this method \(F_n(0)=n+1\) from the generating function, and \(L_n(0)\) has generating function \(1/[1-(2+w^2)t+t^2]\) by (3). Every \(Z_b\) includes \(L_{11}(0)+L_{10}(0)\) from the central site alone. Since \(m_I\le |I|M/w\), (4)'s right hand side is at most \(m_I/[1+L_{11}(0)+L_{10}(0)]\). Summing over any disjoint bins gives a method ceiling below \(3.232\cdot10^{-10}\) at the benchmark, even with exact band masses. This explains the size of the new floor.

## 5. Spectral tails, return, and retention at every time

**Statement.** The lower return, lower plateau retention and lower instantaneous retention in §1 follow by finite sums over energy. The argument applies on large finite open squares, then on the lattice. Work in \(\sigma\)-units and write \(u=h\mathbf1_{x\sim o}\), \(\boldsymbol w=(\widetilde H^o-E)^{-1}u\), \(S_o=\langle u,\boldsymbol w\rangle\), \(\zeta=E+S_o\).

⟨1⟩1. **Which energy measure is integrated.** Away from cavity poles, an eigenvalue at energy \(E\) occurs for root potential \(v_o=\zeta(E)\), with normalized eigenvector \((1,\boldsymbol w)/\sqrt{1+\|\boldsymbol w\|^2}\). The derivative \(d\zeta/dE=1+\|\boldsymbol w\|^2\) cancels the root weight \(p_E=1/(1+\|\boldsymbol w\|^2)\). Each increasing branch is counted once in integrating \(v_o\). Modes orthogonal to the root have zero root mass. Finite iid continuous disorder gives simple spectrum almost surely (the discriminant is a nonzero polynomial, as seen at large distinct diagonal entries). Thus the root mass integrates as \(\rho(\zeta)dE\). Return integrates as \(\rho(\zeta)p_E\,dE\). For plateau retention the landing fraction is at least \(1/(1+\|\boldsymbol w_{\rm out}\|^2)\), since the inside includes the component one at the root.

⟨1⟩2. **An instantaneous inequality.** For a normalized band eigenvector \(\psi_E\) as in step 1 and any time, \(|\langle\psi_E,U_t\delta_o\rangle|=\sqrt{p_E}\). The exterior part of this inner product has modulus at most \(\sqrt{p_E}\|\boldsymbol w_{\rm out}\|\). Bessel's inequality for the orthonormal family tested against \(\chi_{B_{10}}U_t\delta_o\) therefore gives
\[
 \|\chi_{B_{10}}U_t\delta_o\|^2\ge
 \sum_{E\ \mathrm{selected}} p_E(1-\|\boldsymbol w_{\rm out}\|)_+^2 .
 \tag{5}
\]
The selected eigenvalues may cover both tails or any subset. This uses exactly the phase-invariant modulus on an eigenstate. No Cesàro averaging or purity assertion for central energies is used.

⟨1⟩3. **Cost of a large self-energy in a slice.** Let \(I=[e,K]\), \(E\in I\), \(\Delta=K-e\), and \(\mu_u(B)=\langle u,\mathbf1_B(\widetilde H^o)u\rangle\), of total mass \(4h^2\). Write \(V(b)\) for an upper bound on \(\mathbb E\mu_u((b,\infty))\). If \(S_o>a\), the part from eigenvalues above \(e\) alone must exceed \(a\). By the one-sided Boole identity the expected exceptional length is at most \(V(e)/a\). For \(b<e\), the part from energies at or below \(b\) is at least \(-4h^2/(e-b)\). The event \(S_o<-2e-a\) therefore costs at most \(V(b)/(2e+a-4h^2/(e-b))\) when the denominator is positive. Consequently a set of joint Lebesgue/disorder measure at least
\[
 G=\Delta -V(e)/a-
       \min_{b<e}\frac{V(b)}{2e+a-4h^2/(e-b)}
 \tag{6}
\]
(with the minimum over the tested positive-denominator choices) satisfies \(|\zeta|\le K+a\). On that set use \(\rho(\zeta)\ge\rho(K+a)\). This estimates the side of the cavity pole that can move the root potential farther into the tail.

⟨1⟩4. **Cavity spectral masses from local moments.** On every square whose boundary is farther than ten from \(o\), compute \(\mu_j=\mathbb E\|(\widetilde H^o)^ju\|^2,\ 0\le j\le9\), exactly. The basis states are a landing and a product of probabilists' Hermite polynomials \(\prod_v\mathrm{He}_{k_v}(v_v)\). Their squared norms are \(\prod_v k_v!\) by Gaussian orthogonality. Hopping changes the landing by a unit step, excluding \(o\), with multiplier \(-h\). Multiplication at the landing uses \(v\mathrm{He}_k=\mathrm{He}_{k+1}+k\mathrm{He}_{k-1}\). This computes the entire second moment by squaring integer coefficients after scaling. Potential sign reversal and checkerboard conjugation preserve the expected spectral law reflected about zero. The four starting neighbours have common checkerboard sign. For any polynomial \(p\) with \(p(x)\ge1\) for \(x\ge b^2,\ b>0\), one may thus take \(V(b)=\tfrac12\sum_{ij}p_i p_j\mu_{i+j}\).

⟨2⟩1. For degrees 0 through 4 solve the positive Gram system with matrix \((\mu_{i+j})\) and right hand side \(((b^2)^i)\), then normalize to \(p(b^2)=1\). Positivity is strict since arbitrarily high distinct potential values at a neighbour occur with positive probability, or directly from the highest Hermite degree in the last nonzero power of the polynomial acting on \(u\). A candidate is admitted only if the translated coefficients at \(b^2\) are nonnegative, so \(p(x)\ge1\) throughout the unbounded tail. The minimum of the accepted squared norms gives \(V(b)\). Rational matrix inversion and sign tests suffice.

⟨1⟩5. **Fractional moments with the origin removed.** For an energy slice with \(\mathcal Q=4 h^s/k<1\), use the row estimate of `h-bands` (a), proof of the cavity comparison, with a certified lower tilted moment \(k\) at the left endpoint. The inequality for \(\mathbb E|w_x|^s\) has coefficient \(\mathcal Q/4\) for each neighbour of \(x\) in the cavity, and source \(\mathcal Q/4\) at each neighbour of \(o\). This follows by conditioning the fractional-power row equation on the single site and applying the tilted ratio to its single pole. Iteration sums ordinary walks from \(o\) which do not revisit \(o\). It holds at positive height with a vanishing geometric remainder on each finite volume; Fatou at zero height gives the stated real-energy bound.

⟨2⟩1. Let \(D_0\) be the unrestricted weighted walk sum from \(o\) back to \(o\). For each different endpoint, splitting unrestricted walks at the last visit to \(o\) divides their generating function by \(D_0\) to give the killed sum. Summing all endpoints including \(o\), then removing the trivial path, gives \(1/[(1-\mathcal Q)D_0]-1\). For one coordinate, the unrestricted displacement generating function is \(1/[1-\mathcal Q(2+x+x^{-1})/4]\), whose coefficients are \(t^{|j|}/v\), \(v=\sqrt{1-\mathcal Q}, t=(1-v)/(1+v)\) (substitute in the three-term recurrence). The four exterior half-planes thus cost at most \(4t^{11}/[v(1-t)D_0]\). Finite square boundaries only remove walks. In both denominators substitute the lower bound \(D_*=\sum_{j=0}^{30}\binom{2j}{j}^2(\mathcal Q/4)^{2j}\). The two rotated coordinates \(x+y,x-y\) make independently chosen sign steps, giving the squared binomial count.

⟨2⟩2. Denote the two bounds just obtained by \(D_{\rm all},D_{\rm out}\). They bound the means of \(\|\boldsymbol w\|^s,\|\boldsymbol w_{\rm out}\|^s\) since the \(s\)-power of each Euclidean norm is at most the sum of entrywise \(s\)-powers. This bound holds uniformly on the slice.

⟨1⟩6. **Turning length into populations.** Set \(p=2/s>1,\ c=(p-1)^{1/p}\). The decreasing convex minorant of \(1/(1+y^p)\) used here is that function on \([c,\infty)\) and \(1-[(p-1)/p]y/c\) below \(c\). The derivative agrees at \(c\). On \([0,c]\) the claim follows by maximizing \(y^{p-1}/(1+y^p)\) at \(c\). The second derivative is nonnegative once \((p+1)y^p\ge p-1\). Call the minorant \(l_p\). On the good set from (6), the average \(s\)-power of the norm is at most \(\Delta D/G\). Jensen and positivity give the single-slice lower population
\[
 \rho(K+a)G\, l_p(\Delta D/G), \qquad G>0, \tag{7}
\]
for return or retention with the corresponding \(D\). Using the actual good measure instead of \(G\) could only increase this lower bound, by monotonicity and nonnegativity. For (5), remove \(\|\boldsymbol w_{\rm out}\|>z\) by Markov to get \(\rho(K+a)(G-\Delta D_{\rm out}/z^s)_+(1-z)^2,\ 0<z<1\). Reflection doubles all three bounds for a pair of slices. Plateau estimates pass to the lattice by the energy-restricted finite-volume comparison (17) of `s-energy` in the form `h-bands` (a), at deterministic endpoints and strictly contracting \(\mathcal Q\). Instantaneous (5) passes for each fixed time by strong convergence of the dynamics, since its right-hand lower bound is independent of time and volume. This gives the stated bound on the supremum of the *averaged* escape.

⟨1⟩7. **Certification of tilted moments.** Use \(s=1-1/m,\ m=5,8,12\), and \(e=i/20,\ i=30,34,\ldots,138\). As in `h-bands`, a lower bound for the ratio of \(\int (e-v)_+^s|v-a|^{-s}\rho(v)\,dv\) to \(\int |v-a|^{-s}\rho(v)\,dv\) uniform in real \(a\) applies also to complex shifts by the positive-mixture identity there. For \(|a|\le16\), translate \(v=a+y\). Interval-sum \(|y|\le24\) in bins of width \(1/40\), integrating \(|y|^{-s}\) by its signed primitive. For each shift bin the possible \(v\)-interval is two bins wide. Use the smallest positive numerator factor, smallest density, and lower primitive difference for the numerator. Use the largest density and upper primitive difference for the denominator. The omitted numerator is nonnegative. The omitted denominator is at most \(2^{(1-s)/2}c_s e^{-16}\), since \(|v|>8\) permits replacing the standard density by the doubled-variance density times \(\sqrt2e^{-16}\) and its maximal convolution is \(2^{-s/2}c_s\).

⟨2⟩1. For \(|a|>16\) multiply both integrals by \(|a|^s\). On the bins of \(|v|\le8\) use \((1\pm \sup|v|/16)^{-s}\) in the appropriate direction. For the omitted denominator use \(|a|^s\le|v-a|^s+|v|^s\) and \(|v|^s\rho_{\sqrt2}(v)\le4\rho_2(v)\) as in `h-bands`. The cost is at most \(\sqrt2 e^{-16}(1+4\,2^{-s}c_s)\). All 84 ratios are rounded down to thousandths. `bands14.py` outward-rounds one-variable functions to \(10^{-8}\), multiplies positive integer factors with certified 64-bit bounds, and evaluates the remaining ratios using arbitrary-size integers or intervals. These rows supplement the old certified rows at 3.46 and 4 for \(w=2.309\), at 2.54 and 3 for \(w\ge4\), and at 2.10 and 2.5 for \(w\ge6\). Increasing disorder decreases the row factor for a fixed \(k,s\).

⟨2⟩2. In (6) use \(b=e-j/20,\ j=2,4,\dots,20\) where positive, and \(a=1/50,\dots,20/50\). In (5) use \(z=1/20,\dots,19/20\). Slice endpoints lie on the \(1/20\) grid from 1.5 to 7, with lengths \(2,5,10,20\) grid steps. Select one strictly admissible moment row for each slice. Maximizing over the allowed \(a,z\) and over disjoint slices is a finite lower-bound computation. Specifically at each left endpoint the best total up to it can be propagated unchanged to the next grid point or increased by one interval's bound and propagated to its right endpoint. Initialization at zero permits skipping intervals. Upper and lower interval endpoints remain enclosures under these sums. Arbitrary selection between nearly tied candidates still yields a valid candidate lower bound. Reflection is counted once. The raw integer results in units \(10^{-12}\) appear in `boole14.out`.

⟨1⟩8. **Stronger benchmark return from a matrix excursion bound.** Split the cavity response at an auxiliary energy \(b<e\), writing \(\boldsymbol w=G_{\le b}u+G_{>b}u\), where \(G_I=\mathbf1_I(\widetilde H^o)(\widetilde H^o-E)^{-1}\). Use a near projection \(\chi\) onto \(B_r\setminus\{o\}\) and put \(n_r=(2r+1)^2-1\). This radius is freely chosen for **return** and may exceed 10.

⟨2⟩1. For a finite Hermitian \(H_c\) and a rectangular matrix \(B\), the integrated number of eigenvalues of \(B^*(H_c-E)^{-1}B\) above \(k>0\) equals \({\rm Tr}(B^*B)/k\). Compute the negative inertia of the block matrix with diagonal blocks \(H_c-E,kI\) and off-diagonal \(B,B^*\) in both Schur orders. The eigenvalue count in question equals \(n_-(H_c-BB^*/k-E)-n_-(H_c-E)\). Integration over the line telescopes to the trace difference. Applying the same argument with \(-H_c,-E\) gives the equal integral below \(-k\). These identities are samplewise, with the finitely many poles omitted.

⟨2⟩2. Take \(H_c=\widetilde H^o,\ P=\mathbf1_{(b,\infty)}(H_c)\), and let \(B\) have column blocks \(\beta P u,\ \beta^{-1}P\chi\) (use a basis of the near projection in the second block). The off-diagonal norm of its compressed resolvent is \(\|\chi G_{>b}u\|\). If this exceeds \(k\), the full norm exceeds \(k\), detected by one of the two eigenvalue counts from the previous step. The expected exceptional energy length is consequently at most
\[
 {2\over k}\{\beta^2 V(b)+\beta^{-2}\mathbb E{\rm Tr}(\chi P\chi)\}
 \ \le\ {4\over k}\sqrt{V(b)\,n_r V_{\rm site}(b)}
\]
when \(\beta\) is chosen to balance the two upper bounds. Here \(V_{\rm site}(b)=\tfrac12\min_{0\le j\le9}\mathbb E\|\widetilde H^j\delta_o\|^2/b^{2j}\). To justify this **full-lattice** upper bound on a cavity diagonal tail, expand an expected even diagonal moment as a sum of closed lattice walks with stays. Closed walks make an even number of hops, so their hopping sign is positive. Each Gaussian product moment is zero or nonnegative. Deletion suppresses terms. Spectral sign symmetry also holds at every individual site on the depleted graph. Markov's inequality then gives the claimed factor \(1/2\). The moment rule in step 4 computes every numerator exactly.

⟨2⟩3. On the lower spectral band the expected squared norm of \(G_{\le b}u\) is bounded by the following uniform number, for \(20b\) a positive integer:
\[
 U_b={4h^2\over e^2}
   +\sum_{j=0}^{20b-1}V(j/20)
        \left[(e-(j+1)/20)^{-2}-(e-j/20)^{-2}\right].
\]
Indeed \((E-\lambda)^{-2}\le e^{-2}\) below zero. Above zero and below \(b\), bound the increase over each grid cell by that displayed difference, charging it to all spectral mass above the left endpoint. At zero use half the total expected mass as the upper tail bound by symmetry.

⟨2⟩4. In (6) also discard \(\|\chi G_{>b}u\|>k\) by the matrix bound and \(\|(1-\chi)\boldsymbol w\|>z\) by the killed-walk comparison with \(r+1\) in place of 11. Here \(1-\chi\) is taken on the cavity space. Write \(G'>0\) for the remaining lower length. On the surviving set the mean of \(\|\boldsymbol w\|^2\) is at most \((k+\sqrt{\Delta U_b/G'})^2+z^2\), by the triangle inequality in the near space and Cauchy–Schwarz in the joint measure. Jensen for \(1/(1+x)\) gives the paired-band return lower bound
\[
 2\rho(K+a)G'\big/[1+(k+\sqrt{\Delta U_b/G'})^2+z^2].
\]
The script selects the disjoint bins, the positive self-energy allowance, the lower-energy cutoff used in (6), the moment row, \(b,r,k,z\), then re-evaluates the complete selection by interval arithmetic. The first chosen benchmark slice is \([3.70,3.95]\) with \(m=8,\ k_{\rm tilt}=2.005,\ a=.04\), lower cutoff \(3.50\) in (6), \(b=3.60,\ r=12,\ k=2.5,\ z=13/8\). The log and frozen matrix witness list every selected slice. The check verifies the moment row at its left endpoint, disjointness and the full interval-arithmetic population sum. The resulting benchmark lower endpoint is .000011643517. The scalar return bound (7) is larger at the other four disorders. This computation uses the matrix identity only on finite squares. Their energy-restricted populations have the limit justified in step 6.

## 6. Return from above and a mass obstruction

**Statement.** A larger commutator class gives the five return upper endpoints in §1. The energy range used at the benchmark has total mass below .01.

⟨1⟩1. **Trial principle in \(J\)-units.** By `h-return-upper`, its Hilbert–Schmidt mean-ergodic projection formula, every finite-support sample-dependent matrix \(B\) gives
\(\Pi_{oo}\le\mathbb E\||o\rangle\langle o|-[H/J,B]\|_{\rm HS}^2\).
A commutator is orthogonal to the invariant operators. All trial rows and columns are finite polynomials of finitely many variables and hence lie in the needed sample domain.

⟨1⟩2. **Integer witnesses.** A trial atom is a matrix unit times a product of Hermite polynomials. Sum its eight square symmetries and antisymmetrize in the two matrix indices, normalizing the integer coefficients by the first nonzero coefficient as in the original witness. Commuting with the hopping moves the row with a minus sign or the column with a plus sign. The diagonal commutator multiplies the Hermite product by \(w(v_i-v_j)\) using the recurrence in §5.4. Thus the residual is a finite dictionary of integer coefficients after clearing the denominator of \(w\) and the trial denominator \(10^{14}\). Squaring and summing with weights \(\prod k_v!\), including hops leaving the support, gives an exact upper bound. Independent fitting coefficients are supplied for all five disorders on the frozen benchmark basis.

⟨1⟩3. **Scaling of the class.** For a nested set of \(n\) trial columns the infimum of the residual is nonincreasing by inclusion. Adding independent columns projects out their components in the residual after they have been orthogonalized against the previous class. The projection principle gives monotonicity but requires a separate estimate for a convergence rate. The previous 355-term witness gave .49032736. The new 3,059-term witness gives .43920983. Its construction appended up to 160 orbit representatives per round, selected by their weighted residual gradients, then refit all coefficients before rounding. The last witness is frozen, and verifying it requires only the residual, without solving any normal equations.

⟨1⟩4. **Mass obstruction.** In \(\sigma\)-units take \(b=3.46^2\) and \(p(x)=[(x-1.35)/(b-1.35)]^3\). On \(x\ge b\), \(p(x)^2\ge1\). Everywhere it is nonnegative. Apply it to \(x=\widetilde H^2\) and evaluate \(\mathbb E\langle o,p(\widetilde H^2)^2o\rangle\) with the full-lattice Hermite recurrence in §5.4 starting at \(\delta_o\). The rational result is at most .00979720. This limits the contribution of the entire two-tail sector to the plateau retention or return, because each landing probability there is bounded in total by its source spectral mass. The obstruction does not constrain the mass in a lower, newly localized band.

## 7. Finite-time enclosures

**Statement.** For \(z=J|t|\) the lower endpoint
\[
 2\left({z^{11}\over11!}\right)^2
 \big[\,2-w^2z^2/13-\exp(z^2/12)\,\big]_+^2 \tag{8}
\]
and the least applicable upper endpoint below enclose \(P_{10}(t)\). The endpoints need no lattice-size or disorder cutoff.

| Range \(0\le z\le\) | Benchmark upper endpoint |
|---:|---:|
|1|2.28e−15|
|2|6.92711118e−9|
|3|.00002956604256144|
|4|.003847895|
|4.20|.008297331|
|4.25|.009992392|
|4.30|.011965590|
|4.44|.019453561|
|4.50|.023781398|
|5|.104198642|
|5.5|.331623688|
|6|.451190|
|7|.601671|
|8|.775304|
|9|.972088|
|all times|.999944565749|

All rows through 5.5 also hold at the other four disorders. For them the Gaussian current calculation gives the following additional upper bounds, to be intersected with §1.

| \(w\) | \(z\le6\) | \(z\le7\) | \(z\le8\) | \(z\le9\) | \(z\le10\) | \(z\le11\) | \(z\le12\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
|4|.324776|.433979|.559983|.702787|.862392|1|1|
|6|.273603|.366343|.473351|.594626|.730169|.879980|1|
|8|.252064|.337906|.436955|.549210|.674672|.813340|.965215|
|10|.241671|.324211|.419450|.527388|.648024|.781358|.927391|

⟨1⟩1. **Lower endpoint.** Use the two disjoint landing columns of `h-floor`, straight-column part of the proof. In \(J\)-units the norm of the straight averaged itinerary projected on the clean vertical evolution is at least \(z^d/d!\,[1-w^2z^2/(d+2)]\) in its aligned real component. This is the centered vertical second-moment bound and the Dirichlet second moment of the \(d+1\) dwell fractions from that proof. All longer itineraries have total norm at most \((z^d/d!)[\exp(z^2/(d+1))-1]\), by summing horizontal words. Subtract, take the positive part before squaring, apply Jensen, and add the two columns. This gives (8) directly for the instantaneous population before passing to any plateau bound.

⟨2⟩1. **Observing farther columns.** Either landing column $x_1=\pm d$ is exterior for every integer $d\ge11$, so the preceding proof applies with 11 replaced by any such $d$. A sharper straight-path estimate retains the Gaussian attenuation for a column without vertical hops. For vertical dwell time $u$, let $V(u)$ be the averaged one-column propagator and $V_0(u)$ its clean counterpart. A vertical word with $l$ hops and occupation times $t_y$ at its sites has Gaussian phase average $\exp[-w^2\sum_y t_y^2/2]$. It lies between $e^{-w^2u^2/2}$ and 1. At $l=0$ it equals the lower endpoint. Bounded vertical hopping has an absolutely norm-convergent interaction expansion around the diagonal. Each of the $2^l$ words is a shift times an averaged diagonal factor, and its time simplex has volume $u^l/l!$. Summing their differences gives
\[
 \|V(u)-e^{-w^2u^2/2} V_0(u)\|\le \tfrac12 w^2u^2(e^{2u}-1).
\]
The straight horizontal itinerary visits $d+1$ independent columns. After averaging, telescope their product of contractions against the product of the Gaussian-damped clean evolutions. The errors add. For the uniform time simplex with $\sum_{j=0}^d u_j=z$, direct integration gives $\mathbb E u_j^p=z^p p!d!/(d+p)!$. Jensen bounds the mean clean coefficient below by $e^{-X}$, with $X=w^2z^2/(d+2)$. The summed error at order $l\ge1$ is at most $X\binom{l+2}{2}(2z/(d+3))^l$, by the same moment formula. Thus with $v=2z/(d+3)<1$, a lower bound for the aligned straight coefficient is
\[
 B_d=\max\{1-X,\ e^{-X}-X[(1-v)^{-3}-1]\}.
\]
At $v\ge1$ use $B_d=1-X$ alone. The bound on longer horizontal itineraries from step 1 now gives $2(z^d/d!)^2[B_d+1-e^{z^2/(d+1)}]_+^2$. The positive part tends to one as $d\to\infty$ at fixed $z>0$, so a nonzero endpoint is available at *every* such time. The script `far14.py` tests thirteen consecutive distances starting with an interval-verified positive bracket. At the benchmark its lower bounds at $z=4.25,5,8,16$ are respectively $10^{-220},10^{-306},10^{-813},10^{-3537}$, using $d=109,145,337,1218$. The five-disorder check took 2.9 seconds.

⟨1⟩2. **Coordinate shells.** For one coordinate aggregate the amplitudes into orthogonal subspaces \(j=0,1,\ldots,10,11\) labeled by \(\min(|x_1|,11)\). Write \(a_j\) for the nonnegative norm in shell \(j\). Across successive shells the hopping block has norm \(c_1=\sqrt2,\ c_j=1\ (2\le j\le11)\) in \(J\)-units. The central column copies into two columns. At later interfaces the two copies have disjoint domains and ranges. Within-shell dynamics cancels in the derivative of each shell mass. The absolute probability current across an edge is bounded by \(2c_j a_{j-1}a_j\) by Cauchy–Schwarz. These identities hold first on finite squares and then in the strong dynamics limit.

⟨2⟩1. A small-time bound with arbitrary time resolution uses \(v_j=(\sum_{k\ge j}a_k^2)^{1/2}\), \(v_0=1\). Its upper speed is at most \(c_j\sqrt{v_{j-1}^2-v_j^2}\), since \(a_j\le v_j\). At a zero use the norm derivative upper bound of the crossing source. On a time step of length \(\delta\) let \(b\) be an upper bound for \(v_{j-1}\) on the whole step. If \(v_j\) starts below \(a\le b\), comparison with the scalar flow gives the upper bound \(\min(b,a+\delta c_j\sqrt{b^2-a^2})\). Indeed the exact flow starting at \(a\) increases up to \(b\) with decreasing speed. Scalar order is preserved, including at the absorbing upper barrier. Propagate in increasing \(j\) using an already updated upstream bound. The maximum here controls the whole step. With \(\delta=1/20000\), integer ceilings at scale \(10^{30}\), initialization \(v_{j>0}=0\), and integer square roots rounded up, twice the terminal squared bound covers the square exterior by union over the two coordinates. This gives the first three rows.

⟨1⟩3. **A polynomial test that keeps all inter-shell currents.** Let \(g_j(s)\) be real diagonal observable weights in backward elapsed time \(s\in[0,T_*]\), starting at \(g_j(0)=\mathbf1_{j=11}\). A sufficient condition for the one-coordinate tail probability at time \(t_*\le T_*\) in \(J\)-units to be at most \(g_0(T_*)\) is positive semidefiniteness at every \(s\) of the real tridiagonal matrix with diagonal \(g'_j(s)\) and off-diagonal \(-c_j(g_j-g_{j-1})\). Indeed changing any subset of the off-diagonal signs is diagonal sign conjugation on a chain. Test the matrix with the vector of shell norms using the worst signs. This bounds the current term by \(\sum_j g'_j a_j^2\), so \(\sum_j g_j(t_*-t)a_j(t)^2\) is nonincreasing. Also each \(g'_j\ge0\), giving the bound through the whole horizon. Doubling accounts for the second coordinate.

⟨2⟩1. On \(N\) equal intervals use degree \(p=4\) Bernstein polynomials with integer control values divided by \(10^{11}\). Successive intervals share their endpoint. In cell \(k\) let \(g_l\) be the array of its \(l\)-th controls, \(0\le l\le p\), written here in actual units. Differentiating and elevating back to degree \(p\) gives derivative controls
\[
 {N\over T_*}\big[(p-l)(g_{l+1}-g_l)+l(g_l-g_{l-1})\big]
\]
with missing terms zero. The entire matrix is a convex combination of the \(p+1\) tridiagonal coefficient matrices. A common positive shift to each diagonal of these matrices throughout the cell can be integrated to an added scalar observable. It leaves every spatial difference unchanged and costs exactly the integral of the shift at the initial site.

⟨2⟩2. If \(T_*=a/b\) in lowest terms, multiply by \(a\,10^{11}\). The diagonal controls are integers. The squared off-diagonals become \(a^2 c_j^2\) times squared integer differences. For each cell find a positive integer \(\epsilon_k\) such that all leading principal minors of every shifted control matrix are positive. Starting with minor 1 and the first shifted diagonal, the recursion is \(D_j=(d_j+\epsilon_k)D_{j-1}-e_j^2D_{j-2}\), with \(e_j\) the off-diagonal. This is exact even at the \(\sqrt2\) interface. The total upward correction is \(\sum_k\epsilon_k/(Nb\,10^{11})\) before doubling. The stored arrays are the certificate. The floating-point optimization selecting them has no role in this test. The result at \(T_*=4.25\) uses \(N=100\), as does 4.44. The other polynomial rows in the table use \(N=80\).

⟨1⟩4. **Longer times using Gaussian current moments.** In the covariant trace-per-site Hilbert space, with norm squared \(\mathbb E\sum_x|B_{xo}|^2\), let \(L=[H/J,\cdot]\), self-adjoint as the generator of unitary conjugation. Use the horizontal current \(j=i[H/J,X_1]\), suppressing an irrelevant phase in the real coefficient computation. By `k-moment` (a), the instantaneous coordinate second moment is
\(\int z^2\operatorname{sinc}^2(z\omega/2)\,d\mu_j(\omega)\),
where \(\mu_j\) is the spectral measure of \(L\) at \(j\) (commuting left and right spectral multiplication gives the energy difference). For real \(x\),
\(\operatorname{sinc}^2x\le(1+x^2/3)^{-1}\).
For \(x^2\ge3/2\) use \(\sin^2x\le1\). Below this threshold use \(\sin^2x=(1-\cos2x)/2\le x^2-x^4/3+2x^6/45\) by the alternating cosine bound. Multiplication by \(1+x^2/3\) leaves terms after \(x^2\) equal to \(x^6(-1/15+2x^2/135)\le0\).

⟨2⟩1. Completing the square at each spectral value, or minimizing \(z^2\|j-Lb\|^2+12\|b\|^2\) over \(b\), majorizes \(\int z^2/(1+z^2\omega^2/12)\,d\mu_j\) by that objective at **any** trial. The minimizer by functional calculus is \(z^2L(12+z^2 L^2)^{-1}j\). Components orthogonal to the cyclic subspace only add squared norm. Coordinate rotation and Markov therefore give the square-escape envelope
\[
 P_{10}(t)\le {2\over121}\big[z^2\|j-Lb\|^2+12\|b\|^2\big]. \tag{9}
\]
Every coefficient of the displayed polynomial in \(z^2\) is nonnegative.

⟨2⟩2. In `corrector14.py`, a term specifies \(b_{xo}\) by a displacement and a Hermite monomial in sites relative to the source. Covariance determines all other columns. The left hop moves the displacement without changing the monomial. The right hop moves the displacement and translates every monomial site by the same step, with the opposite sign. Potential multiplication is \(w(v_x-v_o)\). This yields the exact trace norms as finite factorial-weighted sums, now with just one site index and with source entries \(+1,-1\) at the horizontal neighbours. The missing global phase multiplies both target and trial isometrically. Such polynomials lie in the generator domain because the sample operator times a site vector has finite support and Gaussian moments of all orders, on both left and right. More explicitly, on the kernel Hilbert space left and right multiplication have site-finite columns of finite graph norm on these vectors, so their commuting spectral calculus puts each trial in the difference domain. At \(w=2.309\), \(\|j-Lb\|^2\le.700320,\ \|b\|^2\le.173787\). The tabulated bounds use the full rational norms before rounding. For larger \(z\) intersect (9) with (5), which remains nontrivial at arbitrary time.

⟨1⟩5. **Obstruction for a potential-independent interval.** On the clean lattice the two axial evolutions factorize, so \(P_{10}=1-(\sum_{|n|\le10}J_n(2z)^2)^2\). The series for an axial amplitude follows by expanding \(\exp(iz(x+x^{-1}))\) in its Fourier coefficient, giving \(i^n\sum_{k\ge0}(-1)^kz^{2k+n}/(k!(k+n)!)\) for \(n\ge0\). Bound its absolute value by the modulus of the signed sum of the first 90 terms, plus the magnitude of the next term (ratios then below one). Exact rational sums give escape above .01357378 at \(z=4.4\), .07908677 at 5 and .76180424 at 8 (use non-strict lower endpoints if equality). At each nonzero target time another diagonal field, \(V_x=F_{\rm lin}(x_1+x_2)\) with \(F_{\rm lin}|t|=2\pi\), has zero escape. In its interaction picture the axial shifts acquire conjugate phases \(e^{\pm iF_{\rm lin}t}\), the shifts commute, and each integrated phase vanishes over the period. Thus no enclosure universal over all diagonal fields can have width .01 at 4.4, or .02 at 5. This limitation belongs to the shell method, which discarded the distribution, not to the Gaussian curve.

⟨1⟩6. **A positive lower endpoint at every fixed \(z>0\).** Let \(b(z)>0\) be any certified lower bound on the clean exterior norm. One explicit choice for all \(z\) is \(m=\max(11,\lceil2z^2\rceil)\) and \(b(z)=z^m/(2m!)\). Indeed, the clean norm on the entire single column \(x_1=m\) equals \(|J_m(2z)|\) because vertical propagation is unitary. Starting with \(z^m/m!\) the alternating series has ratio at most \(z^2/(m+1)<1/2\), so keeping the first two terms proves the claim. At the tabulated times the program instead uses the full clean square tail, by the signed Fourier sums of step 5 through term 150 with the next term added in modulus.

⟨2⟩1. Compare each of the two infinite-lattice evolutions (given field and clean field) to its open \(B_L\) evolution from \(o\). In the patch, the norm on one half-plane of distance \(j\) is at most \(z^j/j!\). To see this, compress the evolution to that half-plane and apply Duhamel to its crossing source, whose norm is at most the preceding half-plane norm. Iteration starts at one, and integrating \(s^{j-1}/(j-1)!\) proves the bound. The four sides of the patch boundary thus have combined norm at most \(2z^L/L!\). The cut from interior to exterior has norm at most \(\sqrt2\), since each outer site has one incident cut edge and each inner site at most two. A second Duhamel integral gives error \(2\sqrt2\, z^{L+1}/(L+1)!\) for each full-to-patch comparison.

⟨2⟩2. Write \(n=(2L+1)^2\) and \(b'=b(z)-4\sqrt2\,z^{L+1}/(L+1)!\). Choose \(L\ge11\) with \(b'>0\), for example \(L=\max(11,m,\lceil6z\rceil,\lceil\log_2(24/b(z))\rceil)\) for the all-\(z\) choice (use \(j!\ge(j/e)^j\) by integrating \(\log x\) and \(e<3\)). On the event \(\max_{x\in B_L}|v_x|\le a=b'n/[(n+2)zw]\), the two finite evolutions differ by at most \(zwa\) by Duhamel for the bounded diagonal difference. The true exterior norm is therefore at least \(b'-zwa\). The expectation yields the explicit Gaussian lower endpoint
\[
 [2aM e^{-a^2/2}]^n (b'-zwa)^2. \tag{10}
\]
This is an infinite-volume statement using only integration on a deterministic rectangle. Take the largest of (8), its farther-column version in step 1, and (10). At \(w=2.309\), the stronger clean-norm input and a finite search \(11\le L\le120\) give \(P_{10}(5/J)\ge10^{-1679}\), \(P_{10}(8/J)\ge10^{-3032}\) and \(P_{10}(16/J)\ge10^{-13452}\). The floor varies with time and tends to be tiny. It does not imply a positive time-uniform escape floor. The program also certifies the same fixed times for the four other disorders.

## 8. Checks and reproduction

All certificate scripts and witnesses are in [scratch14](scratch14/). The report-table check reads the saved logs and compares each endpoint as an exact rational. It takes under .1 s. The 132-update walk enumeration took 489.2 s, and the final pivot verification took 398.8 s. The interval evaluation extending the threshold in hopping took under one second. The five frozen return checks together took 41.5 s. Each frozen current witness took less than one second to verify. All new numerical endpoint claims come from integer, rational or outward interval arithmetic. The root trials and the time barriers can be checked without repeating their fits. Run the commands from that directory, with `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, and `PYTHONDONTWRITEBYTECODE=1`. Python 3, NumPy, SciPy and mpmath were used; Clarabel is optional for generating new time-barrier candidates. The proofs use the repository nodes and the named reports and reviews read locally. No external literature result is invoked in place of a certificate.

~~~sh
nice -n 10 g++ -O3 -std=c++17 walk14.cpp -o walk14
nice -n 10 ./walk14
nice -n 10 python3 pivot14.py 11250 333664 11 13 16384 2.683147 mean
nice -n 10 python3 threshold14.py
nice -n 10 python3 obstruction14.py
nice -n 10 python3 rank14.py
nice -n 10 python3 floor14.py
nice -n 10 python3 bands14.py
nice -n 10 python3 boole14.py
nice -n 10 python3 matrix14.py --check
nice -n 10 python3 dos14.py
nice -n 10 python3 front14.py
nice -n 10 python3 checks14.py
nice -n 10 python3 window14.py
nice -n 10 python3 far14.py
nice -n 10 python3 return14.py 2309 1000 --check
for w in 4 6 8 10; do nice -n 10 python3 return14.py "$w" 1 --check; done
for w in 2.309 4 6 8 10; do nice -n 10 python3 corrector14.py "$w" check; done
for t in 4 4.2 4.3 4.4 4.5 5 5.5; do nice -n 10 python3 barrier14.py "$t" 80 4 check; done
for t in 4.25 4.44; do nice -n 10 python3 barrier14.py "$t" 100 4 check; done
nice -n 10 python3 audit14.py
~~~

Elapsed wall times on the shared machine were 41.7 s for the one-step obstruction integral, 20.2 s for the escape-floor computation, 67.4 s for the 84 tilted-moment rows, 341.6 s for the five-disorder slice calculation (a repeat took 301.1 s and reproduced all 15 integers), 45.3 s for the near-space matrix calculation (32.3 s to check the frozen choices), 0.023 s for the density-of-states obstruction, 8.7 s for the shell-speed mesh, 5.2 s for the Gaussian rectangle calculation, and .7 s for the clean bounds and method ceiling. Each frozen polynomial time-barrier check took at most .05 s for the reported rows. The Gaussian integration here is over the model density with deterministic enclosures. There are no sampled estimates. The `Solved` objective in the optional conic fit log is a floating-point diagnostic. The following integer-check line is the certificate.

## 9. What failed and what is there instead

- The final positive pivot test accepted the reference disorder 11.25. At 11.235 with the same window and quadrature size, the adaptive loss verification failed its lower-bound comparison. This computational failure provides no necessity statement. Every fractional exponent fails the iterated centered pole test at the five requested disorders even with the true lattice walk growth rate. A joint-pivot or block test with other state information could evade it. The independent weak-tail recursion of `k-weak-tail` and the proposed `k-two-pivot` improvement were not used as localization inputs.
- The benchmark energy tails supply a quantitative localized population detectable at every time. Their total mass bounds the improvement any proof confined to those bands can deliver. The apparent gap between the variational return cap and the rigorous return floor is dominated by missing central-band information.
- Controlling squared outward transfer by its annealed second moment forces the ceiling in §4.5 on the floor obtainable through (4). A smaller typical transfer would require controlling the distribution of its inverse, or choosing the direction adaptively with certified dependence.
- The early-time uncertainty is already near the clean obstruction for proofs uniform over diagonal fields. The current trial retains the Gaussian law and extends the useful time range, though (9) eventually grows quadratically for the frozen trial.

## 10. What to do next

1. **Subjective odds 60%.** Improve the threshold by testing a transfer state that also remembers the previous effective link. A first finite test would be to bound its centered two-step kernel below and above at \(w=10\) before building a lattice path certificate.
2. **Subjective odds 35%.** Gain another order of magnitude on the return floor by computing joint local spectral masses in the matrix excursion bound. The present product of two independently upper-bounded traces loses the correlation between the near projection and the four source neighbours.
3. **Subjective odds 25%.** Reach width .02 at \(Jt=5\) by adding a Gaussian-dependent current observable to the shell barrier. A spatially diagonal barrier alone already fails there. I assign below 5% to reaching the full benchmark plateau width from only the tail estimates used in this report.
