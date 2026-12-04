# The plateau and the fixed-width Abel mass on the Gaussian square lattice

## 1. Summary

For the Gaussian square lattice, the proposed comparison at fixed \(h=J/\sigma\) is
\[
 \forall\varepsilon>0\ \exists\eta>0,\ d_0\ \forall d\ge d_0:\qquad
 Q_d(\infty)\le e^{\varepsilon d}Q_d^{\rm A}(\eta).                                  \tag{*}
\]
Here \(\ell=\log(1/h)\). The full fixed-disorder statement remains open.

1. **PROVED, with a tolerance depending on disorder.** Put \(x=\log\ell\ge10000\), \(m=\lfloor\ell/(1000x)\rfloor\), and \(b_*=4Mh\ell\). For every fixed such \(h\), (*) holds at width \(\eta=\tfrac12\exp(-10\ell^{3/2})\) for **every**
   \[
   \varepsilon>E(h):=\frac{20x}{m+2}+\frac{12x}{\ell}
                <\frac{20000x^2+12x}{\ell}.                                      \tag{1}
   \]
   The distance threshold is (10). Thus for any prescribed tolerance, \(\ell\ge\max\{e^{10000},(40024/\varepsilon)^2\}\) suffices. The two sides of the comparison have separate bounds (4), (8). Their rate errors relative to \(-\log b_*\) are respectively \(20x/(m+2)\) on the plateau upper-mass side and \(12x/\ell\) on the Abel lower-mass side. This improves the order of the width in REPORT12 (3). The improvement on the first side comes from controlling products along simple paths in the eliminated part of the box.
2. **PROVED.** Throughout \(0<h\le1/11.85\), (11) gives (*) with explicit width and distance for the coarser range \(\varepsilon>2\operatorname{arsinh}(\sqrt{1+4h^2}/(2h))-\theta_0/2\), where \(\theta_0\) is the certified confinement exponent in §5. For every time, the half-plane mass is at most \(4((2d-1)^{2/3}+1)^3 Q_d(\infty)\). In this range (*) for every tolerance is equivalent to reaching an \(e^{-\varepsilon d}\) fraction in an ordinary window of length linear in \(d\), with explicit conversions (12). The limiting inverse rate of ordinary windows, taking spatial envelopes first and then sending their time per step to infinity, equals the zero-width Abel rate at every disorder (§5, step 6).
3. **REFUTED for whole-spectrum isolation.** Uniformly in open squares of radius \(L\ge d\), for every fixed \(h,\eta>0\) the expected half-plane plateau carried by marks with *no other eigenvalue within* \(\eta\) decays faster than every spatial exponential. Bounds (13)–(14) quantify this. In every fixed compact energy band, crowding persists even after arbitrary changes to one diagonal per column, outside the explicitly bounded exceptional set in (13). This concerns separation from all levels, including levels with negligible endpoint weight.
4. **PROVED MODULO a compensated pole and zero estimate for full (*).** Equation (16) gives exact positive quadrature weights for the box Abel mass. The sufficient marked-law estimate is (17). Its random variable is a scalar sum of logarithms of distances from the mark to poles and numerator zeros of the real rational Green entry. It automatically cancels exactly decoupled levels. The proof gives a positive lower bound (16) that uses no assumption of isolated eigenvalues. The estimate (17) at arbitrarily small tolerance is open.
5. **CONJECTURE (60% subjective for \(0<h\le e^{-6}\)).** (*) holds at each fixed \(h\) for every positive tolerance. Neither equality nor strict inequality between the zero-width Abel rate and the upper plateau envelope at a single fixed disorder follows from (1). No square-lattice counterexample to (*) is obtained.

The proof labels refer to the arguments here, pending independent review.

## 2. Notation

We use the dictionary for \(\widetilde H=H/\sigma=\operatorname{diag}(v)-hA\), \(d=R+1\ge1\), and the half-plane \(x_1\ge d\). All spatial distances are in lattice steps. Open-square restrictions have superscript \(L\) for radius \(L\). The random onsite variables have density \(\rho(v)=M e^{-v^2/2}\).

| Local notation | Meaning |
|---|---|
| \(u=\sigma t,\ S=\sigma T\) | Dimensionless time and ordinary horizon |
| \(A_d(\eta),\ P_d^*\) | Short forms for \(Q_d^{\rm A}(\eta)=2\eta\int_0^\infty e^{-2\eta u}Q_d(u/\sigma)du\) and \(Q_d(\infty)\); \(P_R(t)\) keeps its dictionary meaning of square escape |
| \(x\) in §§3–4 | Scalar \(\log\ell\); landing sites elsewhere are denoted by \(y\) |
| \(C,\theta,H_*\) | Real-energy box constants in §3, distinct from the certificate exponent \(\theta_0\) |
| \(a,W,p,k_0,\zeta\) in §4 | Strip detuning, height, aspect parameter, shell index and resolvent width. The Abel width there is \(\zeta/2\) |
| \(B_j\) in §7 | A real logarithmic statistic, with multiplicities in both sums |
| \(\log^+v\) | \(\max(0,\log v)\) for \(v>0\) |

## 3. Upper bound on the actual plateau

**Statement.** For the parameters of (1), put
\[
 s=1-\ell^{-2},\quad C=4\ell^2,\quad \theta=-\log b_*-20x/(m+2),\quad
 H_*=4C(2m+3)^2e^{\theta(m+1)}.                                                     \tag{2}
\]
Uniformly on finite open squares, and on the lattice,
\[
 P_d^*\le [2+8M h^s H_*e^\theta(4h+\sqrt{2\theta d})] e^{-\theta d}
       \le C_+(1+\sqrt d)e^{-\theta d},\quad
 C_+=2+8M h^s H_*e^\theta(4h+\sqrt{2\theta}).                                       \tag{4}
\]

⟨1⟩1. **The exceptional set is defined using products.** Fix a real energy \(E\) and intersect a radius-\(m\) square about a site with any deterministic induced subgraph. At a boundary landing reachable in exactly \(m\) steps, there is just one such path, a straight segment. Call the sites of the box off that segment the sea. For every simple nearest-neighbour sequence \(i_1,\ldots,i_n\) of sea sites require
\[
 \prod_{j=1}^n |v_{i_j}-E|^{-1}\le e^{\ell/8}1024^n .                                \tag{3}
\]
If \(N\le(2m+1)^2\) is the number of sites, the failure probability is at most \(N e^{-\ell/16}\). Indeed the one-site half moment is at most 2. Its maximum over real shifts is at zero by integrating symmetric intervals against the decreasing Gaussian, and the centered value is given in `b-inputs` (c). The square root of the product has expectation at most \(2^n\) by independence. Sum Markov's bound over at most \(N4^{n-1}\) sequences of length \(n\ge1\), using \(\sqrt{1024}=32\). This event depends only on the sea at the given energy. We never discard a bad sample for all energies at once.

