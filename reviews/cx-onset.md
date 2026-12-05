# cx-onset

## Verdict

Verdict table row 5 of REVIEW37 (line 13): "5. Onset | **CORRECT** | (13) bounds the defect of the *shifted* clipping. Substitution in the proof gives (14) for cr-abel (a)-(c). The benchmark bounds (15)-(16) compare sufficient distances." Section "Revised onset, §3.3" (lines 48 to 72): step 1 "Defect and identification of the boundary function" (lines 50 to 52), step 2 "Slack audit" with its table (lines 54 to 64: "The onset of ch-crossing at fraction 1/2 is kept. This verifies cr-abel (a)-(c) at (14); invoking its printed theorem alone would only give the old onset."), steps 3-4 "Benchmark size" (lines 66 to 72: "For the new pool, on [4/5,13/10], the comparison D <= D_* <= D^{10^13} is analytical"). Accepted statement 2 (REVIEW37 "Statements eligible for acceptance", line 117).

## Repairs

None required (verdict CORRECT). The node follows the wording of accepted statement 2 where it is narrower than the report's summary: the constant (13) is for the shifted clipping (-y-k_E-W)_+; the six substitutions in cr-abel (A) are exactly the truncation constant and C_F, C_A, C_2, C_3, C_4; statements (a) to (c) of cr-abel, with original normalisation, error (d-1)^{-1/20000} and bracket displacement (7); the benchmark bounds compare sufficient distances only (statement parts (b), (c) and the closing paragraph of the statement). The slack audit of the node (step ⟨1⟩2) gives each row of the report's table with the referee's version of the same row in parentheses (REVIEW37 lines 56 to 62).

## Gaps

- The decimal evaluations (25.31272 for both triple-logarithm bounds on D_*, 8.8795514e10 for the cutoff K, 2.1572820e23 for the lower bound on the old onset) are floating point without certificate (REPORT37 section 3.3 steps <1>3, <1>4 print 8.8795514e10, 2.1572820e23 and 25.31272; REVIEW37 line 106 prints 25.312717615 and 2.15728197142e23, and lines 72 and 106 call the decimal evaluations floating point without certificate). They are recorded in the remark Check of the node; the analytic inequalities are proved.
- No necessary onset is inferred (REVIEW37 line 72: "No necessary physical onset is inferred."). The node says so in the statement and in remark Check.
- Part (d) of cr-abel (fixed width multiplier) is not part of accepted statement 2 and is not claimed at D_*.
- The step "three base-ten logarithms ... is at least the first right side of (15)" is transcribed as the report and the referee state it; the arithmetic is not written out in either source.
- The arithmetic D_* <= 2 + ceil(D^{100*10^10}) + D^31 <= D^{10^13} that yields the exponent 10^13 from H_sharp <= D^100 and d_0 <= D^31 is written out by the transcriber (remark Reading (iv) and the last sentence of step <1>4, <2>6); the conclusion D <= D_* <= D^{10^13} itself is printed in REPORT37 (16) and in REVIEW37 lines 66 and 117, the sources giving only H_sharp <= D^100 and d_0 <= D^31 before it.

## Checked

The referee read the proof of the defect, the slack table and the benchmark bounds (REVIEW37 lines 50 to 72). The referee's rerun of the author's script prints both endpoints of the triple logarithm of D_* as 25.312717615 and the old lower bound as 2.15728197142e23 (line 106), as deterministic floating point without certificate; the analytic inequalities are "proved separately" (line 106). The independent script review37_scratch/independent.py verified the mesh, cap, gap and deep-discard powers by exact arithmetic (identities only, line 108).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6a.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below.

- CX1 (step ⟨1⟩4 ⟨2⟩6, the chain for the benchmark distance): CORRECT. No change.
