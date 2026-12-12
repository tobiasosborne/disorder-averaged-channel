# me-certificate

## Verdict

REVIEW58 section 2 (heading "§3A–3C (the certificate at α = ±1/3) — correct, computer-assisted", lines 126 to 185); section 0 item 2 and limit 2 (lines 32 to 38); section 1 verdict table rows 1a, 1c, 1d (CORRECT); section 4 (lines 384 to 407); section 6 statement A4 (lines 468 to 478), "Uses: A1, A2 (its steps 1--3)".

## Repairs

None required. The statement is the referee's A4, whose rows are those of 3C; the rows of 3A, which 3C supersedes, are recorded in a remark of the node and are not part of A4.

## Gaps

Limit 2 (lines 32 to 38): for finer.py and overflow.py the referee read the source line by line, confirmed integer / Fraction / NumPy int64 arithmetic with overflow assertions and outward rounding, tested the enclosures at random points of 120 random cells and recomputed in floating point what they bound; he "did not write a second rigorous implementation of those two enclosures". So the tail list, the capped moment E min(v^2,24) <= 3 and the coefficient 2.49 rest on the author's integer programs. The margin of the second row of 3C is thin (about 5 percent in K_av and 1.7 percent in the absorption coefficient, line 181 to 183) but certified. The statement is at alpha = +-1/3 only.

## Checked

Section 2, lines 128 to 185, and section 4. Rigorous and independent recomputation from the text (interval and rational arithmetic) of branch.py (ref_branch.py: sqrt(E f^2) = 0.314721, 0.332324, 0.332324, 0.354097 against the author's .3147407, .3323444, .3323444, .3541186; sum over sixteen flag patterns 0.0261315 < .02614; K_c b_* <= .930, .966) and of constants.py (ref_constants.py: Delta, L_0, inverse moments, column norm 0.757897 < .76, root 0.23255 < .27, .182 (b/Delta)^2 = 0.149714 > .149, (.12 .76^2 + .927 .05^2)^{1/2} = .26764 < .268, rows g = .020106, K_av = 8423.9 < 8700, absorption .8466 < .90, 87000 <= 100000 and g = .014207, K_av = 9241.0 < 9300, absorption .9440 < .96, 232500 <= 250000; high branch 73849 <= 100000 and 37950 <= 250000; 3A rows K_c <= 6675.6, 6901.1). The author's four scripts rerun (bash run.sh, 19 s): output identical to scratch58/checks.txt. Floating checks that decide nothing: tail suprema 91.3 ... 7.06 percent below the certified list, E min(v^2,24) about 2.677, overflow coefficient about 2.158 < 2.49. Spot test of the enclosures: 0 violations in 120 cells, I_-/true in [0.939, 0.995], O_+/true in [1.015, 1.263].

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
