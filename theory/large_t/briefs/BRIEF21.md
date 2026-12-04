# BRIEF 21: strips. From the chain to the lattice at fixed disorder

Read `COMMON3.md` first. Report: `theory/large_t/REPORT21.md`; scratch: `theory/large_t/scratch21/`.

## State
On the chain ℤ, `theory/large_t/REPORT16.md` (being refereed; re-derive what you use) proves at every fixed
h > 0 the existence of the plateau rate with a transfer-operator formula and the exponent 1/2 for the time
scale: log(JT_f(d)) = d^{1/2+o(1)}. On ℤ², `theory/large_t/REPORT12.md` (refereed correct, REVIEW12) proves
existence of the Abel rate at every h and every width by a slab submultiplicativity, and a narrow bracket for
the plateau rate at astronomically small h; the plateau rate itself and any fixed-disorder time law on ℤ² are
open. REPORT16 section 10 items 3, 4 state what breaks on ℤ² and which estimates would suffice.

## Setting
The strip S_W = ℤ × {1,…,W} (open or periodic transverse boundary; say which), Gaussian site disorder, particle
started at a site of the column 0, escape to columns ≥ d. Transfer matrices are 2W × 2W symplectic and
Furstenberg theory, tilted transfer operators on the Lagrangian Grassmannian or on matrix Riccati variables are
available. A strip of fixed width is a two-dimensional patch infinite in one direction; statements about it are
statements about it, and the dependence of every constant on W must be explicit.

## Targets
A. For every fixed W and h > 0: existence of the plateau rate r_W(h) of the strip, with a characterisation
   (top eigenvalue of an explicit positive operator), and the behaviour in W: monotonicity? convergence of
   r_W(h) as W → ∞? Is the limit the lattice Abel-rate limit r_{A,0}(h) of REPORT12 or the plateau envelopes
   r_∓(h) (comparison inequalities between strip and lattice in the certified range σ/J ≥ 11.85, with errors)?
B. For every fixed W and h: the exponent of the time scale (1/2 expected), with constants whose dependence on
   W is explicit. How fast may W grow with d for the proof to survive (W ≤ d^a? W ≤ c log d?)
C. The lattice: using A, B and the confinement bound `h-spatial` (mass outside a strip of width W around the
   axis is exponentially small in W), derive whatever fixed-disorder statement on ℤ² follows: e.g. bounds
   d^{α_1} ≤ log(JT_f(d)) ≤ d^{α_2} with explicit exponents for σ/J above an explicit threshold. Any proved
   α_1 > 0 at fixed disorder on ℤ² is a result of the first rank; so is α_2 < 1.
D. If the transfer of the chain argument fails already at W = 2, prove what happens at W = 2 completely.
