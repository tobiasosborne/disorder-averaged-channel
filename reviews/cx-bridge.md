# cx-bridge

## Verdict

Verdict table row "Additional theorem (17)" of REVIEW37 (line 15): "Additional theorem (17) | **CORRECT** | Expected range for an iid Gaussian increment bridge, with explicit remainder." Section "Gaussian check, numerics and provenance", first paragraph (line 104). Accepted statement 6 (line 121): "For iid N(0,v) increments, v > 0, conditional on zero sum, the expected range over n >= 2 steps is sqrt(pi v n/2) + sqrt(2v/pi) zeta(1/2) + e_n, |e_n| <= 6 sqrt(v/n). The exact mean is sqrt(2v/pi) sum_{k=1}^{n-1} sqrt((n-k)/(nk)). This calculation is self-contained."

## Repairs

None required. The node follows the wording of accepted statement 6: the explicit remainder 6 sqrt(v/n) and the range n >= 2 are the referee's (the report states O(sqrt(v/n))).

## Gaps

- The step "sum over k" (the expected last increases telescoping to the expected maximum) is written in one phrase in the report; the node records its reading in remark Reading (ii).
- The check concerns the mean of the range of a bridge with independent identically distributed increments. "The angular tilted bridge has dependent increments, endpoint factors and killing" (REVIEW37 line 104); the node supplies no Spitzer constant for the physical marked walk.

## Checked

The referee read the proof (line 104): the cyclic identity, the variance v k (n-k)/n, the monotone remainder r(x) = -sqrt(x)/(1+sqrt(1-x)) decreasing from 0 to -1 with Riemann-sum error at most 2, the singular sum with error at most 3/sqrt(n-1), the integral pi/2, and the resulting error at most sqrt(2v/pi)(2/sqrt(n)+3/sqrt(n-1)) <= 6 sqrt(v/n) for n >= 2. The independent script review37_scratch/independent.py verified the cyclic identity on all 3279 blocks of lengths 1 through 7 on a chosen three-element alphabet, in exact arithmetic (line 108); this tests an identity only.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
