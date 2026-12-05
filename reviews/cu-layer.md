# cu-layer

## Verdict

REVIEW25 summary table, target 8 (Additional landing layer, §§7, 9): "CORRECT", "Expansion after subtracting the full axial plateau or plateaus." Audit §4 ("§7 step 7 and §9 step 3", enumeration table). Accepted statement 8 of §7.

## Repairs

None required. The node follows the referee's wording for the multipliers 2D[1+2(D-1)(d+1)] (d >= 2) and 2D + 8 binom(D,2) (d = 1) and the exact detour count 2(D-1) binom(d+1,2).

## Gaps

- The statement is a limit at fixed distance; (1) is not a two-term expansion about Theta_d C_d(infinity), and nothing is said about the plateau contribution of detour paths beyond their number.
- Any subleading expansion of the axial site itself requires a separate analysis of its resonance integral (open, cu-open).
- The explicit description of the layer sites is the transcriber's enumeration, confirmed by the enumeration table for D = 2, 3, d <= 4.

## Checked

REVIEW25 §4: independent occupied-site depth-first enumeration and Manhattan-distance test for d = 1..4: D = 2 first half-space layer 1,1,1,1, first cube layer 4,4,4,4, additional half-space layer 5,7,9,11, additional cube layer 12,28,36,44, axial detours 2,6,12,20; D = 3 first cube layer 6, additional half-space layer 9,13,17,21, additional cube layer 30,78,102,126, axial detours 4,12,24,40. Counts only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
