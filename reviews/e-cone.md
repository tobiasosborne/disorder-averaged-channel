# e-cone

## Verdict

Accepted parts: "Step 1, word expansion --- correct as written" (REVIEW line 52); "Step 2, disintegration --- correct as written" (line 54); "Step 3, power and first correction --- correct as written" (line 56); "Step 5, edge multiplicities --- correct as written" (line 58); "Step 6, cone quadrature --- correct as written" (line 60). Step 4 (the examples of REPORT sec. 2.4) and step 7 (the numerical item of sec. 2.7) are not reviewed as such; the referee re-checked some of the examples numerically (lines 72-74).

## Repairs

None required. The referee's step-by-step justifications (Jacobian one on each orthant, quadratic form I + 11^T with determinant k, positivity of the leading shared integral, codimension r + e of the matched set, last-exit tree argument, derivative of absolute value one in the Fourier inversion) are included in the proof of the node.

## Gaps

The examples of step 4 (shared-support words, shortest words to (j,l), the two crossing pairs at (1,1), the ket o,(1,0),o,(1,0),x against o,(0,1),x) are not refereed and are kept out of the statement, in a remark "Not refereed.". The sec. 2.7 enumeration and sampled comparisons are the report's own checks. The referee did not evaluate high-degree signed counts.

## Checked

REVIEW lines 72-74: plaquette words O,A,O,A,X and O,B,X, B(u;L) = u_A[(L-s)^2/2 + (L-s)u_O^+]; at s = 17/16, u = (s/4, 3s/4, -s/2, -s/2): B(u;1) = -0.0116729736, B(u;5/4) = 0.0536956787; first-shell positive integral 0.01050194105 below 0.07947285970 = L^6/(4!2!); next shell and v = 2 passed; domination and norm bound at all 49,152 sampled shell points over four sign patterns. Open 5x5 square: every edge class agrees with (2) at lengths 2, 4, 6, 8 (4,644 return words, 3,456 open words at length 8). Crossing pair: Fourier cone probability 0.304086724 equal to the bivariate Gaussian value; B_1 = -s moments -3.325298834 (Fourier) and -3.324607369 (projected Gaussian); at b = 9 cubature 0.047717371 and 0.047711337, uncut Fourier 0.047636693; induced-plaquette tree-current check (see e-tree). The referee states that these test low-order arithmetic and normalisation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
