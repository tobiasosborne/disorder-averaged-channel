# qa-rare

## Verdict

REVIEW29 summary table, item 8 (line 16): **CORRECT** (``Rare second codeword'', REPORT29 F.5–6, summary item 5): ``The coefficient (12) is nonpositive for each fixed orthonormal pair at fixed time and block size. Strict negativity requires positive complementary mass outside the first codeword's support.'' Audit: REVIEW29 §6 ``Independent derivation of F.5–6 and (12)'' (lines 207–217). Accepted statement 7 (line 277). Line 217: ``If $c_E>0$ it rules out positive coherent information at sufficiently small $u$ on that specific ray from that first codeword. If $c_E=0$ the remainder can determine the sign.''

## Repairs

None.

## Gaps

Line 217: ``The proof gives neither a sign for every input in a neighbourhood of a given pure input nor a uniform small-prior cutoff over codewords, times or block sizes, and does not prove that $c_E>0$ for any particular first-codeword class.'' The facts of finite-dimensional entropy theory (nonnegativity and monotonicity of the relative entropy, strong subadditivity) are used ``in their usual form'' and checked through `j-definitions`, not from a specific statement of the literature (REVIEW29 line 260).

## Checked

The referee derived the coefficient independently (lines 207–217), including the pinching bound $u\log2$, the support-block argument and the passage from finite to separable output by the finite-label and finite-reference continuity of `j-definitions` (g)(i). No numerical computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