⟨1⟩2. **The sea Schur correction obeys a relative bound for the whole block.** On (3) the minimum detuning is at least \(e^{-\ell/8}/1024\). In every depleted sea, write its operator minus \(E\) as \(D-hA'\), \(D\) diagonal. Since \(4h\|D^{-1}\|\le4096e^{-7\ell/8}<1/2\), the inverse is \((I-D^{-1}hA')^{-1}D^{-1}\), with every diagonal entry bounded by \(2/|v_i-E|\). In the inverse from site \(i\) to site \(j\), expansion at the first site gives its diagonal inverse times \(h\) times the sum over its surviving neighbours of their inverses to \(j\) in the further depleted sea. Stop upon reaching \(j\), using its diagonal inverse there. The iteration is finite and only simple paths occur. In the correction to the segment entry \(i,j\), a bypass with \(k\) bonds has \(k-1\) distinct internal sea sites. Its absolute contribution is at most \(h^k 2^{k-1}e^{\ell/8}1024^{k-1}\). This also covers a return through one neighbour. Every such bypass has at least \(|i-j|+2\) bonds, since the segment is axial, the shortest horizontal route lies on it, and length has the prescribed parity. With at most \(4^k\) bypasses, summing gives a correction bounded by \(e_0 h^{|i-j|}\), where
\[
 e_0=2e^{\ell/8}h^2\,8192^{m+2}.
\]
Here \(8192 h<1/2\). The power \(e^{\ell/8}\) has been paid once per path. Charging it once per site would preclude this block length.

⟨1⟩3. **The discarded events cost at most \(3b_*^m\).** Use the depleted real-energy expansion in `b-inputs` (a), in particular its bound conditional on all off-path variables. All terms longer than \(m\) together cost at most \(2C(4Ch^s)^{m+1}\). If there is no length-\(m\) path this completes the box estimate. On the event some potential exceeds \(\ell/2\) in absolute value, widen all the Gaussian variances to two. The likelihood ratio is at most \(2^{N/2}e^{-\ell^2/16}\), hence the exceptional contribution costs at most this times \(2C(4Ch^s)^m\). Failure of (3) for the length-\(m\) path costs at most \(Ne^{-\ell/16} C(Ch^s)^m\). Other paths there were already included in the long-path bound. Each of the three bounds is at most \(b_*^m\): use \(4Ch^s/b_*\le20\ell\), \(m\log(20\ell)\le\ell/500\), \(N\le\ell^2/100\), \(\log(2CN)\le6x\le\ell/1000\), and \(4Ch^s\le e^{-\ell+3x}<1/2\). On the good potential cube at \(|E|>\ell\), the Neumann expansion gives \(|G|\le(4/\ell)(8h/\ell)^m\), since every hopping order below \(m\) vanishes. Its \(s\)-power is at most \(b_*^m\) using \(h^s=h e^{1/\ell}\).

⟨1⟩4. **The good cube reduces to the chain integral with the same prefactor as for a short block.** Here \(|E|\le\ell\). We use the deterministic shear and triangular change of variables in `b-upper` step 5, with the initial coefficient from step 2 above. Its recursion multiplies by at most \(40(\ell+1)\) at each row whenever its coefficient is below \(1/2\). Since \(m+2\le\ell/(500x)\), \(\log8192<x\) and \(\log[40(\ell+1)]<2x\), we have \(e_0[40(\ell+1)]^m\le h^{3/2}\). This verifies the recursion inductively. The triangular rescaling has \(|\log\Delta_i|\le2mh^{3/2}\) and diagonal displacement at most \(20(m+1)(\ell+1)h^{3/2}<\ell/2\). The inverse Jacobian, endpoint factor, and Gaussian density comparison cost together at most 2, since their log is bounded by
\[
 (4m(m+1)+2m)h^{3/2}+20(m+1)^2\ell(\ell+1)h^{3/2}
 \le 100\ell^4 e^{-3\ell/2}<\log2 .
\]
These are the entrywise hypotheses and bounds of that step, whose shear identities have no restriction on the number of rows. The image is contained in \(|w_i|\le\ell\). At \(\mathcal D=\ell+\log(4\ell)\) set \(g_0=2\mathcal D e^{\mathcal D/\ell^2}\). The independent chain calculation of `b-upper` steps 6–7 bounds the enlarged integral before the factor 2 by
\[
 C(2Mh)^m(1+\ell^2)g_0^m(1+16/g_0^2)^m .
\]
In that calculation the last onsite pole costs \(C\), each free ratio costs \(g_0\), and disjoint reciprocal pairs cost at most 16 each. Its final length check here is \(m(5x/\ell+4/\ell^2)<\log2\), using \(\log(g_0/(2\ell))\le5x/\ell\). Steps 3–4 therefore give the uniform center-to-boundary moment bound \(\ell^6 b_*^m\), since \(4C(1+\ell^2)+4\le\ell^6\).

⟨1⟩5. **Two cuts and root averaging give (4).** The two-cut resolvent identity of `b-upper` (b) uses disjoint boxes for the outer factors. Conditional integration over the middle sites costs \(2C\), including coincident sites. For the weight \(e^{\theta |y_1-i_1|}\) the exterior multiplier is at most
\[
 [8(m+2)+4]^2 2C\ell^6 h^{2s}b_*^m e^{\theta(m+2)}\le\ell^{-5}.
\]
Indeed \(8(m+2)+4\le12\ell\), \(h^{2s}/b_*^2\le1\), and \(1152\ell^{10}\le\ell^{15}\). Also \(\theta>0\) by (2) and \(x\ge10000\). The local terms inside radius \(m+1\) cost at most \(2C(2m+3)^2 e^{\theta(m+1)}\). Induction in the volume with multiplier \(\ell^{-5}\le1/2\) bounds the weighted susceptibility by \(H_*\). By `b-inputs` (b) the root-deleted column starts with at most four neighbours, each costing \(h^s\); their horizontal shift costs at most \(e^\theta\). Integrate the resulting bound over \([-K,K]\) with \(K=4h+\sqrt{2\theta d}\), using density bound \(M\). The remaining root spectral mass costs \(2e^{-\theta d}\) by the same node. This proves (4) on every square. The static error in `b-inputs` (c) tends to zero at fixed \(d\) as its square radius \(L\to\infty\), for instance with its cutoff \(4h+\sqrt L\), since \(8\sqrt h<1\).

## 4. A fixed-width Abel lower bound

**Statement.** For \(x\ge10000\) set
\[
 p=\sqrt\ell,\quad W=p\ell,\quad a=\ell^{-2},\quad
 k_0=\lceil100p\rceil,\quad \Delta=\ell-8x,\quad v_*=\ell^{-2},\quad
 \zeta=e^{-10W},\quad g=32\zeta e^{4W}/h.
\]
Write \(l_0=1-2Ma,\ t_*=\zeta+16h^2/a,\ l_1=(1+t_*/a)^{-1}\), and
\[
 b_1=4Mh\Delta e^{-5\ell^{-16}}(1-1/\ell),\qquad
 c_-=\zeta^2h^{-2} e^{-3W}l_0^{8k_0^2+4k_0}l_1^{8k_0}
           b_1e^{-2(v_*+\pi\sqrt g)} .                                              \tag{5}
\]
All these constants are positive. We prove \(A_d(\zeta/2)\ge c_-(b_*e^{-12x/\ell})^d\).

⟨1⟩1. **The shell can be deleted at this width.** On a square containing the full \(2k_0\)-neighbourhood of the axial segment \([0,d]\), require \(|v_i|>a\) at distances 1 through \(2k_0\). The probability is at least \(l_0^{4k_0d+8k_0^2+4k_0}\) by the shell sizes \(2d+4k\). At \(i\zeta\), delete successively all \(2d+4k_0\) sites at distance \(k_0\). The squared Green function averaged at each such site dominates the deleted one times \(l_1^2\). To verify the parameter dependence in `b-shell` (b),(c), the inverse on a detuned ball about the site costs at most \(2/a\); the reconnecting error in its neighbour compression is bounded by \((8h/(a\zeta))(4h/a)^{k_0-3}\) by the Neumann series and the global resolvent bound. This is at most \(2/a\), since \(\log(a/(4h))\ge .9\ell\), \(k_0-3\ge90p\) and \(\log(4h/\zeta)\le10W\). Hence the single-site shift is bounded by \(t_*\). In the squared affine-over-affine formula at that site use denominator bound \((|v_i|+t_*)^2\). The even conditional density kills the linear term in the numerator, leaving at least the deleted squared entry times \(l_1^2\). Iteration isolates the segment with its inner sea, uniformly over the exterior.

