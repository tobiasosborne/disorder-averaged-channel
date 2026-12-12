# mc-third

## Verdict

REVIEW57 section 2.1, rows 5a and 5b: "alpha = +-1/3, 0 < sigma/J <= 10^{-700}: sum_R (2R + 1) P_R(infty) = infty; divergence of the ordinary and Abel means of the second moment" is "CORRECT"; "Same range: lim_{t -> infty} sum_x |x|_infty^2 p_t(x) = infty" is "CORRECT (uses section 4A, which is correct)". Section 3, heading "§9 and its supplement: correct" (line 153), steps ⟨1⟩1 to ⟨1⟩4 (lines 155 to 160). Statement A12 of section 7 (line 232), final wording: "No exponent and no spectral type are asserted."

## Repairs

R5 (line 176, wording): record (9.1) with its range and the two means; do not record the "energy cover" paragraph or the tail estimate at the end of supplement ⟨1⟩4 as proved, because they depend on the transfer of s-energy in section 6A. The node omits them from the statement and from step ⟨1⟩4 and records them in mc-open.

## Gaps

The range 10^{-700} is not sharp even within the proof (line 156: the sum in ⟨2⟩3 equals 6.57 * 10^{19}, the report's own chain gives 3.9 * 10^{22}, the difference of the markers is at most 6.6 * 10^{43} lambda^{1/6} against the stated 10^{100} lambda^{1/6}; "it is what the report claims and it is what should be recorded"). The marker of the random projection is not claimed to be an integer. No exponent, no spectral type, no other flux. The literature (section 6, line 202): "The mechanism is classical ... (Bellissard, van Elst and Schulz-Baldes 1994; Aizenman and Graf 1998; for dynamical delocalisation in random Landau Hamiltonians, Germinet, Klein and Schenker 2007) ... It should be described in the record as an adaptation of a known obstruction, with those three references added; the report cites Aizenman-Graf, Becker-Han and Germinet-Klein-Mandy and omits the other two. I did not run a literature search in this round; the attribution above is from the standard literature." The attribution is the referee's and has not been checked against the literature by a search.

## Checked

Line 155: characteristic polynomial E^3 - 6E + 2 cos k + 2 cos 3l, bands [-2.732, -2], [-0.732, 0.732], [2, 2.732], gamma = -7/5 at distance 0.6 from the spectrum; script chern_check.py (floating point): band edges reproduced, lattice Chern number of the lowest band -1.0000000000000002, real-space expression (9.2) on a 36 x 36 torus 0.99999897 at three sites (the sign depends on the orientation convention). Line 156: Combes-Thomas constant 4(e^{1/64} - 1) = 0.063 < 1/4; weighted row sum of K, 2(1 + 4 sum_{n >= 1} n e^{-n/256}) = 524289.4 < 10^7; contraction 100 sqrt(lambda) 10^7 <= .001 for lambda <= 10^{-24}; the sum 6.57 * 10^{19} recomputed. The proofs of the interchanges in ⟨1⟩3 are read: "All interchanges are justified by the square summability that the hypothesis provides."

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
