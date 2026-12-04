# e-count

## Verdict

"Claim (3) and its finite-degree version are correct as written" (REVIEW line 3). Step 1 shell domination, step 2 degrees and Gaussian bound, step 3 subtracting exterior shells, step 4 finite-degree version: each "correct as written" (lines 9, 16, 34, 36). Step 5: "correct as written for the stated power counting" (line 42).

## Repairs

None required. The referee gave the exact value beta = 24(log 3 - 1) = 2.366694928035... (line 26; the report states beta > 2.36) and the explicit consequences ||C_t - p_t||_1 <= E(a), ||C_t||_1 <= 1 + E(a) (line 32). Both are in the statement of the node (parts (a), (b)).

## Gaps

The referee did not evaluate the high-hopping-degree signed count (line 77). The report's step 5 content/cost paragraph is covered only "for the stated power counting"; the claims there about algorithms and cost (exact integer tree determinants, interval enclosures, no competitive complexity bound, support-ordering tail open) are not verified. Sharp exponent and prefactor of the remainder in (2) are unknown.

## Checked

Shell domination, mass check and norm bound numerically on a plaquette pair at 49,152 sampled shell points (line 72). Arithmetic: k <= ceil(24a) + 1 <= 24a + 2 <= 25a for a >= 2; 10 - 288/25 = -1.52; derivative 16 - 576v/25 <= -7.04 for v >= 1 (lines 36-40); (16 - 21^2/25) v = -1.64 v (line 20). Repeated plaquette walk pair: h = 6, d = 4, growth like t^2 (line 42).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
