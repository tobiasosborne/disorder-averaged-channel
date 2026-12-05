# tp-current

## Verdict

REVIEW33 verdict table (line 7), item 1, "Two-port current and its static scales": **CORRECT**. Scope: "Deterministic off-spectrum current and two bond estimates, then a limit under the boxed annealed squared-mark law." Detailed verification: section (a) (lines 15-53), and section (f) first paragraph (line 218, the diagonal width schedule: "This yields no quantified growth rate for the allowed widths."). Accepted statement 1 (line 254).

## Repairs

- None required. The referee makes explicit what the report leaves in a sentence: the normalised law P_mark with P_box outside the expectation (lines 23-29); the explicit allowance e_d^- as the sum of the first four terms of q-crossing (8) plus three bracketed terms (lines 41-49); the finite-distance tests for the two sides (line 51); that no time test enters either static bound; the power version via intermediate powers (line 53); the starting width 2 of the schedule (line 218). The node states these in the statement (display (4) and the list of tests) and in the remark "Repair".

## Gaps

- The statement is for the annealed law in a finite box at fixed W >= 2 and h; it is not quenched and not infinite-volume. It says nothing about the signed sum of nearby levels in the ordinary first crossing.
- The width schedule has no quantified growth rate (line 218); it does not extend q-confinement, sr-strips or sr-width (lines 219-220).

## Checked

REVIEW33 section (h) (lines 238-250): the referee reran the author's command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py` from the project root and it passed on the 2x5 and 3x4 patches at h = 2/5, E = -4/9, eta = 2/7 with opposite corner ports (bond currents, full and Schur inverses, imaginary Gram identity, pole-free ratio (16)); the referee added and ran `theory/large_t/review33_scratch/check_abel.py` on a 2x3 open ladder at h = 2/3, E = 1/3, eta = 2/5 (exact arithmetic; location, width, scalar prefactor and the full two-potential density equal to the Cauchy-Poisson product) and a symbolic 2x2 check. The referee's words: "These checks are finite identities and do not test an asymptotic assertion." They do not make the node `checked`.
Items used by this node: the cut identity and the conservation of the current on the 2x5 and 3x4 patches. The referee's text states the elementary exponent comparisons of the explicit-scale proofs (tilt exponent at least 256 H_0; isolating interval saves 16 H_+ against a cost 4 H_+; range factor at most 2^(1-500 log A_d) against (d+1) Lambda^(d-1)/F_poly <= A_d^2; line 53); it does not say that they were rerun by machine.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item T3** (section "T3. Diagonal width schedule"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Scope remark of `tp-current` (the referee's qualification: the proof gives an eventual threshold for each fixed finite collection and no quantitative lower growth bound for the width cap, which is the sense of "no rate"; it is not an impossibility assertion about future rate estimates).
- Checked by the referee: the referee checked that, for fixed h and integer j >= 2, the finitely many widths and launch rows have the floor tests of `q-crossing` (a) and the remaining inequalities of `tp-current` (c) eventually, using H_+ = O(sqrt(d log(d+1))) and H_- of order sqrt(d/log(d+1)) (both dominating log d), and e_d^+ + e_d^- -> 0, so j(d) -> infinity. No script is cited for this item.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
