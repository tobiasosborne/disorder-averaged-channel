# y-comparison

## Verdict

REVIEW19 summary table (line 7), item 1: "**CORRECT**. The mass bounds hold for every $d\ge1$ at $0<h\le\exp[-\exp(10000)]$. The comparison requires $\varepsilon>E(h)$ and $d\ge d_0(h,\varepsilon)$ in (10)." Detailed verification: \S2, paragraph "§4 ⟨1⟩5–6" (line 67): "With $\gamma=\varepsilon-E(h)>0$, at the threshold in (10) both $\log^+(2C_+/c_-)$ and $\sqrt d$ are at most $\gamma d/2$. Here $1+\sqrt d\le2e^{\sqrt d}$. Since $m+2>\ell/(1000x)$, $E(h)<(20000x^2+12x)/\ell$. Since $x\le x^2\le\sqrt\ell$ on this range, the sufficient $\ell$ threshold in Summary 1 gives $E(h)<\varepsilon$, including at its endpoint. The loss is strictly positive in this bound at each fixed $h$."; \S6 (line 139) on the improvement over `a-bracket`. Accepted statement 1 (REVIEW19 \S7, line 145): "the inequality $P_d^*\le e^{\varepsilon d}A_d(\eta)$ holds for each $\varepsilon>E(h)$ and integer $d\ge d_0$ in (10). The recorded bracket is $-\log b_*-\frac{20x}{m+2}\le r_-\le r_+\le r_{A,0}\le-\log b_*+\frac{12x}\ell$. Its width is strictly below $(20000x^2+12x)/\ell$." Dependencies named by the referee: "b-inputs (a)–(c), the proofs of b-upper, b-shell and b-walk at the verified parameters, a-abel-rate or §8 for the rate, and the plateau ordering in item 2".

## Repairs

None required. Following the instruction for this node, the comparison is stated as a definition of the "comparison at tolerance $\varepsilon$" and asserted only for $\varepsilon>E(h)$; the all-tolerance statement (*) is not asserted (see `y-conjecture`).

## Gaps

- REVIEW19 summary table item 5: the comparison at every tolerance at fixed $h$ is "NOT PROVED". The enclosure has strictly positive width $E(h)$ at every fixed $h$ (line 67).
- The plateau ordering $r_+\le r_{A,0}$ is taken in the node from `a-width` (d) (same content as the all-time bound of REPORT19 \S5 step 4, proved in `y-certified`, which depends on this node); the report's \S8 is not transcribed (the referee identifies it with `a-slab` and `a-abel-rate`, line 88-90).
- The use of `y-upper` and `y-abel-lower` inherits their gaps (the length-dependent hypotheses are verified inside the proofs).

## Checked

- Quantifiers: with $\gamma=\varepsilon-E(h)$, the threshold (10) makes both $\log^+(2C_+/c_-)$ and $\sqrt d$ at most $\gamma d/2$ (line 67).
- The comparison with REPORT12's bracket (line 139): $m_{12}=\lfloor\sqrt\ell/(100x)\rfloor$; $m>m_{12}$ since $(\sqrt\ell/(100x))(\sqrt\ell/10-1)>1$ for $x\ge10000$; $12x/\ell<16/\sqrt\ell$; the enclosure width decreases from order $x^2/\sqrt\ell$ to order $x^2/\ell$; at $x=10000$ the sufficient width bound is $2\,000\,000\,120\,000\,e^{-10000}$ and the loss on the Abel side is at most $120000\,e^{-10000}$.
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
