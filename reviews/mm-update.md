# mm-update

## Verdict

Verdict table row 2 (REVIEW46 line 8): "2 | CORRECT | Normalized complex Gaussian tilt, weighted generator and independent exponential stopping." Section 1 item 3 (line 25, "Steps 4-5"): "The product Gaussian tilted by e^{-i sigma v.D}/F(D) has mass one and mean -i sigma D on its finite active coordinates. Completing the square gives the stated displacement on the real integration contour. A dwell increment e updates the scalar by F(D+e)/F(D) and translates the parameter to D+e. ... This is a signed evolution on regular tests (for example bounded smooth cylinder tests with bounded derivatives). No compensating Poisson jump rate belongs in it. The residual life of an independent clock of rate eta>0 has density eta e^{-eta u}. ... The generator loses eta I and terminal readout occurs at rate eta. ... The bound on a normalized prefix response for a unit-norm detector is 1/F(D). One need not integrate the absolute simplex series when eta <= 2 Delta J." Accepted statement 2 (line 190): "Normalized signed recursion. The product tilt, scalar update, backward generator and rate-eta terminal rule are those of 1.3, for the same graph and finite active dwell vector. The absolute series bound is e^{2 Delta J t} at finite t. Uses item 1's Gaussian factor. No additional earlier node."

## Repairs

None required (verdict CORRECT).

## Gaps

(i) The evolution is stated on regular tests (bounded smooth cylinder tests with bounded derivatives); no domain theory of the generator on a larger class is given. (ii) The evolution is a weighted linear process with complex weights: no probabilistic (jump-process) representation is claimed, and the node says so in part (e). (iii) The report's sentence on term-by-term absolute integration for eta > 2 Delta J and the referee's sentence "One need not integrate the absolute simplex series when eta <= 2 Delta J" are transcribed as the report states them; the node's Reading remark records this. (iv) Two one-line verifications written out in the proof (completing the square, the derivative of the Gaussian ratio) are in neither source; they are listed in the node's remark "Supplied in transcription".

## Checked

Nothing was recomputed for this node; the referee read the argument (lines 25 to 30).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6c (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6c.md` (gpt-6.2-astra; one pass). The referee read the node file for the items below. MM6, rows 1 to 2: CORRECT. Nothing changed.
