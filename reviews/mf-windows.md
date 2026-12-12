# mf-windows

## Verdict

REVIEW57 section 2.2, row "f-cut, p-window, p-rate": "same ensemble rates, factor two for sample windows: CORRECT". Section 3, "§4B Windows and pointwise rate: correct" (line 114): "f-cut (1), (2): concavity, slopes and the curvature formula hold for a Hermitian pencil; unchanged. A complex cross term 2Re[e^{itg}c] has window multiplier of modulus ≤2/(T|g|) where the real case has |sinc|≤1/(T|g|): factor two for sample bounds, as stated. For ensemble means, evenness in t (from S alone, valid on every patch and for every diagonal observable) replaces the one-sided window by the symmetric one, whose kernel is sinc, so f-cut (4) holds for the ensemble mean with the old constant. For (3): the cross term is even in t by S; equality of the two half-band escapes uses S, conjugation and a spatial reflection, hence a centred square or the plane; correct as restricted. p-window: ⟨1⟩2 there uses only the ensemble form of (4) on the small patch, a positive kernel and Cauchy–Schwarz; constants from the 11.85 row of §3. p-rate: step 2 gives profile differences ≤k(n)/2≤ε_{4A} on all sites of the patch, which is a rectangle, so the critical-mass bound of §4A with enlarged witnesses applies; step 3 with q_{jk}=⟨x|P_j|o⟩ conj⟨x|P_k|o⟩, derivative bounds 4n. Both nodes hold with their constants." Final wording: statement A6 of section 7 (line 220); "Nodes used: f-cut, p-window, p-rate, h-spatial; A1, A4, A5". Round 1 of at most 2.

## Repairs

None required. The statement follows A6; the sample bounds carry the factor two (line 114), the ensemble bounds the stated constants.

## Gaps

(3) of f-cut holds only for ensemble means and on the plane or centred squares: for a nonsymmetric sample, discarding the imaginary part has no such justification (line 114). The constants ν, U_h come from the 11.85 row of §3 (node mf-confinement); the referee does not list a separate recomputation of W_m or D_h. The report's last sentence of step 3 (a different certified row can use its θ, U_h) is not in A6.

## Checked

Line 114 (quoted in the verdict): concavity, slopes and curvature of the Hermitian pencil; the factor two of the complex window multiplier; evenness in t from S for ensemble means; the restriction of (3); the use of the ensemble form in p-window; the use of §4A in p-rate. No computation was run for this node.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
