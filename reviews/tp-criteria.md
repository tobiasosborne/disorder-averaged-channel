# tp-criteria

## Verdict

REVIEW33 verdict table (line 11), item 5, "Energy-cell criteria": **CORRECT as conditional implications**. "(13) and (14) are **NOT PROVED**. The cell identity and the two-energy approximation with deterministic error are proved." Detailed verification: section (e) (lines 162-214). Accepted statement 7 (line 260): "Both numbered assumptions and the alternative excess estimate remain open ... The profile criterion is independent of the auxiliary bridge theorem in statement 5."

## Repairs

- None required. The referee makes explicit: the sup range in (13) is over b >= h e^{-H_-} (line 168); the finite bound with a_1(S_*), a_2 and the denominator 1 - a_2 (lines 174-181); that the report's factor 8 h S_* is valid where q-confinement (5) gives 4 h S_* (line 177); the alternative Abel-excess criterion with the frozen upper bound at most e_d^- + 2 e^{-H_-} (line 185); the definition of omega_F on the whole real line (line 197); the equivalence of the convergence tests in both directions with error at most 1/d and the remark that "Formula (15a) by itself supplies no estimate of either test or converse from the physical conclusion" (line 214).

## Gaps

- (13), (14) and the alternative Abel-excess estimate are not proved and not refereed as true statements; their truth is open ("The value of epsilon_d(s) or an effective decay rate for it is unknown", report; REVIEW33 line 206: "The scale s is part of the hypothesis. Neither proof identifies the strip scale unconditionally. The uses of the criteria in sections 9 and 10 are conditional or conjectural.").
- The report's sentence that the implication under (14) "also gives targets A and B at fixed fractions" is not in the referee's list.

## Checked

REVIEW33 section (h) (lines 238-250): the referee reran the author's command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py` from the project root and it passed on the 2x5 and 3x4 patches at h = 2/5, E = -4/9, eta = 2/7 with opposite corner ports (bond currents, full and Schur inverses, imaginary Gram identity, pole-free ratio (16)); the referee added and ran `theory/large_t/review33_scratch/check_abel.py` on a 2x3 open ladder at h = 2/3, E = 1/3, eta = 2/5 (exact arithmetic; location, width, scalar prefactor and the full two-potential density equal to the Cauchy-Poisson product) and a symbolic 2x2 check. The referee's words: "These checks are finite identities and do not test an asymptotic assertion." They do not make the node `checked`.
For this node: the author's script integrates "the triangular representation of (1+t^2)^{-1} and the absolute-weight majorant in section 7 exactly" (REPORT33 section 8 step 2; REVIEW33 line 244). They do not test (13), (14) or any limit.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item T1** (section "T1. The finite Abel-excess criterion"). Verdict: CORRECT. Statement change: yes: the finite Abel implication returns to the statement.

- Repair and where it landed: `nodes/tp-criteria.tex`: statement (b), after the finite cell test, the referee's sentence on the Abel alternative inserted (conditions: d satisfies the finite tests of `tp-current` (c), 0 < f < 1, f_2 < 1, S_* = e^{H_-}/h; display [e(e_d + 2e^{-H_-} + Ex_d) + f_1(S_*)]/(1 - f_2) < f; conclusion sup f_{W,d}(S/sigma) < f and T_f(d) > S_*/sigma; and that (5) at fixed W, h makes these conditions hold for every fixed f at all large d), replacing the parenthesis saying that for (5) the sources give no single display; proof step <2>4 of <1>2 (the Abel alternative; the node's numbering for the referee's step 1.2.4) replaced by the referee's proof; remark `Repair.` updated; provenance names REVIEW_T4. No new `\nref` in the head: `tp-current`, `tp-abel`, `q-crossing`, `q-confinement` were already there.
- Checked by the referee: the referee confirmed that `q-crossing` (a) requires d^2 >= n_floor + 1 and n_floor - 1 >= 2 k_s (among the finite current tests), that `q-confinement` (d), (5) applies at every fixed W, h with the box [-d^2, d^2] x [1, W], that its ordinary comparison costs 4 h S sqrt(U) exp(-beta d^2/2) (so the factor 8 is valid) and its plateau comparison C exp(-beta d^2/8), and that the first crossing exists by `q-confinement` (e). `theory/large_t/reviewT4_scratch/check_t4.py` (item T1/T2/T4: exact cutoff kernel, cap arithmetic, normalised Laplace multiplier checks).

**Item T4** (section "T4. The four readings in the strip nodes"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee checked: for `tp-abel`, the rank-one derivative dE_j/dv_x = |u_j(x)|^2 (`q-rate` (a)), the root-square integral pi|g_E|/sqrt(det N_E) = pi c(E) and the Plancherel kernel (eta/pi)|G_ox(z)|^2; for `tp-bridge`, W_theta = C_{E,theta}^k and the normalised column eigenvalue lambda_theta(E)/lambda(E); for `tp-energy`, the enlarged band K' = max(K_0, |E|+1) and D_c, with the pointwise D_E = 4 + (|E|+W)/h; for `tp-criteria`, the multiplier w int_0^infinity e^{-wu} cos(Delta u) du = 1/(1 + (Delta/w)^2), Y_d(w) = Q^A_box(w/2)/P_box, and the definition of Ex_d as the positive part of an integrated difference. `theory/large_t/reviewT4_scratch/check_t4.py` (normalised Laplace multiplier check).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
