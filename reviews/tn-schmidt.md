# tn-schmidt

## Verdict

Verdict table row 6 (REVIEW43 line 12): "6 | CORRECT | The marked-function Schmidt estimate is absolute and uses accepted confinement." Section 5 (lines 98 to 100): z-threshold (1), (c) "status **accepted**, is the confinement input. Its constants and sup_t P_{L-1} ≤ 𝒰ν^{L/2} match REPORT43"; the cut between B_L and the exterior, difference of norm at most 4J seeing only the full state on {|y|_∞ ≥ L}, Duhamel with the full evolution as source and the disorder rms norm give 4Jt√(𝒰ν^{L/2}); the total-degree cutoff charges (σT)^{d_0}/√(d_0!) and gives a subspace of dimension C(N_s+d_0−1, d_0−1) on the smaller side; the height-b transform has tail e^{-bT}, "yielding (18), an absolute best-rank estimate across the physical **Gaussian-site** partition"; "None of the marked-function claims controls the Schmidt spectrum along the auxiliary spatial row." Accepted statement 6 (lines 168 to 173).

## Repairs

None required (verdict "CORRECT").

## Gaps

The bound is absolute for one marked resolvent; it says "very little about a relative Schmidt tail of a small Green function" and does not imply small residuals in the row-contraction bound at low rank (report); the along-row Schmidt tail of the graded integral is not determined. The newer conditional thresholds of zb-threshold are irrelevant to this use (line 98). The finite-surrounding uniformity uses the finite-patch proof of s-rate (a) (line 173). The consequence examples in REPORT43 (parameters making each term at most u; the rank N q_* of all landings in the box) are not in the referee's accepted statement.

## Checked

Line 98: "Replaying the scalar threshold script against its recorded pivot and walk outputs gave 11249903 millionths and the upward contraction 999999945852 trillionths. This replay does not repeat the pivot verification." The command at line 156: theory/large_t/scratch14/threshold14.py. The constants c_s = 2^{-s/2}Γ((1−s)/2)/√π = E|v|^{-s} and s = 12/13, and sup_t P_{L−1} ≤ 𝒰ν^{L/2}, match z-threshold. The Duhamel argument and the subspace dimension were read analytically.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.

## REVIEW_T6b (2026-12-05)

Supplemental referee report `theory/large_t/REVIEW_T6b.md` (gpt-6.2-sol; one pass, no second round). The referee read the node file for the items below. Statuses are unchanged; the repaired text has not been refereed again.

- TN3 (difference of generators, Duhamel cost 4Jt√(𝒰ν^{L/2}), finite-patch extension, steps 3–6): CORRECT; no change.
