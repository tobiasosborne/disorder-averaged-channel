# cp-sampler

## Verdict

REVIEW51 verdict row 2, "CORRECT AFTER REPAIR": "The discrete outputs are exact and almost surely finite. Include the clock input error and the comparison uniform in the finite-bit verification." Statement 2 of section 10: for any lambda>0 and fixed field with a real-value oracle, draw an exponential age of rate lambda and use the verified finite-time open-square prefix comparisons of section 3; "the algorithm queries finitely many sites and finite input precision almost surely under the clock and uniform"; "Record (6), the repaired clock-input bound, the radius tail and the conditional cost formula with its independence hypothesis." Steps 1-3 of section 3 ("Exact discrete decisions" and "Steps 2-3 and input-precision repair").

## Repairs

Clock and comparison precision: the finite-bit verification includes the error of the clock input and of the comparison uniform (the node's part (c), the term T+ Delta_V + M0 Delta_t). The node states the referee's form. The cost formula carries its independence hypothesis (schedules chosen independently of the comparison uniform).

## Gaps

None recorded. REVIEW51 section 9 and statement 2 of section 10 name ft-costs (c) and ft-positivity (a) for the finite-time comparison and say the argument is "also rederived" (section 3 steps 2-3 prove the factorial bound for every L and every real field). The two node files state the same factorial estimate only at the benchmark parameters (ft-costs (c) items 1 and 6 for L = 21, 48; ft-positivity (a) the annealed P_10 bound), so they are comparisons and not dependencies (audit).

## Checked

Exactness of the discrete decision for the ideal inputs, finite-time factorial bound, finite-bit repair, cost and radius tails: read analytically by the referee.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
