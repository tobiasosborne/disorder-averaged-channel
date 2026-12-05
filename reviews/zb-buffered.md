# zb-buffered

## Verdict

Verdict table row 2 (REVIEW42 line 8): "2. Buffered criterion | CORRECT | All translated templates on arbitrary induced depletions, followed by the infinite-lattice conclusion." Section 2 (lines 50 to 56): "Step 1-2" (lines 52) and "Step 3" (line 54). Accepted statement 2 (line 132): for 0<s<1, c_s = E|v|^{-s}, C_s = 2^{1-s/2} c_s, a finite template o in S in B_r, S^+ the one-neighbour enlargement, b_s(S,E) as in (1): if b_s(S,E) <= q < 1 for all real E, q>0, then with nu = q^{1/(r+2)}, sup_t P_R(t) <= [4 + 16M(4h+1)h^s C_s (2r+3)^2/(q(1-q))] nu^{d/2}; H is almost surely pure point.

## Repairs

None required (the verdict is CORRECT). The node follows the wording of line 132.

## Gaps

The phrase "finite nearest-neighbour template" of the report is not defined by either document (the referee writes "finite template"); the node uses only o in S in B_r. The conclusion of the infinite-lattice bound is obtained by the argument of REPORT42 section 3.1 steps 4-5, which the referee reviews in section 1 (lines 44-48); the node cites it as `zb-threshold` steps 4-5. The one-cut remark (line 52, last sentences) is the referee's confirmation that the omitted term in the plaquette example is strictly positive; it is not part of the accepted statement.

## Checked

No computation: the referee read the proof (lines 52 to 54), including the existence of the Schur complements at a fixed real energy by the nonzero determinant polynomial, the constant C_s = 2^{1-s/2} c_s for two distinct collar sites, the sign of the net hopping, the multiplication of the two retained factors on disjoint sets, and the tail sum of the transfer chains with A = 4 h^s C_s (2r+3)^2/[q(1-q)].

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- ZB1 (step ⟨1⟩4, the explicit K, A and the prefactor): CORRECT. No change.