⟨1⟩2. **The confined-walk identities apply with a logarithmic increment loss.** Let \(n=d+1\). Signed amplitudes start at one, have log moduli in \([-W,W]\) through the free terminal index \(n\), and increments of absolute value at most \(\Delta\). We verify the bounds needed in `b-walk` before applying its Jacobian and determinant identities.

⟨2⟩1. The inner sea induces entry errors \(\chi_k\le(32h^2/a)(4h/a)^k\) at separation \(k\), by summing walks through detuned sites. The Schur matrices at zero and at \(i\zeta\) differ in norm by at most \((1+64h^2/a^2)\zeta\le2\zeta\) by the resolvent identity. The real potentials constructed from the amplitude equation have modulus at most \(2h e^\Delta+\chi_0+2\sum_{k\ge1}\chi_k e^{k\Delta}\le3\ell^{-8}\), because \(4h e^\Delta/a=4\ell^{-6}\) and \(96h^2\ell^2\le\ell^{-8}\). Their Gaussian densities cost at most \(5\ell^{-16}\) each in the negative log relative to \(M\).

⟨2⟩2. For the endpoint minor at both energies, use the shifted diagonal conjugation of `b-walk` (c) with \(q=e^\ell\ell^{-4}\). After division by \(h\) the bare minor differs from minus identity in row and column sums by at most \((3\ell^{-8}+\zeta)/(hq)+q^{-2}\). The extra sea sums are bounded by \(3\chi_0/(hq)\), since \(4hq/a=4\ell^{-2}\) and \(q>1\). Their combined bound is at most \(v_*\), using \(hq=\ell^{-4}\), \(q^{-2}=h^2\ell^8\) and \(\zeta<h^2\). Hence the physical cofactor has modulus at least \(h^d(1-v_*)^d\).

⟨2⟩3. In the signed gradient form of `b-walk` step 6 the norm error is at most \(\sum_{k\ge1} k^2\chi_k e^{(k-1)\Delta}/h\). This is at most \(128 h^2 a^{-2}(1+z)/(1-z)^3\le v_*\) with \(z=4\ell^{-6}\). Indeed an error edge of length \(k\) crosses \(k\) bonds, its squared difference costs at most \(k\) times the sum of those bond squares, and its amplitude ratio costs \(e^{(k-1)\Delta}\). The bare normalized form has norm one. The metric change from gradient coordinates has singular values at index \(j\) at most \(2n e^{2W}/(j\sqrt h)\), by the anchored difference inverse in `b-walk` step 7 and \(e^{-W}\le |u_i|\le e^W\). The singular-value product inequality applied to the imaginary perturbation of norm \(2\zeta\) gives at index \(j\) an error at most \(g(n/j)^2\) (use index \(\lceil j/2\rceil\) for the two metric factors). Thus the determinant in gradient coordinates costs at most \(e^{n(v_*+\pi\sqrt g)}\), using \(\sum_{j=1}^n\log(1+g(n/j)^2)\le n\int_0^\infty\log(1+g/u^2)du=\pi n\sqrt g\). The determinant of the inverse metric contributes \(h^n|u_n|\le h^ne^W\), by the telescoping identity of that step.

⟨1⟩3. **Probability and transmission have explicit floors.** The cofactor at zero ensures injectivity of the reconstructed segment potentials. The absolute Jacobian from log moduli is \(h|u_n|\) times that cofactor, by differentiation of the amplitude equations as in `b-walk` (d). Integrate over all signs and the confined increments. For uniform increments on \([-\Delta,\Delta]\) the killed walk survives with probability at least \(\operatorname{sinc}(\pi\Delta/(2W))^n\ge(1-1/\ell)^n\). Indeed the positive cosine on \([-W,W]\) is a subeigenfunction with that eigenvalue because the omitted shifted cosine is nonpositive up to distance \(\Delta<W\) outside the interval. Use \(\sin u/u\ge1-u^2/6\). The conditional segment probability and its Green function modulus on the retained event are therefore bounded below respectively by
\[
 e^{-W}(1-v_*)^d b_1^n,\qquad
 h^{-1}e^{-W}(1-v_*)^d e^{-n(v_*+\pi\sqrt g)} .                                     \tag{6}
\]
The second expression divides the cofactor at positive height by the determinant bound at that same height. This calculation uses the parameter-independent identities of the cited node with the new size checks above.

⟨1⟩4. **The strip estimates give an Abel bound on the infinite lattice.** Multiply the shell and deletion factors by the first quantity in (6) and the square of the second. This lower bounds the expected full squared Green entry at \(i\zeta\) in every sufficiently large open square. For fixed \(d,h\) the lower bound is independent of the square. Finitely supported vectors form a core for the real diagonal plus bounded hopping; extended by the detached exterior the open-square operators eventually agree there with the full operator. Their resolvents converge on the dense image of the core under \(\widetilde H-i\zeta\), hence everywhere by the uniform bound \(1/\zeta\). Dominated convergence passes the lower bound to the lattice. Cauchy–Schwarz against the probability density \(\zeta e^{-\zeta u}\) in the time representation of the resolvent now gives
\[
 A_d(\zeta/2)\ge\zeta^2\mathbb E|G_{(d,0),o}(i\zeta)|^2
 \ge c_-\,[l_0^{4k_0}l_1^4 b_1(1-v_*)^3 e^{-2(v_*+\pi\sqrt g)}]^d.                 \tag{7}
\]

⟨1⟩5. **The per-step loss is at most \(12x/\ell\).** The negative log of the base in brackets relative to \(b_*\) is at most
\[
 16Mk_0a+4t_*/a+9x/\ell+2/\ell+5\ell^{-16}+6v_*+2v_*+2\pi\sqrt g .
\]
Use \(-\log(1-z)\le z/(1-z)\), with \(8x/\ell\le1/9\) for the increment loss. The shell term is at most \(1616\ell^{-3/2}\le1/\ell\). Also \(4t_*/a\le4\ell^2 e^{-10\ell}+64\ell^4 e^{-2\ell}\le1/\ell\) and \(2\pi\sqrt g\le 36e^{-5\ell/2}\le1/\ell\). These bounds hold throughout the stated range by monotonicity of the polynomial times exponential terms. Adding gives
\[
                     A_d(\zeta/2)\ge c_-\, b_*^d e^{-12xd/\ell}.                     \tag{8}
\]

⟨1⟩6. **Finite distance and quantifiers.** Combining (4) and (8) gives
\[
 \frac{P_d^*}{A_d(\zeta/2)}\le(C_+/c_-)(1+\sqrt d)e^{E(h)d}.                        \tag{9}
\]
For \(\gamma=\varepsilon-E(h)>0\) one may take
\[
 d_0=\left\lceil\max\{1,\,2\log^+(2C_+/c_-)/\gamma,\,4/\gamma^2\}\right\rceil.      \tag{10}
\]
Indeed \(1+\sqrt d\le2e^{\sqrt d}\). In (1), \(m+2>\ell/(1000x)\), and \(x^2\le\sqrt\ell\) for \(x\ge10000\), giving the sufficient disorder threshold in Summary 1. Equation (9) makes no use of positive-width rate existence.

