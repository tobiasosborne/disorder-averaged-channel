# rp-residual

## Verdict

Verdict table row 3 (REVIEW49 line 9): "The residual-only implication using all-current siblings is **FALSE** by the two-leaf Gaussian example." Section 4 step 3 ("False residual-only implication", line 112) and the second half of statement 4 of section 7 (line 177): "Vanishing residuals on every test computed with all siblings already numerical do not imply zero root error for general bounded tests. For two independent standard Gaussians, point-mass-zero rules and g(x)g(y) of §4, all such residuals vanish and the root error is (1-1/√2)^2." Status accepted (the obstruction is accepted).

## Repairs

None required. The line-112 statement that the example "concerns a general bounded root test and does not claim that Anderson escape realizes the product example" is in the statement and in the remark Scope.

## Gaps

Not claimed: any statement about the Anderson escape; the general definition of the all-current-sibling test for deep trees (the referee gives it only through the example; a general definition suggested by the transcriber is in the remark Reading only and is not used in the statement or the proof). The proof is self-contained: no earlier node (line 177: "none for the identity or counterexample").

## Checked

Analytic: the Gaussian integral E exp(-X^2/2) = 1/√2 and the two mixed tests h_X = (1-1/√2) g, h_Y = 0 (line 112). No script of the referee is stated for this example (exact_checks.py checks a rational two-leaf toy case for the identity of rp-tree only).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
