# r-upper

## Verdict

REVIEW22 summary table (line 7), item 1: "**CORRECT**. (1)-(3), (6) and (7) hold at their stated ranges and constants." Detailed verification: section 2 "Steps 1-2" (lines 34-36), "Steps 3-4" (lines 38-50), "Steps 5-6" (lines 52-60), "Steps 7-8" (lines 62-64). Accepted statement 2, first paragraph (REVIEW22 section 7, lines 159-163): "Let l >= 1024, m = floor(l/1024), C = 4 l^2, s = 1 - l^{-2}, theta = -log b_* - 20x/(m+2), H_* = 4C(2m+3)^2 e^{theta(m+1)}, C_+ = 2 + 8 M h^s H_* e^theta (4h + sqrt(2 theta)). For every d >= 1, in finite open squares and on the lattice, P_d <= C_+ (1+sqrt d) e^{-theta d}. The new box inputs at l >= 10^7 are l^6 b_*^m for the s-moment at |E| <= 2, and l^{-25} b_*^{k_1} at |E| > 2, k_1 = floor(l/(100x)), on each corresponding geometric boundary in any deterministic induced intersection. At 1024 <= l < 10^7 the l^6 b_*^m bound at radius m holds for all real energies. The proof uses the exceptional moment bound above, b-inputs (a)-(c), and the algebra and integration arguments of b-upper and y-upper at the explicitly checked sizes."

## Repairs

None required. The referee's explicit values are written into the node: the factor 2048 in the sea-product bound and the enlargement with 1024 (lines 34-36), e_0 = 2 e^{l/8} h^2 16384^{m+2} (lines 38-43), the amplification 40(2 + |v_{i+1} - E|) and the budget log 2 + 10(m+2) + 8(m+1) < 3l/8 (line 43), the cost 100 l^4 h^{3/2} < log 2 (lines 45-49), the multipliers 1152 l^{-21} and 1152 l^{-10} (line 62), and the extension below 10^7 (line 64).

## Gaps

- `b-upper`, `y-upper` and `b-inputs` are stated at other parameters (m = floor(l^{1/8}), m = floor(l/(1000 x)), l >= e^{10000}); the node uses their proofs at the present parameters, with the inequalities checked in the report and by the referee (statement 2: "at the explicitly checked sizes"). There is no separate referee report on those nodes at the present parameters.
- Step 1.5 (outer energies) and 1.6 (the density saving) are used for |E| > 2 only; the plateau bound uses them through the multiplier at radius k_1.
- The uniformity "in any deterministic induced intersection" is for boxes about a site; the lattice passage is by part (c) of `b-inputs` at h < 1/64.

## Checked

- The three exceptional exponents of (5) are each below -l/100 using 20x + 100 < l/1000 and l/1024 < m+1 <= l/1024 + 1 (line 36).
- Outer energies: three relative logarithms with the bounds 4Ch^s/b_* < 20 l, 4Ch^s <= e^{-l+3x}, k log(20 l) < l/80, N <= l^2/100, log(2CN) <= 6x (line 58); k >= 350 x from l >= 35100 x^2 (line 60); the density saving 1 - .95(1 - e^{-1/2}) < 3/4 and the relative log 6x - k/8 (line 60).
- The extension at 1024 <= l < 10^7: 6x <= .041 l, m log(20 l) < .020 l, log 2 + 10(m+2) + 20 m < 3l/8, 4 + 2C(1 + l^2) e^{(5x+1)/1024} < l^6, theta > 0 (line 64).
- The author's script theory/large_t/scratch22/check.py and the referee's theory/large_t/review22_scratch/check_exact.py both passed (rational arithmetic, REVIEW22 section 6, lines 140-147). No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
