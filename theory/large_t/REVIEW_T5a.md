# Third supplemental referee report, part a

| Item | Node | Verdict | Statement change? |
|---|---|---|---|
| J1 | `jc-enclosure` | CORRECT | No |
| J2 | `jc-coupling` | CORRECT | No |
| J3 | `jc-criterion` | CORRECT | No |
| J4 | `jc-rectangle` | CORRECT | No |
| R1 | `cr-ordinary` | CORRECT | No |
| R2 | `cr-uniform` (a) | CORRECT AFTER REPAIR | Yes, include the fixed-multiplier onset and specify the uniform bounds |
| R3 | `cr-conditional` | CORRECT | No |
| R4 | `cr-uniform` (b), (c) | CORRECT | No |
| R5 | `cr-discard` | CORRECT AFTER REPAIR | No, use the actual domination of the bare tests in the proof |
| R6 | `cr-abel` (A) | CORRECT | No |

## J1. The absolute switch error and the relative error in (4)

REPORT35 §3 steps 1–2 and REVIEW35 §1.1 distinguish the absolute moment bound from the moment divided by \(b_*^m\). The fourth term in (4) follows from \(b_*=4M\ell e^{-\ell}>h=e^{-\ell}\) on the stated range:
\[
 \frac{\ell^{14}e^{-2\ell(m+1)}}{b_*^m}
 =\ell^{14}(4M\ell)^{-m}e^{-\ell(m+2)}
 \le \ell^{14}e^{-\ell(m+2)}
 \le \ell^{14}e^{-\ell(m+1)}.
\]
Display (4) is an upper bound and uses this last estimate.

The proof of `r-switch` (1) applies at \(j=m\) by its internal inequalities. At \(m=\lfloor\ell/40\rfloor\) one has \(N\le(2m+1)^2\le\ell^2\), \(4h<\ell\), and \(\ell\le D_*=\ell(m+1)\le\ell^2/16\). With \(K=e^{-4D_*}\) and \(u=K^4\), \(8K^2<1\) and \(3Nu(\ell+3u)<\log 2\). The conditional Gaussian mean argument and the `s-cesaro` factorial-moment argument for the gap bound use only the Gaussian finite graph and the displayed bounds on \(N\) and the hopping norm. The pole comparison costs \(u^{\tilde s-s}=e^{16(m+1)(1-\ell^{-1})}\). The four additive costs in `r-switch` step 5 have exponential factors \(e^{-4D_*},e^{-\ell^2/2},e^{-\ell^2/4},e^{-3D_*}\) and coefficients with sum at most \(51\ell^{10}<\ell^{14}\). Each exponential factor is at most \(e^{-2D_*}\). This justifies reusing the proof at the wider radius.

The unique \(m\)-hop axial path and the other paths of length at least \(m+1\) are the geometry of `r-upper` step 1 with the new radius. If the translated vector is good at the enlarged thresholds, every sea detuning there is at least \(e^{-24\ell/25}/1024>6u\). Translating back by at most \(3u\) multiplies the reciprocal products by at most \(2^t\) for \(t\) sites. The detuned segment norm divided by \(\sqrt{m+1}\) grows by at most \(3u\), so \(\sqrt{512}+3u<32\) gives the original segment threshold. This proves the event inclusion required by the switch.

At \(\tilde s=1-\ell^{-1}\), `b-inputs` (a) gives \(c_{\tilde s}\le2\ell\) for each path site at either variance, and \(h^{\tilde s}=eh\). The sea failure is independent of the straight path variables and costs \(Ne^{-12\ell/25}\) by the Gaussian half moment from `b-inputs` (c) and the count \(N4^{t-1}\), with \(\sum_{t\ge1}4^{t-1}(2/32)^t=1/12\). The segment failure costs \(e^{-120(m+1)}\) by the variance-two likelihood bound. All longer paths cost at most \(4\ell(8e\ell h)^{m+1}\) since \(8e\ell h<1/2\). After applying the switch and dividing by \(b_*^m\), the two polynomial coefficients before bounding the short and long terms are at most \(200\ell^3N\) and \(400\ell^3\), respectively. Both fit \(\ell^{10}\). Use \(8e\ell h/b_*<14\), \(16+\log14<19\), and \(8e\ell h<e^{-\ell+2\log\ell}\) to obtain the first three summands in (4).

For the last inequality in (4), \(m+1\le \ell/40+1\), \(m+1>\ell/40\), and \(12\log\ell+19<\ell/1000\) give upper bounds on the four logarithms of \(-\ell+\ell/1000+19\ell/40\), \(-\ell/250\), \(\ell/1000-101\ell/40\), and \(14\log\ell-\ell\), respectively. All are at most \(-\ell/250\), and \(\log4<\ell/1500\) finishes the bound. The endpoint log test follows from \(\log(10^7)<16.2\) and extends by monotonicity of \((12\log\ell+19)/\ell\).