## 5. All certified disorders and the time implication

**Statement.** Suppose \(h\le h_0=1/11.85\). Use the last row of `h-certificate` with
\[
 s_0=6/7,\ c=2^{-s_0/2}\Gamma((1-s_0)/2)/\sqrt\pi,\quad
 \alpha=ch^{s_0}[1-(1-.5464)(h/h_0)^{2(1-s_0)}],\quad
 \Gamma_h=ch^{s_0}/\alpha,\quad \theta_0=-\log(2.693851\alpha)>0,
\]
\[
 S_0=4\cdot3^{51}/(1-e^{-\theta_0}),\qquad \mathcal U=4M\Gamma_h S_0(4h+1)+4 .
\]
For any \(v>0\) put \(q_v=\sqrt{1+4h^2+v^2}/h,\ K_v=(q_v+\sqrt{q_v^2+4})/2\) and \(c_v=v^4/[(1+4h^2+v^2)^2(1+K_v^{-2})]\). Then
\[
 A_d(v/2)\ge c_v K_v^{-2d},\qquad
 \frac{P_d^*}{A_d(v/2)}\le\frac{\mathcal U}{c_v}\exp[(2\log K_v-\theta_0/2)d].       \tag{11}
\]
The Abel floor itself holds at every \(h>0\). Set \(D_d=4((2d-1)^{2/3}+1)^3\) and \(O_d(S)=\bar Q_d(S/\sigma)\). For all \(S,\eta>0\),
\[
 \frac{A_d(\eta)-D_d P_d^*e^{-2\eta S}}{2\eta S}\ \le\ O_d(S)\ \le\
 \frac{e^{2\eta S}}{2\eta S} A_d(\eta),\qquad Q_d(t)\le D_d P_d^*.                   \tag{12}
\]

⟨1⟩1. **A finite-source transfer bounds an infinite-volume resolvent.** Write \(g_j\) for column \(j\) of \(G(iv)\delta_o\), viewed as a vector over vertical coordinates. The equation is homogeneous at columns \(j\ge1\). Set \(u_0=0,u_1=\delta_{y_2=0}\), and recurse \(u_{j+1}=[(V_j-hA_{\rm vert}+iv)/h]u_j-u_{j-1}\), where \(V_j\) is the independent diagonal on that column. The vectors have finite support. Pairing against the homogeneous equation, with inner product conjugate-linear on the first input, makes \(\langle u_{j+1},g_j\rangle-\langle u_j,g_{j+1}\rangle\) independent of \(j\) from \(j=0\) onward, equal to \(G_{oo}(iv)\). Conditional centering and unit variance give \(\mathbb E\|(V_j-hA_{\rm vert}+iv)u_j\|^2\le h^2 q_v^2\mathbb E\|u_j\|^2\). Minkowski and \(K_v^2=q_vK_v+1\) imply \((\mathbb E\|u_{j+1}\|^2)^{1/2}\le K_v^j\) by induction. At \(j=d\) apply Cauchy–Schwarz to the pair of column inner products and then in disorder. Jensen for \(t\mapsto1/(t+v^2)\) and the root second moment \(1+4h^2\) give \(\mathbb E\Im G_{oo}(iv)\ge v/(1+4h^2+v^2)\). Consequently
\[
 \mathbb E\|\mathbf1_{x_1\ge d}G(iv)\delta_o\|^2\ge
 \frac{v^2 K_v^{-2d}}{(1+4h^2+v^2)^2(1+K_v^{-2})}.
\]
Cauchy–Schwarz in the time transform as in (7) proves the Abel floor. The upper plateau bound in (11) is `h-spatial` (c) applied to the enclosing square-escape observable. In particular for \(\varepsilon>2\log K_0-\theta_0/2\), using \(K_0\) here for the same formula at \(v=0\), take
\[
 v=\tfrac12\sqrt{4h^2\sinh^2[(\varepsilon+\theta_0/2)/2]-1-4h^2},\quad
 d_0=\left\lceil\max\left(1,\frac{\log^+(\mathcal U/c_v)}
 {\varepsilon+\theta_0/2-2\log K_v}\right)\right\rceil .
\]
Strict positivity of both the radicand and the denominator follows from \(\log K_v=\operatorname{arsinh}(q_v/2)\).

⟨1⟩2. **The tail of the Abel time integral costs only a polynomial times the plateau.** By `h-floor` (c), \(Q_d(t)\le P_{d-1}(t)\le ((2d-1)^{2/3}+1)^3 P_{d-1}(\infty)\). Square escape is the union of four half-planes of equal averaged probability by lattice symmetry. Time averaging and pure point type from `h-spatial` (c) give \(P_{d-1}(\infty)\le4P_d^*\); the pure-point orbit can be approximated uniformly in time in norm by its finite spectral sums. Split the Abel integral at \(S\), using this all-time estimate in the tail. On \([0,S]\) the exponential weight lies between \(e^{-2\eta S}\) and 1, giving both sides of (12).

⟨1⟩3. **A linear ordinary window and fixed Abel width are equivalent at exponential precision.** Suppose \(A_d(\eta)\ge e^{-b d}P_d^*\) for \(d\ge d_b\), \(b>0\). Set \(S=bd/\eta\). Then \(O_d(S)\ge e^{-2bd}P_d^*\) once \(2D_d\le e^{bd}\) and \(4bd\le e^{bd}\). For explicit sufficient thresholds use \(D_d\le128d^2\), \(\log d\le\sqrt d\) for \(d\ge1\), and take \(d\ge\max\{d_b,16/b^2,2\log(256)/b,4/b\}\). Conversely if \(O_d(cd)\ge e^{-bd}P_d^*\) at some \(c>0\) then choosing \(\eta=b/(2c)\) gives \(A_d(\eta)\ge bd e^{-2bd}P_d^*\), by (12). This gives both directions for every tolerance by first taking \(b=\varepsilon/2\). For (9), one can instead take any \(b>E(h)\) with (10). Physical time per step in the first conversion is \(b/(\eta\sigma)\). A lower bound on the mass at the final instant does not follow.

⟨1⟩4. **Rate consequence.** Write \(r_{A,0}=\inf_{\eta>0} r_A(h,\eta)\). A self-contained verification of the fixed-width rate used in this paragraph is in §8. The all-time bound in (12) gives \(r_+\le r_{A,0}\), without an Abel-to-plateau patch comparison. Equations (4) and (8) thus enclose \(r_-\le r_+\le r_{A,0}\) between \(-\log b_*-20x/(m+2)\) and \(-\log b_*+12x/\ell\). If (*) holds for all tolerances at a fixed \(h\), taking the spatial lower limit gives \(r_-\ge r_{A,0}-\varepsilon\) for each \(\varepsilon>0\), so all three coincide. Conversely, if \(r_-=r_{A,0}\), choose a width with \(r_A<r_-+\varepsilon/3\); the definition of the two limits gives (*) eventually. This last implication alone gives no effective modulus.

