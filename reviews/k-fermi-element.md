# k-fermi-element

## Verdict

REVIEW8 table: line 8 (row "§3.2–4, optimized axial multiplier, interior estimate, and projection bound (4)"): "Correct as written" ("The bipartite block realizes the axial norm minimum, and the three imaginary-energy ranges give the stated constants for d>=4."); line 10 (row "§3.1, REPORT6 (7)–(7a)"): "Correct as written"; line 11 (row "§3.7, limits of projecting a whole band"): "Correct as written"; line 9 (row "One page, scope of the projection estimate"): "Correct with a stated repair". Detailed review: REVIEW8 §2, lines 52 to 58 and 66.

## Repairs

One repair (table line 9; line 48): specify that the expectation is over Gaussian disorder at every positive strength and that (4) is stated for d >= 4, with the separate bound 1/4 available at shorter distances. Applied in `k-fermi-element`: part (d) of the statement carries the hypotheses d >= 4 and expectation over Gaussian disorder, and states |P(x,o)|^2 <= 1/4 for every pair; the remark `Repair.` records it.

## Gaps

Display (3) is quoted from REPORT6 §3 (7)–(7a); the referee checked its hypotheses and conclusions in REVIEW6 §1 (line 52), not afresh. The optimality in the axial multiplier step concerns that step only (line 54). The estimate gives no improvement of the distance power of the atomic plateau, no summable central-band bound, and nothing about the escape continuous root mass (line 66); weak-disorder three-dimensional metallic behaviour is a physical expectation only (REPORT8 line 84).

## Checked

Line 52: monotonicity of the second branch in kappa; commutator identity with the transpose. Lines 54 to 56: weighted path adjacency and Schur test; lower bound by constant vectors; ab > d^2/4 gives k < 2h/d; resolvent estimate for the induced columns. Line 58: truncated real-part integral, Minkowski and (3); the three branches integrate to M k times 2, log(c/k), 1/2; minimization of c over l by l^2(d-2l). Closed-form values 0.01527356836... at (d,l) = (11,4) and 0.000202874796... at (100,33) (line 58). The bound 1/4 follows by centering (line 58). No simulation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
