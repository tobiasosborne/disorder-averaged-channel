# sr-coupling

## Verdict

REVIEW28 summary table (line 13), item 5: "**CORRECT**. The sample-uniform floor is false at each prescribed energy, with exact cancellation and positive probability of arbitrarily small nonzero coupling." Detailed verification: section 1, paragraph "§3 ⟨1⟩4" (lines 33-35). Accepted statement 5 (REVIEW28 section 7, line 228): "For every h > 0, every prescribed real E and every open 2x2n rectangle with n >= 2 and the central lower seam pair as ports, the effective real coupling can vanish with invertible deleted operator. For every epsilon > 0 there is positive passive Gaussian probability of 0 < |g| < epsilon. The conditional port-to-port density is at most pi M^2 |g|. The coupling construction uses finite Schur complementation, and the density bound uses g-marked (b). r-seam is a comparison of scope."

## Repairs

None required. The referee supplies the derivative g'(0) = -h^2/(t_L t_R) different from 0 for the perturbation of the first top diagonal (line 33) and the remark that the exact zero set has probability zero (line 33), both written into the node (parts (b) and the proof).

## Gaps

- Scope (referee, line 35): the two-row rectangle is a two-dimensional counterexample to a sample-uniform assertion; its size carries no inference about the lattice rate; the obstruction differs from the incompatible-band, arbitrary seam-column obstruction of r-seam; neither obstruction estimates the probability of low coupling under weights given by the two distant endpoint responses. The report (summary item 2) states that the refutation concerns the mechanism of (4), not the fully annealed estimate (J) of r-joining; the node says so.

## Checked

- Author script: its four two-row examples (4, 6, 8, 12 columns) passed with exact rational arithmetic; for the four-column example h = 2/5, E = 0: corrected vertical magnitudes 128/315, prescribed top potentials 754/19845 and 142/315, direct inversion of the whole deleted matrix gives g = 0, and adding h/20 to v_c gives g = -7938/389755 (line 35).
- Referee's separate Fraction-based elimination (REVIEW28 section 6, lines 213-218: the referee reports that the independent script reproduced the four cancellations and the asymmetric example at nonzero energy and confirmed the shell-count bounds; the script theory/large_t/review28_scratch/check_exact.py prints "All rational calculations and shell-count checks passed." on success, a line that is not quoted in REVIEW28): four-column test at h = 3/7, E = 2/9, detunings 4h, 5h (left outside column) and 6h, 7h (right), bottom to top; corrected magnitudes 60/133 and 18/41; with 2h for the corrected top-right detuning and (h^2 - t_L t_R)/(2h) on the left the physical scaled potentials at the top ports are 29021/98154 and 2950/2583; direct inversion gives zero; adding h/20 gives -2337/53347.
- Closed-form integral |g| M^2 \int (1 + r^2)^{-1} dr = pi M^2 |g| = |g|/2.
- These are exact algebra checks on finite patches. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
