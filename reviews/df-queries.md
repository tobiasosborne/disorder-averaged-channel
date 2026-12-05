# df-queries

## Verdict

REVIEW54 verdict row 5 (the last sentences) and section 5 step 8, "Zero-rate repair and extension"; statement 5 (second half) of section 7: "With an already drawn iid field and finite adaptive site queries, quenched plateau return and limiting collision of the quenched Abel law have conditional essential infimum zero after every finite reveal. No dominated finite-query success can have positive probability." Status: accepted as an obstruction; it rests on cp-plateau (accepted).

## Repairs

The referee supplies the arguments of section 5 step 8, which the node transcribes: the Abel landing matrix P^lambda is symmetric and doubly stochastic, positive semidefinite (Hilbert-Schmidt spectral measure of the commutator, Abel real kernel nonnegative) and an l^2 contraction, so C(P^lambda e_o) = ((P^lambda)^2)_oo <= P^lambda_oo and P_xo <= sqrt(P_oo P_xx) <= sqrt(P_oo); and the existence of the limiting quenched collision (Abel mean of the Hilbert-Schmidt conjugation group applied to |o><o|, diagonal map contracting into l^2).

## Gaps

The obstruction is for the collision of the quenched clock law and for finite-query success events dominated by it. "The proof gives no corresponding bound for the clock mean of instantaneous quenched collisions, or for the signed imbalance." The annealed majority-eigenstate argument of df-floors "uses spectral averaging across unobserved values of the root potential and escapes that obstruction" (REPORT54 section 6, D6). The positivity hypothesis E C^0 > 0 at the benchmark follows from E Pi_V(o,o) > 0 and the root square in the sum; that positivity is not proved in this node.

## Checked

Read analytically: section 5 step 8. The extension to complex test vectors is by symmetry (the referee's wording). No numerical check.

## Scope of this record

The referee read the source report, not the node file; the node file is a transcription that has not been refereed separately.
