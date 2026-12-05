# tn-certificate

## Verdict

Verdict table row 3 (REVIEW43 line 9): "3 | CORRECT | The finite scalar and circuit error bounds include explicit suffix amplification of absolute row discards." Section 3 "Observable certificate, §3 and §4 steps 1–2" (lines 47 to 57). Accepted statement 3 (line 165).

## Repairs

None required (verdict "CORRECT"). The referee adds the explicit inequalities used in the arithmetic of the report: $p\gamma\le\delta/(8eC)$ (line 49) and $N\beta\le\delta/(16eC_B)$ (line 51), and the justification of the finite-patch comparison beyond the benchmark (line 55); these are recorded in the node.

## Gaps

The cutoffs are sufficient and volume-dependent; the referee does not assess the size of the residuals $\epsilon_{ji}$ at low rank; no statement about the rank an adaptive calculation will observe. The referee's statement 3 writes $D_{\rm box}=e^{-2bT}+\dots$ (line 165); the report writes $e^{-\eta T}$ with $\eta=2b$. The patch comparison uses ft-costs (c) (accepted), proved using z-finite-time.

## Checked

Nothing was run. The $\ell^1$ norm bound, the completion of the square giving $4\sigma^2$, the radial union bound, the real phase remainder ($n!\ge(n/e)^n$, $n\log(n/a)\ge n-a$), the dimension count $D$ and $d_{\rm loc}$ (16 odd choices per link, at most four links per site), the $(1+2\sigma^2B)^2$ bound by $n^3=0$, the absolute-discard recursion (7) without nonexpansiveness of the SVD, the energy-tail charges $4(\sigma^2+4J^2)/K^2$ and $4b/(\pi K)$, the derivative bound $2/b^3$ and midpoint error $2K\Delta/(\pi b^2)$, the Hermite bound (10), and the commutator constants $12J^2$ and $16J\sigma\sqrt{d_0}$ were rederived analytically (lines 49 to 57).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN2 (absolute mass and radial integrals, step ⟨1⟩1): CORRECT; no change. The referee's rewording of the sentence on radial integration is offered "for precision" and was not substituted (the node was ruled correct).
- TN3 (the supplied derivations of step ⟨1⟩1 and of the constants): CORRECT; no change.
