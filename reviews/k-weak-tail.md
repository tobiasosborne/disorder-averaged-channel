# k-weak-tail

## Verdict

REVIEW8 table: line 25 (row "F3.1–2, scalar optimization, exact product tail (12), and root limit"): "Correct as written" ("The Pareto envelope is attained in the relaxed conditional-tail class, and the gamma tail gives the stated fixed-distance coefficient."); line 26 (row "One page and F3.3, scope of the strong-disorder obstruction"): "Correct with a stated repair" ("The obstruction applies to the indicated scalar product comparison under just the weak-tail hypotheses, and the 4M comparison is to the ordered axial or square-escape limit."). Detailed review: REVIEW8 §7, lines 164 to 168.

## Repairs

One repair (table line 26; line 168): the obstruction applies to the scalar product comparison under just the weak-tail hypotheses; the 4M comparison is to the ordered axial or square-escape limit of REPORT2 (13)–(14); the coefficient is not to be attributed to arbitrary geometries or sums over many shortest paths (REPORT7 §4, REVIEW7 §3); the summary's phrase "the missing information" is to be read with this scope. Applied in `k-weak-tail`: the scope paragraph at the end of the statement and the remark `Repair.`.

## Gaps

The comparison does not impose a lower bound on the actual Gaussian plateau, nor on every proof that uses a weak-tail inequality; other scalar information, multi-pivot restrictions or controls on the map from pivots to eigenfunction weights could change a bound (line 168). The Gaussian does not attain the Pareto envelope at all heights (line 164). An ordered-limit coefficient cannot certify a fixed-disorder threshold without further uniform estimates; the threshold 11.85 is by a different argument and is not improved.

## Checked

Line 164: the layer integral a^s/(1-s), the minimum at s = 1 - 1/log(1/a) equal to e a log(1/a); the centered Gaussian moment 2M/(1-s) + O(1) and e^y/y >= e. Line 166: the tail min(1, a/t) is the law of a e^Y; quantile coupling gives the product dominance; the event is a sum of Y_j exceeding d log(1/a), whose gamma survival function gives (12), also for d = 1; the leading coefficient (2M)^d d^(d-1)/(d-1)! and the root limit 2 M e by Stirling. Exact formula; no numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
