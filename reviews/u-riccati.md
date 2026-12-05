# u-riccati

## Verdict

REVIEW16 summary table (line 11), item 3, first row, "Scalar transfer reduction": **CORRECT**. "(21) is exact and (22) suffices for the ordinary profile." Detailed verification: §3 "Scalar profile reduction, §7 steps 1–4" (lines 150–156, steps ⟨1⟩1–⟨1⟩3). Accepted statement 3 (REVIEW16 §6, line 214): "At every h>0, η>0, d≥1 the exact positive Riccati identity (20)–(21) holds. At fixed h, for each ξ>0, convergence in (22) at all u>0 to D(ξ) implies the ordinary-window fraction f_d(e^{ξ s_h√d}/J)→D(ξ), for s_h=2√((log Λ)''(0))."

## Repairs

None required. The node states the exact identity (21) and the sufficiency statement (22) only. The Brownian-bridge profile is not in this node (see `u-profile`).

## Gaps

- Whether (22) holds, for the Brownian-bridge range or any profile, is not proved: REVIEW16 §3 ⟨1⟩3 (line 156): "Neither the real tilted curvature nor the tail estimates identify the moving-width expression (22). The Gaussian limit in g-clt concerns only the unweighted final displacement at the marked energy zero."
- The node depends on `u-rate` and `u-late` (the definitions of Q_d, f_d and the convergence of the ordinary means to the plateau) and on `g-marked` (c), `g-clt` (c).

## Checked

- The submitted exact-arithmetic script checks the half-line Ward identity of (21) on a 13-site interval with two nonempty exteriors (REPORT16 §9 item 5; REVIEW16 §5): an identity on one deterministic matrix.
- The sufficiency argument (Laplace transforms, moments, portmanteau) is analytic (REVIEW16 §3 ⟨1⟩2).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
