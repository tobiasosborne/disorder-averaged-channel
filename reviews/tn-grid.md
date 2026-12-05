# tn-grid

## Verdict

Verdict table row 4 (REVIEW43 line 10): "4 | CORRECT AFTER REPAIR | ... The grid bounds the true patch observable." Section 4, the paragraph beginning "The sharper §7 theorem applies directly to the **true instantaneous, disorder-averaged escape of the open patch**" (line 82) and the paragraph after the table (line 91): "At σ/J=2309/1000 and R=10 the grid levels give probability error at most 0.001 for the exterior of B_10 **within B_L**." Accepted statement 4, second part (line 166): "On an open N-site patch, for 0<ε≤1, the normalized grid with V_*=√(2 log(16N/ε)), Δ_v=2π/(σT+V_*), and 1+2⌈V_*/Δ_v⌉ nodes bounds the absolute escape-probability error by ε through T. At the benchmark in B_31, B_220, B_2110, B_21010 the counts 45, 357, 3755, 40515 give grid error at most 0.001 through JT=7, 70, 700, 7000." The row is "checked" because the four counts were reproduced in exact rational arithmetic.

## Repairs

The referee's repair of item 4 (the true patch observable, not a vector-norm statement) is applied in the statement of the node: the bound is for the true instantaneous disorder-averaged escape probability of the open patch with the prescribed Hamiltonian, compared with the discretised Hamiltonian using the same escape projector. "It supplies neither a vector-norm estimate for the grid nor a measured minimal dimension." Time slicing, contraction, clock tail and arithmetic are separate.

## Gaps

The proof of the inequality was read analytically; the scripts check the arithmetic of the counts, not the proof. "The grid proof concerns averaged observables and does not identify a discrete-register wavefunction with the continuous one in vector norm" (REPORT43 §7 step ⟨1⟩3). The Hermite column (726; 71,029; 7,101,325; 710,130,944) is a different algorithm (REVIEW43 line 91: "2D_H ≤ 0.001 follows from d_0 = ⌈e(σT)²+2 log 2000⌉") and not part of the theorem. The patch charge 4√2(JT)^{L+1}/(L+1)! < 4√2 e^{-10} < 0.000257 is stated by the referee (line 91) as a separate charge from the 0.001.

## Checked

Line 91: "Both columns were certified independently as integers." Line 148 and the script list: the author's script theory/large_t/scratch43/check.py replayed; "The scalar script also brackets V_* on a rational 10^{-6} grid by exponential series with geometric tails, brackets π using Machin's identity, and checks both ceiling endpoints for each level count." The referee's exact_checks.py (Python fractions only) output: JT=7, L=31, N=3969, V bracket numerators [5994432, 5994433]/10^6, grid 45, Hermite 726; JT=70, L=220, N=194481, [6611873, 6611874]/10^6, grid 357, Hermite 71029; JT=700, L=2110, N=17816841, [7263057, 7263058]/10^6, grid 3755, Hermite 7101325; JT=7000, L=21010, N=1765764441, [7870475, 7870476]/10^6, grid 40515, Hermite 710130944. Table of REVIEW43 line 84 to 89: N = 3,969; 194,481; 17,816,841; 1,765,764,441. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN1 (step ⟨1⟩4, the constant 31/60): CORRECT; no change. The telescope bound 2N(a_al+2u) ≤ 2Nu(32/15+2) = 31ε/60 < ε holds for N ≥ 1, 0 < ε ≤ 1, including u = 1/16.
- TN3 (the other supplied derivations of the node): CORRECT; no change.
- TN4 (the remark "Not refereed", the former part (c): grid register in the circuit and clock tail): CORRECT (remark true). The remark is reworded: heading and first sentence now say it was refereed in REVIEW_T6b (item TN4), and the referee's precise statement (exact register dynamics before any product formula; box, error bound with the term 8Jσ m_g Δ_v; Abel average at η = 2b with T = η⁻¹ log(1/α) and the clock tail α) replaces the earlier two sentences. It stays a remark; the statement and the dependency list (ft-costs) are unchanged.
