# Fourth supplemental referee report, part a

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| JS1 | `js-criterion` | CORRECT | No |
| JS2 | `js-cap` | CORRECT | No |
| JS3 | `js-entropy` | CORRECT | No |
| JS4 | `js-cap` | CORRECT (the remark is true) | Yes, correct the fresh-site count in (b) |
| KO1 | `ko-inner` | CORRECT | No |
| KO2 | `ko-bridge` | CORRECT | No |
| QM1 | `qm-vacuum` | CORRECT | No |
| QM2 | `qm-early` | CORRECT | No change to (a)–(e). Clarify the opening scope sentence. |
| TS1 | `ts-crossing` | CORRECT | No |
| TS2 | `ts-abel` | CORRECT | No |
| TS3 | `ts-crossing` | CORRECT (matching upper half proved) | Yes, add the explicit upper bound on \(2H_-\) in (c) |
| ZB1 | `zb-buffered` | CORRECT | No |
| ZB2 | `zb-grouped` | CORRECT | No |
| CX1 | `cx-onset` | CORRECT | No |
| CX2 | `cx-tilt` | CORRECT AFTER REPAIR (assembly of (2) correct, proof of (3) needs a constant) | No |
| CX3 | `cx-tilt` | CORRECT | No |

## JS1. The supremum over lengths

REPORT36 §5, step 4, gives the implication from the exterior mass hypothesis. REVIEW36 §3, step 4, evaluates its dyadic cost. In `jc-criterion` (1) the supremum is over **integers** \(v\ge 2^jk\), and the sum over \(j\ge0\) carries a factor \(1/2\). Put \(C=A_1+17/8>0\) and \(B=c_0+\log2048>0\). The derivative of \(Cv^{\alpha-1}+B/v\) on the positive half-line is \(-C(1-\alpha)v^{\alpha-2}-B/v^2<0\), including at \(\alpha=0\). The first admissible integer is \(2^jk\). Summing at these lower endpoints gives \(Ck^{\alpha-1}/[2(1-2^{\alpha-1})]+B/k\), which tends to zero. This supplies precisely the second hypothesis of `jc-criterion` (a). Its joining inequalities are required at both multipliers and all \(n\ge n_\ast\), as supplied by (2) under (1). The rate conclusion retains that hypothesis.

## JS2. The two-site mean in the exterior

REPORT36 §6, step 2, and REVIEW36 §4, step 1, use the real-energy entry estimate in `b-upper` step 9 and `js-enclosure` step 5. At distinct sites, condition on all other variables and the half-difference. The independent half-sum \(m\) has variance \(1/2\) and density bounded by \(\sqrt2M\). The restriction of the inverse to the pair is \((mI+T)^{-1}\), with \(T\) real symmetric and fixed under that conditioning. The inverse on the other sites exists almost surely at each fixed \(E\) by the monic product term in its determinant. Each spectral projection entry has modulus at most one. For each eigenvalue \(\tau\) of \(T\), splitting at \(|m+\tau|=1\) gives \(\mathbb E_m|m+\tau|^{-1/2}\le1+4\sqrt2M\). Subadditivity gives at most \(2(1+4/\sqrt\pi)<7\) for the half-moment of the entry. A diagonal entry uses one pivot with density bound \(M\).

There are at most \(8^2\) entries to test. Markov's inequality at \(1/(32h)\) therefore costs at most \(448\sqrt{32h}<1/2\) for \(h=e^{-\ell}\), \(\ell\ge10^7\). The \(16\) products in any hopping correction then sum in modulus to at most \(h/2\). The mean shifts the two eigenvalues by the same scalar while keeping the projections fixed, as the step requires.

## JS3. The first density on the near interval

