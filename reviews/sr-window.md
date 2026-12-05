# sr-window

## Verdict

REVIEW28 summary table (line 10), item 2: "**CORRECT AFTER REPAIR**. The exterior-energy estimate holds with the printed constants. Use 4n^2 equal bins for a literal tolerance n^{-2}, and specify the independent plateau-weighted laws." Line 19: "Item 2 needs a bin-count adjustment to achieve the literal resolution in the referee task. The report's common-energy integral bound holds with its printed constants." Detailed verification: section 2 (lines 37-76). Accepted statement 2 (REVIEW28 section 7, line 225).

## Repairs

1. Bin count (REVIEW28 section 2, line 62): the report's K = n^2 bins means separation at most 4 n^{-2}; for the literal tolerance n^{-2} take K = 4n^2, at the fixed cost 4^{b-1} in the probability lower bound, giving 8^{-b}(4n^2)^{1-b}. Applied in the statement (e), display (6), and in the proof step 8; recorded in the Repair remark.
2. The independent plateau-weighted laws are specified (line 62): the law of an independent copy under the tilting of each disorder sample by its total through plateau and choice of eigenvalue and landing with probability proportional to the squared mark; these are independent copies of the original restricted problem, not two marks of one sample. Applied in the statement (e).
3. The interval I = [-2,2] corresponds to [-2 sigma, 2 sigma] in physical energy (line 51); the node states the units.

## Gaps

- No overlap lower bound using only the masses of two different densities on I (supports could be disjoint) (line 62).
- The dependence on n_0, n_1 is at fixed h with no limit uniform in the disorder (line 76).
- The weighted-susceptibility step 1 relies on the two-cut induction of r-upper step 7 (the referee identifies the cuts with those of b-upper (b)); the inputs r-floor (1)-(2) and y-certified (c),(d) are identified by the referee (line 53).

## Checked

- Multiplier: [8(j+2) + 4]^2 (2 C_0)(h^{2s}/b_*^2) l^{-25} e^{20 varsigma (j+2)/l} <= 1152 l^{-21} e < 1/2, with 8(j+2) + 4 <= 12 l, h^{2s}/b_*^2 = e^{2/l}/(16 M^2 l^2) < 1, and 20 varsigma(j+2)/l <= 1/5 + 40 varsigma/l < 1 (line 45).
- Root averaging bound 4 M h^s H e^t e^{-tn}, integration up to 4h + sqrt(2tn), complement at most 2 e^{-tn}; the constant B (lines 47-49).
- delta = t - t_0 = 8 varsigma/l; ratio of (5) to Q_n at most (256 B/c_-) exp(3 sqrt(n) - delta n), using n^2(1 + sqrt n) <= 2 n^{5/2} and log n <= sqrt n; threshold (6) makes it at most 1/4 (line 53).
- Gaussian sample-mean decomposition giving (7); Jensen and the sup bound for b = 2,3 (lines 55-61); the identification of the lattice density with e_L bounds and the weak-limit argument (lines 64-70); n_1 and (7b) (lines 72-76).
- Closed-form arithmetic only; no sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item B4 (REVIEW_T3 lines 359 to 381; shared with `sr-strips`). Verdict: "CORRECT". The two-cut inputs of `b-upper` (b) and steps 1.8 to 1.11 at consecutive radii j, j+1, used through `r-upper` (a) at |E| > 2 with j = floor(l/(100 varsigma)) and l >= 10^7; the product bound 1152 e l^{-21} < 1/2; the local mass 2 C_0 (2j+3)^2 e^{vartheta(j+1)}. "No statement or constant changes." No replacement; a remark "Supplemental referee report" was added to the node file.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
