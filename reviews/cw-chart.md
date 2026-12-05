# cw-chart

## Verdict

REVIEW31 section 1, table row 3: "CORRECT AFTER REPAIR. The proof below explicitly charges large scalar increments in the exceptional small-product estimate and writes out the two-rank and time-error bounds. The stated onset, window, constants, plateau equivalent and limits all survive." The repair concerns the proportional window (cw-proportional); the chart and the overlap are in section 5.1 (steps 1-6) and section 5.2 (the overlap). Accepted statement 3 of section 8, first part.

## Repairs

The repair of REVIEW31 section 5.4 and of REVIEW31b section 2 belongs to cw-proportional. In this node the arguments that the report states in a sentence and that are the referee's own: the scale arithmetic at x_* (section 5.1 step 1), the derivation of c_E (step 2), the Markov step and the unrestricted fractional moment (step 3), the bound -l/5 and the remark that widening the full cube cannot be absorbed (step 4), the comparison constants (step 5), the segment-norm bound 1/(1+4b^2 h^{3/2}) >= 1/2 giving the rank 2(d+1) (step 6), and the overlap budgets (section 5.2). The node follows them (remark Referee's argument).

## Gaps

- This node has no repair of its own (the repair of REVIEW31 section 5.4 and REVIEW31b section 2 is in cw-proportional). Several arguments here are the referees' own, not the author's: those of the first referee (REVIEW31 sections 5.1 and 5.2) were re-derived or checked by the second (REVIEW31b sections 4, 5 step 2 and 7); the second referee's own text there (REVIEW31b section 4, including step 7 on the rank of the chart levels and step 1 on the unit-detuning coefficient) has been read by no third party.
- The report's "sea gap" and the "chart" set are read by the transcriber (remark Reading).
- The good-sea events are defined at a deterministic energy; no event uniform over the continuum of energies is asserted. The inverse-image assertion is conditional on the sea being good at the specified energy, the rank bound 2(d+1) is per sample across all energies, and the bad-sea probability is for each fixed energy; neither the rank bound nor the probability bound substitutes for the other (REVIEW31b section 9, disagreement 3).
- The span-k coefficient 2(D-1) is at unit detunings only (REVIEW31b section 4 step 1).
- Not proved: any statement beyond d = c(D) l, or at fixed h.

## Checked

REVIEW31 section 5.1 step 1: direct check at x_* that log x_* = 320 log 10 + 4 log H_0 < 800 H_0 and 6000 D * 800 H_0 < 10^{320} H_0^4; 10^4(H_0+p) x <= x^2 < e^{x/8}. Analytic bookkeeping; no sampling.

## Second referee (REVIEW31b)

REVIEW31b section 1, table row 3: "CORRECT AFTER REPAIR. The chart, overlap, both effective bounds in (2), and the joint limits at the printed onset and slope." The repair is that of section 2 (cw-proportional). Section 4 steps 3-7 (endpoint integrals, fractional sea bound, high-energy and remaining exclusions, shears and slopes, why fixed energy suffices, the rank), section 5 step 2 (overlap), section 7 steps 5-6 (proportional scales and exclusions), section 3 (ranges of the planar inputs), section 9 (disagreement 3; eligible statement item 3). The chart statement in the node carries the qualification of disagreement 3. Checks: the exact rational 6x3x3 patch check and the interval verification of the onset comparisons at D = 3, 4, 10, 100, 10^6, 10^12 (70 decimal places; all-dimensional extension in section 7), deterministic.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T4 (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T4.md`.

**Item C1** (section "C1. The deleted-root response and its pole"). Verdict: CORRECT AFTER REPAIR. Statement change: no change of statement.

- Repair and where it landed: `nodes/cw-chart.tex`, step <1>2: the deleted-root part of the proof replaced by the referee's text (Schur complement of site i in A' = H~^(o) - E with block Y, zeta = E + r^t Y^{-1} r, numerator c = q_i + r^t Y^{-1} q_{-i}, both independent of v_i; w'_i = c/(v_i - zeta); the row equation on the right-hand side; iteration condition b h^s c_E < 1 with b = 2D); the paragraph on the high-energy walk sum is already in the step; Reading (viii) added; provenance names REVIEW_T4.
- Checked by the referee: the exact deleted-root Schur check of `theory/large_t/reviewT4_scratch/check_t4.py` (item C1: pole = -652/1827, numerator = 2/3) detects the distinction between the constant numerator and the row-equation right-hand side; `theory/large_t/reviewT4_scratch/scratch31-check.log` and `theory/large_t/reviewT4_scratch/review31_scratch-check.log` are fresh runs of the archived scripts.

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
