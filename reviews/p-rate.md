# p-rate

## Verdict

REVIEW15 verdict table, row 2 (line 8): "CORRECT. Equations (6)–(10) give a volume-uniform majorant. At fixed h, R they exclude a nonzero leading inverse-logarithmic correction." Audit of §5 steps 1-5 in review §5 (lines 83-97). Accepted statement 2 (line 128): "At 0 < h ≤ 1/11.85, (4)–(10) give the one-landing, fixed-square, and half-plane majorants, uniformly on open boxes and on the lattice with each ambient plateau. In particular at fixed h, R the fixed-square correction is O_{h,R}((σt)^{−1/[64(A_*+10)]}), so no nonzero inverse-logarithmic leading term is possible in that regime."

## Repairs

None required (row 2 is "CORRECT"). Small corrections of the referee recorded in the node: the low-gradient bound is at most k(n)/2 (review line 87; the report states k(n); the node states k(n)/2 and records the repair); the integrable derivative cost is at most (11+12√N)n/ε² (line 93); the spacing cost 16M²N²(Kn+3)/n² ≤ 32M²(K+2)N²/n (line 85).

## Gaps

- The conclusion about inverse powers of log s concerns h, R fixed, a nonzero leading coefficient, and σ/J ≥ 11.85 (review line 97).
- The half-plane statement uses h-spatial (c) and tightness of the plateau (line 95: "Uniform tail tightness gives Σ_x Π_xo = 1"). The same line ends: "The estimate for the half-plane in (10) in fact works for any site set by the same restriction to B_L." Review §3 (line 66) says that for a general infinite and co-infinite set of sites the implication from fixed-site limits "is false without further input" (counterexample outside the Anderson model) and that "for the report's half-plane bound in the certified range, §5 supplies the missing tightness". The two passages are not reconciled by the referee; the node keeps the half-plane, the square and one landing only and records the discrepancy in a remark.

## Checked

- Nothing sampled or rerun for this node. The referee verified the arithmetic: ε^{-2} = 64(nN)^4 k(n)^{-2} ≤ 64·6^4 h^{-4}N^4 n^{4A_*+8} and n^{4A_*+9} ≤ s^{1/4} (line 97).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
