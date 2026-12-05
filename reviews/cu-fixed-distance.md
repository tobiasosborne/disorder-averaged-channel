# cu-fixed-distance

## Verdict

REVIEW25 summary table, target 7 (Fixed-distance coefficient and time cut, §§7, 8.2): "CORRECT", "Fixed D, d, with tau fixed for the time cut." Audit §4 ("§7 steps 1–3", "§7 steps 4–6", "§7 step 7 and §9 step 3", "§8.2 steps 1–4" and the transfer table). Accepted statement 7 of §7.

## Repairs

None required. Part (a) (each shortest path to a fixed landing gives the same static coefficient at the landing's Manhattan distance) follows REVIEW25 statement 7, "More generally, each shortest path to a fixed landing gives this same static coefficient".

## Gaps

- The limits are iterated (h to 0 at fixed D, d), with no joint limit; at a zero of the cut volume (V_d(0) = 0) no relative error is asserted.
- Part (a) in the form Pi_xo = Theta_a[n_x C_a(infinity) + o(1)] is the transcriber's assembly of step 3 (multiple shortest paths), step 6 and REVIEW25 statement 7.
- The proofs of s-distance, s-remainder, s-coefficient, s-series, g-additivity, l-axial and l-volume are reused at the new geometry (remark Transfer). The report writes T*_m for Theta_m and m_x for n_x.
- The window with d growing is not covered (cu-window).

## Checked

REVIEW25 §4: the referee's occupied-site depth-first enumeration of simple paths (walks.c, identities.py) for 1 <= D <= 3, 1 <= d <= 4; V_d(infinity) = 1, 1, 1, 4/3, 23/12 for d = 1..5; C_1 = sqrt(pi)/2, C_2 = 1/sqrt(3); cubic coefficients 3 sqrt(pi) and 2 sqrt(3). No disorder sampling enters any proof.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item C3 (REVIEW_T3 lines 412 to 427; shared with `cu-pointwise`). Verdict: "CORRECT". For `cu-fixed-distance`: the approximation of `cu-diamond` (e), display (4), controls any fixed site in a fixed cube containing all shortest paths (m >= a = |x|_1), the error is o(Theta_a), and n_x = a!/prod |x_i|!; the additivity argument of REPORT25 section 7 steps 2 to 6 (REVIEW25 section 4), in four points: finite-patch two-endpoint formula and the sector mechanism; chart of one shortest path and Schur elimination; vanishing of the off-path part and of the physical detunings, with the density tending to the one-path expression; limsup and liminf by disjoint tubes, with the constant C_a(infinity) per path. "No statement, order of limits or constant changes." No replacement; a sentence was added to the remark Reading.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
