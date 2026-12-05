# j-discrimination

## Verdict

REVIEW23 summary table (line 12), item 6: "CORRECT. The Helstrom comparison, the one-hop coefficients and the all-distance escape and population bounds." Detailed verification: §5 "E. Distinguishing two launches" ⟨1⟩1 (line 119) and ⟨1⟩2 (line 121). Accepted statement 6 (line 153): "For two distinct launches with equal priors and trace-preserving atomic outputs, the optimal error is 1/2 - ||Ω_i - Ω_j||_1/4. It satisfies Π_ij/2 ≤ p_err ≤ p_pos = (1/2) Σ_y min(Π_yi, Π_yj). On the plane p_err ≤ P_R(∞) whenever ||i-j||_∞ > 2R, with the stated certified exponential estimate by choosing R = ⌊(||i-j||_∞ - 1)/2⌋. On a connected graph with positive hopping and almost surely pure point spectrum the lower bound is positive. For 0<h≤2^{-64} the absolute error of the half-overlap of one-hop columns (D1) is at most D(h)/2, and 0 ≤ p_pos - p_err ≤ D(h). On the plane the coefficients of p in p_err are 1 on a bond, 1/2 at axial graph distance two, 1 at diagonal graph distance two and zero at greater graph distance. In particular the nearest-neighbour error is √π h/2 + o(h). On a finite induced patch the distance-two coefficient is half the number of ambient common neighbours. Earlier nodes used are d-structure, d-plateau and h-spatial (c), with h-certificate for the certified range."

## Repairs

None required.

## Gaps

- "At distances beyond two the result is an o(h) upper bound and the all-distance inequalities. The first nonzero term at those distances remains open here." (line 121); recorded in j-open.
- The exact Helstrom error involves four-point coefficients of the plateau (REPORT23 E); only the comparison with the one-hop columns is proved.
- The patch rule is stated by the referee for graph distance two only; the node does not extend it.

## Checked

- REVIEW23 §6 (line 126): independent site and bond pinching Kraus lists gave the overlap coefficients on five square-patch codes; REPORT23 §4 item 3 checks the exact population columns on an open 5×5 box (deterministic arithmetic, rerun by the referee, line 125).
- By hand: min(x,y) ≥ xy on [0,1]; the moment (H^m)_ij = (-J)^m times the number of shortest paths (line 119); 2D(h)/4 = D(h)/2 (line 121).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