## J2. The coupling constants and the criterion

The determinant-moment bound of step 3 is valid as worded. Indeed
\[
 \|X\|\le\sum_{i\in N_1}|v_i|+(|E|+4h)
        +\sum_{\text{at most }144\text{ pairs}} h^2|G_{\mathsf F_0,ij}|.
\]
For \(1\le k\le3\), \(|\det X|^{1/8}\le\|X\|^{k/8}\le1+\|X\|^{3/8}\). The same bound includes the empty determinant. Jensen gives \(\mathbb E|v_i|^{3/8}\le1\). With distinct \(i,j\), the two-site scalar-mean argument of `b-upper` step 9 conditions on the difference and the other sites. The independent mean has variance \(1/2\), so the sum over the two poles costs \(2[1+2\sqrt2 M/(5/8)]<6\). The one-pole estimate for a diagonal entry also fits 6. This argument uses the one- or two-site Schur complement at the fixed real energy, and it has no small-\(h\) condition. Subadditivity at \(3/8\) applied to the displayed bound gives \(1+3+6^{3/8}+144\cdot6<870<900\), using \(6^3<2^8\). The grouping places \(|E|+4h\le6\) in one term. This is the bound in REPORT35 §4 step 2 and REVIEW35 §3.

For each allowed row, `sr-resampling` (1) applies with the full open square, the adjacent seam pair, and the prescribed launch and target on the two sides. Its constant is \(1/(40\cdot16^4)\). With the squared port-normalised norms \(U,V\ge1\) one has \(UV/(U+V)\ge1/2\), giving \(1/(80\cdot16^4)\) before \(Z\,\mathbb E_\mu |g|\). The cap gives \(e^{-17n^\alpha/8}\). The entropy bound in step 6 with (4) and Jensen give \(\mathbb E_\mu |g|\ge h\,7^{-16}e^{-\mathsf Bn^\alpha}\), since the cost from the conditional fractional moment is \(16\log7\). The mass comparison in `sr-window` (b), (e) ensures the denominator in the ratio is positive at \(n\ge n_0\). The first hypothesis (4) supplies the remaining factor \(e^{-\mathsf A n^\alpha}\), so (5) has exactly the constant in the implication following REPORT35 (4.3) and in REVIEW35 §3.

For the application in step 9, set \(C=\mathsf A+\mathsf B+17/8\) and \(c_0=\log(80\cdot16^4\cdot7^{16}/h)>0\). Then \(U(n)=Cn^\alpha+c_0\ge0\), and (5) supplies the inequality for every \(n\ge n_\ast\ge n_0\) and both multipliers on the original squares at the same energy. The supremum in `jc-criterion` (1) is attained at \(v=2^jk\), since \(Cv^{\alpha-1}+(c_0+\log2048)/v\) is nonincreasing. Consequently
\[
 \mathcal D(k)=\frac{Ck^{\alpha-1}}{2(1-2^{\alpha-1})}
                 +\frac{c_0+\log2048}{k}\longrightarrow0.
\]
All hypotheses of `jc-criterion` (a) hold under the two hypotheses (4) of `jc-coupling`. The rate conclusion has those hypotheses.

## J3. The length interpolation and the geometric sums

REPORT35 §7 step 2 and REVIEW35 §6 use the covering from `sr-criterion` step 3. In the preceding iteration, `sr-window` (b), (e) apply at \(n,bn\ge n_0\) and contribute \(Q_{bn}\ge Q^\square_{bn}/2\) and \(\int_I q_n^b\ge4^{1-2b}Q_n^b\). Thus the per-step cost constant is \(\log(2\cdot4^{2b-1})\le\log2048\). The induction bound holds for every \(v=k2^a3^c\) with \(a,c\ge0\).

For each fixed integer \(H_1\ge2\), two of the \(H_1+1\) fractional parts lie in one bin. This gives \(1\le j_1\le H_1\) with \(0<\epsilon=\|j_1\log_23\|\le1/H_1\). Positivity follows because \(3^{j_1}\) is never an integer power of 2. The residues \(i j_1\log_23\bmod1\), \(0\le i\le\lfloor1/\epsilon\rfloor\), run through one turn in increments of \(+\epsilon\) or \(-\epsilon\) and leave a closing gap of at most \(\epsilon\). Choose \(c=i j_1\) from a residue at clockwise distance at most \(\epsilon\) from \(\log_2(n/k)\bmod1\). For \(n\ge k3^{j_1\lfloor1/\epsilon\rfloor}\), \(a=\lceil\log_2(n/k)-c\log_23\rceil\) is nonnegative. Then \(0\le\log_2(v/n)\le\epsilon\), including a wrap through residue zero. Nesting of the lattice half-plane implies \(L_n\le L_v\). The bound on \(L_v/v\) is nonnegative, so \(L_n/n\le2^{1/H_1}(L_k/k+\mathcal D(k))\). First take the upper limit in \(n\) with \(k,H_1\) fixed, then send \(H_1\) to infinity. The sum defining \(\mathcal D\) is nonincreasing in \(k\), so a finite value yields finiteness at every larger \(k\). The hypothesis of convergence to zero gives the stated bound along a subsequence realising \(r_-\).

