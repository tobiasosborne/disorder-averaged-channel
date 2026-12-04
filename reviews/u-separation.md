# u-separation

## Verdict

REVIEW16 summary table (line 9), item 1: **CORRECT AFTER REPAIR**. Detailed verification: §1, paragraph "§9, item 2. Strict Lyapunov separation" (lines 72–74, step ⟨1⟩13): "This gives precisely the displayed lower bound on ‖𝒦_E(t)^j‖ for 0≤t<1 … yields the bound in REPORT16 §9, item 2, namely inf_E γ_h(E)−r ≥ min{log(b/q), rt/[2(1−t)]} > 0." Accepted statement 1 (REVIEW16 §6, line 210), sentence "The separation from the ordinary Lyapunov exponent is at least min{log(b/q), r t/[2(1−t)]}, t = min(1/4, t_0/4, r/(2A))."

## Repairs

- The proof of the lower bound by Jensen and of the two energy regimes (line 74). Applied: steps ⟨1⟩1–⟨1⟩3 of the node. No change of the statement.

## Gaps

- The comparison is with the ordinary Lyapunov exponent only; the referee notes that a high-disorder strict separation for bounded potentials predates this report (Macera, arXiv:2307.07626) and that the radial generalised-Lyapunov operator has prior context (Texier; Comtet–Texier–Tourigny) (REVIEW16 §5, line 202). The quantitative strict inequality for unbounded Gaussian potentials at every h>0 is the report's.
- The node depends on `u-late` for the kernel constants and the power bound (10); both are accepted.

## Checked

- Analytic: Jensen step, central and off-centre bounds (line 74). No sampled quantity.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
