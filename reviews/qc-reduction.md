# qc-reduction

## Verdict

Summary table (lines 10 and 13), item 4 and §8: "CORRECT". Audit: lines 81-101 (item 4) and 125-133 (§8). Accepted statement 5 (line 177): at fixed 0<h≤1/11.85, eventual antidegradability holds iff (9) holds for some integer scaled time s_0 ≥ 1; (13) is sufficient. The referee's verdict (line 10): a threshold satisfying (9) remains open.

Second report (REVIEW26b, `theory/large_t/REVIEW26b.md`): piece 4 (standard facts: Stinespring existence, uniqueness and transfer, finite-input Choi reconstruction): CORRECT for the standard facts, CORRECT AFTER REPAIR for the Choi reconstruction wording of step <2>4 under step <1>4 (section 4(a)); piece 5: CORRECT AFTER REPAIR for (f) (grid with multiplicity in gamma^2), step <1>2 (kernel citation), step <2>4 under step <1>3 (flag coefficients), step <1>10 (input compression), section 5; step <1>7 support implication CORRECT as written (section 5). The statement of (f) changes; parts (a) to (e) stand.

## Repairs

None required. Part (a) of the node (a channel with finite-dimensional input and separable output is antidegradable iff it has a broadcast extension) is the referee's "finite-input, separable-output proof of the equivalence corresponding to Myhr-Lütkenhaus Lemma 5" (line 93). The report states it only for the Choi state Γ_u. The generality (any such channel) is kept because the referee himself applies the equivalence to the erasure completion, which is not an N_u (line 61: "The extension-to-antidegradability argument for separable output is given in item 4 below"), and the proof (steps ⟨1⟩1 and ⟨2⟩4) uses nothing specific to N_u. Marked in the node, Reading (vii). Myhr-Lütkenhaus is cited only as a comparison (remark Literature; `in-coding` (e)), not in the proof.

Repairs of REVIEW26b, all applied as written by an agent (macros adapted only):
- (f), statement: gamma^2 now counts the grid points x in {1,2,3,4}^{N_0} with multiplicity (REVIEW26b section 5, "qc-reduction (f), the grid for the gluing constant"). The statement changed, no other statement. Referee: "The gluing inequality keeps its form, with the originally cited constant"; "The sufficient inequality (2) and the antidegradability conclusion stand with that constant."
- Step <1>2: the kernel claim now cites the sample kernel calculation of qc-vacuum (step <2>1 of step <1>1) and adds the projection argument (section 5, "the kernel and flag coefficients").
- Step <2>4 of step <1>3: flag entries, operator-norm Dyson majorant, escaped mass min(1,R_m^2) for every input (section 5).
- Step <2>4 of step <1>4: Choi reconstruction wording, Theta normalised state, n Theta unnormalised operator (section 4(a)).
- Step <1>10: input compression P (section 5). The factor 2 of (2) stays.
- Not applied: nothing. The dependency list is unchanged (no \nref added or removed).

## Gaps

- This is a criterion: (9) is necessary and sufficient, (13) sufficient; neither is proved to hold for any threshold.
- Late-time validity of (13) is open (line 133).
- Closed by REVIEW26b: the standard facts of this node (normal Stinespring dilation, transfer, finite-input Choi reconstruction). Remaining: neither (1) nor (2) is proved to hold at any threshold; late-time validity of (13) is open (unchanged).

## Checked

- Finite support function in both directions and Choi reconstruction (lines 89-93); finite-box positivity via j-box (line 131). REVIEW26 lines 162-169: the author's `scratch26/check.py` passed, and the referee independently ran `review26_scratch/check_exact.py` (exact and rational checks).

## Scope of this record

REVIEW26 read the source report, not the node file; the node file is a transcription of the refereed report. REVIEW26b (supplemental) read the node file and the pieces named above. The repairs were transcribed into the node file by an agent and the repaired node file has not been refereed again.
