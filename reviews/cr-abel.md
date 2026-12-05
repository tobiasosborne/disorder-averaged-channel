# cr-abel

## Verdict

Verdict table row 2 of REVIEW34 (line 8): "2. Plateau and Abel errors | **CORRECT** | Onset (A) suffices for L_d^{-1/2}, including the multiplier and the shear bracket." Sections 2.1 to 2.5 (lines 33 to 73): 2.1 free local theorem and energy dependence, 2.2 the killed middle kernel, 2.3 short arcs and marked tests, 2.4 landing densities, shear and the saddle (including the bracket (7) "follows by monotonicity of the CDF, with the stated Delta_d enclosing both z_+- at all retained landings", and the multiplier), 2.5 the onset ("Every imported constant in (A) has a definition in an accepted node"). Accepted statement 2 (REVIEW34 section 7, line 184).

## Repairs

None required. The node follows the referee's section 7 wording of statement 2 where it is narrower than the report's summary: the onset is written out (display (A) with every imported constant referred to its node, as in REVIEW34 section 2.5); the bracket (7) has the stated Delta_d; the multiplier case has the onsets d_1(h,p/2,2P) and 1+(2|log u|/(p s_h))^2 and the unshifted-CDF correction 100 H(h,p/2,2P)^2 sqrt(v_h)|log u|/(c_infty s_h sqrt d). Where the referee supplies constants or completes a step (lines 37 to 73) the node's steps carry them in parentheses.

## Gaps

- The floating-point fractions at d = 1000 (REPORT34 section 4) are unrefereed deterministic floating point without certification; they test nothing of (A) (REVIEW34 line 175: "contradict none of the proved results, since the finite-distance bound takes effect far beyond d = 1000"). Recorded in a remark of the node.
- No signed correction follows from the bracket (7): its residual error L_d^{-1/2} is larger than its displacement Delta_d (REVIEW34 line 177, "Novelty").
- The size of the onset is part of the result; the node does not abbreviate it.
- The convention F(x) = 0 for x <= 0 in (7) is the transcriber's reading (remark Reading (i)).

## Checked

No recomputation of the constants of (A) is recorded by the referee; the referee reads the proof (lines 33 to 73) and confirms that the onset suffices, for example "The exponent 10^12 in the threshold gives L >= H^{10^8} at every m >= d-1" (line 73). The report's check script check.py (the finite-distance diagnostic) is not used in the node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item R6.** Verdict: CORRECT (section R6). Statement change: no.

- Repair and where it landed: None required. A remark `Read by a referee` added; no wording corrected. The referee's note that 𝔠_h and 𝔠_h^{-1} could be bounded via `ch-crossing` (3) is recorded as a note; the node keeps both original entries.
- Checked by the referee: The referee compared display (A) with REPORT34 (A) and REVIEW34 section 2.5 term by term (the sum starting at 10^8, the 16 and 19 entries of the two source lists once each, the two Gaussian expressions, the one-step integral with offset 1, the definitions of each constant in the accepted nodes), the identification of the other term with d_0(h,1/2) of `ch-crossing` (2), the ceiling on ℍ^{10^12}, and the slack m^{1/10000} ≥ ℍ^{10^8}. No reduction of a coefficient or of a threshold exponent in the transcription. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
