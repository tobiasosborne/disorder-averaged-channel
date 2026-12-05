# r-switch

## Verdict

REVIEW22 summary table (line 7), item 1: "**CORRECT**. (1)-(3), (6) and (7) hold at their stated ranges and constants." Detailed verification: section 1 "Steps 1-2" (lines 14-16), "Steps 3-4" (lines 18-23), "Step 5" (lines 25-30). Accepted statement 1 (REVIEW22 section 7, lines 153-157): "Take h = e^{-l}, l >= 10^7, 1 <= j <= l/1024, and 1 <= N <= l^2 sites of a finite induced square-lattice graph with open boundary and independent standard Gaussians. At any fixed real energy, for any entry, let s = 1 - l^{-2}, t = 1 - l^{-1}, K = e^{-4l(j+1)}, u = K^4. For any measurable F, F^+ with F + z1 in F^+ for every |z| <= 3u, E[|G_ab|^s; F] <= 100 l^2 e^{16(j+1)} E[|G_ab|^t; F^+] + l^14 e^{-2l(j+1)}. Earlier input is the interlacing and spectral averaging argument in the s-cesaro remark, with the finite-matrix bound also shown in section 1 of this review."

## Repairs

None required. The referee's constants are written into the node: the 2.2.2^s 4^t factor of step 4 and the bound 32 l^2 e^{16(j+1)} (line 20-22), the four additive terms of step 5 (lines 26-29), the gap-event estimate with the factorial moment N(N-1)(M|I|)^2 (line 16). The finite-matrix bound of the remark of s-cesaro is written out in step 2 of the node (line 16 of the referee report).

## Gaps

- The input from `s-cesaro` is its remark (a Check remark, not a statement); the referee reproduces the finite-matrix argument in section 1 (line 16), and the node writes it out as sub-step 2.1. The statement of `s-cesaro` itself (a Cesaro rate) is not used.
- The estimate is used only as an unmarked, fixed-energy local moment; it does not prove the marked estimate (17) of REPORT19 (REPORT22 section 9).
- Anything about the graph beyond the hopping norm 4h is not used; the referee's statement is for finite induced square-lattice graphs.

## Checked

- The additive terms: all four exponents are at most -2 D_* (D_* = l(j+1) <= l^2/16), the coefficients sum to less than l^14 for l >= 10^7; S_N <= 2 l^5 (line 25-30).
- The near-pole comparison: log density ratio at most 3 N u (l + 3u) < log 2; the other poles at distance at least K - u >= K/2 inside a neighbourhood; 2/K <= K/(4u) (lines 18-23).
- The closed form of the comparison exponent, REPORT22 section 8 item 1 (log u^{t-s} = 16(j+1)(1-1/l)).
- No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
