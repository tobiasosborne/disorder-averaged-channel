# mt-windows

## Verdict

REVIEW58 section 2, "§7A (time windows) — correct": "`|B_R| ≤ 9R²`, so the phase-modulated cell bound has coefficient `132 + 9 = 141`; split cells cost `2 b_n M η/λ`; the same-cell probability of a uniformly shifted grid is the transform of `k_η`; (7.1) with `η_R = c/(4A_w R⁴)`; tail `16/(π η_R L) ≤ c/(4R²)` for `L ≥ L_w R⁶`; (7.2); tail-sum formula for the sup-norm second moment; (7.3); Abel factor `Σ_j e^{-j-1} = 1/(e−1)`. Re-derived." Verdict table row 2c: CORRECT. Statement A12 of section 6, "Uses: A1, A9, A10". Section 0: no error, no repair.

## Repairs

None required (section 3).

## Gaps

The referee states that the bounds give growth of means; the report says they do not assert growth at a prescribed rate at every instant. The logarithmic lower bound for all large times is "open" (section 7 table, row "A logarithmic lower bound for `m_2(t)` valid at all large times"; recorded in mw-open). The context of Germinet–Klein–Schenker is given by the referee as its recollection (section 5: "As I recall, ..."), abstract fetched, not a literature search; the node records it in a remark.

## Checked

Analytic re-derivation of the constants (141 = 132 + 9, the tail estimate, the Abel factor). The onsets `R_*` used (55000, 3000000) were recomputed in section 2 (6B): `R_0(200008, .002) = 52228 ≤ 55000`, `R_0(500008, .00005) = 2715895 ≤ 3000000` (rational/interval computation, `ref_constants.py`).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
