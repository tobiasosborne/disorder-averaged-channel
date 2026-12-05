# cf-boundary

## Verdict

REVIEW32 summary table (line 9), item 3, "Riccati identities (5)–(10)": **CORRECT**. Scope: "Includes the physical zero-width integral at fixed distance and the pointwise upper-boundary eigenfunction asymptote." Detailed audit: item 3 (lines 53 to 66), steps ⟨1⟩1 to ⟨1⟩4. Step ⟨1⟩5 and display (11) are NOT PROVED and are the node cf-shift, not part of this node.

## Repairs

None required. Differences from the report that the node takes from the referee: the tail term of the energy integral for |λ| ≤ K/2 is 4η/(πK) (the report has 4/(πK)); the variance step (the endpoint term ½log(1+x²) has finite second moment; its difference changes the variance per step by o(1)) is the referee's; "the integral on the constant test 1 at a real pole would diverge"; Tonelli and (7) give the eigenvalue. The referee: "The Möbius boundary action and its finite part are the analytic additions to the older Riccati identity."

## Gaps

- That K_ℝ g_ℝ = μ_E g_ℝ is written out in the node as the transcriber's reading (remark Reading (i)); neither source writes the equation.
- The pointwise asymptote (10) "does not supply a scalar extrapolation length, uniqueness of the matched solution or the first-order error of the coefficient" (line 68).
- The symbolic checks of the referee (review32_scratch/exact.py) are listed in its link line (119) but not described.

## Checked

- The Schur update and the survival factor (steps ⟨1⟩1, ⟨1⟩3) are re-derived by the referee in its coordinates: x' = t/(t²+c²), exp(2y') = 1 + exp(2y)/(t²+c²). The numerical algorithm of cf-profile is audited against these formulas (REVIEW32 "Algorithm audit").

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5b (2026-12-05)

Item F2, `theory/large_t/REVIEW_T5b.md`: verdict CORRECT, no change. The eigenvalue equation supplied for the Tonelli step, the second moment at the root and the finite part (log 2)/2 agree with the referee's derivation. The referee (gpt-6.2-astra) read the node file and its sources; any rewording was copied into the node file by the owner and the node file has not been refereed again.
