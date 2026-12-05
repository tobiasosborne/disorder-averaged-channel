# tn-graded

## Verdict

Verdict table row 2 (REVIEW43 line 8): "2 | CORRECT AFTER REPAIR | The graded identity is exact. Scope the cone-tip assertion to the local fixed-test limit and the zero-regulator symmetry to the formal action." Section 2 "Graded integral, §2 steps 4–8" (lines 26 to 45): steps ⟨1⟩1 (Berezin determinant, line 28), ⟨1⟩2 (commuting integral, Fubini, local-time correspondence; line 30), ⟨1⟩3 (the Abel identity and the plateau; lines 32 to 37), ⟨1⟩4 (line 39: "**Replace the cone-tip and symmetry claims in the summary as follows.**", the symmetry, the cone tip, the divergence on the body test, lines 39 to 45). Accepted statement 2 (line 164). Section 8 (line 140): "The report's supplementary bond formula also checks."

## Repairs

(1) The summary item 2 claim "The cone tip contributes to the strong-disorder limit" is replaced by a local statement for fixed tests in the scaling of f-obstructions I(b), with the exact integral $1-\tfrac12\int e^{-\lambda u^2/2-|u|}du$, divergence of the naive factor on the body test, and the remark that a surviving contact term in every physical marked strong-disorder limit would be false (one-site equal-energy marked value tends to zero as $\sigma\to\infty$ at fixed $b>0$, bound $b^{-2}$). Applied in part (d) of the statement and in step ⟨1⟩8. (2) The zero-regulator symmetry is scoped to the formal action ("This is a symmetry of the action at zero regulator"); applied in part (c) and step ⟨1⟩7. Both are recorded in the remark "Repair" of the node.

## Gaps

No convergence is asserted at zero height. "There is no derivation here of a fixed nonzero-norm sigma-model orbit." The positive-generator formula of in-bhk alone does not supply imaginary hopping (line 30); the local-time correspondence rests on e-tree (b), s-cofactor (a,b), f-measure (a), f-superfield (b), all accepted. The floating-point check (lines 125 to 140) did not enclose the direct solves, nodes, weights and tensor-side quadratures against rounding.

## Checked

Lines 125 to 140: an open 2×2 square (four sites), launch at a corner, $J=0.37$, $\sigma=0.45$, energies $0.35,-0.4$, heights $3,3.5$, $v=(0.6,-0.7,0.2,1.0)$ in cycle order: direct 4×4 linear solves against exterior-algebra saturation and polar contraction, commuting bond Taylor terms through degrees 6, 10, 14, tensor Gauss–Laguerre (order 44 at degree 14), site average by exact local Gaussian formulas against a 20-node-per-site Gauss–Hermite rule. All floating point. Absolute discrepancies below $2.5\times10^{-15}$ at fixed potential and $9.3\times10^{-15}$ after averaging. Averaged direct values: vacuum 1; return $0.08599150659748+0.01882960492464i$; neighbour $0.000962935659342+0.000442353533246i$; opposite corner $0.000042113937896+0.000032315364858i$. Analytic quadrature error of the Gauss–Hermite rule (ignoring rounding) $<8.41\times10^{-14}$. Script: theory/large_t/review43_scratch/plaquette.py, output plaquette.out. This is a deterministic check of signs, magnitudes and normalisation of one formula on a four-site system; it is not evidence about the lattice. Line 140: the one-bond closed form checks (fixed-field Abel probability $2J^2/(\eta^2+4J^2+\sigma^2(v_1-v_2)^2)$ and its Gaussian mean).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN3 (step 2 determinant division, step 5 Plancherel and retention, step 8 constant): CORRECT AFTER REPAIR. The phrase "for v ≠ E/σ" in the last sentence of step ⟨1⟩8 used an exceptional set that varies with the limiting parameter and can fail at v = 0 when E ≠ 0; replaced by the referee's sentence (for each fixed v ≠ 0, |σv−E| → ∞; integrand bounded by b⁻²; Gaussian-almost every v; dominated convergence). The statement is unchanged.
- TN5 (part (d), limit direction): CORRECT; no change. Multiplying (3) by √(λ/(2π)) gives a lower bound √(λ/(2π)) − 1/2 → +∞, for a fixed test.
