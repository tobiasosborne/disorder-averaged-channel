# rp-contraction

## Verdict

Verdict table row 2 (REVIEW49 line 8): "2. Radial PEPS, costs and edge reuse | **CORRECT AFTER REPAIR** | The finite-patch observations reproduce. Specify per-time selection, ED and Chebyshev prices, and what the squared-norm readout measures. Attribute cancellation to the combined PEPS-state and angular-readout error." The proof parts: section 3.1 steps 3 and 4 (lines 43 to 47, including the "Replacement for the exact-factorization qualification" on line 45), section 3.4 step 1 (line 81), statement 2 of section 7 (line 175). Status accepted.

## Repairs

1. Line 45 ("Replacement for the exact-factorization qualification"): "retain all nonzero singular directions in exact arithmetic at every split, including seam swaps, with no numerical threshold". Applied in the definition of an exact sweep in the statement of the node (REPORT49 had "unrestricted ranks").
2. Line 43: for any nonzero trial state the exact vacancy and identity contractions give its normalised vacancy probability upon division; its interpretation as escape uses membership in the one-particle sector. Applied in part (c).
3. The repairs of row 2 about per-time selection, prices and the attribution of cancellation concern the numerical part and are applied in `rp-numerics`.

## Gaps

Not reviewed or not claimed: any error bound for a truncated contraction, any rank estimate; the production truncation (line 47: two separately truncated MPS contractions can give a quotient outside [0,1]; unit-dimensional exterior legs give no bound on the angular truncation error); the global norm error of the loopy state preparation (line 41: no global isometry assertion, scale bookkeeping gives no global norm-error bound); identification of the prepared tensors along an edge (line 81 and 92). The node states the contraction for any tensors of the stated index structure and does not state the preparation (a remark). The referee names tn-dilation (b), (d), ft-certificate (a) and mm-spatial (a) as earlier nodes; the node cites tn-dilation (b) and records the others as comparisons (the proof uses neither the circuit, nor the Hermite recurrence, and proves the elimination itself).

## Checked

No identity or constant of the statement was recomputed. The referee's section 6 (line 168) records floating-point replays of three small code checks (a 13-site diamond with elementary loops: global index contraction against the unrestricted-rank angular readout, 3.0e-15; a five-site spectral sum; a single-shift Ward check); they check the readout of a prepared state and are not used.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
