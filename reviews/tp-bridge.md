# tp-bridge

## Verdict

REVIEW33 verdict table (line 10), item 4, "Scalar quotient walk": **CORRECT**. Scope: "A local limit with an essential supremum in displacement, a triangular-window bridge for the unrestricted quotient path, and a separate energy concentration theorem for physical static marks" (the last part is tp-energy). Detailed verification: section (d) (lines 99-142), steps 6.1 to 6.6. Accepted statement 5 (line 258).

## Repairs

- None required. The referee makes explicit: the split constant delta and the nonlattice gap D(t) (lines 101-105); the resolvent sums 4/delta + 8/(3 delta) < 7/delta and 2/delta + 4/delta < 7/delta and the Neumann bound 8/delta (line 112); the expression of the variance bounds (lines 114-118); the finite error (10) as "R_m" (line 120); C_den and D_n (lines 122-130); that the pin "is the entire pin. The terminal flag is averaged, and there is no physical squared-mark, exterior, passive-plane join, soft killing, or port weight in this probability" (line 136); that the local limit "for the unrestricted endpoint does not assert an exact-endpoint path bridge" (line 140); the band uniformity (line 142).

## Gaps

- The bridge is for the auxiliary walk. REPORT33 section 6 step 5 (read by the referee, REVIEW33 line 140): a scalar limiting range for the auxiliary bridge does not determine the law after the physical weighting. The factor 2 in s_h = 2 sqrt(v_h) has a different origin and "the auxiliary bridge alone cannot supply that threshold" (line 234; tp-open).
- No width- or disorder-uniform claim (line 142).

## Checked

REVIEW33 section (h) (lines 238-250): the referee reran the author's command `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python3 theory/large_t/scratch33/check33.py` from the project root and it passed on the 2x5 and 3x4 patches at h = 2/5, E = -4/9, eta = 2/7 with opposite corner ports (bond currents, full and Schur inverses, imaginary Gram identity, pole-free ratio (16)); the referee added and ran `theory/large_t/review33_scratch/check_abel.py` on a 2x3 open ladder at h = 2/3, E = 1/3, eta = 2/5 (exact arithmetic; location, width, scalar prefactor and the full two-potential density equal to the Cauchy-Poisson product) and a symbolic 2x2 check. The referee's words: "These checks are finite identities and do not test an asymptotic assertion." They do not make the node `checked`.
No check of this node's constants or limits was run. The referee's text re-derives the analytic arguments (the resolvent sums, the tail integral C_J, the fourth-moment and dyadic estimates, lines 112-140); no machine check is reported.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item T4** (section "T4. The four readings in the strip nodes"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee checked: for `tp-abel`, the rank-one derivative dE_j/dv_x = |u_j(x)|^2 (`q-rate` (a)), the root-square integral pi|g_E|/sqrt(det N_E) = pi c(E) and the Plancherel kernel (eta/pi)|G_ox(z)|^2; for `tp-bridge`, W_theta = C_{E,theta}^k and the normalised column eigenvalue lambda_theta(E)/lambda(E); for `tp-energy`, the enlarged band K' = max(K_0, |E|+1) and D_c, with the pointwise D_E = 4 + (|E|+W)/h; for `tp-criteria`, the multiplier w int_0^infinity e^{-wu} cos(Delta u) du = 1/(1 + (Delta/w)^2), Y_d(w) = Q^A_box(w/2)/P_box, and the definition of Ex_d as the positive part of an integrated difference. `theory/large_t/reviewT4_scratch/check_t4.py` (normalised Laplace multiplier check).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
