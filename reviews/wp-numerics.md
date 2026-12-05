# wp-numerics

## Verdict

REVIEW55 verdict row 4, "CORRECT": "Paired finite-patch numerics only. The energy-bin identity holds field by field. The drifts and last exits are sample statistics." Section 6 (lines 109 to 127), the section "what may be archived": "Archive the finite-volume estimates, paired comparisons, fits, grid diagnostics, continuum samples and floating-point stops of section 6 under numerics" (line 153). Part of verdict row 3: "The eight-field stops are floating-point observations."

## Repairs

None to the numbers. The referee requires: the sample-quantity table of section 6 (paired SEs from within-field differences, not differences of standalone means); the three triples of the time grid read with "Two pointwise SEs have no simultaneous coverage guarantee after selecting a crossing"; the stops called empirical evaluations of a deterministic stopping formula.

## Gaps

The six side-81 draws "do not establish stabilization, even where a mean is close to zero"; between-grid peaks, later times and patch errors are uncontrolled; the continuum table gives "no discretization rate, continuum limit, or all-time estimate"; "no eigenstate matching or infinite-volume attribution follows" from the bin differences; the time grid through Jt = 8192 establishes no permanent settling within 0.01.

## Checked

Replay (section 6, line 109): all 48 side-41 seeds (maximum absolute discrepancies 7.11e-11 for the diagonal ensembles and 3.32e-10 for the time traces); the continuum cell (Gamma, w) = (1, 2) on all 32 seeds (smooth value 0.7522143 +- 0.0151503 at tau = 4, all saved entries matched); the independent single-energy sweep on all eight fields (all evaluated sweep radii and passing decisions matched); the larger sizes recomputed from the per-field arrays; the six summary CSVs rebuilt from the archived fields (every entry, 28,296 time rows). Floating-point reproductions only. The side-55, 69 and 81 fields are not reported as re-solved.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
