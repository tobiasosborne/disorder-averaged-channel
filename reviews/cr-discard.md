# cr-discard

## Verdict

Verdict table row 1 of REVIEW34 (line 7): "1. Discard and intervening-band corrections | **CORRECT** | Both corrections agree with the installed repairs. The new lower bound on discard probability holds at each starting angle." Introductory paragraph (line 3): "Both issues in item 1 are already repaired in the current nodes. The weighted discard correction is REVIEW_T3 A8, and the intervening-band coefficient in ch-profile proof (a), step <2>3, is exactly the bare-test coefficient installed by A7. The statements of ch-profile (a)-(e) survive. A1 concerns a separate issue, the atom in the range at n=1." Section 1 (lines 17 to 31), paragraphs "<1>1. Weighted discard" (lines 19 to 23) and "<1>2. Coefficient of the intervening band" (lines 25 to 29). Accepted statement 1 (REVIEW34 section 7, line 183).

## Repairs

None required: both corrections are already installed. Part (b) of the node is the repaired ch-shear (d) (REVIEW_T3 A8); part (c) is the repaired step <2>3 of ch-profile (REVIEW_T3 A7). No node file other than cr-discard is changed by this report.

## Gaps

- The node proves nothing new about the weighted integral: it records the lower bound (2) on the probability of the first discarded event and re-derives the weighted cost 3M^2 G_r n^-5 and the band coefficient. The referee does not state the report's comparison D_* <= h D_op (REPORT34 section 3.4 step 1); the node does not assert it (a remark says so).
- The identification of S_m of ch-shear with the displacement of the cylinder walk to which ch-local (b) applies is the referee's sentence (line 19), not repeated in the node.

## Checked

Nothing was recomputed: the verdict is by reading. The referee compares the report's two corrections with the installed repairs REVIEW_T3 A8 and A7 and confirms them (lines 3 and 19 to 29).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T5a (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T5a.md`.

**Item R5.** Verdict: CORRECT AFTER REPAIR (section R5). Statement change: no.

- Repair and where it landed: Applied: proof step <1>5 (the step that treats the band coefficient; the numbering agrees with the referee's) replaced by the referee's text (f_E = 𝔱/(g_E∘𝒞_s), f~_E = 𝔱/g_E bounded by 𝔊_r 𝔱, the integral in y equal to W_m/2, the Doob ratio, the scaled limit (3), invariance of Υ_0 under 𝒞_s, the physical test and 0<𝔓_h<M B_op). A remark `Repair.` records the reason: the sentence saying that both bare tests are dominated by 𝔱 needed the factor 𝔊_r. The remark `Read by a referee` records that the two readings (iv), (v) and the parametrisation of the band in (c) are confirmed, with no qualification. The provenance names REVIEW_T5a. No dependency changed (`ch-local`, `ch-shear`, `ch-plateau` are in the head).
- Checked by the referee: The referee checked W_m ≤ e^{S_m}/(1+e^{2S_m}) ≤ e^{-|S_m|}; the density bound C_b/√m of S_m; 𝔅_z ≤ M^2 R_1^2 e^{S_m}/𝔇 from 𝔑_z ≥ 𝔇; the cost 3M^2 𝔊_r n^{-5}; that g_E is nonconstant (K_E 1(0) = 1 against μ_E ≤ 𝖻_♯ < 1), so the factor 𝔊_r is needed; the parameter-dependent version of `ch-local` (d), (e); and the CDF arguments (a±δ')/√v_h. Scripts and logs: `theory/large_t/reviewT5a_scratch/check.py` (independent exact checks of the relative-error margins, coupling constants, interpolation arithmetic, symbolic small-rectangle identities, polynomial and time-kernel constants, series derivatives and onset exponents); author and referee checks of REPORT35 rerun (`report35.out`, `review35.out`); author certificate and archived floating-point diagnostic of REPORT34 rerun (`report34_certificate.out`, `report34_diagnostic.out`; the diagnostic is deterministic floating point without certification and is no evidence about the effectiveness of (A)).

The referee read the node file and its sources; the repair was transcribed into the node file by an agent and the repaired node file has not been refereed again.
