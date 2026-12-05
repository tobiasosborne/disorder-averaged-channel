# mm-cutoffs

## Verdict

Verdict table row 7 (REVIEW46 line 13): "7 | CORRECT (ESTIMATE) | The patch radii and split-step counts are sufficient cutoffs proved by inequalities. The storage table gives address counts. Contracting the law or the tensor train at the target accuracy is an open cost." Section 4 item 4 (line 124, "Steps 3-4": (16a), (16b), (R1) = (17a)); section 6 (lines 162 to 183), item 1 (line 164, data structures), item 2 (line 168, "Step 3": the analytic basis for the three radii, the table at lines 170 to 176, the suffix workspace), item 3 (line 178, reproducibility). Accepted statement 7 (line 195): "Accept (R1) for the uniform patch error, (16b) for splitting, and the arithmetic in 6.2. At the three benchmark horizons the given radii and step counts each meet their separate 1/400 budgets, with one unmarked row matrix of the displayed sizes. Proof uses this report's item 5, with no older cutoff or localization constant required. One-event samples, index bits, intermediate bond dimensions and a deterministic enclosure of the computed curve are different quantities. Only the stated sufficient cutoffs and coordinate counts follow. ft-enclosure is earlier benchmark context and ft-open is an open-problem row, neither a dependency. No claim of minimum storage, solved contraction or improved computed escape endpoint enters the record."

## Repairs

None required. The referee notes that the report uses a slightly larger upper bound with the minus one of (R1) dropped (line 168); the node states both forms.

## Gaps

(i) The numbers are sufficient cutoffs and coordinate counts, not minima; "These figures do not determine the minimum number of live cells or compare the costs of converged nonsampling contractions" (line 176). (ii) The cost of contracting the law of the boundary matrices or a tensor train of it is not estimated (recorded in mm-open (c)). (iii) The bit columns of the report's table are address counts (the coarse column single-histogram, the fine column a lower bound for a dense address count with both positions, "not a required occupied table size", line 176); they are not part of the node's statement. (iv) The two 1/400 budgets are verified separately (lines 168 to 176); their sum 1/200 is the transcriber's and sits in the node's remark "Not refereed". (v) The strong-disorder and factorial patch alternatives are not used in the table.

## Checked

Lines 168 to 176 and 178: the referee bounded e^a between rational Taylor endpoints, used monotonicity of y - 1/y to bracket 2 sinh a, lower-bounded e^{(aL - 2JT sinh a)/16} by a positive Taylor polynomial and raised it to the sixteenth power: rational upper bounds on the patch error 738/1,000,000 (JT = 7, a = .75, L = 28), 1,065/1,000,000 (JT = 70, a = .43, L = 167), 1,943/1,000,000 (JT = 700, a = .22, L = 1456), each below 1/400. With m = ceil(400 * 8 * (2309/1000) T^2 V), V = 4.2, 5, 5.8, (16b) is at most 1/400 for every t <= T with delta = t/m; the inequalities e^{V^2/2} > 2N were verified independently with rational lower bounds (N = 3,249, 112,225, 8,485,569; m = 1,520,616, 181,025,600, 20,998,969,600; entries 3,306, 112,560, 8,488,482). The referee's independent.py (Fraction arithmetic; output independent.out) prints the patch bounds 738, 1065, 1943 millionths and the step counts and asserts err < 1/400, exp(V^2/16)^8 > 2n and 8 sigma T^2 V/m <= 1/400. The referee also reran both original commands (single thread, virtual-memory limit, nice level 10); the rational cutoff tests and the exact Schur checks passed. No sampling was used. The status checked rests on these exact and rational computations of the inequalities; the analytic proofs of (R1) and (16b) were read.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6c (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6c.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below. MM3: CORRECT AFTER REPAIR, statement unchanged. The last parenthesis of proof step ⟨1⟩5 was replaced by the referee's: both rational checks use the second, larger bound of (1) (minus one dropped); the report proves it below 1/400; REVIEW46 bounds the same expression by 738/10^6, 1065/10^6, 1943/10^6; these also bound the first expression. MM5: CORRECT. The remark headed ``Not refereed'' (sum of the two budgets) now reads ``Refereed in REVIEW_T6c (item MM5): correct'', with the referee's form: for the disorder-averaged finite-time escape probability, with the same launch, detector and restricted field in both patch evolutions, the bound $1/400+1/400=1/200$ holds pointwise in $t\in[0,T]$; it concerns the exact average of the specified split-step probability. It stays a remark, outside the statements. MM6, rows 7 to 11: CORRECT, no change. Status unchanged (accepted).
