# g-additivity

## Verdict

REVIEW7 table lines 11, 12 and 13, rows "§4.1, detours and first off-axis shell", "§4.2–4, shortest-path additivity at fixed distance" and "§4.5, half-plane, strip, square and diamond": all "Correct as written". Detailed in REVIEW7 §3 (lines 59-67): "Detours, line 134" (61), "Sectors and limsup, lines 136–138" (63), "Disjoint tubes and time, line 140" (65), "Shells and inequality, line 142" (67).

## Repairs

None required. The referee writes the inequality chain as P_square <= 4 P_half <= 2 P_square, equivalent to the report's 2 P_half <= P_square <= 4 P_half (line 67); the distance-one plateau uses a separate nearest-neighbour coefficient (line 67). Both noted in the node's Remark.

## Gaps

The detour estimate d(d+1) w^2 and the ratio 2(d+1)(C_{d+1}/C_d) h ell are heuristics: the referee states (line 61) that the longer-route discussion is conditional on a weighting rule and makes no assertion of that rule for the lattice; the ratio follows for the fixed-distance plateau coefficients once additivity is established. No sign-average rule extends the leading coefficient to fixed h and d to infinity. The statement is at fixed d as h tends to zero; no joint limit is claimed.

## Checked

Enumeration of small path counts through d=8, including all shortest-path landing multiplicities, in the referee's auxiliary run (REVIEW7 line 61 and line 19, review7_scratch/check.out); analytic re-derivation of the sector bound and limsup (line 63), of disjoint tubes and Fatou/exhaustion for the liminf (line 65), and of the shell sums 4 sum binom(d,k) - 4 = 4(2^d-1) (line 67). No population was computed.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