For a pure power \(U(v)=Cv^\alpha\) the two sums have first terms \(Ck^{\alpha-1}\) and \((\log2048)/k\) and ratios \(2^{\alpha-1}\) and \(1/2\), respectively. Including the common prefactor \(1/2\) gives exactly \(Ck^{\alpha-1}/[2(1-2^{\alpha-1})]+\log2048/k\), including \(C=0\) or \(\alpha=0\).

## J4. The conditional law of the seam variables

The ports and far sites specified in `jc-rectangle` are the same-row endpoints of the two detached blocks of REPORT35 §5. At fixed exterior and fixed other seam variable of one side, `b-inputs` (b) integrates the source-port Gaussian. With \(u=(1,w)\) the root-normalised vector on that side and \(x\) its far endpoint, the weight is \(\rho(E+h\sum_{j\sim u_i}w_j)|u_x|^2/\|u\|^2\). The weight is between zero and \(M\), and it depends on the other seam potential of that side. The product \(w_r\) is therefore a function of the four fresh variables that is constant in the two source-port coordinates.

At the central configuration the left and right exterior null vectors have equal and opposite transverse signs, respectively. Their near and far corner amplitudes have equal moduli. For source amplitude 1, the survivor's amplitude is \(-1\) on the left and \(+1\) on the right. In the survivor's equation \(hx_{\rm near}=(v_c-E)s_c-h\), variation in \(v_c\) fixes a corresponding multiple of the exterior null mode. Consequently the detached amplitude at \((1,r)\) on the left or \((2n,r)\) on the right is affine in \(v_c\) with slope of modulus \(1/h\). Its modulus is at least \(1/(2h)\) on a subset of length at least one of \([-1,1]\). The resolvent change bound \(2\mathcal A_1^2\delta\), multiplied by the port vector norm at most \(2h\), gives a far amplitude at least \(1/(4h)\) on the same set throughout the exterior box. The root-normalised squared norm is at most \(1+16h^2\mathcal A_1^2\) and the Gaussian argument has modulus at most \(|E|+8h^2\mathcal A_1\). Integrating the other seam potential on the length-one set gives the lower bound \(u_\ast\) in (2) for each detached mean.

The two side weights involve independent fresh variables given the exterior. Thus \(w_r\le M^2\) and \(\mathbb E[w_r\mid{\rm exterior}]\ge u_\ast^2>0\) throughout \(\mathfrak B\). The conditional law induced by the product tilt is exactly \(w_r/\mathbb E[w_r\mid{\rm exterior}]\) against the original seam law, as used in REVIEW35 §4 steps 4–5. It gives the same row-conditional law whether the joint change of measure also reweights the exterior marginal or leaves it at the Gaussian law. The uniform bound throughout \(\mathfrak B\) carries over after averaging over either exterior law conditional on \(\mathfrak B\). The Gaussian tail \(8e^{-b^2/2}\) thus grows by at most \(M^2/u_\ast^2\). Both probabilities are at most \(p_0/2\) with the stated \(b\). The symbolic checks use the coupling of `sr-resampling` and confirm its cancellation and the far-amplitude slopes at both rows of the two small rectangles.

## R1. The ordinary error and the first crossings

REPORT34 §3.6 and REVIEW34 §3 use the weaker moment bound kept by the audit. By the Laplace change of variables in `u-riccati` (c) and its proof, with \(\nu\) as in the node,
\[
 \int y^k\,d\nu=\frac{1}{k+1}
 \frac{Q_d^{\rm A}((k+1)(h/2)e^{-\xi s_h\sqrt d})}{Q_d(\infty)}.
\]
Write \(H=\mathbb H(h,p/2,2P)\) and \(L=L_d\). At the claimed onset \(L\ge H^{10^8}\), \(s_h^{-1}\le H\), \(H^{-1}\le p/2\), and \(k+1\le d\) for \(k\le N\). Since \(\log d\le4d^{1/4}\) and \(d^{1/4}\ge L^{2500}\), the shift of \(\xi\) is at most \(4HL^{-2500}<p/2\). The derivative bound from `cr-abel` step 4, substep 3, at the enlarged interval is \(100H^2\sqrt{v_h}/c_\infty\). With \(1/c_\infty\le2H^2\) and \(\sqrt{v_h}/s_h=1/2\), it gives a CDF error at most \(400H^4L^{-2500}\le L^{-1/2}\). Part (b) of `cr-abel` applies directly on that enlarged interval. The moment error is therefore at most \(2L^{-1/2}\), and \(\nu\) has mass at most \(1+L^{-1/2}\le2\).

