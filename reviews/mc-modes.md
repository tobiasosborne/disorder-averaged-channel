# mc-modes

## Verdict

REVIEW57 section 3, heading "§8" (line 142), "Verified in full": the bullets "(8.2)", "8C ⟨1⟩5, reciprocity", "8C ⟨1⟩6, clock bound". Statement A14 of section 7 (line 236), parts (i) to (iv). Accepted. Part (iii) rests on "P^*P <= I^*Q^*QI = I^*(Re Q)I = Re P because Q^*Q = Re Q for Q = lambda(lambda + iL)^{-1}; so sum_x P_xo^2 <= P_oo without reciprocity."

## Repairs

None.

## Gaps

Steps ⟨1⟩1 to ⟨1⟩4 and ⟨2⟩1 to ⟨2⟩2 of 8C (df-transfer, df-gap, df-existence, df-strong, df-floors, df-clock, the finite-query obstruction by a strip) are "not verified step by step" and are in mc-fibres (draft). Only the four parts (i) to (iv) are in this node. Part (iv) is "Nodes used: df-queries (statement only)". The sign of the coefficient in (ii) is given in A14 as plus or minus; the sign depends on orientation (the referee's own check, line 142, gives "+J^4 V sin(phi) t^5/6 + O(t^6)" on a plaquette).

## Checked

Line 142: (8.2) per site, ||[A_phi,[A_phi,D_q]]||^2 = 24(beta_1^2 + beta_2^2) + 96 beta_1 beta_2 + 16(1 - cos phi)(beta_1 + beta_2 - 3 beta_1 beta_2), reproduced to 3 * 10^{-14} at six (q, phi) (formula_checks.py [A], numerical); the field term is 2 sigma^2 m_2 since E(v_y - v_x)^2 = 2 and the cross term has zero mean; for q_2 = 0, q_1 != 0, phi != 0 it exceeds the zero-flux value by 16 J^4 (1 - cos phi) beta_1 > 0. Reciprocity: p_t(o -> e_1) - p_t(e_1 -> o) = J^4 V sin(phi) t^5/6 + O(t^6) exactly (formula_checks.py [B], symbolic). Clock bound: five even boundary sites of [0,2] x [0,3], Schur complement -2I - A_cyc with total flux 6 phi; for the cycle with Phi = pi/2, Fourier coefficient -0.42533i by both formulas; p_d - p_0 = +0.00095, +0.00192, -0.00207, -0.00105 for d = 1,...,4 at lambda = 10^{-2}, same signs at 10^{-1} and 10^{-3}; kernel computed directly from the cycle matrix agrees (formula_checks.py [C]). These are floating-point computations.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
