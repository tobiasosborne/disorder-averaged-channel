# fm-positivity

## Verdict

Verdict table row 4 (REVIEW47 line 10): "4 | CORRECT | Exact return brackets and the three positivity obstructions reproduced." Section 4 steps 7 to 9 (lines 95 to 105). Accepted statement 5 (line 195), status "Checked, positivity obstructions after factoring": "At the same lattice benchmark, P_10(sqrt y/J)/(c_22 y^{11}), c_22=4/(11!)^2, admits neither a positive Laplace mixture nor a positive Stieltjes mixture on x>=0, even on a right neighborhood of y=0. The tests are the explicit negative square and variance in section 4. With y=(J/lambda)^2, A_10(lambda)/(c_22 22! y^{11}) has no positive Stieltjes mixture on a right neighborhood of zero by the variance -177405113808353917979/5323500000000000. These proofs use no earlier node. ft-positivity concerns the unfactored time observable; REPORT38 is a comparison for the exact first five coefficients."

## Repairs

None required. The referee's forms are used: the coefficient computation with the factor 4 exact through degree 30 and "c_22=4/(11!)^2 and c_24/c_22=-23/144-(11/156)(2309/1000)^2" (step 7, line 95); the forward-difference identification of the Laplace moments and the successive-subtraction identification of the Stieltjes mean and second moment (step 8, line 97); the real-axis remainder 21 K_32 |Jt|^32/32! with K_32=prod_{j=1}^{32}(8+4(sigma/J) sqrt j) and the equivalence of the ordinary Stieltjes class a+b/y+int (y+t)^{-1} d xi(t) with the tested class (step 9, line 105).

## Gaps

"This excludes a positive Stieltjes representation in inverse squared width after dividing the escape by its leading power, on any right neighborhood of y=0 ... The same calculation makes no claim about a positive Laplace mixture for f_A, signed rational approximation, or other normalizations. The two unfactored time obstructions were already in ft-positivity" (line 105). The five coefficients are not checked beyond degree 30, and REPORT38's later coefficients and its claimed time horizon are not checked (line 95). The referee's replay of the five coefficients is a rerun of the author's script (see Checked), not a separately written program.

## Checked

Exact rational arithmetic. Line 95: "The degree-30 reproduction is self-contained ... The five rationals through degree 30 reproduced REPORT38's corresponding outputs. The derivation and arithmetic of this test use no unrefereed statement from REPORT38 and check neither the subsequent coefficients nor its claimed time horizon." The five rationals are in theory/large_t/review47_scratch/replay/escape30.log (the replay, in review47_scratch/replay/, of the author's escape30.py; the files are identical to theory/large_t/scratch47/escape30.py and escape30.log). Lines 97 to 105: the Laplace square -104473221152208093292021178700083/583064097033600000000000000000000000 (< -0.000179), the time Stieltjes variance a_2-a_1^2 = -1043621529158593589/7665840000000000000 (< -0.136) and the Abel Stieltjes variance u_2-u_1^2 = -177405113808353917979/5323500000000000, which the referee's independent program theory/large_t/review47_scratch/independent_bounds.py computes in exact fractions from escape30.log (its log independent_bounds.log prints the three numbers; the program asserts that the square is below -179/10^6 and the time variance below -136/1000). The replay table of the referee (line 184) also lists extra38.py (review47_scratch/replay/extra38.log prints the floating values -0.00017917965 and -0.13613922664 and the sign checks). Not recomputed independently by the referee: the coefficients by a program other than the author's; the remainder bound K_32 (proved in the text, step 9, not by script).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