For \(a=e^{-1}\) and \(w=N^{-1/4}\), (A) gives \(N>6^4\), hence \(w<1/6<a/2\). The two ramps from the node enclose \(\mathbf 1_{[a,1]}(y)/y\). Each changes the reference integral against \(F(\xi)\,dy\) by at most \(2ew\), since it differs on an interval of length \(w\) and is bounded by \(2e\). Its Lipschitz bound is \(2e/w+4e^2\). The Bernstein approximation costs at most this Lipschitz bound divided by \(2\sqrt N\) in supremum, via the binomial variance bound, and the combined measure mass costs at most 3. The absolute sum of the coefficients of the \(j\)-th Bernstein basis polynomial is \(\binom Nj 2^{N-j}\), so the moment error costs at most \(4e\,3^NL^{-1/2}\). By the definition of \(N\), \(3^N\le L^{1/8}\). Also \(L^{-3/8}\le 3^{-3N}\le N^{-1/4}\) for \(N\ge1\). Dividing the total error by \(w\) bounds it by \(5e+6e^2w+4e<100\), since \(e<3\) and \(w<1/2\). Thus the weaker audited moment bound proves (a).

For (b), the proof of `ch-crossing` with the common \(\epsilon=f_\star/(100e)\) gives the bound \(f_d(T)\le5e\epsilon<f_0\) all the way to \(JT=e^{c_{\rm cross}\sqrt d}\). At the late mean time \(JT=e^{C_{\rm cross}\sqrt d}\) the Abel fraction is at least \(1-14\epsilon\), and the portion of its running-mean representation from \(x>e^{\sqrt d}\) is at most \(\epsilon\). If the running fraction stayed below \(f_1\) up to \(JT=e^{(C_{\rm cross}+1)\sqrt d}\), the Abel fraction would be at most \(f_1+\epsilon<1-14\epsilon\). Continuity, which follows from the strongly continuous dynamics and bounded populations, then gives first equalities at every level of \([f_0,f_1]\) within the stated time bounds. The choice of \(p,P\) contains both the scaled first times and the target quantiles.

The paired series terms of `l-sqrt` have derivatives \(8j^2z(4j^2z^2-3)e^{-2j^2z^2}\), nonnegative for \(z\ge1\). The \(j=1\) term gives the first entry of (Q) there. Dividing \(c_a\) by \(c_\infty\) in `ch-local` (7) with \(a=z\sqrt{v_h}\) yields
\[
 F(z)=\sqrt{2\pi}\,\pi^2z^{-3}\sum_{r\ge1}r^2e^{-r^2\pi^2/(2z^2)}.
\]
Differentiation gives the node's reciprocal series for \(F'\). At \(z\le1\) every term is positive, and the \(r=1\) term dominates the second entry of (Q) on \([p,P]\). Termwise differentiation is valid on compact positive intervals by the Gaussian majorants. This proves (Q) even when \([p,P]\) lies entirely on one side of 1. Apply (a) at the exact first equality and then use the mean-value theorem on \([p,P]\) to obtain the claimed error \(100N^{-1/4}/q_{p,P}\).

## R2. The uniform onset for a fixed multiplier

REPORT34 §3.7 step 1 and REVIEW34 §4 establish local boundedness of the constants in (A). The accepted statement 4 of REVIEW34 also refers to item 2, whose fixed-multiplier assertion has a second threshold. Part (d) of `cr-abel` uses the effective argument \(\xi-\log u/(s_h\sqrt d)\) and requires \(1+(2|\log u|/(p s_h))^2\) in addition to the enlarged onset. The onset printed in `cr-uniform` (a) has no \(u\) in it. The comparison of shifts cannot be deduced for every fixed \(u>0\) from that printed bound alone. From the closed variance bound of `cr-abel` (1), \(v_h\ge1/(18\mathsf B)\). The cutoff \(\mathsf K\) of `ch-crossing` (1) is locally bounded, and `v-bridge` (1) bounds \(\mathsf B\) on each positive compact by using the compact maximum of \(\mathsf K\), \(h_+\) in the shell prefactor and \(h_-\) in its Gaussian tail. Thus \(s_h\) has a positive uniform lower bound.