⟨1⟩5. **What a strict gap would require.** If \(r_{A,0}-r_+=b>0\), every fixed \(c>0\) satisfies \(\limsup_d d^{-1}\log[O_d(cd)/P_d^*]\le-b\). Indeed (12) gives an upper limit at most \(2\eta c-r_A(h,\eta)+r_+\) at every fixed \(\eta>0\). Send \(\eta\) to zero. This is a necessary time signature of a strict gap, not an assertion that it occurs. The fixed-fraction limit of `g-joint` concerns square escape as \(h\downarrow0\), \(d\to\infty\), \(d\le10^{-3}\log\ell\), at \(\log(JT)/(\ell\sqrt d)\to\xi>0\) with the floor prescription of that node. Both the required fraction and the order of limits differ from (12). Even at common parameter values, an exponentially small fraction can precede a fixed fraction. The fixed-compact-\(\tau\) estimate of `t-rate` and the height kernel of `t-kernel` give no uniform extension to \(\tau\to\infty\) at one fixed \(h\).

⟨1⟩6. **The zero-width Abel rate is an ordinary-window limit with a specified order.** At every \(h>0\), even without localization, for \(c'>0\) define \(a_-(c'),a_+(c')\) as the lower and upper spatial limits of \(-d^{-1}\log O_d(c'd)\). Then
\[
 \lim_{c'\to\infty}a_-(c')=\lim_{c'\to\infty}a_+(c')=r_{A,0}.
\]
Indeed the upper bound on \(O_d\) in (12) uses only time positivity, giving \(a_-(c')\ge r_A(h,\eta)-2\eta c'\) for every fixed \(\eta>0\). Send \(\eta\downarrow0\). For the other side use \(Q_d(t)\le1\) in the tail subtraction. For each fixed \(\eta>0\) and \(2\eta c'>2\log K_{2\eta}\), the first bound of (11) yields \(O_d(c'd)\ge A_d(\eta)/(4\eta c'd)\) once \(d\ge\max\{1,\log(2/c_{2\eta})/(2\eta c'-2\log K_{2\eta})\}\). Hence \(a_+(c')\le r_A(h,\eta)\) for every such \(c'\). Taking the infimum in \(\eta\) after the \(c'\)-limit proves the formula. In the confinement range one consequence is that the worst-subsequence exponential loss relative to the plateau has the exact double-limit value
\[
 \lim_{c'\to\infty}\limsup_{d\to\infty} d^{-1}\log[P_d^*/O_d(c'd)]=r_{A,0}-r_- .
\]
For each \(c'\) the inner upper limit lies between \(a_-(c')-r_-\) and \(a_+(c')-r_-\), by evaluating the lower inequality along a sequence attaining the plateau lower envelope. Replacing the inner upper limit by the lower limit gives \(r_{A,0}-r_+\), using a sequence attaining the upper plateau envelope. These statements use ordinary windows with fixed \(c'\) during the spatial limit.

## 6. Obstruction to isolating the marked eigenvalue

**Statement.** Work in an open square of radius \(L\ge d\) and let \(I_d^L(\eta)\) denote the expected half-plane plateau contribution from eigenvalues at distance at least \(\eta\) from every other eigenvalue. Fix \(h,\eta>0\) and any desired inverse rate \(b>0\). Put
\[
 s'=3/4,\quad U=h[(4/.96)e^{b+1}]^{1/s'},\quad K=5+U,\quad
 \delta=\min(\eta/32,1/8),\quad D=1+8h^2/\delta,\quad n=\lfloor(2L+1)/5\rfloor^2,
\]
\[
 p_0=[2\delta M\exp(-(K+2\delta+D+4h^2/D)^2/2)]^5,\qquad
 G_0=1+\lceil2K/\delta\rceil .
\]
For \(p_0 n/2\ge2\), \(d\ge2\),
\[
 I_d^L(\eta)\le G_0 e^{-p_0n/8}+\frac{4MU}{s'd-1} e^{-(b+1)d}.                     \tag{13}
\]
The compact-band crowding event in the proof is stable under every rank-\(r\) Hermitian perturbation when \(p_0n/2\ge3r+2\). In particular this covers changing one diagonal in each column, even with adaptive choice of the sites and their new values.

⟨1⟩1. **Independent five-site tests force many nearby eigenvalues.** Take grid energies \(e=-K+j\delta\), \(0\le j<G_0\), covering \([-K,K]\) within \(\delta\). Tile with \(n\) disjoint \(5\times5\) squares, ignoring leftover sites. In a tile use a vector equal to 1 at its center, \(h/D\) at its four neighbours, and zero elsewhere. Require the central potential within \(\delta\) of \(e+4h^2/D\), and all four neighbours within \(\delta\) of \(e+D\). This event has probability at least \(p_0\) by the minimum density on these intervals. At the specified interval centers the residual under \(\widetilde H-e\) vanishes on the five sites. Outside them it has norm at most \(4h\cdot2h/D\le\delta\), from hopping applied to the neighbour component. Normalizing the vector and allowing the specified tolerances gives a residual of norm at most \(2\delta\), supported within the tile. The orthogonal test vectors also have disjoint residuals. Every unit vector in their span therefore has residual norm at most \(2\delta\). The spectral projector on \([e-3\delta,e+3\delta]\) has rank at least their number: otherwise some unit vector in the span would be orthogonal to the projection and have residual norm at least \(3\delta\).

⟨1⟩2. **Crowding holds simultaneously throughout the compact band.** For a fixed grid point the independent tile successes have count \(Y\) with \(\mathbb E e^{-Y}\le\exp[-p_0n(1-e^{-1})]\). Thus \(\Pr(Y<p_0n/2)\le e^{-p_0n/8}\). A union bound over the grid gives the first term of (13). On the complementary event every energy in the band has at least \(p_0n/2\) levels within \(4\delta<\eta\). Changing the operator by rank \(r\) alters the count in each grid interval by at most \(2r\): restrict each variational subspace for a half-line eigenvalue count to the kernel of the perturbation, losing at most \(r\) dimensions, and apply this argument in both directions at each interval endpoint. The original matrix is simple almost surely, and the perturbed multiplicity of any one energy is at most \(r+1\) by intersection of its eigenspace with the perturbation kernel. The stated threshold therefore leaves at least two distinct energies in each grid interval. Thus in any fixed compact band bulk isolation cannot be restored by a single resampling per column for all sufficiently large squares. The original plateau mass on the exceptional event is bounded by the probability of that event since the sample mass is at most one.

⟨1⟩3. **Remote energy marks are negligible at an arbitrary prescribed spatial rate.** This step is for the original Gaussian model. At \(|E|>K\), `s-energy` (b) controls the conditional \(s'\)-moment of the cavity response \(w_i\) after multiplication by \(v_i-E\) from below by \(.96(|E|-5)^{s'}\) times its former moment. In the equation for \(w\), subadditivity now costs at most \(h^{s'}/[.96(|E|-5)^{s'}]\) per bond, including the first from the deleted source. Iteration sums all walks, since the finite-volume row sum multiplier \(q(E)=4h^{s'}/[.96(|E|-5)^{s'}]<1\); the remainder vanishes by geometric contraction and the finite a priori moments from `b-inputs` (a). Walks reaching the half-plane use at least \(d\) steps. By the root integrand bound of `b-inputs` (b), the total plateau density there is at most \(M q(E)^d/(1-q(E))\). Now \(q(K)=e^{-b-1}<1/2\). Integrating the power of \(|E|-5\) on both tails gives exactly the second upper bound in (13). This use of an energy-dependent walk sum is needed because the marked energy is random.

