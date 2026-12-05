# df-transfer

## Verdict

REVIEW54 verdict row 1, "CORRECT": "Population multiplier, sharp pointwise moment and split bounds, weighted diamond converse, inversion and collision identities." Section 1 steps 1 to 5 and statement 1 of section 7. Referee gpt-6.2-astra, author gpt-6.2-sol, one round.

## Repairs

The hypothesis of the moment bound (1) is the referee's: a probability law on the integer lattice, invariant under the separate coordinate sign changes, with equal finite coordinate second moments (full square symmetry implies them). Central reflection plus equal moments is insufficient: mass 1/2 at each of plus and minus (1,1), tested at q = (pi/3, pi/3), gives 1 - F = 3/2 against a proposed upper bound 1. The report's conditional bound from a positive outside infimum a_out^- never gives an upper bound on this infinite lattice, because the outside infimum is zero at every frequency (recurrence of multiples of q on the torus). The referee states the weighted-diamond constants at R = 10 (the sharp factor in (1.04923002, 1.04923004), attained at x = (8,8)).

## Gaps

None recorded. The sharpness assertions are about the class of lattice laws and need no attainability by a Gaussian time evolution. The full operator channel can generate bond coherences from a diagonal input; the statement concerns the population-to-population part only. The constant wave is an exception to the integrable-graph-norm argument.

## Checked

Read analytically: steps 1 to 5 of section 1. The finite comparisons for the sharp factor at R = 10 use rational sine enclosures in review54_scratch/diamond.py (the referee's script, listed in his reproduction record). The local time limit uses p-pointwise (accepted elsewhere).

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