**Replacement for part (a) through the sentence on local uniformity.**

> Let \(0<h_-\le h_+<\infty\) and \(0<p<P<\infty\). All suprema in this part are over \(h\in[h_-,h_+]\). The onsets \(d_1(h,p,P)\), \(d_1(h,p/2,2P)\) and \(d_0(h,1/2)\) are bounded there. Set
> \[
> D_{\rm comp}=\max\{\sup_h d_1(h,p,P),\ \sup_h d_1(h,p/2,2P)\},
> \qquad s_-=\frac{2}{\sqrt{18\sup_h\mathsf B(h,\mathsf K(h))}}>0 .
> \]
> For \(d\ge D_{\rm comp}\), parts (a)–(c) of `cr-abel` and part (a) of `cr-ordinary` hold simultaneously for all such \(h\) with the bounds of those parts. For a fixed \(u>0\), part (d) of `cr-abel` also holds simultaneously for
> \[
> d\ \ge\ \left\lceil\max\left\{D_{\rm comp},
> 1+\left(\frac{2|\log u|}{p s_-}\right)^2\right\}\right\rceil .
> \]
> The shifted target in (d) has the common error \(L_d^{-1/2}\). With target \(F(\xi)\), the additional uniform error is
> \[
> \frac{50|\log u|}{\sqrt d}
>       \sup_h\frac{\mathbb H(h,p/2,2P)^2}{c_\infty(h)} .
> \]
> In the bracket (c) a common displacement is obtained by replacing \(s_h\) in \(\Delta_d\) by \(s_-\) and \(|\log(2/h)|\) by \(\max\{|\log(2/h_-)|,|\log(2/h_+)|\}\). These bounds give local uniformity of the convergences in \(h>0\).

**Replacement for the last sentence of proof step \(\langle2\rangle4\) of \(\langle1\rangle1\).**

> The bound \(v_h\ge1/(18\mathsf B)\) gives \(s_h\ge s_-\). Thus at the stated multiplier onset one has \(|\log u|/(s_h\sqrt d)\le p/2\), and both thresholds of `cr-abel` (d) hold. Its unshifted error simplifies as stated because \(s_h=2\sqrt{v_h}\), and \(1/c_\infty=\sqrt{2\pi}\,v_h^{3/2}/2\) is bounded on the compact by step \(\langle2\rangle2\). Monotonicity of \(F\) gives the common bracket from the larger displacement. The uniform ordinary bounds follow from the common onset and the confinement and density estimates just proved.

## R3. The Abel tail at mean time \(2T\)

REPORT34 §3.9 step 2 and REVIEW34 §6 use the enlarged \(\xi\)-interval. Their estimate follows directly from `cr-abel` (b). It also satisfies the conditions of (d) at \(u=1/2\). In fact with \(H=\mathbb H(h,p/2,2P)\), step \(\langle2\rangle1\)'s coordinate shift is bounded by
\[
 \frac{2\log d}{s_h\sqrt d}\le8H L_d^{-2500}<H^{-1}\le p/2 .
\]
Here (A) gives \(L_d\ge H^{10^8}\) and \(d\ge2\). This puts the effective argument at \(Td^{-2}\) in \([p/2,2P]\). At \(2T\) the argument is \(\xi+\log2/(s_h\sqrt d)\in[p,P+p/2]\subset[p/2,2P]\). Moreover \((2\log 2/(p s_h))^2<d(\log 2/(2\log d))^2\le d/4\), so \(d\ge1+(2\log2/(p s_h))^2\) already. The three Abel fractions, at mean times \(T,Td^{-2},2T\), are at most \(1+L_d^{-1/2}\le2\).

For the tail estimate, write \(A(T)\) for the Abel fraction of mean time \(T\). The positive Laplace representation used in `u-riccati` gives \(A(T)=\int_0^\infty y e^{-y} f_d(yT)\,dy\) by integrating the running mean. The same representation gives \(f_d(T)\le e A(T)\) by restricting the original Laplace integral to \([0,T]\). Therefore
\[
 \int_{d^2}^\infty y e^{-y}f_d(yT)\,dy
 \le e^{-d^2/2}\int_0^\infty y e^{-y/2}f_d(yT)\,dy
 =4e^{-d^2/2}A(2T)\le8e^{-d^2/2}.
\]
The two tails of \(|f_d(yT)-f_d(T)|\) cost together at most \(3e d^{-4}+8e^{-d^2/2}+2e(d^2+1)e^{-d^2}\). For \(x=d^2\ge1\), \(x^2e^{-x/2}\le16e^{-2}\) and \(x^2(x+1)e^{-x}\le2x^3e^{-x}\le54e^{-3}\), so the cost is at most \((3e+236e^{-2})d^{-4}<100d^{-4}\). On the central interval the integral of the log-time derivative under (O) costs at most \(3K_0d^{-\beta}\), since \(\int_0^\infty y e^{-y}|\log y|\,dy\le1/4+2\). Adding the error \(L_d^{-1/2}\) of the Abel fraction at \(T\) gives the stated bound and onset.

