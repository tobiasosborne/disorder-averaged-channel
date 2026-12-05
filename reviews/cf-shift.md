# cf-shift

## Verdict

REVIEW32 summary table (line 10), item 3, "Matching formula (11)": **NOT PROVED**. "Conjecture. The 70% is the author's assessment." Item 3, step ⟨1⟩5 (line 68): "(11) remains a conjecture." The referee: "I assign no referee probability to this statement."

## Repairs

None: nothing is accepted.

## Gaps

The three missing estimates, in the referee's words (line 68): "The lower killed solution needs its affine far-field behavior, the upper solution needs matching in the correct angular coordinate and normalization, and the two-boundary physical coefficient needs a first-order expansion with its endpoint factors, uniform enough for the energy integral and landing sum, including tails at that accuracy. These are indeed the missing estimates in this route. Equation (10) supplies a pointwise finite part of one solution. It does not supply a scalar extrapolation length, uniqueness of the matched solution or the first-order error of the coefficient." The referee explains (11) only conditionally: "For u=1, doubling L/2+δ_h gives ξ s_h √d + log 2 + 2δ_h, explaining (11) conditionally. Replacing d−1 by d contributes O(d⁻¹) at fixed ξ."

## Checked

- Nothing about (11) is checked. The fitted shifts of cf-profile are in-sample fits (REVIEW32 "Consistency with the record").

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5b (2026-12-05)

Item F3, `theory/large_t/REVIEW_T5b.md`: verdict CORRECT AFTER REPAIR. The model formula (the report's (11)) and its status as a conjecture are faithful. Three sentences were reworded in the referee's words: the sentence after the effective-length supposition (the report supposes o(d^{-1/2}) twice, for the endpoint-factor ratio and for the remaining relative transfer error, and states no remainder for the physical Abel fraction against the model), the first sentence of the Scope remark, and the sentence on what depends on (1) (`cf-profile` (e), (g) uses it to define the fitted model). The conjecture and its status are unchanged. The referee (gpt-6.2-astra) read the node file and its sources; any rewording was copied into the node file by the owner and the node file has not been refereed again.
