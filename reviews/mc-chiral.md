# mc-chiral

## Verdict

REVIEW57 section 2.1, row 3c: "(7.3): conj(t_ab) Psi(P_o)_ab = e^{i phi} pi h^2/(6 sqrt3) + epsilon" is "CORRECT". Section 3, paragraph "7C" (line 138): ⟨1⟩2 to ⟨1⟩5 found correct, with the error constants recomputed; "⟨1⟩5: separations (pi/(3 sqrt3)) h^2 |sin phi| and (pi/(3 sqrt3)) h^2 |sin(phi/2)|: correct." Statement A11 of section 7 (line 230), final wording.

## Repairs

None required for this statement. (Repair R1 concerns the order-h separation of step ⟨1⟩1 of 7C, which is in mc-diamond.)

## Gaps

The sentences of the report outside A11 are not in the statement: the imaginary part is odd in field and positive for 0 < phi < pi "with this orientation"; "interferometric observable"; the remark on blind spots; the sentence that a population test sees pi versus zero at order h^2 "by (5.3)" (it rests on the unrefereed population law). The orientation convention of the test (the report's B_ji against the coherence Psi(P_o)_ab) is the transcriber's reading and does not change the separation at the optimal angle. The statement asserts an achievable bias, "no second-order optimality assertion".

## Checked

Line 138: the quadrature principal value integral of rho A^2 reproduced numerically (script formula_checks.py [F], deterministic): 0.30229989404 against pi/(6 sqrt3) = 0.302299894...; the identity int rho A^2 = (pi^2/3) int rho^3 = pi/(6 sqrt3). Error constants: the centre argument with s = .95, c_{.95} = 16.0 <= 21 gives about 8 * 10^7 K_* h^{2.15} against the stated 10^{16}(1 + K_*) h^{2.15}; the tiny-detuning strip gives about 2 h^{2.1}(1 + ell) per energy against the stated 40; |k| <= 32 h^{-1/4} and |q| <= 8 h^{3/4}(1 + |r|) on the good sea (the resolvent of the sea of norm at most 2 h^{-1/4}); the stated 10^{30}(1 + ell)^4 h^{2.1} has many orders of slack.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
