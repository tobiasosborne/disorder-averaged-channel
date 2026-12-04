# y-upper

## Verdict

REVIEW19 summary table (line 7), item 1: "Strong-disorder comparison and improved bracket: **CORRECT**. The mass bounds hold for every $d\ge1$ at $0<h\le\exp[-\exp(10000)]$." Detailed verification: \S1 (lines 13-53), paragraphs "§3 ⟨1⟩1" (line 15), "⟨1⟩2" (line 17), "⟨1⟩3" (line 24), "⟨1⟩4" (line 37), "⟨1⟩5" (line 49-53). Accepted statement 1 (REVIEW19 \S7, line 145): the plateau bound (4) holds in every finite open square and on the lattice for all integers $d\ge1$; dependencies "b-inputs (a)–(c), the proofs of b-upper, b-shell and b-walk at the verified parameters". REVIEW19 line 3: "the length-dependent statements of b-upper, b-shell and b-walk have their original parameter ranges. This review checks the proofs at the substituted lengths and widths."

## Repairs

None required. The node follows REVIEW19's own wording on the product event: the failure of (3) on one sequence has probability $e^{-\ell/16}(2/32)^n$ and the sum is $N e^{-\ell/16}/12$, "within the reported bound". The reading that the statements of `b-upper` and `b-inputs` are applied through their proofs at the present length is recorded in the remark "Reading" of `nodes/y-upper.tex`.

## Gaps

- The statements of `b-upper` (steps 5 to 7) and `b-inputs` are for the block length $\lfloor\ell^{1/8}\rfloor$; the length-dependent hypotheses are verified by the referee inside the proofs at $m=\lfloor\ell/(1000\log\ell)\rfloor$, not by a separate referee report on `b-upper` at that length.
- REPORT19 \S10: at fixed $h$ the estimate cannot justify taking $m$ to infinity by making the exceptional probability in (3) arbitrarily small. The prefactor $C_+$ depends on $h$.
- The comparison with the plateau bound of `a-bracket` (REVIEW19 \S6, line 139) is a comparison, recorded in `y-comparison`.

## Checked

- $m\log(20\ell)\le\ell/500$, $N\le\ell^2/100$, $\log(2CN)\le6x\le\ell/1000$, $4Ch^s\le e^{-\ell+3x}<1/2$; the three costs divided by $b_*^m$ have logarithms at most $-\ell+3x+6x+\ell/500$, $N\log 2/2-\ell^2/16+6x+\ell/500$, $-\ell/16+6x+\ell/500$ (lines 24-35).
- $\log\max\text{coefficient}\le\log2-\tfrac{15}8\ell+\ell/500+2\ell/1000<-3\ell/2$; $100\ell^4h^{3/2}<\log2$; $\log(g_0/(2\ell))\le5x/\ell$, $m(5x/\ell+4/\ell^2)<\log2$ (lines 37-47).
- Exterior multiplier: $8(m+2)+4\le12\ell$, $h^{2s}/b_*^2\le1$, $1152\ell^{10}\le\ell^{15}$, $\theta=\ell-x-\log(4M)-20x/(m+2)>0$ (line 49).
- No sampling enters the verdicts (REVIEW19 \S6, line 131); this node has no exact-arithmetic check of its own.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