REPORT36 §7.1 gives the open-set argument after its centre calculation. REVIEW36 §6.3 gives the open-set constant. Write \(l_0=-1-1/h\). For \(l_0\le l\le l_0+1/\Lambda\), with \(\Lambda\ge256\) and \(h\le1/8\), one has \(1/h\le |l|\le1+1/h\le2/h\). Since \(\mathsf b>h^2/2\), the first shift satisfies \(|\varpi_1|=h^2|l|/\mathsf b\le4/h\). The standard Gaussian density is even and decreases on \([0,\infty)\), so \(\rho(\varpi_1)\ge\rho(4/h)\) throughout this interval. The local Gaussian measure contributes a separate density and Jacobian, \(\rho(K+\mathsf b/l)\mathsf b/l^2\ge\rho(2)h^4/8\). The two intensities contribute \(1/4\) and the rescaled second density contributes \(e^{-2}\). Multiplication and integration over length \(1/\Lambda\) gives \(a'_h/\Lambda\) as printed.

## JS4. An exponential cap permits a linear logarithmic moment

The remark is true. REPORT36 §6 and REVIEW36 §4 use the original Gaussian square at each energy and seam row. Put \(X=\log(1+\|K\|)\). With \(P\) the ordinary law, (a) gives \(P(X\ge n)\ge h^2\rho(4)e^{-n}/64\). The density \(\mathbf1_{\{X\ge n\}}/P(X\ge n)\) thus satisfies the claimed cap. Under this law \(X\ge n\) almost surely. Conditioning on the exterior preserves the product Gaussian law on the fresh sites.

For clarity, the ordinary Wegner tail is available on these same examples. For any fixed entry of \(G_{\mathsf F_0}\) the one- or two-site argument of JS2 gives \(P(|G_{ij}|\ge t)\le4\sqrt2M/t\) for \(t>0\). Indeed, an inverse block of norm at least \(t\) requires a scalar within \(1/t\) of one of its at most two poles. The matrix \(\mathsf C\) of `jc-coupling` has at most \(12\) hopping entries. Expanding \(\mathsf C^TG_{\mathsf F_0}\mathsf C\) in matrix units therefore gives
\[
 P(\|K\|>2+4h+144h^2t)\le 144\cdot4\sqrt2M/t .
\]
This volume-uniform upper tail under \(P\) coexists with the lower bound on \(\mathbb E_\mu X\). The counterexample concerns laws specified only by the listed conditions. Estimating the particular distant-mark law would require information on its weight on the pole event.

**Replacement for the remark headed “Not refereed.”**

> At fixed \(h=e^{-\ell}\), \(\ell\ge10^7\), an exponential-in-\(n\) upper bound on the density relative to the ordinary Gaussian law, the ordinary Wegner tail, and \(D_{\rm loc}=0\) can all hold while \(\mathbb E_\mu\log(1+\|K\|)\ge n\) for every \(n\). Indeed, (a) and (b) give such a sequence of exterior-only tilts at each energy and row. Thus those three hypotheses alone do not imply an \(o(n)\) logarithmic moment. The weight of the pole event under the actual capped distant mark is a separate question.

**Boundary-row correction to (b).** Its literal count “the three fresh sites” is false at an outermost seam row. For example, take \(bn=2\), \(u_1=(1,4)\), \(u_2=(2,4)\) in the radius-four open square. Then \(N_1=\{(0,4),(1,3)\}\). The definition of \(D_{\rm loc}\) in `jc-coupling` (b) uses \(k=|N_1|\). Replace the clause about the fresh potentials with the following.

> Given the exterior, the fresh potentials on \(N_1\) have law \(\mathcal N(0,I_k)\), \(k=|N_1|\le3\), since the conditioning event is exterior-measurable. Their conditional relative entropy is therefore zero, and \(D_{\rm loc}=0\).

## KO1. The finite-edge quadratic form

REPORT40 §3.1 gives the edge test. REVIEW40 §2 gives its explicit constant. In finite volume the Hilbert–Schmidt orthogonal projection \(\mathcal D_V\) onto the energy-diagonal blocks fixes \(H\), including at a degeneracy. Consequently \(\langle H,\mathcal D_V X\rangle=\operatorname{Tr}(HX)=H_{xy}+H_{yx}=-2J\). Cauchy–Schwarz yields \(\|\mathcal D_VX\|_2^2\ge4J^2/\|H\|_2^2\). Each undirected edge contributes twice to the squared Hilbert–Schmidt norm and the diagonal contributes \(\sum_x\sigma^2 v_x^2\). This gives \(\|H\|_2^2\ge2|\mathsf E|J^2>0\) and \(\mathbb E\|H\|_2^2=2|\mathsf E|J^2+|\Gamma|\sigma^2\). Convexity of the reciprocal gives the inequality in the printed direction. In (1) the contraction \(0\le\mathcal D_V\mathcal Q\mathcal D_V\le I\) provides the remaining factor \(e^{-\nu}\). This proves the claimed bound on the averaged quadratic form.

## KO2. A common exceptional set for all cutoffs

REPORT40 §6 gives the word expansion. The channel-level argument appears in REVIEW40 §5 following its one-hop test. Fix the graph, one incident launch edge \(\{x,y\}\), and \(0<b\le1/2\). At each \(N\ge1\) let \(F_N(a)\) be the tested \((x,y)\) matrix entry of the difference on \(\mathsf m_y\). Extend the **real-parameter word series** in \(a\) to complex \(a\). On \(|a|\le R\) its order-\(m\) difference has modulus at most \(2(2DR)^m/m!\), since both Gaussian multipliers and the reduced-hopping factor per hop have modulus at most one. The bound also holds on countable bounded-degree graphs. Locally uniform convergence gives an entire scalar function.

In the one-hop integral of step 5 the normalized weighted average of \(\mathsf g_N+\mathsf G_N(2s)\) is at least \(1/(8N^2)-1/(27N^3)>1/(16N^2)\). The two inputs are \(\mathsf g_N\ge1/[2(N+1)^2]\) and the integrated cosine tail bounded in modulus by \(b/(3\pi^2N^3)\) before division by \(\int w_b\ge e^{-b}\). Using \(e^v-1\ge v\) gives \(|F'_N(0)|\ge b/(48\pi^2N^2)>0\). Thus each set of zeros on a compact positive real interval is finite. Taking the union over intervals \([1/j,j]\) and positive integers \(N\) gives a countable exceptional set. Outside it this one matrix entry distinguishes the two channels at every \(N\). The exceptional set can depend on \(b\) and the chosen graph and edge.

## QM1. Contracting the row in field norm

For the instantaneous bond in REPORT39 §3.G and REVIEW39 G.1 the two launch heights coincide, \(z=1\), and the tilted expectation in `qc-row` (b) is the original Gaussian expectation. Both columns use \(c_L=(ihs)^L/L!\ne0\). Contracting a normalized sample column gives \(\langle\psi_i,\psi_i+g_i(v)\rangle=1+\langle\psi_i,g_i(v)\rangle\). Since \(\|\psi_i\|=1\), the error has squared field norm at most \(\mathbb E\|g_i(v)\|^2\le e_L^2\). The full column has finite rms norm at most \(1+e_L\). The tails of the contraction over horizontal coordinates therefore have field norm bounded by \((1+e_L)\|\mathbf1_{\rm tail}\psi_i\|\to0\). Complex conjugation fixes the constant vector and takes the finite contractions into the prescribed span. Choosing rows above the finite \(C\) and letting \(L\to\infty\) gives the membership since \(e_L=e^{(hs)^2/(L+1)}-1+s\sqrt{2/(L+2)}\to0\).

## QM2. The unrestricted Bell and leakage bounds

Both ranges are correct. In `qm-blocks` (1) at \(m=0\), the kernel conditions are the two transposition symmetries generating the full permutation group, so every feasible \(Y\) is supported on \(\operatorname{Sym}^3\mathbb C^2\). Let \(P\) project there and \(B:y\mapsto\phi\otimes y\). Averaging the three placements of \(y\) gives \(B^*PB=(2/3)I\), hence \(PBB^*P\le (2/3)P\). The two marginals agree on this support. Testing the domination \(\mathcal L(Y)\le\Gamma_0^\circ\) against the Bell complement yields \(\operatorname{Tr}Y/3\le1-\langle\phi,\Gamma_s\phi\rangle\). Maximization gives (a) for every Choi state in the setting.

For (b), the self-adjoint diagonal Hamiltonian has a bounded hopping perturbation of norm at most \(4h\) in scaled units. The Duhamel integral between unitaries has norm at most \(4hu\) for each field at \(0\le u\le s\). Acting on the normalized Bell input and taking the trace norm difference of its pure-state projectors costs at most \(8hu\). On each site input the off-bond vector has norm at most \(4hu\), because the zero-hopping column has zero off-bond part. Average over the two input sites for \(q_0\), and over the time law if needed. The zero-hopping Bell expectation from `j-zero` is \((1+g_s)/2\). Substitution into (a) gives \(b_0\le3(1-g_s)/2+24hs\), and \(q_0\le16h^2s^2\). REPORT39 §3.D and REVIEW39 D.1–2 use the early-time restriction only when extracting a positive defect from these bounds.

To align the bold opening scope sentence with (a) and (b), replace “The statement is made … as \(s\) increases” with:

> The Bell and leakage estimates (a), (b) hold for all \(h,s>0\). Part (c) gives the early obstruction at \(h=2^{-64}\) for \(0<s\le1/2\). Parts (d), (e) give a capacity bound under the joint condition \(1600hs\le g_s^4\) and examples satisfying it.


## TS1. The first equality and the second logarithm

Under (S), `ts-abel` (5) controls every \(0<S\le S_{\max}\). The confinement comparison in step 2 and \(\mathsf f_2<1\) permit division by the positive full plateau. The finite test then bounds the fraction strictly below \(f\) through the endpoint. The first equality exists by `q-confinement` (e), so \(T_f>S_{\max}/\sigma\). Multiplying by \(J\) and using \(hS_{\max}=e^{2H_-}\) gives the strict logarithmic inequality, including when \(h<1\). This verifies step 3 of the node against REPORT41 §3.5 and REVIEW41 step 5.

For step 8 put \(X=d+1\), and use the explicit positive \(c_1\) from (b). By `q-crossing` (c) and (b) of the present node, for all sufficiently large \(d\) at fixed \(W,h,f\),
\[
 c_1\sqrt{d/\log X}\le\log(JT_f)\le C\sqrt{d\log X}
\]
with a finite \(C>0\). The additive \(\log h\) fits the upper bound, and the lower side tends to infinity. Taking another logarithm bounds the result below by \(\tfrac12\log d-\tfrac12\log\log X+\log c_1\) and above by \(\tfrac12\log d+\tfrac12\log\log X+\log C\). Division by \(\log d\) gives the asserted limit. The upper onset can be taken simultaneously for the finitely many launch rows. Its eventual existence suffices here.

## TS2. Growth of \(H_-\) along the size tests

`q-gap` (b) explicitly gives \(H_-^{-1}=O_{W,h}(\sqrt{\log(d+1)/d})\), for the same \(H_-\) defined in (1), at every fixed \(W\ge1,h>0\). Its proof uses the polynomial upper bound on \(\mathsf A_d\). For the radius-\(d^2\) box, \(N=(2d^2+1)W\). Thus \((\log N)/H_-=O_{W,h}((\log(d+1))^{3/2}/\sqrt d)\to0\) while \(H_-\to\infty\), so \(Ne^{-H_-}\to0\). This also holds along the integers satisfying (S). Together with \(D_d(2H_-)\to0\), the two quantitative inequalities of `ts-abel` (5)–(6) give the asserted limits, as in REPORT41 §3.5 and REVIEW41 step 5. Only the deterministic scale assertion from `q-gap` is used here.

## TS3. The missing upper half of the early scale

REPORT41 §3.5 and REVIEW41 step 5 supply the lower coefficient. The matching upper half needs only the definition in `q-crossing` (c), \(\mathsf A_d=2+d+N+\Lambda^{d-1}/\mathsf F_{\rm poly}\ge d+2\). The floor is positive in the range of (b).

**Replacement for the one-sided scale sentence in (c).**

> The upper bound on \(\log(JT_f(d))\) is that of `q-crossing` (c), with \(H_+=O_{W,h}(\sqrt{d\log(d+1)})\). For every \(d\ge d_0\) of (4), the early scale satisfies
> \[
> \frac{2}{\sqrt{1000kB_\nu(p_\sharp+\log\mathsf a_\sharp/\log2)}}
>       \sqrt{\frac d{\log(d+1)}}\ \le\ 2H_-(d)\
> \le\frac{2}{\sqrt{1000kB_\nu}}\sqrt{\frac d{\log(d+1)}} .
> \]

**Addition to proof step 8.**

> The left inequality for the early scale is (b). For the right inequality insert \(\log\mathsf A_d\ge\log(d+2)\ge\log(d+1)>0\) into \(H_-^2=d/(1000kB_\nu\log\mathsf A_d)\) and take square roots.

In the Scope remark, replace “at least of order” and its following parenthesis by the two-sided wording “of order \(\sqrt{d/\log(d+1)}\) by (c)”. The new upper bound is on the early scale \(2H_-\). The physical upper crossing estimate still has its own distance tests.

## ZB1. The cut energy and the escape prefactor

REPORT42 §3.2 and REVIEW42 §2 use the transfer bound on arbitrary finite induced depletions. With \(d=R+1\), the exponent at \(D_1=d-1\) in (3) is at least \(d/(r+2)-1\), including when \(d\le r+2\). Prepending at most four source hops therefore bounds the cavity sum by \(A\nu_{\rm B}^d\), where \(A=4h^s C_s(2r+3)^2/[q(1-q)]\). This bound holds at every real energy and uniformly in the finite graph.

In the proof of `s-rate` (a), the squared band amplitude at each landing is at most \(Y_s(x)^{2/(2-s)}\le Y_s(x)\), and `s-remainder` (c) averages \(Y_s(x)\) with density bounded by \(M\). On \([-K,K]\) the exterior squared norm in expectation thus costs at most \(2KMA\nu_{\rm B}^d\). By `s-remainder` (f), the complementary squared norm is at most \(2e^{-(K-4h)^2/2}\). These are the inputs to `zb-threshold` step 4. Set \(y=d|\log\nu_{\rm B}|>0\) and \(K=4h+\sqrt{2y}>4h\). Minkowski followed by \((a+b)^2\le2a^2+2b^2\) bounds escape by \((4KMA+4)e^{-y}\). Since \(\sqrt{2y}e^{-y/2}\le\sqrt{2/e}<1\) (maximum at \(y=1\)), this is at most \([4M(4h+1)A+4]\nu_{\rm B}^{d/2}\). Substituting \(A\) gives exactly (2).

The finite-volume bound passes to each fixed time by strong resolvent convergence on the finite-support core and bounded convergence in disorder. The right side is uniform in time. For each fixed \(R\), `s-series` (a) identifies the Cesàro retention on \(B_R\) with the expected sum of atomic transition weights there. Sending \(R\to\infty\) gives expected total atomic root mass one. That mass is at most one samplewise, so equality holds almost surely, and translation followed by countable intersection gives pure point type.

## ZB2. Strict lower bounds for the walk multiplier

REPORT42 §3.4 and REVIEW42 §4 use the centered star compression of `zb-obstruction` with \(N=256\). Its quantities \(D_{\rm c},B_{\rm c}^2\) are positive for \(h>0\), hence so is \(\lambda_{\rm c}\). Part (a) gives \(A_m^{1/m}\ge\lambda_{\rm c}\). The input `in-saw2` (iii) states the strict inequality \(\mu_{\rm SAW}>2.625622\). Consequently
\[
  \mu_{\rm SAW} A_m^{1/m}\ \ge\ \mu_{\rm SAW}\lambda_{\rm c}\
     >\ 2.625622\,\lambda_{\rm c}.
\]
The two rounded-down lower bounds for the last quantity thus give strict lower bounds for the first, even if a rounded endpoint were attained. For fixed \(m\), \((N_{mj}A_m^j)^{1/j}\to(\mu_{\rm SAW}A_m^{1/m})^m>1\), which proves the divergence in (c) for its stated constant-weight expansion.

The archived scalar script reproduced the two lower bounds byte for byte. An independent directed calculation of (1) gave \(2.625622\,\lambda_{\rm c}>1.0323570\) at \(10.1\) and \(>1.0019214\) at \(10.60\). It uses the right-endpoint lower sum for \(K_0(h^2)\) on \([0,10]\) with spacing \(1/4096\) and exact factorial ratios for the finite star row. For \(x=h^2\), the substitution \(y=x\sinh v\) gives \(xK_1(x)=\int_0^\infty e^{-\sqrt{x^2+y^2}}dy\). On \(y\le h\) use \(\sqrt{x^2+y^2}\le x+y\), and on \(y\ge h\) use \(\sqrt{x^2+y^2}\le y+x^2/(2h)\). These inequalities give the lower factor \(e^{-h^2}(1-e^{-h})+e^{-h-h^3/2}\) in the calculation. Jensen's walk enumeration enters as the literature input.

## CX1. The ceiling and the exponent of the benchmark distance

The revised sufficient distance in REPORT37 (14) and REVIEW37 accepted statement 2 is **exactly** \(2+\lceil\mathbb H_\sharp^{10^{10}}\rceil+d_0(h,1/2)\). REPORT37 (16) and that same accepted statement give \(\mathsf D\le D_\ast\le\mathsf D^{10^{13}}\) at \(h=1000/2309,\ [p,P]=[4/5,13/10]\). In the benchmark calculation the two source bounds are \(\mathbb H_\sharp\le\mathsf D^{100}\) and \(d_0\le\mathsf D^{31}\), with \(\mathsf D=\exp(\mathsf B^{100})>2\) from `v-bridge` (1). Monotonicity of the ceiling gives the printed first inequality. Set \(m=100\cdot10^{10}=10^{12}\). Then \(2+\lceil\mathsf D^m\rceil+\mathsf D^{31}\le3+2\mathsf D^m\le4\mathsf D^m\le\mathsf D^{m+2}\le\mathsf D^{10^{13}}\). Both the sufficient onset and the outer exponent agree with the sources. The additive \(d_0\) and the ceiling are included.

## CX2. The Hölder cost and the additive constant in the corrector proof

The requested norm reading and the assembly of (2) are correct. Use \(\|g\|_{C^{1/8}}=\|g\|_\infty+[g]_{1/8}\) in projective angular distance. In the integral from `cf-boundary` (5), subtract the test value at the minimum axis. REPORT37 §3.1.3 and REVIEW37 steps 2–3 give errors \(62[g]_{1/8}q^{1/16}\) and \(32\|g\|_\infty q\) for the varying part. The scalar integral gives \(2\log(4/q)\) with error at most \(20q+8q^2(8+4|\log q|)\). This last error is multiplied by \(g(\theta)\) before dividing by \(4g(\theta)\). For \(0<q\le1/4\), \(q|\log q|\le1\) and \(q\le q^{1/16}\), so the normalized total error is at most
\[
 \left(29+\frac{(62/4)[g]_{1/8}+8\|g\|_\infty}{\inf g}\right)q^{1/16}
 \ \le\ 100\left(1+\frac{\|g\|_{C^{1/8}}}{\inf g}\right)q^{1/16}.
\]
The normalized constant test contributes \(\tfrac12\log(4/q)=-Y+\log2\), and the varying part contributes \(I_g(\theta)/(4g(\theta))\). Positivity and the uniform lower bound on \(g\) justify the division also at the vertical axis.

**Required proof repair for the same part (c).** In step 4, substep 3, the node explicitly identifies \(\mathcal Y_0g/(4g)\) with \(\mathsf k_E+\delta_+(E)\). That equality is false. Its left side has stationary mean \(\tfrac12\log2+\tfrac14\mathfrak p_E(I_g/g)\) by the preceding finite-part identity. Its right side has stationary mean \(\log2+\tfrac14\mathfrak p_E(I_g/g)\). REPORT37 §3.1.4 and REVIEW37 step 4 subtract the stationary mean, which gives the correct (3). Replace the text and display from “Taking the stationary mean” through “which is the intercept of (3)” by the following.

> By substep 2, \(\mathcal Y_0g/(4g)=\tfrac12\log2+I_g/(4g)\). Since this function and \(\mathsf k_E\) solve the same corrector equation and \(\mathfrak p_E(\mathsf k_E)=0\), centering the former gives
> \[
> \mathsf k_E(\theta)=\frac{I_g(\theta)}{4g(\theta)}
>                     -\frac14\int\frac{I_g}{g}\,d\mathfrak p_E.
> \]
> Hence the constant term from step 3 satisfies
> \[
> \log2+\frac{I_g(\theta)}{4g(\theta)}
> =\mathsf k_E(\theta)+\delta_+(E),\qquad
> \delta_+(E)=\log2+\frac14\int\frac{I_g}{g}\,d\mathfrak p_E .
> \]
> This gives (3) after adding \(-Y\) and evaluating at \(\theta(z)\).

## CX3. Evenness on the entire tilt disk

In `cr-abel` step 1, substeps 1–2, the **single-variable** perturbation is at each fixed real \(|E|\le1\). The Riesz projection in the circle about 1 has rank one throughout \(|\vartheta|<R_{\rm c}=\mathbb H^{-10}\), and the local logarithm is single-valued with modulus at most one there. This uses the pool of that node with a fixed auxiliary compact \(0<p<P\) (one may take \([1,2]\)). The smaller restriction on \(E\) used elsewhere for a joint expansion about \(E=0\) is unnecessary here.

For small real \(\vartheta\) the real transpose identity of REPORT37 §3.1.1 and REVIEW37 step 1 identifies the two leading eigenvalues. Equivalently, pairing the right eigenfunctions at opposite real tilts, with the coordinate swap applied to the second, gives \((\lambda_E(\vartheta)-\lambda_E(-\vartheta))\) times a nonzero pairing. The two eigenfunctions approach 1 in the stationary representation, so the pairing is nonzero near zero. The difference of the two eigenvalue branches is holomorphic on the connected, reflection-invariant disk and vanishes on a real interval. The identity theorem proves equality throughout the disk. Their normalized logs agree there as well, since both vanish at zero. Cauchy's coefficient bound on circles approaching \(R_{\rm c}\) gives an even tail bounded at \(|\vartheta|\le R_{\rm c}/2\) by \((|\vartheta|/R_{\rm c})^4/(1-(|\vartheta|/R_{\rm c})^2)\le2(|\vartheta|/R_{\rm c})^4\). Thus the radius and the stated quartic estimate are compatible.

## Reproduction

The scratch directory `theory/large_t/reviewT6a_scratch/` contains the independent `check.py`, its output, and the outputs of the six author-script reruns (the check scripts of REPORT36, 37, 39, 40 and 41, and the scalar `constants.py` of REPORT42). The latter output matched `scratch42/constants.out` byte for byte. The independent script checks finite algebra with exact arithmetic and the two centered multipliers by directed interval lower sums. REPORT37's decimal benchmark rerun is floating point. The proof of CX1 uses integer exponents and analytic bounds. No sampled values enter any verdict.

