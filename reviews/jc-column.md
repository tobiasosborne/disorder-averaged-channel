# jc-column

## Verdict

REVIEW35 verdict table, item 4 (line 12): "**CORRECT**. The column identity holds at every deterministic energy. The independent-product bound at a shared vertex holds at zero energy on bipartite pieces, and gives a rate for the specified chain of squares." Detailed verification: section 5 (lines 170-203), steps 1-4. Accepted statement 5 (REVIEW35 section 8, lines 266-272): the exact identity for a genuine interior separating column of height k at any h > 0 and deterministic E; for two finite bipartite pieces meeting at one vertex u with no edges across their deletions, q^join(0) >= M^{-1} q^L_{u->a}(0) q^R_{u->S}(0); for the diagonal chain with integer side length l >= 1, a_{i+j}/M >= (a_i/M)(a_j/M), the rate in the number of squares exists, equals the infimum and lies in [0, log(M/xi_l)] with xi_l = rho(4h) 6^{-4l} [h rho(6h)]^{(l+1)^2-1}/5, and is at least 2l log(1/(8 sqrt h)) for 0 < h < 1/64. Line 203: "This is a fixed-energy squared-mark rate of the auxiliary induced graph sequence with successive articulation vertices. The spatial plane plateau is a different observable on a different geometry." 

## Repairs

None required. The node states, in its first sentence and in part (c), that the rate is that of the auxiliary diagonal chain of squares and that it is not a statement about the plane. The report's letters t_j and xi_l are renamed omega_j and Xi_l (reserved symbols of the dictionary).

## Gaps

- Part (c) is about the auxiliary chain only; it gives no statement on r_- or r_+.
- For a full column of height k > 1 the formula (1) uses the same eigenvector for the two projected intensities; no product lower bound follows (line 190).
- sr-bond is only compared (line 190); the proof of (1) is independent of it.

## Checked

- Identities: derivative d omega_j/dE = 1 + ||T_L u_j||^2 + ||T_R u_j||^2; the moving-column determinant on a three-row patch (author's script); triangular slopes and endpoint factor on a four-coordinate Schur matrix (referee's script, line 233); the parity identities G_R(-v;0) = -S_R G_R(v;0) S_R, T_R(-v;0) = S_R T_R(v;0) (S_R is the referee's P_R, the right parity matrix; P_R is reserved, the node writes it as a capital sigma), s_R(-v;0) = -s_R(v;0) (line 188). Arithmetic: z = 8 sqrt h < 1 for h < 1/64. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
