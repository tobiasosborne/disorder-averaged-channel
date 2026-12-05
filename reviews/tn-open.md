# tn-open

## Verdict

Verdict table row 9 (REVIEW43 line 15): "9 | CORRECT AS AN ESTIMATE | The stated dense count gives log_10 work about 4214.50 at rate J." Section 8 "Independent check, costs and precedence" (lines 123 to 146), paragraph at line 142: at rate J, W = 63, n_E = 5,215,922,562 and log_10 D = 32.5467931 in floating point; D^{2W} dense row-map entries, each an open horizontal chain of W matrices of size at most D; O(W D³) per entry, W rows and 441 n_E marked midpoint integrals give O(441 n_E W² D^{2W+3}); the referee obtains the logarithms 4214.4968, 37344.7428, 455008.4049, 5534569.9746 for the four rates; the polynomial and table setup costs are smaller; the MPS cap D^{⌊W/2⌋} is the exact bipartition bound; for an assumed bond q a row MPO of bond D gives intermediate bond Dq, and the row count O(W D^5 (1+q)^3); the two terms of (8) sum to at most e^{-7}+4√2 e^{-10}, the energy tail is below 0.002, and the midpoint, local moment and arithmetic charges are at most 0.001 each; "The report consistently identifies the scalar operation scale as an **estimate**"; "Precision and memory costs are outside the unit-cost count." Section 8 lines 144 to 146 on precedence. The row is an open row: the estimate is recorded, not claimed as a result.

## Repairs

None required. The statements of the node are limited to what the referee accepts: an estimate of a specified algorithm, "not a lower bound on effort".

## Gaps

No contraction was run ("No large contraction was run", REPORT43 §8). Evaluated 0.01-accurate intervals at the three narrower widths are missing: the certified intervals of tn-endpoints at rates 0.1J, 0.01J, 0.001J are wide. The report's section 9 (what failed, precedent, next tests) is not an accepted statement: the referee verified the cited precedents "at abstract level" for disorder ancillas, binary purification, two-dimensional iPEPS, a discrete Gaussian auxiliary layer, temporal influence matrices, supersymmetric DMRG and conserved-quantity effective disorder; "The scalar φ⁴ precedent is noncompact-field tensor quadrature. These support the report's comparison and provide no priority claim for the abstract tensor-network or graded-integral mechanism." The report read Kadoh et al. in the full-text methods section and the abstract; the Hubig–Cirac and Zhu et al. comparisons rest on the project's abstract-level note LIT4_tensor (items 4 and 6); the other sources were read at abstract level. The odds in the next tests (2 in 3; below 1 in 4) are the author's.

## Checked

Line 142: the four logarithms 4214.4968, 37344.7428, 455008.4049, 5534569.9746 (floating point), W = 63, n_E = 5,215,922,562 and log_10 D = 32.5467931 at rate J were recomputed by the referee. Line 142: the error budget at the cost parameters. Line 144: "The record examined contains no earlier evaluation of these four endpoints." (a statement about the record of the project, not a recomputation).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
