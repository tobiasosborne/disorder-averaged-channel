# d-obstructions

## Verdict

REVIEW17 summary table (line 11), item 5: "CORRECT. The two refutations in the summary are valid. The clean infinite lattice has the zero matrix-element limit, and a first-order channel correction is trace-annihilating." Detailed verification: §6 "Item 5" (line 132): "At σ=0, J>0 on the infinite lattice, every level set of −2J(cos k_1+cos k_2) has Haar measure zero by taking sections at fixed k_2. Thus all matrix spectral measures are atomless, the two-measure argument in step 3.1 gives zero for every entry, and the trace of a state stays one at every window. A trace-norm limit on a state is impossible. The other zero-parameter cases in step 3.3 have plateau Δ for J=0<σ and the identity if J=σ=0. Any first-order coefficient in a trace-preserving expansion about a trace-preserving map with an o(h) trace-norm remainder has zero trace on every input, by subtracting traces and dividing by h." Accepted statement (§8 item 7, line 169).

## Repairs

None required.

## Gaps

- The report's summary item 5 (REFUTED) refers to "the suggested momentum-space pinching" without displaying it; the referee confirms only the two refutations stated in the verdict. The node does not identify the object: it states that the matrix-element limit is zero and that no trace-norm limit exists on any state, which excludes every map, a pinching included, as a limit.
- (c) is a statement about expansions with an o(h) trace-norm remainder at each input; the application to Φ_∞ − Δ uses the diamond-norm remainder D(h) = o(h) of d-plateau.
- The §10 items (translation invariance gives no normal invariant marginal; the atomic pinch can lose all trace in local limits outside the certified range) are context; the referee's accepted statement does not include them as statements.

## Checked

- Hand verification only: level sets of ε(k) = −2J(cos k_1 + cos k_2) have at most two solutions in k_1 at fixed k_2 and are Haar-null; the time factor of the window tends pointwise to the diagonal indicator, bounded by one; Fubini on atomless measures gives zero. No computation.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
