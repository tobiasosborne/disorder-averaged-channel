# tp-abel

## Verdict

REVIEW33 verdict table (line 8), item 2, "Positive Abel width": **CORRECT**. Scope: "Exact conditional Abel and static densities, a suppression bound on the complex solution plane, and a ladder obstruction to a pointwise comparison." Detailed verification: section (b) (lines 55-87), steps 4.1, 4.2 and 4.4 and 8.1. Accepted statement 2 (line 255).

## Repairs

- None required. The referee makes explicit the Poisson kernel (mass one) and the width of the Cauchy variable (lines 62-67), that the density vanishes at g_z = 0, that both density factors lie in [0, M] (line 68), the time convention (rate 2 eta; line 68), the real calculation with the cancellation of u_j(x)^2 against the energy Jacobian (line 70), and the pole-free denominator (line 87). The node states them in the statement and in the remark "Repair".

## Gaps

- The static site density is not defined in the sources; the node reads it as the density of the squared-mark measure (remark "Reading").
- The suppression bound (d) is a pointwise bound on a complex-plane event. Relating that event to the real marked range at the exponentially small plateau normalisation is open (REPORT33 section 8 step 1; see tp-open). The numerator of (16) "may grow from zero" while the denominator increases with the width (line 87).
- The frozen comparison (e) controls the frozen quantity only; the true Abel density uses (1), (2).

## Checked

REVIEW33 section (h) (lines 238-250): the referee reran the author's command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py` from the project root and it passed on the 2x5 and 3x4 patches at h = 2/5, E = -4/9, eta = 2/7 with opposite corner ports (bond currents, full and Schur inverses, imaginary Gram identity, pole-free ratio (16)); the referee added and ran `theory/large_t/review33_scratch/check_abel.py` on a 2x3 open ladder at h = 2/3, E = 1/3, eta = 2/5 (exact arithmetic; location, width, scalar prefactor and the full two-potential density equal to the Cauchy-Poisson product) and a symbolic 2x2 check. The referee's words: "These checks are finite identities and do not test an asymptotic assertion." They do not make the node `checked`.
For this node: the completed square of (4), the Gram determinant, the cancellation g_0 = 0 and (16) are identity checks (REVIEW33 lines 244-250).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item T4** (section "T4. The four readings in the strip nodes"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee checked: for `tp-abel`, the rank-one derivative dE_j/dv_x = |u_j(x)|^2 (`q-rate` (a)), the root-square integral pi|g_E|/sqrt(det N_E) = pi c(E) and the Plancherel kernel (eta/pi)|G_ox(z)|^2; for `tp-bridge`, W_theta = C_{E,theta}^k and the normalised column eigenvalue lambda_theta(E)/lambda(E); for `tp-energy`, the enlarged band K' = max(K_0, |E|+1) and D_c, with the pointwise D_E = 4 + (|E|+W)/h; for `tp-criteria`, the multiplier w int_0^infinity e^{-wu} cos(Delta u) du = 1/(1 + (Delta/w)^2), Y_d(w) = Q^A_box(w/2)/P_box, and the definition of Ex_d as the positive part of an integrated difference. `theory/large_t/reviewT4_scratch/check_t4.py` (normalised Laplace multiplier check).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
