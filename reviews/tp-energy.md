# tp-energy

## Verdict

REVIEW33 verdict table (line 10), item 4: **CORRECT** ("a separate energy concentration theorem for physical static marks"). Detailed verification: section (d), paragraphs "S6 <1>7. Static energy selection" and the following (lines 144-160). Accepted statement 6 (line 259).

## Repairs

- None required. The referee makes explicit: the symmetry C = diag(D_perp, -D_perp) (line 144); the analyticity bound L_E (line 146); the high-energy comparison at E = K_0 + 2 with q_0 = 4h^{3/4}/[.96 (K_0 - 5)^{3/4}] < 1/(2 D_0), D_0 = 4 + W/h, and lambda(K_0+2) <= q_0 < Lambda/2 (lines 148-153); that the argument "uses a high-energy lower bound before taking distance roots and does not infer a pointwise upper bound solely from an integrated limit" (line 153); the closed-set mass bound (lines 155-159).

## Gaps

- "The proof gives equality of the tilt variances inside each sign pair and no comparison of the variances or limiting weights of different absolute maximizing energies. Concentration is at fixed W, h, with no width- or disorder-uniform onset." (line 160). A sole zero, a nonzero sign pair and several distinct absolute energies are all compatible (line 236).

## Checked

No numerical check was run for this node. The referee's text re-derives the high-energy comparison and the isolated-zeros argument (lines 148-153); no machine check is reported.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item T4** (section "T4. The four readings in the strip nodes"). Verdict: CORRECT. Statement change: no change of statement.

- Repair and where it landed: none required; one sentence added to the Reading remark of the node.
- Checked by the referee: the referee checked: for `tp-abel`, the rank-one derivative dE_j/dv_x = |u_j(x)|^2 (`q-rate` (a)), the root-square integral pi|g_E|/sqrt(det N_E) = pi c(E) and the Plancherel kernel (eta/pi)|G_ox(z)|^2; for `tp-bridge`, W_theta = C_{E,theta}^k and the normalised column eigenvalue lambda_theta(E)/lambda(E); for `tp-energy`, the enlarged band K' = max(K_0, |E|+1) and D_c, with the pointwise D_E = 4 + (|E|+W)/h; for `tp-criteria`, the multiplier w int_0^infinity e^{-wu} cos(Delta u) du = 1/(1 + (Delta/w)^2), Y_d(w) = Q^A_box(w/2)/P_box, and the definition of Ex_d as the positive part of an integrated difference. `theory/large_t/reviewT4_scratch/check_t4.py` (normalised Laplace multiplier check).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
