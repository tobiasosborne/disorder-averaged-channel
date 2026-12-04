# u-early

## Verdict

REVIEW16 summary table (line 10), item 2: **CORRECT AFTER REPAIR**. Detailed verification: §2, paragraph "§6.2, steps 1–6. Early time" (lines 128–148, steps ⟨1⟩9–⟨1⟩15). Accepted statement 2 (REVIEW16 §6, line 212): "f_d(T)→0 uniformly for log(JT) ≤ c'_h√(d/log(d+1)), where c'_h=√(log2/(10⁵[1+256πC_0²/k_h]))."

## Repairs

- The absorption lower bound with regularisation and the empty-suffix cases (lines 130–132, step ⟨1⟩9). Applied: steps ⟨1⟩1 and ⟨1⟩2.
- The reduction to a bounded range and the boundary norm C_end (line 134, step ⟨1⟩10). Applied: step ⟨1⟩3.
- The identification of the curvature with that of the tilted Bessel family (g-clt (a)–(c)), and the imaginary-tilt bound (line 136–138, step ⟨1⟩11). Applied: step ⟨1⟩4.
- The confinement estimate without asserting independence of the angular positions (line 140, step ⟨1⟩12). Applied: step ⟨1⟩5.
- The high-energy resolvent expansion is proved in the chain setting; "the same resolvent expansion was used in t-summation, whose lattice-specific time range is unnecessary here" (line 142, step ⟨1⟩13). Applied: step ⟨2⟩2 of step ⟨1⟩6; `t-summation` is not cited.
- The effective onset (lines 144–148, steps ⟨1⟩14–⟨1⟩15). Applied: statement (c) and step ⟨2⟩6 of step ⟨1⟩6. The constructive control of the tilted Bessel constants (line 146) is recorded in the `Repair.` remark.

## Gaps

- The loss of a logarithm (the range is √(d/log(d+1)), not √d) is not removed (REPORT16 §10 item 2).
- The interpolated continuity argument for the crossing is in `u-crossing`.
- Nothing unrefereed in this node.

## Checked

- The submitted exact-arithmetic script (28 suffix cofactors, endpoint cofactor, absorption and the cut identity) passed, and the referee's `referee_exact.py` independently checks absorption in rational arithmetic and the angular swap algebraically (REVIEW16 §5, lines 194): identities only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
