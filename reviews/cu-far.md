# cu-far

## Verdict

REVIEW25 summary table, target 10: "The reduction and far-landing estimate are proved." The proof is the referee's own, REVIEW25 §6, paragraph "§10, proof of the far-landing premise" (premise (i) of REPORT25 §10, which the report asserts without proof); accepted statement 10, last sentence: "The finite-patch nonaxial estimate in §6 of this review can also enter the record on its own, in its explicitly stated window, using s-distance steps 2–3 and the path bound of h-criterion step 1."

## Repairs

None. The referee supplied the explicit version of the proof; the node writes it in numbered steps. The "explicit version" with its constants is the referee's, not the author's.

## Gaps

- This node proves only premise (i); premises (ii) and (iii) of the window law are not proved (cu-window).
- The step that the geometric ratio is at most 1/2 (2 b e h l <= 1/2 in the range) is the referee's assertion and is not re-derived by the transcriber. The referee's line (REVIEW25 §6, "§10, proof of the far-landing premise", line 192) is: "This is a finite-volume bound on the positive population sum and uses no cancellation. The geometric series ratio is at most 1/2 here." No justification is given there; that the ratio of the series is 2 b e h l is the transcriber's identification.
- The proof uses the proofs of s-distance (steps 2, 3) and h-criterion (step 1) at the new parameters, and the endpoint estimate of cu-fixed-distance step 2 with variance two; the text of the review is concise at the step where the Gaussian widening is done over the entire potential vector, and the node's parenthetical explanation of it is the transcriber's reading.

## Checked

REVIEW25 §6: the logarithmic bookkeeping log(12 b e), log(4 b e) <= H_1/8, N <= e^{H_1/4}, d <= e^{H_1/1000}, the positive log terms bounded by e^{H_1/4} + H_1 e^{H_1/1000} + 4 H_1 < e^{H_1} = l, and the integral 2^{N/2}(2bh + 2 sqrt(pi)) < 6*2^{N/2}. No sampling.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
