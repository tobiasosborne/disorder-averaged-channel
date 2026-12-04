# y-quadrature

## Verdict

REVIEW19 summary table (line 10), item 4: "Quadrature and marked-law test: **CORRECT** as a conditional reduction. **NOT PROVED** for the full comparison. The positive quadrature, logarithmic bound, sufficient implication of (17) and equivalent expectation test are proved. The lower bound in (17) at arbitrarily small $b$ remains open." Detailed verification: \S5 (lines 115-127), paragraphs "§7 ⟨1⟩1" (line 117), "⟨1⟩2" (line 119), "⟨1⟩3" (lines 121-125), "⟨1⟩4" (line 127). Accepted statement 5 (REVIEW19 \S7, line 163): "the box ratio is $\mathbb E_{\nu_L}D_j(\eta)\ge(4N)^{-1}\mathbb E_{\nu_L}e^{-B_j(\eta)}$ ... For each fixed $0<h\le20/237$, the all-tolerance (*) is equivalent to the condition that for every $0<b\le1/8$ there exist fixed $\eta>0$ and $d_b$ with $\mathbb E_{\nu_{d^2}}D_j(\eta)\ge e^{-bd}$ for all $d\ge d_b$. It follows also if for every such $b$ the stated probability bound $\nu_{d^2}\{B_j(\eta)\le bd\}\ge e^{-bd}$ holds for all sufficiently large $d$ at some fixed width. Transfer uses (18) with $f,k,W_0,C_0$ as in §7 and the thresholds checked in §5 of this review. The finite-box identity and estimate have direct proofs. The transfer uses item 2, h-spatial (b)–(c), and the error constants of h-time (b)."

## Repairs

None required. The node states the estimate (17) only as a hypothesis (display (4) of the node), never as a fact; the referee's phrase "A lower bound for either test at all the indicated tolerances would constitute new input" (line 127) is recorded in the remark "Conditional".

## Gaps

- NOT PROVED: (17) at arbitrarily small $b$, and the expectation test $\mathbb E_{\nu_{d^2}}D_j(\eta)\ge e^{-bd}$; "It does not show that either marked-law lower bound holds" (REPORT19 \S7 end of step ⟨1⟩4; REVIEW19 line 127). These are in `y-conjecture`.
- The transfer (b) and the criterion (c) are for $0<h\le20/237$.
- The textbook theorem on the Poisson kernel assumes bounded data; the logarithmic application is the report's direct derivation (REVIEW19 line 119).

## Checked

- Contour argument: argument of $q(t+i\eta)$ decreases from $n\pi$ to zero with derivative $-\eta S$; exactly $n$ simple roots; $L_0'(t_j)=v_j'\eta S(t_j)$; residue $-i|p/q|^2/(\eta S)$; clockwise indentation contributes $-i\pi$ times the residue (line 117).
- $D_j\to1$ as $\eta\downarrow0$ at fixed finite sample ($t_j=e_j+O(\eta^2)$ by evenness in $\eta$) (line 119).
- $4N\le36d^4$, $\log(4N)\le bd$ for $d\ge\max\{(8/b)^2,2\log36/b\}$; $A_d/P_d^*\ge e^{-3bd}/2-e^{-2d}/16\ge e^{-4bd}$ for $d\ge\log4/b$, $b\le1/8$; the ratio $(e^{-bd/2}-e^{-2d}/16)/(1+e^{-2d}/16)\ge(15/17)e^{-bd/2}\ge e^{-bd}$ (line 127).
- $\theta_0d^2/8\ge(k+2)d$ and $\theta_0d^2/8\ge\log^+(16C_0/f)$ under (18) (line 125).
- Exact rational arithmetic on deterministic patches (line 131): the author's script on an open $4\times3$ rectangle ($h=1/2$, $\eta=2/3$, 12 poles, difference exactly zero, 156 and 160 digits); the referee's independent scripts: quadrature against the directly inverted Liouville equation on a rational $3\times2$ rectangle (difference exactly zero), conjugate Wronskian on a rational $5\times3$ rectangle. These are identities on deterministic patches. No disorder sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
