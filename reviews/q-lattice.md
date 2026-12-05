# q-lattice

## Verdict

REVIEW21 verdict table (line 11), item 5, "Strip–lattice comparison": **CORRECT**. "Equations (14) and (16) for h ≤ 20/237, and (17) for log(1/h) ≥ e^{10000}." Detailed verification: "§7 steps 1 and 5" and "§7 steps 2–4" (lines 60–66); accepted statement 6 (line 188).

## Repairs

- None. The referee notes that "the new part of (17) is verification on clipped strips, including launch at a transverse edge" (line 169); the rest is inherited from `a-bracket`.

## Gaps

- The lattice case of the comparisons (12), (13) of REPORT21 (here `q-confinement` (5), (6)) is applied by the report with m₀ = 1 and the centred square; the node records, in a `Reading.` remark, that this is the report's reading of the same statement for the graph ℤ².
- The bracket (17) uses `a-bracket`, `a-width`, `b-upper`, `b-inputs`, `b-shell`, `b-walk`, whose lengths differ from the original node statements (line 62); the referee checked REPORT12 §5, REVIEW12 §3 and the `a-bracket` proof. All are accepted or checked.
- The error of (17) is in the disorder parameter; "it need not tend to zero in W at fixed h" (REPORT21 §7). The relative comparison (16) pays the inverse plateau, so only a linear width is covered.

## Checked

- Threshold arithmetic: for v = √ℓ ≥ 100 each of 1616√v e^{−v}, 68e^{−v²}, 5e^{−8v}, 8e^{−v/2}, 36e^{−5v²/2} is ≤ 1/v, checked by value and logarithmic derivative (line 66); (4h/ζ)(4h/α₀)^{R₀−3} ≤ 1 from R₀ − 3 ≥ 90p and log(α₀/4h) ≥ .9ℓ; max_{y≥0}(1+y)⁴e^{−y/2} at y = 7. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