⟨1⟩4. **Superexponential isolation loss.** For \(L=d^2\), \(d\ge3\), one has \(n\ge d^4/25\). In particular for
\[
 d\ge\left\lceil\max\{3,(100/p_0)^{1/4},[400(b+1)/p_0]^{1/3},
                       \log^+G_0/(b+1)\}\right\rceil
\]
the compact-band term in (13) is at most \(e^{-(b+1)d}\). Thus
\[
             I_d^{d^2}(\eta)\le (1+8MU)e^{-(b+1)d}.                                 \tag{14}
\]
More generally, for every \(L\ge d\ge4\), \(n\ge L^2/25\), so (14) with superscript \(L\) holds uniformly once
\[
 d\ge\left\lceil\max\{4,10/\sqrt{p_0},400(b+1)/p_0,\log^+G_0/(b+1)\}\right\rceil .
\]
As \(b\) is arbitrary this gives infinite lower inverse rate. For rank \(r=2L+1\), \(L=d^2\), an explicit additional sufficient threshold for the compact-band conclusion is \(d\ge\sqrt{400/p_0}\), by the same bound on \(n\). In the confinement range the total patch plateau has a finite exponential floor, as quantified in §7. This rules out charging only a bounded exponential cost for isolating the chosen marked level from the **entire** box spectrum. It leaves open a comparison that discounts levels with negligible endpoint amplitudes.

## 7. A real-polynomial test and a compensated small-gap criterion

