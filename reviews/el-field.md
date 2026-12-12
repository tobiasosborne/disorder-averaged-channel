# el-field

## Verdict

Not refereed. The source is REVIEW56b itself (the second referee report on REPORT56, the "Magnetic Field / Quantum Hall Stress Test"), sections 1 to 4: the referee's own finding that with a flux phi not in pi Z the first step of REPORT56 that fails in an essential way is Lemma 1 step <1>3 (section 1, lines 14 to 28), with the audit table of sections 1 to 10 (section 3, lines 88 to 119), the explanation and the deterministic checks (section 4, lines 123 to 186) and the account of theorem versus expectation (section 2, lines 42 to 84, recorded as the referee's account in a remark). No model other than its author has read it. Status in the node map: draft. REVIEW56b section 1 (line 32) and section 5 (lines 200 to 204) confirm the round-1 verdicts for Theorem 17, Corollary 18 and Corollary 19 at phi = 0; they say nothing of an error at phi = 0.

## Repairs

None: nothing was submitted for repair.

## Gaps

Everything in the node: the audit table (that each listed step survives after the stated modification, or fails), that the failing term is not suppressed by the barrier height as L tends to infinity in the cell of oc-cells (the referee's reading of its Test B and torus checks), the literature in the account of section 2 (REVIEW56b states no reading level), and the numbers of section 4, which rest on the referee's own scripts verify_magnetic_failure.py, verify_magnetic_section3_violation.py, verify_magnetic_bulk_torus.py and verify_magnetic_survivals.py. The finding is about the proof of REPORT56 and proves no statement false at phi not in pi Z.

## Checked

By the referee only, in exact arithmetic over Q(i) or in 50 to 100 digits on two-dimensional patches of side at most 11 and two small tori (REVIEW56b section 4, lines 145 to 186): on a 3 x 3 patch at phi = pi/2 the exact non-reciprocity (|S_0a|^2 - |S_a0|^2 = -14605423200000/244487287569601 = -0.059739), v_out . v_in = -0.00211646 < 0, the actual quadratic term +0.00229412 against the symmetric formula's -0.00632124, and the exact Haar expectation +0.00509603; Tests A, B, C (violation of the cutoff-Cauchy bound by factors 36,427 and 2,662 at phi = 2 pi/4, 145.1 and 20.7 at 2 pi/3; the Haar ratio converging to +0.51095235 at 2 pi/4 and +0.23603224 at 2 pi/3 as L runs from 10^2 to 10^8; the flips of the edge midpoints at phi = pi/2 and 2 pi/3 against phi = 0); the periodic tori (+0.04754678 and +0.01798158); and the survival checks (to 10^{-35} to 10^{-61}). The transcriber did not rerun them.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
