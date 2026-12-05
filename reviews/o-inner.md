# o-inner

## Verdict

REVIEW24 verdict table, row 1 (line 7): "**CORRECT**. Ordinary limit on the already infinite lattice and on each fixed finite patch. Variance replacement has the asserted volume-independent bound." Detailed audit: §1 (lines 17 to 37), paragraphs "⟨1⟩1. Variance replacement" (line 19), "⟨1⟩2–3. Strong mean of the rotating pinching" (line 31), "⟨1⟩4. Averaging the perturbation" (line 33), "⟨1⟩5. The oscillatory factor" (line 35), "⟨1⟩6–7. Compression and mass" (line 37). Accepted statement 1 (lines 95 to 105). The referee: "No mathematical repair is needed" (line 13).

## Repairs

None required in the mathematics. The statement follows the referee's accepted statement 1: the explicit constant of the replacement is written $[(2D+\sqrt{2D})Jt+\nu](1-r)$ with $1-r=\nu/[(1+r)\sigma^2t^2]$ (REVIEW24 lines 19 to 24, 100), and the threshold $\sigma/J\ge11.85$ is inclusive by `h-spatial` (c) (line 37). The factor $e^{-\nu}$ in the Poisson weights is required (line 37).

## Gaps

- The ordinary limit is qualitative: no rate in $t$, no volume-uniform convergence rate of the pinching mean (lines 31, 37 of REVIEW24; REPORT24 §1 item 1).
- "Formula (4) leaves open whether continuous weight actually occurs in the Gaussian lattice outside the certified range" (REVIEW24 line 37).
- The statement is for $\mathbb Z^2$ and finite patches of degree at most 4, not for general graphs.

## Checked

- REVIEW24 §5 (line 87): the referee's script `theory/large_t/review24_scratch/check.py` compares the samplewise variance error with the bound (2) on a fixed plaquette, including the endpoint $\mu=0$; "The time-evolution solves and quadratures are formula checks. No disorder sampling is used."
- REVIEW24 line 88: the $\nu=0$ lattice specialisation recovers the earlier ordinary plateau; the finite-patch limit was already established (`x-pl-ko` (c)).
- The author's script (REPORT24 §7 items 1 and 2) checks that at $\nu=0$ the deficit reduces to $\mathbb E c_y$.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
