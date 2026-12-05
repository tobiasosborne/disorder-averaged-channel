# ts-exterior

## Verdict

REVIEW41 verdict table (line 11), summary item 5, "Exterior-square obstruction": **CORRECT AFTER REPAIR**. "The quotient identity and the unrestricted-flag counterexample hold. The proof below also realises the obstruction with an actual eigenstate marked at two physical ports." Detailed verification: proof audit "⟨1⟩7. Exterior-square obstruction, §3.7" (lines 126-143); accepted statement 5 (lines 221-225).

## Repairs

- The report's example uses a free input flag (an unrestricted-flag counterexample), which is not the flag of an open port. The referee supplies the "Physical-port version of the counterexample" (lines 130-143): the width-two rectangle with columns 0, ..., n + 1, both potentials E + 2h, row 1 marked in columns 0 and n + 1; the channel matrices A_+, A_-; the symmetric eigenstate with ghost zero; simplicity of the marked eigenvalue; the actual initial passive generator v_0 = ((2I - A_perp) e_2, e_2) of norm sqrt(6) by the chart of q-rate step <1>2; the quotient trajectory in [1/sqrt 2, sqrt(6/5)]; the nonzero join; the bound ||g(v_0/sqrt 6)|| >= r^{n+1}/sqrt(12(1 + r^{-2})); and the positive-probability neighbourhood. The node follows the referee's version in the statement (part (c)) and proof steps <1>4 to <1>7, with a Repair remark; part (b) is the report's own unrestricted-flag example.

## Gaps

- The referee states the quotient-trajectory interval and the terminal bound; where the node passes from ||g(v_0/sqrt 6)|| to the numerator of (16) using "terminal quotient norm at least one" it expands a step the referee states in one sentence (node remark Reading, item (ii)).
- The probability in (c) is positive at each fixed length and is not estimated.
- No obstruction to the normalized, word-averaged test of ts-contraction (report line 207).

## Checked

Referee (lines 145-154): `review41_scratch/check_review41.py` reproduces "the passive-line projection bounds and the transversality at the terminal cuts in the deterministic ladder example through 120 interior columns"; exact arithmetic on one deterministic ladder. Author: the exact checks of check41.py do not bear on this node. These are checks of formulas on finite systems, not evidence about the lattice; they do not make the node `checked`.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
