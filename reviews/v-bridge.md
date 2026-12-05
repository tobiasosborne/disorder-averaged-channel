# v-bridge

## Verdict

REVIEW20 §1 "Angular bridge estimates, §3" (lines 18-41), ⟨1⟩1 to ⟨1⟩5: no defect found; the five steps are re-derived and the constants of (1)-(5) are covered. The lemma has no row of its own in the summary table (lines 5-12): it supports the verdicts on item 1 "CORRECT" (line 7) and item 2 "CORRECT AFTER REPAIR" (line 8). REVIEW20 line 41: "The lemma allows every fixed h>0 and compact energy band." The accepted statement 2 (line 211 onwards) cites "(2)-(5) with the constants printed there".

## Repairs

None required for this node. (The repair of item 2, the joint lead-and-mark limit, concerns `v-marks`.)

## Gaps

- The report's `k=⌊l/6⌋-1 ≥ l/12-1` (step ⟨1⟩3) is weaker than the referee's `k ≥ l/8` for `l ≥ 48` (line 28); both are true. The node prints the referee's `k ≥ l/8` (the audit of prefix v replaced the report's version) and mentions the report's; the later constants (`B^5`, and `j ≥ l/(30B)` for `l ≥ D`) hold with either.
- The tilted six-step bounds used in `v-pinned` (tilt -1+ϑ, shell exponent enlarged) are not part of this node (see `v-pinned`, Reading).
- The definitions of the operator `K_E`, the open integral and the loop integral by formulas, and the meaning of `J_l(W_l)` (the cut weight `W^{(0)}` at the starting cut, equal by cyclic invariance to the average over the cuts), are the transcriber's reading (remark `Reading`).

## Checked

- The referee recomputed the cut weights (3) and the range comparisons in exact rational arithmetic: 1,215 cut weights and range comparisons (REVIEW20 §5, "Independent checks", `check.py`); the report's exact script reproduces all 15 cut weights of three rational paths (REPORT20 §7). Identities only; the inequalities (2)-(5) are analytic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
