# tn-endpoints

## Verdict

Verdict table row 8 (REVIEW43 line 14): "8 | CORRECT | All four endpoints reproduced exactly at the stated **clock rates**. The first is at height J/2." Section 7 "Exact benchmark integration, §8 step 1" (lines 108 to 121). Accepted statement 8 (line 183): "On the infinite square lattice at σ/J=2309/1000 and R=10, A_10(η) = η∫_0^∞ e^{-ηt} P_10(t) dt lies in [0,U] with U = 0.002323478, 0.515253234, 0.935186860, 0.993265433 at rates J, 0.1J, 0.01J, 0.001J, respectively. At physical heights J, 0.1J, 0.01J, 0.001J, the upper endpoints at the corresponding rates 2b are 0.000017371, 0.269269831, 0.874750270, 0.986632353. The direct inputs are ft-enclosure (a), checked, and z-finite-time (b), accepted, which incorporates z-retention (f), accepted. Every endpoint follows by an exact rational upper bound on the clock integral of the certified step envelope." The row is "checked" because the endpoints were reproduced in exact arithmetic.

## Repairs

None required (verdict "CORRECT"). The referee fixes the convention that must be kept: the first four values are at clock rates η = J, 0.1J, 0.01J, 0.001J (heights b = η/2 = J/2, ...); the second four are the same calculation at twice the rates (heights J, 0.1J, 0.01J, 0.001J). The node gives both, separately labelled.

## Gaps

The intervals use time information through Jt = 9 and the all-time ceiling .999944565749; they are wide at the three narrower rates. "This integration evaluates an Abel certificate of the full plane with no tensor contraction" (line 121). The inputs are the recorded decimals of ft-enclosure (a) (fourteen interval suprema, Jt = 4.25 through 9) and z-finite-time (b) (horizons 1, 2, 3: 2.28×10^{-15}, 6.92711118×10^{-9}, 0.00002956604256144; all-time 0.999944565749); no lower endpoint from those nodes is needed.

## Checked

Lines 112 to 121: the author's implementation (exact fractions, e^{-y} bounded above by 1/Σ_{j≤70} y^j/j!, final upward ceiling) and the referee's independent code (parses the recorded decimals; brackets each exponential from both sides with alternating Taylor polynomials of degrees 23 and 24 at a s_i/32, raised to the 32nd power) "agree to the upward billionth". Table, envelope brackets in 10^{-15} units: rate 1 (height 0.5): [2323477190537, 2323477190538]; rate 0.1 (0.05): [515253233547336, 515253233547337]; rate 0.01 (0.005): [935186859263084, 935186859263085]; rate 0.001 (0.0005): [993265432294363, 993265432294364]. At twice the rates the upper endpoints 0.000017371, 0.269269831, 0.874750270, 0.986632353 with lower endpoints zero. "At rate J the report midpoint and radius 0.001161739 are exact." "Using just Jt=4.25 and the trivial bound one afterward gives an upper endpoint below 0.018, hence a midpoint radius below 0.009." Scripts: theory/large_t/scratch43/check.py (replayed) and theory/large_t/review43_scratch/exact_checks.py (output exact_checks.out). No floating point enters the endpoint arithmetic; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN3 (integration of the step majorant, one-step comparison < 0.018, eight upward roundings): CORRECT; no change.
