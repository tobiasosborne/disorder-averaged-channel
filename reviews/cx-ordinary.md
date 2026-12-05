# cx-ordinary

## Verdict

Verdict table row 4 of REVIEW37 (line 12): "4. Ordinary windows | **CORRECT** | The factor is 30, the exponent is 1/20000, and the onset is (14) on the requested compact itself." Section "Ordinary windows, §3.2" (lines 17 to 46): step 1 "Which marked mass is available" (lines 19 to 28, ending "This proves (9)."), step 2 "Deterministic gap audit" (lines 30 to 40), step 3 "The two averages" (lines 42 to 42), step 4 "Removal of the box" (line 44), "Prior record" (line 46: "This is a genuine unconditional power improvement for the ordinary profile. The proof leaves (O) open."). Accepted statement 1 (line 116).

## Repairs

None required (verdict CORRECT). Where the referee wrote out parts of the proof that the report leaves short (the deterministic gap audit, the two averages, the removal of the box, the benchmark size of the box exponentials), the node's steps carry the report's step with the referee's version attributed in parentheses "(REVIEW37: ...)". The node follows the referee's wording of statement 1: "unconditionally", the gap bound [1000(1+h+h^{-1})^4 d^{62} e^{2 rg_m}]^{-1} under the cut and the three mark, lead and potential cuts, and the onset D_* of cx-onset. The node cites cx-onset by reference and cr-abel; it does not depend on cr-ordinary or cr-conditional (REVIEW37 line 46: "Neither theorem enters the proof."); the comparison with them is in the remark Prior record.

## Gaps

- The hypothesis (O) of cr-conditional is neither proved nor used (REVIEW37 line 46).
- The sufficient distance D_* is the one of cx-onset; the node gives no estimate at the distances of the numerical grids.
- The identification of the report's retained set, the "finite arrival average" Q^B_win and the boxed plateau P_B is recorded in the remark Reading (the report gives them in words).
- The referee records the report's reference "u-late and REPORT16 section 6 step 4" as related only: "the estimate here is proved directly" (REVIEW37 line 40); u-late is not a dependency.

## Checked

The referee read steps 1 to 4 (REVIEW37 lines 19 to 44) and states the constants quoted there (the normalised cost 100 H^10 d^{-17} of the small marks, the 6000 H^20 c_h^{-1} L^{-1} < 3 epsilon/2 division, N J_*/S <= 6000(...)d^{-236} < d^{-10}, the normalised box expenses 4 H^21 d^2 e^{-d^2/(32H)} < d^{-10}). The independent script review37_scratch/independent.py checks the forced deleted inverse on every unit forcing of a rational Jacobi example with both exterior intervals present, verifies the cyclic identity and the mesh, cap, gap and deep-discard powers by exact arithmetic (REVIEW37 line 108). These test identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