## R4. The two cutoff regimes

In `ch-crossing` (1), \(\gamma_\flat=\min(1/4,h\rho(1+h)/2)\). The second branch is active at both ends, and at zero gives \(\gamma_\flat/h\to\rho(1)/2=g_\ast\). Its second minimum always selects \(u_\ast=\gamma_\flat^4/[2^{16}(1+h)]\), since \(\gamma_\flat\le1/4\). Consequently \(2h/u_\ast=2^{17}h(1+h)\gamma_\flat^{-4}\). The logarithm in the cutoff square root is
\[
 \log\bigl(128\sqrt{2(1+h)/u_\ast}/\gamma_\flat^2\bigr)
 =\tfrac{31}{2}\log2+\log(1+h)-4\log\gamma_\flat.
\]
It is \(O(\log(1/h))\) at zero and \(O(h^2)\) at infinity. The term \(2h/u_\ast\) is of order \(h^{-3}\) at zero and grows exponentially in \(h^2\) at infinity. Hence \(\mathsf K\sim2^{17}h(1+h)\gamma_\flat^{-4}\) at both ends and \(\mathsf K/(1+h)\to\infty\).

The definitions used here are those of `v-bridge` (1), used in the cylinder constants of `ch-local` and reproduced in `ch-crossing` (1). For the actual cutoff, the shell split at \(j=4+4(\mathsf K+1)/h\) gives polynomial growth of \(\mathsf U\) in \(1+h+h^{-1}+\mathsf K\). Above the split, \(h(j-1)-\mathsf K\ge hj/4\), and \(e^{-h^2j^2/32}\le18!32^{18}h^{-36}j^{-36}\) makes the degree-34 polynomial summable. Thus \(\log\mathsf U=o(\mathsf K^2)\) at both ends. The active branch of \(a_\ast\) there gives
\[
 \log a_\ast^{-1}=20\log10-6\log(hM)+3(\mathsf K+200h)^2\sim3\mathsf K^2.
\]
Since \(\mathfrak g=6\log202\) is constant, \(\log\log\mathsf D=100\log\mathsf B\sim6000\mathsf K^2\). Substituting the small-\(h\) cutoff equivalent proves the \(h^6\log\log\mathsf D\) limit in (c), with the constant \(6000(2^{17}g_\ast^{-4})^2\).

Part (b) instead uses the fixed auxiliary cutoff 1. In \(h^{35}(\mathsf U-1)\) the summand with mesh \(h\) is the stated polynomial \(100(1+h)^6(2x+2h)^6(x+2h)^{28}\) at \(x=hj\), times \(e^{-((x-h-1)_+)^2/2}\). On a cell \([h(j-1),hj)\), \(hj\) exceeds the cell coordinate by at most \(h\), so the majorant \(10^8(3+x)^{34}e^{-((x-2)_+)^2/2}\) holds for \(0<h\le1\), with \(x\) the cell coordinate in the majorant. The pointwise limit is \(6400x^{34}e^{-((x-1)_+)^2/2}\). The \(a_\ast^{-1}\) term is of order \(h^{-6}\) at zero and is dominated by the shell term of order \(h^{-35}\). Taking \(\log\mathsf D=\mathsf B^{100}\) gives the power \(35\cdot20\cdot100=70000\), the prefactor \(10^{6\cdot100}\) and the power \(20\cdot100=2000\) on the integral. The same active branch at large \(h\) gives the displayed \(a_\ast^{-1}\) exactly at cutoff 1. These computations match REPORT34 §3.7 steps 2–3 and REVIEW34 §4. The plateau comparisons in `ch-crossing` (3) enter the compact boundedness in part (a). The cutoff equivalents use only the explicit constants.

## R5. The discard events and the range band

The first reading follows for \(m=n-1\ge18\) from the distinct endpoint terms of the denominator. One has
\[
 W_m\le\frac{e^{S_m}}{1+e^{2S_m}}\le \min(e^{S_m},e^{-S_m})=e^{-|S_m|}.
\]
The displacement of the lifted walk in `ch-local` (b) is exactly \(S_m=\sum_{i=1}^m\log\mathsf L_i\) for the stochastic path in `ch-shear` and `ch-plateau` (b). Its density is bounded by \(C_b/\sqrt m\) after integrating out the terminal angle against the stationary angular probability. This gives the discard probability in (2) for each initial angle.

