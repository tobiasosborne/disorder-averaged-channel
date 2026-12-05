# sr-bond

## Verdict

REVIEW28 summary table (line 11), item 3: "**CORRECT**. The uniform factor is (2h/5)e^{-17h^2/8} for the finite joined graph's squared-mark density." Detailed verification: section 1, paragraphs "§3 ⟨1⟩1" and "§3 ⟨1⟩2" (lines 23-29). Accepted statement 3 (REVIEW28 section 7, line 226): "For every h > 0, every deterministic real E, two finite open rectangles with their internal bonds intact and only one cross-bond u,v, any source a on the left and any landing set S on the right, the annealed squared-mark density satisfies (1) with factor (2h/5)e^{-17h^2/8}. The conditional inequality holds at regular energies after averaging the two endpoint Gaussians, with conditional detached densities on the right. The joined density integrates to the plateau on that modified graph. Inputs are g-marked (b), b-inputs (b) and the Gaussian mean convolution."

## Repairs

None required. The referee notes that the constant uses no upper bound on the Schur shifts, no rectangle-size constraint and no energy cutoff (line 27), that the omitted zero-port states can only add to the (a,x) mark and that at a regular E with g different from 0 the port equations preclude a zero-port state (line 25); the node records both. The everywhere statement uses the Gaussian sample-mean smoothing proved in REVIEW28 section 2 (node sr-window (3)).

## Gaps

- The referee states (line 29) that there is no comparison transferring the single retained bond estimate to the full interface, and that even for one bond the integral of q_L q_R need not equal the product of the integrals. The node says so in its Scope remark.
- The residence-measure identity of f-measure is a time-domain identity and is not the root-averaging step (lines 25, 42 of the report); not used.

## Checked

- The two-port calculation: the port equations give the potentials t_u + g r, t_v + g/r, the state (p + r z)/||p + r z||, the Jacobian factor |g|/||p + rz||^2 (energy Jacobian ||p + rz||^2, ratio Jacobian |g|/r^2) and the ratio of the (a,x) and (u,v) marks |p_a + r z_a|^2 |p_x + r z_x|^2 / r^2 (line 25).
- On the one-bond graph g = h and p, z have disjoint supports; the factor after summing over S is h X Y/(U + r^2 V) times the two densities; pairing r and -r multiplies rho rho by 2 e^{-h^2(r^2 + r^{-2})/2} cosh(h(t_u r + t_v/r)); on 1 <= r <= 2 the maximum of r^2 + r^{-2} is 17/4, U + r^2 V <= U + 4V <= 5UV, and the interval has length one (line 27).
- Closed-form arithmetic only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item B2 (REVIEW_T3 lines 336 to 351). Verdict: "CORRECT". The finite-volume smoothing lemma (REPORT28 section 4, REVIEW28 section 2), independent of h and of the shape or edge set: the expected measure is the convolution of the centered one with N(0,1/N), so q(E) = M sqrt(N) int exp(-N(E-u)^2/2) d mu^cent(u), continuous, and positive wherever the total mass is positive. "In sr-bond the detached factors and the joined density each have this version, extending the a.e. inequality by continuity." No replacement; a sentence was added to the remark Reading.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
