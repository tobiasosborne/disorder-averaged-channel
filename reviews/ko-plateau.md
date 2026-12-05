# ko-plateau

## Verdict

REVIEW40 verdict table, row 3 (line 9): "**CORRECT**. **(c) FALSE** as a bounded whole-space inverse limit in arbitrary volume, and false as an ordinary whole-space resolvent for arbitrary real samples. Accept the extended-resolvent and essential-spectrum statements in C. The ordinary whole-space strong-resolvent formulation on the Gaussian lattice is an injectivity question." Detailed audit: §4 (lines 86 to 105): §5 ⟨1⟩1–2 (lines 88 to 99), ⟨1⟩3 (line 101), ⟨1⟩4 (lines 103 to 105). Accepted statement C (§7, lines 203 to 219).

## Repairs

None required in the mathematics. The node follows the referee's expansions where they are fuller than the report: the necessity direction for a bounded inverse (REVIEW40 line 99: uniform boundedness, inversion of I+K_{a_0}), and the near-clean cylinder estimate (REVIEW40 line 103: the clean Abel return at most η/4, the sum of errors at most 3η/8, ⟨δ_o,Π_Vδ_o⟩ ≤ 5η/8 < η), written as sub-steps of step ⟨1⟩4.

## Gaps

- Almost-sure injectivity of Π_V on the Gaussian lattice, "even in the certified pure point range, is open" (REVIEW40 line 105). Not claimed; recorded in `ko-open`.
- Pure point type gives no abstract injectivity implication (REVIEW40 line 105, via `o-counterexamples` (a)).
- The sample lower bound on finite Gaussian graphs is not uniform in the disorder.
- The referee reuses the near-clean cylinder construction of `o-inverse` (steps 3 and ⟨2⟩1–2) and the fixed-field hopping expansion of `x-am-strong` (a); these are cited, not reproved.

## Checked

- REVIEW40 §4 (line 101) and §6 (line 149): clean even 4×4 torus: population Fourier mode (π/2,0) sees only energy differences ±2J, T_{a_0} = a_0²/(a_0²+4J²), K_{a_0} diverges as 4J²/a_0²; reproduced by the author's script and independently by the referee.
- REVIEW40 §6: the open-square diagonal-powers determinant and coherence witness, and the exact inequalities used in the near-clean cylinder, checked independently. Identity checks; the finite-square calculations check algebra.
- REVIEW40 §4 (line 103): the bound (15) re-derived from the cylinder probability erf(α/(√2σ))^{(2m_0+1)²} and Markov's inequality; the singular sequence ‖Π_Vδ_{x_j}‖² < 1/(2j).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
