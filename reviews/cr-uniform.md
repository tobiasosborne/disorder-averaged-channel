# cr-uniform

## Verdict

Verdict table row 4 of REVIEW34 (line 10): "4. Disorder dependence | **CORRECT** | Onsets are bounded on positive compact disorder intervals. The h^{-70000} equivalent uses the auxiliary cutoff K=1." Section 4 (lines 90 to 98), steps <1>1 (compact uniformity), <1>2 (degeneration at K = 1), <1>3 (actual cutoff). Accepted statement 4 (REVIEW34 section 7, lines 201 to 207).

## Repairs

None required.

## Gaps

- The degeneration statements (8) and the equivalents at the actual cutoff concern the proof constants, not the physical profile: "These are deteriorations of the proof constants" (line 98). The compact estimates do not give a theorem uniform down to h = 0.
- The comparison with the joint window of u-strong (b) and v-curvature (3) is a comparison, not a dependence.
- "For large h" in the second statement of (b) is the sources' wording.

## Checked

Reading only. No numerical evaluation of (8) or of the equivalents is recorded by the referee (the limit (8) is a Riemann-sum computation, lines 96 to 98).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item R2 (statement (a)) and R4 (parts (b), (c)).** Verdict: R2: CORRECT AFTER REPAIR (section R2). Statement change: yes. R4: CORRECT (section R4). Statement change: no.

- Repair and where it landed: R2 applied: statement (a), from "Let 0<h_-≤h_+<∞" through the sentence on local uniformity, replaced by the referee's text (D_comp, s_-, the further onset 1+(2|log u|/(p s_-))^2 for a fixed multiplier u, the common error L_d^{-1/2}, the additional uniform error (50|log u|/√d) sup_h ℍ(h,p/2,2P)^2/c_∞(h), the common displacement of the bracket (c)); last sentence of proof step <2>4 of <1>1 replaced by the referee's text (s_h ≥ s_-, both thresholds of `cr-abel` (d), the simplification of the unshifted error, monotonicity of F). The sentence of statement (a) on the compact interval of fractions is kept. A remark `Repair.` records the reason; the provenance names REVIEW_T5a. No dependency added (`cr-abel`, `ch-crossing`, `v-bridge` already in the head). R4: a remark `Read by a referee` added; no wording corrected.
- Checked by the referee: The referee checked v_h ≥ 1/(18𝖡) from `cr-abel` (1), local boundedness of 𝖪 (`ch-crossing` (1)) and of 𝖡 on positive compacts (`v-bridge` (1)), hence s_h ≥ s_- > 0; for R4: γ_♭ = min(1/4, hρ(1+h)/2), u_* = γ_♭^4/[2^16(1+h)], 2h/u_* = 2^17 h(1+h)γ_♭^{-4}, the logarithm 31/2 log 2 + log(1+h) - 4 log γ_♭, log 𝖴 = o(𝖪^2), log a_*^{-1} ~ 3𝖪^2, log log 𝖣 ~ 6000𝖪^2, the h^6 limit, and the majorant for the h^{-70000} limit at cutoff 1. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
