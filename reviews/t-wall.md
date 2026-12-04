# t-wall

## Verdict
REVIEW11 row B, section 2 wall definitions and expansion (3) (line 9): "Correct as written" ("The two exit-payoff correctors cancel the linear boundary defects and the quasimode has sufficient overlap with the top eigenfunction"). Detailed in REVIEW11 section 5, lines 106-135.

## Repairs
None required. The referee adds that the top-exit probability bound is (x+3)/(D+3), which implies the report's bound (line 108), and that the minorization mass is at least .03^3/8 = 3.375 x 10^-6 (line 110); neither changes the statement.

## Gaps
The extrapolated digits of a_0 have no certified error (line 118). The numerical tests are consistent with the proved error order O(L^(-7/2)) but do not establish that order or certify a further term (line 135). The report defines a_1 only through the limit; the exact value a_1 = 1/2 is the referee's (line 112).

## Checked
Numerical evaluation of the closed-form kernel (no disorder samples; one thread at positive niceness): uniform-cell Galerkin discretization with exact polygonal cell-pair areas, 64 and 128 cells per unit, two-grid extrapolation. a_0 approximately 0.297952 (widths 8, 16, 24; 64 to 512 cells per unit; at width 24 raw values 0.2979527943 and 0.2979523413, extrapolated 0.2979521903). a_1 = 0.5 numerically and exactly (conditional mean of the next endpoint is -1/2, so m_1 = -1/2 and e_1 = 0). Eigenvalue table for 0.25 <= tau <= 256 (lines 120-133); shifted-term absolute residual from 6.63 x 10^-6 at tau = 32 to 1.96 x 10^-9 at tau = 256 (line 135). Scripts: theory/large_t/review11_scratch/check_kernel.py and check_kernel.out.

## Scope of this record
The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
