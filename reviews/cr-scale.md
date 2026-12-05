# cr-scale

## Verdict

Verdict table row 5 of REVIEW34 (line 11): "5. Benchmark curvature and scale | **CORRECT, eligible for checked** | The author's interval certificate and an independent six-index computation with complex Cauchy sums both certify the intervals." Section 5 (lines 100 to 162): <1>1 author's computation, <1>2 independent truncation and its remainder, <1>3 independent derivative bound, <1>4 reproduction ("These are printed enclosures. The checked statements are the two strict intervals in (9), including the rounding s_h = 1.30864 to six significant digits. The certificates are proofs by interval arithmetic with a rigorous infinite-matrix tail and rigorous derivative remainders."). Accepted statement 5 (REVIEW34 section 7, line 208, "Checked, certified benchmark scale").

## Repairs

None required.

## Gaps

- The identification of v_h and s_h with the physical profile is ch-profile, not this node; the node's statement is the two intervals at h = 1000/2309.
- The older tables in REVIEW20 and v-curvature only report floating-point values (line 151).
- The author's mixed float comparison for the preliminary assertion on lambda has ample slack (line 106); the actual scalar signs and interval comparisons use exact rational or outward-rounded decimal inputs.
- The interval for s_h is certified by its own printed enclosure, not as 2 sqrt of the lower or upper end of the v_h interval (2 sqrt(0.4281320) = 1.3086359, just below 1.308636).

## Checked

The author's script scratch34/certify.py (160-bit Arb ball arithmetic; exact rational bisection and stencil coefficients; output in review34_scratch/author_certificate.out): lambda = [2.32852425377 +/- 2.33e-12], R_tt = [1.21868 +/- 5.23e-6], R_lambda = [-1.222450 +/- 6.04e-7], v = [0.428133 +/- 9.02e-7], s = [1.30864 +/- 3.10e-6]. The referee's independent six-index computation with complex Cauchy sums (review34_scratch/independent.py, output independent.out; imports no author code): Lambda_0 = [2.328524254 +/- 4.71e-10], R_tt = [1.218684 +/- 4.02e-7], R_lambda = [-1.22245039 +/- 5.77e-9], v_h = [0.4281333 +/- 4.94e-8], s_h = [1.3086379 +/- 5.76e-8]. Both scripts terminated with passing strict endpoint assertions. Exact arithmetic check: review34_scratch/arithmetic.py (stencil moments and Schur thresholds). Commands from the project root, one thread each, as printed in REVIEW34 lines 153 to 160. Truncation remainders of the referee: matrix error below 10^-12 (six indices, |lambda| >= 1.7), complex-tail constants 8/k^2 and 4/(k-7)^(i+j), root-of-unity filter error 40 j! (2r)^-j 2^-40/(1-2^-40).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
