# BRIEF 39: the unassisted quantum capacity at late finite times: the moving-rectangle inequality

Read `COMMON4.md` first. Report: `theory/large_t/REPORT39.md`; scratch: `theory/large_t/scratch39/`.

## State (nodes `qa-*`, `qc-*`, `j-*`, `d-*`; reports 23, 26, 29 and their referee reports, REVIEW26b, REVIEW_T4)
For inputs on a bond S = {(0,0),(1,0)} of ℤ² and 0 < h ≤ 2^{−64}, with a fresh potential at each use:
the two-way assisted capacity of the channel 𝒩_s is positive at every finite time (`qc-distillable`); the
unassisted capacity is zero at the plateau and bounded above by a negative power of s (`j-late`, `qc-upper`);
after compression of the output to a rectangle plus a flag the channel is antidegradable from a time s_m on
(`qa-rectangle`); whether 𝒩_s itself is antidegradable from a finite time on is EQUIVALENT to the
moving-rectangle inequality (1) of `qa-criterion`, whose sign is undecided (`qa-open` (U1)); the sign of Q(𝒩_s)
at late finite times is open (U2). `qa-neighbourhood` shows that closeness to the plateau cannot decide it,
`qa-rare` computes the u log(1/u) coefficient for a rare second codeword, `qa-vacuum` and `qa-kernel` give the
Hermite masses and the exact bond kernel.

## Target
Decide (U1): prove inequality (1) of `qa-criterion` for some s_0 at some explicit h, or prove that it fails at
arbitrarily late times. Then, as far as possible, (U2).

Lines to consider:
1. **The structure of the output at late times.** At strong disorder and late time the output of the bond
   channel is, to leading order in h, the plateau mixture (`d-structure`: position measurement with
   probability 1 − O(h), bond measurements with probability O(h)) plus a coherent remainder that decays in s
   but lives on a growing region. Antidegradability asks for a symmetric extension of the Choi state. Build the
   extension explicitly: the plateau part is entanglement breaking (trivially extendible); the remainder is a
   small perturbation in trace norm but `qa-neighbourhood` shows smallness alone is not enough, because the
   plateau Choi state is on the boundary of the extendible set in the directions that matter. Identify those
   directions (the face of the extendible set at the plateau Choi state: which perturbations X keep
   ρ + εX extendible to first order?) and test whether the actual remainder lies in the cone. This is a
   finite-dimensional question on the reference side (ℂ² ⊗ output) once the output is decomposed by the
   environment record; write it as a semidefinite feasibility problem whose data are the exact kernel of
   `qa-kernel`, and solve the first-order problem analytically.
2. **Degradability instead.** If 𝒩_s is not antidegradable at late times, find the obstruction as a positive
   one-use coherent information for an explicit input and time (inputs with a very small second eigenvalue,
   as in `qa-neighbourhood`, are the candidates; `qc-mixed` shows the coherent information is negative for
   inputs mixed at a fixed ratio from a time that depends on the ratio, so let the ratio depend on s). A proof
   that I_c > 0 at arbitrarily late times for a time-dependent input settles (U2) with Q > 0 and refutes (1).
3. **Exact reduction to one dimension.** By `qa-kernel` the bond kernel is exact. Is inequality (1) equivalent
   to the sign of an explicit integral (a statement about one function of s)? Reduce as far as it goes and
   state the remaining problem exactly; a certified evaluation at one h and a range of s is a result.

## Rules specific to this brief
- The statement concerns the channel of the plane, not a compression; say at each step which channel is meant
  (`qa-rectangle`, `qc-conditioned` carry warnings about this).
- Small numerical semidefinite programmes may guide and are labelled; they decide nothing.
