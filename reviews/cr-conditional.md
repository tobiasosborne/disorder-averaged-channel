# cr-conditional

## Verdict

Verdict table row 6 of REVIEW34 (line 12): "6. Conditional ordinary power bound | **CORRECT as an implication** | Estimate (O) is an additional hypothesis." Section 6 (lines 164 to 173): <1>1 "The report provides no proof of (O)"; <1>2 the central integral costs at most 3 K_0 d^-beta, the noncentral total is below 100 d^-4, "Adding the Abel error gives exactly L_d^{-1/2}+3K_0d^{-beta}+100d^{-4}". Accepted statement 6 (REVIEW34 section 7, line 209): "Accepted only as a conditional estimate ... The condition (O) remains an open input to this implication."

## Repairs

None required.

## Gaps

- Hypothesis (O) is NOT PROVED. The node states this in its statement; no statement of the ordinary power bound is asserted without (O).
- No explicit values of K_0, beta or of the onset d_O are known.

## Checked

Reading only; no computation. The referee checks the integrals int_0^1 y|log y| dy = 1/4 and int_1^infty y^2 e^-y dy <= 2 (line 173).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item R3.** Verdict: CORRECT (section R3). Statement change: no.

- Repair and where it landed: None required. A remark `Read by a referee` added; no wording corrected. The referee settles the audit's question: the estimate follows directly from `cr-abel` (b) on [p/2, 2P], and the conditions of (d) at u = 1/2 are also met at the stated onset.
- Checked by the referee: The referee checked the coordinate shift 2 log d/(s_h √d) ≤ 8H L_d^{-2500} < H^{-1} ≤ p/2, the effective arguments at Td^{-2} and 2T in [p/2, 2P], the extra onset (2 log 2/(p s_h))^2 < d/4, the tail estimate through A(T) = ∫ y e^{-y} f_d(yT) dy and f_d(T) ≤ eA(T), the constants (3e+236e^{-2}) d^{-4} < 100 d^{-4}, and 3K_0 d^{-β} from ∫ y e^{-y}|log y| dy ≤ 1/4+2. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
