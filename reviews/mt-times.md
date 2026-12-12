# mt-times

## Verdict

REVIEW58 section 2, "§8B, 8C — correct": "(8.4): the difference between `P_R` and its smoothing is the transform of the inside gap measure times `min(1, λ|g|/η_R)`; split-off variation `≤ c/(8R²)` by the choice of `n_R`; Plancherel gives `2π m_R² D(n_R)/λ`; Chebyshev at level `c/(8R²)` gives `E_R'`. Example: `n_R ≤ B_p R⁸`, `Σ_{R≤N} E_R' ≤ C_e N^{a_p}`. (8.5): walk expansion with the Gaussian characteristic function; both truncation errors `< e^{-u}`." Verdict table row 2d: CORRECT; row 2e: "A uniform logarithmic rate at all large times is open" correctly stated as open. Statement A14 of section 6, "Uses: A10, A12, A13". Section 0: no error, no repair.

## Repairs

None required (section 3).

## Gaps

A logarithmic lower bound for `m_2(t)` valid at all large times is "open" (section 7 table: "A14 gives growth outside exceptional sets and an evaluable but non-explicit bound at every time"); recorded in mw-open. The referee's section 5 gives the context of Germinet–Klein–Schenker as its recollection.

## Checked

Analytic re-derivation of (8.4), of the example (`n_R ≤ B_p R⁸`, `Σ_{R≤N} E_R' ≤ C_e N^{a_p}`) and of (8.5). No program; the evaluable bound (8.5) was not evaluated numerically by the referee.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
