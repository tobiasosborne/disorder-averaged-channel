# cu-confinement

## Verdict

REVIEW25 summary table, target 3 (Cubic confinement and pure point type, §§4, 9): "CORRECT", "sigma/J >= 26.644219, using the published cubic connective-constant bound. The unsigned bounded-degree criterion also holds." Detailed audit: §2 ("§4 steps 1–3", "§9 arithmetic", "§4 step 4, walk input", "§4 step 5"). Accepted statement 3 of §7.

## Repairs

None required in the mathematics. Per the assignment, the statement says that the threshold rests on the published bound mu_SAW(Z^3) < 4.7114 (in-saw3) read at the level of the abstract (REVIEW25: "The cubic walk theorem is a named external input at abstract reading level"). The bridge decomposition is written out as steps, with the Check remark.

## Gaps

- The published bound is an input (status input in dag.md), read at abstract level; the referee did not verify the walk theorem itself.
- The certificate is computer-assisted; the node records what is exact (interval and integer routines) and the commands. The floating-point parameter search supplied no mathematical evidence (REVIEW25 §8).
- Step 5 (theta>0) is the transcriber's assembly of two statements of the report and the referee (monotonicity of alpha and the endpoint contraction); the report states theta>0 without a separate step.
- No lower bound on the best possible result of the signed method is established; the optimal threshold is open (cu-open).
- The proofs of h-criterion, h-certificate, h-spatial, s-rate and s-remainder are reused at new parameters; the transfer is in the node's remark Transfer.

## Checked

REVIEW25 §2 and §8: the referee read the driver cubic_cert.py and check.py, reran them, and obtained a required loss at most 0.458734769, a verified loss at least 0.458734815, 922 rectangles, contraction below 0.999807156 at 1/h_test = 26.65; an independent interval postprocessing with a different Taylor truncation and exact rational coefficients enclosed X_row in (26.64421833921420313294665, 26.64421833921420313294672) and gave 0.9999999779552497... < 0.999999978 at 1/h_0 = 26.644219; explore.py, constants.py and identities.py also run. The independent enumeration of simple walks matches Table I of Schram et al. through depth 14.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## Supplemental referee report (REVIEW_T3, 2026-12-05)

Item C2 (REVIEW_T3 lines 400 to 410). Verdict: "CORRECT". Step 1.5: with r = h/h_0 and p = 2(1-s), alpha(h_0) = c_s h_0^s Lambda and the endpoint contraction mu c_s h_0^s Lambda = (X_row/26.644219)^{8/9} is strictly below 1 (enclosure 0.999999978); alpha'(h) >= c_s h^{s-1} 19/50 > 0 on 0 < h <= h_0 (s = 8/9, 1 - Lambda = 229/500); hence mu alpha(h) < 1, mu z < 1, theta > 0, S and U finite (certificate of step 1.4 and `in-saw3`). "The endpoint stays closed, with all constants unchanged." No replacement; a sentence was added to the owner's remark.

No text of the mathematics of the node file was changed; the sentence recording that the item was examined was added to a remark of the node file.

The replacement text was transcribed into the node file by an agent; the node file as repaired has not been refereed again.
