# q-rate

## Verdict

REVIEW21 verdict table (line 7), item 1, "Fixed-width plateau and Abel rates": **CORRECT AFTER REPAIR**. "Every finite open width, every h>0, and every launch row. The supplement below proves continuity and algebraic simplicity of the real transfer's top eigenvalue. Equation (39) takes distance to infinity at positive height first." Detailed verification: "The real quotient operator and the spatial rate", paragraphs "§8 quotient steps 1–4", "§9 step 1", "§9 step 2 and spectral supplement", "§9 steps 3–5", "§9 step 6" (lines 70–97), "The order of the Abel limits", paragraphs "§12 steps 1–2" and "§12 steps 3–4" (lines 131–137), and "§10 steps 1–3" (lines 101–105); accepted statement 3 (line 180).

## Repairs

- **Continuity and algebraic simplicity of λ(E)** (line 84: "The printed proof uses upper semicontinuity and proves attainment. For the requested **continuity and simplicity**, append these steps, with no change to (21) or its constants"; lines 86–87). The referee's two appended steps: (1) the Markov operator P_E H = 𝒱_E(e_E H)/(λ(E)e_E), the transition lower bound δ_E ≥ c_min l_ν/R_s, contraction modulo constants of norm ≤ 1 − δ_E, hence λ(E) is algebraically simple and the only peripheral eigenvalue; (2) the Lipschitz estimate ‖𝒱_{E'} − 𝒱_E‖_∞ ≤ C_V|E' − E| and the comparison with e_E giving |λ(E') − λ(E)| ≤ R_s C_V|E' − E|. Applied: statement (b) and step ⟨1⟩7 of the node, and the `Repair.` remark.
- **Order of limits in (39)**: the distance limit at positive height is taken first (line 7, line 137: "There is no passing of an energy-integrated infinite-distance asymptotic through a positive-height limit"). Applied: statement (d) and the `Scope.` remark.

## Gaps

- The real group law uses Goldsheid's criterion "as stated in the full text of Macera–Sodin §3.2" (line 22); `in-strip` (a) records it (input). The originals were not consulted by the referee.
- Project inputs `s-distance` (b), `s-remainder` (c), (f), `s-energy` (b), (c) (accepted) are applied on finite rectangles of the strip, as in `q-confinement`.
- The node moves the smoothing and tilting displays (29)–(31) of REPORT21 §10 steps 2–3 into this node (part (c)) to avoid a dependency cycle with `q-crossing`; the mathematics is that of the report.
- The explicit certificate of step ⟨1⟩5 (the "expensive prescription" for the seam length) is the report's; "no effective bound on mixing or Lyapunov deviations is used for (22)" (line 78).

## Checked

- Exact rational checks (REPORT21 §14 items 2, 3), rerun by the referee (line 165): the three-segment joining identity at h = 1, z = 1/3 + i/5 by two independent inversions; conservation of symplectic area for an explicit join of two passive lines in four dimensions; rank 10 = dim Sp(4,ℝ) of the sixteen exact control derivatives of an eight-column rational word; the normalizations π⁻¹∫‖be_θ‖⁻²dθ = 1, h∫f_h² dθ = 1/(2√π), and cosh x − sinh²x/cosh x = 1/cosh x. These test formulas and the submersion property at one word; they are not evidence about the rate.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
