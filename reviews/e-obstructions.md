# e-obstructions

## Verdict

ACCEPT AFTER REPAIR (REVIEW_D3.md, table row e-obstructions, line 8, and section e-obstructions, lines 151-184). The table: "The stated bounds miss the benchmark. The nine-site correction has negative sign, and exact Dirichlet moments confirm the quoted ratio. The conclusions concern the available estimates." Line 153: the node is an attribution and scope node with no freestanding proof in the record; "needs" risks construing sufficient hypotheses as necessary conditions; the source and node give the first correction in (b) without the minus sign, and "direct integral" omits the integration method.

## Repairs

1. (a): replaced by "The proved cone-count bounds apply at a>=2, sigma/J>=21, or sigma/J>=12 for the capped version. The available estimates for extending the physical simplex do not cover the benchmark R=10, sigma/J=2.309", with the numbers 1764, 576, -1.64, 15.78674076, -1.52, 9.57348152, -7.04 and beta = 2.366694928... Applied (statement (a), step <1>1).
2. (c): replaced by "The report establishes no overlap for the full, fixed-disorder, fixed-box population at the benchmark. Such an overlap would require a controlled comparison of remainders. The limit in e-square has d -> infinity at fixed positive delta, whereas the benchmark has d = 11." Applied (statement (c)).
3. (d): follows from the repaired e-split bound and the front expansion when sigma = sqrt(b)/t, different from fixed benchmark disorder. Applied (statement (d)).
4. (b): signed coefficient -27.0811000103.../sqrt(b); direct integral enclosure [2.98990131692931, 2.98990131692932]e-6 at b = 3; both reported methods are scrambled Sobol estimates; 27.047 at 10^8 bounded between 27.04675 and 27.04681. Applied (statement (b), step <1>2).
5. (e) and the table: fixed-support amplitude bound 2^|S|, no summable time-uniform tail; "time-uniform absolute support tail not established" in the tree row; KO row, residence-time row (first exterior shell 1<s<9/8), column row, front row ("the bound (6) grows at fixed positive sigma"), gap row. Applied (statement (e), (f)).
6. Dependencies unchanged (the eight nodes of the group); the referee's dependency paragraph concerns the other nodes.

## Gaps

The estimates of the signed shell computation proposed in the report (sec. 9) were not carried out; (g) records historical judgments from which no probability bound follows. The example in (b) says nothing about cancellation in the full signed sum.

## Checked

Exact rational Dirichlet moments with Taylor degrees 19 and 20 give the enclosure [2.98990131692931, 2.98990131692932]e-6 for the ratio at b = 3; coarse analytic bound 1/(8!(2pi/3)^4/3) < 3.87e-6. The source's direct estimate 2.9898703061e-6 and tangent Gaussian estimate 2.5789848096e-6 (about 14% below) are scrambled Sobol estimates with 2^18 points. Thresholds: 16 - (sigma/J)^2/25 = -1.64 at 21, 15.78674076 at 2.309; 10 - 2(sigma/J)^2/25 = -1.52 at 12, 9.57348152 at 2.309.

## Scope of this record

The referee read the node file and its source (the node file's statement and proof were compared with the report section); the repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
