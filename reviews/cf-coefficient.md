# cf-coefficient

## Verdict

REVIEW32 summary table (line 12), item 5, "Plateau coefficients": **CORRECT as numerical estimates**. "The central values characterize extrapolations. The two uncertainty allowances are judgments." Detailed: "Statements eligible for `numerics`", item 5 (lines 103 to 109). Status: DETERMINISTIC FLOATING POINT WITHOUT CERTIFICATE.

## Repairs

None required.

## Gaps

- "Their half-widths are the author's numerical judgment. Shared truncations, mesh bias and extrapolation law have no error budget that implies them." (line 105) "The variation fits within .10 but supplies no coverage guarantee." (line 107)
- "The continuum O(N^{-1/2}) upper bound only applies beyond the node's explicit enormous threshold and yields no fitted leading coefficient." (line 105)
- "Finite-d amplitudes themselves are estimates of a different quantity from the extrapolated infinite-distance coefficient." (line 109)

## Checked

- Reran the benchmark coarse boundary calculation changing only the depth from 185 to 260: at N = 2048 the coefficient stays 12.21495; at N = 4096 it moves from 12.09100 to 12.10386; the 256–2048 linear extrapolation changes by .0000014, the 512–4096 quadratic one from 11.79272 to 11.83666 (line 107).
- The fit-window and degree variations in the logs give [11.77588, 11.83537] and [.322541, .323486]; the linear fits are 11.83240, 11.81517 and .323486, .323398.
- Static benchmark cylinder at d = 1000: 11.61242 and 11.59578 after mesh-root normalization, against direct Riccati 14.0579 and 12.3244 (30.687 and 15.06 with the continuum root); strong disorder corrected coarse/fine .340943/.328169, raw 1.8999/.50579 (line 109).
- Regenerated tables and fit summaries from the archived raw logs (line 80).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5b (2026-12-05)

Item F4, `theory/large_t/REVIEW_T5b.md`: verdict CORRECT, no change. The code uses (10) of REPORT27 (`ch-plateau` (4)), as the node reads it, and both static-cylinder reruns reproduce the archived amplitudes (floating point, no certificate). The referee (gpt-6.2-astra) read the node file and its sources; any rewording was copied into the node file by the owner and the node file has not been refereed again.
