# j-late

## Verdict

REVIEW23 summary table (line 9), item 3: "CORRECT. Explicit capacity bounds on the plane for 0 < h ≤ 1/11.85, exclusion of a positive floor and of a nonzero inverse-logarithmic leading term, and zero capacity of the trace-preserving atomic plateau." Detailed verification: §3 "Capacity convergence on the plane" ⟨1⟩1 (line 67), ⟨1⟩2 (lines 69-71), ⟨1⟩3 (lines 73-75), ⟨1⟩4 (lines 77-79), ⟨1⟩5 (line 81). Accepted statement 3 (line 142): "For 0 < h ≤ 1/11.85, the instantaneous and ordinary-window channels on the plane with fixed finite site input obey (C1)-(C4), with Z=Y_N for an instant and Z=G_N for a window, using Y_N=2 below s^δ=max(4,4h,1/h) and log n for s<2. ... At fixed h,S these are upper rates O_{h,S}(s^{-δ/2}) and O_{h,S}((1+log(2s))^{11}/s) respectively. No positive capacity floor or nonzero inverse-logarithmic equivalent exists in that range at fixed h,S. Wherever the atomic plateau preserves trace on the code its quantum capacity is zero. Earlier nodes used are h-certificate (4) and its last table row, h-spatial (c), p-window (1), p-gap-measure (a) and step 4, the finite-volume arguments of p-rate steps 1-3, d-windows steps 3-4 and d-structure (a), (b)."

## Repairs

None required for the statement. The capacity comparison uses the repaired definitions of j-definitions (REVIEW23 line 79: "Comparing the large and cut boxes via the common isometry and §1 gives exactly (C4)"). The node states the finite-box off-level bound as a part (a), valid at every h > 0 (REVIEW23 lines 69, 73, 75), so that j-box can cite it; this reorganisation is the transcriber's, not a repair.

## Gaps

- Large-time bounds at fixed h and S; no sharp decay law and no sign at a finite large time (line 81: "They do not determine the sharp decay law or the sign at each large finite time on the plane").
- The report mentions an intersection with an ambient finite open box; the referee's accepted statement is for the plane.
- The finite-volume steps of p-rate and the counting in p-gap-measure are used as accepted nodes; the referee re-derived the interlacing count (lines 69-71).
- The ordinary-window bound (C3) is "with slack" (line 75).

## Checked

- REVIEW23 §3 re-derives: the interlacing count E N_I(N_I-1) ≤ M²N²|I|² (line 69); the AM-GM step and the return-weight cost (C_*+2)/v + 2N²ε (line 71); the derivative bounds and the 1000N⁴v/ε² term (line 73); the window layer cake (line 75); the exponents ε^{-2} ≤ 64·6⁴h^{-4}N⁴v^{4A_*+8}, v^{4A_*+9} ≤ s^{1/4} (line 81); ν < .999887 at h = 1/11.85 (line 77).
- No numerical evaluation of (C1)-(C4) was made.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
