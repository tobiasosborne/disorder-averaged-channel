# fc-tags

## Verdict

REVIEW38 verdict row 10 (line 20): "CORRECT AFTER REPAIR" ("Occupation tags and endpoint 0.213645017"). Line 22: "The repair in item 10 is the degree of the actual witness. The theorem and the numerical endpoint hold with the cubic witness below." Section 6 (lines 141 to 147), "Corrected statement" (line 143): "For the benchmark setting, a charged barrier of 18 equal remaining-time cells, with polynomial degree **three** per cell, can use the eight tags $(\min(1,N_0),\min(1,N_1),\min(1,N_2))$, where $N_j$ counts Hermite quanta in the clipped coordinate shell $j$. Starting at $s=15/8$, the verified witness gives $0\le P_{10}(t)\le0.213645017$ throughout $0\le z\le6$." Statement for the record 8 (line 216): "**Accepted tagged operator comparison and checked cubic witness.** A finite tag consisting of capped shell occupation counts permits a charged tridiagonal comparison within each tag whenever each shell's weight is independent of its own digit. In the benchmark setting the eight one-bit tags on shells 0, 1, 2 and 18 cubic cells starting from the 15/8 prefix give $0\le P_{10}(t)\le0.213645017$ on $0\le z\le6$. Proof uses `ft-certificate` (a), (b), (d), (e), the `ft-enclosure` prefix and the current budget of entry 2. The early-time bound is from `z-finite-time` (b)."

## Repairs

One required: the report's section 5 calls the witness "18 degree-four barrier cells"; the referee (line 143): "The actual frozen input `lift_111_18_6.json.gz` has 55 controls per tag, $18\cdot3+1$. The \"degree-four\" description in section 5 is incorrect. Degree elevation would also express the cubic weights in degree four, but the verified witness and its control tests are cubic." Applied in the node: statement (b) and step $\langle1\rangle4$ say "degree three"; a remark "Repair" records it. The numerical endpoint 0.213645017 is unchanged.

## Gaps

The statement labels the operator comparison (a) "accepted" and the witness (b) "checked" (line 216); the node's status is the one of NODEMAP. The frozen barrier input is read as given. The referee notes (line 147) that the witness "has a larger endpoint than the untagged base-list witness 0.212578587 at six, so the result records the validity and performance of these two specific witnesses"; no ordering of the optimal barriers and no obstruction to tags follows (REPORT38 section 5).

## Checked

Line 164: "The grouped forward run reproduced the sector masses in `groups.out` byte for byte. I reran the tagged verifier and independently checked the cubic witness using rational tridiagonal elimination, exact trial sector masses, and the same completed-square estimate." The independent script is `independent_relaxations.py` (run with `groups.out`); its output prints "tagged barrier 213645017 trial plus charge 197090550" (units $10^{-9}$; the checked doubled ceiling of trial payoff plus charge is 0.197090550, the doubled final endpoint 0.213645017, line 147). Line 164: the 80-state and 102-orbit graph checks matched. Not recomputed: the construction of the frozen controls (verified, not constructed); the operator argument of (a) was read.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
