# d-composition

## Verdict

REVIEW17 summary table (line 12), item 6: "CORRECT. Both composition expansions, the plateau idempotence defect, the dilation and minimality assertions, and the two perturbative convolution equations follow." Detailed verification: §4 "Steps 6.9–6.10 and 6.6" (lines 99-103: "For fixed microscopic window ..." and the composition part), §5 "Step 6.7 and the composition part of 6.6" (line 120), §3 "Step 4.10" (line 83). Last accepted statement (§8 item 8, line 171): "For fixed nonnegative b=σs, c=σt, the lattice composition-defect norm is within 16h(b+c) of 2(e^{-b²-c²}−e^{-(b+c)²}). For fixed b=Js, c=Jt>0 its signed-map correction is hV_{b,c}=h(L_bΔ+ΔL_c−L_{b+c}) and the norm coefficient is strictly positive, with (14) giving the diamond error for both map and norm. In the plateau strong-disorder range of statement 3, the signed idempotence defect is p Σ_e(Y_e·Y_e−I_e·I_e) to diamond error 3D(h)+64p², and its norm is within the same error of 4√π h on the lattice. For J,σ>0 on the lattice every trace-preserving atomic plateau fails exact idempotence."

## Repairs

None required.

## Gaps

- Both composition statements concern the specified scales only: "These claims concern the specified scales, with no assertion of a sharp reference classification in the intermediate regime" (line 120).
- The report's sentence "replace ... the second against Δ+hL_b" (REPORT17 §6 step 7) is read in the node as the second factor, of hopping time c; the referee's own statement (line 120): "Replacing the two factors first against an exact channel and then against Δ+hL_b gives (14), including h²A_bA_c". The bound is unchanged. The phrase can also be read as "the second factor, with Δ+hL_b multiplied on its left"; either reading gives the expansion of the node.
- The node depends on d-constants for N(V_{b,c}) = ‖V_{b,c}‖_◇ and on d-plateau for D(h); it does not claim approximate idempotence of finite-window channels.

## Checked

- The linearisation identities (matching and idempotence defect) on all 81 matrix units of an open 3×3 patch (REVIEW17 §7, line 143: `check_exact.py`; identities only).
- Free multipliers: e^{-b²-c²} for the composition and e^{-(b+c)²} for the single evolution; two product replacements and one single-channel replacement by Duhamel cost 8h(b+c)+8h(b+c) = 16h(b+c) (line 120).
- The reversed-bond coherence coefficient is −P(b+c), strictly negative since the sine-square integral for P is positive (line 120).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