The second reading follows from the actual multiplier in `ch-shear` (1)–(2). The Poisson convolution is at most \(M\) because its kernel has mass one, the other Gaussian factor is at most \(M\), and the nonnegative lead terms give \(\mathfrak N_z\ge\mathfrak D\). Hence \(\mathfrak B_z\le M^2R_1^2e^{S_m}/\mathfrak D\). Together with \(0\le\mathfrak B_z\le2M^2W_m\) and the Doob ratio bound \(\sup g_E/\inf g_E\le\mathfrak G_{\rm r}\), integrating the sum of the two indicators costs at most \(3M^2\mathfrak G_{\rm r}n^{-5}\) before \(\pi h\mu_E^m\). These conclusions agree with REPORT34 §3.1 and REVIEW34 §1.

Part (c) takes fixed \(x\in\mathbb R\), \(a>0\) and \(0<\delta'<a\), as in `ch-profile` proof of (a). The two depths are \(a-\delta'\) and \(a+\delta'\) in units of \(\sqrt m\), so their CDF arguments are \((a-\delta')/\sqrt{v_h}\) and \((a+\delta')/\sqrt{v_h}\) by `ch-local` (7). The scaled comparison is obtained by multiplying the Abel density bound by \(m^{3/2}/\mu_E^m\) at \(E=x/\sqrt m\), where \(|E|\le1\) eventually. Continuity of the limiting CDF makes endpoint inclusion immaterial.

The sentence in step 5 saying that both bare tests are dominated by \(\mathfrak t\) needs the factor \(\mathfrak G_{\rm r}\). In the normalization \(\int g_E\,d\mathfrak m=1\), \(g_E\) is nonconstant: at initial angle zero the unweighted inverse-stretch kernel has \(K_E1(0)=1\) while \(\mu_E\le\mathsf b_\sharp<1\) by `ch-crossing` (b). The function \(K_E1\) is continuous by the integrable bound \(1/\mathsf L\le2+|a|\). Thus \(g_E\) cannot be 1 almost everywhere, and the normalized \(g_E\) takes values below 1 on a set of positive measure. The parameter-dependent test version of `ch-local` (d) allows the factor, and its range comparison in (e) extends to these tests by scaling. The needed uniform convergence follows from the sup norm convergence of \(g_E\) and the lower bound in the cylinder definitions. This is the uniform domination used in `ch-profile` step \(\langle2\rangle3\).

**Replacement for proof step \(\langle1\rangle5\).**

> Set \(f_E=\mathfrak t/(g_E\circ\mathcal C_{\rm s})\) and \(\widetilde f_E=\mathfrak t/g_E\). At fixed angular path the product of the two boundary tests' height factors and all soft killings is \(e^{2y+S_m}\exp[-e^{2y}\sum_{j=0}^m e^{2S_j}]\), where \(y\) is the initial height. Its integral in \(y\) is \(W_m/2\). Inserting the stationary angular density \(g_E(g_E\circ\mathcal C_{\rm s})/\mathfrak Z_E\) then recovers the open integral (1) with Doob ratio \(g_E(\theta_0)/g_E(\theta_m)\). Therefore the bound \(\mathfrak B_z\le2M^2W_m\) in `ch-shear` (a) gives \(2\pi hM^2\mu_E^m\mathcal O_m(\mathsf X_m)\).
>
> Both \(f_E,\widetilde f_E\) are bounded by \(\mathfrak G_{\rm r}\mathfrak t\), and their ratios to \(\mathfrak t\) converge uniformly to the corresponding ratios at zero. Apply `ch-local` (d), (e) at \(E=x/\sqrt m\) for the two fixed depths \(a\pm\delta'\), \(0<\delta'<a\). By continuity of \(F\) the difference gives the strictly intervening band as well. The measure \(\Upsilon_0\) is invariant under \(\mathcal C_{\rm s}\), so \(\langle f_0,\mathfrak H\rangle_{\Upsilon_0}=\langle\mathcal C_{\rm s}\mathfrak H,\widetilde f_0\rangle_{\Upsilon_0}=B_{\rm op}\). Multiplication by \(2\mathfrak Z_E\), then by \(2\pi hM^2\), gives (3) as the limit of \(m^{3/2}\mu_E^{-m}\) times the upper bound.
>
> In the physical test (2) of `ch-plateau`, the product of the Gaussian density and the norm exponential is bounded by \(M\) and is strictly below \(M\) away from the angular zeros of the exponent. The boundary measure \(\mathfrak H\,d\Upsilon_0\) assigns zero mass to those angles. The physical pairing is positive by `ch-plateau` (d), so \(0<\mathfrak P_h<MB_{\rm op}\). Continuity of \(F\) gives the vanishing band bound as \(\delta'\downarrow0\).

## R6. The onset (A) and the imported constants

The prescription matches REPORT34 §2 term by term and uses the definitions identified in REVIEW34 §2.5. The node starts the sum at \(10^8\). It includes each of the 16 entries in the first source list and each of the 19 in the second once, together with the two Gaussian expressions.

| Entries in `cr-abel` | Definition checked |
|---|---|
| \(h,h^{-1},p^{-1},P,\underline a^{-1},\overline a,v_h,v_h^{-1}\) | The same elementary entries as \(h,1/h,1/p,P,1/A,U,v,1/v\) in REPORT34. The formulas are \(\underline a=\min(1,p\sqrt{v_h}/8)\) and \(\overline a=8(1+P)(1+\sqrt{v_h})\). The positive spectral parameter \(v_h=(\log\Lambda)''(0)\) is from `v-curvature`. |
| \(\mathsf K,\gamma_\flat^{-1},c_E^{-1},V,C_\ast\) | `ch-crossing` (1) and the definition of \(c_E\) following (2). The symbol \(c\) in REPORT34 (A) is specifically the compact energy Gaussian comparison constant \(c_E\), with the normalizing factor \((1-m_\ast^2)/(256h^2)\). |
| \(\mathsf B,\mathsf D\) | `v-bridge` (1) at the same \(\mathsf K\), as reproduced in `ch-crossing` (1), with \(\mathsf D=\exp(\mathsf B^{100})\). |
| \(\mathsf b^{-1}\) | `u-transfer` (c), \(\mathsf b=2Mh\Lambda(0)\), the chain base. |
| \((1-\mathsf b_\sharp)^{-1},(1-q)^{-1},\mathfrak L,\mathfrak L_{\rm c},\upsilon_h\) | `ch-leads` (1)–(3), with \(q=\sqrt{\mathsf b_\sharp}\) and the lead envelope at this \(\mathsf K\). |
| \(\mathfrak c_h^{-1},\mathfrak c_h\) | `ch-plateau` (6), the positive constant for \(d^2Q_d(\infty)/\mathsf b^{d-1}\). If desired, `ch-crossing` (3) and that limit give respective bounds \(Ve^{1/2}/2\) and \(1+2V\sqrt{\pi/c_E}/(1-\mathsf b_\sharp)\), as allowed by the sources. The node keeps both original entries. |
| \(\mathfrak G_{\rm r},\mathfrak L_9,C_b,C_F,C_A,C_2,C_3,C_4,k_1,\widehat{\mathsf W}_{\rm c},\widehat{\mathsf C}_{\rm tr}\) | The cylinder definitions and (2)–(3) of `ch-local`, with \(\mathfrak G_{\rm r}=\mathsf U/(2a_\ast)\) and the hatted constants uniform over \(\lvert E\rvert\le1\). |
| \(C_5\) | `ch-shear` (3), at the same cutoff \(\mathsf K\). |
| One-step integral | \(h\rho((h\lvert a\rvert-1)_+)(2+\lvert a\rvert)^4\) integrated over the real line. The offset is \(1\) as in REPORT34. The imported constants use \(\mathsf K\). |
| Gaussian product | \((1+\underline a^{-1}+\overline a+1/v_h+v_h)^{20}\) times \(1+\sum_{j\ge1}(1+j)^8 e^{-\pi^2v_hj^2/(8\overline a^2)}\), with the same powers, denominator and summation start. |

All these definitions are in accepted nodes or in the prescription itself. At every fixed \(h>0\) and \(0<p<P<\infty\), the denominators are positive and the integral and series converge. The other term in (A) is precisely \(d_0(h,1/2)\) of `ch-crossing` (2) evaluated at \(f=1/2\). The additive \(2\), the ceiling on \(H^{10^{12}}\), and the addition of that \(d_0\) all survive. For \(d\) at the resulting threshold, \(m\ge d-1\) gives \(m^{1/10000}\ge H^{10^8}\) because \(10^{12}/10000=10^8\). This supplies the slack cited in REVIEW34 §2.5, for example \(10^4H^{400}<L^{1/100}\). There is no reduction of a coefficient or of a threshold exponent in the transcription.

## Checked computations

`reviewT5a_scratch/check.py` records independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents. I reran the author and referee checks for REPORT35, and the author certificate and archived floating-point diagnostic for REPORT34. The diagnostic remains deterministic floating point without certification and gives no evidence about the effectiveness of (A) at the diagnostic distances. All computations ran on one core per process at nice level 10.