**Statement.** On an open square, at each landing \(y_1\ge d\) write the scalar entry of \((z-\widetilde H)^{-1}\) as \(p(z)/q(z)\) in reduced form, with monic denominator. Omit an identically zero entry. Denote the simple real poles by \(e_1<\cdots<e_n\), their nonzero residues by \(b_j=p(e_j)/q'(e_j)\), and the complex numerator zeros by \(a_i\), repeated by multiplicity. These are sample quantities for this landing. On sets of probability one the box spectrum is simple (the discriminant polynomial is nonzero at widely spaced diagonals); reduction would also allow residues of full eigenspace projectors. For \(\eta>0\), let \(t_1<\cdots<t_n\) be the real roots of \(\Re q(t+i\eta)=0\), and put \(S(t)=\sum_k[(t-e_k)^2+\eta^2]^{-1}\). Define
\[
 D_j(\eta)=\frac{|p(t_j+i\eta)|^2 |q'(e_j)|^2}
 {|p(e_j)|^2 |q(t_j+i\eta)|^2 S(t_j)},\qquad
 B_j(\eta)=\sum_{k\ne j}\log\left(1+\frac{4\eta^2}{(e_k-e_j)^2}\right)
 -\sum_i\log\frac{(e_j-\Re a_i)^2+(\eta+|\eta-\Im a_i|)^2}{|e_j-a_i|^2}.            \tag{15}
\]
Let \(\nu_L\) be the positive joint probability measure on disorder, landing and pole weighted by \(b_j^2\), normalized by the total box half-plane plateau \(P_d^{*,L}\). In a square containing the axial landing the normalization is positive: the \(d\)-th hopping moment to that site is \((-h)^d\), so the corresponding rational function cannot vanish identically. With \(N=(2L+1)^2\) we have the exact equality and one-sided bound
\[
 \frac{A_d^L(\eta)}{P_d^{*,L}}=\mathbb E_{\nu_L}D_j(\eta)
       \ \ge\ \frac{1}{4N}\mathbb E_{\nu_L} e^{-B_j(\eta)} .                         \tag{16}
\]
For \(h\le1/11.85\), a sufficient static estimate for (*) at every tolerance is the following one:
\[
 \text{For every }0<b\le1/8\text{ there exist fixed }\eta>0,\ d_b\text{ such that }
 \nu_{d^2}\{B_j(\eta)\le b d\}\ge e^{-b d}\quad(d\ge d_b).                           \tag{17}
\]
An **equivalent** test for (*) at every tolerance replaces the probability in (17) by \(\mathbb E_{\nu_{d^2}}D_j(\eta)\). This version involves finding the roots of real polynomials on the line and evaluating their numerator and denominator. Neither test assumes positivity of individual cross terms in the spectral sum.

⟨1⟩1. **The quadrature nodes and weights.** The continuous argument of \(q(t+i\eta)=\prod_k(t-e_k+i\eta)\) decreases from \(n\pi\) to zero with derivative \(-\eta S(t)<0\). The real part therefore has exactly \(n\) simple real roots, found by monotone scalar inversion. Write \(L_0(t)=\Re q(t+i\eta)\) on the real axis and extend it as a real polynomial. The rational function
\[
 F_0(t)=\frac{p(t+i\eta)p(t-i\eta)}{L_0(t)q(t+i\eta)}
\]
has only these real poles in the closed upper half-plane, with removable poles allowed. It decays at least quadratically at infinity. Its real part on the real line off the roots equals \(|p(t+i\eta)/q(t+i\eta)|^2\). At a root, if \(q(t_j+i\eta)=i v_j'\), argument differentiation gives \(L_0'(t_j)=v_j'\eta S(t_j)\). Thus the residue is \(-i|p(t_j+i\eta)/q(t_j+i\eta)|^2/(\eta S(t_j))\). Close the contour in the upper half-plane, indenting clockwise above each real root. Each indent contributes \(-i\pi\) times its residue; the large semicircle tends to zero. The real part of the principal value consequently gives
\[
 \frac{\eta}{\pi}\int_{\mathbb R}|p(t+i\eta)/q(t+i\eta)|^2dt
        =\sum_j |p(t_j+i\eta)/q(t_j+i\eta)|^2/S(t_j).
\]
The left side is the sample Abel mass at the landing by Plancherel for the one-sided transform of \(e^{-\eta u}e^{-iu\widetilde H}\delta_o\): the factor from time integration is \(2\pi\), hence the normalized time density is \(2\eta e^{-2\eta u}\). The summands on the right are \(b_j^2D_j(\eta)\). The sample plateau is \(\sum_j b_j^2\), by time averaging the finite spectral sum. Sum over landings and average to obtain the equality in (16).

⟨1⟩2. **A localized log average charges poles and credits zeros.** Write \(P_v(t)=v/[\pi(t^2+v^2)]\). Since \(P_\eta\le1/(\pi\eta)\), the sample Abel mass at a landing dominates \(\eta^2\int P_\eta(t-e_j)|p(t+i\eta)/q(t+i\eta)|^2dt\) at every pole. Jensen bounds this integral from below by the exponential of its logarithmic average, times \(\eta^2\). For a real \(c'\) and \(w\ge0\), the identity needed to compute it is
\[
 \int P_\eta(t-e_j)\log[(t-c')^2+w^2]dt
        =\log[(e_j-c')^2+(w+\eta)^2].
\]
Indeed differentiation in \(w>0\) gives \(2\pi(P_\eta*P_w)(e_j-c')=2\pi P_{w+\eta}(e_j-c')\), using the Fourier transform \(e^{-v|k|}\) of \(P_v\) (integrate by residues at \(\pm iv\)). The integration constant is zero by subtracting \(2\log w\) and sending \(w\to\infty\), dominated for \(w\ge1\) by the integrable logarithm against \(P_\eta\). The logarithmic singularity at \(w=0\) is locally integrable and the tails have the same integrable envelope, giving the endpoint by passage to the limit. Apply the identity with \(w=|\eta-\Im a_i|\) to a numerator zero and \(w=\eta\) to each pole. The factor at pole \(j\) costs \((2\eta)^2\). All the other factors relative to the residue give precisely \(e^{-B_j}\). Thus the sample Abel mass at the landing is at least \(b_j^2e^{-B_j}/4\), individually for each pole. Averaging this bound over the at most \(N\) pole indices, then summing over landings and disorder, proves the inequality in (16). Each zero credit is nonnegative since \(\eta+|\eta-\Im a_i|\ge|\Im a_i|\).

⟨1⟩3. **The square of radius \(d^2\) gives relative precision at both widths.** Here are explicit constants for the transfer. Take \(v=1\) in (11) and set \(f=c_1/128,\ k=2\log K_1+2\). Equations (11)–(12) give \(P_d^*\ge f e^{-kd}\), since \(D_d\le128d^2\le128e^{2d}\). Set
\[
 C_h=3M+2hMe^{-1/2},\quad
 W_0=4+2(4h+2) C_h h^{s_0/2}S_0\sqrt{2\Gamma_h c}(2+\sqrt{32/\theta_0}),\quad
 C_0=W_0+4h\sqrt{\mathcal U}/\eta .
\]
By `h-spatial` (b) and `h-time` (b), the static error for a site projection is bounded by \(W_0e^{-\theta_0 L/4}\): choose the cutoff \(4h+\sqrt{\theta_0 L}\) in the former and absorb the two square roots as in the latter. For the Abel error detach the exterior, apply Duhamel to the state and project. The hopping across the boundary has norm at most \(4h\), the detached state's inner boundary norm has rms at most \(\sqrt{\mathcal U}e^{-\theta_0L/4}\) by `h-spatial` (c), and the squared projection norm difference costs at most twice the state difference. Integrating \(8hu\sqrt{\mathcal U}e^{-\theta_0L/4}\) against the Abel time density gives \((4h/\eta)\sqrt{\mathcal U}e^{-\theta_0L/4}\), for the same half-plane projection. Hence for \(L=d^2\) the sum of absolute errors is at most \(e^{-2d}P_d^*/16\) if
\[
 d\ge d_{\rm box}=\left\lceil\max\{1,8(k+2)/\theta_0,
            \sqrt{8\log^+(16C_0/f)/\theta_0}\}\right\rceil.                          \tag{18}
\]
In particular \(P_d^{*,L}\ge P_d^*/2\) in those boxes, as used to interpret (14).

⟨1⟩4. **Quantifiers in the criterion.** Under (17), (16) gives \(A_d^L/P_d^{*,L}\ge e^{-2bd}/(4N)\). With \(L=d^2\), \(4N\le36 d^4\le e^{bd}\) for \(d\ge\max\{(8/b)^2,2\log(36)/b\}\). Apply (18); then \(A_d/P_d^*\ge e^{-3bd}/2-e^{-2d}/16\ge e^{-4bd}\) for \(d\ge\log(4)/b\). Take \(b=\min(\varepsilon/4,1/8)\), with the maximum of these thresholds and \(d_b,d_{\rm box}\). For the equivalent test, its lower bound \(e^{-bd}\) in the box transfers by the same subtraction, losing at most a factor 4. In reverse, (*) with tolerance \(b/2\) and (18) give the box ratio at least \((e^{-bd/2}-e^{-2d}/16)/(1+e^{-2d}/16)\ge e^{-bd}\) for \(d\ge2\log(2)/b\). This proves the claimed equivalence, including possible vanishing residues at individual sites. It does not show that either marked-law lower bound holds.

## 8. Positive-width limit used in §5

**Statement.** For every \(h,\eta>0\), the full lattice has \(r_A(h,\eta)=\sup_n -(2/n)\log(D Z_n)\), with the finite-slab definitions below. This rederives the part of REPORT12 used here. Together with §5 it supplies the variational consequence of full (*).

⟨1⟩1. **A summable slab norm controls multiplication.** For the open slab \([1,n]\times\mathbb Z\) write \(T_n\) for its resolvent block from the first to the last column at \(E+i\eta\). Set \(\phi_n(y,E)=\eta(\mathbb E|T_n(y,0)|^2)^{1/2}\), \(d\mu=dE/(\pi\eta)\),
\[
 Z_n=\sum_y \max(\|\phi_n(y,\cdot)\|_\infty,\|\phi_n(y,\cdot)\|_{L^2(\mu)}),
 \quad P_n=\sum_y\|\phi_n(y,\cdot)\|_{L^2(\mu)}^2.
\]
Write \(a'=\log(1+\eta/(8h))\). Conjugation by an exponential of a bounded, truncated distance weight with slope \(a'\) changes the Hamiltonian by norm at most \(4h(e^{a'}-1)=\eta/2\), by row and column sums. The perturbed propagator has norm at most \(e^{u\eta/2}\) by iterating Duhamel. In its one-sided resolvent transform, integration gives sup norm \(2/\eta\) and Plancherel gives normalized squared energy norm at most \(2\) after multiplication by \(\eta\). Take the vertical distance weight centered at the source, truncated beyond the landing, to bound both mixed norms by \(2e^{-a'|y|}\). The deterministic pointwise Green entry bound applies also in a joined slab.

⟨1⟩2. **The interface estimate is submultiplicative.** If the left slab ends at column \(c'\) and the right begins at \(c'+1\), twice applying the cut resolvent identity gives \(T_{i+j}=hT_j(I+h G_{c',c'+1})T_i\). Indeed the first cut on the output side gives \(h T_j G_{c',1}\), and the input-side expansion of the latter block is \((I+hG_{c',c'+1})T_i\). In bounding normalized entries, dominate the middle by the convolution kernel \((h/\eta)[\mathbf1_{y=0}+2(h/\eta)e^{-a'|y|}]\). The two remaining slabs are independent, so the disorder 2-norm of each product of outer entries factors. Minkowski and vertical stationarity then give convolution in their vertical displacements. In the energy 2-norm of a product use the energy sup on one factor; in the sup use both sups. Thus \(Z_{i+j}\le D Z_iZ_j\) with
\[
 D=(h/\eta)\left(1+2(h/\eta)(1+e^{-a'})/(1-e^{-a'})\right).
\]

⟨1⟩3. **Attaching the leads gives \(B^{-4}P_{d+1}\le A_d(\eta)\le B^5P_{d+1}\) for \(B=1+(h/\eta)^2\).** At the left edge let \(U,U'\) be the old and new diagonal blocks, and \(g'\) the detached lead surface block. The cut identity gives \(U'=U+Uh^2g'U'=U+U'h^2g'U\), so right multiplication by \(I+h^2g'U'\) on the transmission has inverse \(I-h^2g'U\) (multiply in both orders). This transmission identity follows by using the output column in the first expansion. Both factors have norm at most \(B\). The right attachment gives left multiplication with the same bounds by transposition. For vertically covariant random blocks \(X\), \(j(X)^2=\mathbb E\sum_y|X(y,0)|^2=j(X^*)^2\) by translation, so multiplication by either factor on either side costs at most \(B\) in \(j\), including dependent factors. The two attachments cost \(B^{\pm4}\) for the squared norm. Beyond the last column the solution is the detached right resolvent times the interface source, with norm at most \(h/\eta\) times the column norm. This adds at most \(B\) for the full half-plane. Plancherel and energy integration prove the inequalities.

⟨1⟩4. **The mixed norm has the same exponential rate as the rms mass.** Use (11) at \(v=2\eta\) and step 3 to get \(\sqrt{P_n}\ge c' K_{2\eta}^{-n}\) for \(n\ge2\), where \(c'=\min(1,B^{-5/2}\sqrt{c_{2\eta}})\). Define \(s_n=n\log K_{2\eta}+1+\log(1/c')\), \(Y=\lceil s_n/a'\rceil\), \(N'=2Y+1\). Split the one-sided transform at \(s_n/\eta\): Cauchy–Schwarz in the first time interval and Plancherel bound its normalized sup by \(\sqrt{s_n/2}\,\|\phi_n(y,\cdot)\|_2\), uniformly in energy in disorder rms. The rest costs at most \(e^{-s_n}\) by unitarity. Sum on \(|y|\le Y\) by Cauchy–Schwarz and outside by the geometric envelope of step 1. This gives
\[
 \sqrt{P_n}\le Z_n\le\big[(1+\sqrt{s_n/2})\sqrt{N'}+N'+4/(1-e^{-a'})\big]\sqrt{P_n}.
\]
At fixed parameters the factor is polynomial in \(n\). Positivity at \(n=1\) follows from the imaginary diagonal resolvent at any energy; at larger lengths it follows from the floor. For \(D Z_n\), splitting \(n\) into multiples of any fixed block size and a bounded remainder proves its limiting log per site equals its infimum, by step 2. Step 3 and the polynomial norm comparison now give the stated formula. Finally \(A_d(\eta)/(2\eta)\) decreases with \(\eta\) by its positive time integral, so \(r_A\) is nondecreasing. This suffices to identify its zero-width limit with its infimum.

## 9. Checks

1. **Independent exact check of the positive quadrature.** On an open \(4\times3\) lattice rectangle, with \(h=1/2,\eta=2/3\), the script below uses the twelve displayed-in-code rational onsite values, launching at \((0,0)\) and landing at \((3,1)\). It forms the endpoint cofactor directly and computes both sides before disorder averaging. On the quadrature side it sums over the roots of \(L_0\) by polynomial inversion modulo \(L_0\). On the time side it uses the integrated spectral phases: the summed rational expression is \(2i\eta\sum_j b_j p(e_j+2i\eta)/q(e_j+2i\eta)\), which is real because interchanging two levels conjugates the corresponding term. For a monic polynomial \(l\) of degree \(n\) with simple roots, \(\sum_{l(t)=0} f(t)/l'(t)\) is the degree-\(n-1\) coefficient of the interpolation remainder of \(f\) modulo \(l\), by Lagrange interpolation. This permits rational arithmetic throughout. There were 12 poles. The two positive rational masses had difference exactly zero; the common reduced numerator and denominator had 156 and 160 decimal digits. This checks an identity on one deterministic patch. No disorder sampling was used.

   From the project root run

   ~~~sh
   OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch19/check.py
   ~~~

2. **Scalar checks at zero width and under deletion of a spectator.** As \(\eta\downarrow0\) at fixed finite sample, the real simple roots of \(q\) continue to the roots of \(\Re q(t+i\eta)\) in their original order. Implicit differentiation gives zero first derivative at zero since the polynomial is even in \(\eta\). Thus \((t_j-e_j)/\eta\to0\), \(\eta^2 S(t_j)\to1\), and \(D_j\to1\) for each nonzero mark. In (15), inserting the same real factor \(z-c'\) in numerator and denominator at a distinct nonmarked energy adds \(\log(1+4\eta^2/(c'-e_j)^2)\) to both sums. The log cost cancels identically. Removing common factors before forming the quadrature gives the same scalar Green entry. For the Poisson kernel convention in §7 the external reading was the theorem and examples in the full-text textbook section “Poisson’s Integral Formula”, Theorem 10.3.1. The logarithmic-data identity used here was derived directly in §7. [Textbook section](https://complexanalysis.org/web/sec_poisson-integral-formula.html)

3. **A check on the meaning of a relevant gap.** For a signed transition measure \(b(\delta_{e_1}-\delta_{e_2})\), direct integration gives the Abel-to-diagonal ratio \(\Delta_e^2/(\Delta_e^2+4\eta^2)\), where \(\Delta_e=|e_1-e_2|\). If a sequence of such responses has \(\Delta_e=e^{-\sqrt d}\), its fraction is below any fixed positive number eventually, while its log cost per step tends to zero at every fixed width. With \(\Delta_e=e^{-cd}\), \(c>0\), the inverse rate of the fraction is \(2c\). This is a closed-form spectral-kernel check. It distinguishes exponential visibility from requiring even the active gap to exceed the fixed width. The distribution and accompanying residues of such gaps under the lattice plateau law are precisely what would need proof to use this mechanism.

4. **Block length and width check.** Relative to the real-box base, the conditional bad-sea contribution has log at most \(-\ell/16+\log(NC)+m\log(20\ell)\le(-1/16+1/1000+1/500)\ell\). The cofactor amplification on the good sea has log at most \((-2+1/8+1/4)\ell<-3\ell/2\). These two checks use different powers of the detuning product. At the endpoint \(x=10000\), the sufficient loss bound in (1) is \((2\,000\,000\,120\,000)e^{-10000}\). The strip increment loss there is bounded by \(120000e^{-10000}\) including all its other factors. The mean physical time for (8) is \(1/(\sigma\zeta)\), by direct integration of its normalized density.

## 10. What failed and what is there instead

The real-box estimate uses independent finite-volume fractional moments. It controls paths with repeated returns by expanding in depleted sea resolvents. Its conditional treatment of a failed sea still pays \(C(Ch^s)^m\), and the good-sea congruence still pays a factor per shear. At fixed \(h\) these two estimates cannot justify taking \(m\) to infinity by making the exceptional probability in (3) arbitrarily small: increasing its product threshold also increases the initial coefficient in step 2 of §3. The lower bound (7) spends positive probability per horizontal step to construct a confined segment. Its cost and the upper bound's cost are errors on different measures. Their improved common enclosure tends to zero as disorder increases, and has strictly positive width at every fixed \(h\).

A whole-spectrum minimum-gap rule discards the mass one wants to compare. Equations (13)–(14) prove this even when one only asks that the marked level be separated from all other levels. Remote states in a large square supply close energies with high probability. The Abel integrand depends on their endpoint residues as well. In §7 those residues enter a positive formula through the numerator polynomial, while the logarithmic lower bound exhibits the cancellation between nearby numerator zeros and poles. Dropping all zero credits would charge even completely disconnected spectators. The exact test in (16) avoids a signed small-gap probability. The unproved part is its expectation under the spatially rare plateau measure as \(d\) grows.

The square-lattice estimates allow \(0\le r_{A,0}-r_+\le E(h)\) in (1). A positive gap would mean exponentially less mass on every finite linear-time window than on the plateau, as §5 shows. Global crowding occurs whether or not this dynamical suppression occurs. Its proof supplies no example of a positive rate gap in the specified Gaussian model.

## 11. What to do next

1. **60% subjective odds for (*) at each fixed \(0<h\le e^{-6}\).** The equivalent scalar test after (17) asks for a lower bound on positive quadrature weights in the marked ensemble. One can first remove the known global energy-spacing cost by following a numerator zero and a pole together under a rank-one change far from the endpoints. The required bound is on the *sum* of their changes in (15) under the marked law. I assign 35% odds to the stronger sufficient lower-tail estimate (17) itself in that range.
2. **50% subjective odds for an enclosure of order \(\log\ell/\ell\) at sufficiently large \(\ell\).** The present distance penalty is the product of a logarithmic loss at the boundary of the moment box and a logarithmic restriction on its length. A relative good/bad estimate inside the straight-segment integral might remove one of those factors. Such a refinement alone would still leave the fixed-disorder limit question.
