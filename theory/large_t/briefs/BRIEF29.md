# BRIEF 29: decide the inequality (9): is the averaged channel eventually antidegradable on the plane?

Read `COMMON3.md` first. Report: `theory/large_t/REPORT29.md`; scratch: `theory/large_t/scratch29/`.

## State (refereed: REVIEW23, REVIEW26)
Φ_t|_S is the averaged evolution restricted to inputs on a finite set S of n ≥ 2 sites of ℤ², output the whole
lattice (a channel with a fresh Gaussian field at every use). Established (REPORT23/REVIEW23, nodes `j-*`;
REPORT26/REVIEW26, nodes `qc-*` if present, else the reports and reviews are the source):
- the Choi state is distillable at every finite time and the two-way assisted quantum capacity is positive at
  every finite time (≥ 2 input sites), by a distant output row (REVIEW26, CORRECT AFTER REPAIR);
- upper bounds on the unassisted quantum capacity, the private capacity and the two-way capacity at late times
  for 0 < h ≤ 1/11.85: O(b(s)^{19} s^{−1/(4A_*+10)}) at instants and O(b(s)^{11/2}/s) for ordinary windows;
- REPORT26 section 6, display (9): eventual antidegradability is EQUIVALENT to one explicit inequality between
  four-point coefficients of the plane evolution and the support function Λ_m of a fixed convex set, uniformly
  over receiver rectangles; its validity is open (REVIEW26: the reduction is CORRECT, the inequality is not
  decided). The author's subjective odds were 45% (instants), 50% (windows);
- REPORT26 section 8: a sufficient gluing inequality (13) that keeps the cross terms between a core and the
  tail; and a one-use obstruction for mixed bond inputs at h ≤ 2^{−512};
- on every fixed finite box the channel is antidegradable beyond an explicit time, not uniform in the box (`j-box`).
Read REPORT26 and REVIEW26 in full, then REPORT23, REVIEW23, and `nodes/d-structure.tex`, `d-four-site.tex`,
`d-hopping.tex`, `d-windows.tex`.

## The question
For S an interior nearest-neighbour pair on ℤ², at fixed small h (any explicit range): is there s_0(h) < ∞ such
that (9) holds for all u ≥ s_0 (so that Q(Φ_t|_S) = 0 from a finite time on), or does (9) fail at arbitrarily
large times (the channel is never antidegradable)? And in the second case: is the unassisted quantum capacity
positive at every finite time, or zero from some time on although the channel is not antidegradable?

## Targets
A. **A test operator.** (9) fails at time u if there is one Hermitian contraction D on R ⊗ B_m with
   Tr D Γ_{u,m} > Λ_m(D). The distant-row witness of non-entanglement-breaking suggests a family: D supported
   on the launch pair and one distant row at distance r(u). Compute Tr D Γ_{u,m} and Λ_m(D) for the natural
   candidates (the swap-type and the partial-transpose-type observables on the pair ⊗ row block; observables
   that also see the core) as functions of the four-point coefficients, and decide the sign with explicit
   estimates from `d-four-site`, `d-hopping` and the row estimates of REPORT26 section 3. Note Λ_m is a largest
   eigenvalue on the kernel 𝒱_m of the antisymmetric projectors: find it exactly for D of low rank.
B. **Or an extension.** If no test operator can work, construct the symmetric (two-receiver) extension of
   Γ_u at late times explicitly: the plateau is entanglement-breaking, hence two-extendible, and the finite-time
   correction is small in which norm, against which margin? The margin in the bracket of (9),
   Λ_m(D) − Tr D Γ_{∞,m} ≥ 0, vanishes for some D (which? characterise the face of the two-extendible set on
   which the plateau Choi state lies: its dimension, whether Γ_∞ is in the relative interior of that face, and
   whether the finite-time correction is tangent to it). The answer to the question is decided by first-order
   perturbation theory on that face unless the correction is tangent: do this computation in full at leading
   order in h for the bond.
C. **Coherent information.** Independently of antidegradability: an explicit input state and a number of uses
   with positive coherent information at every finite time would prove Q > 0 at every finite time. The row
   that witnesses distillability has small weight; one-way hashing fails by the mixed-bond obstruction at
   h ≤ 2^{−512} (REPORT26 section 8). Is there a degradable sub-channel, or a flagged structure (the output
   position is classical information available to the receiver: condition on the output region), for which
   the coherent information of one use is positive? Compute the coherent information of the bond input
   conditioned on the output landing in an annulus at distance r, to leading order, and optimise over r(u).
D. Whatever is decided for instants, say what changes for ordinary windows.

Either answer with a proof is the result. A proof at leading order in h with an explicit error that decides the
sign for all sufficiently small h and all u ≥ s_0(h) is the expected form. Finite boxes only as lemmas with the
dependence on the box explicit.
