# wp-selector

## Verdict

REVIEW55 verdict row 3, "CORRECT": "Lorentzian and residual formulas for the stated diagonal effects and the conditional quenched obstruction. The eight-field stops are floating-point observations." Section 3 steps 1 and 2 (lines 57 to 61) and row 5 of the table of section 8 (first half): "For b>0, the Lorentzian and Abel identities, (7) with fieldwise or signal-weighted normalization as specified, and the exact-arithmetic residual interval (8) for a diagonal effect of a given field and all completions" (source-disc argument of cp-source, residual version in dg-sweep).

## Repairs

None to the mathematics. For the implementation the referee requires that the first passing radii be called empirical evaluations of a deterministic stopping formula: no enclosure of residual roundoff, no outward rounding (step 2, line 61).

## Gaps

"A stop at radius 20 means first tested radius, and 20.0(0.0) means zero sample dispersion. These numbers do not estimate the zero-height radius." For a general detector the identity-readout Lorentzian formula alone does not determine the signal for psi (line 57). Annealed (7) is by bounding numerator and denominator separately before division.

## Checked

Section 3 steps 1 and 2: Lorentzian density b/pi and the identity readout integral one; the multiplier bounds 1/(R^2 + b^2) outside and 1/(r^2 + b^2) inside; the Plancherel factor 2b in the Abel formula; the identity |2b/(s - E - ib) - i| = 1 giving the ball of centre i r/(2b) and radius ||r||/(2b), plus ||d||/b; the disjoint supports giving c_f^2; monotonicity of a/(a + c); the replay of the evaluated sweep radii (REVIEW55 section 6, line 109).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
